"""Stick-figure scenes (Andy, Dec 14, 2026: "do the stickman kind of videos").

White page, black stick people who act out each scene, the scene's prop drawn next to them, short bold words on top.
Each scene picks a "beat" from its "stick" key, or from its "art" key when there is no "stick" key, so older scripts
work too. Drawn with cairo (smooth lines), returned as a PIL image.
"""
import math
import cairocffi as cairo
from PIL import Image

INK = (0.07, 0.07, 0.08)
RED = (0.85, 0.28, 0.23)

# art key -> beat. A beat says who is on screen and what they do.
BEAT_FOR_ART = {
    "phone": "call", "hangup": "hangup", "laptop": "laptop", "warning": "shock", "secret": "whisper",
    "badge": "badge", "idcard": "badge", "warrant": "badge", "cash": "money", "shoebox": "box", "car": "car",
    "clock": "wait", "calendar": "wait", "chart": "explain", "notebook": "explain", "binder": "explain",
    "keyword": "explain",
}


def _surface(w, h):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h)
    c = cairo.Context(s)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.set_line_join(cairo.LINE_JOIN_ROUND)
    return s, c


def _to_pil(s):
    w, h = s.get_width(), s.get_height()
    img = Image.frombuffer("RGBA", (w, h), bytes(s.get_data()), "raw", "BGRA", 0, 1)
    return img.copy()


def _line(c, pts, lw):
    c.set_line_width(lw)
    c.move_to(*pts[0])
    for p in pts[1:]:
        c.line_to(*p)
    c.stroke()


def figure(c, x, y, u, arms=(0.0, 0.0), legs=0.0, lean=0.0, hair=False, hat=False, face="flat", ink=INK, lw_scale=1.0):
    """A stick person standing on (x, y). u = head radius. arms: angle of each arm in radians from hanging down
    (positive lifts it outward). legs: walking swing. face: flat, smile, shock, sad."""
    c.set_source_rgb(*ink)
    lw = u * 0.32 * lw_scale
    hip = (x + lean * u, y - u * 4.2)
    neck = (x + lean * u * 1.6, y - u * 7.2)
    head = (neck[0], neck[1] - u * 1.15)
    _line(c, [hip, neck], lw)                                       # body
    for side, sw in ((-1, legs), (1, -legs)):                       # legs
        knee = (hip[0] + side * u * 0.55 + sw * u * 0.9, hip[1] + u * 2.1)
        foot = (hip[0] + side * u * 0.9 + sw * u * 1.4, y)
        _line(c, [hip, knee, foot], lw)
    sh = (neck[0], neck[1] + u * 0.5)
    hands = []
    for side, a in ((-1, arms[0]), (1, arms[1])):                   # arms
        ang = math.pi / 2 - side * a                                 # straight down = pi/2
        elbow = (sh[0] + math.cos(ang) * u * 1.6 + side * u * 0.35, sh[1] + math.sin(ang) * u * 1.6)
        hand = (elbow[0] + math.cos(ang) * u * 1.5, elbow[1] + math.sin(ang) * u * 1.5)
        _line(c, [sh, elbow, hand], lw)
        hands.append(hand)
    c.set_line_width(lw)                                            # head
    c.arc(head[0], head[1], u, 0, 2 * math.pi)
    c.set_source_rgb(1, 1, 1)
    c.fill_preserve()
    c.set_source_rgb(*ink)
    c.stroke()
    if hair:                                                        # longer hair: two strokes down the back
        _line(c, [(head[0] - u * 0.9, head[1] - u * 0.4), (head[0] - u * 1.25, head[1] + u * 1.5)], lw * 0.9)
        _line(c, [(head[0] + u * 0.9, head[1] - u * 0.4), (head[0] + u * 1.25, head[1] + u * 1.5)], lw * 0.9)
    if hat:                                                         # a flat-brim hat: the shady caller
        c.rectangle(head[0] - u * 1.5, head[1] - u * 0.95, u * 3, u * 0.28)
        c.fill()
        c.rectangle(head[0] - u * 0.85, head[1] - u * 1.75, u * 1.7, u * 0.85)
        c.fill()
    ex, ey = head[0], head[1]                                       # face
    r = u * 0.12
    for dx in (-0.35, 0.35):
        c.arc(ex + dx * u, ey - u * 0.15, r * (1.6 if face == "shock" else 1), 0, 2 * math.pi)
        c.fill()
    c.set_line_width(lw * 0.6)
    if face == "smile":
        c.arc(ex, ey + u * 0.1, u * 0.4, 0.2 * math.pi, 0.8 * math.pi)
        c.stroke()
    elif face == "sad":
        c.arc(ex, ey + u * 0.6, u * 0.35, 1.2 * math.pi, 1.8 * math.pi)
        c.stroke()
    elif face == "shock":
        c.arc(ex, ey + u * 0.4, u * 0.2, 0, 2 * math.pi)
        c.stroke()
    else:
        _line(c, [(ex - u * 0.3, ey + u * 0.4), (ex + u * 0.3, ey + u * 0.4)], lw * 0.6)
    return hands, head


def bubble(c, x, y, u, text_lines=1, color=INK):
    """An empty speech bubble with dots, so it reads as talking without words to read twice."""
    c.set_source_rgb(*color)
    c.set_line_width(u * 0.22)
    w, h = u * 4.2, u * 2.4
    c.new_path()
    c.arc(x, y, h / 2, math.pi / 2, 3 * math.pi / 2)
    c.arc(x + w - h, y, h / 2, 3 * math.pi / 2, math.pi / 2)
    c.close_path()
    c.stroke()
    _line(c, [(x + u * 0.4, y + h / 2), (x - u * 0.2, y + h / 2 + u * 0.9), (x + u * 1.2, y + h / 2)], u * 0.22)
    for i in range(3):
        c.arc(x + u * 0.5 + i * u * 1.0, y, u * 0.22, 0, 2 * math.pi)
        c.fill()


