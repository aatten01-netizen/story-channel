"""Flat illustrations drawn in code (free, no stock sites). Each art(name, size) returns an RGBA image, cached.
Drawn at 2x and scaled down once for smooth edges. Scenes animate them (float, push-in, ring wobble)."""
from functools import lru_cache
from PIL import Image, ImageDraw, ImageFont

FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

INK = (24, 26, 32)
PAPER = (244, 241, 234)
RED = (217, 72, 59)
GOLD = (232, 163, 61)
GREEN = (86, 160, 96)
DGREEN = (52, 110, 64)
BLUE = (70, 120, 190)
GREY = (150, 146, 140)
DARK = (44, 47, 56)
BROWN = (156, 108, 66)
DBROWN = (112, 74, 44)


def _f(n):
    return ImageFont.truetype(FB, n)


def _canvas(s):
    im = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    return im, ImageDraw.Draw(im)


def phone(d, s):
    d.rounded_rectangle((s*.32, s*.12, s*.68, s*.88), radius=s*.05, fill=DARK)
    d.rounded_rectangle((s*.345, s*.17, s*.655, s*.80), radius=s*.02, fill=(30, 36, 48))
    d.ellipse((s*.43, s*.28, s*.57, s*.42), fill=GREY)
    d.text((s*.5, s*.50), "INCOMING", font=_f(int(s*.035)), fill=PAPER, anchor="mm")
    d.text((s*.5, s*.56), "CALL", font=_f(int(s*.035)), fill=PAPER, anchor="mm")
    d.ellipse((s*.37, s*.66, s*.45, s*.74), fill=RED)
    d.ellipse((s*.55, s*.66, s*.63, s*.74), fill=GREEN)
    for r in (0.40, 0.46):  # ring waves
        d.arc((s*(0.5-r), s*(0.5-r), s*(0.5+r), s*(0.5+r)), 200, 250, fill=GOLD, width=int(s*.018))
        d.arc((s*(0.5-r), s*(0.5-r), s*(0.5+r), s*(0.5+r)), 290, 340, fill=GOLD, width=int(s*.018))


def laptop(d, s):
    d.rounded_rectangle((s*.2, s*.25, s*.8, s*.65), radius=s*.02, fill=DARK)
    d.rectangle((s*.23, s*.28, s*.77, s*.62), fill=(60, 90, 140))
    d.polygon([(s*.12, s*.70), (s*.88, s*.70), (s*.82, s*.65), (s*.18, s*.65)], fill=GREY)
    d.ellipse((s*.6, s*.12, s*.86, s*.38), fill=RED)
    d.text((s*.73, s*.25), "!", font=_f(int(s*.16)), fill=PAPER, anchor="mm")


def badge(d, s):
    pts = [(s*.5, s*.12), (s*.8, s*.24), (s*.76, s*.6), (s*.5, s*.86), (s*.24, s*.6), (s*.2, s*.24)]
    d.polygon(pts, fill=GOLD)
    d.polygon([(x*0.8 + s*.1, y*0.8 + s*.1) for x, y in pts], fill=(200, 135, 45))
    d.ellipse((s*.38, s*.34, s*.62, s*.58), fill=GOLD)
    d.text((s*.5, s*.46), "★", font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", int(s*.14)),
           fill=(200, 135, 45), anchor="mm")


def idcard(d, s):
    d.rounded_rectangle((s*.15, s*.28, s*.85, s*.72), radius=s*.03, fill=PAPER)
    d.ellipse((s*.22, s*.37, s*.40, s*.55), fill=GREY)
    d.pieslice((s*.20, s*.52, s*.42, s*.74), 180, 360, fill=GREY)
    for i, wd in enumerate((.35, .28, .32)):
        d.rounded_rectangle((s*.47, s*(.40+i*.08), s*(.47+wd), s*(.44+i*.08)), radius=s*.01, fill=(190, 186, 178))
    d.ellipse((s*.66, s*.16, s*.9, s*.40), outline=RED, width=int(s*.03))
    d.line((s*.86, s*.36, s*.95, s*.45), fill=RED, width=int(s*.04))


