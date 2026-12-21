"""Writes scripts/texas-freeze-power-bills.json (long video, single true story, Dec 22, 2026 slot)."""
import json, pathlib
HERE = pathlib.Path(__file__).parent
Y, RED, GRN, ICE = "#FFD84D", "#FF6A5C", "#2FAE7B", "#9AD4F5"


def P(who, x, act="idle", **k):
    return dict(who=who, x=x, act=act, **k)


def W(t, at=0, col="#FFFFFF", y=190, **k):
    return dict(k="words", t=t, at=at, y=y, col=col, **k)


def N(to, pre="$", suf="", at=0, label=None, **k):
    d = dict(k="count", to=to, pre=pre, suf=suf, at=at, rate=.45, **k)
    if label:
        d["label"] = label
    return d


def A(art, x, y, size, at=0, **k):
    return dict(k="prop", art=art, x=x, y=y, size=size, at=at, **k)


SNOW = dict(k="snow")
CAMS = [[960, 560, 1.0, 960, 540, 1.08], [860, 600, 1.15, 820, 600, 1.35], [1060, 560, 1.1, 1100, 540, 1.2], [960, 520, 1.25, 960, 560, 1.1]]
n = [0]


def S(say, set, cast=(), fx=(), cam=None, night=False, pause=.12, chapter=None):
    n[0] += 1
    if cast:
        for f in fx:
            if f["k"] == "count" and "y" not in f:
                f["y"] = 210
    t = {"set": set, "cast": list(cast), "fx": list(fx), "cam": cam or CAMS[n[0] % 4]}
    if night:
        t["night"] = True
    d = {"type": "text", "text": "", "say": say, "pause": pause, "toon": t}
    if chapter:
        d["chapter"] = chapter
    return d


