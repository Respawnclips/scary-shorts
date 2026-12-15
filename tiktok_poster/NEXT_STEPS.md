# Wat nog moet gebeuren (stand 15 dec 2026)

## Al klaar
- [x] Script `tiktok_poster/tiktok_post.py` (auth, run, run --now, status) + `run.sh` + README
- [x] GitHub Pages aan (main, /docs): terms, privacy, callback, verificatiebestand
- [x] URL-prefix `https://respawnclips.github.io/scary-shorts/` geverifieerd bij TikTok
- [x] Intro-clip voor de demo (15 s, 3 titelkaarten)

## Nog te doen
1. TikTok-app afmaken op developers.tiktok.com: naam, icoon 1024x1024, beschrijving, Terms-URL, Privacy-URL
   - Login Kit (Web), Redirect URI `https://respawnclips.github.io/scary-shorts/callback/` (met slash)
   - Content Posting API + Direct Post; scopes `user.info.basic`, `video.publish`; overbodige producten/scopes weghalen
   - Client key en Client secret noteren (niet delen)
2. Sandbox aan, eigen account als Target user
3. Op een computer met Python: `git pull`, `pip3 install requests --break-system-packages`, `python3 tiktok_poster/tiktok_post.py auth`
4. Demo opnemen (Win+G of OBS, 1,5-2 min, mp4 < 50 MB): website (adresbalk zichtbaar) -> auth -> TikTok-toestemmingsscherm met beide scopes -> callback-pagina -> `run --now` -> privé-video in TikTok-app. Intro-clip vooraan.
5. Review indienen met de beschrijvingstekst (zie gesprek / hieronder) en de demo
6. Na goedkeuring: `"privacy": "PUBLIC_TO_EVERYONE"` in `tiktok_poster/.tiktok.json` op de Pi, cron `*/10 * * * * .../tiktok_poster/run.sh`
7. Metricool-TikTokposts van 15 dec verwijderen om dubbele posts te voorkomen

## Beschrijving voor het reviewformulier
Respawn Clips Poster is a personal tool that uploads our own original animated short videos to our own TikTok account (@respawn.clips50) on a fixed schedule. It is used only by the account owner, not by other users.

Login Kit (scope user.info.basic): the owner authorizes the app once on the TikTok login page. The resulting token is used only to identify the connected account.

Content Posting API, Direct Post (scope video.publish): a script on the owner's own computer uploads a finished video file (FILE_UPLOAD) with a title and hashtags to the owner's account. It first queries creator info to check the allowed privacy levels. Until the app is approved, videos are posted as private (SELF_ONLY); afterwards the owner chooses the privacy level. Comments, duet and stitch stay enabled.

The app does not read, store or share data of other TikTok users.
