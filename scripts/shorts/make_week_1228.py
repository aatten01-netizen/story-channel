"""Writes the Shorts for Dec 30, 2026 - Jan 3, 2027 (Sunday bot, Dec 27). Same pattern as make_scripts.py."""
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


knight = dict(meta=dict(title="This Company Lost $440 Million in 45 Minutes", post="2026-12-30",
    description="On August 1, 2012, a Wall Street trading firm switched on new software. Old code woke up on one server and started buying and selling on its own. In about 45 minutes Knight Capital lost $440 million." + DISC,
    tags=["knight capital", "trading glitch", "wall street mistakes", "money mistakes", "true story", "shorts"], no_product=True),
  sources=["SEC press release 2013-222, SEC charges Knight Capital with violations of market access rule ($12 million) - https://www.sec.gov/news/press-release/2013-222",
    "Fortune, why Knight lost $440 million in 45 minutes (Aug 2, 2012) - https://fortune.com/2012/08/02/why-knight-lost-440-million-in-45-minutes/",
    "The Motley Fool, Knight Capital to pay SEC $12 million for 2012 trading incident - https://www.fool.com/investing/general/2013/10/16/knight-capital-to-pay-sec-12-million-for-2012-trad.aspx"],
  scenes=[
    S("One company lost four hundred and forty million dollars in forty five minutes.", "wallst", [P("buck", 960, "shock", size=1.3)], [N(440, "$", " MILLION", at=.3, col=RED)], cap="One company lost $440 million in 45 minutes."),
    S("It's August first, 2012. Knight Capital is one of the biggest traders on Wall Street.", "wallst", [P("ceo", 960, "talk", face="smug", size=1.3)], [W("AUG 1, 2012", .1, size=170)], [960, 560, 1.0, 960, 520, 1.15], cap="It's August 1st, 2012. Knight Capital is one of the biggest traders on Wall Street."),
    S("That morning, they turn on brand new trading software.", "office", [P("man", 960, "type", face="happy")], [A("server", 1140, 700, 55), dict(k="desk", x=930, w=330, screen="#9AD4F5")]),
    S("But one of their eight servers never got the update.", "office", [], [A("server", 820, 660, 45), A("server", 960, 660, 45), A("server", 1100, 660, 45), T("NO UPDATE", 960, 520, .4, col="#D9483B")], ZOOM),
    S("On that one, old code wakes up.", "office", [], [A("server", 960, 620, 110), W("OLD CODE", .4, RED)], [960, 560, 1.1, 960, 560, 1.4], night=True),
    S("The market opens. And it starts buying and selling. On its own.", "wallst", [P("man", 960, "idle", switch=[.35, "shock"], size=1.3)], [dict(k="fly", n=10, at=.3, path=[1150, 700, 1250, 200])], cap="The market opens. And it starts buying and selling. On its own."),
    S("Millions of orders. Buy high. Sell low. Over and over.", "burstblue", [], [A("server", 960, 680, 100), W("BUY HIGH|SELL LOW", .2, Y, size=170)]),
    S("Every minute it runs, they lose millions more.", "office", [P("man", 820, "facepalm"), P("ceo", 1120, "shock", flip=True)], [N(10, "$", "M A MINUTE", at=.2, col=RED)], cap="Every minute it runs, they lose millions more."),
    S("Nobody can find the off switch.", "office", [P("man", 960, "type", face="worried", size=1.3)], [dict(k="desk", x=990, w=330, screen="#D9483B")], night=True),
    S("Forty five minutes later, they finally shut it down.", "office", [P("ceo", 960, "sad", size=1.3)], [W("45 MINUTES", .3, size=200)], cap="45 minutes later, they finally shut it down."),
    S("The damage? About four hundred and forty million dollars.", "burstdark", [P("ceo", 960, "sad", size=1.3)], [dict(k="rain"), N(440, "$", " MILLION", at=.3, col=RED)], cap="The damage? About $440 million."),
    S("More than the company made in a whole year.", "bankin", [P("boss", 960, "shrug", size=1.3)], [ST("WIPED OUT", .45, 170)]),
    S("Its stock crashes. Other firms have to rescue it.", "wallst", [P("ceo", 960, "sad")], [dict(k="chart", kind="crash", box=[700, -330, 520, 330], at=.1)]),
    S("Later, regulators fine Knight twelve million dollars on top.", "court", [P("ceo", 960, "sad", size=1.3)], [W("+ $12 MILLION", .4, Y, size=170)], cap="Later, regulators fine Knight $12 million on top."),
    S("All from one server nobody updated. For forty five minutes.", "office", [P("buck", 960, "shrug", size=1.3)], [A("server", 1150, 720, 50)], cap="All from one server nobody updated. For 45 minutes.", pause=.0),
  ])

