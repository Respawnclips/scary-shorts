# TikToks automatisch plaatsen (gratis, Raspberry Pi)

De Pi zet de Nederlandse video's (`videos/<id>-nl.mp4`) klaar in Buffer en Buffer plaatst ze openbaar op TikTok, elke dag om
10:00, 15:00 en 20:30. Titel en hashtags komen uit `stories/<id>-nl.json`. `poster/` (YouTube) blijft ongemoeid.

Er staan steeds 9 video's klaar, dus de Pi mag tot drie dagen uit staan. Het begint bij 085 (Black Bart), de eerste die
Metricool op 7 december weigerde.

## Eenmalig instellen
1. Maak een gratis account op https://buffer.com en koppel daar je TikTok-account.
2. Maak een sleutel: https://publish.buffer.com/settings/api → **Personal Access** → **+ New Key**. Laat alle vinkjes staan en
   kies **1 year** (standaard is 30 dagen, dan stopt het plaatsen na een maand).
3. Op de Pi:
   ```
   cd ~/scary-shorts && git pull
   pip3 install requests --break-system-packages
   python3 tiktok_poster/buffer_post.py setup          # plak de sleutel
   python3 tiktok_poster/buffer_post.py run --dry-run  # laat zien wat er ingepland wordt
   python3 tiktok_poster/buffer_post.py run            # plant echt in
   crontab -e   →   */10 * * * * /home/pi/scary-shorts/tiktok_poster/run.sh >> /home/pi/tiktok_post.log 2>&1
   ```
   Pas `/home/pi` aan als je gebruikersnaam op de Pi anders is.
4. Haal TikTok uit de dagelijkse Metricool-planning, anders verschijnen video's dubbel zodra het Metricool-tegoed is ververst.

## Handig om te weten
- `status` laat zien wat er klaarstaat en hoeveel er wacht. Aanpassen of weghalen doe je in Buffer.
- Alleen video's in de nieuwe tekenstijl gaan online: video's die na 30 december 2026 14:13 op `main` zijn gezet. De rest wacht tot die opnieuw gemaakt is.
- Voorrang: zet het id van een video in `now.txt` (één per regel). De Pi plaatst hem dan binnen ongeveer een kwartier, vóór de wachtrij, en maar één keer. Met een tijd erachter (`<id> 2026-12-31T12:27`) komt hij op dat moment online.
- Weggehaald in Buffer en toch nog plaatsen? `requeue` zet ze terug in de rij. Wat al online staat, blijft geplaatst.
- Mislukt een video op TikTok, dan staat dat in het log en in `status`. `retry <id>` probeert hem opnieuw.
- Na een fout wacht het script drie uur, omdat gratis Buffer 1000 verzoeken per 30 dagen toestaat.
- Buffer staat 5 hashtags toe op TikTok: het script houdt de eerste vier en `#foryou`.
- In `.buffer.json` kun je `"start_id"` (eerste video) en `"ahead"` (aantal vooruit, hoogstens 10) zetten.

## Waarom niet rechtstreeks via TikTok
`tiktok_post.py` gebruikt een eigen TikTok-app. Zonder goedkeuring plaatst die alleen privé, en TikTok keurt apps voor
[privé- of persoonlijk gebruik](https://developers.tiktok.com/docs/en/app-review-guidelines) en
[hulpmiddelen voor je eigen account](https://developers.tiktok.com/docs/en/content-sharing-guidelines) niet goed. `run.sh` gebruikt het script niet meer.
