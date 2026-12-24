"""Builds a toon video (scripts with "style": {"look": "toon"}). Called by make_video.py, or directly:
    python3 toon_video.py scripts/<story>.json [--short]
Voice: Kokoro (free, natural). Change it with VOICE=am_puck etc. Renders on every core, about 4-6 minutes for a 10-minute video.
Writes out/<name>/video.mp4, thumbnail.png, captions.srt and upload.md (chapters filled in from the level cards).
"""
import json
import os
import pathlib
import subprocess
import sys
import wave
from concurrent.futures import ProcessPoolExecutor

import sfx
import toon

ROOT = pathlib.Path(__file__).parent
FPS = 24


SAY = {"Madoff": "Maydoff"}                                         # words the voice gets wrong: spelling it reads right
VOICE = os.environ.get("VOICE", "am_michael")                       # Kokoro voice (free, Apache license)
SPEED = float(os.environ.get("VOICE_SPEED", "1.07"))
GAP = .16                                                           # extra breath after every line
KOKORO = "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/"


_ONES = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
_TENS = "_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()


def _two(n):
    if n < 20:
        return _ONES[n]
    t, o = divmod(n, 10)
    return _TENS[t] + ("" if o == 0 else "-" + _ONES[o])


def say_year(y, plural=False):
    """1999 -> nineteen ninety-nine, 2005 -> two thousand five, 2021 -> twenty twenty-one."""
    hi, lo = divmod(y, 100)
    if 2000 <= y <= 2009:
        w = "two thousand" + ("" if y == 2000 else " " + _ONES[lo])
    elif lo == 0:
        w = _two(hi) + " hundred"
    elif lo < 10:
        w = _two(hi) + " oh " + _ONES[lo]
    else:
        w = _two(hi) + " " + _two(lo)
    if plural:  # 1990s -> nineteen nineties
        w = (w[:-1] + "ies") if w.endswith("y") else (w + "es" if w.endswith("x") else w + "s")
    return w


def speak_years(text):
    """Make the voice read years the way people say them. Leaves money, counts and other numbers alone."""
    import re
    def rep(m):
        y = int(m.group(1))
        return say_year(y, bool(m.group(2)))
    return re.sub(r"(?<![\d$£€,.])\b(1[1-9]\d\d|20\d\d)(s|'s)?\b(?![\d,.]\d)", rep, text)



def speak_all(lines, paths):
    """Every line in the Kokoro voice (Andy, Dec 17: "make it sound human"). Finished lines are kept and reused."""
    import numpy as np
    k = None
    for i, (text, path) in enumerate(zip(lines, paths)):
        for a, b in SAY.items():
            text = text.replace(a, b)
        text = speak_years(text)
        # people don't hold one steady speed: short punch lines slow down, long ones move along
        n = len(text.split())
        speed = round(SPEED * (.93 if n <= 6 else 1.0 if n <= 22 else 1.03), 3)
        key, txt = f"{text}|{VOICE}|{speed}", path.with_suffix(".txt")
        if path.exists() and txt.exists() and txt.read_text() == key:
            continue
        if k is None:
            from kokoro_onnx import Kokoro
            vd = ROOT / "voices"
            vd.mkdir(exist_ok=True)
            for f in ("kokoro-v1.0.onnx", "voices-v1.0.bin"):
                if not (vd / f).exists():
                    subprocess.run(["curl", "-fsSL", "-o", str(vd / f), KOKORO + f], check=True)
            k = Kokoro(str(vd / "kokoro-v1.0.onnx"), str(vd / "voices-v1.0.bin"))
        x, sr = k.create(text, voice=VOICE, speed=speed, lang="en-us")
        with wave.open(str(path), "wb") as w:
            w.setnchannels(1)
            w.setsampwidth(2)
            w.setframerate(sr)
            w.writeframes((np.clip(x, -1, 1) * 32000).astype(np.int16).tobytes())
        txt.write_text(key)


