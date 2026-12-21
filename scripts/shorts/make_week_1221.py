"""Writes the Shorts for Dec 21-27, 2026 (Sunday bot, Dec 20). Same pattern as make_scripts.py."""
import json, pathlib
HERE = pathlib.Path(__file__).parent
WY = -400
Y, RED, GRN = "#FFD84D", "#FF6A5C", "#2FAE7B"


def P(who, x, act="idle", **k):
    return dict(who=who, x=x, act=act, size=k.pop("size", 1.15), **k)


def W(t, at=0, col="#FFFFFF", **k):
    return dict(k="words", t=t, at=at, y=k.pop("y", WY), size=k.pop("size", 190), col=col, **k)


def N(to, pre="", suf="", at=0, label=None, **k):
    return dict(k="count", to=to, pre=pre, suf=suf, at=at, y=-420, size=230, rate=.5, **({"label": label} if label else {}), **k)


def A(art, x, y, size, at=0, **k):
    return dict(k="prop", art=art, x=x, y=y, size=size, at=at, **k)


def T(t, x, y, at=0, size=52, col="#15151A"):
    return dict(k="tag", t=t, x=x, y=y, size=size, at=at, col=col)


def ST(t, at, size=160):
    return dict(k="stamp", t=t, x=960, y=-380, at=at, size=size)


def S(say, set, cast=(), fx=(), cam=None, cap=None, pause=.06, night=False):
    t = {"set": set, "cast": list(cast), "fx": list(fx), "cam": cam or [960, 540, 1.0, 960, 530, 1.06]}
    if night:
        t["night"] = True
    d = {"type": "text", "text": "", "say": say, "pause": pause, "toon": t}
    if cap:
        d["cap"] = cap
    return d


DISC = "\n\nFull stories on the channel. Narrated with an AI voice. General information, not financial advice."
ZOOM = [960, 560, 1.1, 960, 520, 1.3]

