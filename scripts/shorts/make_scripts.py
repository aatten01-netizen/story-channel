"""Writes the first three Shorts (Dec 18-20, 2026). Copy this pattern: S(line, set, cast, fx, cam). `cap` = caption text when
the voice needs numbers spelled out. People stand at x 760-1160; "words" and "count" at y -390 or so."""
import json, pathlib
HERE = pathlib.Path(__file__).parent
WY = -400


def P(who, x, act="idle", **k):
    return dict(who=who, x=x, act=act, size=k.pop("size", 1.15), **k)


def W(t, at=0, col="#FFFFFF", **k):
    return dict(k="words", t=t, at=at, y=k.pop("y", WY), size=k.pop("size", 190), col=col, **k)


def N(to, pre="", suf="", at=0, label=None, **k):
    return dict(k="count", to=to, pre=pre, suf=suf, at=at, y=-420, size=230, rate=.5, **({"label": label} if label else {}), **k)


def A(art, x, y, size, at=0, **k):
    return dict(k="prop", art=art, x=x, y=y, size=size, at=at, **k)


def S(say, set, cast=(), fx=(), cam=None, cap=None, pause=.06, night=False):
    t = {"set": set, "cast": list(cast), "fx": list(fx), "cam": cam or [960, 540, 1.0, 960, 530, 1.06]}
    if night:
        t["night"] = True
    d = {"type": "text", "text": "", "say": say, "pause": pause, "toon": t}
    if cap:
        d["cap"] = cap
    return d


Y = "#FFD84D"
DISC = "\n\nFull stories on the channel. Narrated with an AI voice. General information, not financial advice."
hoover = dict(meta=dict(title="The Vacuum That Came With Two Free Flights", post="2026-12-18",
    description="In 1992, Hoover's British arm gave two free flights to America to anyone who spent £100. It expected about 50,000 people. Around 300,000 applied, and it cost the company close to £50 million." + DISC,
    tags=["hoover free flights", "business fails", "money mistakes", "true story", "marketing fail", "shorts"], no_product=True),
  sources=["Wikipedia, Hoover free flights promotion (flights worth about £600, 50,000 expected, about 300,000 applied) - https://en.wikipedia.org/wiki/Hoover_free_flights_promotion",
    "Marketing Week (about 300,000 vouchers, 220,000 people flew) - https://www.marketingweek.com/hoover-fails-to-shake-off-free-flights-horror/",
    "Oxford University Press law resource (about £50 million lost, small claims suits for over six years, company sold) - https://learninglink.oup.com/access/content/arvind-student/arvind-videos-part-1-forming-contracts-video-3-giving-away-international-flight-tickets",
    "Today I Found Out (flights worth several times the products) - https://www.todayifoundout.com/?p=50253"],
  scenes=[
    S("In 1992, this vacuum came with two free flights to America.", "burst", [P("buck", 830, "shock")], [A("vacuum", 1130, 900, 78), dict(k="plane", y=330, x0=500, x1=1500, at=.3), W("2 FREE FLIGHTS", .5, Y)]),
    S("Not a contest. Not a raffle.", "shop", [P("ceo", 960, "shrug")], [dict(k="stamp", t="NO CATCH", x=960, y=-380, at=.35, size=150)], [960, 540, 1.12, 960, 530, 1.18]),
    S("Spend a hundred pounds with Hoover in Britain, and you were going.", "shop", [P("buck", 750, "give", item="cash"), P("ceo", 1170, "give", item="ticket", flip=True)], []),
    S("The flights were worth about six hundred.", "burstblue", [], [A("vacuum", 830, 780, 62), A("ticket", 1100, 690, 72, .3), dict(k="tag", t="£100", x=810, y=440, size=58, at=.1, col="#D9483B"), dict(k="tag", t="£600", x=1100, y=440, size=58, at=.5, col="#2FAE7B")], cap="The flights were worth about 600."),
    S("So people did the math.", "living", [P("buck", 960, "think", switch=[.6, "cheer"])], [], [960, 560, 1.15, 960, 520, 1.3]),
    S("They weren't buying a vacuum. They were buying plane tickets, and the vacuum was free.", "prairie", [P("buck", [700, 860], "walk", then="wave", item="ticket"), P("her", 1140, "cheer")], [dict(k="plane", y=420, x0=300, x1=1700), A("vacuum", 1000, 910, 44)]),
    S("Hoover figured fifty thousand people would want in.", "office", [P("boss", 960, "talk", face="smug")], [N(50000, at=.25, label="expected")], cap="Hoover figured 50,000 people would want in."),
    S("They got around three hundred thousand.", "burstred", [P("boss", 960, "idle", switch=[.35, "shock"], size=1.3)], [N(300000, **{"from": 50000}, at=.2, label="applied", col=Y)], cap="They got around 300,000."),
    S("The company was buried.", "office", [P("boss", 960, "facepalm")], [A("paper", 760 + i * 66, 850 - (i * 37) % 60, 60, .05 + i * .07) for i in range(7)], [960, 560, 1.1, 960, 560, 1.25]),
    S("Customers waited, complained, and took Hoover to court.", "court", [P("her", 800, "point", face="angry"), P("boss", 1130, "shrug", flip=True)], []),
    S("The lawsuits went on for six years.", "court", [P("boss", 960, "sad", size=1.3)], [W("STILL IN COURT|IN 1998", .3, Y, size=135, y=-440)], [960, 560, 1.1, 960, 540, 1.2], cap="The lawsuits went on for 6 years."),
    S("Two hundred and twenty thousand people really did get to fly.", "prairie", [P("buck", 860, "cheer"), P("girl", 1080, "wave")], [dict(k="plane", y=400, x0=350, x1=1650), N(220000, at=.1)], cap="220,000 people really did get to fly."),
    S("And the bill? Close to fifty million pounds.", "burstdark", [P("boss", 960, "sad", size=1.3)], [dict(k="rain"), N(50, "£", " MILLION", at=.35, col="#FF6A5C")], pause=.2, cap="And the bill? Close to 50 million pounds."),
    S("Hoover's whole British business got sold off.", "office", [P("boss", 960, "sad")], [dict(k="stamp", t="SOLD", x=960, y=-380, at=.5, size=230)]),
    S("All because somebody had a great idea for selling a vacuum.", "burst", [P("ceo", 840, "cheer")], [A("vacuum", 1130, 900, 78)], pause=.0),
  ])