sc = [
 # cold open
 S("In February 2021, a family in Texas got an electric bill for nine thousand dollars. Their normal bill was about two hundred.", "burstred", [P("buck", 620, "hold", item="bill", face="shock")], [N(9000, at=.4, y=230), A("bill", 1350, 760, 200, .1)]),
 S("That same week, the power grid for most of the state came within four minutes and thirty seven seconds of a total collapse.", "board", [P("man", 520, "shock")], [W("4:37", .3, RED, y=260, size=300)]),
 S("And the people who lived through it found out that the cold was only the first bill.", "living", [P("buck", 760, "sit", face="worried")], [SNOW], night=True),
 S("This is the true story of the week Texas froze, and what it cost.", "prairie", [P("buck", 900, "idle", face="worried")], [SNOW, W("THE WEEK TEXAS FROZE", .3, Y, y=200)]),
 # chapter 1
 S("Texas is not a cold place. Most winters, a freeze lasts a night and then it's gone.", "prairie", [P("buck", 700, "wave", face="happy")], [], chapter="A State Built for Heat"),
 S("Houses are built for heat. Pipes often run through outside walls and attics with little or no insulation.", "living", [P("buck", 1300, "point")], [A("pipe", 760, 360, 120)]),
 S("And the power grid that runs most of the state is its own island.", "board", [P("ceo", 600, "point")], [W("ITS OWN GRID", .4, Y, y=200)]),
 S("It's run by a group called ERCOT. It mostly isn't hooked up to the grids in other states.", "office", [P("ceo", 760, "talk"), P("man", 1200, "type", flip=True)], [dict(k="tag", t="ERCOT", x=760, y=380, size=50, at=.2)]),
 S("That keeps it out from under federal rules. It also means when things go wrong, Texas can't borrow much power from its neighbors.", "burstblue", [P("ceo", 960, "shrug")], [W("NO BACKUP", .55, RED, y=200)]),
 S("There had been a warning. In 2011, a winter storm caused rolling blackouts across Texas.", "prairie", [P("man", 900, "shock")], [SNOW, dict(k="date", top="WINTER", t="2011", at=.2, x=1500, y=300)]),
 S("A federal report afterward said power plants and gas wells needed to be ready for the cold.", "office", [P("gov", 900, "hold", item="paper")], [dict(k="doc", at=.2, x=1350, y=540, w=600, s=1.2, title="2011 REPORT", rows=["Winterize power plants", "Winterize gas wells", "Plan for the cold"])]),
 S("Most of that advice was voluntary. A lot of it never got done.", "burstdark", [P("gov", 960, "shrug")], [dict(k="stamp", t="IGNORED", x=960, y=200, at=.5, size=170)]),
 S("Ten years later, the bill for that came due.", "living", [P("buck", 960, "idle", face="worried")], [SNOW], night=True, pause=.3),
 # chapter 2
 S("Mid February 2021. A storm called Uri pushes Arctic air all the way down to the Gulf.", "prairie", [P("buck", 800, "shock")], [SNOW, W("WINTER STORM URI", .3, ICE, y=200)], chapter="The Storm"),
 S("Snow falls in places that almost never see it. Roads turn to ice.", "prairie", [P("buck", [500, 900], "walk", then="shock")], [SNOW]),
 S("Buck does what everybody does. He cranks the heat.", "living", [P("buck", 800, "hold", face="happy")], [SNOW, W("HEAT ON", .5, Y, y=200)], night=True),
 S("So does everyone else in Texas. All at once.", "field", [], [dict(k="crowd", act="idle"), SNOW]),
 S("Demand for power shoots up to a winter record.", "board", [P("man", 960, "point")], [dict(k="chart", at=.1, kind="up", title="DEMAND FOR POWER")]),
 S("And at the exact same time, the supply starts to freeze.", "burstblue", [P("ceo", 960, "shock")], [SNOW]),
 S("Gas wells ice up. Pipelines lose pressure. Equipment at power plants freezes solid.", "field", [P("farmer", 600, "shock")], [SNOW, A("pipe", 1250, 700, 120, .3)]),
 S("Wind turbines freeze too. Even a nuclear plant loses a unit when a sensor line freezes.", "prairie", [P("man", 900, "facepalm")], [SNOW]),
 S("But the biggest drop comes from gas, coal and nuclear plants that weren't ready for the cold.", "board", [P("ceo", 960, "point")], [W("NOT READY", .5, RED, y=200)]),
 S("Now the grid has a problem. People want way more power than it can make.", "office", [P("man", 760, "shock"), P("ceo", 1200, "shock", flip=True)], [], night=True),
 # chapter 3
 S("A power grid has to stay balanced every second. Power in has to match power out.", "board", [P("man", 960, "think")], [W("IN = OUT", .3, Y, y=200)], chapter="Four Minutes and 37 Seconds"),
 S("If it gets too far off, the whole system starts shutting itself down to protect the equipment.", "burstdark", [], [W("SHUTDOWN", .4, RED, y=540, size=220)]),
 S("Early on Monday, February fifteenth, it gets too far off.", "office", [P("man", 960, "type", face="worried")], [dict(k="date", top="FEB 2021", t="15", at=.1, x=1500, y=300)], night=True),
 S("The grid's frequency drops below the danger line.", "board", [P("man", 960, "shock")], [dict(k="chart", at=.05, kind="crash", title="GRID FREQUENCY")]),
 S("If it stays there too long, plants start tripping off on their own.", "board", [P("ceo", 960, "shock")], [W("TICK TOCK", .4, Y, y=200)]),
 S("Later, ERCOT said the grid was four minutes and thirty seven seconds from total failure.", "burstred", [], [W("4 MINUTES|37 SECONDS", .2, "#FFFFFF", y=540, size=200)]),
 S("Total failure means a black start. The whole grid goes dark and gets rebuilt from scratch.", "living", [], [SNOW], night=True, cam=[960, 540, 1.0, 960, 540, 1.3]),
 S("Officials said that could have left Texas without power for weeks. Maybe months.", "burstdark", [P("gov", 960, "sad")], [W("WEEKS. MAYBE MONTHS.", .45, RED, y=200)]),
 S("To stop it, ERCOT orders power companies to cut people off. Fast.", "office", [P("ceo", 960, "point")], [dict(k="stamp", t="CUT POWER", x=960, y=200, at=.5, size=150)]),
 S("These were supposed to be rolling blackouts. An hour off, then back on.", "living", [P("buck", 900, "think")], [W("1 HOUR", .4, Y, y=200)], night=True),
 S("They didn't roll.", "living", [P("buck", 900, "shock")], [], night=True, pause=.4, cam=[900, 560, 1.3, 900, 560, 1.45]),
 # chapter 4
 S("Over four and a half million homes and businesses lose power.", "burstdark", [], [N(4500000, "", at=.1, label="homes and businesses in the dark")], chapter="In the Dark"),
 S("At the worst point, more than five million people are in the dark. Many for three days or more.", "living", [P("buck", 700, "sad"), P("her", 1150, "sad", flip=True)], [SNOW], night=True),
 S("Inside Buck's house, the temperature keeps falling.", "living", [P("buck", 900, "hold", face="worried")], [dict(k="count", to=41, pre="", suf="°F", at=.2, label="inside the house", rate=.3)], night=True),
 S("People sleep in their coats. They sit in running cars to warm up.", "bedroom", [P("buck", 900, "sad")], [SNOW], night=True),
 S("Some bring grills and generators inside. That's deadly. Carbon monoxide.", "burstdark", [P("man", 960, "sad")], [W("NEVER RUN THEM INSIDE", .5, RED, y=200)]),
 S("Hospitals later counted more than three hundred carbon monoxide poisoning cases.", "burstdark", [], [N(300, "", "+", at=.2, label="carbon monoxide cases")]),
 S("Then the water goes too.", "living", [P("her", 960, "shock")], [], night=True, pause=.3),
 S("Water plants lose power. Pressure drops. Nearly twelve million people are told to boil their water.", "burstblue", [], [N(12, "", " MILLION", at=.3, label="told to boil water")]),
 S("But boiling water takes power. Which a lot of people don't have.", "living", [P("buck", 960, "shrug")], [], night=True),
 S("Grocery store shelves go bare. Lines wrap around the building.", "grocery", [P("buck", 700, "sad"), P("girl", 1100, "sad")], []),
 S("And then, the pipes.", "living", [P("buck", 900, "idle")], [A("pipe", 1300, 380, 130)], night=True, pause=.3),
 S("Water expands when it freezes. A pipe in an outside wall freezes, and splits.", "burstblue", [], [A("pipe", 960, 540, 220), W("CRACK", .5, ICE, y=200)]),
 S("You might not even know. The ice plugs the crack.", "living", [P("buck", 900, "think")], [A("pipe", 1300, 380, 130)], night=True),
 S("Then it thaws, and water pours into the walls and ceilings.", "living", [P("buck", 900, "shock")], [A("pipe", 1300, 380, 130)]),
 S("Texans filed more than four hundred fifty six thousand insurance claims after the storm.", "burstred", [], [N(456500, "", at=.2, label="insurance claims")]),
 S("Plumbers were booked for weeks. Some people waited a long time just to get the water turned back on.", "living", [P("man", 800, "hold", item="phone"), P("buck", 1200, "sad", flip=True)], []),
 # chapter 5
 S("Now for the part this channel is about. The money.", "burst", [P("buck", 960, "point")], [W("THE MONEY", .3, Y, y=200)], chapter="The $9,000 Megawatt"),
 S("Texas sells electricity in a market. Prices go up and down with supply and demand.", "board", [P("ceo", 960, "talk")], [dict(k="chart", at=.1, kind="up", title="POWER PRICES")]),
 S("On a normal day, wholesale power costs somewhere around twenty five to fifty dollars a megawatt hour.", "burstblue", [], [W("$25-$50", .3, GRN, y=540, size=260)]),
 S("The highest price the market allows is nine thousand dollars.", "burstred", [], [N(9000, at=.3)]),
 S("During the storm, regulators ordered prices set right at that cap. Nine thousand.", "office", [P("gov", 960, "point")], [dict(k="stamp", t="$9,000", x=960, y=200, at=.5, size=200)]),
 S("The idea was to get every possible plant running.", "board", [P("gov", 960, "talk")], [W("MAKE MORE POWER", .4, Y, y=200)]),
 S("Most Texans pay a fixed rate. Their bills didn't change much that week.", "living", [P("her", 960, "hold", item="bill", face="happy")], []),
 S("But some people were on a different kind of plan. They paid the wholesale price, whatever it was.", "living", [P("buck", 960, "hold", item="phone", face="smug")], [W("WHOLESALE PLAN", .5, Y, y=200)]),
 S("Most of the year, that was a good deal. The pitch was simple. Pay what the market pays, and save.", "burst", [P("buck", 960, "cheer")], [dict(k="fly", n=9, path=[700, 300, 1250, 700])]),
 S("One of the best known companies selling it was called Griddy.", "office", [P("ceo", 960, "wave", face="happy")], [dict(k="tag", t="GRIDDY", x=960, y=380, size=60, at=.3)]),
 S("And then the market price went from about fifty dollars to nine thousand.", "burstred", [P("buck", 960, "shock")], [N(9000, at=.2, **{"from": 50})]),
 S("Griddy saw it coming. It told its own customers to switch to another company, fast.", "living", [P("buck", 900, "hold", item="phone", face="worried")], [dict(k="phone", at=.2, x=1400, name="Griddy", msgs=[["them", "Prices are spiking. Please consider switching providers."]])], night=True),
 S("But switching takes days. And a lot of people were sitting in the dark with dying phones.", "living", [P("buck", 900, "sad")], [], night=True),
 S("Their bank accounts were hooked up to autopay.", "bankin", [P("buck", 900, "shock")], [dict(k="fly", n=10, path=[900, 500, 1600, 300])]),
 S("Some customers had five thousand dollars pulled for five days of power.", "burstdark", [P("buck", 960, "sad")], [N(5000, at=.2, label="for five days")]),
 S("One family's bill hit about nine thousand dollars. Their usual bill was two hundred.", "living", [P("buck", 700, "hold", item="bill", face="shock"), P("her", 1150, "shock", flip=True)], [W("$200 → $9,000", .4, RED, y=200)]),
 S("Others got bills over ten thousand. For a house. For one week.", "burstred", [], [A("bill", 960, 600, 260), W("$10,000+", .3, Y, y=200)]),
 S("Some of those people still had no heat, a broken pipe, and a soaked ceiling.", "living", [P("buck", 960, "sad")], [A("pipe", 1300, 380, 120)], night=True),
 # chapter 6
 S("Then it came out that the high prices lasted longer than they needed to.", "office", [P("gov", 960, "facepalm")], [], chapter="The $16 Billion Mistake"),
 S("Late on Wednesday, the rolling outages ended. Enough power was back.", "board", [P("man", 960, "cheer")], [W("POWER'S BACK", .4, GRN, y=200)]),
 S("But the price stayed pinned at nine thousand dollars for about two more days.", "burstred", [P("ceo", 960, "shrug")], [W("STILL $9,000", .4, Y, y=200)]),
 S("The state's independent market watchdog said that extra time overcharged the market by about sixteen billion dollars.", "court", [P("gov", 960, "hold", item="paper")], [N(16000000000, at=.3, label="overcharged")]),
 S("Regulators decided not to fix it. They said reversing it would cause even more problems.", "court", [P("count", 960, "talk")], [dict(k="stamp", t="NOT FIXED", x=960, y=200, at=.5, size=170)]),
 S("Those costs flowed through power companies and co-ops. Some couldn't pay.", "bankin", [P("boss", 960, "sad")], []),
 S("The biggest power co-op in Texas, Brazos Electric, filed for bankruptcy within weeks.", "bankfront", [P("boss", 960, "sad")], [dict(k="stamp", t="BANKRUPT", x=960, y=200, at=.5, size=190)]),
 S("And the bills for that week kept showing up in people's power rates for years.", "living", [P("buck", 960, "hold", item="bill", face="sad")], []),
 # chapter 7
 S("Now the hardest number in this story.", "burstdark", [], [W("THE HARDEST NUMBER", .3, y=540, size=150)], chapter="The Cost", pause=.4),
 S("Texas health officials counted two hundred and forty six deaths from the storm.", "burstdark", [], [N(246, "", at=.2, label="deaths, official count")]),
 S("About two out of three died of hypothermia. Many of them in their own homes.", "living", [], [SNOW], night=True, pause=.3),
 S("Some researchers believe the real number was higher than that.", "burstdark", [], [W("LIKELY HIGHER", .3, RED, y=540, size=180)]),
 S("Damage and losses across the state were estimated at one hundred ninety five billion dollars or more.", "burstred", [], [N(195, "$", " BILLION", at=.2, label="estimated damage and losses")]),
 S("That likely made it the most expensive disaster in Texas history.", "burstdark", [P("gov", 960, "sad")], []),
 S("The governor and state regulators replaced most of ERCOT's leaders. The grid's chief was fired.", "office", [P("ceo", [960, 1500], "walk", then="sad")], [dict(k="stamp", t="FIRED", x=960, y=200, at=.5, size=200)]),
 S("Lawmakers passed new rules. Power plants and some gas facilities now have to get ready for winter.", "court", [P("gov", 960, "hold", item="paper")], [W("WINTERIZE", .4, Y, y=200)]),
 S("The kind of plan that tied home bills straight to the wholesale price was banned for homes.", "court", [P("count", 960, "point")], [dict(k="stamp", t="BANNED", x=960, y=200, at=.5, size=190)]),
 S("And Griddy? The company went bankrupt about a month after the storm.", "bankfront", [P("ceo", 960, "sad")], [dict(k="stamp", t="BANKRUPT", x=960, y=200, at=.5, size=190)]),
 # chapter 8
 S("So what do you actually take from a story like this? A few plain things, not advice.", "living", [P("buck", 960, "think")], [], chapter="What Buck Would Do Now"),
 S("One. Know what kind of power plan you're on. Read the part about how the price can change.", "living", [P("buck", 900, "hold", item="paper")], [W("1. KNOW YOUR PLAN", .3, Y, y=200)]),
 S("If your bill can jump with the market, ask what happens in an emergency.", "office", [P("buck", 900, "phone")], []),
 S("Two. Find your main water shut off today. Not during the flood.", "living", [P("buck", 900, "point")], [A("pipe", 1300, 760, 90), W("2. FIND THE SHUT OFF", .3, Y, y=200)]),
 S("On a hard freeze night, open the cabinet doors under sinks and let a faucet drip.", "living", [P("buck", 900, "hold")], [SNOW], night=True),
 S("Three. Wrap pipes in outside walls, crawl spaces and garages before winter, not after.", "garage", [P("buck", 900, "hold", item="pipe")], [W("3. WRAP THE PIPES", .3, Y, y=200)]),
 S("Four. Never run a grill or a generator inside, or in a closed garage. Not even for a minute.", "burstdark", [P("buck", 960, "point")], [W("4. NEVER INSIDE", .3, RED, y=200)]),
 S("Five. Check what your home insurance covers for water damage before you need it.", "bankin", [P("buck", 900, "hold", item="paper")], [W("5. CHECK YOUR POLICY", .3, Y, y=200)]),
 S("None of that would have fixed the grid. But it can shrink your own bill when the next storm hits.", "prairie", [P("buck", 900, "idle")], [SNOW]),
 # end
 S("The cold lasted about a week.", "prairie", [P("buck", 900, "idle")], [SNOW], pause=.3),
 S("The pipes took months. The lawsuits took years. And the bills are still being paid off.", "living", [P("buck", 900, "hold", item="bill", face="sad")], []),
 S("All because a grid built for summer was never made ready for winter.", "board", [P("ceo", 960, "shrug")], [], night=True),
 S("And because, for four minutes and thirty seven seconds, nobody knew if the lights would ever come back.", "living", [P("buck", 900, "idle")], [W("4:37", .4, Y, y=200, size=280)], night=True, pause=.5),
]