mars = dict(meta=dict(title="NASA Lost a $125 Million Spacecraft Over Pounds vs Metric", post="2026-12-21",
    description="In 1999 one team sent thruster numbers in pounds. The other team read them as metric. Nine months later the Mars Climate Orbiter flew too low into Mars and was never heard from again." + DISC,
    tags=["mars climate orbiter", "nasa mistake", "metric vs imperial", "money mistakes", "true story", "shorts"], no_product=True),
  sources=["IEEE Spectrum, why the Mars probe went off course (pound-force vs newtons, about 57 km) - https://spectrum.ieee.org/why-the-mars-probe-went-off-course",
    "Reuters via University of Illinois, NASA says human error caused loss of Mars craft (Oct 1, 1999) - https://mste.illinois.edu/dildine/tcd_files/metric/hook.htm",
    "Physics Today, Mars Climate Orbiter lost - https://physicstoday.aip.org/news/mars-climate-orbiter-lost",
    "AOL, NASA lost a $125 million spacecraft over metric - https://www.aol.com/articles/oops-nasa-lost-125-million-133000893.html"],
  scenes=[
    S("NASA once lost a hundred and twenty five million dollar spacecraft because of pounds and metric.", "space", [], [A("probe", 960, 640, 110), N(125, "$", " MILLION", at=.3, col=Y)], cap="NASA once lost a $125 million spacecraft because of pounds and metric."),
    S("It's 1999. The Mars Climate Orbiter has been flying for nine months.", "space", [], [A("probe", 900, 560, 90), W("1999", 0, size=230)], [700, 560, 1.1, 1000, 520, 1.2], cap="It's 1999. The Mars Climate Orbiter has been flying for 9 months."),
    S("Two teams run it. One built it. One flies it.", "office", [P("ceo", 790, "talk"), P("man", 1140, "type", flip=True)], [T("BUILDERS", 790, 290, .1), T("FLIERS", 1140, 290, .4)]),
    S("The builders send the thruster numbers in pounds.", "office", [P("ceo", 960, "give", item="paper")], [W("POUNDS", .4, Y)], ZOOM),
    S("The fliers read them as metric.", "office", [P("man", 960, "hold", item="paper", flip=True)], [W("METRIC", .35, "#9AD4F5")], ZOOM),
    S("Nobody catches it.", "burstred", [P("ceo", 800, "shrug"), P("man", 1120, "shrug", flip=True)], [ST("NOBODY CHECKED", .3, 130)]),
    S("So every little push is off by more than four times.", "burstblue", [], [A("probe", 960, 640, 120), W("x 4.45", .3, Y, size=260)], cap="So every little push is off by more than 4 times."),
    S("For months, the error just quietly adds up.", "office", [P("man", 960, "type", face="happy")], [dict(k="desk", x=990, w=330, screen="#9AD4F5")], night=True),
    S("September 23rd. Time to swing into orbit around Mars.", "space", [], [A("probe", 760, 420, 80), dict(k="tag", t="SEPT 23", x=960, y=-380, size=70, at=.1)], [760, 500, 1.0, 1300, 420, 1.15], cap="September 23rd. Time to swing into orbit around Mars."),
    S("But it comes in way too low. About fifty seven kilometers up.", "space", [], [A("probe", 1300, 560, 70), N(57, "", " KM", at=.4, col=RED, label="up from the surface")], [1400, 420, 1.2, 1460, 450, 1.35], cap="But it comes in way too low. About 57 km up."),
    S("Then the signal stops.", "office", [P("man", 960, "idle", switch=[.4, "shock"], size=1.3)], [W("NO SIGNAL", .45, RED)], night=True, pause=.25),
    S("It never calls home again.", "space", [], [A("probe", 1500, 600, 40, until=.5)], [1500, 420, 1.0, 1500, 420, 1.2], pause=.2),
    S("The review found it. One team used pounds. The other used metric.", "court", [P("ceo", 800, "sad"), P("man", 1120, "facepalm", flip=True)], [T("POUNDS", 800, 290, .3, col="#D9483B"), T("METRIC", 1120, 290, .55, col="#2F6DB5")]),
    S("A hundred and twenty five million dollars. Gone.", "burstdark", [P("ceo", 960, "sad", size=1.3)], [dict(k="rain"), N(125, "$", " MILLION", at=.1, col=RED)], cap="$125 million. Gone."),
    S("All because nobody asked which one they meant. Pounds or metric.", "space", [P("buck", 960, "shrug", size=1.3)], [A("probe", 1200, 300, 70)], pause=.0),
  ])

