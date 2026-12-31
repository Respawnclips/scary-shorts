#!/usr/bin/env python3
"""Free, public TikTok auto-poster for the Raspberry Pi, through Buffer (https://buffer.com, free plan).

Commands:
  setup            one-time: asks for the Buffer API key and finds the TikTok channel
  run [--dry-run]  cron entry point: keeps the next Dutch videos scheduled in Buffer (10:00 / 15:00 / 20:30 Europe/Amsterdam)
  status           shows config, what is scheduled and how much is waiting (no API calls)
  requeue          puts videos that you deleted in Buffer before they went online back in the queue
  retry <id>       puts a video that failed on TikTok back in the queue, e.g. `retry 085-black-bart-nl`

Buffer publishes at the scheduled time by itself, so the Pi may be off for up to three days without missing a slot.
The API key lives in tiktok_poster/.buffer.json (NOT in git). Only needs `requests`.
"""
import argparse, base64, fcntl, getpass, json, os, re, subprocess, sys, time
from datetime import datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

import requests

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
CFG = HERE / ".buffer.json"
STATE = HERE / "buffer_posted.json"
LOCK = HERE / ".buffer.lock"
NOW = HERE / "now.txt"            # ids (one per line) that go online before the queue: "<id>" right away, or "<id> 2026-12-31T12:27" at that time
TZ = ZoneInfo("Europe/Amsterdam")
SLOTS = [(10, 0), (15, 0), (20, 30)]
API = "https://api.buffer.com"
UPLOADS = "https://uploads.buffer.com/uploads"
START_ID = 85                    # 085 is the first video that Metricool refused (7 Dec 2026)
NEW_STYLE = "2026-12-30T14:13:00+01:00"   # only videos rendered after this go out: that is when the new picture style arrived (PR 3)
AHEAD = 9                        # videos kept scheduled; Buffer's free plan allows 10 per channel
LEAD = timedelta(minutes=15)     # never schedule closer to now than this
MAX_TAGS = 5                     # Buffer refuses TikTok posts with more hashtags
MAX_UPLOAD = 100 * 1000 * 1000   # Buffer's limit for an upload in one request
PAUSE = 3 * 3600                 # after an error, or when Buffer has no room; the free plan allows 1000 API requests per 30 days


class BufferError(Exception):
    pass


def load(p, default):
    """A missing file gives the default. A damaged one stops the script: guessing could post videos twice."""
    return json.loads(p.read_text()) if p.exists() else default


def save(p, d):
    tmp = p.with_name(p.name + ".tmp")
    fd = os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "w") as f:
        json.dump(d, f, indent=2, ensure_ascii=False)
    os.replace(tmp, p)


def load_state():
    return load(STATE, {"posted": {}, "pause_until": 0})


def log(*a):
    print(datetime.now(TZ).strftime("%Y-%m-%d %H:%M:%S"), *a, flush=True)


# ------------------------------------------------------------------ Buffer API
def gql(key, query, variables=None):
    r = requests.post(API, json={"query": query, "variables": variables or {}}, headers={"Authorization": f"Bearer {key}"}, timeout=60)
    try:
        j = r.json()
    except ValueError:
        raise BufferError(f"HTTP {r.status_code}: {r.text[:300]}")
    if j.get("errors") or not j.get("data"):
        raise BufferError(f"HTTP {r.status_code}: {j.get('errors') or j}")
    return j["data"]


def fetch_posts(cfg):
    q = """query($org: OrganizationId!, $ch: ChannelId!) {
      posts(first: 50, input: {organizationId: $org, filter: {channelIds: [$ch]}, sort: [{field: dueAt, direction: desc}]}) {
        edges { node { id text status dueAt } } } }"""
    return [e["node"] for e in gql(cfg["api_key"], q, {"org": cfg["organization_id"], "ch": cfg["channel_id"]})["posts"]["edges"]]