spec = dict(
 meta=dict(title="Texas Froze, Then the $9,000 Power Bills Came", thumb_text="$9,000 POWER BILL", no_product=True,
   description="In February 2021 a winter storm knocked out power to more than 4.5 million Texas homes and businesses. The grid came within 4 minutes and 37 seconds of total collapse. Then some families got power bills of $5,000 to $10,000 for a single week.\n\nThis is the true story of the week Texas froze, told with Buck.\n\nCHAPTERS\n@@CH@@\n\nSources are listed below. General information, not financial, legal or insurance advice. Never run a grill or generator indoors.",
   tags=["texas freeze 2021", "winter storm uri", "griddy", "ercot", "texas power outage", "power bill", "frozen pipes", "money mistakes", "true story", "stick figure story"],
   thumb_toon={"set": "burstred", "cam": [960, 540, 1.0, 960, 540, 1.0],
     "cast": [{"who": "buck", "x": 560, "act": "hold", "item": "bill", "face": "shock", "size": 2.0, "y": 1370}],
     "fx": [dict(k="snow"), A("bill", 1420, 700, 230), {"k": "words", "at": 0, "t": "$9,000", "x": 960, "y": 185, "size": 290, "rot": -.03, "col": Y},
            {"k": "words", "at": 0, "t": "POWER BILL", "x": 960, "y": 930, "size": 220, "rot": -.02}]}),
 sources=[
  "NBC DFW, ERCOT: Texas was 4 minutes and 37 seconds away from a blackout that could have lasted months - https://www.nbcdfw.com/investigations/ercot-texas-was-4-minutes-and-37-seconds-away-from-a-blackout-that-could-have-lasted-months/2562592/",
  "ABC13, Texas power grid was 4 minutes from catastrophic failure - https://abc13.com/power-grid-was-4-minutes-from-catastrophic-failure-ercot-says/10367289/",
  "NPR, after days of outages some Texas residents face huge electric bills (prices allowed to $9 a kWh vs about 12 cents) - https://www.npr.org/sections/live-updates-winter-storms-2021/2021/02/21/969912613/after-days-of-mass-outages-some-texas-residents-now-face-huge-electric-bills",
  "Dallas Morning News, Griddy customers face $5,000 bills for 5 freezing days - https://www.dallasnews.com/business/2021/02/20/griddy-customers-face-5000-bills-for-5-freezing-days-in-texas",
  "AOL / AP, some households face electricity bills as high as $10,000 - https://www.aol.com/news/deep-freeze-subsides-texans-now-205224279.html",
  "CBS Austin, ERCOT overcharged power companies $16 billion, market monitor says - https://cbsaustin.com/newsletter-daily/ercot-overcharged-power-companies-16-billion-during-winter-freeze-firm-says",
  "NPR, Texas puts final storm death toll at 246 - https://www.npr.org/2022/01/03/1069974416/texas-winter-storm-final-death-toll",
  "Texas DSHS, February 2021 winter storm mortality report - https://www.dshs.texas.gov/sites/default/files/news/updates/SMOC_FebWinterStorm_MortalitySurvReport_12-30-21.pdf",
  "Insurance Journal, more than 456.5K claims filed in Texas after winter storm - https://www.insurancejournal.com/news/southcentral/2021/09/24/633569.htm",
  "Wikipedia, 2021 Texas power crisis (4.5M+ homes and businesses, 12M boil-water, $195B+, 2011 FERC report, SB 3, $9,000 cap, Chambers County $9,000 bill) - https://en.wikipedia.org/wiki/2021_Texas_power_crisis",
  "Texas Tribune, Griddy files for bankruptcy (March 2021) - https://www.texastribune.org/2021/03/16/griddy-bankruptcy-electricity-bills",
  "Bloomberg Law, Texas set to ban Griddy-like electricity plans after blackouts - https://news.bloomberglaw.com/environment-and-energy/texas-set-to-ban-griddy-like-electricity-plans-after-blackouts",
  "Texas Tribune, Texas pauses electric bills and disconnections - https://www.texastribune.org/2021/02/22/texas-pauses-electric-bills",
 ],
 style={"look": "toon"}, captions=False, scenes=sc)
(HERE / "texas-freeze-power-bills.json").write_text(json.dumps(spec, indent=1, ensure_ascii=False))
print(len(sc), "shots", sum(len(s["say"].split()) for s in sc), "words")
