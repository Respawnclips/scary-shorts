#!/usr/bin/env python3
"""Dark-documentary style Short (80-90 s): one phrase = one picture, word-group captions, drone sound design.

Usage: python3 make_docu.py stories/<id>.json [--preview]
Story JSON: id, title, description, lines[{say, cap ("a|b|c" = caption phrases), pause}],
  shots[{scene, line, frac, off?, move?, focus?, dur?}], hits[[line, frac]], foley{...}, drone_from [line, frac].
Scenes: stories/<id>.py exporting SCENES (same layer/actor format as make_short.py).
Output: videos/<id>.mp4 (1080x1920, 30 fps).
"""
import importlib.util, json, os, subprocess, sys, zlib
import numpy as np
import soundfile as sf
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from scipy import signal

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import make_short as ms
W, H, FPS, SR, CW, CH = ms.W, ms.H, ms.FPS, ms.SR, ms.CW, ms.CH
FONT = f"{HERE}/fonts/EBGaramond-800.ttf"
CAP_Y = 0.62                      # caption centre, fraction of frame height
BASE = 1.10                       # base zoom (crops the outer ~9% of the scene canvas)
DEPTH = {"bg": 0.25, "mid": 0.6, "glow": 0.6, "fg": 1.0}


def ease_out(p): return 1 - (1 - p) ** 3
def smooth(p): return p * p * (3 - 2 * p)


# ---------------- timeline + voice ----------------
def load_line(path):
    a, sr0 = sf.read(path, dtype="float32")
    if a.ndim > 1: a = a.mean(1)
    idx = np.where(np.abs(a) > 0.012)[0]                     # trim silence so the pauses in the JSON are exact
    if len(idx): a = a[max(0, idx[0] - int(0.02 * sr0)): idx[-1] + int(0.05 * sr0)]
    m = int(round(len(a) * SR / sr0))
    return np.interp(np.linspace(0, len(a) - 1, m), np.arange(len(a)), a).astype(np.float32)


def build_voice(story, tts):
    chunks, times, t = [np.zeros(int(0.12 * SR), np.float32)], [], 0.12
    for i, ln in enumerate(story["lines"]):
        a = ms._fx(load_line(f"{tts}/{i:02d}.wav"), echo=False)
        d = len(a) / SR
        times.append((t, t + d))
        chunks += [a, np.zeros(int(ln["pause"] * SR), np.float32)]
        t += d + ln["pause"]
    return np.concatenate(chunks), times, t


# ---------------- sound design ----------------
def brown(n, rng):
    x = np.cumsum(rng.standard_normal(n)); x -= np.linspace(x[0], x[-1], n)
    return x / (np.max(np.abs(x)) + 1e-9)


def lowpass(x, fc, order=2):
    sos = signal.butter(order, fc / (SR / 2), "low", output="sos"); return signal.sosfilt(sos, x)


def highpass(x, fc, order=2):
    sos = signal.butter(order, fc / (SR / 2), "high", output="sos"); return signal.sosfilt(sos, x)


def bandpass(x, lo, hi, order=2):
    sos = signal.butter(order, [lo / (SR / 2), hi / (SR / 2)], "band", output="sos"); return signal.sosfilt(sos, x)


def add(buf, i, seg, gain=1.0):
    i = int(i * SR) if isinstance(i, float) else i
    if i >= len(buf): return
    seg = seg[: len(buf) - i] if i >= 0 else seg[-i:]
    i = max(i, 0); buf[i:i + len(seg)] += seg * gain


