"""Story Channel video factory: scripts/<name>.json -> out/<name>/video.mp4 + thumbnail.png + upload.md

Free tools only: Python (Pillow), ffmpeg, a free text-to-speech voice.
Voice order: Piper (if installed with a voice model in voices/), else espeak-ng (robotic, drafts only).
Andy recording his own voice is best for monetization: drop scene WAVs in out/<name>/voice/ named 01.wav, 02.wav...
and they are used instead of TTS.

Usage:  python3 make_video.py scripts/molasses-flood.json [--short]
"""
import json, math, os, shutil, subprocess, sys, wave, pathlib, textwrap
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = pathlib.Path(__file__).parent
FPS = 24
FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(size, bold=True):
    for p in ([FONT_BOLD] if bold else [FONT_REG]) + [
        "/System/Library/Fonts/Supplemental/Arial Bold.ttf", "/Library/Fonts/Arial.ttf"]:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


# ---------------- voice ----------------

def tts(text, out_wav):
    piper_model = next((ROOT / "voices").glob("*.onnx"), None) if (ROOT / "voices").exists() else None
    if piper_model and shutil.which("piper"):
        # length_scale 1.3 = about 170 words a minute (Piper's default runs near 225, too fast to follow)
        subprocess.run(["piper", "--model", str(piper_model), "--length_scale", os.environ.get("PIPER_PACE", "1.3"),
                        "--sentence_silence", "0.25", "--output_file", str(out_wav)],
                       input=text.encode(), check=True, capture_output=True)
    elif shutil.which("espeak-ng"):
        subprocess.run(["espeak-ng", "-v", "en-us", "-s", "155", "-p", "38", "-w", str(out_wav), text],
                       check=True, capture_output=True)
    else:
        raise SystemExit("No voice found: install espeak-ng or Piper, or record your own WAVs.")


def wav_seconds(path):
    with wave.open(str(path)) as w:
        return w.getnframes() / w.getframerate()


# ---------------- drawing helpers ----------------

class Style:
    def __init__(self, s):
        self.bg = s.get("bg", "#0E0F12")
        self.fg = s.get("fg", "#F4F1EA")
        self.accent = s.get("accent", "#E8A33D")
        self.muted = s.get("muted", "#8D8A84")
        self.look = s.get("look", "illustrated")   # "stick": white page, stick people act it out (Dec 14, 2026)


def ease(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)


def draw_wrapped(d, text, box, f, fill, align="center", line_gap=1.18, reveal=1.0):
    x0, y0, x1, y1 = box
    avg = f.getlength("abcdefghij") / 10
    width_chars = max(8, int((x1 - x0) / avg))
    lines = textwrap.wrap(text, width_chars)
    lh = f.size * line_gap
    total = lh * len(lines)
    y = y0 + ((y1 - y0) - total) / 2
    shown = int(len(text) * reveal)
    used = 0
    for ln in lines:
        part = ln[: max(0, shown - used)]
        used += len(ln) + 1
        w = f.getlength(ln)
        x = x0 + ((x1 - x0) - w) / 2 if align == "center" else x0
        d.text((x, y), part, font=f, fill=fill)
        y += lh