blockbuster = dict(meta=dict(title="Blockbuster Could Have Bought Netflix for $50 Million", post="2026-12-22",
    description="In 2000 Netflix's founders flew to Dallas and offered to sell the whole company to Blockbuster for $50 million. Blockbuster passed. Ten years later Blockbuster was bankrupt." + DISC,
    tags=["blockbuster netflix", "blockbuster bankruptcy", "business fails", "money mistakes", "true story", "shorts"], no_product=True),
  sources=["Fortune, Netflix cofounder Marc Randolph recalls Blockbuster rejecting the chance to buy it ($50 million, 2000) - https://fortune.com/2023/04/14/netflix-cofounder-marc-randolph-recalls-blockbuster-rejecting-chance-to-buy-it/",
    "Newsweek fact check, did Blockbuster turn down a chance to buy Netflix for $50 million (true) - https://newsweek.com/fact-check-did-blockbuster-turn-downchance-buy-netflix-50-million-1575557",
    "Marketplace, Reed Hastings on how Netflix beat Blockbuster - https://www.marketplace.org/story/2020/09/08/ceo-reed-hastings-on-how-netflix-beat-blockbuster",
    "Yahoo Finance, Blockbuster refused to buy Netflix and went broke a decade later (bankruptcy 2010, one store left in Oregon) - https://au.finance.yahoo.com/news/blockbuster-refused-buy-netflix-went-broke-decade-later-001954645.html"],
  scenes=[
    S("In 2000, you could have bought Netflix for fifty million dollars.", "burst", [P("buck", 900, "shock")], [N(50, "$", " MILLION", at=.35, col="#FFFFFF")], cap="In 2000, you could have bought Netflix for $50 million."),
    S("Blockbuster got that offer. And said no.", "office", [P("boss", 960, "talk", face="smug")], [ST("NO THANKS", .55, 160)]),
    S("Back then, Blockbuster was huge. Friday night meant a trip to the video store.", "videostore", [P("buck", 820, "hold", item="tape", face="happy"), P("girl", 1120, "wave", flip=True)], [A("tape", 1300, 420, 50)]),
    S("Netflix was a tiny company mailing DVDs in envelopes. And losing money.", "bedroom", [P("man", 960, "hold", item="parcel", face="worried")], [W("LOSING MONEY", .55, RED, size=160)], cap="Netflix was a tiny company mailing DVDs in envelopes. And losing money."),
    S("So its founders flew to Dallas to pitch Blockbuster's boss.", "prairie", [P("man", 800, "wave"), P("ceo", 1110, "wave", flip=True)], [dict(k="plane", y=380, x0=300, x1=1700), T("DALLAS", 960, 480, .5)]),
    S("Their price for the whole company? Fifty million.", "office", [P("man", 800, "give", item="paper"), P("boss", 1130, "idle", flip=True)], [W("$50,000,000", .45, Y, size=170)], cap="Their price for the whole company? $50 million."),
    S("One founder later wrote that the Blockbuster boss was trying not to laugh.", "office", [P("boss", 960, "facepalm", face="happy", size=1.3)], [W("HA", .45, Y, size=300)], ZOOM),
    S("They flew home with nothing.", "prairie", [P("man", [1150, 900], "walk", then="sad", flip=True)], []),
    S("Then Netflix figured out streaming.", "living", [P("buck", 790, "sit", face="happy")], [dict(k="tv", t="▶", y=560, x=1180)], night=True),
    S("And people stopped driving to the video store.", "videostore", [P("boss", 960, "sad", size=1.3)], [A("tape", 760, 880, 50), A("tape", 1160, 880, 50, .2)]),
    S("In 2010, Blockbuster went bankrupt.", "burstred", [P("boss", 960, "shock", size=1.3)], [ST("BANKRUPT", .45, 190)]),
    S("Netflix? Today it's worth hundreds of billions.", "burstblue", [P("man", 960, "cheer", size=1.3)], [W("$100s OF|BILLIONS", .3, Y, size=170)]),
    S("Out of thousands of Blockbusters, one store is left. In Bend, Oregon.", "videostore", [P("buck", 960, "wave", size=1.3)], [N(1, "", " STORE LEFT", at=.6, col=Y)], cap="Out of thousands of Blockbusters, 1 store is left. In Bend, Oregon."),
    S("All because fifty million sounded like too much.", "burst", [P("boss", 960, "shrug", size=1.3)], [A("tape", 1180, 560, 60)], pause=.0, cap="All because $50 million sounded like too much."),
  ])

