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
import voice

ROOT = pathlib.Path(__file__).parent
FPS = 24


SAY = {"Madoff": "Maydoff"}                                         # words the voice gets wrong: spelling it reads right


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



def clean(text):
    for a, b in SAY.items():
        text = text.replace(a, b)
    return speak_years(text)


def secs(p):
    with wave.open(str(p)) as w:
        return w.getnframes() / w.getframerate()


def samples(path):
    import numpy as np
    with wave.open(str(path)) as w:
        return np.frombuffer(w.readframes(w.getnframes()), np.int16), w.getframerate()


def real_times(say, cap, path):
    """Caption groups timed by the voice itself. Falls back to word_times when the words can't be matched."""
    x, sr = samples(path)
    sec = len(x) / sr
    ts = json.loads(path.with_suffix(".json").read_text())["words"]
    sw, cw = say.split(), cap.split()
    if len(ts) != len(sw):                                           # some words run together: share the time by length
        cost, acc, marks = [len(w) + 1 for w in sw], 0, []
        for q in cost:
            marks.append((acc, acc + q))
            acc += q
        n = len(ts)
        at = lambda u: ts[min(n - 1, int(u * n))][0] + (u * n - min(n - 1, int(u * n))) * (ts[min(n - 1, int(u * n))][1] - ts[min(n - 1, int(u * n))][0])
        ts = [(at(a / acc), at(b / acc)) for a, b in marks]
    if len(cw) != len(sw):                                           # "$440 million" vs the spoken words: line up the ends
        import difflib
        norm = lambda w: w.lower().strip(".,?!'")
        out = [None] * len(cw)
        for tag, a, b, c, d in difflib.SequenceMatcher(None, [norm(w) for w in sw], [norm(w) for w in cw], False).get_opcodes():
            if tag == "equal":
                for i in range(b - a):
                    out[c + i] = ts[a + i]
            elif d > c:
                s0 = ts[a][0] if a < len(ts) else ts[-1][1]
                s1 = ts[b - 1][1] if b > a else s0 + .1
                for i in range(d - c):
                    out[c + i] = (s0 + (s1 - s0) * i / (d - c), s0 + (s1 - s0) * (i + 1) / (d - c))
        ts = out
    out, cur = [], []
    for i, (w, (a, b)) in enumerate(zip(cw, ts)):
        cur.append((w.strip(".,:"), a, ts[i + 1][0] if i + 1 < len(cw) else sec))
        if len(cur) == 3 or w[-1] in ".,?!:" or sum(len(q[0]) for q in cur) > 13:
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
    ext = m.get("line_seconds")                                      # narrator recorded elsewhere: one length per line
    if ext:
        import numpy as np
        for p, d, s in zip(wavs, ext, scenes):
            with wave.open(str(p), "wb") as w:
                w.setnchannels(1)
                w.setsampwidth(2)
                w.setframerate(24000)
                w.writeframes(np.zeros(int(d * 24000), np.int16).tobytes())
            ws = s["say"].split()                                    # speech fills about the line minus a short tail
            cost = [len(x) + 2 + (5 if x[-1] in ".?!" else 2 if x[-1] == "," else 0) for x in ws]
            k, t, ts = (d - .12) / sum(cost), .04, []
            for c in cost:
                ts.append((t, t + c * k))
                t += c * k
            p.with_suffix(".json").write_text(json.dumps({"key": "external", "words": ts}))
    else:
        voice.speak([s["say"] for s in scenes], wavs, clean, short)
    if "--voice-only" in sys.argv:
        return out
    beats = [voice.beat_after(sc, scenes[i + 1] if i + 1 < len(scenes) else None, short) for i, sc in enumerate(scenes)]
    frames = [max(8, round((secs(p) + b) * FPS)) for p, b in zip(wavs, beats)]
    if ext:                                                          # cut on the narrator's own line starts, no drift
        at = [0]
        for d in ext:
            at.append(at[-1] + d)
        frames = [round(b * FPS) - round(a * FPS) for a, b in zip(at, at[1:])]
    if short:
        scenes[0]["toon"]["_open"] = True
        for s, p in zip(scenes, wavs):
            s["toon"]["_cap"] = real_times(s["say"], s.get("cap", s["say"]), p)
    durs = [n / FPS for n in frames]
    total = sum(durs)
    # voice: each line padded to its exact frame count, so picture and sound never drift
    import numpy as np
    sr, parts = None, []
    for i, (p, d) in enumerate(zip(wavs, durs)):
        x, sr = samples(p)
        n = round(d * sr)
        parts.append(np.pad(x, (0, max(0, n - len(x))))[:n])
        # mouth shapes follow the voice: loudness per frame, 0-1
        hop = sr // FPS
        seg = parts[-1].astype(np.float32) / 32768
        rms = [float(np.sqrt(np.mean(seg[j:j + hop] ** 2))) if len(seg[j:j + hop]) else 0 for j in range(0, len(seg), hop)]
        top = max(rms + [1e-4])
        if ext:
            continue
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
                    # a warm, close voice: light touch only, so loud and soft words stay different
                    "[0:a]aresample=48000,highpass=f=65,equalizer=f=160:t=q:w=1:g=2,equalizer=f=4200:t=q:w=1.2:g=-2,"
                    "acompressor=threshold=-18dB:ratio=1.6:attack=25:release=220:makeup=1.2,"
                    "aecho=1:0.9:11|19:0.05|0.03,asplit[v][k];[1:a]aresample=48000,volume=0.7[b];"
                    "[b][k]sidechaincompress=threshold=0.04:ratio=3:attack=15:release=250[d];"
                    "[v][d]amix=inputs=2:duration=first:normalize=0",
                    str(out / "mix.wav")], check=True)
    # one volume change for the whole video (-14 LUFS), never a moving one: that is what flattened the voice before
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(out / "mix.wav"), "-af", "ebur128", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    lufs = float(r[r.rindex("I:") + 2:].split()[0])
    if ext:
        lufs = -14 + max(0, lufs + 27)                               # effects and music only: keep them under the narrator
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(out / "mix.wav"), "-af",
                    f"volume={-14 - lufs:.2f}dB,alimiter=limit=0.84:attack=4:release=80:level=false,aresample=48000",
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
