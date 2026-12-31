"""Voice for Money Gone Wrong, v2 (Dec 31, 2026; Andy: "the voice sounds too much AI").

What was wrong: every line was recorded alone at 1.07 speed, all silence was cut out, then squashed to one volume.
So the tone reset on each sentence and nobody ever took a breath. Now:
- lines are read together as paragraphs, so the pitch carries from one sentence into the next, like a person talking
- the model's own timing gives exact word times (captions land on the word) and clean cut points between shots
- real pauses: short after a sentence, longer before a reveal ("beat" on a scene sets it by hand, in seconds)
- pace changes by paragraph instead of one speed
Free and local: Kokoro (Apache licence). VOICE=am_puck or a blend like VOICE=am_michael:.7+am_fenrir:.3
"""
import json
import os
import pathlib
import subprocess
import wave

import numpy as np

ROOT = pathlib.Path(__file__).parent
VD = ROOT / "voices"
URL = "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/"
VOICE = os.environ.get("VOICE", "am_michael")
SPEED = float(os.environ.get("VOICE_SPEED", "1.0"))
SR, FRAME = 24000, 600                                               # one duration unit = 600 samples
MAXTOK = 300                                                         # longer paragraphs start to rush


def model():
    VD.mkdir(exist_ok=True)
    for f in ("kokoro-v1.0.onnx", "voices-v1.0.bin"):
        if not (VD / f).exists():
            subprocess.run(["curl", "-fsSL", "-o", str(VD / f), URL + f], check=True)
    timed = VD / "kokoro-timed.onnx"
    if not timed.exists():                                           # expose how long each sound lasts
        try:
            import onnx
        except ImportError:
            subprocess.run(["pip", "install", "-q", "onnx", "--break-system-packages"], check=True)
            import onnx
        m = onnx.load(str(VD / "kokoro-v1.0.onnx"))
        m.graph.node.append(onnx.helper.make_node("Cast", ["/encoder/Clip_output_0"], ["duration"], to=7))
        m.graph.output.append(onnx.helper.make_tensor_value_info("duration", 7, None))
        onnx.save(m, str(timed))
    from kokoro_onnx import Kokoro
    return Kokoro(str(timed), str(VD / "voices-v1.0.bin"))


def style(k, spec):
    if ":" not in spec:
        return k.get_voice_style(spec)
    out = 0
    for p in spec.split("+"):
        n, w = p.split(":")
        out = out + k.get_voice_style(n) * float(w)
    return out.astype(np.float32)


