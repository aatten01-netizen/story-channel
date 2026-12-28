"""Writes scripts/fake-invoice-giants.json (long video, single true story, Fri Jan 1, 2027 slot)."""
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


INV = lambda x=1350, y=600, s=170, at=.1: A("invoice", x, y, s, at)
sc = [
 # cold open
 S("Between 2013 and 2015, two of the richest tech companies on Earth paid more than a hundred million dollars on bills that were fake.", "burstred", [P("buck", 620, "shock")], [N(122, "$", " MILLION", at=.4, y=230), INV(1400, 640, 200)]),
 S("The companies were Google and Facebook. The man behind it never hacked a single computer.", "office", [P("crook", 700, "talk", face="smug")], [W("NO HACKING", .45, Y, y=200)]),
 S("He just sent them invoices. And they paid.", "bankin", [P("crook", 900, "cheer", face="smug")], [dict(k="fly", n=10, path=[1600, 300, 900, 520], at=.2)]),
 S("This is the true story of the fake invoice scam that fooled two tech giants, and how the same trick hits small businesses and families every day.", "burstdark", [P("buck", 960, "idle", face="worried")], [W("FAKE BILLS", .3, RED, y=200, size=220)]),
 # chapter 1
 S("To get this, you need to know how a big company pays its bills.", "office", [P("buck", 700, "point")], [dict(k="desk", x=1250, w=420, screen="#9AD4F5")], chapter="How Big Companies Pay"),
 S("Google and Facebook buy a lot of hardware. Servers, parts, computers to run their data centers.", "office", [P("ceo", 650, "talk")], [A("server", 1150, 640, 90), A("server", 1450, 640, 90)]),
 S("Every month, thousands of invoices pour in from suppliers all over the world.", "board", [P("man", 600, "shock")], [INV(1100, 520, 120, .1), INV(1380, 560, 120, .25), INV(1640, 520, 120, .4)]),
 S("Somebody in accounts payable checks each one, and the money goes out by wire.", "office", [P("man", 760, "type"), P("her", 1250, "hold", item="paper", flip=True)], [dict(k="desk", x=760, w=360, screen="#9AD4F5")]),
 S("It's a system built for speed. Pay the real suppliers on time, keep the servers coming.", "office", [P("her", 960, "type", face="happy")], [dict(k="desk", x=990, w=380, screen="#2FAE7B")]),

 S("Here's the thing about a wire. It's not like a credit card. There's no easy undo button.", "bankin", [P("man", 900, "shrug")], [W("NO UNDO", .45, RED, y=200)]),
 S("Once the money lands in another bank, in another country, getting it back can take months. Sometimes it never comes back.", "bankfront", [P("man", 960, "sad")], [dict(k="fly", n=8, path=[700, 500, 1700, 300])]),
 S("So the whole system leans on one thing. Trust that the bill is real.", "office", [P("her", 960, "hold", item="paper", face="happy")], [W("TRUST", .4, Y, y=200, size=240)]),
 S("And one of those real suppliers is a giant company in Taiwan called Quanta Computer.", "board", [P("ceo", 600, "point")], [W("QUANTA COMPUTER", .3, Y, y=200, size=170)]),
 S("Quanta builds hardware for the biggest names in tech. Google and Facebook both did business with it.", "office", [P("ceo", 760, "talk", face="happy"), P("man", 1200, "wave", flip=True)], [A("server", 1550, 640, 80)]),
 S("So a bill from Quanta? That's normal. That gets paid.", "office", [P("her", 960, "type")], [INV(1350, 600, 150, .3), dict(k="stamp", t="APPROVED", x=960, y=200, at=.55, size=160)]),
 # chapter 2
 S("Now meet a man from Lithuania. In 2013, he's in his forties.", "prairie", [P("crook", 900, "idle", face="smug")], [W("LITHUANIA", .3, y=200)], chapter="The Copycat Company"),
 S("He isn't a famous hacker. He doesn't write viruses. He's a businessman with a plan.", "office", [P("crook", 960, "think", face="smug")], []),
 S("Step one. He goes to Latvia, right next door, and registers a company.", "bankfront", [P("crook", [500, 900], "walk", then="give", item="paper")], [dict(k="tag", t="LATVIA", x=1300, y=380, size=52, at=.3)]),
 S("The name he picks? Quanta Computer.", "burstblue", [P("crook", 960, "cheer", face="smug")], [W("QUANTA COMPUTER", .4, Y, y=200, size=180)]),
 S("Same name as the real one in Taiwan. Totally different company.", "office", [P("ceo", 650, "idle"), P("crook", 1270, "idle", flip=True, face="smug")], [dict(k="tag", t="REAL", x=650, y=380, size=52, at=.2, col="#1F8A4C"), dict(k="tag", t="FAKE", x=1270, y=380, size=52, at=.45, col="#D9483B")]),
 S("Step two. He opens bank accounts in that company's name. In Latvia, and in Cyprus.", "bankin", [P("crook", 960, "give", item="paper")], [A("cash", 1350, 560, 70, .4)]),
 S("So now, if a bank wire says it's going to Quanta Computer, it really is going to a company called Quanta Computer.", "bankin", [P("crook", 900, "point", face="smug")], [W("SAME NAME", .45, Y, y=200)]),
 S("Just not the right one.", "burstdark", [P("crook", 960, "idle", face="smug")], [], pause=.3),
 # chapter 3
 S("Step three is the part that made it work. The paperwork.", "office", [P("crook", 760, "type")], [dict(k="desk", x=760, w=360, screen="#D9483B")], chapter="The Paperwork"),
 S("He and the people working with him made fake invoices that looked like Quanta's.", "office", [P("crook", 700, "hold", item="paper")], [INV(1300, 600, 170, .3)]),
 S("Then fake contracts. Fake letters. Even fake corporate stamps, the kind companies press onto official papers.", "board", [P("crook", 900, "give", item="paper")], [dict(k="doc", at=.2, x=1400, y=560, w=520, s=1.1, title="CONTRACT", rows=["Supplier: Quanta", "Signed: looks real", "Stamp: fake"])]),
 S("He forged signatures from executives at the real companies.", "office", [P("crook", 960, "type", face="smug")], [W("FORGED", .45, RED, y=200)]),
 S("And the emails looked right. They came from addresses that looked like they belonged to Quanta and its people.", "office", [P("her", 760, "phone")], [dict(k="phone", x=1350, msgs=[["them", "Hi, invoice for last month attached."], ["them", "New bank details below."]])]),
 S("A letter off here. A dash there. The kind of thing nobody checks on a busy Tuesday.", "burstblue", [], [W("quanta-c0mputer", .2, Y, y=420, size=140), W("ONE LETTER OFF", .55, RED, y=650, size=130)]),
 S("The bills were for real-looking hardware, at real-looking prices.", "office", [P("her", 960, "hold", item="paper")], [A("server", 1400, 640, 80)]),

 S("Think about the person on the other end. Their inbox has hundreds of bills a week.", "office", [P("man", 960, "type", face="worried")], [INV(1350, 520, 110, .1), INV(1550, 600, 110, .3)]),
 S("The supplier name is right. The amount looks normal. The paperwork has stamps and signatures.", "office", [P("man", 960, "hold", item="paper")], [dict(k="list", rows=["Name: right", "Amount: normal", "Stamp: yes"], x=1400, y=320, at=.15)]),
 S("Why would they stop and call Taiwan?", "office", [P("man", 960, "shrug")], [], pause=.3),
 S("And they went to the workers whose job was to pay Quanta.", "office", [P("her", 960, "type")], [INV(1400, 560, 150, .2)]),
 # chapter 4
 S("And it worked.", "burstred", [P("crook", 960, "cheer", face="smug")], [], chapter="The Money Moves", pause=.3),
 S("Facebook paid. Google paid. Wire after wire, for about two years.", "bankin", [P("crook", 900, "cheer", face="smug")], [dict(k="fly", n=12, path=[1700, 260, 950, 520], at=.1)]),
 S("By the end, Facebook had sent about ninety nine million dollars.", "burstblue", [], [N(99, "$", " MILLION", at=.2, label="Facebook")]),
 S("Google had sent about twenty three million.", "burstblue", [], [N(23, "$", " MILLION", at=.2, label="Google")]),
 S("Together, about one hundred and twenty two million dollars.", "burstdark", [P("crook", 960, "cheer", face="smug")], [N(122, "$", " MILLION", at=.25, y=230)]),
 S("The money didn't sit still. It landed in Latvia and Cyprus, then got wired on.", "bankin", [P("crook", 900, "point")], [dict(k="fly", n=10, path=[900, 500, 1700, 300])]),
 S("Prosecutors say it went to accounts in Slovakia, Lithuania, Hungary and Hong Kong.", "board", [P("crook", 700, "point")], [dict(k="list", rows=["Slovakia", "Lithuania", "Hungary", "Hong Kong"], x=1350, y=320, at=.15)]),

 S("He also used a fake version of his own story. When banks asked about the big wires, he showed them the fake contracts and invoices as proof.", "bankin", [P("crook", 760, "give", item="paper"), P("man", 1200, "hold", item="paper", flip=True)], [dict(k="stamp", t="LOOKS LEGIT", x=960, y=200, at=.6, size=150)]),
 S("Paper backing up paper. All of it fake.", "burstdark", [], [INV(800, 600, 150, .1), INV(1120, 600, 150, .3)], pause=.3),
 S("Every hop makes money harder to follow. That's the point.", "burstdark", [P("crook", 960, "idle", face="smug")], [W("HARD TO FOLLOW", .4, Y, y=200)]),
 S("Some of it bought real estate. Some of it just sat in accounts with his name on them.", "bankfront", [P("crook", 960, "hold", item="cash", face="happy")], []),

 S("Picture it from his side. Every few weeks, another wire lands. Millions at a time.", "bankin", [P("crook", 960, "hold", item="cash", face="happy")], [A("cash", 1350, 560, 70, .3), A("cash", 1500, 600, 70, .5)]),
 S("No break-in to plan. No getaway car. Just more paper, and more patience.", "office", [P("crook", 960, "type", face="smug")], [INV(1400, 560, 130, .3)]),
 S("And the longer it works, the more normal it looks to the people paying.", "office", [P("her", 960, "type", face="happy")], [dict(k="stamp", t="PAID", x=960, y=200, at=.5, size=170)]),
 S("Here's what's wild. These companies have some of the best security engineers in the world.", "office", [P("man", 760, "type"), P("ceo", 1200, "think", flip=True)], [dict(k="desk", x=760, w=360, screen="#9AD4F5")]),
 S("But nobody broke in. No password was stolen. The firewall did its job.", "burstblue", [], [A("server", 960, 640, 110), W("NOT HACKED", .4, Y, y=200)]),
 S("The weak spot wasn't a computer. It was a person, trusting a piece of paper.", "office", [P("her", 960, "hold", item="paper", face="worried")], []),
 # chapter 5
 S("Then somebody noticed.", "office", [P("her", 960, "idle", switch=[.35, "shock"])], [], chapter="Caught", pause=.3),
 S("Google says it caught the fraud and alerted the authorities. Facebook says it recovered most of the money.", "court", [P("ceo", 760, "talk"), P("man", 1200, "point", flip=True)], [W("FOUND OUT", .4, GRN, y=200)]),
 S("In 2017, US prosecutors in New York charged the Lithuanian man with wire fraud and money laundering.", "court", [P("gov", 900, "hold", item="paper")], [dict(k="doc", at=.2, x=1400, y=560, w=520, s=1.1, title="CHARGES", rows=["Wire fraud", "Money laundering", "Identity theft"])]),
 S("He was arrested in Lithuania that March.", "jail", [P("cop", 760, "point"), P("crook", 1150, "cuffed", flip=True)], [dict(k="stamp", t="ARRESTED", x=960, y=200, at=.5, size=170)]),
 S("A few months later, he was sent to the United States to face the charges.", "prairie", [P("crook", [600, 1200], "walk", then="sad")], [dict(k="plane", at=.3)]),
 S("At first, he said he was innocent.", "court", [P("crook", 960, "shrug")], []),

 S("Prosecutors laid it all out. The fake company. The forged papers. The trail of wires.", "court", [P("gov", 760, "point"), P("crook", 1200, "sad", flip=True)], [dict(k="list", rows=["Fake company", "Forged papers", "Wire trail"], x=1400, y=320, at=.15)]),
 S("And they could follow the money, because banks keep records of every hop.", "bankin", [P("cop", 960, "hold", item="paper")], [dict(k="fly", n=8, path=[700, 300, 1600, 500])]),
 S("In March 2019, he changed his mind. He pleaded guilty to wire fraud.", "court", [P("crook", 960, "sad")], [dict(k="stamp", t="GUILTY", x=960, y=200, at=.5, size=200)]),
 S("He admitted he made the fake invoices, the fake contracts and the fake letters.", "court", [P("crook", 760, "sad"), P("count", 1200, "point", flip=True)], [INV(1550, 560, 120, .3)]),
 S("In December 2019, a judge sentenced him to five years in federal prison.", "jail", [P("crook", 960, "cuffed")], [W("5 YEARS", .4, RED, y=200, size=240)]),
 S("He was also ordered to give up about forty nine point seven million dollars.", "court", [P("crook", 960, "sad")], [N(49.7, "$", " MILLION", at=.25, dec=1, label="ordered to forfeit")]),
 S("One hundred and twenty two million dollars. From a company name, a stack of fake paper, and a lot of nerve.", "burstdark", [P("crook", 960, "sad")], [N(122, "$", " MILLION", at=.25, y=230)]),
 # chapter 6

 S("And he wasn't the only one to try it on a big company.", "burstdark", [P("buck", 960, "think")], [], chapter="Not the Only One"),
 S("In 2015, a networking company called Ubiquiti told regulators it lost about forty six point seven million dollars the same way.", "office", [P("ceo", 900, "facepalm")], [N(46.7, "$", " MILLION", at=.3, dec=1, y=230, label="Ubiquiti, 2015")]),
 S("Someone posing as people inside the company emailed the finance team and asked for wires to overseas accounts. The team sent them.", "office", [P("her", 760, "type"), P("crook", 1250, "talk", flip=True, face="smug")], [dict(k="fly", n=8, path=[800, 500, 1700, 300], at=.4)]),
 S("In 2019, a Toyota parts company in Europe lost about thirty seven million dollars after someone told staff to change where a payment went.", "bankin", [P("boss", 960, "shock")], [N(37, "$", " MILLION", at=.3, y=230, label="Toyota Boshoku, 2019")]),
 S("Different companies. Different years. The same move. Pretend to be someone trusted, then point the money somewhere new.", "burstblue", [P("crook", 960, "point", face="smug")], [W("SAME MOVE", .45, Y, y=200)]),
 S("Now, you might think, okay, that's a problem for giant companies. Not me.", "living", [P("buck", 900, "shrug")], [], chapter="It Happens to Regular People"),
 S("But this trick has a name. The FBI calls it business email compromise.", "office", [P("gov", 900, "talk")], [W("BUSINESS EMAIL|COMPROMISE", .4, Y, y=220, size=150)]),
 S("Someone pretends to be a person or a company you already pay, and asks you to send money somewhere new.", "living", [P("buck", 760, "phone")], [dict(k="phone", x=1350, msgs=[["them", "Our bank changed. Please use this new account."]])]),
 S("The FBI says it's one of the costliest kinds of online crime it sees. Billions of dollars a year.", "burstred", [], [W("BILLIONS A YEAR", .35, "#FFFFFF", y=540, size=180)]),
 S("It hits small businesses. A fake bill from a supplier you actually use.", "shop", [P("buck", 900, "hold", item="paper")], [INV(1350, 600, 150, .3)]),
 S("It hits people buying a house. A fake email from the title company with new wire instructions, right before closing.", "living", [P("buck", 700, "phone"), P("her", 1150, "worried", flip=True)], [A("cash", 1450, 560, 60, .4)]),
 S("And it hits families. A fake bill from a contractor, a landlord, or a company that looks like one you know.", "living", [P("her", 960, "hold", item="bill", face="worried")], []),

 S("Think about how that feels. You did everything right. You paid the bill. And the money's just gone.", "living", [P("her", 960, "sad")], [], pause=.3),
 S("Big companies have lawyers and insurance to chase it. Most families and small shops don't.", "shop", [P("buck", 960, "shrug")], [W("NO BACKUP", .45, RED, y=200)]),
 S("The trick is always the same. Look like someone you trust, then change where the money goes.", "burstdark", [P("crook", 960, "talk", face="smug")], [W("SAME TRICK", .4, Y, y=200)]),
 # chapter 7
 S("So how do you not get Quanta'd?", "living", [P("buck", 900, "think")], [], chapter="Don't Be Next"),
 S("First, before you pay any bill, match it to something you actually ordered or signed up for.", "living", [P("buck", 760, "hold", item="paper")], [dict(k="list", rows=["Did I order this?"], x=1350, y=320, at=.2)]),
 S("Second, if anyone says their bank details changed, don't reply to that email.", "living", [P("buck", 900, "phone", face="worried")], [W("DON'T REPLY", .4, RED, y=200)]),
 S("Call them, on a number you already had. Not the one in the message.", "living", [P("buck", 960, "phone", face="happy")], [dict(k="list", rows=["Did I order this?", "Call a number I already have"], x=1350, y=320, at=.1)]),
 S("Third, look closely at the email address. One letter can be all it takes.", "burstblue", [], [W("quanta-c0mputer", .2, Y, y=420, size=140), W("CHECK IT", .55, "#FFFFFF", y=650, size=150)]),

 S("Fourth, for big payments, have two people sign off. One to check, one to send.", "office", [P("buck", 760, "talk"), P("her", 1200, "type", flip=True)], [dict(k="list", rows=["Did I order this?", "Call a number I already have", "Two people sign off"], x=1350, y=320, at=.1)]),
 S("That one step is what a lot of companies added after cases like this.", "office", [P("ceo", 960, "point")], []),
 S("And fifth, slow down when a message feels rushed. Urgent is how they get you to skip the check.", "living", [P("buck", 900, "think")], [W("SLOW DOWN", .4, Y, y=200)]),

 S("None of these steps need special software. They just need you to pause for one minute.", "living", [P("buck", 960, "talk", face="happy")], [W("ONE MINUTE", .4, Y, y=200)]),
 S("And if you already sent money to a scammer, call your bank right away and report it to the FBI's crime site, IC3.", "bankin", [P("buck", 900, "phone")], [W("CALL YOUR BANK", .4, Y, y=200)]),
 S("Speed matters. Sometimes a wire can be stopped if the bank hears about it fast.", "bankin", [P("her", 960, "type")], []),
 # wrap
 S("Two companies with some of the best security on Earth lost over a hundred million dollars.", "office", [P("ceo", 960, "facepalm")], [N(122, "$", " MILLION", at=.3, y=230)], chapter="The Lesson"),
 S("Not to a hacker. To an invoice.", "burstdark", [], [INV(960, 600, 260, .1)], pause=.4),

 S("It didn't need a genius. It needed a name that looked right, and a system that was in a hurry.", "board", [P("crook", 900, "shrug", face="smug")], []),
 S("And it worked on a company that sorts the whole world's information, and a company that knows your friends better than you do.", "burstblue", [P("buck", 960, "facepalm")], []),
 S("So next time a bill shows up asking you to pay somewhere new, slow down.", "living", [P("buck", 900, "hold", item="bill", face="worried")], []),
 S("Because if it can happen to Google and Facebook, it can happen to anybody.", "living", [P("buck", 960, "shrug")], [], pause=.5),
]

