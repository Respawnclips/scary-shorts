# scary-shorts

Daily animated folklore Shorts.

- `setup.sh` – installs the voice model and packages
- `toon.py` – cartoon drawing helpers (SVG)
- `look.py` – picture engine: camera, light, shading, bloom, colour grade, captions (automatic for every story)
- `stories/<id>.json` + `stories/<id>.py` – script and scenes for one story
- `make_short.py stories/<id>.json` – renders `videos/<id>.mp4` (`--preview` writes a contact sheet to `work/<id>/sheet.jpg`)
- `make_short.py stories/<id>.json --sound-only` – new voice files in `tts/<id>/`, same picture: replaces only the sound (seconds instead of minutes)
- `USED.md` – legends already used

## Animated characters ("actor" scenes)
Main characters must be rigged and animated, not static drawings. In a scene dict add
`actor=dict(box=(x0, y0, x1, y1), fn=lambda ts, t: <svg string>)`: `fn` is called every frame (`ts` = seconds since the scene
started, `t` = global time) and its SVG is drawn on top of `mid` and under `fg` (so trees/bars/windows in `fg` can hide it).
Rigs live in toon.py: `human(...)` (stand/walk/run/scared/reach/point, expressions, lantern) and `clown(...)` (walk/wave/face).
Both are skeletons made of nested transforms; copy their pattern for any new creature (ghost, beast, witch...).
Keep `box` as small as the character's movement allows (render cost). Per scene you can also set `"focus": [fx, fy]` (where the
close-up shots look, 0-1) and `"fog": false` (for interiors / extreme close-ups). See stories/005-phantom-clowns.py.

## Picture quality rules (these win over older instructions)
- Captions sit at 70% of the height, 1-3 words at a time. Keep faces in the upper half of the shot, never behind the caption. For small figures the caption moves up by itself; if a face is still covered, set `"cap": 0.5` on that scene in the story JSON.
  `--preview` shows the wide shot and the close-up of every scene exactly as in the video: check both.
- The engine gives shading, rim light, bloom, depth of field and paper texture by itself. The light comes from the scene's `glow` layer:
  give every scene one clear light source (moon, lamp, window, fire) on one side of the character.
- New creatures go in `beasts.py` (add the name to `__all__`). Build them with its helpers: `sh()` (shaded shape with fur, scale or bark texture), `fur()`, `limb()`, `eye()`, `teeth()`, `hand()`, `gface()`, `folds()`. The animals and monsters there are the quality bar.
- New rigs must be as detailed as `human()` and `kuchisake()` in toon.py. Copy how they do it:
  - a shaped head (forehead, cheeks, chin), never a plain circle or oval; heads a bit bigger than life
  - eyes with white, iris, pupil, light dot and a thick upper lid; eyebrows, nose, shadow under the eyes
  - hands with fingers, shoes with soles, joints that overlap in round caps
  - clothes or fur with folds, buttons, seams or tufts, and a darker side (`tint(col, -.3)`) plus one light streak (`tint(col, .2)`)
  - a soft shadow ellipse on the ground under the feet
  - body parts connect: no floating heads or limbs
- Backgrounds: at least three depths (sky, far silhouettes, near place) with details that belong to that country and time.
  Wrap big flat shapes in `texture(...)`. Do not reuse one background for more than two scenes of a story.
- `JOBS=1 python3 make_short.py ...` limits the render to one worker (default: one per CPU core). A 40 s Short needs roughly 10 CPU minutes and 3-6 GB of memory,
  so render one video at a time.

## Top style (every new video from 159 on)
Aimane chose this after seeing `stories/158-el-silbon-nl.py` + `silbon_rig.py`. That video is the quality bar: open it, copy its way of working. One video per night, made with care, instead of three quick ones.
- **Character**: write a new rig per story in its own file `<name>_rig.py`, shaded with `sh()` / `seg()`, a face with real bone structure, separate fingers (`claw()`), torn cloth (`folds()`, zigzag hem), props with texture.
- **Movement**: place hands and feet with `ik()`, never swing whole limbs from the hip. Walking feet stay planted: move `x` at exactly the speed of the stance foot (see `STEP`). Every action eases in and out (`ease()`); cloth, hair and props follow a moment later (same sine, later phase); the figure breathes, blinks and looks somewhere. No camera shake.
- **Landscape**: no flat colour fields and no outlines on the background. Use `sky`, `streaks`, `bigmoon`, blurred far silhouettes, `mist`, `meadow` (or an equal for sea, forest, town), a sharp middle object and a moving front row (`wind_grass` or an equal). Trees, buildings and plants must belong to the country.
- **Staging**: each scene its own colour mood and light source; something small and wrong in the distance in scene 1; one scene where the monster looms behind the victim; an ending that looks at the viewer.
- **Check**: `--preview`, then look at full-size frames, at 8 frames in a row of every walk, and at the last second of every scene (nobody half out of the picture). Captions never on a face: set `"cap"` per scene (0.81 low, 0.15 above a window).
- **Sound effects (required)**: what the viewer sees or hears about must be heard. Fill `"sfx"` in the story JSON with 10-25 events from `sfx.py` (its header explains the keys; write a new function there when a story needs another sound) and leave room for the most important sound with `"lead"`, `"pauses"` and `"tail"`. Best example: `stories/159-el-silbon-fluit-nl.json`.
  - The sound that belongs to the monster comes in the first two seconds, alone in one pause halfway, and once more after the last question.
  - Steps follow the walk cycle: `"grid"` = 0.75 / speed of the walk. Use `far` and `pan` for distance and direction. One quiet background per scene (wind, crickets, fire).
  - Never cover the voice: loud effects go in the pauses. No sudden screams at full volume. The EN and NL version get the same events.
- **Render** with `HQ=1` (sharper file, about 35 MB).