typo = dict(meta=dict(title="One Typo Cost a Bank $225 Million", post="2026-12-23",
    description="In 2005 a trader at Japan's Mizuho Securities meant to sell 1 share for 610,000 yen. He typed 610,000 shares for 1 yen. The mistake cost about $225 million." + DISC,
    tags=["fat finger trade", "mizuho typo", "stock market mistake", "money mistakes", "true story", "shorts"], no_product=True),
  sources=["Al Jazeera, $224m typo shakes Tokyo exchange - https://www.aljazeera.com/news/2005/12/9/224m-typo-shakes-tokyo-exchange",
    "CBS News, stock trade typo costs firm $225M - https://www.cbsnews.com/news/stock-trade-typo-costs-firm-225m",
    "NBC News, botched stock trade costs Japan firm $225M (610,000 shares at 1 yen, company had about 14,500 shares) - https://www.nbcnews.com/news/amp/wbna10394551"],
  scenes=[
    S("One typo cost a bank two hundred and twenty five million dollars.", "wallst", [P("man", 960, "type", face="happy")], [A("keyboard", 1000, 760, 70), N(225, "$", " MILLION", at=.3, col=RED)], cap="One typo cost a bank $225 million.", night=True),
    S("Tokyo, 2005. A brand new company's stock goes on sale.", "board", [P("man", 960, "point")], [W("TOKYO|2005", 0, size=150, y=-430)]),
    S("A trader at Mizuho is told to sell one share. At six hundred ten thousand yen.", "office", [P("man", 960, "hold", item="paper")], [W("1 SHARE|¥610,000", .3, GRN, size=150)], cap="A trader is told to sell 1 share. At 610,000 yen."),
    S("He types it backwards.", "office", [P("man", 960, "type", face="flat", size=1.3)], [A("keyboard", 1010, 780, 80)], [960, 640, 1.2, 1000, 720, 1.45]),
    S("Six hundred ten thousand shares. At one yen each.", "burstred", [], [A("keyboard", 960, 640, 120), W("610,000 SHARES|AT ¥1", .2, Y, size=150)], cap="610,000 shares. At 1 yen each."),
    S("The company only had about fourteen thousand shares in the whole world.", "burstblue", [P("ceo", 960, "shrug", size=1.3)], [N(14500, "", "", at=.4, label="shares that existed", col=Y)], cap="The company only had about 14,500 shares in the whole world."),
    S("The computer flashes a warning. He clicks right past it.", "office", [P("man", 960, "type")], [dict(k="desk", x=990, w=330, screen="#FF6A5C"), W("WARNING", .15, RED, until=.6), W("OK", .62, Y, size=260)]),
    S("Buyers jump on it in seconds.", "board", [], [dict(k="crowd", act="cheer"), W("SOLD", .35, GRN, size=260)]),
    S("He tries to cancel. Again. And again. The system won't let him.", "office", [P("man", 960, "type", face="angry", size=1.3)], [W("CANCEL", .1, size=150, y=-470), W("CANCEL", .35, size=150, y=-330), W("CANCEL", .6, RED, size=150, y=-190)]),
    S("Now Mizuho has sold way more stock than exists. And it has to buy it back.", "wallst", [P("boss", 960, "facepalm", size=1.3)], [A("cash", 760, 600, 70, .5), A("cash", 1170, 600, 70, .6)], night=True),
    S("The final bill? About two hundred and twenty five million dollars.", "burstdark", [P("boss", 960, "sad", size=1.3)], [dict(k="rain"), N(225, "$", " MILLION", at=.3, col=RED)], cap="The final bill? About $225 million."),
    S("Some traders who grabbed the cheap shares made a fortune in a single day.", "wallst", [P("buyer", 820, "cheer"), P("son", 1120, "cheer", flip=True)], [dict(k="fly", n=10, path=[700, 200, 1250, 760])], night=True),
    S("Mizuho sued the stock exchange, and later won part of it back.", "court", [P("boss", 800, "point"), P("gov", 1130, "shrug", flip=True)], []),
    S("All from one order typed in the wrong boxes.", "burst", [P("man", 960, "shrug", size=1.3)], [A("keyboard", 1000, 620, 80)], pause=.0),
  ])

