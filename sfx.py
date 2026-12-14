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