def mark(c, x, y, u, ch="!", color=RED):
    c.set_source_rgb(*color)
    c.select_font_face("DejaVu Sans", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    c.set_font_size(u * 3)
    c.move_to(x - u * 0.6, y)
    c.show_text(ch)


def scene(beat, w, h, t, p, prop=None):
    """Draw one beat at time t (seconds) and progress p (0-1). Returns a white RGBA image of size (w, h) with the
    cast on the lower part; the caller puts the words on top and pastes the prop image where we say."""
    s, c = _surface(w, h)
    c.set_source_rgb(1, 1, 1)
    c.paint()
    ground = h * 0.93
    c.set_source_rgb(0.85, 0.85, 0.85)
    _line(c, [(w * 0.08, ground), (w * 0.92, ground)], h * 0.004)
    u = h * 0.068
    talk = math.sin(t * 7) * 0.25                     # arm gesture while talking
    bob = abs(math.sin(t * 3)) * u * 0.08
    slots = {}                                        # where the caller should paste the prop: name -> (cx, cy, size)
    me_x, them_x = w * 0.38, w * 0.66
    walk_in = min(1.0, p / 0.25)

    if beat == "call":
        hands, head = figure(c, me_x, ground - bob, u, arms=(0.3, 2.6), hair=True, face="flat")
        slots["prop"] = (hands[1][0] + u * 0.3, head[1], u * 2.2)
        bubble(c, them_x, h * 0.3, u)
    elif beat == "hangup":
        hands, head = figure(c, me_x, ground, u, arms=(0.4, 1.4), hair=True, face="smile")
        slots["prop"] = (hands[1][0] + u, hands[1][1], u * 2.6)
    elif beat == "laptop":
        _line(c, [(me_x + u * 1.5, ground - u * 3.6), (me_x + u * 6, ground - u * 3.6)], u * 0.3)   # desk
        _line(c, [(me_x + u * 5.5, ground - u * 3.6), (me_x + u * 5.5, ground)], u * 0.3)
        hands, head = figure(c, me_x, ground, u, arms=(0.9 + talk * 0.3, 1.3 - talk * 0.3), hair=True, face="flat")
        slots["prop"] = (me_x + u * 3.8, ground - u * 5.2, u * 3.2)
    elif beat == "shock":
        hands, head = figure(c, me_x + math.sin(t * 30) * u * 0.08 * (1 - p), ground, u, arms=(2.8, 2.8),
                             hair=True, face="shock")
        mark(c, head[0] + u * 1.6, head[1] - u * 0.8, u)
        slots["prop"] = (them_x + u * 1.5, ground - u * 5, u * 3.2)
    elif beat == "whisper":
        figure(c, me_x, ground, u, arms=(0.2, 0.2), hair=True, face="sad")
        hands, head = figure(c, them_x - (1 - walk_in) * w * 0.3, ground, u, arms=(0.3, 2.4),
                             legs=math.sin(t * 10) * 0.4 * (1 - walk_in), lean=-0.3, hat=True, face="flat")
        mark(c, head[0] + u * 1.4, head[1] - u * 1.2, u * 0.8, "shh", INK)
        slots["prop"] = (w * 0.18, ground - u * 6, u * 2.6)
    elif beat == "badge":
        figure(c, me_x, ground, u, arms=(0.2, 0.3), hair=True, face="shock")
        hands, head = figure(c, them_x, ground - bob, u, arms=(0.3, 2.0 + talk * 0.2), hat=True, face="flat")
        slots["prop"] = (hands[0][0] - u * 2.2, hands[0][1] - u * 0.5, u * 2.6)
        bubble(c, them_x + u * 1.5, h * 0.2, u)
    elif beat == "money":
        hands, head = figure(c, me_x, ground, u, arms=(1.0, 1.0), hair=True, face="sad")
        slots["prop"] = (me_x, hands[0][1] + u * 0.4, u * 2.4)
    elif beat == "box":
        hands, head = figure(c, me_x, ground, u, arms=(1.0, 1.0), hair=True, face="flat")
        slots["prop"] = (me_x, hands[0][1] + u * 0.3, u * 2.6)
        figure(c, them_x + (1 - walk_in) * w * 0.25, ground, u, arms=(1.0, 0.2),
               legs=math.sin(t * 10) * 0.4 * (1 - walk_in), hat=True, face="smile")
    elif beat == "car":
        hands, head = figure(c, me_x, ground, u, arms=(0.3, 1.0), hair=True, face="flat")
        slots["prop"] = (them_x + u * 2, ground - u * 2.2, u * 5)
    elif beat == "wait":
        hands, head = figure(c, me_x, ground - bob, u, arms=(0.3, 0.3), hair=True, face="flat")
        slots["prop"] = (them_x + u, ground - u * 6, u * 3.4)
    else:  # explain: a narrator points at the prop
        hands, head = figure(c, w * 0.3, ground - bob, u, arms=(0.3, 1.9 + talk * 0.3), face="smile")
        slots["prop"] = (w * 0.6, ground - u * 5, u * 4.2)
    return _to_pil(s), slots


def beat_of(sc):
    return sc.get("stick") or BEAT_FOR_ART.get(sc.get("art"), "explain")