wayne = dict(meta=dict(title="He Sold 10% of Apple for $800", post="2026-12-24",
    description="In 1976 Ronald Wayne helped start Apple with Steve Jobs and Steve Wozniak and got 10% of the company. Twelve days later he sold it back for $800. He says he doesn't regret it." + DISC,
    tags=["ronald wayne", "apple cofounder", "apple 800 dollars", "money mistakes", "true story", "shorts"], no_product=True),
  sources=["Fortune, Apple cofounder Ronald Wayne sold his 10% stake for $800 in 1976 (Dec 2025: up to $400 billion today) - https://fortune.com/2025/12/12/apple-cofounder-ronald-wayne-sold-10-percent-stake-early-today-worth-400-billion-steve-jobs-steve-wozniak/",
    "Wikipedia, Ronald Wayne (drew the first logo, wrote the partnership agreement, sold after 12 days, later $1,500) - https://en.wikipedia.org/wiki/Ronald_Wayne",
    "Yahoo Finance, Apple cofounder says he doesn't regret selling his stake for $800 - https://finance.yahoo.com/markets/stocks/articles/apple-co-founder-says-doesn-165500440.html"],
  scenes=[
    S("This man owned ten percent of Apple. He sold it for eight hundred dollars.", "garage", [P("man", 960, "give", item="paper")], [W("10%", .1, Y, size=260, until=.55), N(800, "$", "", at=.55, col=GRN)], cap="This man owned 10% of Apple. He sold it for $800."),
    S("1976. Three guys start a computer company.", "garage", [P("son", 760, "type"), P("son2", 960, "talk"), P("man", 1160, "think", flip=True)], [A("oldpc", 760, 640, 60), W("1976", 0, size=220)]),
    S("Two are young. The third is the grown up. He's forty one.", "garage", [P("man", 960, "wave", size=1.3)], [T("AGE 41", 960, 290, .5)], cap="Two are young. The third is the grown up. He's 41."),
    S("He draws their very first logo and writes up the partnership deal.", "office", [P("man", 960, "type")], [dict(k="desk", x=990, w=330), A("paper", 1150, 560, 60, .5)]),
    S("For that, he gets ten percent of the company.", "burst", [P("man", 960, "cheer", size=1.3)], [W("10%", .3, Y, size=300)], cap="For that, he gets 10% of the company."),
    S("But there's a catch. If the company runs up debts, he could be on the hook.", "living", [P("man", 960, "think", face="worried")], [A("bill", 1180, 600, 80, .5)], night=True),
    S("And he's the one with a house and savings to lose.", "living", [P("man", 960, "hold", item="bag", face="worried", size=1.3)], [], ZOOM, night=True),
    S("So twelve days in, he walks away.", "garage", [P("man", [900, 1160], "walk", then="idle")], [W("12 DAYS", .2, Y)], cap="So 12 days in, he walks away."),
    S("His ten percent? Sold back for eight hundred dollars.", "office", [P("man", 800, "give", item="paper"), P("son2", 1130, "give", item="cash", flip=True)], [W("$800", .5, GRN, size=280)], cap="His 10%? Sold back for $800."),
    S("A little later he signs away any claim for fifteen hundred more.", "office", [P("man", 960, "hold", item="cash")], [N(1500, "$", at=.4, col=GRN)], cap="A little later he signs away any claim for $1,500 more."),
    S("Then Apple becomes one of the biggest companies on Earth.", "wallst", [P("son2", 960, "cheer", size=1.3)], [dict(k="fly", n=12, path=[1250, 200, 700, 760])], night=True),
    S("Ten percent of it today? Hundreds of billions of dollars.", "burstred", [P("buck", 960, "shock", size=1.3)], [W("$100s OF|BILLIONS", .3, Y, size=170)], cap="10% of it today? Hundreds of billions of dollars."),
    S("And he says he doesn't regret it. He made the best call he could with what he knew.", "living", [P("man", 960, "shrug", face="happy", size=1.3)], []),
    S("Eight hundred bucks. For ten percent of Apple.", "garage", [P("buck", 960, "facepalm", size=1.3)], [A("oldpc", 1200, 600, 50)], pause=.0, cap="$800. For 10% of Apple."),
  ])

