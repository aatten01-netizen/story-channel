"""Sound effects and a soft music bed, made in code (free, no downloads). Andy, Dec 14, 2026.

sfx_track(scenes, durs, path) writes a WAV the same length as the narration: rain on night room scenes, city hum on
streets, footsteps while someone walks, a phone ring when a phone is in the scene, a soft whoosh on every cut and a
quiet music bed under everything. make_video mixes it under the voice.
"""
import numpy as np
import wave

SR = 24000


def _noise(n, seed=0):
    return np.random.default_rng(seed).standard_normal(n).astype(np.float32)


def _lowpass(x, k=0.05):
    from scipy.signal import lfilter  # one-pole low-pass
    return lfilter([k], [1, -(1 - k)], x).astype(np.float32)


def rain(n):
    x = _lowpass(_noise(n, 1), 0.35) * 0.18
    drops = np.zeros(n, np.float32)
    rng = np.random.default_rng(2)
    for p in rng.integers(0, max(1, n - 400), n // 900):
        drops[p:p + 300] += np.exp(-np.arange(300) / 40) * rng.uniform(0.05, 0.15)
    return x + drops


def city(n):
    t = np.arange(n) / SR
    return _lowpass(_noise(n, 3), 0.02) * 0.6 + 0.02 * np.sin(2 * np.pi * 60 * t)


def footsteps(n, rate=1.75):
    out = np.zeros(n, np.float32)
    step = int(SR / rate)
    t = np.arange(1800) / SR
    thump = (np.sin(2 * np.pi * 90 * t) * np.exp(-t * 40) + _noise(1800, 4) * np.exp(-t * 90) * 0.4) * 0.5
    for p in range(0, n - 1800, step):
        out[p:p + 1800] += thump
    return out


def ring(n):
    t = np.arange(n) / SR
    tone = (np.sin(2 * np.pi * 440 * t) + np.sin(2 * np.pi * 480 * t)) * 0.12
    gate = ((t % 1.5) < 0.8).astype(np.float32)  # ring, pause
    return tone * gate


def whoosh(n=int(SR * 0.6)):
    t = np.linspace(0, 1, n)
    env = np.sin(np.pi * t) ** 2
    return _lowpass(_noise(n, 5), 0.12) * env * 0.5


def music(n):
    """Soft, slow minor chord pad (A minor, F, C, G), quiet enough to sit under the voice."""
    t = np.arange(n) / SR
    chords = [(220.0, 261.63, 329.63), (174.61, 220.0, 261.63), (130.81, 164.81, 196.0), (196.0, 246.94, 293.66)]
    out = np.zeros(n, np.float32)
    seg = int(SR * 4)
    for i in range(0, n, seg):
        f = chords[(i // seg) % 4]
        m = min(seg, n - i)
        tt = t[i:i + m]
        env = np.minimum(1, np.minimum((tt - tt[0]) * 2, (tt[-1] - tt + 1e-3) * 2))
        for fr in f:
            out[i:i + m] += np.sin(2 * np.pi * fr * tt) * 0.03 * env
    return out


def sfx_track(scenes, durs, path):
    total = int(sum(durs) * SR) + SR
    mix = music(total)
    pos = 0
    for sc, d in zip(scenes, durs):
        n = int(d * SR)
        a = sc.get("anim") or {}
        seg = np.zeros(n, np.float32)
        if a.get("set") == "room" and a.get("time") == "night":
            seg += rain(n) * 0.5
        if a.get("set") == "street":
            seg += city(n) * 0.5
        for act in a.get("actors", []):
            if isinstance(act.get("x"), list):
                k = int(n * 0.45)
                seg[:k] += footsteps(k) * 0.5
        if any(p.get("art") == "phone" for p in a.get("props", [])) or sc.get("art") == "phone":
            k = min(n, int(SR * 2.2))
            seg[:k] += ring(k) * 0.6
        w = whoosh()
        seg[:len(w)] += w[:n] * 0.35
        mix[pos:pos + n] += seg
        pos += n
    mix = np.clip(mix, -1, 1)
    with wave.open(str(path), "wb") as f:
        f.setnchannels(1)
        f.setsampwidth(2)
        f.setframerate(SR)
        f.writeframes((mix * 32767).astype(np.int16).tobytes())


# ---------------- toon videos (Dec 17, 2026): sounds follow what happens on screen ----------------

def _env(n, a, d):
    t = np.arange(n) / SR
    return np.minimum(1, t / a) * np.exp(-t / d)


def _tone(f, sec, d, a=.004, harm=(1, .35, .12)):
    n = int(SR * sec)
    t = np.arange(n) / SR
    return sum(h * np.sin(TAU * f * (i + 1) * t) for i, h in enumerate(harm)).astype(np.float32) * _env(n, a, d)


TAU = 2 * np.pi


def s_pop():
    n = int(SR * .09)
    t = np.arange(n) / SR
    return np.sin(TAU * (380 * t + 2600 * t * t)).astype(np.float32) * _env(n, .002, .03) * .5


def s_ding():
    return np.pad(_tone(1318, .35, .09), (0, int(SR * .1))) * .22 + np.pad(_tone(1760, .35, .1), (int(SR * .1), 0)) * .22


def s_thud():
    n = int(SR * .4)
    t = np.arange(n) / SR
    return (np.sin(TAU * (95 * t - 70 * t * t)) * np.exp(-t * 11) + _lowpass(_noise(n, 8), .25) * np.exp(-t * 45)).astype(np.float32) * .9


def s_cash():
    n = int(SR * .5)
    x = np.zeros(n, np.float32)
    for at, f in ((0, 2093), (.07, 2637), (.13, 3136)):
        v = _tone(f, .33, .08) * .2
        k = int(at * SR)
        x[k:k + len(v)] += v
    return x


def s_whoosh2(sec=.45):
    n = int(SR * sec)
    t = np.linspace(0, 1, n)
    x = _noise(n, 5)
    return (_lowpass(x, .08) * (1 - t) + _lowpass(x, .45) * t).astype(np.float32) * np.sin(np.pi * t) ** 2 * .7


def s_hit():
    n = int(SR * 1.1)
    x = np.zeros(n, np.float32)
    for f in (110, 164.8, 220, 277.2):
        v = _tone(f, 1.1, .32, harm=(1, .6, .4, .25)) * .17
        x[:len(v)] += v
    th = s_thud()
    x[:len(th)] += th * .7
    return x


def s_glitch():
    n = int(SR * .7)
    t = np.arange(n) / SR
    return (np.sign(np.sin(TAU * 70 * t)) * ((t * 18).astype(int) % 3 > 0) * .16 + _noise(n, 9) * .05).astype(np.float32) * np.exp(-t * 2)


def s_gulp():
    n = int(SR * .5)
    t = np.arange(n) / SR
    return np.sin(TAU * (520 * t - 420 * t * t)).astype(np.float32) * _env(n, .01, .2) * .3     # falling "uh-oh"


def s_key(i):
    return _noise(260, 20 + i % 7) * np.exp(-np.arange(260) / 45) * .16


def toon_music(n, minor=True):
    """Sneaky plucked bass and off-beat plucks, 100 bpm, 8-bar loop. Quiet, sits under the voice."""
    beat = 60 / 100
    prog = [(110.0, (220, 261.6, 329.6)), (110.0, (220, 261.6, 329.6)), (87.3, (220, 261.6, 349.2)), (82.4, (207.7, 246.9, 329.6)),
            (110.0, (220, 261.6, 329.6)), (73.4, (220, 293.7, 349.2)), (82.4, (207.7, 246.9, 329.6)), (110.0, (220, 261.6, 329.6))]
    loop = np.zeros(int(SR * beat * 4 * 8) + SR, np.float32)

    def put(at, v):
        k = int(at * SR)
        loop[k:k + len(v)] += v[:len(loop) - k]
    hat = _noise(900, 31) * np.exp(-np.arange(900) / 120) * .05
    for b, (root, ch) in enumerate(prog):
        t0 = b * beat * 4
        for q, f in ((0, root), (1.5, root), (2, root * 1.5), (3, root * 1.335 if b % 2 else root)):
            put(t0 + q * beat, _tone(f, .5, .16, harm=(1, .5, .2)) * .34)
        for q in (.5, 1.5, 2.5, 3.5):
            for f in ch:
                put(t0 + q * beat, _tone(f * 2, .3, .07) * .075)
        for q in range(8):
            put(t0 + q * beat / 2, hat * (1 if q % 2 else .5))
        if b in (3, 7):
            for i, f in enumerate((659, 622, 659, 523)):
                put(t0 + (2 + i * .5) * beat, _tone(f, .25, .07) * .09)
    m = int(SR * beat * 32)
    body = loop[:m].copy()
    body[:len(loop) - m] += loop[m:]
    return np.tile(body, n // m + 1)[:n]


def toon_track(scenes, durs, path):
    total = int(sum(durs) * SR) + SR
    music_bed = toon_music(total) * .42
    fxs = np.zeros(total, np.float32)
    pos = 0.0

    def put(at, v, g=1.0):
        k = int(at * SR)
        if 0 <= k < total:
            m = min(len(v), total - k)
            fxs[k:k + m] += v[:m] * g
    prev = None
    for si, (sc, d) in enumerate(zip(scenes, durs)):
        z = sc.get("toon") or {}
        if any(f["k"] == "level" for f in z.get("fx", [])):
            k = int(pos * SR)
            music_bed[k:k + int(d * SR)] *= .25                       # the music drops out for each level card
            put(max(0, pos - .2), s_whoosh2(), .8)
            put(pos + .05, s_hit())
            put(pos + .38, s_pop())
        elif z.get("set") != prev:
            put(max(0, pos - .12), s_whoosh2(.3), .35)
        prev = z.get("set")
        for f in z.get("fx", []):
            at = pos + f.get("at", 0) * d
            k = f["k"]
            if k == "tv":
                for i in range(len(f["t"].strip()) - f.get("pre", 0)):
                    put(at + f.get("gap", .2) * i * d, s_ding(), .8)
            elif k in ("bubble", "tag", "date", "bigcap"):
                put(at, s_pop(), .8)
            elif k == "words":
                put(at, s_thud(), .45)
            elif k == "stamp":
                put(at + .16, s_thud(), 1.0)
            elif k == "doc":
                put(at, s_whoosh2(.22), .5)
            elif k == "phone":
                put(at, s_whoosh2(.22), .4)
                for i in range(len(f.get("msgs", []))):
                    put(pos + (f.get("at", 0) + .06 + i * f.get("gap", .24)) * d, s_ding(), .55)
            elif k == "list":
                for i in range(len(f["rows"])):
                    put(at + i * f.get("gap", .25) * d, s_ding(), .5)
            elif k == "count":
                for i in range(14):
                    put(at + i * .085, s_key(i), .9)
                put(at + 1.25, s_cash(), .9)
            elif k in ("fly", "rain"):
                put(at + .1, s_cash(), .45)
            elif k in ("call", "callw") and f.get("mask", 2) < 1:
                put(pos + f["mask"] * d, s_glitch())
            elif k == "bars":
                put(at + .2, s_thud(), .9)
        for a in z.get("cast", []):
            xs = a.get("x")
            if isinstance(xs, list):
                run = a.get("act") == "run"
                w = min(d * .55, abs(xs[1] - xs[0]) / (900 if run else 470) + .15)
                put(pos, footsteps(int(w * SR) + 1800, 4.6 if run else 3.0), .3)
            if a.get("act") == "type":
                for i in range(int(d * 7)):
                    put(pos + .1 + i / 7 + (i * 37 % 10) / 120, s_key(i), .55)
            sw = a.get("switch")
            if (sw and sw[1] == "shock") or a.get("act") == "shock":
                put(pos + (sw[0] if sw else 0) * d, s_gulp())
        pos += d
    mix = np.clip(music_bed + fxs * .55, -1, 1)
    with wave.open(str(path), "wb") as f:
        f.setnchannels(1)
        f.setsampwidth(2)
        f.setframerate(SR)
        f.writeframes((mix * 32767).astype(np.int16).tobytes())