def vignette(img):
    w, h = img.size
    mask = Image.new("L", (w, h), 0)
    md = ImageDraw.Draw(mask)
    md.ellipse((-w * 0.25, -h * 0.35, w * 1.25, h * 1.35), fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(w // 8))
    dark = Image.new("RGB", (w, h), (0, 0, 0))
    return Image.composite(img, dark, mask)


def grain_lines(d, w, h, t, color):
    # slow drifting thin lines for texture/motion
    for i in range(6):
        y = (h * (i / 6) + t * 18 * (i + 1)) % h
        d.line([(0, y), (w, y)], fill=color, width=1)


# ---------------- scene types ----------------

def s_title(img, d, sc, st, t, p):
    w, h = img.size
    a = ease(p / 0.25)
    d.text((w * 0.08, h * 0.30), sc.get("kicker", "").upper(), font=font(int(h * 0.035)), fill=st.accent)
    f = font(int(h * 0.085))
    draw_wrapped(d, sc["text"], (w * 0.08, h * 0.36, w * 0.92, h * 0.70), f, st.fg, align="left", reveal=a)
    d.rectangle((w * 0.08, h * 0.74, w * 0.08 + w * 0.3 * a, h * 0.745), fill=st.accent)


def s_text(img, d, sc, st, t, p):
    w, h = img.size
    f = font(int(h * (0.06 if len(sc["text"]) < 90 else 0.048)))
    draw_wrapped(d, sc["text"], (w * 0.1, h * 0.2, w * 0.9, h * 0.8), f, st.fg, reveal=ease(p / 0.35))


def s_number(img, d, sc, st, t, p):
    w, h = img.size
    val = sc["value"] * ease(p / 0.55)
    fmt = sc.get("format", "{:,.0f}")
    s = sc.get("prefix", "") + fmt.format(val) + sc.get("suffix", "")
    f = font(int(h * 0.16))
    tw = f.getlength(s)
    d.text(((w - tw) / 2, h * 0.30), s, font=f, fill=st.accent)
    draw_wrapped(d, sc["label"], (w * 0.12, h * 0.55, w * 0.88, h * 0.75), font(int(h * 0.045), False), st.fg,
                 reveal=ease((p - 0.2) / 0.3))


def s_quote(img, d, sc, st, t, p):
    w, h = img.size
    d.text((w * 0.08, h * 0.12), "“", font=font(int(h * 0.25)), fill=st.accent)
    draw_wrapped(d, sc["text"], (w * 0.14, h * 0.25, w * 0.86, h * 0.68), font(int(h * 0.055)), st.fg,
                 reveal=ease(p / 0.4))
    if sc.get("who"):
        who = "— " + sc["who"]
        f = font(int(h * 0.033), False)
        d.text((w * 0.86 - f.getlength(who), h * 0.74), who, font=f, fill=st.muted)


def s_timeline(img, d, sc, st, t, p):
    w, h = img.size
    pts = sc["points"]
    y = h * 0.52
    x0, x1 = w * 0.1, w * 0.9
    prog = ease(p / 0.7)
    d.line([(x0, y), (x0 + (x1 - x0) * prog, y)], fill=st.muted, width=max(2, h // 200))
    for i, pt in enumerate(pts):
        frac = i / max(1, len(pts) - 1)
        if frac > prog + 0.001:
            break
        x = x0 + (x1 - x0) * frac
        r = h * 0.014
        d.ellipse((x - r, y - r, x + r, y + r), fill=st.accent)
        fd, fl = font(int(h * 0.04)), font(int(h * 0.026), False)
        up = i % 2 == 0
        dw = fd.getlength(pt["when"])
        d.text((x - dw / 2, y - h * (0.12 if up else -0.04)), pt["when"], font=fd, fill=st.fg)
        draw_wrapped(d, pt["what"], (x - w * 0.11, y + h * (0.03 if up else -0.2), x + w * 0.11,
                                     y + h * (0.16 if up else -0.06)), fl, st.muted)


def s_bars(img, d, sc, st, t, p):
    w, h = img.size
    items = sc["bars"]
    mx = max(b["value"] for b in items)
    d.text((w * 0.08, h * 0.12), sc.get("title", ""), font=font(int(h * 0.045)), fill=st.fg)
    top, bot = h * 0.24, h * 0.88
    bh = (bot - top) / len(items)
    for i, b in enumerate(items):
        y = top + i * bh
        g = ease((p - i * 0.08) / 0.4)
        lab = font(int(min(bh * 0.22, h * 0.05)), False)
        d.text((w * 0.08, y + bh * 0.3), b["label"], font=lab, fill=st.muted)
        bx0 = w * 0.34
        bw = (w * 0.40) * (b["value"] / mx) * g
        d.rectangle((bx0, y + bh * 0.3, bx0 + bw, y + bh * 0.7), fill=st.accent if i == 0 else st.fg)
        d.text((bx0 + bw + 12, y + bh * 0.3), b.get("show", str(b["value"])), font=lab, fill=st.fg)


SCENES = {"title": s_title, "text": s_text, "number": s_number, "quote": s_quote,
          "timeline": s_timeline, "bars": s_bars}


def caption(d, w, h, text, p, st, short):
    """Burned-in caption: shows the narration a few words at a time."""
    words = text.split()
    if not words:
        return
    chunk = 4 if short else 7
    groups = [words[i:i + chunk] for i in range(0, len(words), chunk)]
    g = groups[min(len(groups) - 1, int(p * len(groups)))]
    s = " ".join(g)
    f = font(int(h * (0.032 if not short else 0.026)))
    tw = f.getlength(s)
    y = h * (0.88 if not short else 0.91)
    pad = h * 0.012
    d.rounded_rectangle(((w - tw) / 2 - pad * 2, y - pad, (w + tw) / 2 + pad * 2, y + f.size + pad),
                        radius=int(pad), fill=(0, 0, 0))
    d.text(((w - tw) / 2, y), s, font=f, fill=st.fg)


_GLOW = {}


def _glow(size, color):
    """Soft colored light behind the illustration, made once per size/color."""
    key = (size, color)
    if key not in _GLOW:
        g = Image.new("L", (size, size), 0)
        ImageDraw.Draw(g).ellipse((size * .28, size * .28, size * .72, size * .72), fill=110)
        g = g.filter(ImageFilter.GaussianBlur(size // 7))
        layer = Image.new("RGBA", (size, size), color)
        layer.putalpha(g)
        _GLOW[key] = layer
    return _GLOW[key]


def draw_art(base, sc, st, t, p, short):
    """Dec 13, 2026 (Andy: video 1 was white text on black for 5 minutes): every scene with "art" gets a drawn
    illustration that floats and pushes in, with a colored glow behind it."""
    import art as artmod
    w, h = base.size
    size = int(min(w, h) * (0.62 if not short else 0.5))
    pop = ease(p / 0.18)
    s = max(8, int(size * (0.85 + 0.15 * pop) * (1 + 0.05 * p)))
    im = artmod.art(sc["art"], s)
    if sc["art"] in ("phone", "warning"):
        im = im.rotate(math.sin(t * 9) * 4 * (1 - ease(p / 0.6)), resample=Image.BICUBIC)
    cx = w * (0.24 if not short else 0.5)
    cy = h * (0.47 if not short else 0.30) + math.sin(t * 1.3) * h * 0.012
    gl = _glow(int(size * 1.5), st.accent)
    base.paste(gl, (int(cx - gl.width / 2), int(cy - gl.height / 2)), gl)
    base.paste(im, (int(cx - im.width / 2), int(cy - im.height / 2)), im)


def stick_words(sc):
    """The few bold words shown above the stick people."""
    if sc["type"] == "number":
        val = sc.get("prefix", "") + sc.get("format", "{:,.0f}").format(sc["value"]) + sc.get("suffix", "")
        return val, sc.get("label", "")
    if sc["type"] == "quote":
        return "\u201c" + sc["text"] + "\u201d", sc.get("who", "")
    return sc.get("text", ""), sc.get("kicker", "")


def render_stick(sc, st, t, p, size, short, show_caption):
    """Dec 14, 2026 (Andy: stick-figure story videos): the cast acts the beat on a white page, the scene's prop
    next to them, the scene's words big at the top."""
    import stick, art as artmod
    w, h = size
    if sc["type"] in ("bars", "timeline"):
        img = Image.new("RGB", size, "#FFFFFF")
        dark = Style({"bg": "#FFFFFF", "fg": "#111111", "accent": st.accent, "muted": "#555555"})
        SCENES[sc["type"]](img, ImageDraw.Draw(img), sc, dark, t, p)
    else:
        cast_h = int(h * (0.66 if not short else 0.5))
        cast, slots = stick.scene(stick.beat_of(sc), w, cast_h, t, p)
        img = Image.new("RGB", size, "#FFFFFF")
        top = h - cast_h
        img.paste(cast, (0, top), cast)
        if sc.get("art") and "prop" in slots:
            cx, cy, ps = slots["prop"]
            pop = ease(p / 0.2)
            ps = max(8, int(ps * 2 * (0.7 + 0.3 * pop)))
            im = artmod.art(sc["art"], ps)
            img.paste(im, (int(cx - ps / 2), int(top + cy - ps / 2)), im)
        d = ImageDraw.Draw(img)
        big, small = stick_words(sc)
        accent = sc["type"] == "number"
        f = font(int(h * (0.075 if len(big) < 60 else 0.055)))
        draw_wrapped(d, big, (w * 0.07, h * 0.05, w * 0.93, top + h * 0.06), f,
                     st.accent if accent else "#111111", reveal=ease(p / 0.3))
        if small:
            draw_wrapped(d, small, (w * 0.12, top + h * 0.02, w * 0.88, top + h * 0.1), font(int(h * 0.034), False),
                         "#555555", reveal=ease((p - 0.15) / 0.3))
    # no burned-in captions in the stick look: the big words on top carry it, like the stick story channels
    fade = min(1.0, p * 8, (1 - p) * 12)
    if fade < 1:
        img = Image.blend(Image.new("RGB", (w, h), "#FFFFFF"), img, max(0.0, fade))
    return img


def render_frame(sc, st, t, p, size, short, show_caption):
    if sc.get("anim"):  # Dec 14, 2026: animated scene (anim.py): set, moving actors, camera, depth
        import anim
        img = anim.frame(sc["anim"], t, p, 1.0, size)
        if sc.get("text") and sc["anim"].get("words", True):
            d = ImageDraw.Draw(img)
            w, h = size
            f = font(int(h * 0.06))
            draw_wrapped(d, sc["text"], (w * 0.06, h * 0.04, w * 0.94, h * 0.2), f, "#FFFFFF", reveal=ease(p / 0.3))
        fade = min(1.0, p * 8, (1 - p) * 12)
        if fade < 1:
            img = Image.blend(Image.new("RGB", size, "#000000"), img, max(0.0, fade))
        return img
    if st.look == "stick":
        return render_stick(sc, st, t, p, size, short, show_caption)
    w, h = size
    zoom = 1.0 + 0.04 * p  # slow push-in
    base = Image.new("RGB", (int(w * zoom), int(h * zoom)), st.bg)
    d = ImageDraw.Draw(base)
    grain_lines(d, base.width, base.height, t, "#16181D")
    if sc.get("art") and sc["type"] not in ("bars", "timeline"):  # wide charts keep the full frame
        draw_art(base, sc, st, t, p, short)
        # text goes in the other part of the frame: right side (wide) or bottom (Shorts)
        if not short:
            px = int(base.width * 0.44)
            panel = Image.new("RGB", (base.width - px, base.height), st.bg)
            pd = ImageDraw.Draw(panel)
            SCENES[sc["type"]](panel, pd, sc, st, t, p)
            text_only = panel.convert("L").point(lambda v: 255 if v > 30 else 0)
            base.paste(panel, (px, 0), text_only)
        else:
            py = int(base.height * 0.5)
            panel = Image.new("RGB", (base.width, base.height - py), st.bg)
            SCENES[sc["type"]](panel, ImageDraw.Draw(panel), sc, st, t, p)
            base.paste(panel, (0, py), panel.convert("L").point(lambda v: 255 if v > 30 else 0))
    else:
        SCENES[sc["type"]](base, d, sc, st, t, p)
    ox, oy = (base.width - w) // 2, (base.height - h) // 2
    img = vignette(base.crop((ox, oy, ox + w, oy + h)))
    if show_caption:
        caption(ImageDraw.Draw(img), w, h, sc["say"], p, st, short)
    fade = min(1.0, p * 8, (1 - p) * 12)  # quick fade in/out between scenes
    if fade < 1:
        img = Image.blend(Image.new("RGB", (w, h), st.bg), img, max(0.0, fade))
    return img


def thumbnail_anim(meta, path, size=(1280, 720)):
    """Dec 14, 2026: thumbnail drawn from an animated scene (meta["thumb_anim"]), zoomed in on the moment, with
    2-4 huge words in a bold outlined box. One clear emotion, high contrast."""
    import anim
    w, h = size
    img = anim.frame(meta["thumb_anim"], 0.6, 0.99, 1.0, size)
    d = ImageDraw.Draw(img)
    words = meta["thumb_text"].upper()
    f = font(int(h * 0.17))
    while f.getlength(words) > w * 0.9 and f.size > 50:
        f = font(f.size - 4)
    tw = f.getlength(words)
    x, y = (w - tw) / 2, h * 0.06
    d.rectangle((x - 24, y - 10, x + tw + 24, y + f.size * 1.2), fill=meta.get("thumb_color", "#D9483B"))
    d.text((x, y), words, font=f, fill="#FFFFFF", stroke_width=6, stroke_fill="#000000")
    img.save(path)


def thumbnail(meta, st, path, size=(1280, 720)):
    if meta.get("thumb_anim"):
        return thumbnail_anim(meta, path, size)
    w, h = size
    img = Image.new("RGB", size, st.bg)
    d = ImageDraw.Draw(img)
    if meta.get("thumb_art"):
        # Dec 13, 2026: a picture people can read at a glance, words in a box beside it
        import art as artmod
        gl = _glow(int(h * 1.3), st.accent)
        img.paste(gl, (int(w * 0.78 - gl.width / 2), int(h * 0.5 - gl.height / 2)), gl)
        a = artmod.art(meta["thumb_art"], int(h * 0.82)).rotate(-6, resample=Image.BICUBIC, expand=True)
        img.paste(a, (int(w * 0.78 - a.width / 2), int(h * 0.5 - a.height / 2)), a)
        words = meta["thumb_text"].upper().split()
        cut = 1 if any(c.isdigit() for c in words[0]) else len(words) // 2
        top, bottom = " ".join(words[:cut]), " ".join(words[cut:])
        f = font(int(h * 0.15))
        while max(f.getlength(top), f.getlength(bottom)) > w * 0.5 and f.size > 40:
            f = font(f.size - 4)
        y = h * 0.22
        for i, line in enumerate((top, bottom)):
            if not line:
                continue
            tw = f.getlength(line)
            if i == 0:
                d.rectangle((w * 0.04, y - h * 0.02, w * 0.04 + tw + w * 0.04, y + f.size + h * 0.03), fill=st.accent)
            d.text((w * 0.06, y), line, font=f, fill=st.fg, stroke_width=4 if i else 0, stroke_fill=(0, 0, 0))
            y += f.size * 1.35
        vignette(img).save(path)
        return
    d.rectangle((0, 0, w * 0.035, h), fill=st.accent)
    draw_wrapped(d, meta["thumb_text"].upper(), (w * 0.08, h * 0.12, w * 0.92, h * 0.88), font(int(h * 0.15)),
                 st.fg, align="left", line_gap=1.05)
    vignette(img).save(path)


def build(script_path, short=False):
    spec = json.loads(pathlib.Path(script_path).read_text())
    if spec.get("style", {}).get("look") == "toon":   # Dec 17, 2026: new cartoon engine
        import toon_video
        return toon_video.build(script_path, short)
    name = pathlib.Path(script_path).stem + ("-short" if short else "")
    out = ROOT / "out" / name
    vdir = out / "voice"
    vdir.mkdir(parents=True, exist_ok=True)
    st = Style(spec.get("style", {}))
    size = (1080, 1920) if short else (1920, 1080)
    scenes = spec["scenes"]
    if short:
        scenes = [s for s in scenes if s.get("short", True)]

    # 1) voice per scene (own recordings win)
    durs = []
    for i, sc in enumerate(scenes, 1):
        wavp = vdir / f"{i:02d}.wav"
        if not wavp.exists() or wavp.stat().st_mtime < pathlib.Path(script_path).stat().st_mtime:
            tts(sc["say"], wavp)
        durs.append(wav_seconds(wavp) + sc.get("pause", 0.45))

    # 2) audio track: scene wavs with pauses, concatenated
    lst = out / "audio.txt"
    pads = []
    with open(lst, "w") as fh:
        for i, sc in enumerate(scenes, 1):
            padded = vdir / f"{i:02d}-pad.wav"
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(vdir / f"{i:02d}.wav"),
                            "-af", f"apad=pad_dur={sc.get('pause', 0.45)},aresample=24000", "-ac", "1",
                            str(padded)], check=True)
            pads.append(padded)
            fh.write(f"file '{padded.resolve()}'\n")
    voice = out / "voice.wav"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(lst),
                    "-c", "pcm_s16le", str(voice)], check=True)
    # Dec 14, 2026: sound effects + soft music under the voice (sfx.py, made in code)
    audio = out / "audio.wav"
    if spec.get("sfx", True):
        import sfx
        bed = out / "sfx.wav"
        sfx.sfx_track(scenes, durs, bed)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(voice), "-i", str(bed), "-filter_complex",
                        "[1:a]volume=0.55[b];[0:a][b]amix=inputs=2:duration=first:normalize=0", "-c", "pcm_s16le",
                        str(audio)], check=True)
    else:
        shutil.copy(voice, audio)

    # 3) frames straight into ffmpeg
    video = out / "video.mp4"
    total = sum(durs)
    proc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
                             "-s", f"{size[0]}x{size[1]}", "-r", str(FPS), "-i", "-", "-i", str(audio),
                             "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p",
                             "-c:a", "aac", "-b:a", "160k", "-shortest", str(video)], stdin=subprocess.PIPE)
    t = 0.0
    for sc, dur in zip(scenes, durs):
        n = max(1, int(round(dur * FPS)))
        for k in range(n):
            frame = render_frame(sc, st, t + k / FPS, k / n, size, short, spec.get("captions", True))
            proc.stdin.write(frame.tobytes())
        t += dur
    proc.stdin.close()
    proc.wait()

    # 4) thumbnail + upload sheet
    thumbnail(spec["meta"], st, out / "thumbnail.png")
    m = spec["meta"]
    (out / "upload.md").write_text(
        f"# Upload sheet\n\n**Title:** {m['title']}\n\n**Description:**\n{m['description']}\n\n"
        f"**Tags:** {', '.join(m['tags'])}\n\n**Length:** {total:.0f} seconds\n\n"
        "Before uploading: check every fact against the sources below, and mark the video "
        "'altered or synthetic content' in YouTube Studio if it uses an AI voice.\n\n"
        "**Sources:**\n" + "\n".join(f"- {s}" for s in spec.get("sources", [])) + "\n")
    for p_ in pads:
        p_.unlink()
    lst.unlink()
    print(f"built {video} ({total:.0f}s)")
    return out


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    build(args[0], short="--short" in sys.argv)
