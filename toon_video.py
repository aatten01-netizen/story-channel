"""Builds a toon video (scripts with "style": {"look": "toon"}). Called by make_video.py, or directly:
    python3 toon_video.py scripts/<story>.json [--short]
Voice: Piper ryan-medium (Andy's pick). Renders on every core, about 4-6 minutes for a 10-minute video.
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
PACE = os.environ.get("PIPER_PACE", "1.14")                         # lower = faster. 1.14 is about 185 words a minute


SAY = {"Madoff": "Maydoff"}                                         # words the voice gets wrong: spelling it reads right


def speak(args):
    text, path = args
    for a, b in SAY.items():
        text = text.replace(a, b)
    txt = path.with_suffix(".txt")
    if path.exists() and txt.exists() and txt.read_text() == text + PACE:
        return
    model = next((ROOT / "voices").glob("*.onnx"))
    subprocess.run(["piper", "--model", str(model), "--length_scale", PACE, "--sentence_silence", "0.18",
                    "--output_file", str(path)], input=text.encode(), check=True, capture_output=True)
    txt.write_text(text + PACE)


def secs(p):
    with wave.open(str(p)) as w:
        return w.getnframes() / w.getframerate()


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
    with ProcessPoolExecutor(cores) as ex:
        list(ex.map(speak, [(s["say"], p) for s, p in zip(scenes, wavs)]))
    frames = [max(8, round((secs(p) + s.get("pause", .12)) * FPS)) for s, p in zip(scenes, wavs)]
    durs = [n / FPS for n in frames]
    total = sum(durs)
    # voice: each line padded to its exact frame count, so picture and sound never drift
    import numpy as np
    sr, parts = None, []
    for p, d in zip(wavs, durs):
        with wave.open(str(p)) as w:
            sr = w.getframerate()
            x = np.frombuffer(w.readframes(w.getnframes()), np.int16)
        n = round(d * sr)
        parts.append(np.pad(x, (0, max(0, n - len(x))))[:n])
    with wave.open(str(out / "voice.wav"), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(sr)
        w.writeframes(np.concatenate(parts).tobytes())
    sfx.toon_track(scenes, durs, out / "sfx.wav")
    # the bed ducks under the voice, then the whole mix is set to YouTube loudness
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(out / "voice.wav"), "-i", str(out / "sfx.wav"),
                    "-filter_complex",
                    "[0:a]aresample=48000,highpass=f=70,acompressor=threshold=-20dB:ratio=3:attack=5:release=80:makeup=2,"
                    "asplit[v][k];[1:a]aresample=48000,volume=0.8[b];"
                    "[b][k]sidechaincompress=threshold=0.04:ratio=3:attack=15:release=250[d];"
                    "[v][d]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000",
                    str(out / "audio.wav")], check=True)
    # pictures: split scenes into chunks, one worker per core
    jobs, cur, acc = [], [], 0
    for i, n in enumerate(frames):
        cur.append(i)
        acc += n
        if acc > 1100 or i == len(frames) - 1:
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
