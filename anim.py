"""Animated scenes for Money Gone Wrong (Andy, Dec 14, 2026: "how can we get our animation like those").

A scene = a background set + actors that walk, talk, gesture and react + a camera that pans and zooms, with a far
layer that moves slower than the near one (depth). Everything is drawn in code with cairo, free, in our own style.

    scene = {"set": "room", "time": "night", "camera": {"zoom": [1.0, 1.15], "pan": [0, -80]},
             "actors": [{"who": "her", "x": [300, 760], "act": "walk", "then": "talk"}],
             "props": [{"art": "phone", "x": 900, "y": 520}]}
"""
import math
import cairocffi as cairo
from PIL import Image

import stick

W, H = 1920, 1080
INK = (0.07, 0.07, 0.08)
SETS = {}


def _rgb(hexs):
    hexs = hexs.lstrip("#")
    return tuple(int(hexs[i:i + 2], 16) / 255 for i in (0, 2, 4))


def _rect(c, x, y, w, h, col):
    c.set_source_rgb(*col)
    c.rectangle(x, y, w, h)
    c.fill()


def _outline(c, x, y, w, h, lw=6):
    c.set_source_rgb(*INK)
    c.set_line_width(lw)
    c.rectangle(x, y, w, h)
    c.stroke()


# ---------------- sets: far layer (moves slow) and near layer (moves with the camera) ----------------

def set_room(c, t, night, layer):
    if layer == "far":
        _rect(c, -400, -200, W + 800, H + 400, _rgb("#E9DFC8") if not night else _rgb("#3B4257"))
        # window with sky, moon or sun, and rain at night
        wx, wy, ww, wh = 1180, 170, 420, 330
        _rect(c, wx, wy, ww, wh, _rgb("#9CC9E8") if not night else _rgb("#141B2D"))
        c.set_source_rgb(*((1, 0.93, 0.6) if night else (1, 0.85, 0.3)))
        c.arc(wx + 320, wy + 90, 42, 0, 2 * math.pi)
        c.fill()
        if night:
            c.set_source_rgba(0.75, 0.82, 0.95, 0.55)
            c.set_line_width(2)
            for i in range(26):
                rx = wx + (i * 53 + t * 260) % ww
                ry = wy + (i * 97 + t * 900) % wh
                c.move_to(rx, ry)
                c.line_to(rx - 6, min(wy + wh, ry + 22))
                c.stroke()
        _outline(c, wx, wy, ww, wh, 10)
        c.set_source_rgb(*INK)
        c.set_line_width(6)
        c.move_to(wx + ww / 2, wy)
        c.line_to(wx + ww / 2, wy + wh)
        c.move_to(wx, wy + wh / 2)
        c.line_to(wx + ww, wy + wh / 2)
        c.stroke()
        # picture frame
        _rect(c, 260, 220, 220, 160, _rgb("#C98F5A"))
        _outline(c, 260, 220, 220, 160)
    else:
        _rect(c, -400, 860, W + 800, 600, _rgb("#A9744C") if not night else _rgb("#5A3E2B"))
        c.set_source_rgb(*INK)
        c.set_line_width(5)
        c.move_to(-400, 860)
        c.line_to(W + 400, 860)
        c.stroke()
        # table with lamp
        _rect(c, 1240, 700, 360, 26, _rgb("#6E4A30"))
        _rect(c, 1270, 726, 22, 134, _rgb("#6E4A30"))
        _rect(c, 1548, 726, 22, 134, _rgb("#6E4A30"))
        c.set_source_rgb(*_rgb("#2E7D4F"))
        c.move_to(1480, 600)
        c.line_to(1560, 600)
        c.line_to(1590, 650)
        c.line_to(1450, 650)
        c.close_path()
        c.fill()
        _rect(c, 1515, 650, 10, 50, INK)
        if night:  # lamp glow
            g = cairo.RadialGradient(1520, 660, 10, 1520, 660, 380)
            g.add_color_stop_rgba(0, 1, 0.9, 0.55, 0.45)
            g.add_color_stop_rgba(1, 1, 0.9, 0.55, 0)
            c.set_source(g)
            c.arc(1520, 660, 380, 0, 2 * math.pi)
            c.fill()