icedtea = dict(meta=dict(title="An Iced Tea Company Added 'Blockchain' to Its Name", post="2026-12-31",
    description="In December 2017 Long Island Iced Tea Corp renamed itself Long Blockchain. It still mostly sold iced tea. Its stock jumped about 200% in one day. Then the questions started." + DISC,
    tags=["long blockchain", "long island iced tea", "crypto bubble", "stock market", "true story", "shorts"], no_product=True),
  sources=["CNBC, Long Island Iced Tea micro cap adds blockchain to name and stock soars (Dec 21, 2017) - https://www.cnbc.com/2017/12/21/long-island-iced-tea-micro-cap-adds-blockchain-to-name-and-stock-soars.html",
    "Bloomberg, crypto craze sees Long Island Iced Tea rename as Long Blockchain - https://www.bloomberg.com/news/articles/2017-12-21/crypto-craze-sees-long-island-iced-tea-rename-as-long-blockchain",
    "CBC, Long Island Iced Tea changing name to Long Blockchain, stock up 183% - https://www.cbc.ca/1.4460502",
    "Wikipedia, Long Blockchain Corp. (Nasdaq delisting 2018, SEC charges 2021) - https://en.wikipedia.org/wiki/Long_Blockchain_Corp."],
  scenes=[
    S("A company that sold iced tea added one word to its name. And its stock nearly tripled.", "burst", [P("buck", 960, "shock", size=1.3)], [A("juice", 1140, 560, 60), W("x3", .55, "#FFFFFF", size=300)], cap="A company that sold iced tea added one word to its name. And its stock nearly tripled."),
    S("December 2017. Bitcoin is going crazy. Everybody wants in.", "living", [P("buck", 820, "phone", face="happy"), P("girl", 1120, "cheer", flip=True)], [A("coin", 960, 420, 60, .2)], cap="December 2017. Bitcoin is going crazy. Everybody wants in."),
    S("Meanwhile, Long Island Iced Tea is losing money.", "grocery", [P("ceo", 960, "sad", size=1.3)], [A("juice", 1140, 760, 55)]),
    S("So they make a change.", "board", [P("ceo", 960, "think", size=1.3)], [], pause=.15),
    S("New name. Long Blockchain.", "board", [P("ceo", 960, "point", size=1.3)], [W("LONG|BLOCKCHAIN", .25, Y, size=180)]),
    S("Same company. Still mostly selling iced tea.", "grocery", [P("man", 960, "hold", item="cola")], [A("juice", 760, 760, 50), A("juice", 1180, 760, 50)]),
    S("The next morning the stock jumps about two hundred percent.", "wallst", [P("buck", 960, "idle", face="happy")], [dict(k="chart", kind="up", box=[700, -330, 520, 330], at=.1)], cap="The next morning the stock jumps about 200%."),
    S("In one day. Off one word.", "burstblue", [], [A("coin", 960, 620, 120), W("+200%", 0, "#2FAE7B", size=260)]),
    S("Their plan? Buy a thousand bitcoin mining machines.", "office", [P("ceo", 960, "talk", face="smug", size=1.3)], [A("server", 1240, 700, 60), N(1000, "", " MACHINES", at=.3, col=Y)], cap="Their plan? Buy 1,000 bitcoin mining machines."),
    S("That deal never happened.", "office", [P("ceo", 960, "shrug", size=1.3)], [ST("NEVER HAPPENED", .35, 140)]),
    S("In 2018, the Nasdaq kicked the stock off its exchange.", "wallst", [P("ceo", 960, "sad")], [dict(k="chart", kind="crash", box=[700, -330, 520, 330], at=.1)], cap="In 2018, the Nasdaq kicked the stock off its exchange."),
    S("And in 2021, the SEC charged three people tied to it with insider trading.", "court", [P("man", 960, "sad", size=1.3)], [W("INSIDER|TRADING", .45, RED, size=170)], cap="And in 2021, the SEC charged 3 people tied to it with insider trading."),
    S("People who bought the hype were left holding a tea company.", "living", [P("buck", 960, "hold", item="cola", face="sad", size=1.3)], []),
    S("All because of one word. Blockchain.", "burstdark", [P("buck", 960, "facepalm", size=1.3)], [A("juice", 1140, 560, 55)], pause=.0),
  ])