def docu_audio(voice, D, T, story, seed):
    """Drone + hits + foley + soft cut sounds. T(line, frac) -> seconds."""
    n = len(voice); t = np.arange(n) / SR; rng = np.random.default_rng(seed)
    # --- voice activity (smoothed) for ducking
    env = np.abs(voice); env = lowpass(env, 6, 1); env = np.clip(env / (np.percentile(env, 95) + 1e-9), 0, 1)
    speaking = np.clip(env * 4, 0, 1)
    # --- drone: 55/82/110 Hz, each doubled with a 0.5 Hz offset (slow beating), plus brown noise
    drone = np.zeros(n)
    for f, a in ((55, 1.0), (82.41, 0.5), (110, 0.28)):
        for off in (0.0, 0.5):
            drone += a * np.sin(2 * np.pi * (f + off) * t + rng.random() * 6.28)
    drone += 0.55 * lowpass(brown(n, rng), 200, 2)
    drone *= 0.8 + 0.2 * np.sin(2 * np.pi * 0.07 * t)
    d0 = T(*story["drone_from"])
    drone *= np.clip((t - d0) / 1.6, 0, 1)
    gain = 0.062 + 0.045 * (1 - speaking)                      # ~9 dB under the voice while speaking, louder in the gaps
    drone *= gain
    # hits: riser, a short silence, then a deep boom and a harsher drone
    hit_t = [T(*h) for h in story.get("hits", [])]
    dip = np.ones(n); boost = np.zeros(n); sfx = np.zeros(n)
    for ht in hit_t:
        a = ht - 0.62; b = ht - 0.12
        L = int((b - a) * SR); x = highpass(rng.standard_normal(L), 400) * np.linspace(0, 1, L) ** 2.2
        add(sfx, a, x * 0.14)
        dip[int((ht - 0.12) * SR): int(ht * SR)] = 0.0
        xx = np.arange(int(2.2 * SR)) / SR
        boom = np.sin(2 * np.pi * (46 - 9 * np.minimum(xx, 1) ) * xx) * np.exp(-xx / 0.9) + 0.5 * lowpass(rng.standard_normal(len(xx)), 140) * np.exp(-xx / 0.18) * 3
        add(sfx, ht, boom * 0.62)
        boost[int(ht * SR): int((ht + 2.2) * SR)] += np.exp(-np.arange(min(int(2.2 * SR), n - int(ht * SR))) / SR / 0.9)[: max(0, min(int(2.2 * SR), n - int(ht * SR)))]
    dip = lowpass(dip, 30, 1); dip = np.clip(dip, 0, 1)
    drone = drone * dip * (1 + 0.8 * np.clip(boost, 0, 1))
    # reverb: a big dark room (synthetic decaying-noise impulse response)
    L = int(2.4 * SR); ir = rng.standard_normal(L) * np.exp(-np.arange(L) / SR / 0.8); ir = lowpass(ir, 900, 1)
    ir[0] = 0; drone = drone * 0.7 + signal.fftconvolve(drone, ir * 0.05, mode="full")[:n] * 0.9
    # --- foley
    fo = np.zeros(n)
    f = story.get("foley", {})
    if "match" in f:                                            # strike + flame hiss
        s0 = f["match"]
        x = highpass(rng.standard_normal(int(0.16 * SR)), 2500) * np.exp(-np.arange(int(0.16 * SR)) / SR / 0.035)
        add(fo, s0, x * 0.5)
        L2 = int(2.2 * SR); x = bandpass(rng.standard_normal(L2), 900, 4200) * np.minimum(1, np.arange(L2) / SR / 0.1) * np.exp(-np.arange(L2) / SR / 1.3)
        add(fo, s0 + 0.12, x * 0.16)
    for tk in f.get("ticks", []):                               # soft clicks (globe stops)
        xx = np.arange(int(0.12 * SR)) / SR
        add(fo, float(tk), (np.sin(2 * np.pi * 1450 * xx) * np.exp(-xx / 0.012) + 0.5 * np.sin(2 * np.pi * 620 * xx) * np.exp(-xx / 0.03)) * 0.16)
    for ft in f.get("clink", []):                               # spoon against a bowl
        xx = np.arange(int(0.5 * SR)) / SR; tt = T(*ft)
        add(fo, tt, (np.sin(2 * np.pi * 3830 * xx) + 0.6 * np.sin(2 * np.pi * 5290 * xx)) * np.exp(-xx / 0.09) * 0.07)
    for st in f.get("steps", []):                               # footsteps in snow
        t0, cnt = T(*st[:2]), st[2]
        for k in range(cnt):
            L3 = int(0.12 * SR); x = bandpass(rng.standard_normal(L3), 300, 2200) * np.exp(-np.arange(L3) / SR / 0.04)
            add(fo, t0 + k * 0.52 + rng.uniform(-0.02, 0.02), x * 0.2)
    for pt in f.get("planes", []):                              # engines passing low overhead
        t0, dur = T(*pt[:2]), pt[2]; L4 = int(dur * SR); xx = np.arange(L4) / SR
        sw = np.sin(np.pi * xx / dur) ** 2
        x = lowpass(rng.standard_normal(L4), 260) * (0.7 + 0.3 * np.sin(2 * np.pi * 38 * xx)) * sw
        x += 0.5 * np.sin(2 * np.pi * (88 + 14 * xx / dur) * xx) * sw
        add(fo, t0, x * 0.2)
    # --- soft low thud on ordinary cuts, barely audible
    cuts = story.get("_cuts", [])
    for c in cuts:
        L5 = int(0.22 * SR); x = lowpass(rng.standard_normal(L5), 220) * np.exp(-np.arange(L5) / SR / 0.06)
        add(fo, c, x * 0.045)
    mix = voice * 0.95 + drone + sfx + fo
    return mix / max(1.0, np.max(np.abs(mix)) / 0.97)


