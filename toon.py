"""Toon engine for Money Gone Wrong (Dec 17, 2026). Replaces anim.py for new videos.

Stick people with real poses (hands reach targets, knees bend, mouths move), 16 drawn sets, a moving camera, a HUD
that keeps score (level + money lost) and on-screen props (text messages, documents, counters, money). Hard cuts, no
fades. All vector, drawn with cairo, free, our own art. Our mascot is BUCK: green beanie, plays the person it happens to.

A scene carries a "toon" key:
  {"set": "living", "night": true, "cam": [cx, cy, zoom, cx2, cy2, zoom2],
   "cast": [{"who": "buck", "x": 700 | [300, 800], "act": "idle", "then": "talk", "flip": false, "face": "happy"}],
   "fx": [{"k": "phone", ...}, ...], "hud": ["LEVEL 4", "$70,000"]}
Acts: idle talk phone hold shock sad point wave cheer think type sit shrug give facepalm run cuffed
Faces: flat happy sad shock worried smug angry. fx take "at" (0-1 of the scene) for when they appear.
python3 toon.py scripts/x.json 12 out.png   -> still of scene 12 (add a number 0-1 for the moment)
"""
import json
import math
import os
import sys
import cairocffi as cairo

W, H = 1920, 1080
G = 890                      # ground line
INK = "#15151A"
TAU = 2 * math.pi
DISPLAY, BODY = "Anton", "Poppins"


def rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))


def ease(k):
    k = max(0.0, min(1.0, k))
    return k * k * (3 - 2 * k)


def pop(k):
    """0 -> 1 with a small overshoot."""
    k = max(0.0, min(1.0, k))
    return 1 + 2.2 * (k - 1) ** 3 + 1.2 * (k - 1) ** 2


def lerp(a, b, k):
    return a + (b - a) * k


# ---------- drawing helpers ----------
def rect(c, x, y, w, h, col, r=0, line=0, a=1):
    c.new_path()
    if r:
        r = min(r, w / 2, h / 2)
        c.arc(x + w - r, y + r, r, -math.pi / 2, 0)
        c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
        c.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
        c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi)
        c.close_path()
    else:
        c.rectangle(x, y, w, h)
    c.set_source_rgba(*rgb(col), a)
    if line:
        c.fill_preserve()
        c.set_source_rgb(*rgb(INK))
        c.set_line_width(line)
        c.stroke()
    else:
        c.fill()


def circ(c, x, y, r, col, line=0, a=1):
    c.new_path()
    c.arc(x, y, r, 0, TAU)
    c.set_source_rgba(*rgb(col), a)
    if line:
        c.fill_preserve()
        c.set_source_rgb(*rgb(INK))
        c.set_line_width(line)
        c.stroke()
    else:
        c.fill()


def poly(c, pts, col, line=0):
    c.new_path()
    for p in pts:
        c.line_to(*p)
    c.close_path()
    c.set_source_rgb(*rgb(col))
    if line:
        c.fill_preserve()
        c.set_source_rgb(*rgb(INK))
        c.set_line_width(line)
        c.stroke()
    else:
        c.fill()


def line(c, pts, w, col=INK):
    c.new_path()
    for p in pts:
        c.line_to(*p)
    c.set_source_rgb(*rgb(col))
    c.set_line_width(w)
    c.stroke()


def text(c, s, x, y, size, col="#FFFFFF", font=DISPLAY, align="c", stroke=0, bold=False):
    """y = vertical middle of the text."""
    c.select_font_face(font, cairo.FONT_SLANT_NORMAL,
                       cairo.FONT_WEIGHT_BOLD if bold or font == BODY else cairo.FONT_WEIGHT_NORMAL)
    c.set_font_size(size)
    xb, yb, tw, th, xa, _ = c.text_extents(s)
    px = x - xa / 2 if align == "c" else (x - xa if align == "r" else x)
    asc = size * (0.43 if font == DISPLAY else 0.35)
    c.new_path()
    c.move_to(px, y + asc)
    c.text_path(s)
    if stroke:
        c.set_source_rgb(*rgb(INK))
        c.set_line_width(stroke)
        c.stroke_preserve()
    c.set_source_rgb(*rgb(col))
    c.fill()
    return xa


def width(c, s, size, font=BODY):
    c.select_font_face(font, cairo.FONT_SLANT_NORMAL,
                       cairo.FONT_WEIGHT_BOLD if font == BODY else cairo.FONT_WEIGHT_NORMAL)
    c.set_font_size(size)
    return c.text_extents(s)[4]


def wrap(c, s, size, maxw, font=BODY):
    out, cur = [], ""
    for w in s.split():
        t = (cur + " " + w).strip()
        if cur and width(c, t, size, font) > maxw:
            out.append(cur)
            cur = w
        else:
            cur = t
    return out + [cur]


def glow(c, x, y, r, col, a):
    g = cairo.RadialGradient(x, y, 2, x, y, r)
    g.add_color_stop_rgba(0, *rgb(col), a)
    g.add_color_stop_rgba(1, *rgb(col), 0)
    c.set_source(g)
    c.rectangle(x - r, y - r, 2 * r, 2 * r)
    c.fill()


def grad(c, top, bot, y0=-300, y1=G):
    g = cairo.LinearGradient(0, y0, 0, y1)
    g.add_color_stop_rgb(0, *rgb(top))
    g.add_color_stop_rgb(1, *rgb(bot))
    c.set_source(g)
    c.rectangle(-900, -600, W + 1800, H + 1200)
    c.fill()


def floor(c, col, edge=True):
    rect(c, -900, G - 30, W + 1800, 900, col)
    if edge:
        line(c, [(-900, G - 30), (W + 900, G - 30)], 6)


def window(c, x, y, w, h, night, t=0):
    rect(c, x, y, w, h, "#16203A" if night else "#A9DCF5", line=0)
    if night:
        circ(c, x + w * .72, y + h * .3, 30, "#FFF2C4")
        for i in range(7):
            circ(c, x + (i * 71 + 23) % w, y + (i * 47 + 15) % (h * .8), 3, "#FFFFFF")
    else:
        for k in (0, 1):
            cx = x + (w * .2 + k * w * .5 + t * 9) % (w * .8) + w * .1
            for dx, r in ((-16, 13), (0, 18), (16, 13)):
                circ(c, min(x + w - 16, max(x + 16, cx + dx)), y + h * (.3 + .25 * k), r, "#FFFFFF")
    rect(c, x, y, w, 1, INK)
    for seg in ([(x, y), (x + w, y), (x + w, y + h), (x, y + h), (x, y)], [(x + w / 2, y), (x + w / 2, y + h)],
                [(x, y + h / 2), (x + w, y + h / 2)]):
        line(c, seg, 10, "#FFFFFF")
    rect(c, x - 18, y + h, w + 36, 18, "#FFFFFF", r=4, line=4)


def plant(c, x, y, s=1.0, t=0):
    for i in range(7):
        a = -math.pi / 2 + (i - 3) * .32 + math.sin(t * 1.2 + i) * .02
        line(c, [(x, y - 70 * s), (x + math.cos(a) * 130 * s, y - 70 * s + math.sin(a) * 130 * s)], 16 * s,
             "#2F8F5B" if i % 2 else "#3FAF70")
    poly(c, [(x - 42 * s, y - 75 * s), (x + 42 * s, y - 75 * s), (x + 30 * s, y), (x - 30 * s, y)], "#D0714A", 5)


def desk(c, x, w, col="#9C6238", y=690):
    rect(c, x + 26, y + 20, 22, G - y - 25, col, line=5)
    rect(c, x + w - 48, y + 20, 22, G - y - 25, col, line=5)
    rect(c, x, y, w, 30, col, r=6, line=6)


# ---------- sets: (far, near) ----------
def living(c, t, n, far):
    if far:
        grad(c, "#2B3358" if n else "#F6D9A8", "#3C4670" if n else "#F9E6C6")
        for x in range(-880, W + 900, 120):
            rect(c, x, -600, 50, 1500, "#FFFFFF", a=.045 if n else .22)
        window(c, 1240, 190, 380, 300, n, t)
        rect(c, 250, 210, 230, 170, "#FFFFFF", r=6, line=7)
        poly(c, [(268, 362), (330, 275), (375, 325), (410, 290), (462, 362)], "#6DB58A")
        circ(c, 425, 250, 16, "#F4B942")
    else:
        floor(c, "#4A3550" if n else "#C98B5C")
        rect(c, 420, G - 5, 1100, 60, "#E4604E", r=30)
        rect(c, -120, 600, 330, 250, "#3E7CB1", r=40, line=7)
        rect(c, -170, 690, 430, 150, "#4F93CC", r=34, line=7)
        plant(c, 1790, G - 10, 1.5, t)
        line(c, [(1600, G - 20), (1600, 430)], 12)
        poly(c, [(1545, 440), (1655, 440), (1630, 350), (1570, 350)], "#F7C948", 6)
        if n:
            glow(c, 1600, 450, 520, "#FFD98A", .42)


def bedroom(c, t, n, far):
    if far:
        grad(c, "#1F2547" if n else "#CFE3F2", "#343C69" if n else "#E6F0F7")
        window(c, 340, 200, 330, 300, n, t)
        rect(c, 1400, 230, 170, 220, "#FFFFFF", r=6, line=7)
        circ(c, 1485, 325, 44, "#E88C7D")
        poly(c, [(1430, 432), (1540, 432), (1520, 380), (1450, 380)], "#E88C7D")
    else:
        floor(c, "#3A2F4F" if n else "#D8B08C")
        rect(c, 1080, 510, 40, 370, "#7A4B2E", r=10, line=6)
        rect(c, 1100, 700, 820, 130, "#FFFFFF", r=24, line=6)
        rect(c, 1300, 680, 640, 150, "#7C5CBF", r=26, line=6)
        rect(c, 1120, 650, 190, 80, "#FFFFFF", r=30, line=6)
        if n:
            glow(c, 760, 620, 560, "#8FB7FF", .22)


def store(c, t, n, far):
    if far:
        grad(c, "#E8F4EF", "#D5EBE2")
        rect(c, -900, 90, W + 1800, 70, "#1FA37A")
        text(c, "GIFT CARDS", 960, 126, 52)
    else:
        floor(c, "#E9E2D3")
        cols = ["#E4604E", "#4F93CC", "#F4B942", "#7C5CBF", "#2FAE7B", "#F28AA5"]
        for r in range(4):
            rect(c, 1150, 300 + r * 135, 640, 14, "#8A8F98", line=4)
            for k in range(6):
                rect(c, 1165 + k * 104, 222 + r * 135, 88, 62, cols[(k + r) % 6], r=8, line=4)
                circ(c, 1209 + k * 104, 250 + r * 135, 11, "#FFFFFF")
        rect(c, 1130, 200, 16, 680, "#8A8F98", line=4)
        rect(c, 1794, 200, 16, 680, "#8A8F98", line=4)


def shop(c, t, n, far):
    """the same shop without the gift card sign"""
    store(c, t, n, far)
    if far:
        rect(c, -900, 90, W + 1800, 70, "#1FA37A")
        for x in range(-840, W + 900, 300):
            text(c, "BIG SALE", x, 126, 52)


def eiffel(c, x, base, h, col="#8A5A3C"):
    s = h / 600
    for sg in (-1, 1):
        c.new_path()
        c.move_to(x + sg * 170 * s, base)
        c.curve_to(x + sg * 90 * s, base - 170 * s, x + sg * 38 * s, base - 330 * s, x + sg * 8 * s, base - 580 * s)
        c.line_to(x, base - 580 * s)
        c.curve_to(x + sg * 18 * s, base - 330 * s, x + sg * 40 * s, base - 200 * s, x + sg * 95 * s, base)
        c.close_path()
        c.set_source_rgb(*rgb(col))
        c.fill()
    for yy, ww in ((150, 118), (290, 66), (520, 20)):
        rect(c, x - ww * s, base - yy * s, 2 * ww * s, 20 * s, col)
    c.new_path()
    c.arc(x, base, 88 * s, math.pi, TAU)
    c.set_source_rgb(*rgb(col))
    c.set_line_width(12 * s)
    c.stroke()
    line(c, [(x, base - 575 * s), (x, base - 640 * s)], 6 * s, col)
    for i in range(6):
        yy = 165 + i * 58
        ww = 92 - i * 14
        if yy < 500:
            line(c, [(x - ww * s * .7, base - yy * s), (x + ww * s * .6, base - (yy + 50) * s)], 4 * s, col)


