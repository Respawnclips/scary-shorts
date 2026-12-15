#!/usr/bin/env python3
"""Free TikTok auto-poster for the Raspberry Pi (TikTok Content Posting API, Direct Post).

Commands:
  auth            one-time login (OAuth + PKCE); prints a URL, you paste back the redirect URL
  run [--dry-run] [--now]  cron entry point (--now ignores the slot, for demos): posts the next unposted Dutch video when a slot (10:00 / 15:00 / 20:30 Europe/Amsterdam) is due
  status          shows config, token state and the queue

Secrets live in tiktok_poster/.tiktok.json (NOT in git, see .gitignore). Only needs `requests`.
"""
import argparse, base64, hashlib, json, os, re, secrets, sys, time, urllib.parse
from datetime import datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

import requests

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
CFG = HERE / ".tiktok.json"
STATE = HERE / "posted.json"
TZ = ZoneInfo("Europe/Amsterdam")
SLOTS = [(10, 0), (15, 0), (20, 30)]
API = "https://open.tiktokapis.com"
GRACE = timedelta(hours=3)      # a slot that is more than 3 h late is skipped, never posted in a pile-up


def load(p, default):
    try:
        return json.loads(p.read_text())
    except Exception:
        return default


def save(p, d):
    p.write_text(json.dumps(d, indent=2, ensure_ascii=False))
    try:
        os.chmod(p, 0o600)
    except OSError:
        pass


def log(*a):
    print(datetime.now(TZ).strftime("%Y-%m-%d %H:%M:%S"), *a, flush=True)


# ------------------------------------------------------------------ auth
def cmd_auth(a):
    cfg = load(CFG, {})
    for k, label in (("client_key", "Client key"), ("client_secret", "Client secret"), ("redirect_uri", "Redirect URI (exactly as registered in the TikTok app)")):
        if not cfg.get(k):
            cfg[k] = input(f"{label}: ").strip()
    verifier = secrets.token_urlsafe(64)[:96]
    challenge = base64.urlsafe_b64encode(hashlib.sha256(verifier.encode()).digest()).decode().rstrip("=")
    st = secrets.token_urlsafe(12)
    url = "https://www.tiktok.com/v2/auth/authorize/?" + urllib.parse.urlencode({
        "client_key": cfg["client_key"], "scope": "user.info.basic,video.publish", "response_type": "code",
        "redirect_uri": cfg["redirect_uri"], "state": st, "code_challenge": challenge, "code_challenge_method": "S256"})
    print("\n1. Open this URL in a browser where you are logged in to the TikTok account and press Authorize:\n\n" + url)
    print("\n2. The browser then goes to your redirect URI (the page itself may show an error, that is fine).")
    back = input("3. Paste the FULL address from the browser's address bar here: ").strip()
    q = urllib.parse.parse_qs(urllib.parse.urlparse(back).query)
    if q.get("state", [""])[0] != st:
        sys.exit("State mismatch, start again.")
    if "code" not in q:
        sys.exit(f"No code in that URL: {q}")
    tok = token_call(cfg, {"grant_type": "authorization_code", "code": q["code"][0], "redirect_uri": cfg["redirect_uri"], "code_verifier": verifier})
    cfg["token"] = tok
    save(CFG, cfg)
    print("Logged in. Open id:", tok.get("open_id"), "scopes:", tok.get("scope"))


def token_call(cfg, data):
    r = requests.post(f"{API}/v2/oauth/token/", data={"client_key": cfg["client_key"], "client_secret": cfg["client_secret"], **data},
                      headers={"Content-Type": "application/x-www-form-urlencoded"}, timeout=30)
    j = r.json()
    if "access_token" not in j:
        sys.exit(f"Token error: {j}")
    now = time.time()
    j["expires_at"] = now + int(j.get("expires_in", 86400)) - 120
    j["refresh_expires_at"] = now + int(j.get("refresh_expires_in", 31536000)) - 3600
    return j


def access_token(cfg):
    t = cfg.get("token") or sys.exit("Not logged in: run `python3 tiktok_post.py auth` first.")
    if time.time() >= t["expires_at"]:
        if time.time() >= t["refresh_expires_at"]:
            sys.exit("Refresh token expired: run `auth` again.")
        t = token_call(cfg, {"grant_type": "refresh_token", "refresh_token": t["refresh_token"]})
        cfg["token"] = t
        save(CFG, cfg)
        log("token refreshed")
    return t["access_token"]


# ------------------------------------------------------------------ queue / slots
def story_id_num(vid):
    m = re.match(r"(\d+)-", vid)
    return int(m.group(1)) if m else -1


def queue(cfg, state):
    start = int(cfg.get("start_id", 107))
    out = []
    for p in sorted((REPO / "videos").glob("*-nl.mp4")):
        vid = p.stem
        if story_id_num(vid) >= start and vid not in state["posted"] and (REPO / "stories" / f"{vid}.json").exists():
            out.append(vid)
    return out