edsel = dict(meta=dict(title="Ford Spent Years on a Car Nobody Wanted", post="2027-01-01",
    description="Ford launched the Edsel in 1957 with one of the biggest ad pushes ever. Buyers stayed away. The car was dead by November 1959, and Ford lost about $250 million." + DISC,
    tags=["ford edsel", "edsel", "biggest car flops", "business fails", "true story", "shorts"], no_product=True),
  sources=["TIME, Autos: the $250 million flop (1959) - https://time.com/archive/6888827/autos-the-250-million-flop",
    "Wikipedia, Edsel (launch September 1957, ended November 1959, about $250 million lost) - https://en.wikipedia.org/wiki/Edsel",
    "TIME, the story of the Edsel - https://time.com/3586398/ford-edsel-history/"],
  scenes=[
    S("Ford once lost two hundred and fifty million dollars on one car.", "garage", [P("buck", 820, "shock")], [A("car", 960, 730, 100, back=True), N(250, "$", " MILLION", at=.3, col=RED)], cap="Ford once lost $250 million on one car."),
    S("It's the 1950s. Ford wants a new car for the middle class.", "prairie", [P("ceo", 960, "talk", face="happy", size=1.3)], [W("1950s", .1, size=230)], cap="It's the 1950s. Ford wants a new car for the middle class."),
    S("They spend years on it. Research. Surveys. Secret designs.", "office", [P("man", 820, "type"), P("ceo", 1120, "think", flip=True)], [dict(k="desk", x=820, w=300, screen="#9AD4F5")]),
    S("They name it after Henry Ford's son. Edsel.", "board", [P("ceo", 960, "point", size=1.3)], [W("EDSEL", .35, Y, size=230)]),
    S("The ads promise something totally new.", "burst", [], [A("car", 960, 700, 90), W("E-DAY!", .3, "#FFFFFF", size=220)]),
    S("September 1957. The big day. Showrooms open.", "garage", [P("buck", 800, "wave", face="happy"), P("girl", 1140, "cheer", flip=True)], [A("car", 960, 730, 100, back=True)], cap="September 1957. The big day. Showrooms open."),
    S("People look at it. And they don't love it.", "garage", [P("buck", 960, "think", size=1.3)], [A("car", 960, 730, 100, back=True)]),
    S("That big grille in the front? People make fun of it.", "garage", [], [A("carfront", 960, 620, 165)], [960, 560, 1.0, 960, 590, 1.25]),
    S("It's pricey. And a recession just hit.", "bankin", [P("buck", 960, "shrug", size=1.3)], [W("RECESSION", .4, RED, size=200)]),
    S("Some cars even show up with problems.", "garage", [P("man", 960, "facepalm", size=1.3)], [A("car", 960, 730, 100, back=True)]),
    S("Sales come in way short.", "office", [P("ceo", 960, "sad")], [dict(k="chart", kind="crash", box=[700, -330, 520, 330], at=.1)]),
    S("By November 1959, Ford pulls the plug.", "board", [P("ceo", 960, "sad", size=1.3)], [ST("CANCELED", .4, 190)], cap="By November 1959, Ford pulls the plug."),
    S("The loss? About two hundred and fifty million dollars. In 1950s money.", "burstdark", [P("ceo", 960, "sad", size=1.3)], [dict(k="rain"), N(250, "$", " MILLION", at=.3, col=RED)], cap="The loss? About $250 million. In 1950s money."),
    S("Today, Edsel is the word people use for a big flop.", "dump", [P("buck", 960, "shrug", size=1.3)], [A("car", 960, 730, 100, back=True)]),
    S("Years of work. Two hundred and fifty million dollars. On a car nobody wanted.", "garage", [P("buck", 960, "sad", size=1.3)], [A("car", 960, 730, 100, back=True)], cap="Years of work. $250 million. On a car nobody wanted.", pause=.0),
  ])