cola = dict(meta=dict(title="Pepsi Printed 800,000 Winning Caps by Mistake", post="2026-12-19",
    description="In 1992 a Pepsi contest in the Philippines announced the winning number: 349. Two caps were supposed to win. Hundreds of thousands had it." + DISC,
    tags=["pepsi 349", "number fever", "business fails", "money mistakes", "true story", "shorts"], no_product=True),
  sources=["TIME (the grandmother with two winning caps, 1 million pesos about $40,000) - https://content.time.com/time/magazine/article/0,9171,979025,00.html and https://time.com/archive/6723666/numbers-nigtmare",
    "Wikipedia, Pepsi Number Fever (two caps planned, 800,000 printed, 486,170 people took 500 pesos, at least five deaths) - https://en.wikipedia.org/wiki/Pepsi_Number_Fever",
    "AOL Finance (about 31 million players, nearly half the country) - https://www.aol.com/finance/time-computer-error-caused-pepsi-132327046.html",
    "Philstar (Supreme Court cleared Pepsi, 2006) - https://www.philstar.com/metro/2006/06/21/343014/sc-clears-pepsi-liability-145349146-flap",
    "Our math: 800,000 caps x about $40,000 = about $32 billion"],
  scenes=[
    S("Pepsi once printed eight hundred thousand winning bottle caps. By accident.", "burstblue", [], [dict(k="bigcap", t="349", y=580, size=.72), N(800000, at=.12, label="winners", col=Y)], cap="Pepsi once printed 800,000 winning bottle caps. By accident."),
    S("There were supposed to be two.", "burstred", [P("boss", 960, "shock", size=1.3)], [W("2", .55, Y, size=330)], cap="There were supposed to be 2."),
    S("It's 1992, in the Philippines. You buy a soda, and there's a number under the cap.", "shop", [P("buck", 960, "hold", item="cola")], [W("PHILIPPINES|1992", 0, size=135, y=-440), dict(k="bigcap", t="349", x=1140, y=620, size=.36, at=.7)], [960, 560, 1.1, 960, 540, 1.2]),
    S("If they call your number, you could win a million pesos.", "living", [P("buck", 960, "think", face="happy")], [N(1000000, "", " PESOS", at=.35, col=Y)]),
    S("About forty thousand dollars. Decades of pay for a regular worker.", "burst", [P("buck", 960, "cheer")], [dict(k="rain"), N(40000, "$", at=.05)], cap="About $40,000. Decades of pay for a regular worker."),
    S("Thirty one million people played. Almost half the country.", "field", [], [dict(k="crowd", act="cheer"), N(31, "", " MILLION", at=.05, label="players")], cap="31 million people played. Almost half the country."),
    S("Then one night, the TV reads it out.", "living", [], [dict(k="tv", t="   ", y=600)], [960, 560, 1.0, 960, 600, 1.06], night=True),
    S("Three.", "living", [], [dict(k="tv", t="3  ", y=600)], [960, 600, 1.06, 960, 600, 1.08], night=True, pause=.16, cap="3"),
    S("Four.", "living", [], [dict(k="tv", t="34 ", pre=1, gap=0, y=600)], [960, 600, 1.1, 960, 600, 1.12], night=True, pause=.16, cap="4"),
    S("Nine.", "living", [], [dict(k="tv", t="349", pre=2, gap=0, y=600)], [960, 600, 1.14, 960, 600, 1.2], night=True, pause=.35, cap="9"),
    S("One grandmother had two of those caps. She fainted.", "living", [P("her", 960, "hold", switch=[.62, "shock"], size=1.3)], [dict(k="bigcap", t="349", x=800, y=520, size=.3, at=.2), dict(k="bigcap", t="349", x=1120, y=520, size=.3, at=.34)], night=True, cap="One grandmother had 2 of those caps. She fainted."),
    S("Problem is, hundreds of thousands of other people had one too.", "field", [], [dict(k="crowd", act="cheer")] + [dict(k="bigcap", t="349", x=740 + i * 110, y=570 + (i % 2) * 70, size=.19, at=.08 + i * .1) for i in range(5)]),
    S("Paying every one of them would've cost about thirty two billion dollars.", "burstdark", [P("boss", 960, "shock", size=1.3)], [N(32, "$", " BILLION", at=.3, col="#FF6A5C")], cap="Paying every one of them would've cost about $32 billion."),
    S("So Pepsi offered them eighteen bucks each.", "bankin", [P("boss", 800, "give", item="cash"), P("buck", 1130, "idle", flip=True, face="angry")], [W("$18", .5, size=300)], cap="So Pepsi offered them $18 each."),
    S("There were riots. At least five people died.", "burstdark", [], [dict(k="crowd", act="angry")], [960, 560, 1.0, 960, 560, 1.12], pause=.3, cap="There were riots. At least 5 people died."),
    S("Almost half a million people took the eighteen dollars.", "bankin", [P("buck", 960, "sad", item="cash", size=1.3)], [N(486170, at=.1)], cap="Almost half a million people took the $18."),
    S("And in 2006, the country's top court said Pepsi didn't owe them the million.", "court", [P("count", 960, "point")], [dict(k="stamp", t="NOT LIABLE", x=960, y=-380, at=.6, size=150)]),
    S("One number. Printed eight hundred thousand times.", "burstblue", [], [dict(k="bigcap", t="349", y=540, size=.95)], cap="One number. Printed 800,000 times."),
  ])

