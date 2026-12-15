# TikTok auto-poster (free, Raspberry Pi)

Posts the Dutch videos (`videos/<id>-nl.mp4`) to TikTok at 10:00, 15:00 and 20:30 (Europe/Amsterdam), in id order, using the
title and hashtags from `stories/<id>-nl.json`. Same idea as the YouTube poster. Does not touch `poster/`.

## One-time setup
1. Go to https://developers.tiktok.com, log in with the TikTok account, **Manage apps → Create app** (type: Web).
2. Add products **Login Kit** and **Content Posting API** (enable **Direct Post**). Scopes: `user.info.basic`, `video.publish`.
3. Redirect URI: `https://respawnclips.github.io/scary-shorts/callback/` (page is in `docs/callback/`; enable GitHub Pages with source `main` / `docs`). It only has to match exactly;
   the page may show an error, you just copy the address afterwards. Add your own TikTok account as a **Target user** (sandbox/test user) while the app is unaudited.
4. App review: TikTok wants an app name, icon, description, a Terms and Privacy URL (a simple GitHub Pages page is fine) and a demo video of the flow.
   Submit it for review (needs the Content Posting API "Direct Post" audit). Weeks. Until then posts can only be **private** (`SELF_ONLY`).
5. On the Pi:
   ```
   cd ~/scary-shorts && git pull
   pip3 install requests --break-system-packages
   python3 tiktok_poster/tiktok_post.py auth      # asks client key, secret, redirect URI, then does the login
   python3 tiktok_poster/tiktok_post.py status
   python3 tiktok_poster/tiktok_post.py run --dry-run
   crontab -e   →   */10 * * * * /home/pi/scary-shorts/tiktok_poster/run.sh >> /home/pi/tiktok_post.log 2>&1
   ```

## Before and after the audit
- Unaudited: videos arrive in your TikTok as **private**. Open TikTok, tap the video, set it to public (one tap each).
- After approval: put `"privacy": "PUBLIC_TO_EVERYONE"` in `tiktok_poster/.tiktok.json`. Fully automatic from then on.
- `"start_id"` (default 107) is the first video that may be posted. `"is_aigc": false` keeps the AI label off, as before.

## Notes
- Remove the three Metricool TikTok posts of 15 Dec if you do not want duplicates once this runs.
- A slot more than 3 hours late is skipped, so the Pi never posts a pile-up after being offline.
- Tokens: access token 24 h (refreshed automatically), refresh token 365 days (then run `auth` again).