def paris(c, t, n, far):
    if far:
        grad(c, "#F7B98B", "#FCE3C0")
        circ(c, 480, 300, 80, "#FFF1D0")
        eiffel(c, 1260, G - 30, 780)
    else:
        for i, (x, w, h) in enumerate(((-500, 380, 330), (-110, 300, 400), (1620, 330, 380), (1960, 420, 320))):
            rect(c, x, G - 30 - h, w, h, ["#E9D3B4", "#D9B994"][i % 2], line=6)
            poly(c, [(x - 12, G - 30 - h), (x + w + 12, G - 30 - h), (x + w - 30, G - 110 - h), (x + 30, G - 110 - h)],
                 "#5B6B7F", 6)
            for k in range(int(w // 95)):
                for r in range(3):
                    rect(c, x + 28 + k * 95, G - h + r * 112, 42, 66, "#7FA6B8", line=4)
        floor(c, "#CDBBA3")
        for x in range(-880, W + 900, 150):
            line(c, [(x, G + 60), (x + 70, G + 60)], 5, "#B19C80")


def hotel(c, t, n, far):
    if far:
        grad(c, "#6B1F2E", "#8C2F3D")
        for x in range(-800, W + 900, 420):
            rect(c, x, 80, 330, 600, "#7A2635", r=10, line=5)
        for x in (330, 1590):
            rect(c, x - 8, 300, 16, 90, "#E8C268")
            glow(c, x, 280, 260, "#FFDF9A", .5)
            circ(c, x, 285, 26, "#FFE9B8", 4)
        rect(c, 700, 130, 520, 330, "#E8C268", r=8, line=7)
        rect(c, 730, 160, 460, 270, "#BFD9E8")
        eiffel(c, 960, 430, 250, "#6B4A36")
    else:
        floor(c, "#3E1620")
        rect(c, 180, G + 5, 1560, 70, "#C9A24B", r=34)


def office(c, t, n, far):
    if far:
        grad(c, "#1C2740" if n else "#DCE8F0", "#2A3858" if n else "#EDF4F8")
        rect(c, 120, 120, 1680, 440, "#0E1830" if n else "#BFE3F5", line=8)
        for i, (x, w, h) in enumerate(((150, 190, 250), (360, 150, 330), (530, 230, 210), (790, 160, 370), (980, 210, 270),
                                       (1210, 170, 350), (1400, 230, 230), (1640, 140, 310))):
            rect(c, x, 560 - h, w, h, "#24365E" if n else "#8FB7CE")
            for yy in range(int(580 - h), 540, 44):
                for xx in range(x + 16, x + w - 20, 38):
                    if (xx * 7 + yy * 3 + i) % 5 < (2 if n else 4):
                        rect(c, xx, yy, 16, 22, "#FFD97A" if n else "#D7EEF8")
        for x in (540, 960, 1380):
            line(c, [(x, 120), (x, 560)], 10, "#FFFFFF")
    else:
        floor(c, "#3B4766" if n else "#A9B8C4")
        plant(c, 90, G - 10, 1.5, t)


def prairie(c, t, n, far):
    if far:
        grad(c, "#7CC7EE", "#DDF1F7")
        circ(c, 1560, 190, 70, "#FFE08A")
        for i, x in enumerate((200, 820, 1380)):
            xx = (x + t * 12) % 2300 - 200
            for dx, r in ((-70, 42), (0, 62), (70, 45)):
                circ(c, xx + dx, 170 + i * 45, r, "#FFFFFF")
        rect(c, -900, 700, W + 1800, 300, "#E2C25C")
        for x in range(-880, W + 900, 60):
            line(c, [(x, 860), (960 + (x - 960) * .55, 700)], 4, "#CFAE47")
    else:
        rect(c, -900, G - 30, W + 1800, 900, "#8F9AA3")
        rect(c, -900, G - 46, W + 1800, 24, "#C9CFD3", line=4)


def bankfront(c, t, n, far):
    prairie(c, t, n, far)
    if not far:
        rect(c, 1000, 400, 720, G - 440, "#C96F4A", line=8)
        rect(c, 970, 360, 780, 60, "#F3E9D8", line=7)
        rect(c, 1120, 440, 480, 80, "#1F4E79", r=8, line=6)
        text(c, "TOWN BANK", 1360, 480, 54)
        for x in (1040, 1540):
            rect(c, x, 570, 140, 130, "#BFE3F5", line=6)
        rect(c, 1280, 580, 160, G - 620, "#5A3A26", line=6)
        circ(c, 1415, 730, 8, "#F4B942")


def bankin(c, t, n, far):
    if far:
        grad(c, "#E8DFCB", "#F4EDDD")
        for x in (40, 560, 1260, 1780):
            rect(c, x, 60, 100, 800, "#FFFFFF", line=6)
            rect(c, x - 20, 40, 140, 40, "#FFFFFF", line=6)
        circ(c, 960, 400, 190, "#9AA7B2", 8)
        circ(c, 960, 400, 140, "#B9C4CC", 6)
        for i in range(5):
            a = i * TAU / 5 + t * .15
            line(c, [(960, 400), (960 + math.cos(a) * 105, 400 + math.sin(a) * 105)], 16, "#6D7A85")
        circ(c, 960, 400, 28, "#6D7A85", 5)
    else:
        floor(c, "#C6B48F")


def field(c, t, n, far):
    if far:
        grad(c, "#8FD0EA", "#F1F6DF")
        circ(c, 380, 200, 80, "#FFE08A")
        rect(c, -900, 660, W + 1800, 400, "#A8C46A")
        for i in range(12):
            x = -300 + i * 220
            circ(c, x, 665, 46 + (i % 3) * 14, "#6E9E4F")
    else:
        rect(c, -900, 780, W + 1800, 900, "#C9A56B")
        for i in range(40):
            x = -800 + i * 92
            y = 820 + (i * 53) % 230
            for d in (-12, 0, 12):
                line(c, [(x, y), (x + d + math.sin(t * 2 + i) * 4, y - 30)], 5, "#7E9B45")


def board(c, t, n, far):
    if far:
        grad(c, "#3B2A1E", "#5A4030")
        for x in range(-800, W + 900, 260):
            rect(c, x, -100, 10, 900, "#2C1F16")
        rect(c, 640, 130, 640, 360, "#F3EFE6", r=8, line=8)
    else:
        floor(c, "#2B2320")


def wallst(c, t, n, far):
    if far:
        grad(c, "#141B33", "#2C3A63")
        for i, (x, w, h) in enumerate(((-200, 260, 620), (90, 190, 760), (310, 240, 540), (1330, 220, 700), (1570, 200, 820),
                                       (1790, 280, 600))):
            rect(c, x, G - 30 - h, w, h, "#1E2A4C")
            for yy in range(int(G - h), G - 60, 60):
                for xx in range(x + 22, x + w - 30, 50):
                    if (xx * 5 + yy * 3 + i) % 4 < 2:
                        rect(c, xx, yy, 22, 32, "#FFD97A")
        rect(c, 600, 150, 700, 720, "#D9D2C0", line=8)
        poly(c, [(560, 150), (950, 10), (1340, 150)], "#E7E1D1", 8)
        for x in (650, 800, 950 + 60, 1160):
            rect(c, x, 220, 80, 640, "#F1ECDF", line=6)
    else:
        floor(c, "#4A4F63")
        glow(c, 960, 500, 700, "#FFE2A0", .14)


def jail(c, t, n, far):
    if far:
        grad(c, "#59616E", "#79828F")
        for y in range(-100, 900, 80):
            for x in range(-880 + (y // 80 % 2) * 80, W + 900, 160):
                c.rectangle(x, y, 160, 80)
        c.set_source_rgba(0, 0, 0, .14)
        c.set_line_width(4)
        c.stroke()
        rect(c, 1330, 170, 240, 170, "#BFE3F5", line=8)
        for x in (1390, 1450, 1510):
            line(c, [(x, 170), (x, 340)], 12)
    else:
        floor(c, "#444B57")


def burst(c, t, n, far, a="#F4B942", b="#F7C95F"):
    if far:
        grad(c, a, a)
        for i in range(16):
            an = i * TAU / 16 + t * .06
            poly(c, [(960, 540), (960 + math.cos(an) * 1900, 540 + math.sin(an) * 1900),
                     (960 + math.cos(an + TAU / 32) * 1900, 540 + math.sin(an + TAU / 32) * 1900)], b)


def dump(c, t, n, far):
    """landfill: hills of trash"""
    if far:
        grad(c, "#E9B872", "#F6DFB4")
        circ(c, 1120, 250, 80, "#FFF1D0")
        for x, r, col in ((300, 420, "#A58A5E"), (820, 330, "#B59A6A"), (1180, 380, "#9C8156"), (1800, 460, "#A58A5E")):
            circ(c, x, 1000, r, col)
        for i in range(5):                                           # gulls
            x, y = (i * 190 + t * 40) % 1500 + 250, 330 + (i * 67) % 150
            f = math.sin(t * 7 + i) * 12
            line(c, [(x - 24, y - f), (x, y), (x + 24, y - f)], 6, "#FFFFFF")
    else:
        rect(c, -900, 830, W + 1800, 900, "#7D6644")
        cols = ["#2B2F3A", "#4F93CC", "#FFFFFF", "#E4604E", "#2B2F3A", "#2FAE7B", "#F4B942", "#8A949E"]
        for i in range(70):
            x, y = -300 + (i * 1543 + i * i * 37) % 2500, 915 + i * 4
            col, r = cols[i % 8], 22 + (i * 13) % 26
            if i % 3 == 0:                                           # tied bag
                circ(c, x, y, r, "#2B2F3A", 4)
                line(c, [(x - 8, y - r - 8), (x, y - r + 2), (x + 8, y - r - 8)], 6)
            else:
                c.save()
                c.translate(x, y)
                c.rotate((i * 1.7) % 3)
                rect(c, -r, -r * .6, 2 * r, 1.2 * r, col, r=5, line=4)
                c.restore()


def court(c, t, n, far):
    if far:
        grad(c, "#7A4B2E", "#936040")
        for x in range(-800, W + 900, 150):
            rect(c, x, 60, 110, 640, "#6B3F26", r=8, line=4)
        if BUSY[0]:
            return
        circ(c, 960, 270, 92, "#E8C268", 7)
        line(c, [(960, 215), (960, 325)], 9)
        line(c, [(905, 240), (1015, 240)], 9)
        for sg in (-1, 1):
            c.new_path()
            c.arc(960 + sg * 52, 272, 24, 0, math.pi)
            c.close_path()
            c.set_source_rgb(*rgb(INK))
            c.fill()
    else:
        floor(c, "#4B2C1C")


def space(c, t, n, far):
    """deep space with a red planet"""
    if far:
        grad(c, "#070B1F", "#18204A")
        for i in range(90):
            x, y = (i * 977) % 3400 - 700, (i * 571) % 1100 - 200
            circ(c, x, y, 3 + i % 4, "#FFFFFF", a=.5 + .5 * math.sin(t * 2 + i))
        circ(c, 1500, 380, 260, "#C1502E")
        for dx, dy, r in ((-80, -60, 50), (90, 40, 38), (-20, 120, 30), (130, -110, 26)):
            circ(c, 1500 + dx, 380 + dy, r, "#9E3D22")
    else:
        glow(c, 1500, 380, 420, "#FF8A5C", .12)


def garage(c, t, n, far):
    """a 1970s garage workshop"""
    if far:
        grad(c, "#B7A48A", "#CDBDA4")
        for x in range(-900, W + 900, 120):
            line(c, [(x, -300), (x, G)], 4, "#A6937A")
        rect(c, 1230, 120, 520, 640, "#8E99A3", line=8)
        for y in range(180, 760, 80):
            line(c, [(1230, y), (1750, y)], 5, "#6F7A84")
        rect(c, 120, 260, 420, 300, "#6B4B2E", line=6)
        for i, col in enumerate(("#D9483B", "#2F6DB5", "#F4B942", "#2FAE7B")):
            rect(c, 160 + i * 95, 300, 60, 120, col, r=6, line=4)
        circ(c, 960, 60, 40, "#FFF1C2", 5)
        line(c, [(960, -300), (960, 20)], 5)
    else:
        floor(c, "#8D8D86")


SETS = {f.__name__: f for f in (dump, court, shop, living, bedroom, store, paris, hotel, office, prairie, bankfront, bankin, field, board,
                                wallst, jail, burst, space, garage)}
def _signstore(label, col):
    def f(c, t, n, far):
        store(c, t, n, far)
        if far:
            rect(c, -900, 40, W + 1800, 190, col)
            for x in range(960 - 1240, W + 900, 620):
                if not BUSY[0]:
                    text(c, label, x, 140, 64)
    return f


SETS["videostore"] = _signstore("VIDEO RENTALS", "#2F3A8F")
SETS["filmshop"] = _signstore("FILM + PHOTO", "#C7302A")
SETS["grocery"] = _signstore("GROCERY", "#1F8A4C")
SETS["gasstation"] = _signstore("GAS + LOTTO", "#C7302A")
SETS["burstred"] = lambda c, t, n, far: burst(c, t, n, far, "#D9483B", "#E25C4F")
SETS["burstblue"] = lambda c, t, n, far: burst(c, t, n, far, "#2F6DB5", "#3F7FC8")
SETS["burstdark"] = lambda c, t, n, far: burst(c, t, n, far, "#1D2135", "#262C47")
NO_GROUND = {"burst", "burstred", "burstblue", "burstdark"}
DARK = {"burstdark", "board", "jail", "hotel", "space"}                       # people get a light outline here


# ---------- people ----------
CAST = {"buck": dict(beanie="#2FAE7B"), "crook": dict(fedora=True, brow=True), "her": dict(hair="#B5532E"),
        "girl": dict(hair="#3B2A20"), "boss": dict(tie="#D9483B", bald=True), "ceo": dict(tie="#2F6DB5"),
        "cop": dict(cap="#2F4F8A"), "count": dict(top=True, tie="#7C5CBF", mus=True), "wolf": dict(grey=True, tie="#1F4E79"),
        "son": dict(tie="#2FAE7B"), "son2": dict(tie="#F4B942"), "man": dict(), "gov": dict(fedora=True, tie="#2FAE7B"),
        "farmer": dict(straw=True), "buyer": dict(tie="#8A5A3C", mus=True)}

# ANIMATION UPGRADE (Dec 23): filled cartoon bodies. LOOK[0] = "stick" brings back the old look.
LOOK = [os.environ.get("TOON_LOOK", "cartoon")]
SKIN = ["#F2C9A0", "#D9A273", "#B97A4E", "#8D5A3B", "#5E3A26", "#F5D5B8"]
# who -> shirt, pants, skin index, hair colour, hair style (short, side, long, bun, bald, curly)
WEAR = {"buck": ("#2FAE7B", "#34495E", 0, "#6B4423", "short"), "crook": ("#3A3F4B", "#22252C", 1, "#1E1A17", "short"),
        "her": ("#E0567A", "#3B4A6B", 5, "#B5532E", "long"), "girl": ("#F4B942", "#4C6EA8", 3, "#2A1D16", "curly"),
        "boss": ("#FFFFFF", "#2E3440", 0, "#8E8E8E", "bald"), "ceo": ("#DDE6F2", "#1F2A44", 2, "#2A1D16", "side"),
        "cop": ("#2F4F8A", "#1B2D52", 3, "#1E1A17", "short"), "count": ("#22232B", "#22232B", 5, "#3A2A1E", "side"),
        "wolf": ("#F2F2F2", "#1F2A44", 0, "#C9CED4", "side"), "son": ("#9AD1B6", "#2E3440", 1, "#4A3020", "short"),
        "son2": ("#F7D488", "#3B3F4A", 1, "#2A1D16", "curly"), "man": ("#E9833A", "#3F5873", 1, "#7A4A28", "short"),
        "gov": ("#5E6B7D", "#2F3845", 4, "#1E1A17", "short"), "farmer": ("#C8452F", "#3D5A80", 0, "#8A6A3C", "short"),
        "buyer": ("#8FA3B8", "#3A3328", 1, "#5A4636", "side")}
JACKET = {"boss": "#2E3440", "ceo": "#1F2A44", "wolf": "#1F2A44", "gov": "#2F3845", "count": "#22232B", "crook": "#2B2F3A"}


def shade(h, k):
    r, g, b = rgb(h)
    return "#%02X%02X%02X" % tuple(int(max(0, min(1, v * k)) * 255) for v in (r, g, b))


def fat(c, pts, w, col, edge=5):
    """A thick limb or sleeve: ink outline, then colour."""
    line(c, pts, w + edge * 2, INK)
    line(c, pts, w, col)


# act -> (left hand, right hand) as (dx, dy) from the shoulder in head radii; y down
POSE = {"idle": ((-1.3, 2.9), (1.3, 2.9)), "talk": ((-1.5, 2.3), (2.0, .9)), "phone": ((-1.2, 2.8), (1.05, -.9)),
        "hold": ((-1.1, 1.5), (1.1, 1.5)), "shock": ((-1.15, -1.0), (1.15, -1.0)), "sad": ((-.8, 3.0), (.8, 3.0)),
        "point": ((-1.2, 2.8), (3.0, -.1)), "wave": ((-1.2, 2.8), (2.0, -2.0)), "cheer": ((-2.0, -2.2), (2.0, -2.2)),
        "think": ((-.9, 1.7), (.35, -.1)), "type": ((.9, 1.6), (2.0, 1.6)), "sit": ((-.3, 2.2), (1.3, 2.0)),
        "shrug": ((-2.3, .5), (2.3, .5)), "give": ((-1.1, 2.6), (2.7, .9)), "facepalm": ((-1.2, 2.8), (.15, -1.0)),
        "run": ((-1.6, 1.0), (1.6, .6)), "cuffed": ((-.35, 2.3), (.35, 2.3))}
FACE_FOR = {"shock": "shock", "sad": "sad", "cheer": "happy", "wave": "happy", "facepalm": "sad", "cuffed": "sad",
            "shrug": "worried"}


def ik(sx, sy, hx, hy, l1, l2, bend):
    d = math.hypot(hx - sx, hy - sy) or 1e-6
    m = l1 + l2 - 1e-3
    if d > m:
        hx, hy, d = sx + (hx - sx) * m / d, sy + (hy - sy) * m / d, m
    a = math.atan2(hy - sy, hx - sx)
    k = math.acos(max(-1, min(1, (l1 * l1 + d * d - l2 * l2) / (2 * l1 * d))))
    return (sx + math.cos(a + bend * k) * l1, sy + math.sin(a + bend * k) * l1), (hx, hy)


def person(c, a, t, p, dur):
    look = CAST[a.get("who", "buck")]
    u = 50 * a.get("size", 1)
    xs = a.get("x", 960)
    act, moving, facing = a.get("act", "idle"), False, -1 if a.get("flip") else 1
    if isinstance(xs, list):
        wt = min(dur * .55, abs(xs[1] - xs[0]) / (900 if act == "run" else 470) + .15)
        x = lerp(xs[0], xs[1], t / wt) if t < wt else xs[1]
        moving = t < wt
        if moving:
            facing = 1 if xs[1] > xs[0] else -1
        else:
            t0 = t - wt
            act = a.get("then", "idle" if act == "run" else act)
    else:
        x = xs
    if not moving:
        t0 = t if not isinstance(xs, list) else t - wt
        sw = a.get("switch")                                        # [time 0-1, new act]
        if sw and p > sw[0]:
            act, t0 = sw[1], t - sw[0] * dur
    face = a.get("face") or FACE_FOR.get(act, "flat")
    if a.get("switch") and p > a["switch"][0]:
        face = FACE_FOR.get(act, face)
    y = a.get("y", G + 10)
    seat = act == "sit"
    bob = 0
    lh, rh = POSE.get(act, POSE["idle"])
    lean = 0
    if moving:
        fast = 15 if a.get("act") == "run" else 9.5
        ph = t * fast
        s = math.sin(ph)
        lh, rh = (-1.0 - s * 1.2, 2.3 - abs(s) * .4), (1.0 - s * 1.2, 2.3 - abs(s) * .4)
        bob = abs(math.cos(ph)) * .28 * u
        lean = .35 if fast > 10 else .15
    else:
        k = pop(min(1, t0 / .28))
        b = POSE["idle"]
        lh = tuple(lerp(b[0][i], lh[i], k) for i in (0, 1))
        rh = tuple(lerp(b[1][i], rh[i], k) for i in (0, 1))
        br = math.sin(t * 2.4 + x) * .05
        bob = br * u
        if act == "talk":
            rh = (rh[0] + math.sin(t * 5.1) * .35, rh[1] + math.sin(t * 6.7) * .6)
            lh = (lh[0], lh[1] + math.sin(t * 4.1 + 1) * .3)
        elif act == "wave":
            rh = (rh[0] + math.sin(t * 11) * .5, rh[1])
        elif act == "cheer":
            bob += abs(math.sin(t * 8)) * .5 * u
        elif act == "shock":
            x += math.sin(t * 45) * 4 * max(0, 1 - t0 * 1.6)
            bob += max(0, math.sin(min(1, t0 / .3) * math.pi)) * .8 * u
        elif act == "type":
            lh = (lh[0], lh[1] + math.sin(t * 17) * .13)
            rh = (rh[0], rh[1] + math.sin(t * 19 + 2) * .13)
        elif act == "facepalm":
            lean = .1
    c.save()
    c.translate(x, y)
    c.scale(facing, 1)
    if not a.get("noshadow"):
        c.save()
        c.scale(1, .16)
        circ(c, 0, 0, u * 1.7, "#000000", a=.18)
        c.restore()
    lw = u * .3
    hip = (0, -u * (3.9 if not seat else 3.0) - bob * .5)
    neck = (lean * u * 1.6 + (-.2 * u if act == "sad" else 0), hip[1] - u * 2.9 - bob * .3)
    head = (neck[0] + lean * u * .4 + (.25 * u if act in ("sad", "facepalm", "cuffed") else 0),
            neck[1] - u * 1.05 + (.15 * u if act in ("sad", "facepalm", "cuffed") else 0))
    sh = (neck[0], neck[1] + u * .45)
    halo = a.get("_night")

    cart = LOOK[0] == "cartoon"
    wear = WEAR.get(a.get("who", "buck"), WEAR["man"])
    skin = SKIN[wear[2]]
    jacket = JACKET.get(a.get("who", "buck"))

    def limbs_cartoon(mono=None):
        lg, hs = [], []
        for i, sg in enumerate((-1, 1)):
            if moving:
                ph = t * (15 if a.get("act") == "run" else 9.5) + i * math.pi
                fx, fy = math.sin(ph) * u * 1.5, -max(0, math.cos(ph)) * u * .8
            elif seat:
                fx, fy = u * (1.5 + .5 * i), 0
            else:
                fx, fy = sg * u * .55, 0
            hp = (hip[0] + sg * u * .35, hip[1])
            kn, ft = ik(hp[0], hp[1], fx, fy, u * 2.0, u * 2.0, -1 if moving or seat else -sg)
            lg.append((hp, kn, ft))
        arms = []
        for (dx, dy), bend, sg in ((lh, 1, -1), (rh, -1, 1)):
            if dy < 0:
                bend = -bend if abs(dx) < 1.3 else bend
            s0 = (sh[0] + sg * u * .62, sh[1] + u * .15)
            el, hd = ik(s0[0], s0[1], sh[0] + dx * u, sh[1] + dy * u, u * 1.5, u * 1.5, bend)
            arms.append((s0, el, hd))
            hs.append(hd)
        e = 0 if mono else 5
        pc, sc_, sk = (mono,) * 3 if mono else (wear[1], jacket or wear[0], skin)
        ex = 22 if mono else 0
        for hp, kn, ft in lg:                                        # legs + shoes
            an_ = (lerp(kn[0], ft[0], .84), lerp(kn[1], ft[1], .84))    # pants stop at the ankle
            fat(c, [hp, kn, an_], u * .62 + ex, pc, e)
            c.save()
            c.translate(ft[0] + u * .2, ft[1] - u * .16)
            c.scale(1, .56)
            circ(c, 0, 0, u * .56 + ex / 2, mono or "#2A2A30", 0 if mono else 4)
            c.restore()
        # torso: shoulders wider than hips, a little shading on the far side
        top, bot = sh[1] - u * .05, hip[1] + u * .15
        tw, bw = u * .95 + ex / 2, u * .72 + ex / 2
        pts = [(sh[0] - tw, top + u * .25), (sh[0] - tw * .75, top - u * .05), (sh[0] + tw * .75, top - u * .05),
               (sh[0] + tw, top + u * .25), (hip[0] + bw, bot), (hip[0] - bw, bot)]
        poly(c, pts, mono or sc_, e)
        if not mono:
            poly(c, [(sh[0] + tw * .35, top), (sh[0] + tw * .75, top - u * .03), (sh[0] + tw, top + u * .25),
                     (hip[0] + bw, bot), (hip[0] + bw * .45, bot)], shade(sc_, .86))
            if jacket:                                               # shirt and lapels showing under the jacket
                poly(c, [(sh[0] - u * .32, top), (sh[0] + u * .32, top), (sh[0], top + u * 1.35)], wear[0], 3)
            rect(c, hip[0] - bw, bot - u * .26, bw * 2, u * .26, shade(wear[1], .8), line=4)   # belt
        for s0, el, hd in arms:                                     # sleeves + hands
            fat(c, [s0, el, hd], u * .5 + ex, mono or sc_, e)
            if mono or os.environ.get("TOON_HANDS") == "round":
                circ(c, hd[0], hd[1], u * .3 + ex / 2, mono or sk, 0 if mono else 4)
                continue
            # cartoon hand (upgrade step 2): cuff, mitten palm along the forearm, thumb, finger lines
            an = math.atan2(hd[1] - el[1], hd[0] - el[0])
            c.save()
            c.translate(hd[0], hd[1])
            c.rotate(an)
            rect(c, -u * .16, -u * .27, u * .14, u * .54, shade(sc_, .75), r=u * .05, line=3)
            c.save()
            c.translate(u * .2, 0)
            c.scale(1.25, .95)
            circ(c, 0, 0, u * .27, sk, 4)
            c.restore()
            circ(c, u * .1, -u * .25, u * .12, sk, 3)
            for fy in (-.08, .07):
                line(c, [(u * .3, fy * u), (u * .46, fy * u)], 2.5, shade(sk, .6))
            c.restore()
        return hs

    def limbs(w, col):
        for i, sg in enumerate((-1, 1)):                             # legs
            if moving:
                ph = t * (15 if a.get("act") == "run" else 9.5) + i * math.pi
                fx, fy = math.sin(ph) * u * 1.5, -max(0, math.cos(ph)) * u * .8
            elif seat:
                fx, fy = u * (1.5 + .5 * i), 0
            else:
                fx, fy = sg * u * .75, 0
            kn, ft = ik(hip[0], hip[1], fx, fy, u * (2.05 if moving or seat else 2.005), u * (2.05 if moving or seat else 2.005), -1 if moving or seat else -sg)
            line(c, [hip, kn, ft, (ft[0] + u * .42, ft[1])], w, col)
        line(c, [hip, neck], w, col)
        hs = []
        for (dx, dy), bend in ((lh, 1), (rh, -1)):
            if dy < 0:
                bend = -bend if abs(dx) < 1.3 else bend
            el, hd = ik(sh[0], sh[1], sh[0] + dx * u, sh[1] + dy * u, u * 1.6, u * 1.6, bend)
            line(c, [sh, el, hd], w, col)
            hs.append(hd)
        return hs

    if halo:
        if cart:
            limbs_cartoon("#E9EDF7")
            circ(c, head[0], head[1], u * 1.08 + 11, "#E9EDF7")
        else:
            limbs(lw + 9, "#E9EDF7")
            circ(c, head[0], head[1], u + lw / 2 + 4.5, "#E9EDF7")
    hcol = look.get("hair") if not cart else (wear[3] if wear[4] in ("long", "curly") else None)
    if hcol:
        if cart and wear[4] == "curly":
            for k in range(7):
                an = math.pi * (.95 + k * .19)
                circ(c, head[0] + math.cos(an) * u * 1.0, head[1] + math.sin(an) * u * .95 + u * .1, u * .42, hcol, 4)
        else:
            rect(c, head[0] - u * 1.22, head[1] - u * .7, u * 2.1, u * 2.3, hcol, r=u * .7, line=5)
    hands = limbs_cartoon() if cart else limbs(lw, INK)
    if look.get("tie"):
        poly(c, [(sh[0] - u * .16, sh[1] - u * .1), (sh[0] + u * .16, sh[1] - u * .1), (sh[0] + u * .24, sh[1] + u * 1.3),
                 (sh[0], sh[1] + u * 1.6), (sh[0] - u * .24, sh[1] + u * 1.3)], look["tie"], 4)
    if act == "cuffed":
        for hd in hands:
            circ(c, hd[0], hd[1], u * .22, "#C3CCD4", 5)
        line(c, hands, 6, "#8A949E")
    hx, hy = head
    if cart:
        circ(c, hx, hy + u * .85, u * .28, skin, 4)                   # neck
        circ(c, hx - u * .98, hy + u * .16, u * .24, skin, 4)         # ear, on the back edge of the head
        line(c, [(hx - u * 1.06, hy + u * .08), (hx - u * 1.0, hy + u * .24)], 3, shade(skin, .7))
        c.new_path()
        c.save()
        c.translate(hx, hy)
        c.scale(1.0, 1.06)
        c.arc(0, 0, u * 1.02, 0, TAU)
        c.restore()
        c.set_source_rgb(*rgb(skin))
        c.fill_preserve()
        c.set_source_rgb(*rgb(INK))
        c.set_line_width(5)
        c.stroke()
        c.save()                                                     # soft cheek shading on the back of the head
        c.new_path()
        c.arc(hx, hy, u * 1.0, math.pi * .55, math.pi * 1.25)
        c.close_path()
        r_, g_, b_ = rgb(shade(skin, .88))
        c.set_source_rgba(r_, g_, b_, .7)
        c.fill()
        c.restore()
        circ(c, hx + u * .52, hy + u * .3, u * .16, "#E88A80", 0, .45)  # blush
        st, hc = wear[4], wear[3]
        if st != "bald" and not any(look.get(k) for k in ("beanie", "fedora", "top", "straw", "cap")) or st in ("long", "curly"):
            c.new_path()
            c.arc(hx, hy, u * 1.06, math.pi * (1.0 if st != "side" else .92), math.pi * 2.02)
            if st == "side":
                c.curve_to(hx + u * .6, hy - u * .5, hx - u * .1, hy - u * .8, hx - u * 1.0, hy - u * .1)
            else:
                c.curve_to(hx + u * .5, hy - u * .68, hx - u * .4, hy - u * .62, hx - u * 1.06, hy + u * .1)
            c.close_path()
            c.set_source_rgb(*rgb(hc))
            c.fill_preserve()
            c.set_source_rgb(*rgb(INK))
            c.set_line_width(4)
            c.stroke()
        elif st == "bald":
            for sg in (-1, 1):
                circ(c, hx + sg * u * .9, hy - u * .1, u * .26, hc, 3)
    else:
        circ(c, head[0], head[1], u, "#FFFFFF", lw * .75)
    if hcol and not cart:
        c.new_path()
        c.arc(hx, hy, u * 1.03, math.pi * 1.0, math.pi * 1.93)
        c.curve_to(hx + u * .4, hy - u * .55, hx - u * .3, hy - u * .55, hx - u * 1.03, hy)
        c.close_path()
        c.set_source_rgb(*rgb(hcol))
        c.fill()
    if look.get("grey"):
        for sg in (-1, 1):
            circ(c, hx + sg * u * .92, hy - u * .15, u * .3, "#C9CED4", 4)
        c.new_path()
        c.arc(hx, hy, u * 1.04, math.pi * 1.1, math.pi * 1.9)
        c.close_path()
        c.set_source_rgb(*rgb("#C9CED4"))
        c.fill()
    # face (looks the way the person faces)
    ox = u * .16
    blink = (t + x * .01) % 3.3 < .1
    ey = hy - u * .08 + (u * .1 if LOOK[0] == "cartoon" else 0)
    for sg in (-1, 1):
        ex = hx + ox + sg * u * .34
        if blink or face == "closed":
            line(c, [(ex - u * .13, ey), (ex + u * .13, ey)], u * .09)
        elif face == "shock":
            circ(c, ex, ey, u * .23, "#FFFFFF", 4)
            circ(c, ex, ey, u * .09, INK)
        elif cart:
            circ(c, ex, ey, u * .2, "#FFFFFF", 3)
            circ(c, ex + u * .05, ey, u * .11, INK)
            circ(c, ex + u * .08, ey - u * .04, u * .035, "#FFFFFF")
        else:
            circ(c, ex, ey, u * .13, INK)
        if cart and face not in ("worried", "sad", "smug", "angry") and not look.get("brow"):
            lift = u * (.12 if face in ("shock", "happy") else 0)
            line(c, [(ex - u * .16, ey - u * .33 - lift), (ex + u * .16, ey - u * .36 - lift)], u * .1, INK)
        if face in ("worried", "sad"):
            line(c, [(ex - sg * u * .2, ey - u * .42), (ex + sg * u * .18, ey - u * .28)], u * .09)
        elif face in ("smug", "angry") or look.get("brow"):
            line(c, [(ex - sg * u * .18, ey - u * .22), (ex + sg * u * .22, ey - u * .42)], u * .11)
    mx, my = hx + ox, hy + u * .45
    talking = act in ("talk", "phone") and not moving and not a.get("mute")
    c.set_line_width(u * .1)
    c.set_source_rgb(*rgb(INK))
    c.new_path()
    if talking and face not in ("shock",):
        env = a.get("_env")
        if env:
            lv = env[min(len(env) - 1, int(t * 24))]
            o = (u * .03 if lv < .08 else u * (.08 + .22 * min(1, lv)))
        else:
            o = abs(math.sin(t * 9.3) * math.sin(t * 3.7 + 1)) * u * .26 + u * .04
        c.save()
        c.translate(mx, my)
        c.scale(1, o / (u * .24))
        c.arc(0, 0, u * .24, 0, TAU)
        c.restore()
        c.fill()
        if cart and o > u * .1:
            circ(c, mx, my + o * .45, u * .11, "#D9605A")                # tongue
    elif face in ("happy", "smug"):
        c.arc(mx + (u * .1 if face == "smug" else 0), my - u * .22, u * .36, .12 * math.pi, .85 * math.pi)
        c.stroke()
    elif face in ("sad", "worried"):
        c.arc(mx, my + u * .3, u * .3, 1.2 * math.pi, 1.8 * math.pi)
        c.stroke()
    elif face == "shock":
        c.arc(mx, my + u * .06, u * .2, 0, TAU)
        c.fill()
    else:
        c.move_to(mx - u * .24, my)
        c.line_to(mx + u * .24, my)
        c.stroke()
    if look.get("mus"):
        line(c, [(mx - u * .36, my - u * .12), (mx, my - u * .24), (mx + u * .36, my - u * .12)], u * .13)
    # headgear
    if look.get("beanie"):
        c.new_path()
        c.arc(hx, hy - u * .34, u * .99, math.pi, TAU)
        c.close_path()
        c.set_source_rgb(*rgb(look["beanie"]))
        c.fill_preserve()
        c.set_source_rgb(*rgb(INK))
        c.set_line_width(5)
        c.stroke()
        rect(c, hx - u * 1.1, hy - u * .62, u * 2.2, u * .36, "#23885F", r=u * .16, line=5)
        circ(c, hx, hy - u * 1.42, u * .24, "#FFFFFF", 5)
    if look.get("fedora"):
        rect(c, hx - u * .85, hy - u * 1.75, u * 1.7, u * 1.05, "#2B2F3A", r=u * .25, line=5)
        rect(c, hx - u * .87, hy - u * 1.02, u * 1.74, u * .25, "#D9483B")
        rect(c, hx - u * 1.6, hy - u * .82, u * 3.2, u * .24, "#2B2F3A", r=u * .12, line=5)
    if look.get("top"):
        rect(c, hx - u * .8, hy - u * 2.35, u * 1.6, u * 1.6, "#22232B", line=5)
        rect(c, hx - u * .82, hy - u * 1.15, u * 1.64, u * .25, "#7C5CBF")
        rect(c, hx - u * 1.35, hy - u * .86, u * 2.7, u * .22, "#22232B", r=u * .1, line=5)
    if look.get("straw"):
        rect(c, hx - u * .8, hy - u * 1.6, u * 1.6, u * .9, "#E9C76B", r=u * .35, line=5)
        rect(c, hx - u * 1.75, hy - u * .84, u * 3.5, u * .24, "#E9C76B", r=u * .12, line=5)
    if look.get("cap"):
        rect(c, hx - u * .95, hy - u * 1.35, u * 1.9, u * .7, look["cap"], r=u * .3, line=5)
        rect(c, hx - u * .2, hy - u * .78, u * 1.5, u * .2, "#1B2D52", r=u * .1, line=4)
        circ(c, hx, hy - u * 1.0, u * .16, "#F4B942", 3)
    # something in the hands
    it = a.get("item")
    if it:
        if act == "hold":
            ITEMS[it](c, (hands[0][0] + hands[1][0]) / 2, hands[0][1] - u * .3 + u * {"cola": .85, "juice": .75}.get(it, 0), u)
        else:
            ITEMS[it](c, hands[1][0], hands[1][1], u)
    elif act == "phone":
        c.save()
        c.translate(*hands[1])
        c.rotate(.15)
        rect(c, -u * .2, -u * .62, u * .4, u * .9, "#2B2F3A", r=u * .1, line=4)
        c.restore()
    c.restore()


# ---------- things ----------
def i_phone(c, x, y, u):
    rect(c, x - u * .3, y - u * .9, u * .6, u * 1.1, "#2B2F3A", r=u * .12, line=4)
    rect(c, x - u * .22, y - u * .78, u * .44, u * .8, "#9AD4F5", r=u * .05)


def i_cash(c, x, y, u):
    for i in range(3):
        rect(c, x - u * .75, y - u * .3 - i * u * .25, u * 1.5, u * .42, "#4FAE6A", r=4, line=4)
        rect(c, x - u * .15, y - u * .3 - i * u * .25, u * .3, u * .42, "#F3EFE6")


def i_box(c, x, y, u):
    for i in range(3):
        rect(c, x - u * .8 + i * u * .5, y - u * .95 - (i % 2) * u * .15, u * .55, u * .8, "#4FAE6A", r=3, line=3)
    rect(c, x - u * 1.05, y - u * .45, u * 2.1, u * 1.05, "#C98B5C", line=5)
    rect(c, x - u * 1.15, y - u * .6, u * 2.3, u * .32, "#A9683F", line=5)


def i_paper(c, x, y, u):
    rect(c, x - u * .5, y - u * .9, u, u * 1.35, "#FFFFFF", line=4)
    for i in range(4):
        line(c, [(x - u * .32, y - u * .62 + i * u * .24), (x + u * .32, y - u * .62 + i * u * .24)], 4, "#9AA7B2")


def i_cards(c, x, y, u):
    for i, col in enumerate(("#E4604E", "#4F93CC", "#F4B942")):
        c.save()
        c.translate(x, y)
        c.rotate((i - 1) * .35)
        rect(c, -u * .35, -u * 1.15, u * .72, u * 1.05, col, r=6, line=4)
        c.restore()


def i_parcel(c, x, y, u):
    rect(c, x - u, y - u * .7, u * 2, u * 1.4, "#D9A566", line=5)
    rect(c, x - u * .18, y - u * .7, u * .36, u * 1.4, "#F0D2A0")


def i_bag(c, x, y, u):
    circ(c, x, y, u * .95, "#C9A24B", 5)
    poly(c, [(x - u * .35, y - u * .8), (x + u * .35, y - u * .8), (x + u * .5, y - u * 1.3), (x - u * .5, y - u * 1.3)],
         "#C9A24B", 5)
    c.save()
    c.translate(x, y)
    if c.get_matrix().as_tuple()[0] < 0:                             # facing left: don't mirror the $
        c.scale(-1, 1)
    text(c, "$", 0, 0, u * 1.1, INK)
    c.restore()


def i_vacuum(c, x, y, u):
    """upright vacuum, the base stands at y"""
    line(c, [(x - u * 1.1, y - u * 4.6), (x - u * .2, y - u * .5)], u * .22, "#8A949E")
    line(c, [(x - u * 1.45, y - u * 4.75), (x - u * 1.0, y - u * 4.55)], u * .3)
    c.save()
    c.translate(x - u * .62, y - u * 2.3)
    c.rotate(-.21)
    rect(c, -u * .62, -u * 1.35, u * 1.24, u * 2.6, "#D9483B", r=u * .5, line=6)
    rect(c, -u * .34, -u * .95, u * .68, u * 1.1, "#F7C6BE", r=u * .2, line=4)
    c.restore()
    rect(c, x - u * .95, y - u * .75, u * 2.3, u * .75, "#2B2F3A", r=u * .28, line=5)
    rect(c, x + u * .75, y - u * .55, u * .4, u * .2, "#FFE08A", r=4)


def i_drive(c, x, y, u):
    rect(c, x - u * .8, y - u * 1.05, u * 1.6, u * 2.1, "#AEB8C2", r=u * .14, line=5)
    circ(c, x, y - u * .2, u * .6, "#E5EAEE", 4)
    circ(c, x, y - u * .2, u * .16, "#8A949E", 3)
    line(c, [(x + u * .5, y + u * .75), (x + u * .1, y - u * .05)], u * .13)
    rect(c, x - u * .62, y + u * .58, u * .55, u * .3, "#2FAE7B", r=3, line=3)


def i_cola(c, x, y, u):
    rect(c, x - u * .16, y - u * 1.7, u * .32, u * .8, "#6B3F26", line=4)
    rect(c, x - u * .36, y - u * 1.05, u * .72, u * 1.6, "#6B3F26", r=u * .16, line=4)
    rect(c, x - u * .36, y - u * .6, u * .72, u * .6, "#FFFFFF", line=3)
    rect(c, x - u * .24, y - u * 1.84, u * .48, u * .2, "#F4B942", r=3, line=3)


def i_trash(c, x, y, u):
    circ(c, x, y, u, "#2B2F3A", 5)
    poly(c, [(x - u * .3, y - u * .9), (x + u * .3, y - u * .9), (x + u * .5, y - u * 1.4), (x - u * .5, y - u * 1.4)], "#2B2F3A", 5)
    line(c, [(x - u * .5, y - u * .3), (x - u * .2, y + u * .4)], u * .1, "#59616E")


def i_ticket(c, x, y, u):
    for i in (1, 0):
        c.save()
        c.translate(x + i * u * .25, y - i * u * .35)
        c.rotate(-.12)
        rect(c, -u * 1.2, -u * .6, u * 2.4, u * 1.2, "#FFFFFF", r=8, line=4)
        rect(c, -u * 1.2, -u * .6, u * 2.4, u * .34, "#2F6DB5", r=8, line=4)
        line(c, [(-u * .9, u * .02), (u * .3, u * .02)], 5, "#9AA7B2")
        line(c, [(-u * .9, u * .3), (u * .05, u * .3)], 5, "#9AA7B2")
        line(c, [(u * .65, -u * .2), (u * .65, u * .55)], 3)
        c.restore()


def i_probe(c, x, y, u):
    """space probe with solar panels"""
    for sg in (-1, 1):
        rect(c, x + sg * u * .7 - (u * 1.6 if sg < 0 else 0), y - u * .35, u * 1.6, u * .7, "#2F6DB5", line=4)
        for k in range(1, 4):
            line(c, [(x + sg * (u * .7 + k * u * .4), y - u * .35), (x + sg * (u * .7 + k * u * .4), y + u * .35)], 3, "#9AD4F5")
    rect(c, x - u * .55, y - u * .6, u * 1.1, u * 1.2, "#E8C268", r=u * .1, line=5)
    circ(c, x, y - u * .95, u * .35, "#FFFFFF", 4)
    line(c, [(x, y - u * .6), (x, y - u * .95)], 4)


def i_tape(c, x, y, u):
    """video tape in its case"""
    rect(c, x - u * 1.1, y - u * .65, u * 2.2, u * 1.3, "#22252E", r=u * .08, line=5)
    rect(c, x - u * .8, y - u * .45, u * 1.6, u * .55, "#F3EFE6", r=4)
    for sg in (-1, 1):
        circ(c, x + sg * u * .45, y + u * .32, u * .2, "#FFFFFF", 3)
    rect(c, x - u * .8, y - u * .45, u * 1.6, u * .16, "#2F6DB5")


def i_keyboard(c, x, y, u):
    rect(c, x - u * 1.5, y - u * .55, u * 3, u * 1.1, "#3A3F4B", r=u * .12, line=5)
    for r in range(3):
        for k in range(9):
            rect(c, x - u * 1.35 + k * u * .3, y - u * .4 + r * u * .3, u * .24, u * .22, "#E5EAEE", r=3)
    rect(c, x + u * .45, y - u * .4 + 2 * u * .3, u * .84, u * .22, "#D9483B", r=3)


def i_oldpc(c, x, y, u):
    """bare circuit board computer in a wooden case"""
    rect(c, x - u * 1.2, y - u * .5, u * 2.4, u * 1.0, "#A9683F", r=u * .1, line=5)
    rect(c, x - u, y - u * .35, u * 2, u * .5, "#2E8B57", line=3)
    for k in range(6):
        rect(c, x - u * .85 + k * u * .3, y - u * .28, u * .18, u * .12, INK)
    rect(c, x - u * .9, y - u * 1.6, u * 1.8, u * 1.1, "#3A3F4B", r=u * .12, line=5)
    rect(c, x - u * .75, y - u * 1.48, u * 1.5, u * .86, "#2FAE7B", r=u * .06)
    text(c, "_", x - u * .5, y - u * 1.1, u * .4, "#FFFFFF")


def i_decanter(c, x, y, u):
    """cut-glass sherry decanter and two glasses on a tray"""
    rect(c, x - u * 1.5, y - u * .1, u * 3, u * .2, "#C9A24B", r=4, line=4)
    poly(c, [(x - u * .45, y - u * .1), (x + u * .45, y - u * .1), (x + u * .3, y - u * 1.1), (x + u * .12, y - u * 1.5),
             (x - u * .12, y - u * 1.5), (x - u * .3, y - u * 1.1)], "#CFE8F2", 5)
    poly(c, [(x - u * .4, y - u * .15), (x + u * .4, y - u * .15), (x + u * .3, y - u * .7), (x - u * .3, y - u * .7)], "#B5532E")
    circ(c, x, y - u * 1.62, u * .14, "#CFE8F2", 4)
    for sg in (-1, 1):
        gx = x + sg * u * 1.0
        poly(c, [(gx - u * .2, y - u * .9), (gx + u * .2, y - u * .9), (gx, y - u * .55)], "#CFE8F2", 4)
        line(c, [(gx, y - u * .55), (gx, y - u * .1)], 4)


def i_ring(c, x, y, u):
    circ(c, x, y, u * .6, "#F4B942", 0)
    circ(c, x, y, u * .6, "#F4B942", 8)
    circ(c, x, y, u * .45, "#FFFFFF", 0)
    poly(c, [(x - u * .25, y - u * .62), (x + u * .25, y - u * .62), (x + u * .35, y - u * .85), (x, y - u * 1.1),
             (x - u * .35, y - u * .85)], "#BFE9FF", 4)


def i_camera(c, x, y, u):
    """the first digital camera: toaster size, a tape deck on the side"""
    rect(c, x - u * 1.2, y - u * .8, u * 2.4, u * 1.4, "#3A3F4B", r=u * .1, line=5)
    circ(c, x - u * .45, y - u * .1, u * .42, "#22252E", 5)
    circ(c, x - u * .45, y - u * .1, u * .2, "#6FA8DC", 3)
    rect(c, x + u * .1, y - u * .55, u * .9, u * .6, "#F3EFE6", r=4, line=3)
    for sg in (-1, 1):
        circ(c, x + u * .55 + sg * u * .2, y - u * .25, u * .1, INK)
    rect(c, x - u * .2, y - u * 1.05, u * .6, u * .28, "#E8C268", r=4, line=3)


def i_film(c, x, y, u):
    rect(c, x - u * .45, y - u * .8, u * .9, u * 1.5, "#F4B942", r=u * .1, line=5)
    rect(c, x - u * .45, y - u * .2, u * .9, u * .4, "#D9483B")
    rect(c, x - u * .2, y - u * 1.0, u * .4, u * .2, INK)
    rect(c, x + u * .45, y - u * .35, u * .9, u * .55, "#5A4632", line=3)


def i_pipe(c, x, y, u):
    """copper pipe split open, spraying"""
    rect(c, x - u * 1.6, y - u * .22, u * 3.2, u * .44, "#C77B45", r=u * .2, line=5)
    poly(c, [(x - u * .15, y - u * .22), (x + u * .15, y - u * .22), (x, y - u * .05)], "#5A3220")
    for k in range(5):
        a = -1.2 + k * .6
        line(c, [(x, y - u * .3), (x + math.cos(a - 1.57) * u * 1.3, y - u * .3 + math.sin(a - 1.57) * u * 1.3)], u * .12, "#6FB6E8")


def i_bill(c, x, y, u):
    """power bill with a big red total"""
    rect(c, x - u * .7, y - u * 1.0, u * 1.4, u * 1.9, "#FFFFFF", line=4)
    rect(c, x - u * .7, y - u * 1.0, u * 1.4, u * .3, "#2F6DB5", line=4)
    for i in range(3):
        line(c, [(x - u * .5, y - u * .45 + i * u * .25), (x + u * .5, y - u * .45 + i * u * .25)], 4, "#9AA7B2")
    rect(c, x - u * .55, y + u * .35, u * 1.1, u * .38, "#FDE2DE", r=4)
    line(c, [(x - u * .4, y + u * .54), (x + u * .4, y + u * .54)], 8, "#D9483B")


def i_pizza(c, x, y, u):
    """a whole pizza in an open box"""
    rect(c, x - u * 1.3, y - u * .25, u * 2.6, u * .5, "#C9A06A", r=4, line=4)
    c.save(); c.translate(x, y - u * .2); c.scale(1, .45)
    circ(c, 0, 0, u * 1.15, "#E8A94A", 5)
    circ(c, 0, 0, u * .95, "#E5533D", 0)
    for a, r in ((.3, .5), (2.1, .55), (4.0, .45), (5.3, .6), (1.2, .2)):
        circ(c, math.cos(a) * r * u, math.sin(a) * r * u, u * .16, "#9E2A1E", 0)
    c.restore()


def i_coin(c, x, y, u):
    """a gold bitcoin coin"""
    circ(c, x, y, u * .9, "#F4B942", 5)
    circ(c, x, y, u * .7, "#F7C95F", 3)
    for sg in (-1, 1):
        for a_, b_ in ((-.56, -.36), (.36, .56)):
            line(c, [(x - u * .04 + sg * u * .11, y + a_ * u), (x - u * .04 + sg * u * .11, y + b_ * u)], u * .09, "#B07A12")
    text(c, "B", x, y, u * .86, "#B07A12", bold=True)


def i_server(c, x, y, u):
    """a trading server rack with blinking lights"""
    rect(c, x - u * .8, y - u * 1.6, u * 1.6, u * 3.2, "#2A2E38", r=u * .08, line=5)
    for i in range(6):
        yy = y - u * 1.4 + i * u * .5
        rect(c, x - u * .65, yy, u * 1.3, u * .36, "#3A3F4B", r=3)
        circ(c, x + u * .45, yy + u * .18, u * .07, ("#2FAE7B", "#D9483B")[i % 2], 0)
        line(c, [(x - u * .5, yy + u * .18), (x + u * .1, yy + u * .18)], 3, "#6B7380")


def i_car(c, x, y, u):
    """a fat 1950s car with fins and a big grille"""
    poly(c, [(x - u * 2.4, y + u * .3), (x - u * 2.3, y - u * .45), (x - u * 1.0, y - u * .6), (x - u * .6, y - u * 1.2),
             (x + u * .9, y - u * 1.2), (x + u * 1.4, y - u * .6), (x + u * 2.5, y - u * .55), (x + u * 2.6, y + u * .3)], "#E07A5F", 5)
    poly(c, [(x - u * .45, y - u * 1.05), (x + u * .8, y - u * 1.05), (x + u * 1.15, y - u * .62), (x - u * .8, y - u * .62)], "#BFE9FF", 4)
    rect(c, x + u * 2.1, y - u * .4, u * .45, u * .5, "#C3CCD4", r=u * .2, line=4)
    line(c, [(x - u * 2.3, y - u * .1), (x + u * 2.5, y - u * .1)], 5, "#FFFFFF")
    for wx in (-1.5, 1.6):
        circ(c, x + wx * u, y + u * .35, u * .45, "#22252E", 5)
        circ(c, x + wx * u, y + u * .35, u * .2, "#C3CCD4", 0)


def i_juice(c, x, y, u):
    """a glass bottle of fruit tea with a cap"""
    rect(c, x - u * .45, y - u * .9, u * .9, u * 1.8, "#E8A94A", r=u * .25, line=5)
    rect(c, x - u * .25, y - u * 1.35, u * .5, u * .5, "#E8A94A", line=5)
    rect(c, x - u * .3, y - u * 1.55, u * .6, u * .24, "#2F6DB5", r=4, line=4)
    rect(c, x - u * .45, y - u * .3, u * .9, u * .6, "#FFFFFF", line=3)
    circ(c, x, y, u * .16, "#D9483B", 0)


def i_invoice(c, x, y, u):
    """an invoice with a red 'PAY' stamp look and a big total"""
    rect(c, x - u * .8, y - u * 1.1, u * 1.6, u * 2.1, "#FFFFFF", line=4)
    text(c, "INVOICE", x, y - u * .72, u * .32, "#2F6DB5", bold=True)
    for i in range(3):
        line(c, [(x - u * .55, y - u * .4 + i * u * .25), (x + u * .55, y - u * .4 + i * u * .25)], 4, "#9AA7B2")
    rect(c, x - u * .6, y + u * .42, u * 1.2, u * .4, "#E6F4EC", r=4)
    text(c, "$$$", x, y + u * .72, u * .34, "#1F8A4C", bold=True)
    circ(c, x + u * .45, y + u * .1, u * .25, "#D9483B", 4)


ITEMS = dict(invoice=i_invoice, pizza=i_pizza, coin=i_coin, server=i_server, car=i_car, juice=i_juice, probe=i_probe, tape=i_tape, keyboard=i_keyboard, oldpc=i_oldpc, decanter=i_decanter, ring=i_ring, camera=i_camera, film=i_film, pipe=i_pipe, bill=i_bill, vacuum=i_vacuum, drive=i_drive, cola=i_cola, trash=i_trash, ticket=i_ticket, phone=i_phone, cash=i_cash, box=i_box, paper=i_paper, cards=i_cards, parcel=i_parcel, bag=i_bag)


# ---------- shot presets (ANIMATION UPGRADE step 3, Dec 30): "shot": "wide" | "medium" | "close" | "push" ----------
# Used only when a scene has no "cam". The camera finds the first person's final spot and frames the face, so a
# punchline can cut wide -> close without hand-picked numbers. "push" is a slow, strong push from medium to close.
SHOT_Z = {"wide": (1.0, 1.05, 0), "medium": (1.28, 1.38, 110), "close": (1.75, 1.88, 65), "push": (1.25, 1.8, 65)}


def shot_cam(sc):
    kind = sc.get("shot")
    if kind not in SHOT_Z:
        return None
    z1, z2, up = SHOT_Z[kind]
    if kind == "wide" or not sc.get("cast"):
        return [960, 540, z1, 960, 540, z2]
    a = sc["cast"][0]
    x = a["x"][-1] if isinstance(a.get("x"), list) else a.get("x", 960)
    s = a.get("size", 1)
    y = 900 - 400 * s + up                                          # head sits ~400*size above the ground
    x = min(max(x, 960 - 960 * (1 - 1 / z2)), 960 + 960 * (1 - 1 / z2))
    return [x, y + 15, z1, x, y, z2]


def i_toybox(c, x, y, u):
    """a plain boxed space toy (no real characters): window box, a little silver rocket inside"""
    rect(c, x - u * 1.0, y - u * 1.5, u * 2.0, u * 3.0, "#2F6DB5", r=u * .1, line=5)
    rect(c, x - u * .75, y - u * 1.05, u * 1.5, u * 1.9, "#BFE9FF", r=u * .06, line=4)
    poly(c, [(x, y - u * .9), (x + u * .28, y - u * .3), (x + u * .28, y + u * .45), (x - u * .28, y + u * .45), (x - u * .28, y - u * .3)], "#C3CCD4", 4)
    poly(c, [(x - u * .28, y + u * .1), (x - u * .55, y + u * .6), (x - u * .28, y + u * .45)], "#D9483B", 3)
    poly(c, [(x + u * .28, y + u * .1), (x + u * .55, y + u * .6), (x + u * .28, y + u * .45)], "#D9483B", 3)
    circ(c, x, y - u * .2, u * .12, "#2F6DB5", 3)
    rect(c, x - u * 1.0, y - u * 1.5, u * 2.0, u * .38, "#FFD84D", r=u * .1, line=4)
    text(c, "SPACE TOY", x, y - u * 1.28, u * .26, "#15151A", bold=True)
    rect(c, x - u * 1.0, y + u * 1.05, u * 2.0, u * .45, "#D9483B", r=u * .1, line=4)


def i_candy(c, x, y, u):
    """a bag of plain candy pieces (no brand), a few spilling out"""
    poly(c, [(x - u * .9, y - u * 1.1), (x + u * .9, y - u * 1.1), (x + u * 1.0, y + u * .9), (x - u * 1.0, y + u * .9)], "#E8A33D", 5)
    rect(c, x - u * .95, y - u * 1.3, u * 1.9, u * .3, "#B5532E", r=4, line=4)
    text(c, "CANDY", x, y - u * .35, u * .42, "#FFFFFF", bold=True)
    for i, (dx, dy, col) in enumerate(((-.5, .35, "#D9483B"), (0, .5, "#FFD84D"), (.5, .35, "#7A3E1D"), (1.3, .95, "#D9483B"), (1.65, .8, "#FFD84D"))):
        circ(c, x + dx * u, y + dy * u, u * .2, col, 3)


def i_search(c, x, y, u):
    """a 1990s web page with a plain search box (no real logo)"""
    rect(c, x - u * 1.6, y - u * 1.1, u * 3.2, u * 2.2, "#FFFFFF", r=u * .1, line=5)
    rect(c, x - u * 1.6, y - u * 1.1, u * 3.2, u * .32, "#9AA7B2", r=u * .1, line=4)
    for i, col in enumerate(("#D9483B", "#FFD84D", "#2FAE7B")):
        circ(c, x - u * 1.4 + i * u * .22, y - u * .94, u * .07, col, 0)
    text(c, "SEARCH", x, y - u * .35, u * .4, "#2F6DB5", bold=True)
    rect(c, x - u * 1.2, y + u * .05, u * 2.4, u * .38, "#F4F1EA", r=u * .18, line=4)
    rect(c, x - u * .45, y + u * .6, u * .9, u * .32, "#2F6DB5", r=u * .1, line=3)


def i_offer(c, x, y, u):
    """a fat envelope with a big money offer sticking out"""
    rect(c, x - u * .95, y - u * 1.25, u * 1.9, u * 1.4, "#FFFFFF", r=u * .05, line=5)
    text(c, "OFFER", x, y - u * .98, u * .34, "#2F6DB5", bold=True)
    text(c, "$44.6B", x, y - u * .52, u * .5, "#1F8A4C", bold=True)
    rect(c, x - u * 1.2, y - u * .2, u * 2.4, u * 1.4, "#F4B942", r=u * .08, line=5)
    line(c, [(x - u * 1.15, y - u * .15), (x, y + u * .6), (x + u * 1.15, y - u * .15)], 5)


def i_portal(c, x, y, u):
    """a crowded 1990s home page (plain, no real logo)"""
    rect(c, x - u * 1.6, y - u * 1.2, u * 3.2, u * 2.4, "#FFFFFF", r=u * .1, line=5)
    rect(c, x - u * 1.6, y - u * 1.2, u * 3.2, u * .5, "#7C5CBF", r=u * .1, line=4)
    text(c, "THE INTERNET", x, y - u * .95, u * .3, "#FFFFFF", bold=True)
    for i, (t, col) in enumerate((("MAIL", "#4F93CC"), ("NEWS", "#E4604E"), ("SPORTS", "#2FAE7B"), ("STOCKS", "#F4B942"))):
        bx, by = x - u * 1.45 + (i % 2) * u * 1.5, y - u * .52 + (i // 2) * u * .84
        rect(c, bx, by, u * 1.4, u * .7, col, r=u * .06, line=3)
        text(c, t, bx + u * .7, by + u * .35, u * .3, "#FFFFFF", bold=True)


def i_newcan(c, x, y, u):
    """a plain red soda can that just says NEW (no real logo)"""
    rect(c, x - u * .55, y - u * 1.0, u * 1.1, u * 2.0, "#D9483B", r=u * .16, line=5)
    rect(c, x - u * .45, y - u * 1.12, u * .9, u * .2, "#C3CCD4", r=u * .06, line=4)
    rect(c, x - u * .45, y + u * .92, u * .9, u * .18, "#C3CCD4", r=u * .06, line=4)
    rect(c, x - u * .55, y - u * .32, u * 1.1, u * .62, "#FFFFFF", line=3)
    text(c, "NEW", x, y, u * .46, "#D9483B", bold=True)


def i_crate(c, x, y, u):
    """a stack of soda crates, somebody is hoarding"""
    for r in range(3):
        for q in range(3):
            bx, by = x + (q - 1) * u * 1.15 - u * .55, y - r * u * .95
            for b in range(3):
                rect(c, bx + u * .12 + b * u * .32, by - u * .34, u * .2, u * .5, "#6B3F26", r=3, line=3)
                rect(c, bx + u * .15 + b * u * .32, by - u * .42, u * .14, u * .1, "#F4B942", line=2)
            rect(c, bx, by, u * 1.1, u * .6, "#D9483B", r=4, line=4)
            rect(c, bx + u * .33, by + u * .18, u * .44, u * .16, "#8E2B22", r=4)


def i_carfront(c, x, y, u):
    """a 1950s car from the front, with the tall oval grille everybody laughed at"""
    for sg in (-1, 1):
        rect(c, x + sg * u * 1.05 - u * .22, y + u * .45, u * .44, u * .6, "#22252C", r=u * .1, line=4)
    poly(c, [(x - u * .85, y - u * .35), (x - u * .62, y - u * 1.05), (x + u * .62, y - u * 1.05), (x + u * .85, y - u * .35)], "#BFE9FF", 5)
    rect(c, x - u * 1.45, y - u * .4, u * 2.9, u * 1.05, "#E07A5F", r=u * .25, line=5)
    for sg in (-1, 1):
        circ(c, x + sg * u * .8, y - u * .05, u * .2, "#FFF6D0", 4)
        circ(c, x + sg * u * 1.18, y - u * .05, u * .2, "#FFF6D0", 4)
    c.save()
    c.translate(x, y + u * .05)
    c.scale(.55, 1)
    circ(c, 0, 0, u * .6, "#C3CCD4", 6)
    circ(c, 0, 0, u * .38, "#2B2F3A", 5)
    c.restore()
    rect(c, x - u * 1.5, y + u * .55, u * 3.0, u * .22, "#C3CCD4", r=u * .1, line=4)


ITEMS.update(toybox=i_toybox, candy=i_candy, search=i_search, offer=i_offer, portal=i_portal, newcan=i_newcan, crate=i_crate,
             carfront=i_carfront)


# ---------- effects. world=True ones move with the camera ----------
def f_prop(c, f, t, k, p):
    """{"k":"prop","art":"bag","x","y","size"}: an item standing in the set"""
    s = f.get("size", 60) * pop(k)
    if s > 1:
        ITEMS[f["art"]](c, f["x"], f["y"] + math.sin(t * 2) * 4, s)


def f_desk(c, f, t, k, p):
    desk(c, f.get("x", 900), f.get("w", 560), f.get("col", "#9C6238"))
    if f.get("pc", True):
        x = f.get("x", 900) + f.get("w", 560) * f.get("at_x", .55)
        rect(c, x - 14, 650, 28, 42, "#8A949E", line=4)
        rect(c, x - 130, 500, 260, 160, "#2B2F3A", r=10, line=6)
        rect(c, x - 116, 514, 232, 132, f.get("screen", "#9AD4F5"))
        for i in range(4):
            rect(c, x - 100, 532 + i * 26, 60 + (i * 57 + int(t * 3) * 23) % 130, 12, "#FFFFFF", r=4)


def f_table(c, f, t, k, p):
    rect(c, 320, 720, 1280, 44, "#8A5A3C", r=20, line=7)
    for x in (470, 1410):
        rect(c, x, 764, 40, 130, "#6E4530", line=6)


def f_bubble(c, f, t, k, p):
    x, y = f["x"], f["y"]
    size = f.get("size", 46)
    lines = wrap(c, f["t"], size, f.get("w", 520))
    tw = max(width(c, s, size) for s in lines) + 70
    th = len(lines) * size * 1.25 + 46
    s = pop(k)
    if s <= 0.01:
        return
    top = c.user_to_device(x, y - th / 2)[1]
    scale = c.user_to_device_distance(0, 1)[1]
    if top < 24 * scale:
        y += (24 * scale - top) / scale
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    tail = f.get("tail", -1)
    poly(c, [(tail * 10, th / 2 - 8), (tail * 70, th / 2 - 8), (tail * 88, th / 2 + 62)], "#FFFFFF", 6)
    rect(c, -tw / 2, -th / 2, tw, th, f.get("col", "#FFFFFF"), r=34, line=6)
    rect(c, min(tail * 14, tail * 66), th / 2 - 14, 52, 13, f.get("col", "#FFFFFF"))
    for i, ln in enumerate(lines):
        text(c, ln, 0, -th / 2 + 23 + size * 1.25 * (i + .5), size, f.get("ink", INK), BODY)
    c.restore()


def f_fly(c, f, t, k, p):
    """money flying from one point to another"""
    x0, y0, x1, y1 = f["path"]
    for i in range(f.get("n", 9)):
        q = (t * .75 - i * .13)
        if q < 0 or k <= 0:
            continue
        q = q % 1.25
        if q > 1:
            continue
        x, y = lerp(x0, x1, q), lerp(y0, y1, q) - math.sin(q * math.pi) * f.get("arc", 170)
        c.save()
        c.translate(x, y)
        c.rotate(math.sin(t * 5 + i) * .5)
        rect(c, -38, -20, 76, 40, "#4FAE6A", r=5, line=4)
        circ(c, 0, 0, 11, "#DDF3E2")
        c.restore()


def f_rain(c, f, t, k, p):
    for i in range(34):
        sp = 260 + (i * 37) % 170
        y = ((i * 173) % 1300 + t * sp) % 1350 - 120
        x = (i * 271) % 2000 - 40 + math.sin(t * 1.5 + i) * 30
        c.save()
        c.translate(x, y)
        c.rotate(math.sin(t * 2.4 + i * 2) * .8)
        rect(c, -42, -22, 84, 44, f.get("col", "#4FAE6A"), r=5, line=4)
        circ(c, 0, 0, 12, "#DDF3E2")
        c.restore()


def f_phone(c, f, t, k, p):
    """Big phone with messages that pop in. msgs: [["them"|"me", text], ...]"""
    s = pop(min(1, k))
    x, w, h = f.get("x", 1400), 560, 900
    c.save()
    c.translate(x, 560 + (1 - s) * 900)
    c.rotate(f.get("rot", .03))
    rect(c, -w / 2, -h / 2, w, h, "#15151A", r=62)
    rect(c, -w / 2 + 18, -h / 2 + 18, w - 36, h - 36, "#F2F4F8", r=46)
    rect(c, -w / 2 + 18, -h / 2 + 18, w - 36, 96, f.get("bar", "#FFFFFF"), r=46)
    rect(c, -w / 2 + 18, -h / 2 + 80, w - 36, 34, f.get("bar", "#FFFFFF"))
    text(c, f.get("name", "Unknown number"), 0, -h / 2 + 70, 32, INK, BODY)
    y = -h / 2 + 140
    ms = f.get("msgs", [])
    for i, (who, m) in enumerate(ms):
        at = f.get("at", 0) + .06 + i * f.get("gap", .24)
        q = (p - at) * f["_dur"] / .25
        if q <= 0:
            break
        q = pop(min(1, q))
        if m == "IMG":
            bh, bw = 300, 360
        else:
            lines = wrap(c, m, 42, 390)
            bh, bw = len(lines) * 52 + 34, max(width(c, s_, 42) for s_ in lines) + 44
        bx = -w / 2 + 38 if who == "them" else w / 2 - 38 - bw
        c.save()
        c.translate(bx + (0 if who == "them" else bw), y + bh)
        c.scale(q, q)
        c.translate(-(0 if who == "them" else bw), -bh)
        rect(c, 0, 0, bw, bh, "#DFE4EC" if who == "them" else "#3B82F6", r=26)
        if m == "IMG":                                               # a fake hospital selfie, our stick version
            rect(c, 14, 14, bw - 28, bh - 28, "#BFD9E8", r=16)
            rect(c, 40, 170, bw - 80, 100, "#FFFFFF", r=14, line=4)
            circ(c, 120, 140, 46, "#FFFFFF", 8)
            circ(c, 108, 135, 6, INK)
            circ(c, 136, 135, 6, INK)
            line(c, [(106, 160), (136, 160)], 5)
            line(c, [(240, 30), (240, 170)], 6)
            rect(c, 218, 40, 44, 60, "#9AD4F5", r=8, line=4)
        else:
            for j, ln in enumerate(lines):
                text(c, ln, 22, 17 + 52 * (j + .5), 42, INK if who == "them" else "#FFFFFF", BODY, "l")
        c.restore()
        y += bh + 20
    c.restore()


def f_words(c, f, t, k, p):
    """Big punch words. {"t": "EVERYONE WAS FAKE", "y": 900, "col": "#FFD84D"}"""
    s = pop(k)
    if s <= .01:
        return
    size = f.get("size", 120)
    lines = f["t"].split("|")
    while max(width(c, ln, size, DISPLAY) for ln in lines) > MAXW[0]:
        size -= 4
    c.save()
    c.translate(f.get("x", 960), f.get("y", 910))
    c.scale(s, s)
    c.rotate(f.get("rot", -.015))
    for i, ln in enumerate(lines):
        text(c, ln, 0, (i - (len(lines) - 1) / 2) * size * 1.22, size, f.get("col", "#FFFFFF"), stroke=size * .2)
    c.restore()


def f_count(c, f, t, k, p):
    """Number that counts up. {"to": 70000, "pre": "$", "suf": "", "label": "..."}"""
    if k <= 0:
        return
    q = 1 - (1 - min(1, k * (max(1.0, f.get("rate", .22)) if VERT[0] else f.get("rate", .22)))) ** 3
    v = f.get("from", 0) + (f["to"] - f.get("from", 0)) * q
    s = f.get("pre", "$") + f"{v:,.{f.get('dec', 0)}f}" + f.get("suf", "")
    y = f.get("y", 470)
    size = f.get("size", 230)
    while width(c, s, size, DISPLAY) > MAXW[0]:
        size -= 5
    z = 1 + .06 * max(0, math.sin(min(1, max(0, (k - 4.5) / 1.2)) * math.pi))
    c.save()
    c.translate(f.get("x", 960), y)
    c.scale(z, z)
    text(c, s, 0, 0, size, f.get("col", "#FFFFFF"), stroke=size * .16)
    if f.get("label"):
        text(c, f["label"], 0, size * .92, 58, "#FFFFFF", BODY, stroke=14)
    c.restore()


def f_stamp(c, f, t, k, p):
    if k <= 0:
        return
    s = lerp(3.2, 1, ease(k * 1.6))
    c.save()
    c.translate(f.get("x", 960), f.get("y", 540))
    c.rotate(f.get("rot", -.2))
    c.scale(s, s)
    size = f.get("size", 130)
    w = width(c, f["t"], size, DISPLAY) + 70
    c.push_group()
    rect(c, -w / 2, -size * .75, w, size * 1.5, "#FFFFFF", r=16)
    c.set_source_rgb(*rgb("#D9483B"))
    c.set_line_width(14)
    c.rectangle(-w / 2 + 14, -size * .75 + 14, w - 28, size * 1.5 - 28)
    c.stroke()
    text(c, f["t"], 0, 0, size, "#D9483B")
    c.pop_group_to_source()
    c.paint_with_alpha(min(1, k * 2))
    c.restore()


def f_doc(c, f, t, k, p):
    """Paper. {"title","rows":[...],"total","x","y","rot","w"}"""
    s = pop(k)
    if s <= .01:
        return
    w = f.get("w", 520)
    rows = f.get("rows", [])
    h = 170 + len(rows) * 62 + (90 if f.get("total") else 20)
    c.save()
    c.translate(f.get("x", 960), f.get("y", 500) + (1 - s) * 600)
    c.rotate(f.get("rot", -.04))
    c.scale(f.get("s", 1), f.get("s", 1))
    rect(c, -w / 2 + 12, -h / 2 + 14, w, h, "#000000", a=.25)
    rect(c, -w / 2, -h / 2, w, h, "#FFFDF6", line=6)
    rect(c, -w / 2, -h / 2, w, 92, f.get("col", "#2F6DB5"), line=6)
    size = 54
    while width(c, f["title"], size, DISPLAY) > w - 50:
        size -= 3
    text(c, f["title"], 0, -h / 2 + 46, size)
    for i, r in enumerate(rows):
        y = -h / 2 + 142 + i * 62
        if isinstance(r, list):
            text(c, r[0], -w / 2 + 34, y, 32, INK, BODY, "l")
            text(c, r[1], w / 2 - 34, y, 32, r[2] if len(r) > 2 else INK, BODY, "r")
        else:
            text(c, r, -w / 2 + 34, y, 32, INK, BODY, "l")
        line(c, [(-w / 2 + 34, y + 30), (w / 2 - 34, y + 30)], 2, "#C9CFD3")
    if f.get("total"):
        text(c, f["total"], 0, h / 2 - 54, 62, "#D9483B")
    c.restore()


def f_list(c, f, t, k, p):
    """Checklist that appears line by line"""
    for i, r in enumerate(f["rows"]):
        q = (p - f.get("at", 0) - i * f.get("gap", .25)) * f["_dur"] / .25
        if q <= 0:
            continue
        s = pop(min(1, q))
        y = f.get("y", 330) + i * f.get("step", 170)
        c.save()
        c.translate(f.get("x", 1260) + (1 - s) * 500, y)
        w = f.get("w", 1000)
        rect(c, -w / 2, -62, w, 124, "#FFFFFF", r=26, line=7)
        circ(c, -w / 2 + 70, 0, 40, "#D9483B", 6)
        text(c, str(i + 1), -w / 2 + 70, 0, 48)
        text(c, r, -w / 2 + 135, 0, 52, INK, BODY, "l")
        c.restore()


def f_call(c, f, t, k, p):
    """Video call wall. {"faces": 4, "mask": at} -> after mask every face turns into a glitching mannequin"""
    x, y, w, h = f.get("box", [460, 110, 1000, 560])
    rect(c, x - 20, y - 20, w + 40, h + 40, "#15151A", r=22)
    names = ["CFO", "Finance", "Legal", "Manager"]
    cols = ["#BFD9E8", "#F6D9A8", "#CFE8D5", "#E6D3F0"]
    fake = p > f.get("mask", 2)
    for i in range(4):
        bx, by = x + (i % 2) * (w / 2) + 6, y + (i // 2) * (h / 2) + 6
        bw, bh = w / 2 - 12, h / 2 - 12
        c.save()
        c.rectangle(bx, by, bw, bh)
        c.clip()
        rect(c, bx, by, bw, bh, "#2B1A1A" if fake else cols[i])
        j = math.sin(t * 60 + i * 9) * 14 if fake and int(t * 9 + i) % 3 == 0 else 0
        cx, cy = bx + bw / 2 + j, by + bh * .47
        r = bh * .26
        line(c, [(cx, cy + r), (cx, by + bh + 40)], 18, "#FF6A5C" if fake else INK)
        line(c, [(cx - 120, by + bh + 20), (cx, cy + r + 34), (cx + 120, by + bh + 20)], 18, "#FF6A5C" if fake else INK)
        circ(c, cx, cy, r, "#FFFFFF", 10)
        if i in (1, 3):
            c.new_path()
            c.arc(cx, cy, r * 1.05, math.pi * 1.0, TAU)
            c.close_path()
            c.set_source_rgb(*rgb(["#3B2A20", "#B5532E"][i // 2]))
            c.fill()
        if fake:
            for sg in (-1, 1):
                for a_ in (-1, 1):
                    line(c, [(cx + sg * r * .38 - 13, cy - 8 - 13 * a_), (cx + sg * r * .38 + 13, cy - 8 + 13 * a_)], 8, "#D9483B")
            line(c, [(cx - 22, cy + r * .5), (cx + 22, cy + r * .5)], 7, "#D9483B")
            for q in range(5):
                rect(c, bx, by + (q * 61 + t * 190) % bh, bw, 7, "#FF6A5C", a=.35)
        else:
            circ(c, cx - r * .36, cy + r * .1, 7, INK)
            circ(c, cx + r * .36, cy + r * .1, 7, INK)
            o = 4 + abs(math.sin(t * (7 + i) + i)) * 13 if i == int(t * .9) % 4 else 3
            rect(c, cx - 15, cy + r * .5 - o / 2, 30, o, INK, r=3)
        rect(c, bx + 14, by + bh - 50, 150, 38, "#15151A", r=8)
        text(c, "FAKE" if fake else names[i], bx + 89, by + bh - 31, 24, "#FF6A5C" if fake else "#FFFFFF", BODY)
        c.restore()


def f_chart(c, f, t, k, p):
    """Line chart that draws itself. {"kind": "up"|"steady"|"crash", "box": [...], "title"}"""
    x, y, w, h = f.get("box", [560, 140, 800, 480])
    if VERT[0]:                                                      # Shorts: above the heads, never over a face
        x, y, w, h = 660, min(y, -560), 600, 370
    rect(c, x, y, w, h, "#FFFFFF", r=14, line=8)
    if f.get("title"):
        text(c, f["title"], x + w / 2, y + 52, 44, INK)
    left = f.get("_dur", 5) * (1 - f.get("at", 0))                  # always finishes before the cut
    q = ease(k * .3 / max(.6, min(2.5, left * .62))) if k > 0 else 0
    pts = []
    for i in range(61):
        u = i / 60
        if u > q:
            break
        kind = f.get("kind", "up")
        v = {"up": u ** 1.6 + .03 * math.sin(u * 30), "steady": u * .85,
             "crash": (.25 + u * .8 if u < .62 else .75 - (u - .62) * 2) + .03 * math.sin(u * 40)}[kind]
        pts.append((x + 50 + u * (w - 100), y + h - 50 - max(-.02, v) * (h - 160)))
    line(c, [(x + 45, y + 90), (x + 45, y + h - 45), (x + w - 45, y + h - 45)], 6, "#9AA7B2")
    if len(pts) > 1:
        col = "#D9483B" if f.get("kind") == "crash" and q > .62 else "#2FAE7B"
        line(c, pts, 13, col)
        circ(c, *pts[-1], 15, col, 5)


def f_date(c, f, t, k, p):
    s = pop(k)
    if s <= .01:
        return
    c.save()
    c.translate(f.get("x", 300), f.get("y", 300))
    c.scale(s, s)
    c.rotate(-.05)
    rect(c, -150, -110, 300, 220, "#FFFFFF", r=20, line=7)
    rect(c, -150, -110, 300, 72, "#D9483B", r=20, line=7)
    text(c, f["top"], 0, -74, 46)
    text(c, f["t"], 0, 36, f.get("size", 92), INK)
    c.restore()


def f_tag(c, f, t, k, p):
    """Name tag in the world"""
    s = pop(k)
    if s <= .01:
        return
    z = f.get("size", 38)
    w = width(c, f["t"], z) + z * 1.3
    c.save()
    c.translate(f["x"], f["y"])
    c.scale(s, s)
    rect(c, -w / 2, -z * .9, w, z * 1.8, f.get("col", "#15151A"), r=16)
    text(c, f["t"], 0, 0, z, f.get("ink", "#FFFFFF"), BODY)
    c.restore()


def f_sign(c, f, t, k, p):
    x, y = f.get("x", 1300), f.get("y", 800)
    for dx in (-200, 200):
        rect(c, x + dx - 12, y - 220, 24, 280, "#8A5A3C", line=5)
    rect(c, x - 290, y - 400, 580, 230, "#FFFFFF", r=10, line=8)
    for i, ln in enumerate(f["t"].split("|")):
        text(c, ln, x, y - 330 + i * 88, 64 if i == 0 else 46, "#2F6DB5" if i == 0 else INK)


def f_plane(c, f, t, k, p):
    x = lerp(f.get("x0", -300), f.get("x1", 2200), p)
    y = f.get("y", 300) + math.sin(t * 1.4) * 12
    c.save()
    c.translate(x, y)
    if f.get("ghost"):
        c.push_group()
    poly(c, [(-190, -10), (-240, -110), (-180, -110), (-120, -20)], "#E4604E", 6)
    rect(c, -200, -45, 420, 90, "#FFFFFF", r=45, line=7)
    poly(c, [(-30, 12), (50, 12), (-60, 130), (-110, 130)], "#C9CFD3", 6)
    for i in range(6):
        circ(c, -120 + i * 46, -12, 11, "#9AD4F5", 4)
    if f.get("ghost"):
        c.pop_group_to_source()
        c.paint_with_alpha(.5 if int(t * 4) % 2 else .25)
    c.restore()


def f_bars(c, f, t, k, p):
    """Jail bars in front"""
    d = ease(k)
    for x in range(88 - 190, W, 190):
        rect(c, x, -60 - (1 - d) * 1200, 34, 1200, "#2B2F3A", line=5)
        rect(c, x + 8, -60 - (1 - d) * 1200, 8, 1200, "#59616E")


def f_level(c, f, t, k, p):
    """Level card: big number, name, amount"""
    n = f["n"]
    s = pop(min(1, t / .3))
    c.save()
    c.translate(960, 440)
    c.scale(s, s)
    c.rotate(-.04)
    text(c, f"LEVEL {n}", 0, -90, 330, "#FFFFFF", stroke=56)
    c.restore()
    if t > .35:
        s = pop(min(1, (t - .35) / .25))
        c.save()
        c.translate(960, 730)
        c.scale(s, s)
        size = 88
        while width(c, f["t"], size, DISPLAY) > 1500:
            size -= 3
        w = width(c, f["t"], size, DISPLAY) + 100
        rect(c, -w / 2, -80, w, 160, "#15151A", r=20)
        text(c, f["t"], 0, 0, size, "#FFD84D")
        c.restore()
    for i in range(10):                                              # ladder of dots: how far up we are
        on = i < n
        circ(c, 960 + (i - 4.5) * 92, 950, 30 if i == n - 1 else 21, "#FFD84D" if on else "#FFFFFF", 6, a=1 if on else .45)


def f_bigcap(c, f, t, k, p):
    """Inside of a bottle cap with a number. {"t": "349", "x","y","size"}"""
    s = pop(k) * f.get("size", 1)
    if s <= .01:
        return
    c.save()
    c.translate(f.get("x", 960), f.get("y", 560))
    c.scale(s, s)
    c.rotate(math.sin(t * 1.6) * .06)
    pts = [(math.cos(i * TAU / 84) * (292 if i % 4 < 2 else 262), math.sin(i * TAU / 84) * (292 if i % 4 < 2 else 262)) for i in range(84)]
    poly(c, pts, f.get("col", "#2F6DB5"), 8)
    circ(c, 0, 0, 222, "#E5EAEE", 7)
    circ(c, 0, 0, 190, "#FFFFFF")
    text(c, f["t"], 0, 0, 190 if len(f["t"]) < 4 else 120, "#D9483B")
    c.restore()


def f_tv(c, f, t, k, p):
    """Old TV showing a number, one digit at a time. {"t": "349"}"""
    x, y = f.get("x", 960), f.get("y", 600)
    for sg in (-1, 1):
        line(c, [(x, y - 190), (x + sg * 90, y - 310)], 8)
    rect(c, x - 270, y - 200, 540, 400, "#8A5A3C", r=36, line=8)
    rect(c, x - 236, y - 168, 390, 336, "#14203F", r=40, line=6)
    for i in range(2):
        circ(c, x + 212, y - 90 + i * 90, 26, "#E8C268", 5)
    n = len(f["t"])
    for i, ch in enumerate(f["t"]):
        a = (p - f.get("at", 0) - f.get("gap", .2) * i) * f["_dur"] / .2
        if i < f.get("pre", 0):                                      # digits already up there
            a = 1
        if a > 0:
            c.save()
            c.translate(x - 41 + (i - (n - 1) / 2) * 112, y)
            z = pop(min(1, a))
            c.scale(z, z)
            text(c, ch, 0, 0, 200, "#FFD84D", stroke=16)
            c.restore()


def f_crowd(c, f, t, k, p):
    """Rows of people. {"act": "cheer"|"angry", "y": 930}"""
    cols = ["#E4604E", "#4F93CC", "#F4B942", "#2FAE7B", "#7C5CBF", "#F28AA5"]
    for r in range(3):
        for i in range(13):
            x = 960 + (i - 6) * 108 + (r % 2) * 54
            j = abs(math.sin(t * (7 + i % 3) + i * 1.9 + r)) * 22
            y = f.get("y", 790) + r * 92 - j
            for sg in (-1, 1):
                line(c, [(x, y + 62), (x + sg * 40, y + 8), (x + sg * (34 + 8 * math.sin(t * 9 + i)), y - 62)], 13)
            line(c, [(x, y + 30), (x, y + 200)], 15)
            circ(c, x, y, 34, "#FFFFFF", 9)
            if (i + r) % 2:
                c.new_path()
                c.arc(x, y - 10, 35, math.pi, TAU)
                c.close_path()
                c.set_source_rgb(*rgb(cols[(i * 5 + r) % 6]))
                c.fill()
            for sg in (-1, 1):
                circ(c, x + sg * 11, y - 1, 4, INK)
                if f.get("act") == "angry":
                    line(c, [(x + sg * 5, y - 10), (x + sg * 18, y - 17)], 5)
            c.new_path()
            c.arc(x, y + 14, 9, 0, TAU if f.get("act") == "angry" else math.pi)
            c.set_source_rgb(*rgb(INK))
            c.fill()


def captions(c, w, h, caps, t):
    """Shorts: 1-3 big words at a time, the one being said is yellow. caps = [[(word, start, end), ...], ...]"""
    for i, ch in enumerate(caps):
        end = caps[i + 1][0][1] if i + 1 < len(caps) else 1e9
        if not ch[0][1] <= t < end and not (i == 0 and t < ch[0][1]):
            continue
        size = 104
        ws = [x[0].upper() for x in ch]
        while width(c, " ".join(ws), size, DISPLAY) > w * .84:
            size -= 4
        gap = size * .26
        tot = sum(width(c, x, size, DISPLAY) for x in ws) + gap * (len(ws) - 1)
        z = .86 + .14 * pop(min(1, (t - ch[0][1]) / .12)) if t > ch[0][1] else .86
        c.save()
        c.translate(w / 2, CAP_Y)
        c.scale(z, z)
        x = -tot / 2
        for word, (_, a, b) in zip(ws, ch):
            on = a <= t < b or (word is ws[-1] and t >= b)
            ww = width(c, word, size, DISPLAY)
            text(c, word, x + ww / 2, 0, size, "#FFD84D" if on else "#FFFFFF", stroke=size * .2)
            x += ww + gap
        c.restore()
        return


def f_jet(c, f, t, k, p):
    """Fighter jet that hovers or crosses. {"x0","x1","y","size"}"""
    x = lerp(f.get("x0", 960), f.get("x1", 960), p)
    y = f.get("y", 420) + math.sin(t * 2.2) * 14
    z = f.get("size", 1.0) * pop(k)
    if z <= .01:
        return
    c.save()
    c.translate(x, y)
    c.scale(z * (-1 if f.get("flip") else 1), z)
    poly(c, [(-260, 0), (200, -30), (300, 0), (200, 30)], "#8A949E", 7)
    poly(c, [(-40, 0), (80, 0), (-120, 170), (-190, 170)], "#6F7A84", 6)
    poly(c, [(-40, 0), (80, 0), (-120, -150), (-190, -150)], "#7C8790", 6)
    poly(c, [(-260, 0), (-200, 0), (-300, -110), (-330, -110)], "#6F7A84", 6)
    poly(c, [(90, -20), (190, -24), (160, -50), (110, -50)], "#9AD4F5", 5)
    for dy in (40, 60):
        line(c, [(-20, dy + 20), (-20, dy + 60 + math.sin(t * 30) * 10)], 10, "#FFD84D")
    c.restore()


def f_snow(c, f, t, k, p):
    """Falling snow over everything"""
    for i in range(110):
        x = (i * 397 + math.sin(t + i) * 30) % 3600 - 800
        y = (i * 211 + t * (90 + i % 5 * 25)) % 1500 - 300
        circ(c, x, y, 5 + i % 4 * 2, "#FFFFFF", a=.85)


CAP_Y, LIFT = 1330, 130                                              # Shorts: caption line, and how far the ground is raised
MAXW = [1700]
VERT = [False]                                                       # drawing a Short
BUSY = [False]                                                       # big words on top: hide wall signs behind them
FX = {"jet": (f_jet, 1), "snow": (f_snow, 1), "bigcap": (f_bigcap, 1), "tv": (f_tv, 1), "crowd": (f_crowd, 1), "prop": (f_prop, 1), "desk": (f_desk, 1), "table": (f_table, 1), "bubble": (f_bubble, 1), "fly": (f_fly, 1),
      "tag": (f_tag, 1), "sign": (f_sign, 1), "plane": (f_plane, 1), "chartw": (f_chart, 1), "callw": (f_call, 1),
      "rain": (f_rain, 1), "phone": (f_phone, 0), "words": (f_words, 0), "count": (f_count, 0), "stamp": (f_stamp, 0),
      "doc": (f_doc, 0), "list": (f_list, 0), "call": (f_call, 0), "chart": (f_chart, 0), "date": (f_date, 0),
      "bars": (f_bars, 0), "level": (f_level, 0)}
BACK = {"tv", "crowd", "rain", "desk", "table", "sign", "plane", "chartw", "callw"}         # drawn behind the people


def hud(c, h, t):
    lv, amt = h
    text_w = width(c, lv, 46, DISPLAY) + 52
    rect(c, 44, 40, text_w, 82, "#15151A", r=18)
    text(c, lv, 44 + text_w / 2, 81, 46, "#FFD84D")
    if amt:
        aw = width(c, amt, 46, DISPLAY) + 52
        rect(c, 56 + text_w, 40, aw, 82, "#D9483B", r=18)
        text(c, amt, 56 + text_w + aw / 2, 81, 46)


def frame(sc, t, dur, size=(W, H)):
    """One frame as a cairo surface (BGRA bytes, size[0]*4 stride)."""
    w, h = size
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, w, h)
    c = cairo.Context(s)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.set_line_join(cairo.LINE_JOIN_ROUND)
    p = t / dur
    vertical = h > w
    base = h / H if vertical else w / W
    MAXW[0] = 1330 if vertical else 1700
    VERT[0] = vertical
    BUSY[0] = vertical and any(f["k"] in ("words", "count", "stamp", "chart") for f in sc.get("fx", []))
    name, night = sc.get("set", "living"), bool(sc.get("night"))
    cast = sc.get("cast", [])
    if not vertical and cast and any(f["k"] == "list" for f in sc.get("fx", [])):    # a checklist never covers anybody
        spots = [430] if len(cast) == 1 else [250, 600, 420][:len(cast)]
        cast = [dict(a, x=spots[min(i, len(spots) - 1)]) for i, a in enumerate(cast)]
        sc = dict(sc, cam=[960, 540, 1.0, 960, 540, 1.04])
    cam = list(sc.get("cam") or shot_cam(sc) or [960, 540, 1.0, 960, 530, 1.07])
    if len(cam) == 3:
        cam = cam + [cam[0], cam[1], cam[2] * 1.06]
    q = ease(p) * .6 + p * .4
    cx, cy, z = (lerp(cam[i], cam[i + 3], q) for i in range(3))
    if any(f["k"] == "stamp" and 0 < (p - f.get("at", 0)) * dur - .3 < .25 for f in sc.get("fx", [])):
        cx += math.sin(t * 90) * 9                                   # the stamp lands: short shake
        cy += math.cos(t * 80) * 7
    fx = [dict(f, _dur=dur) for f in sc.get("fx", [])]
    if not cast:                                                     # nobody in the shot: the words can't come in late
        for f in fx:
            if f["k"] in ("words", "count"):
                f["at"] = min(f.get("at", 0), .04)

    def run(f, fn):
        k = (p - f.get("at", 0)) * dur / .3
        if not f.get("at"):                                          # no empty first frame; shot 1 opens fully drawn
            k = max(k, 1.6 if sc.get("_open") and f["k"] != "count" else .01)
        if k > 0 and p <= f.get("until", 9):
            fn(c, f, t, k if f["k"] in ("count", "chart", "chartw") else min(1.6, k), p)

    for far in (True, False):
        d = .45 if far else 1
        zz = 1 + (z - 1) * (.7 if far else 1)
        c.save()
        c.translate(w / 2, h / 2 - (LIFT if vertical else 0))
        c.scale(base * zz, base * zz)
        c.translate(-960 - (cx - 960) * d, -540 - (cy - 540) * d)
        SETS[name](c, t, night, far)
        if not far:
            for f in fx:
                if f["k"] in BACK or f.get("back"):
                    run(f, FX[f["k"]][0])
            for a in cast:
                person(c, dict(a, _env=sc.get("_env"), _night=name in DARK or (night and name in ("living", "bedroom", "office", "wallst"))), t, p, dur)
            for f in fx:
                if f["k"] not in BACK and not f.get("back") and FX[f["k"]][1]:
                    run(f, FX[f["k"]][0])
        c.restore()
    c.save()
    ui = w / W if not vertical else w / 1500
    c.translate(w / 2, h / 2)
    c.scale(ui, ui)
    c.translate(-960, -540)
    for f in fx:
        if not FX[f["k"]][1]:
            run(f, FX[f["k"]][0])
    if sc.get("hud") and not vertical:
        hud(c, sc["hud"], t)
    c.restore()
    if vertical and sc.get("_cap"):
        captions(c, w, h, sc["_cap"], t)
    s.flush()
    return s


if __name__ == "__main__":
    spec = json.load(open(sys.argv[1]))
    sc = spec["scenes"][int(sys.argv[2]) - 1]
    q = float(sys.argv[4]) if len(sys.argv) > 4 else .7
    frame(sc["toon"], 5 * q, 5, (1080, 1920) if "--short" in sys.argv else (W, H)).write_to_png(sys.argv[3])
