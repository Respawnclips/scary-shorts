#!/bin/bash
# cron: */10 * * * * /home/pi/scary-shorts/tiktok_poster/run.sh >> /home/pi/tiktok_post.log 2>&1
cd "$(dirname "$0")/.." || exit 1
git pull -q --ff-only origin main
exec python3 tiktok_poster/tiktok_post.py run
