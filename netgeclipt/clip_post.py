#!/usr/bin/env python3
"""Schedules clips on the TikTok account netgeclipt through Buffer. Separate from the horror videos.

A clip is two files in netgeclipt/videos/: <name>.mp4 and <name>.txt (the full caption). Clips go out in name order.

  setup            one-time: finds the netgeclipt channel, reusing the Buffer key of tiktok_poster
  run [--dry-run]  cron entry point
  status           what is scheduled and waiting (no API calls)
  retry <name>     puts a clip that failed on TikTok back in the queue
"""
import argparse, re, sys
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "tiktok_poster"))
import buffer_post as bp

ACCOUNT = "netgeclipt"
HORROR_CFG = bp.CFG
bp.REPO = HERE                       # bp uploads REPO/videos/<name>.mp4
bp.CFG = HERE / ".buffer.json"
bp.STATE = HERE / "buffer_posted.json"
bp.LOCK = HERE / ".buffer.lock"
bp.SLOTS = [(12, 30), (17, 0), (21, 0)]


def caption(name):
    return (HERE / "videos" / f"{name}.txt").read_text(encoding="utf-8").strip()


def queue(cfg, posted):
    """Complete clips not scheduled yet. Skips captions Buffer would refuse, and duplicate first lines:
    bp recognises posts by their first line, so a duplicate would be taken for already posted."""
    out = []
    seen = {}
    for p in sorted((HERE / "videos").glob("*.mp4")):
        if not p.with_suffix(".txt").exists():
            continue
        text = caption(p.stem)
        first = bp.title_of(text)
        if not first or len(re.findall(r"#\w+", text)) > bp.MAX_TAGS:
            bp.log(f"SKIPPED {p.stem}: caption is empty or has more than {bp.MAX_TAGS} hashtags")
        elif first in seen:
            bp.log(f"SKIPPED {p.stem}: same first line as {seen[first]}")
        else:
            seen[first] = p.stem
            if p.stem not in posted:
                out.append(p.stem)
    return out


bp.caption, bp.queue = caption, queue


def cmd_setup(a):
    horror = bp.load(HORROR_CFG, {})
    key = horror.get("api_key")
    if not key:
        sys.exit("No Buffer key found. Run `python3 tiktok_poster/buffer_post.py setup` first.")
    seen = []
    for org in bp.gql(key, "query { account { organizations { id name } } }")["account"]["organizations"]:
        q = "query($org: OrganizationId!) { channels(input: {organizationId: $org}) { id name service isDisconnected isLocked } }"
        for c in bp.gql(key, q, {"org": org["id"]})["channels"]:
            if c["service"] != "tiktok":
                continue
            seen.append(c["name"])
            if c["name"].lower().lstrip("@") != ACCOUNT:
                continue
            if c["id"] == horror.get("channel_id"):
                sys.exit("The horror videos are set to this channel. Nothing changed.")
            if c["isDisconnected"] or c["isLocked"]:
                sys.exit(f"{c['name']} is disconnected or locked in Buffer.")
            bp.save(bp.CFG, dict(api_key=key, organization_id=org["id"], channel_id=c["id"], channel_name=c["name"]))
            return print(f"Ready. Clips go to {c['name']}; horror videos stay on {horror.get('channel_name')}.")
    sys.exit(f"No TikTok channel named {ACCOUNT} in Buffer. Found: {', '.join(seen) or 'none'}")


def cmd_status(a):
    cfg, posted, now = bp.load(bp.CFG, {}), bp.load_state()["posted"], datetime.now(bp.TZ)
    print("TikTok account:", cfg.get("channel_name", "not set up"))
    for n, p in posted.items():
        due = bp.parse(p["due"]).astimezone(bp.TZ)
        if p.get("failed") or due > now:
            print(f"  {due:%a %d %b %H:%M}  {n}{'  FAILED' if p.get('failed') else ''}")
    print("waiting:", ", ".join(queue(cfg, posted)) or "nothing")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    sp.add_parser("setup").set_defaults(f=cmd_setup)
    r = sp.add_parser("run"); r.add_argument("--dry-run", action="store_true"); r.set_defaults(f=bp.cmd_run)
    sp.add_parser("status").set_defaults(f=cmd_status)
    t = sp.add_parser("retry"); t.add_argument("id"); t.set_defaults(f=bp.cmd_retry)
    a = ap.parse_args()
    try:
        a.f(a)
    except bp.BufferError as e:
        sys.exit(f"Buffer: {e}")