def car(d, s):
    d.rounded_rectangle((s*.12, s*.45, s*.88, s*.66), radius=s*.06, fill=BLUE)
    d.polygon([(s*.28, s*.46), (s*.36, s*.30), (s*.64, s*.30), (s*.74, s*.46)], fill=BLUE)
    d.polygon([(s*.33, s*.45), (s*.39, s*.34), (s*.49, s*.34), (s*.49, s*.45)], fill=(180, 210, 240))
    d.polygon([(s*.53, s*.45), (s*.53, s*.34), (s*.62, s*.34), (s*.69, s*.45)], fill=(180, 210, 240))
    for x in (.3, .7):
        d.ellipse((s*(x-.08), s*.58, s*(x+.08), s*.74), fill=INK)
        d.ellipse((s*(x-.035), s*.625, s*(x+.035), s*.695), fill=GREY)


def warrant(d, s):
    d.rectangle((s*.25, s*.12, s*.75, s*.88), fill=PAPER)
    d.text((s*.5, s*.22), "WARRANT", font=_f(int(s*.06)), fill=INK, anchor="mm")
    for i in range(6):
        d.rectangle((s*.32, s*(.33+i*.07), s*(.68 - (i % 2)*.1), s*(.35+i*.07)), fill=(190, 186, 178))
    d.ellipse((s*.52, s*.66, s*.74, s*.84), outline=RED, width=int(s*.02))
    d.text((s*.63, s*.75), "SEAL", font=_f(int(s*.03)), fill=RED, anchor="mm")


def cash(d, s):
    for i in range(5):
        y = s*(.62 - i*.08)
        d.rounded_rectangle((s*.18, y, s*.82, y + s*.12), radius=s*.015, fill=GREEN, outline=DGREEN, width=int(s*.008))
        d.rectangle((s*.44, y, s*.56, y + s*.12), fill=PAPER)
    d.text((s*.5, s*.36), "$", font=_f(int(s*.09)), fill=DGREEN, anchor="mm")


def shoebox(d, s):
    for i in range(4):  # cash peeking out
        x = s*(.26 + i*.12)
        d.rounded_rectangle((x, s*.30 - (i % 2)*s*.04, x + s*.14, s*.52), radius=s*.01, fill=GREEN, outline=DGREEN,
                            width=int(s*.006))
    d.polygon([(s*.14, s*.45), (s*.86, s*.45), (s*.80, s*.84), (s*.20, s*.84)], fill=BROWN)
    d.rectangle((s*.12, s*.42, s*.88, s*.50), fill=DBROWN)
    d.polygon([(s*.10, s*.30), (s*.50, s*.18), (s*.56, s*.26), (s*.16, s*.38)], fill=DBROWN)  # lid tilted open


def secret(d, s):
    d.ellipse((s*.22, s*.18, s*.78, s*.74), fill=DARK)
    d.rectangle((s*.30, s*.38, s*.70, s*.46), fill=INK)  # blindfold bar
    d.rounded_rectangle((s*.47, s*.50, s*.53, s*.80), radius=s*.03, fill=PAPER)  # finger to lips
    d.ellipse((s*.40, s*.56, s*.60, s*.62), fill=RED)


def warning(d, s):
    d.polygon([(s*.5, s*.14), (s*.88, s*.82), (s*.12, s*.82)], fill=GOLD)
    d.polygon([(s*.5, s*.24), (s*.80, s*.77), (s*.20, s*.77)], fill=(250, 200, 90))
    d.text((s*.5, s*.58), "!", font=_f(int(s*.34)), fill=INK, anchor="mm")