def secs(p):
    with wave.open(str(p)) as w:
        return w.getnframes() / w.getframerate()


def trim(path):
    """Shorts: cut the dead air before and after the line, return the samples and the rate."""
    import numpy as np
    with wave.open(str(path)) as w:
        sr, x = w.getframerate(), np.frombuffer(w.readframes(w.getnframes()), np.int16)
    loud = np.flatnonzero(np.abs(x.astype(int)) > 500)
    return x[max(0, loud[0] - int(.03 * sr)):loud[-1] + int(.07 * sr)], sr


def word_times(say, sec):
    """Split a line into caption groups of 1-3 words, timed by word length (pauses go after punctuation)."""
    ws = say.split()
    cost = [len(w.strip(".,?!")) + 2.2 + (5 if w[-1] in ".?!" else 3 if w[-1] in ",:" else 0) for w in ws]
    cost[-1] -= 5 if ws[-1][-1] in ".?!" else 0
    k, t, out, cur = (sec - .08) / sum(cost), .03, [], []
    for w, q in zip(ws, cost):
        cur.append((w.strip(".,:"), t, t + q * k))
        t += q * k
        if len(cur) == 3 or w[-1] in ".,?!:" or sum(len(a[0]) for a in cur) > 13:
            out.append(cur)
            cur = []
    return out + ([cur] if cur else [])


def render(args):
    part, scenes, frames, size = args
    w, h = size
    pr = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr0", "-s", f"{w}x{h}",
                           "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-threads", "1",
                           "-pix_fmt", "yuv420p", str(part)], stdin=subprocess.PIPE)
    for sc, n in zip(scenes, frames):
        for k in range(n):
            pr.stdin.write(toon.frame(sc["toon"], k / FPS, n / FPS, size).get_data())
    pr.stdin.close()
    if pr.wait():
        raise SystemExit("ffmpeg failed on " + str(part))


def stamp(t, srt=False):
    if srt:
        return f"{int(t // 3600):02d}:{int(t % 3600 // 60):02d}:{int(t % 60):02d},{int(t % 1 * 1000):03d}"
    return f"{int(t // 60)}:{int(t % 60):02d}"