harrier = dict(meta=dict(title="He Tried to Get a Fighter Jet From Pepsi", post="2026-12-25",
    description="A 1996 Pepsi ad showed a Harrier jet for 7 million Pepsi Points. One man found a way to buy the points and mailed Pepsi a check for $700,008.50. Pepsi said it was a joke, and a court agreed." + DISC,
    tags=["pepsi harrier jet", "leonard v pepsico", "pepsi points", "money mistakes", "true story", "shorts"], no_product=True),
  sources=["Wikipedia, Leonard v. Pepsico, Inc. (7,000,000 points, 10 cents a point, $700,008.50 check, ruling 1999) - https://en.wikipedia.org/wiki/Leonard_v._Pepsico,_Inc.",
    "CBS News, flashback 1996: man sues Pepsi for not giving him a Harrier jet - https://www.cbsnews.com/amp/news/1996-man-sues-pepsi-for-not-giving-him-a-harrier-jet",
    "Snopes, Pepsi jet (jet worth about $33 million, ad changed to 700 million points) - https://www.snopes.com/business/deals/pepsijet.asp"],
  scenes=[
    S("A guy once mailed Pepsi a check for seven hundred thousand dollars. He wanted a fighter jet.", "burstblue", [P("buck", 800, "cheer")], [dict(k="jet", x0=1150, x1=1150, y=330, size=.55), W("$700,008", .55, Y, size=180)], cap="A guy once mailed Pepsi a check for $700,000. He wanted a fighter jet."),
    S("1996. Pepsi runs a TV ad. Drink Pepsi, collect points, get free stuff.", "living", [], [dict(k="tv", t="PTS", y=600, x=1000)], night=True),
    S("A T-shirt, seventy five points. A jacket, fourteen hundred.", "shop", [P("buck", 960, "hold", item="cola", face="happy")], [T("SHIRT 75", 800, 290, .1, 40), T("JACKET 1,400", 1120, 200, .45, 40)], cap="A T-shirt, 75 points. A jacket, 1,400."),
    S("Then the ad ends with a fighter jet. Seven million points.", "prairie", [], [dict(k="jet", x0=1600, x1=960, y=420, size=.8), N(7000000, "", " POINTS", at=.4, col=Y)], cap="Then the ad ends with a fighter jet. 7 million points."),
    S("But one man read the fine print.", "living", [P("man", 960, "hold", item="paper", face="smug")], [W("FINE PRINT", .5, Y, size=170)], ZOOM),
    S("You could buy extra points. Ten cents each.", "burst", [P("man", 960, "point")], [W("10¢", .3, size=300)], cap="You could buy extra points. 10 cents each."),
    S("So seven million points was just seven hundred thousand dollars.", "office", [P("man", 960, "think", face="happy")], [dict(k="count", to=700000, pre="$", at=.3, y=-420, size=220, rate=.5, col=GRN)], cap="So 7 million points was just $700,000."),
    S("A real Harrier jet costs about thirty three million.", "prairie", [P("buck", 760, "shock")], [dict(k="jet", x0=1150, x1=1150, y=520, size=.65), W("$33 MILLION", .4, Y)], cap="A real Harrier jet costs about $33 million."),
    S("He raises the money and mails Pepsi a check. Seven hundred thousand and eight dollars.", "office", [P("man", 960, "give", item="paper")], [A("cash", 760, 560, 60, .3), W("$700,008.50", .6, GRN, size=170)], cap="He raises the money and mails Pepsi a check. $700,008.50."),
    S("Pepsi sends the check back. The jet was a joke.", "office", [P("ceo", 960, "shrug", size=1.3)], [ST("RETURNED", .3, 180)]),
    S("So he sues.", "court", [P("man", 800, "point", face="angry"), P("ceo", 1130, "idle", flip=True)], []),
    S("In 1999 a judge says no one could seriously think Pepsi was giving away a jet.", "court", [P("count", 960, "talk", size=1.3)], [ST("NO JET", .7, 200)]),
    S("Pepsi still changed the ad. The jet now cost seven hundred million points.", "living", [], [dict(k="tv", t="700M", y=600, x=1000)], night=True, cap="Pepsi still changed the ad. The jet now cost 700 million points."),
    S("No jet. Not even for seven hundred grand.", "prairie", [P("man", 960, "sad", size=1.3)], [dict(k="jet", x0=600, x1=1800, y=250, size=.5)], pause=.0, cap="No jet. Not even for $700,000."),
  ])