def quiet_cut(x, a, b):
    """The quietest spot between samples a and b, so a cut never clips a word."""
    a, b, h = max(0, a), min(len(x), b), 120
    if b - a < 3 * h:
        return (a + b) // 2
    e = [float(np.abs(x[i:i + h]).mean()) for i in range(a, b - h, h // 2)]
    return a + int(np.argmin(e)) * (h // 2) + h // 2


def paragraph(k, st, lines, speed):
    """Read several lines in one breath of context. Returns [(samples, [(word start, end), ...]), ...] per line."""
    toks, spans = [], []
    for li, ln in enumerate(lines):
        ph = k.tokenizer.phonemize(ln, "en-us")
        t = k.tokenizer.tokenize(ph, None)
        if toks:
            toks += k.tokenizer.tokenize(" ", None)
        spans.append((len(toks), len(toks) + len(t), ph))
        toks += t
    audio, dur = k._infer(toks, k._style_for(st, len(toks)), speed)
    edge = np.concatenate([[0], np.cumsum(dur)]) * FRAME * len(audio) / (dur.sum() * FRAME)
    pos = lambda i: int(edge[i + 1])                                 # token i starts here (0 is the start pad)
    cuts = [0]
    for (a, b, _), (a2, _, _) in zip(spans, spans[1:]):
        cuts.append(quiet_cut(audio, pos(b - 1), pos(a2) + int(.05 * SR)))
    cuts.append(len(audio))
    out = []
    for li, (a, b, ph) in enumerate(spans):
        s0 = cuts[li]
        seg = audio[s0:cuts[li + 1]].copy()
        known = k.tokenizer.known(ph)
        groups, cur = [], []                                         # spoken words = runs of sounds between spaces
        for i, ch in enumerate(known):
            if ch == " ":
                if cur:
                    groups.append(cur)
                cur = []
            else:
                cur.append(a + i)
        if cur:
            groups.append(cur)
        ts = [((pos(g[0]) - s0) / SR, (pos(g[-1] + 1) - s0) / SR, known[g[-1] - a]) for g in groups]
        out.append((seg, ts))
    return out


def spread(seg, ts, extra):
    """Let sentences breathe: add silence after . ? ! and a little after commas inside a line."""
    parts, last, shift, new = [], 0, 0.0, []
    for i, (s, e, mark) in enumerate(ts):
        new.append((s + shift, e + shift))
        add = extra.get(mark, 0) if i < len(ts) - 1 else 0
        if add:
            c = quiet_cut(seg, int(e * SR) - int(.08 * SR), int(ts[i + 1][0] * SR) + int(.03 * SR))
            parts += [seg[last:c], np.zeros(int(add * SR), seg.dtype)]
            last, shift = c, shift + add
    return np.concatenate(parts + [seg[last:]]), new


def fade(x, a=.004, b=.02):
    x = x.copy()
    n, m = min(len(x) // 4, int(a * SR)), min(len(x) // 4, int(b * SR))
    x[:n] *= np.linspace(0, 1, n)
    x[len(x) - m:] *= np.linspace(1, 0, m)
    return x


def tidy(x, ts, lead=.03, tail=.09):
    """Cut the dead air off the ends, keep the word times right."""
    loud = np.flatnonzero(np.abs(x) > .012)
    if not len(loud):
        return x, ts
    a, b = max(0, loud[0] - int(lead * SR)), min(len(x), loud[-1] + int(tail * SR))
    return fade(x[a:b]), [(max(0, s - a / SR), max(0, e - a / SR)) for s, e in ts]


def speak(lines, paths, clean=lambda s: s, short=False):
    """Writes one wav per line plus <n>.json with the word times. Finished paragraphs are kept."""
    extra = {".": .13, "?": .2, "!": .13, ",": .04} if short else {".": .2, "?": .28, "!": .2, ",": .06}
    said = [clean(t) for t in lines]
    k, st, groups, cur, n = None, None, [], [], 0
    for i, t in enumerate(said):                                     # paragraphs of roughly 3-5 lines
        ln = len(t) * 1.05
        if cur and n + ln > MAXTOK:
            groups.append(cur)
            cur, n = [], 0
        cur.append(i)
        n += ln
    if cur:
        groups.append(cur)
    if len(groups) > 1 and len(groups[-1]) == 1 and len(said[groups[-1][0]]) < 40:
        groups[-2:] = [groups[-2] + groups[-1]]
    for gi, g in enumerate(groups):
        sp = round(SPEED * (1.03, .98, 1.02, .97)[gi % 4], 3) if 0 < gi < len(groups) - 1 else SPEED
        key = json.dumps([[said[i] for i in g], VOICE, sp, short, 3])
        if all(paths[i].exists() and paths[i].with_suffix(".json").exists() and
               json.loads(paths[i].with_suffix(".json").read_text()).get("key") == key for i in g):
            continue
        if k is None:
            k = model()
            st = style(k, VOICE)
        for i, (seg, ts) in zip(g, paragraph(k, st, [said[j] for j in g], sp)):
            x, w = spread(seg, ts, extra)
            x, w = tidy(x, w)
            with wave.open(str(paths[i]), "wb") as f:
                f.setnchannels(1)
                f.setsampwidth(2)
                f.setframerate(SR)
                f.writeframes((np.clip(x, -1, 1) * 32000).astype(np.int16).tobytes())
            paths[i].with_suffix(".json").write_text(json.dumps({"key": key, "words": w}))


def beat_after(sc, nxt, short):
    """How long to wait after this shot. A scene can say "beat": .5 itself."""
    if "beat" in sc:
        return sc["beat"]
    if nxt is None:
        return .12 if short else .4
    b = .13 if short else .24
    if sc["say"].rstrip().endswith("?"):
        b += .16
    if any(f["k"] in ("count", "stamp") for f in (nxt.get("toon") or {}).get("fx", [])) and len(sc["say"].split()) < 14:
        b += .1
    return b