def set_street(c, t, night, layer):
    if layer == "far":
        sky = cairo.LinearGradient(0, -200, 0, 800)
        if night:
            sky.add_color_stop_rgb(0, 0.05, 0.07, 0.15)
            sky.add_color_stop_rgb(1, 0.18, 0.2, 0.32)
        else:
            sky.add_color_stop_rgb(0, 0.55, 0.78, 0.95)
            sky.add_color_stop_rgb(1, 0.85, 0.92, 0.97)
        c.set_source(sky)
        c.rectangle(-400, -200, W + 800, H + 400)
        c.fill()
        for i, (bx, bw, bh) in enumerate(((-200, 260, 420), (90, 200, 560), (320, 300, 380), (650, 230, 620),
                                          (900, 320, 450), (1250, 210, 540), (1480, 300, 400), (1800, 260, 600))):
            col = (0.16, 0.18, 0.26) if night else (0.62, 0.66, 0.74)
            _rect(c, bx, 860 - bh, bw, bh, col)
            for wy in range(int(860 - bh + 40), 820, 70):
                for wx in range(int(bx + 30), int(bx + bw - 30), 60):
                    lit = night and ((wx * 7 + wy * 3 + i) % 5 < 2)
                    _rect(c, wx, wy, 26, 36, (1, 0.85, 0.45) if lit else ((0.1, 0.11, 0.16) if night else (0.8, 0.86, 0.92)))
    else:
        _rect(c, -400, 860, W + 800, 600, (0.32, 0.33, 0.36))
        _rect(c, -400, 860, W + 800, 30, (0.55, 0.55, 0.57))
        for x in range(-400, W + 400, 220):  # lane marks
            _rect(c, x, 990, 110, 12, (0.95, 0.85, 0.3))
        # street lamp
        _rect(c, 300, 430, 14, 440, INK)
        _rect(c, 270, 420, 74, 18, INK)
        if night:
            g = cairo.RadialGradient(307, 440, 5, 307, 600, 360)
            g.add_color_stop_rgba(0, 1, 0.92, 0.6, 0.5)
            g.add_color_stop_rgba(1, 1, 0.92, 0.6, 0)
            c.set_source(g)
            c.arc(307, 600, 360, 0, 2 * math.pi)
            c.fill()