snapple = dict(meta=dict(title="They Paid $1.7 Billion for Snapple. Sold It for $300 Million.", post="2027-01-02",
    description="In 1994 Quaker Oats bought Snapple for $1.7 billion, hoping to repeat its Gatorade win. About three years later it sold Snapple for $300 million." + DISC,
    tags=["snapple", "quaker oats", "worst acquisitions", "business fails", "true story", "shorts"], no_product=True),
  sources=["Bloomberg Businessweek, what price the Snapple debacle? (1997) - https://www.bloomberg.com/news/articles/1997-04-13/what-price-the-snapple-debacle",
    "The Moscow Times archive, Quaker sells Snapple for over $1 billion loss (1997) - https://www.themoscowtimes.com/archive/quaker-sells-snapple-for-over-1bln-loss",
    "Wikipedia, Snapple ($1.7 billion in 1994, sold to Triarc for $300 million in 1997) - https://en.wikipedia.org/wiki/Snapple"],
  scenes=[
    S("They paid one point seven billion dollars for Snapple. Then sold it for three hundred million.", "burst", [P("buck", 900, "shock")], [A("juice", 1140, 560, 60), N(1.7, "$", " BILLION", at=.3, col="#FFFFFF", dec=1)], cap="They paid $1.7 billion for Snapple. Then sold it for $300 million."),
    S("It's 1994. Quaker Oats owns Gatorade, and it's a giant hit.", "grocery", [P("ceo", 960, "cheer", face="happy", size=1.3)], [W("1994", .1, size=230)], cap="It's 1994. Quaker Oats owns Gatorade, and it's a giant hit."),
    S("So they want another one. They pick Snapple.", "board", [P("ceo", 960, "point", size=1.3)], [A("juice", 1140, 560, 60, .3)]),
    S("The price? One point seven billion dollars.", "bankin", [P("ceo", 960, "give", item="cash", size=1.3)], [N(1.7, "$", " BILLION", at=.3, col=Y, dec=1)], cap="The price? $1.7 billion."),
    S("Some people on Wall Street say that's way too much.", "wallst", [P("man", 960, "facepalm", size=1.3)], [ST("TOO MUCH", .45, 170)]),
    S("Here's the problem. Gatorade sold in big grocery stores.", "grocery", [P("buck", 960, "hold", item="cola", face="happy")], []),
    S("Snapple sold through little delis and gas stations, run by its own distributors.", "gasstation", [P("man", 960, "hold", item="box")], [A("juice", 1140, 760, 50)], cap="Snapple sold through little delis and gas stations, run by its own distributors."),
    S("Quaker tries to run Snapple like Gatorade. The distributors push back.", "office", [P("ceo", 820, "talk"), P("man", 1120, "point", flip=True, face="angry")], []),
    S("New ads flop. Sales slide.", "office", [P("ceo", 960, "sad")], [dict(k="chart", kind="crash", box=[700, -330, 520, 330], at=.1)]),
    S("Business reporters said it was losing about one point six million dollars a day.", "burstred", [P("ceo", 960, "shock", size=1.3)], [N(1.6, "$", "M A DAY", at=.3, col="#FFFFFF", dec=1)], cap="Business reporters said it was losing about $1.6 million a day."),
    S("In 1997, Quaker gives up.", "board", [P("ceo", 960, "sad", size=1.3)], [W("1997", .2, size=230)], cap="In 1997, Quaker gives up."),
    S("They sell Snapple for three hundred million dollars.", "bankin", [P("ceo", 820, "sad"), P("boss", 1120, "hold", item="juice", flip=True, face="smug")], [N(300, "$", " MILLION", at=.3, col=RED)], cap="They sell Snapple for $300 million."),
    S("That's a loss of about one point four billion dollars.", "burstdark", [P("ceo", 960, "sad", size=1.3)], [dict(k="rain"), N(1.4, "$", " BILLION", at=.3, col=RED, dec=1)], cap="That's a loss of about $1.4 billion."),
    S("Quaker's boss left soon after.", "bankfront", [P("ceo", 960, "sad", size=1.3)], [ST("STEPPED DOWN", .45, 140)]),
    S("One point seven billion in. Three hundred million out. For a bottle of tea.", "grocery", [P("buck", 960, "hold", item="juice", face="sad", size=1.3)], [], cap="$1.7 billion in. $300 million out. For a bottle of tea.", pause=.0),
  ])