spec = dict(
 meta=dict(title="Google and Facebook Paid $122 Million in Fake Bills", thumb_text="$122 MILLION IN FAKE BILLS", no_product=True,
   description="Between 2013 and 2015 a man from Lithuania set up a company with the same name as a real hardware supplier and sent Google and Facebook fake invoices. They paid about $122 million before it was caught.\n\nThis is the true story of the fake invoice scam, told with Buck, plus how the same trick hits small businesses and families.\n\nCHAPTERS\n@@CH@@\n\nSources are listed below. General information, not financial or legal advice. If you sent money to a scammer, call your bank right away and report it at ic3.gov.",
   tags=["fake invoice scam", "google facebook scam", "business email compromise", "bec scam", "quanta computer scam", "wire fraud", "scam stories", "true story", "money mistakes", "invoice fraud"],
   thumb_toon={"set": "burstred", "cam": [960, 540, 1.0, 960, 540, 1.0],
     "cast": [{"who": "crook", "x": 560, "act": "hold", "item": "paper", "face": "smug", "size": 2.0, "y": 1370}],
     "fx": [A("invoice", 1420, 640, 230), {"k": "words", "at": 0, "t": "$122 MILLION", "x": 960, "y": 185, "size": 260, "rot": -.03, "col": Y},
            {"k": "words", "at": 0, "t": "FAKE BILLS", "x": 960, "y": 930, "size": 220, "rot": -.02}]}),
 sources=[
  "US DOJ (SDNY), Lithuanian man sentenced to 5 years in prison for theft of over $120 million in fraudulent business email compromise scheme (Dec 2019) - https://www.justice.gov/usao-sdny/pr/lithuanian-man-sentenced-5-years-prison-theft-over-120-million-fraudulent-business",
  "NPR, man pleads guilty to scheme that fleeced Google and Facebook (March 2019) - https://www.npr.org/2019/03/25/706715377",
  "Bloomberg, scammer gets five years for $120 million theft from Facebook and Google - https://www.bloomberg.com/news/articles/2019-12-19/facebook-google-scammer-gets-five-years-in-120-million-theft",
  "CyberScoop, Facebook and Google scam: man sentenced - https://cyberscoop.com/facebook-google-scam-man-sentenced/",
  "Sophos Naked Security, man jailed for $122 million scam that fooled Google and Facebook - https://www.sophos.com/en-us/blog/man-jailed-for-122-million-scam-that-fooled-google-and-facebook",
  "SecurityWeek, Lithuanian man sentenced to prison over BEC scheme targeting Facebook, Google - https://www.securityweek.com/lithuanian-man-sentenced-prison-over-bec-scheme-targeting-facebook-google/",
  "FBI IC3, business email compromise - https://www.ic3.gov/PSA/2024/PSA240911",
  "Reuters, Ubiquiti says it lost $46.7 million to business email scam (2015) - https://www.reuters.com/article/us-ubiquiti-cyber-idUSKCN0QC1DJ20150807",
  "Wikipedia, Toyota Boshoku (2019 $37 million BEC loss) - https://en.wikipedia.org/wiki/Toyota_Boshoku",
  "Krebs on Security, Tech firm Ubiquiti suffers $46M cyberheist - https://krebsonsecurity.com/2015/08/tech-firm-ubiquiti-suffers-46m-cyberheist/",
 ],
 style={"look": "toon"}, captions=False, scenes=sc)
(HERE / "fake-invoice-giants.json").write_text(json.dumps(spec, indent=1, ensure_ascii=False))
print(len(sc), "shots", sum(len(s["say"].split()) for s in sc), "words")