def set_bank(c, t, night, layer):
    if layer == "far":
        _rect(c, -400, -200, W + 800, H + 400, _rgb("#DDE6EA"))
        for x in (200, 700, 1200, 1700):  # columns
            _rect(c, x, 120, 90, 740, _rgb("#F4F6F7"))
            _outline(c, x, 120, 90, 740, 5)
        _rect(c, 520, 160, 880, 90, _rgb("#1F3A5F"))
        c.set_source_rgb(1, 1, 1)
        c.select_font_face("DejaVu Sans", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
        c.set_font_size(58)
        c.move_to(790, 225)
        c.show_text("BANK")
    else:
        _rect(c, -400, 860, W + 800, 600, _rgb("#B9C2C7"))
        _rect(c, 1150, 640, 700, 220, _rgb("#8A5A3B"))   # counter
        _outline(c, 1150, 640, 700, 220)
        _rect(c, 1150, 420, 700, 16, INK)                   # glass top
        c.set_source_rgba(0.7, 0.85, 0.95, 0.35)
        c.rectangle(1150, 436, 700, 204)
        c.fill()


SETS.update(room=set_room, street=set_street, bank=set_bank)


# ---------------- actors ----------------

CAST = {"her": dict(hair=True), "him": dict(), "scammer": dict(hat=True), "mascot": dict()}


def _lerp(a, b, k):
    return a + (b - a) * k


def _ease(k):
    k = max(0.0, min(1.0, k))
    return k * k * (3 - 2 * k)


def draw_actor(c, a, t, p, dur):
    """a: {"who", "x": x or [x0, x1], "act": walk|talk|shock|sad|point|wave|idle, "then": act after walking,
    "face": optional, "y": ground y}."""
    look = CAST.get(a.get("who", "him"), {})
    xs = a.get("x", 900)
    walking_part = 0.45 if isinstance(xs, list) else 0
    if isinstance(xs, list):
        k = _ease(p / walking_part) if walking_part else 1
        x = _lerp(xs[0], xs[1], k)
        moving = p < walking_part
    else:
        x, moving = xs, False
    act = a.get("act", "idle")
    if not moving and a.get("then"):
        act = a["then"]
    y = a.get("y", 880)
    u = 46
    legs = arms = lean = 0
    face = a.get("face", "flat")
    arm = (0.25, 0.25)
    bob = 0
    if moving:
        legs = math.sin(t * 11) * 0.55
        arm = (0.35 - legs * 0.5, 0.35 + legs * 0.5)
        bob = abs(math.sin(t * 11)) * u * 0.25
        lean = 0.15 if (xs[1] > xs[0]) else -0.15
    elif act == "talk":
        g = math.sin(t * 6)
        arm = (0.3 + 0.2 * g, 1.2 + 0.5 * math.sin(t * 4.3))
        bob = abs(math.sin(t * 3)) * u * 0.08
    elif act == "shock":
        arm = (2.7, 2.7)
        face = "shock"
        bob = -abs(math.sin(min(t, 0.5) * 6)) * u * 0.8 if t < 0.5 else 0
        x += math.sin(t * 40) * 3 * max(0, 1 - t)
    elif act == "sad":
        arm = (0.1, 0.1)
        lean = -0.25
        face = "sad"
    elif act == "point":
        arm = (0.2, 1.7)
    elif act == "wave":
        arm = (0.2, 2.6 + 0.35 * math.sin(t * 10))
        face = "smile"
    elif act == "phone":
        arm = (0.3, 2.6)
        bob = abs(math.sin(t * 2.2)) * u * 0.05
    if a.get("flip"):
        arm = (arm[1], arm[0])
    blink = (t % 3.1) < 0.12
    if a.get("_night"):  # light outline so black figures read on dark sets
        stick.figure(c, x, y - bob, u, arms=arm, legs=legs, lean=lean, face=face, ink=(0.93, 0.93, 0.88),
                     lw_scale=2.0, **look)
    hands, head = stick.figure(c, x, y - bob, u, arms=arm, legs=legs, lean=lean, face=face, **look)
    if blink:  # quick blink: two short lines over the eyes
        c.set_source_rgb(1, 1, 1)
        for dx in (-0.35, 0.35):
            c.arc(head[0] + dx * u, head[1] - u * 0.15, u * 0.2, 0, 2 * math.pi)
            c.fill()
        c.set_source_rgb(*INK)
        c.set_line_width(4)
        for dx in (-0.35, 0.35):
            c.move_to(head[0] + dx * u - 8, head[1] - u * 0.15)
            c.line_to(head[0] + dx * u + 8, head[1] - u * 0.15)
        c.stroke()
    if act == "talk" and not moving:
        stick.bubble(c, head[0] + u * 1.2, head[1] - u * 2.6, u * 0.55)
    return hands, head


# ---------------- frame ----------------

def frame(sc, t, p, dur, size=(W, H)):
    """Draw one frame of a scene. t = seconds into the scene, p = 0..1 progress."""
    w, h = size
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h)
    c = cairo.Context(s)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.set_line_join(cairo.LINE_JOIN_ROUND)
    cam = sc.get("camera", {})
    z0, z1 = cam.get("zoom", [1.0, 1.08])
    px0, px1 = (cam.get("pan", [0, 0]) + [0, 0])[:2] if isinstance(cam.get("pan"), list) else (0, 0)
    k = _ease(p)
    zoom = _lerp(z0, z1, k)
    pan = _lerp(px0, px1, k)
    night = sc.get("time", "day") == "night"
    draw = SETS[sc.get("set", "room")]
    sx, sy = w / W, h / H
    for layer, depth in (("far", 0.45), ("near", 1.0)):
        c.save()
        c.translate(w / 2, h / 2)
        c.scale(sx * (1 + (zoom - 1) * depth), sy * (1 + (zoom - 1) * depth))
        c.translate(-W / 2 - pan * depth, -H / 2)
        draw(c, t, night, layer)
        if layer == "near":
            for a in sc.get("actors", []):
                draw_actor(c, dict(a, _night=night), t, p, dur)
        c.restore()
    img = Image.frombuffer("RGBA", (w, h), bytes(s.get_data()), "raw", "BGRA", 0, 1).convert("RGB")
    props = sc.get("props", [])
    if props:
        import art
        for pr in props:
            size_ = int(pr.get("size", 220) * sx)
            pop = _ease(p / 0.15)
            im = art.art(pr["art"], max(8, int(size_ * (0.6 + 0.4 * pop))))
            cx = (w / 2 + (pr["x"] - W / 2 - pan) * zoom * sx)
            cy = (h / 2 + (pr["y"] - H / 2) * zoom * sy)
            img.paste(im, (int(cx - im.width / 2), int(cy - im.height / 2)), im)
    return img