def upload(cfg, path):
    size = path.stat().st_size
    if size > MAX_UPLOAD:
        raise BufferError(f"{path.name} is larger than 100 MB")
    b64 = lambda s: base64.b64encode(s.encode()).decode()
    with open(path, "rb") as f:
        r = requests.post(UPLOADS, data=f, timeout=900, headers={
            "Authorization": f"Bearer {cfg['api_key']}", "Tus-Resumable": "1.0.0", "Content-Type": "application/offset+octet-stream",
            "Upload-Length": str(size), "Upload-Metadata": f"filename {b64(path.name)},organizationId {b64(cfg['organization_id'])}"})
    if r.status_code not in (200, 201):
        raise BufferError(f"upload HTTP {r.status_code}: {r.text[:300]}")
    j = r.json()
    if not j.get("id") or j.get("status") != "ready":
        raise BufferError(f"upload not ready: {j}")
    return j["id"]


def create_post(cfg, text, asset, due):
    q = """mutation($input: CreatePostInput!) { createPost(input: $input) {
      ... on PostActionSuccess { post { id } }
      ... on MutationError { message } } }"""
    res = gql(cfg["api_key"], q, {"input": {
        "text": text, "channelId": cfg["channel_id"], "schedulingType": "automatic", "mode": "customScheduled",
        "dueAt": due.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.000Z"),
        "assets": [{"video": {"id": asset, "metadata": {"thumbnailOffset": 1500}}}]}})["createPost"]
    if not res.get("post"):
        raise BufferError(f"createPost: {res.get('message') or res}")
    return res["post"]["id"]


# ------------------------------------------------------------------ queue / slots / caption
def new_style():
    """Names of the videos that were committed since the new picture style arrived."""
    r = subprocess.run(["git", "-C", str(REPO), "log", f"--since={NEW_STYLE}", "--name-only", "--format=", "--", "videos"], capture_output=True, text=True)
    if r.returncode:
        sys.exit(f"git log failed: {r.stderr.strip()}")
    return {Path(n).stem for n in r.stdout.splitlines() if n}


def queue(cfg, posted):
    """Videos that may be scheduled now."""
    ready = new_style()
    return [v for v in waiting(cfg, posted) if v in ready]


def waiting(cfg, posted):
    out = []
    for p in sorted((REPO / "videos").glob("*-nl.mp4")):
        m = re.match(r"(\d+)-", p.stem)
        if m and int(m.group(1)) >= cfg.get("start_id", START_ID) and p.stem not in posted and (REPO / "stories" / f"{p.stem}.json").exists():
            out.append(p.stem)
    return out


def caption(vid):
    d = json.loads((REPO / "stories" / f"{vid}.json").read_text())
    tags = list(dict.fromkeys(re.findall(r"#\w+", d.get("description", ""))))
    if len(tags) > MAX_TAGS:     # keep #foryou, drop the rest from the end
        fy = [t for t in tags if t == "#foryou"]
        tags = [t for t in tags if t not in ("#foryou", "#foryoupage")][:MAX_TAGS - len(fy)] + fy
    return d["title"].strip() + "\n" + " ".join(tags)


def title_of(text):
    return " ".join((text or "").strip().split("\n")[0].split())


def parse(ts):
    return datetime.fromisoformat(ts.replace("Z", "+00:00"))


def free_slots(now, taken):
    """Yields the coming slots that have no post yet."""
    used = {t.astimezone(timezone.utc).replace(second=0, microsecond=0) for t in taken}
    day = now.astimezone(TZ).date()
    while True:
        for h, m in SLOTS:
            s = datetime(day.year, day.month, day.day, h, m, tzinfo=TZ)
            if s >= now + LEAD and s.astimezone(timezone.utc) not in used:
                yield s
        day += timedelta(days=1)