# ---------------- captions ----------------
_cap_cache = {}
def cap_img(text):
    if text in _cap_cache: return _cap_cache[text]
    size = 100
    tmp = ImageDraw.Draw(Image.new("L", (1, 1)))
    f = ImageFont.truetype(FONT, size)
    while tmp.textlength(text, font=f) > W - 150 and size > 50:
        size -= 4; f = ImageFont.truetype(FONT, size)
    x0, y0, x1, y1 = tmp.textbbox((0, 0), text, font=f)
    pad = 36
    img = Image.new("RGBA", (int(x1 - x0) + pad * 2, int(y1 - y0) + pad * 2), (0, 0, 0, 0))
    sh = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).text((pad - x0 + 3, pad - y0 + 6), text, font=f, fill=(0, 0, 0, 215))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6)))
    ImageDraw.Draw(img).text((pad - x0, pad - y0), text, font=f, fill=(255, 255, 255, 255))
    _cap_cache[text] = img
    return img


def caption_track(story, times):
    """[(start, end, text)] - phrases split on '|', timed in proportion to their length, hidden in the silences."""
    out = []
    for ln, (a, b) in zip(story["lines"], times):
        ph = [p.strip() for p in ln["cap"].split("|") if p.strip()]
        if not ph: continue
        w = np.array([len(p) + 2 for p in ph], float); cum = np.concatenate([[0], np.cumsum(w)]) / w.sum()
        for p, c0, c1 in zip(ph, cum[:-1], cum[1:]):
            out.append((a + (b - a) * c0, a + (b - a) * c1 + (0.0 if c1 < 1 else 0.06), p))
    return out


# ---------------- camera ----------------
def camera(move, p, ts, dur):
    """-> (zoom factor relative to BASE, pan dx in scene px, pan dy). p = progress 0..1, ts = seconds in shot."""
    if move == "push":   return 1.0 + 0.06 * smooth(p), 0, 0
    if move == "push2":  return 1.0 + 0.12 * smooth(p), 0, 0
    if move == "pull":   return 1.15 - 0.15 * smooth(p), 0, 0
    if move == "pull2":  return 1.30 - 0.30 * smooth(p), 0, 0
    if move == "fast":   return 1.0 + 0.25 * ease_out(min(1, ts / 0.3)) + 0.03 * p, 0, 0
    if move == "slideR": return 1.04 + 0.02 * p, -300 * (1 - ease_out(min(1, ts / 0.5))) + 25 * p, 0
    if move == "slideL": return 1.04 + 0.02 * p, 300 * (1 - ease_out(min(1, ts / 0.5))) - 25 * p, 0
    if move == "rise":   return 1.05 + 0.03 * p, 0, 160 * (1 - ease_out(min(1, ts / 0.6)))
    return 1.0 + 0.015 * p, 0, 0                                              # hold


def vignette():
    yy, xx = np.mgrid[0:H, 0:W]
    v = np.clip(((xx - W / 2) / (W * 0.72)) ** 2 + ((yy - H / 2) / (H * 0.68)) ** 2, 0, 1)
    arr = np.zeros((H, W, 4), np.uint8); arr[..., 0], arr[..., 1], arr[..., 2] = 6, 5, 8
    arr[..., 3] = (v ** 1.5 * 150).astype(np.uint8)                          # edges about a third darker
    return Image.fromarray(arr, "RGBA")


