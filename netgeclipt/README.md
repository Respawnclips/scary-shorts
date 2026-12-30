# Clips plaatsen op netgeclipt

Los van de horrorvideo's. Zet `videos/<naam>.mp4` en `videos/<naam>.txt` (het bijschrift, hoogstens 5 hashtags) op `main`.
De Pi plant ze via Buffer in om 12:30, 17:00 en 21:00. Deze repo is openbaar: zet hier alleen goedgekeurde clips in.

Eenmalig op de Pi:
```
cd ~/scary-shorts && git pull
python3 netgeclipt/clip_post.py setup
crontab -e   →   5-59/10 * * * * cd /home/pi/scary-shorts && python3 netgeclipt/clip_post.py run >> /home/pi/netgeclipt.log 2>&1
```
Pas `/home/pi` aan als je gebruikersnaam anders is. De bestaande regel voor `tiktok_poster/run.sh` blijft staan; die haalt ook nieuwe clips op.