drive = dict(meta=dict(title="He Threw Away a Hard Drive Worth $900 Million", post="2026-12-20",
    description="In 2013 a computer engineer in Wales threw out the wrong hard drive. It held the key to 8,000 bitcoin, worth over $900 million at 2025 prices. He's been trying to get it back ever since." + DISC,
    tags=["lost bitcoin", "bitcoin landfill", "8000 bitcoin", "money mistakes", "true story", "shorts"], no_product=True),
  sources=["Esquire via AOL (two drives in a drawer, the only copy of the key) - https://www.aol.com/articles/inside-bitcoin-billionaires-nothing-hunt-170600975.html",
    "The Block, Aug 2025 (8,000 BTC worth about $915 million that day) - https://www.theblock.co/post/365551/uk-man-denies-giving-up-lost-bitcoin",
    "Fortune (offered the council 25%) - https://dc.fortune.com/2024/11/21/james-howells-bitcoin-hard-drive-lost-millions-newport-city-council",
    "Yahoo News (High Court dismissed the case, January 2025; wants to buy the dump) - https://www.yahoo.com/news/man-lost-800-million-bitcoin-152200614.html",
    "The Citizen (council turned down his offer to buy the site) - https://www.citizen.co.za/business/uk-mans-12-year-quest-to-recover-900m-bitcoin-lost-in-landfill-site"],
  scenes=[
    S("Somewhere under this garbage dump should be a hard drive that's been worth nine hundred million dollars.", "dump", [P("buck", 960, "shock")], [N(900, "$", " MILLION", at=.5, col=Y)], cap="Somewhere under this garbage dump should be a hard drive that's been worth $900 million."),
    S("And the guy who threw it out knows it.", "dump", [P("man", 960, "facepalm", size=1.3)], [], [960, 520, 1.15, 960, 480, 1.4]),
    S("He's a computer engineer in Wales.", "bedroom", [P("man", 860, "type")], [dict(k="desk", x=890, w=330, screen="#9AD4F5")]),
    S("Back when bitcoin was worth almost nothing, he made eight thousand of them.", "bedroom", [P("man", 960, "cheer")], [N(8000, "", " BITCOIN", at=.5, col=Y)], night=True, cap="Back when bitcoin was worth almost nothing, he made 8,000 of them."),
    S("In 2013, he's cleaning out his desk. Two old hard drives.", "office", [P("man", 960, "think")], [A("drive", 790, 600, 62, .6), A("drive", 1130, 600, 62, .72)]),
    S("One's junk. The other one has the only key to all that money.", "burstblue", [], [A("drive", 820, 680, 88), A("drive", 1110, 680, 88), dict(k="tag", t="JUNK", x=820, y=500, size=52, at=.06), dict(k="tag", t="THE MONEY", x=1110, y=500, size=36, at=.42, col="#2FAE7B")]),
    S("Guess which one went in the trash.", "office", [P("man", 840, "give", item="trash")], [A("drive", 1090, 660, 52, .4, until=.75), dict(k="stamp", t="WRONG ONE", x=960, y=-380, at=.72, size=170)], pause=.15),
    S("By the time he figured it out, it was buried.", "dump", [P("man", [700, 940], "run", then="shock")], []),
    S("So he asks the city, can I dig? They say no.", "court", [P("man", 800, "talk"), P("gov", 1130, "idle", flip=True, face="angry")], [W("NO", .72, "#FF6A5C", size=330)]),
    S("He offers them a quarter of the money. No.", "bankin", [P("man", 800, "give", item="bag"), P("gov", 1130, "shrug", flip=True)], [W("25%", .25, Y, size=250, until=.74), W("STILL NO", .75, "#FF6A5C", size=260)]),
    S("He takes them to court. The judge throws it out.", "court", [P("man", 960, "idle", switch=[.55, "sad"], size=1.3)], [dict(k="stamp", t="DISMISSED", x=960, y=-380, at=.6, size=170)]),
    S("So he tried to buy the entire dump.", "dump", [P("man", 960, "point", face="happy")], [A("bag", 780, 800, 60, .3), W("I'LL TAKE IT", .5, Y)]),
    S("They turned that down too.", "dump", [P("man", 960, "sad", size=1.3)], [W("NOPE", .4, "#FF6A5C", size=300)], [960, 540, 1.1, 960, 520, 1.25]),
    S("The coins are still sitting there. Without that key, nobody can touch them.", "burstdark", [P("man", 960, "shrug", size=1.3)], [W("8,000 BITCOIN", .1, Y)]),
    S("So maybe check the drawer twice.", "office", [P("buck", 960, "hold", item="drive", size=1.3, face="worried")], [], pause=.05),
  ])
for name, d in (("2026-12-18-free-flights-vacuum", hoover), ("2026-12-19-cola-cap-349", cola), ("2026-12-20-hard-drive-dump", drive)):
    d["style"], d["captions"] = {"look": "toon"}, False
    (HERE / (name + ".json")).write_text(json.dumps(d, indent=1, ensure_ascii=False))
    print(name, sum(len(s["say"].split()) for s in d["scenes"]), "words")