# ------------------------------------------------------------------ commands
def cmd_setup(a):
    cfg = load(CFG, {})
    key = getpass.getpass("Buffer API key (stays invisible while you paste): ").strip()
    found = []
    for org in gql(key, "query { account { organizations { id name } } }")["account"]["organizations"]:
        q = "query($org: OrganizationId!) { channels(input: {organizationId: $org}) { id name service isDisconnected isLocked } }"
        found += [(org, c) for c in gql(key, q, {"org": org["id"]})["channels"] if c["service"] == "tiktok"]
    if not found:
        sys.exit("No TikTok channel in this Buffer account. Connect TikTok in Buffer first, then run setup again.")
    for i, (_, c) in enumerate(found, 1):
        print(f"{i}. {c['name']}")
    org, ch = found[int(input("Which account? Number: ")) - 1 if len(found) > 1 else 0]
    if ch["isDisconnected"] or ch["isLocked"]:
        sys.exit(f"{ch['name']} is disconnected or locked in Buffer. Fix that there, then run setup again.")
    cfg.update(api_key=key, organization_id=org["id"], channel_id=ch["id"], channel_name=ch["name"])
    save(CFG, cfg)
    st = load_state()
    st["pause_until"] = 0
    save(STATE, st)
    print(f"Ready. Videos will go to TikTok account {ch['name']}. Next: python3 tiktok_poster/buffer_post.py run --dry-run")


def cmd_run(a):
    cfg = load(CFG, {})
    if not cfg.get("api_key"):
        return log("not set up yet: run `python3 tiktok_poster/buffer_post.py setup`")
    lock = open(LOCK, "w")
    try:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except BlockingIOError:
        return                                       # the previous run is still uploading
    state = load_state()
    posted = state["posted"]
    now = datetime.now(TZ)
    ahead = min(cfg.get("ahead", AHEAD), 10)
    run_now(cfg, state, now, a.dry_run)
    if not a.dry_run and time.time() < state.get("pause_until", 0):
        return
    # Decided from local state, so most cron runs use no API requests.
    if not queue(cfg, posted) or sum(parse(p["due"]) > now for p in posted.values()) >= ahead:
        return log("nothing to do") if a.dry_run else None
    try:
        if not fill(cfg, state, now, ahead, a.dry_run) and not a.dry_run:
            state["pause_until"] = time.time() + PAUSE      # e.g. own posts fill the Buffer queue: do not ask again every 10 minutes
            save(STATE, state)
    except (BufferError, requests.RequestException) as e:
        log("ERROR", e)
        if not a.dry_run:
            state["pause_until"] = time.time() + PAUSE
            save(STATE, state)
        sys.exit(1)


def run_now(cfg, state, now, dry):
    """Puts the videos listed in now.txt online within minutes. Each one goes out once: after that it is in the state file."""
    posted = state["posted"]
    want = dict((x.split() + [None])[:2] for x in NOW.read_text().splitlines() if x.strip()) if NOW.exists() else {}
    todo = [v for v in want if v not in posted and (REPO / "videos" / f"{v}.mp4").exists() and (REPO / "stories" / f"{v}.json").exists()]
    if not todo or (not dry and time.time() < state.get("now_pause_until", 0)):
        return
    try:
        titles = {title_of(p["text"]): p for p in fetch_posts(cfg) if p["status"].lower() != "error" and p.get("dueAt")}
        for i, vid in enumerate(todo):
            text, r = caption(vid), titles.get(title_of(caption(vid)))
            if dry:
                log(f"would post {vid} {want[vid] or 'right away'}: {text!r}")
                continue
            if r:                                        # accepted earlier, the answer got lost
                posted[vid] = {"post_id": r["id"], "due": r["dueAt"]}
            else:
                asset = upload(cfg, REPO / "videos" / f"{vid}.mp4")
                due = datetime.now(TZ) + timedelta(minutes=3 + 30 * i)
                if want[vid]:
                    due = max(due, datetime.fromisoformat(want[vid]).replace(tzinfo=TZ))
                posted[vid] = {"post_id": create_post(cfg, text, asset, due), "due": due.isoformat()}
                log(f"before the queue: {vid} at {due:%a %d %b %H:%M}")
            save(STATE, state)
    except (BufferError, requests.RequestException) as e:
        log("ERROR (now.txt)", e)
        if not dry:
            state["now_pause_until"] = time.time() + 1800
            save(STATE, state)