def due_slot(now, state):
    """Latest slot today that has started, is within GRACE, and has not been used yet."""
    today = now.strftime("%Y-%m-%d")
    for h, m in reversed(SLOTS):
        s = now.replace(hour=h, minute=m, second=0, microsecond=0)
        key = f"{today} {h:02d}:{m:02d}"
        if s <= now and now - s <= GRACE and key not in state["slots"]:
            return key
    return None


def caption(vid):
    d = json.loads((REPO / "stories" / f"{vid}.json").read_text())
    tags = " ".join(w for w in d.get("description", "").split() if w.startswith("#"))
    return (d["title"].strip() + "\n" + tags).strip()[:2200], d


# ------------------------------------------------------------------ posting
def post_video(cfg, vid, dry):
    cap, _ = caption(vid)
    path = REPO / "videos" / f"{vid}.mp4"
    size = path.stat().st_size
    tok = access_token(cfg)
    H = {"Authorization": f"Bearer {tok}", "Content-Type": "application/json; charset=UTF-8"}
    ci = requests.post(f"{API}/v2/post/publish/creator_info/query/", headers=H, timeout=30).json()
    if ci.get("error", {}).get("code") != "ok":
        raise RuntimeError(f"creator_info: {ci}")
    opts = ci["data"].get("privacy_level_options", [])
    want = cfg.get("privacy", "SELF_ONLY")
    priv = want if want in opts else ("SELF_ONLY" if "SELF_ONLY" in opts else opts[0])
    if priv != want:
        log(f"privacy {want} not allowed for this account/app (options {opts}), using {priv}")
    log(f"posting {vid} ({size / 1e6:.1f} MB) privacy={priv} caption={cap!r}")
    if dry:
        return "dry-run"
    body = {"post_info": {"title": cap, "privacy_level": priv, "disable_comment": False, "disable_duet": False, "disable_stitch": False,
                          "is_aigc": bool(cfg.get("is_aigc", False)), "video_cover_timestamp_ms": 1500},
            "source_info": {"source": "FILE_UPLOAD", "video_size": size, "chunk_size": size, "total_chunk_count": 1}}
    j = requests.post(f"{API}/v2/post/publish/video/init/", headers=H, json=body, timeout=60).json()
    if j.get("error", {}).get("code") != "ok":
        raise RuntimeError(f"init: {j}")
    pid, up = j["data"]["publish_id"], j["data"]["upload_url"]
    with open(path, "rb") as f:
        r = requests.put(up, data=f, headers={"Content-Type": "video/mp4", "Content-Length": str(size),
                                              "Content-Range": f"bytes 0-{size - 1}/{size}"}, timeout=600)
    if r.status_code not in (200, 201, 206):
        raise RuntimeError(f"upload {r.status_code}: {r.text[:300]}")
    for _ in range(30):
        time.sleep(10)
        s = requests.post(f"{API}/v2/post/publish/status/fetch/", headers=H, json={"publish_id": pid}, timeout=30).json()
        st = s.get("data", {}).get("status")
        log("status", st)
        if st == "PUBLISH_COMPLETE":
            return pid
        if st == "FAILED":
            raise RuntimeError(f"publish failed: {s}")
    log("still processing after 5 min; assuming it will finish")
    return pid


def cmd_run(a):
    cfg = load(CFG, {})
    if not cfg.get("token"):
        sys.exit("Not logged in (run `auth`).")
    state = load(STATE, {"posted": {}, "slots": {}})
    now = datetime.now(TZ)
    slot = due_slot(now, state)
    if a.now:
        slot = slot or f"manual {now.isoformat()}"
    if not slot:
        return log("no slot due")
    q = queue(cfg, state)
    if not q:
        return log("queue empty")
    vid = q[0]
    try:
        pid = post_video(cfg, vid, a.dry_run)
    except Exception as e:
        log("ERROR", e)
        sys.exit(1)                          # slot stays open, retried at the next cron run until GRACE has passed
    if a.dry_run:
        return
    state["posted"][vid] = {"publish_id": pid, "at": now.isoformat(), "slot": slot}
    state["slots"][slot] = vid
    save(STATE, state)
    log("done", vid)


def cmd_status(a):
    cfg = load(CFG, {})
    state = load(STATE, {"posted": {}, "slots": {}})
    t = cfg.get("token")
    print("logged in:", bool(t), "| privacy:", cfg.get("privacy", "SELF_ONLY"), "| start_id:", cfg.get("start_id", 107))
    if t:
        print("access token valid until", datetime.fromtimestamp(t["expires_at"], TZ), "| refresh valid until", datetime.fromtimestamp(t["refresh_expires_at"], TZ))
    print("posted:", list(state["posted"]))
    print("queue:", queue(cfg, state))
    print("slot due now:", due_slot(datetime.now(TZ), state))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    sp = ap.add_subparsers(dest="cmd", required=True)
    sp.add_parser("auth").set_defaults(f=cmd_auth)
    r = sp.add_parser("run"); r.add_argument("--dry-run", action="store_true"); r.add_argument("--now", action="store_true", help="post the next video immediately (for the review demo)"); r.set_defaults(f=cmd_run)
    sp.add_parser("status").set_defaults(f=cmd_status)
    a = ap.parse_args()
    a.f(a)