ratner = dict(meta=dict(title="The Speech That Wiped Out £500 Million", post="2026-12-26",
    description="In 1991 the boss of Britain's biggest jewelry chain told a room full of business leaders some of his own products were \"total crap\". About £500 million in company value disappeared." + DISC,
    tags=["gerald ratner", "doing a ratner", "worst business speech", "money mistakes", "true story", "shorts"], no_product=True),
  sources=["Wikipedia, Gerald Ratner (1991 Institute of Directors speech, sherry decanter, prawn sandwich line, about £500 million in value lost, left in 1992) - https://en.wikipedia.org/wiki/Gerald_Ratner",
    "Today I Found Out, the speech that cost nearly a billion dollars - https://www.todayifoundout.com/?p=31634",
    "East Anglian Daily Times, Gerald Ratner on his speech - https://www.eadt.co.uk/news/business/gerald-ratner-on-his-speech-the-ratner-group-ceo-speaks-2504624"],
  scenes=[
    S("One speech wiped about five hundred million pounds off a company.", "burstred", [P("boss", 960, "talk", size=1.3)], [N(500, "£", " MILLION", at=.35, col=Y)], cap="One speech wiped about £500 million off a company."),
    S("It's 1991. This guy runs the biggest jewelry chain in Britain.", "shop", [P("boss", 960, "cheer", face="happy")], [A("ring", 760, 640, 60, .3), A("ring", 1170, 640, 60, .45)]),
    S("Cheap rings, cheap watches. Shoppers love it.", "shop", [P("her", 820, "hold", item="bag", face="happy"), P("girl", 1110, "cheer", flip=True)], [A("ring", 960, 450, 50, .3)]),
    S("He gets invited to speak to thousands of business leaders.", "field", [], [dict(k="crowd", act="idle"), dict(k="tag", t="1991", x=960, y=-380, size=70, at=.1)]),
    S("He wants to be funny.", "field", [P("boss", 960, "talk", face="smug", size=1.3)], [], ZOOM, pause=.15),
    S("He holds up a sherry decanter set with glasses and a silver tray. Four ninety five.", "shop", [P("boss", 800, "point")], [A("decanter", 1130, 760, 110), T("£4.95", 1130, 290, .6, 58, "#D9483B")], cap="He holds up a sherry decanter set with glasses and a silver tray. £4.95."),
    S("How can we sell it so cheap?", "field", [P("boss", 960, "shrug", size=1.3)], [], ZOOM, pause=.2),
    S("Because it's total crap.", "burst", [P("boss", 960, "cheer", face="happy", size=1.3)], [W("TOTAL CRAP", .3, RED, size=220)], pause=.25),
    S("Then he says some earrings were cheaper than a shrimp sandwich, and might not last as long.", "shop", [P("boss", 960, "talk", face="smug")], [A("ring", 780, 500, 55, .2), dict(k="tag", t="SANDWICH", x=1060, y=280, size=46, at=.55)]),
    S("The room laughed. His customers did not.", "field", [], [dict(k="crowd", act="cheer"), W("HA HA", 0, Y, until=.5), W("UH OH", .55, RED)]),
    S("It's on every front page the next morning.", "living", [P("her", 960, "hold", item="paper", face="angry")], [W("TOTAL CRAP", .2, size=150, y=-430)]),
    S("Shoppers stay away. Around five hundred million pounds in value disappears.", "burstdark", [P("boss", 960, "sad", size=1.3)], [dict(k="rain"), N(500, "£", " MILLION", at=.3, col=RED)], cap="Shoppers stay away. Around £500 million in value disappears."),
    S("Within about a year, he's out of his own company. Even the name gets changed.", "office", [P("boss", [900, 1160], "walk", then="sad")], [ST("OUT", .5, 220)]),
    S("In Britain, a big business blunder is still called doing a Ratner.", "shop", [P("buck", 960, "facepalm", size=1.3)], [W("DOING A|RATNER", .4, Y, size=170)]),
    S("All for one joke about a sherry set.", "shop", [P("boss", 960, "shrug", size=1.3)], [A("decanter", 1180, 700, 70)], pause=.0),
  ])