pizza = dict(meta=dict(title="He Paid 10,000 Bitcoin for Two Pizzas", post="2027-01-03",
    description="On May 22, 2010, a programmer paid 10,000 bitcoin for two pizzas. It was the first time anyone bought a real thing with bitcoin. At bitcoin's highs in 2025, those coins were worth more than a billion dollars." + DISC,
    tags=["bitcoin pizza", "bitcoin pizza day", "laszlo hanyecz", "crypto", "true story", "shorts"], no_product=True),
  sources=["Fortune, the Bitcoin Pizza Day story (10,000 BTC for two Papa John's pizzas) - https://fortune.com/article/pizza-bitcoin-day-story-laszlo-hanyecz-papa-johns-pizzas-value/",
    "Guinness World Records, first commercial bitcoin transaction (May 22, 2010) - https://guinnessworldrecords.com/world-records/696240-first-commercial-bitcoin-transaction",
    "Bitcoin Wiki, the pizza transaction - https://en.bitcoin.it/wiki/Pizza"],
  scenes=[
    S("A man once paid ten thousand bitcoin for two pizzas.", "burst", [P("buck", 860, "hold", item="pizza", face="happy")], [A("coin", 1140, 520, 55), W("10,000 BITCOIN", 0, size=170)], cap="A man once paid 10,000 bitcoin for two pizzas."),
    S("It's May 2010. Bitcoin is a weird new internet money. Almost nobody uses it.", "bedroom", [P("man", 960, "type")], [dict(k="desk", x=990, w=330, screen="#9AD4F5"), A("coin", 1140, 420, 45, .3)], cap="It's May 2010. Bitcoin is a weird new internet money. Almost nobody uses it.", night=True),
    S("A programmer in Florida has a lot of it. He mined it himself.", "bedroom", [P("man", 960, "cheer", face="happy", size=1.3)], [A("coin", 760, 420, 40, .2), A("coin", 1160, 420, 40, .4)], night=True),
    S("He posts online. Who will bring me two pizzas for ten thousand bitcoin?", "office", [P("man", 960, "type", size=1.3)], [W("2 PIZZAS =|10,000 BTC", .35, Y, size=160)], cap="He posts online. Who will bring me two pizzas for 10,000 bitcoin?", night=True),
    S("Days go by. Then someone says yes.", "office", [P("girl", 960, "wave", face="happy", size=1.3)], [], pause=.15),
    S("Two pizzas from Papa John's show up at his door.", "living", [P("girl", 820, "give", item="pizza"), P("man", 1120, "cheer", flip=True)], []),
    S("May 22nd. He sends the ten thousand bitcoin.", "living", [P("man", 960, "give", item="phone", size=1.3)], [A("coin", 1140, 520, 50, .3)], cap="May 22nd. He sends the 10,000 bitcoin."),
    S("At the time, that's worth about forty one dollars.", "living", [P("man", 960, "hold", item="pizza", face="happy", size=1.3)], [N(41, "$", "", at=.3, col="#2FAE7B")], cap="At the time, that's worth about $41."),
    S("It's the first time anyone buys a real thing with bitcoin.", "burstblue", [], [A("pizza", 960, 640, 120), ST("FIRST EVER", .4, 170)]),
    S("Then bitcoin takes off.", "wallst", [P("buck", 960, "shock", size=1.3)], [dict(k="chart", kind="up", box=[700, -330, 520, 330], at=.1)]),
    S("A few years later, those coins are worth millions.", "bankin", [P("man", 960, "sad", size=1.3)], [A("coin", 1140, 520, 50)]),
    S("By 2025, at the top, they're worth more than a billion dollars.", "burstdark", [P("man", 960, "facepalm", size=1.3)], [N(1, "$", " BILLION+", at=.3, col=Y)], cap="By 2025, at the top, they're worth more than $1 billion."),
    S("He says he doesn't regret it. Somebody had to go first.", "bedroom", [P("man", 960, "shrug", size=1.3)], [A("pizza", 1240, 760, 45)], night=True),
    S("Now every May 22nd, people celebrate Bitcoin Pizza Day.", "living", [P("buck", 820, "cheer"), P("girl", 1120, "hold", item="pizza", flip=True, face="happy")], []),
    S("Two pizzas. Ten thousand bitcoin. Probably the most expensive dinner ever.", "living", [P("buck", 960, "hold", item="pizza", face="happy", size=1.3)], [], cap="Two pizzas. 10,000 bitcoin. Probably the most expensive dinner ever.", pause=.0),
  ])

WEEK = (("2026-12-30-knight-45-minutes", knight), ("2026-12-31-long-blockchain-tea", icedtea), ("2027-01-01-edsel-flop", edsel),
        ("2027-01-02-snapple-billion", snapple), ("2027-01-03-bitcoin-pizza", pizza))
for name, d in WEEK:
    d["style"], d["captions"] = {"look": "toon"}, False
    (HERE / (name + ".json")).write_text(json.dumps(d, indent=1, ensure_ascii=False))
    print(name, len(d["scenes"]), "shots", sum(len(s["say"].split()) for s in d["scenes"]), "words")