def fill(cfg, state, now, ahead, dry):
    """Returns how many videos were scheduled."""
    posted = state["posted"]
    remote = fetch_posts(cfg)
    by_id = {p["id"]: p for p in remote}
    for vid, p in posted.items():
        r = by_id.get(p["post_id"])
        if r and r["status"].lower() == "error" and not p.get("failed"):
            p["failed"] = True
            log(f"FAILED on TikTok: {vid}. See Buffer for the reason; `buffer_post.py retry {vid}` tries again.")
    live = [p for p in remote if p["status"].lower() != "error" and p.get("dueAt")]
    titles = {title_of(p["text"]): p for p in live}
    # A post that Buffer accepted but whose answer never reached us is adopted here, not posted twice.
    todo = []
    for vid in queue(cfg, posted):
        r = titles.get(title_of(caption(vid)))
        if r:
            posted[vid] = {"post_id": r["id"], "due": r["dueAt"]}
        else:
            todo.append(vid)
    if not dry:
        save(STATE, state)
    room = ahead - sum(parse(p["dueAt"]) > now for p in live)
    slots = free_slots(now, [parse(p["dueAt"]) for p in live])
    batch = todo[:max(room, 0)]
    for vid in batch:
        due, text = next(slots), caption(vid)
        if dry:
            log(f"would schedule {vid} at {due:%a %d %b %H:%M}: {text!r}")
            continue
        post_id = create_post(cfg, text, upload(cfg, REPO / "videos" / f"{vid}.mp4"), due)
        posted[vid] = {"post_id": post_id, "due": due.isoformat()}
        save(STATE, state)
        log(f"scheduled {vid} at {due:%a %d %b %H:%M}")
    return len(batch)


def cmd_status(a):
    cfg, posted, now = load(CFG, {}), load_state()["posted"], datetime.now(TZ)
    print("TikTok account:", cfg.get("channel_name", "not set up"))
    for vid, p in posted.items():
        due = parse(p["due"]).astimezone(TZ)
        if p.get("failed") or due > now:
            print(f"  {due:%a %d %b %H:%M}  {vid}{'  FAILED' if p.get('failed') else ''}")
    q, w = queue(cfg, posted), waiting(cfg, posted)
    print(f"ready to schedule: {len(q)} videos" + (f", first {q[0]}" if q else ""))
    print(f"still in the old style, held back: {len(w) - len(q)}")


def cmd_requeue(a):
    cfg, state = load(CFG, {}), load_state()
    if not cfg.get("api_key"):
        sys.exit("Not set up yet.")
    remote = fetch_posts(cfg)
    ids, titles = {p["id"] for p in remote}, {title_of(p["text"]) for p in remote}
    for vid, p in list(state["posted"].items()):
        if p["post_id"] in ids or title_of(caption(vid)) in titles:
            print(f"  still in Buffer or already online, left alone: {vid}")
        else:
            del state["posted"][vid]
            print(f"  back in the queue: {vid}")
    state["pause_until"] = 0
    save(STATE, state)


def cmd_retry(a):
    state = load_state()
    if not state["posted"].get(a.id, {}).get("failed"):
        sys.exit(f"{a.id} is not marked as failed.")
    del state["posted"][a.id]
    save(STATE, state)
    print("Back in the queue.")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    sp.add_parser("setup").set_defaults(f=cmd_setup)
    r = sp.add_parser("run"); r.add_argument("--dry-run", action="store_true"); r.set_defaults(f=cmd_run)
    sp.add_parser("status").set_defaults(f=cmd_status)
    sp.add_parser("requeue").set_defaults(f=cmd_requeue)
    t = sp.add_parser("retry"); t.add_argument("id"); t.set_defaults(f=cmd_retry)
    a = ap.parse_args()
    try:
        a.f(a)
    except BufferError as e:
        sys.exit(f"Buffer: {e}")