kodak = dict(meta=dict(title="Kodak Invented the Digital Camera. Then Hid It.", post="2026-12-27",
    description="In 1975 a young Kodak engineer built the first digital camera. His bosses told him not to tell anyone about it. In 2012 Kodak filed for bankruptcy." + DISC,
    tags=["kodak digital camera", "steve sasson", "kodak bankruptcy", "business fails", "true story", "shorts"], no_product=True),
  sources=["Business Insider via Yahoo, this man invented the digital camera in 1975 and his bosses at Kodak never let it see the light of day (8 pounds, 23 seconds, 'don't tell anyone') - https://www.yahoo.com/travel/s/man-invented-digital-camera-1975-210632789.html",
    "IEEE Spectrum, the first digital camera (0.01 megapixel, cassette tape) - https://spectrum.ieee.org/first-digital-camera-history",
    "IPWatchdog, the rise and fall of the company that invented digital cameras (bankruptcy January 2012) - https://ipwatchdog.com/2014/11/01/the-rise-and-fall-of-the-company-that-invented-digital-cameras/"],
  scenes=[
    S("Kodak invented the digital camera. Then it told the guy to keep it quiet.", "bankfront", [P("man", 960, "hold", item="camera", face="happy")], [ST("SHH", .65, 200)]),
    S("1975. Kodak sells most of the film in America.", "filmshop", [P("buck", 960, "hold", item="film", face="happy")], [A("film", 760, 560, 50, .2), A("film", 1170, 560, 50, .3), W("1975", 0, size=220)]),
    S("Every photo you take means a roll of film and a trip to get it printed.", "living", [P("her", 960, "hold", item="film")], [A("paper", 1170, 580, 50, .5)]),
    S("A young engineer gets a side project. Can you take a picture with no film?", "office", [P("man", 960, "think")], [dict(k="desk", x=990, w=330), W("NO FILM?", .5, Y)]),
    S("He builds this. It's the size of a toaster and weighs about eight pounds.", "burstblue", [], [A("camera", 960, 600, 170), T("8 LBS", 960, 360, .5, 70)], cap="He builds this. It's the size of a toaster and weighs about 8 pounds."),
    S("It takes twenty three seconds to save one black and white photo. To a cassette tape.", "office", [P("man", 960, "hold", item="camera")], [N(23, "", " SECONDS", at=.2, col=Y)], cap="It takes 23 seconds to save one black and white photo. To a cassette tape."),
    S("But it works.", "burst", [P("man", 960, "cheer", size=1.3)], [], ZOOM, pause=.15),
    S("He shows it to the bosses.", "board", [P("man", 800, "hold", item="camera"), P("boss", 1130, "idle", flip=True)], []),
    S("He said they told him, that's cute. But don't tell anyone about it.", "board", [P("boss", 960, "talk", face="smug", size=1.3)], [W("DON'T TELL|ANYONE", .5, RED, size=170)]),
    S("Why kill it? Because Kodak made its money selling film.", "bankin", [P("boss", 960, "hold", item="film")], [A("cash", 780, 560, 60, .4), A("cash", 1150, 560, 60, .5)]),
    S("Years later, everybody else sells digital cameras. Then phones.", "living", [P("buck", 820, "phone", face="happy"), P("girl", 1120, "phone", flip=True, face="happy")], []),
    S("Nobody needs film anymore.", "filmshop", [P("buck", 960, "shrug")], [A("film", 960, 900, 60)], pause=.1),
    S("In 2012, Kodak files for bankruptcy.", "bankfront", [P("boss", 960, "sad", size=1.3)], [ST("BANKRUPT", .4, 200)]),
    S("Taken down by the thing it invented first. And kept quiet.", "office", [P("man", 960, "hold", item="camera", face="sad", size=1.3)], [], pause=.0),
  ])

WEEK = (("2026-12-21-mars-pounds-metric", mars), ("2026-12-22-blockbuster-netflix", blockbuster), ("2026-12-23-typo-225-million", typo),
        ("2026-12-24-apple-800-dollars", wayne), ("2026-12-25-pepsi-fighter-jet", harrier), ("2026-12-26-total-crap-speech", ratner),
        ("2026-12-27-kodak-hid-camera", kodak))
for name, d in WEEK:
    d["style"], d["captions"] = {"look": "toon"}, False
    (HERE / (name + ".json")).write_text(json.dumps(d, indent=1, ensure_ascii=False))
    print(name, len(d["scenes"]), "shots", sum(len(s["say"].split()) for s in d["scenes"]), "words")