def clock(d, s):
    d.ellipse((s*.18, s*.18, s*.82, s*.82), fill=PAPER, outline=DARK, width=int(s*.03))
    for i in range(12):
        import math
        a = math.radians(i * 30)
        d.line((s*(.5+.27*math.sin(a)), s*(.5-.27*math.cos(a)), s*(.5+.3*math.sin(a)), s*(.5-.3*math.cos(a))),
               fill=DARK, width=int(s*.012))
    d.line((s*.5, s*.5, s*.5, s*.28), fill=INK, width=int(s*.025))
    d.line((s*.5, s*.5, s*.66, s*.58), fill=RED, width=int(s*.02))


def notebook(d, s):
    d.rounded_rectangle((s*.24, s*.14, s*.72, s*.86), radius=s*.02, fill=PAPER)
    for i in range(9):
        d.line((s*.30, s*(.24+i*.065), s*.66, s*(.24+i*.065)), fill=(170, 190, 220), width=int(s*.006))
    d.line((s*.30, s*.14, s*.30, s*.86), fill=RED, width=int(s*.006))
    d.polygon([(s*.62, s*.70), (s*.84, s*.26), (s*.90, s*.29), (s*.68, s*.73)], fill=GOLD)
    d.polygon([(s*.62, s*.70), (s*.68, s*.73), (s*.61, s*.78)], fill=INK)


def hangup(d, s):
    phone(d, s)
    d.line((s*.18, s*.18, s*.82, s*.82), fill=RED, width=int(s*.06))


def keyword(d, s):
    d.rounded_rectangle((s*.12, s*.18, s*.88, s*.62), radius=s*.06, fill=PAPER)
    d.polygon([(s*.28, s*.60), (s*.24, s*.78), (s*.42, s*.61)], fill=PAPER)
    d.ellipse((s*.22, s*.30, s*.40, s*.48), outline=GOLD, width=int(s*.03))
    d.rectangle((s*.39, s*.375, s*.72, s*.405), fill=GOLD)
    d.rectangle((s*.62, s*.40, s*.65, s*.46), fill=GOLD)
    d.rectangle((s*.68, s*.40, s*.71, s*.47), fill=GOLD)


def binder(d, s):
    d.rounded_rectangle((s*.22, s*.12, s*.78, s*.88), radius=s*.03, fill=RED)
    d.rectangle((s*.22, s*.12, s*.30, s*.88), fill=(170, 50, 42))
    d.rounded_rectangle((s*.36, s*.30, s*.72, s*.52), radius=s*.02, fill=PAPER)
    d.text((s*.54, s*.37), "SCAM-PROOF", font=_f(int(s*.035)), fill=INK, anchor="mm")
    d.text((s*.54, s*.45), "BINDER", font=_f(int(s*.035)), fill=INK, anchor="mm")
    d.polygon([(s*.48, s*.62), (s*.60, s*.62), (s*.60, s*.70), (s*.54, s*.75), (s*.48, s*.70)], fill=GOLD)


def chart(d, s):
    d.line((s*.18, s*.82, s*.84, s*.82), fill=GREY, width=int(s*.012))
    for i, hgt in enumerate((.18, .28, .40, .58)):
        x = s*(.24 + i*.15)
        d.rectangle((x, s*(.82 - hgt), x + s*.1, s*.82), fill=RED if i == 3 else GREY)


def calendar(d, s):
    d.rounded_rectangle((s*.2, s*.2, s*.8, s*.8), radius=s*.04, fill=PAPER)
    d.rounded_rectangle((s*.2, s*.2, s*.8, s*.36), radius=s*.04, fill=RED)
    d.rectangle((s*.2, s*.30, s*.8, s*.36), fill=RED)
    d.text((s*.5, s*.28), "OCT", font=_f(int(s*.07)), fill=PAPER, anchor="mm")
    d.text((s*.5, s*.58), "31", font=_f(int(s*.22)), fill=INK, anchor="mm")


ART = {f.__name__: f for f in (phone, laptop, badge, idcard, car, warrant, cash, shoebox, secret, warning, clock,
                               notebook, hangup, keyword, binder, chart, calendar)}


@lru_cache(maxsize=64)
def art(name, size):
    big = size * 2
    im, d = _canvas(big)
    ART[name](d, big)
    return im.resize((size, size), Image.LANCZOS)