def build(path, short=False):
    path = pathlib.Path(path)
    spec = json.loads(path.read_text())
    m, scenes = spec["meta"], spec["scenes"]
    out = ROOT / "out" / path.stem
    vd = out / "voice"
    vd.mkdir(parents=True, exist_ok=True)
    size = (1080, 1920) if short else (1920, 1080)
    cores = os.cpu_count() or 2
    wavs = [vd / f"{i:03d}.wav" for i in range(len(scenes))]
    speak_all([s["say"] for s in scenes], wavs)
    if "--voice-only" in sys.argv:
        return out
    if short:
        scenes[0]["toon"]["_open"] = True
        # no dead air, word captions
        cut = [trim(p) for p in wavs]
        frames = [max(8, round((len(x) / r + s.get("pause", .06)) * FPS)) for s, (x, r) in zip(scenes, cut)]
        for s, (x, r) in zip(scenes, cut):
            s["toon"]["_cap"] = word_times(s.get("cap", s["say"]), len(x) / r)
    else:
        frames = [max(8, round((secs(p) + s.get("pause", .12) + GAP) * FPS)) for s, p in zip(scenes, wavs)]
    durs = [n / FPS for n in frames]
    total = sum(durs)
    # voice: each line padded to its exact frame count, so picture and sound never drift
    import numpy as np
    sr, parts = None, []
    for i, (p, d) in enumerate(zip(wavs, durs)):
        if short:
            x, sr = cut[i]
        else:
            with wave.open(str(p)) as w:
                sr = w.getframerate()
                x = np.frombuffer(w.readframes(w.getnframes()), np.int16)
        n = round(d * sr)
        parts.append(np.pad(x, (0, max(0, n - len(x))))[:n])
        # mouth shapes follow the voice: loudness per frame, 0-1
        hop = sr // FPS
        seg = parts[-1].astype(np.float32) / 32768
        rms = [float(np.sqrt(np.mean(seg[j:j + hop] ** 2))) if len(seg[j:j + hop]) else 0 for j in range(0, len(seg), hop)]
        top = max(rms + [1e-4])
        scenes[i]["toon"]["_env"] = [round(min(1, r / (top * .7)), 2) for r in rms]
    with wave.open(str(out / "voice.wav"), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(sr)
        w.writeframes(np.concatenate(parts).tobytes())
    sfx.toon_track(scenes, durs, out / "sfx.wav")
    # the bed ducks under the voice, then the whole mix is set to YouTube loudness
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(out / "voice.wav"), "-i", str(out / "sfx.wav"),
                    "-filter_complex",
                    "[0:a]aresample=48000,highpass=f=70,acompressor=threshold=-20dB:ratio=2:attack=12:release=160:makeup=1.6,"
                    "asplit[v][k];[1:a]aresample=48000,volume=0.8[b];"
                    "[b][k]sidechaincompress=threshold=0.04:ratio=3:attack=15:release=250[d];"
                    "[v][d]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000",
                    str(out / "audio.wav")], check=True)
    # pictures: split scenes into chunks, one worker per core
    jobs, cur, acc = [], [], 0
    for i, n in enumerate(frames):
        cur.append(i)
        acc += n
        if acc > (300 if short else 1100) or i == len(frames) - 1:
            jobs.append((out / f"part{len(jobs):03d}.mp4", [scenes[j] for j in cur], [frames[j] for j in cur], size))
            cur, acc = [], 0
    with ProcessPoolExecutor(cores) as ex:
        list(ex.map(render, jobs))
    (out / "parts.txt").write_text("".join(f"file '{j[0].resolve()}'\n" for j in jobs))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(out / "parts.txt"), "-i",
                    str(out / "audio.wav"), "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags",
                    "+faststart", str(out / "video.mp4")], check=True)
    for j in jobs:
        j[0].unlink()
    (out / "parts.txt").unlink()
    # chapters + captions file
    t, ch, srt, n = 0, ["0:00 Intro"], [], 0
    for sc, d, p in zip(scenes, durs, wavs):
        for f in sc["toon"].get("fx", []):
            if f["k"] == "level":
                ch.append(f"{stamp(t)} Level {f['n']}: {f['t'].title()}")
        if sc.get("chapter"):
            ch.append(f"{stamp(t)} {sc['chapter']}")
        ws, sp = sc["say"].split(), secs(p)
        for i in range(0, len(ws), 9):
            n += 1
            a, b = t + sp * i / len(ws), t + sp * min(len(ws), i + 9) / len(ws)
            srt.append(f"{n}\n{stamp(a, True)} --> {stamp(b, True)}\n{' '.join(ws[i:i + 9])}\n")
        t += d
    (out / "captions.srt").write_text("\n".join(srt))
    if m.get("thumb_toon"):
        toon.frame(m["thumb_toon"], 4.9, 5, (1280, 720)).write_to_png(str(out / "thumbnail.png"))
    desc = m["description"].replace("@@CH@@", "\n".join(ch) if len(ch) > 3 else "")
    (out / "upload.md").write_text(
        f"# Upload sheet\n\n**Title:** {m['title']}\n\n**Description:**\n{desc}\n\nSources:\n" +
        "\n".join(f"- {s}" for s in spec.get("sources", [])) +
        f"\n\n**Tags:** {', '.join(m['tags'])}\n\n**Length:** {stamp(total)}\n\n"
        "**Settings:** altered/synthetic content: YES (AI voice). Made for kids: NO. Upload captions.srt as English captions.\n")
    print(f"built {out / 'video.mp4'} ({stamp(total)}, {len(scenes)} shots, {total / len(scenes):.1f}s per shot)")
    return out


if __name__ == "__main__":
    build([a for a in sys.argv[1:] if not a.startswith("--")][0], "--short" in sys.argv)