def main():
    src = sys.argv[1]; preview = "--preview" in sys.argv
    story = json.load(open(src)); sid = story["id"]
    seed = zlib.crc32(sid.encode()) % 10_000
    work = f"{HERE}/work/{sid}"; os.makedirs(work, exist_ok=True); os.makedirs(f"{HERE}/videos", exist_ok=True)
    spec = importlib.util.spec_from_file_location("scenes", src[:-5] + ".py")
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    scenes = mod.SCENES
    shots = story["shots"]
    names = sorted({s["scene"] for s in shots if s["scene"] != "black"})
    layers = ms.render_layers({k: scenes[k] for k in names}, work)
    actors = ms.ActorRenderer() if any("actor" in scenes[k] for k in names) else None

    voice, times, D = build_voice(story, f"{HERE}/tts/{sid}")
    D += 0.1
    T = lambda line, frac=0.0: times[line][0] + frac * (times[line][1] - times[line][0])
    starts = [T(s["line"], s.get("frac", 0.0)) + s.get("off", 0.0) for s in shots]
    starts[0] = 0.0
    ends = starts[1:] + [D]
    for i in range(1, len(starts)): assert starts[i] > starts[i - 1], f"shot {i} ({shots[i]['scene']}) starts before previous"
    print(f"{len(shots)} shots, {D:.1f}s, avg {D / len(shots):.2f}s/shot")

    if preview:
        tiles = []
        for i, s in enumerate(shots):
            if s["scene"] == "black": im = Image.new("RGB", (W, H))
            else:
                L = layers[s["scene"]]; im = L["bg"].copy()
                for k in ("mid", "glow", "fg"):
                    lay = L[k]
                    if k == "mid" and "actor" in scenes[s["scene"]]:
                        a = scenes[s["scene"]]["actor"]; lay = lay.copy()
                        lay.alpha_composite(actors.draw(a, s.get("ts", 1.2), 1.2), a["box"][:2])
                    im.alpha_composite(lay)
                m = int(CW * (1 - 1 / BASE) / 2); mh = int(CH * (1 - 1 / BASE) / 2)
                im = im.crop((m, mh, CW - m, CH - mh)).resize((W, H)).convert("RGBA")
                im.alpha_composite(vignette()); im = im.convert("RGB")
            tl = im.resize((270, 480)); ImageDraw.Draw(tl).text((6, 4), f"{i} {s['scene']} {starts[i]:.1f}s", fill=(255, 255, 0))
            tiles.append(tl)
        cols = 8; rows = (len(tiles) + cols - 1) // cols
        sheet = Image.new("RGB", (270 * cols, 480 * rows))
        for i, tl in enumerate(tiles): sheet.paste(tl, (270 * (i % cols), 480 * (i // cols)))
        sheet.save(f"{work}/sheet.jpg", quality=84); print("sheet:", f"{work}/sheet.jpg"); return

    story["_cuts"] = [s for s, sh in zip(starts[1:], shots[1:]) if sh["scene"] != "black"]
    mix = docu_audio(voice, D, T, story, seed)
    sf.write(f"{work}/audio.wav", mix, SR)
    caps = caption_track(story, times)
    vig = vignette(); black = Image.new("RGBA", (W, H), (0, 0, 0, 255))
    prng = np.random.default_rng(seed + 5)
    motes = [(prng.random() * W, prng.random() * H, prng.uniform(-8, 8), prng.uniform(-16, -4), prng.uniform(1.5, 3.8), prng.random() * 6.28) for _ in range(26)]
    grain = [(prng.standard_normal((H, W)) * 2.2).astype(np.int16) for _ in range(6)]
    mark = max(1, int(1.2 * FPS))

    def shot_img(si, t):
        sh = shots[si]; a, b = starts[si], ends[si]; ts = t - a; p = min(1.0, ts / max(0.01, b - a))
        if sh["scene"] == "black":
            return black.copy()
        L = layers[sh["scene"]]; sc = scenes[sh["scene"]]
        z, ddx, ddy = camera(sh.get("move", "push"), p, ts, b - a); Z = BASE * z
        fx, fy = sh.get("focus", sc.get("focus", (0.5, 0.5)))
        cw, chh = CW / Z, CH / Z
        wgt = min(1.0, (z - 1.0) / 0.18)                                           # zoom toward the focus point
        cxn = CW / 2 + (fx * CW - CW / 2) * 0.7 * wgt; cyn = CH / 2 + (fy * CH - CH / 2) * 0.7 * wgt
        cx0 = min(max(cxn - cw / 2, 0), CW - cw); cy0 = min(max(cyn - chh / 2, 0), CH - chh)
        img = None
        for name in ("bg", "mid", "glow", "fg"):
            dp = DEPTH[name]; srcim = L[name]
            if name == "mid" and "actor" in sc:
                srcim = srcim.copy(); srcim.alpha_composite(actors.draw(sc["actor"], ts, t), sc["actor"]["box"][:2])
            ox = min(max(cx0 + ddx * dp, 0), CW - cw); oy = min(max(cy0 + ddy * dp, 0), CH - chh)
            c = srcim.resize((W, H), Image.BICUBIC, box=(ox, oy, ox + cw, oy + chh))
            if name == "glow":
                pulse = 0.82 + 0.18 * np.sin(2 * np.pi * t / 2.0)                  # glow pulse, one cycle per 2 s
                c.putalpha(c.getchannel("A").point(lambda v: int(v * pulse)))
            img = c if img is None else (img.alpha_composite(c) or img)
        if not sh.get("nodust"):
            dr = ImageDraw.Draw(img, "RGBA")                                        # slow dust
            for mx, my, vx, vy, mr, ph in motes:
                x, y = (mx + vx * t) % W, (my + vy * t) % H
                dr.ellipse((x - mr, y - mr, x + mr, y + mr), fill=(225, 225, 215, int(45 + 40 * np.sin(t * 1.1 + ph))))
        img.alpha_composite(vig)
        return img

    def frame(t):
        si = max(i for i, s in enumerate(starts) if s <= t)
        sh = shots[si]; ts = t - starts[si]
        img = shot_img(si, t)
        xf = sh.get("xfade", 0)
        if xf and ts < xf and si > 0:                                               # dissolve from the previous shot
            prev = shot_img(si - 1, t)
            img = Image.blend(prev, img, smooth(ts / xf))
        if sh["scene"] != "black":
            for c0, c1, txt in caps:
                if c0 <= t < c1:
                    ci = cap_img(txt); age = t - c0
                    if age < 0.13:
                        k = 0.7 + 0.3 * ease_out(age / 0.13) * 1.0
                        ci = ci.resize((max(1, int(ci.width * k)), max(1, int(ci.height * k))), Image.BILINEAR)
                    img.alpha_composite(ci, ((W - ci.width) // 2, int(H * CAP_Y) - ci.height // 2))
                    break
        f = min(1.0, t / 0.35, (D - t) / 0.7)
        if f < 1: img = Image.blend(black, img, max(0.0, f))
        arr = np.asarray(img.convert("RGB"), dtype=np.int16) + grain[int(t * FPS) % 6][..., None]
        return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))

    tmp = f"{HERE}/videos/{sid}.tmp.mp4"
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-i", f"{work}/audio.wav", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
                           "-maxrate", "10M", "-bufsize", "20M", "-pix_fmt", "yuv420p", "-r", str(FPS), "-af", "loudnorm=I=-14:TP=-1.5:LRA=11",
                           "-ar", "48000", "-ac", "2", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", tmp], stdin=subprocess.PIPE)
    for k in range(int(D * FPS)):
        ff.stdin.write(frame(k / FPS).tobytes())
        if k % 300 == 0: print(f"frame {k}/{int(D * FPS)}", flush=True)
    ff.stdin.close()
    if ff.wait() != 0: sys.exit("ffmpeg failed")
    os.replace(tmp, f"{HERE}/videos/{sid}.mp4")
    if actors: actors.close()
    print(f"done: videos/{sid}.mp4  ({D:.1f}s)")


if __name__ == "__main__":
    main()
