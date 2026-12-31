"""Shorts for Jan 4-6, 2027 (chat with Andy, Dec 31). First with the new voice. Lineup from NEXT-WEEK.md."""
import json
import pathlib
import sys
HERE = pathlib.Path(__file__).parent
sys.path.insert(0, str(HERE))
from make_week_1228 import A, DISC, GRN, N, P, RED, S, ST, T, W, Y, ZOOM  # noqa: E402

FLY = dict(k="fly", n=12, path=[960, 760, 1330, 120], arc=260)

yahoo = dict(meta=dict(title="Yahoo Said No to $44.6 Billion", post="2027-01-04",
    description="In February 2008 Microsoft offered $44.6 billion for Yahoo. The board said the offer was too low. Eight years later Yahoo agreed to sell its main business to Verizon for $4.83 billion, and the final price came in lower." + DISC,
    tags=["yahoo", "microsoft yahoo", "verizon yahoo", "business fails", "money mistakes", "true story", "shorts"], no_product=True),
  sources=["NPR, Yahoo rejects Microsoft bid (Feb 11, 2008; $44.6 billion, 62 percent premium) - https://www.npr.org/2008/02/11/18878552/yahoo-rejects-microsoft-bid",
    "ITPro, Timeline: how Microsoft and Yahoo nearly got together - https://www.itpro.com/194529/timeline-how-microsoft-and-yahoo-nearly-got-together",
    "NPR, Verizon buys Yahoo for $4.8 billion (July 25, 2016) - https://www.npr.org/sections/thetwo-way/2016/07/25/487312798/verizon-buys-yahoo-for-4-8-billion-in-cash-touting-gains-in-mobile",
    "Fortune, Verizon closes $4.48 billion Yahoo acquisition (June 13, 2017) - https://fortune.com/2017/06/13/verizon-closes-yahoo-acquisition/"],
  scenes=[
    S("Yahoo turned down forty four billion dollars.", "burstred", [P("buck", [760, 960], "run", then="shock", size=1.3)], [W("$44.6 BILLION", 0, size=200), FLY], cap="Yahoo turned down $44 billion."),
    S("Then it sold for about a tenth of that.", "burstdark", [P("buck", 960, "facepalm", size=1.3)], [dict(k="rain")]),
    S("Back in 2008, Yahoo's one of the biggest names on the internet.", "office", [P("ceo", 960, "cheer", face="happy", size=1.3)], [A("portal", 960, 640, 110, back=True), W("2008", 0, size=230)]),
    S("Mail, news, sports, all of it.", "burstblue", [], [A("portal", 960, 520, 150)], [960, 540, 1.0, 960, 530, 1.1]),
    S("But Google's eating its lunch. And Microsoft wants in.", "board", [P("boss", 960, "think", face="smug", size=1.3)], []),
    S("So Microsoft makes an offer. Forty four point six billion dollars.", "board", [P("boss", 960, "hold", item="offer", face="smug", size=1.3)], [], cap="So Microsoft makes an offer. $44.6 billion."),
    S("That's sixty two percent more than the stock was worth the day before.", "wallst", [P("buck", 960, "cheer", size=1.3)], [W("+62%", 0, GRN, size=280)], cap="That's 62% more than the stock was worth the day before."),
    S("Ten days later, the board answers.", "board", [P("ceo", 960, "think", size=1.3)], [], cap="Ten days later, the board answers.", pause=.3),
    S("No. Too low.", "burstred", [P("ceo", 960, "shrug", face="smug", size=1.3)], [ST("TOO LOW", .1, 200)]),
    S("Microsoft walks away. And Yahoo keeps slipping.", "wallst", [P("ceo", 960, "sad")], [dict(k="chart", kind="crash", box=[700, -330, 520, 330], at=0)]),
    S("Eight years go by. Verizon comes along.", "office", [P("ceo", 850, "sad"), P("son", [1240, 1110], "idle", then="give", item="cash", flip=True)], []),
    S("The price for Yahoo's main business? Under five billion.", "bankin", [P("ceo", 960, "sad", size=1.3)], [W("UNDER $5|BILLION", .4, RED, size=190)], cap="The price for Yahoo's main business? Under $5 billion."),
    S("Now, to be fair, Yahoo kept its piece of Alibaba, and that was worth a fortune.", "bankfront", [P("buck", 960, "talk", size=1.3)], []),
    S("But the website everybody knew? Gone, for a fraction of that first offer.", "dump", [P("buck", 960, "sad", size=1.3)], [A("portal", 960, 760, 100, back=True)]),
    S("And it all goes back to one word. No.", "burstred", [P("buck", 960, "shrug", size=1.3)], [W("$44.6 BILLION", 0, size=200)], pause=.0),
  ])

google = dict(meta=dict(title="He Could Have Bought Google for $750,000", post="2027-01-05",
    description="In 1999 Google's founders were ready to sell to a website called Excite for about $750,000. Excite's boss passed, and he had a reason. The longer story, with five more famous no's, is on the channel." + DISC,
    tags=["google", "excite google", "google 750000", "business fails", "money mistakes", "true story", "shorts"], no_product=True),
  sources=["CNBC, Dotcom bubble CEO: why I passed on buying Google (2015) - https://www.cnbc.com/2015/03/02/dotcom-bubble-ceo-why-i-passed-on-buying-google.html",
    "TechCrunch, When Google wanted to sell to Excite for under $1 million and they passed (2010) - https://techcrunch.com/2010/09/29/google-excite/",
    "Fortune, Excite passed up buying Google for $750,000 in 1999 - https://fortune.com/2010/09/29/excite-passed-up-buying-google-for-750000-in-1999/",
    "CNN Money, Excite@Home to file for Chapter 11 (Sept 28, 2001) - https://money.cnn.com/2001/09/28/deals/excite/index.htm"],
  scenes=[
    S("He could've bought Google for seven hundred fifty thousand dollars.", "burst", [P("ceo", [760, 960], "run", then="shock", size=1.3)], [W("GOOGLE|$750,000", 0, size=180)], cap="He could've bought Google for $750,000."),
    S("All of it. And he said no.", "burstred", [P("ceo", 960, "shrug", size=1.3)], [ST("NO", .45, 260)]),
    S("It's 1999. Two Stanford students have built a search engine.", "garage", [P("man", 850, "type"), P("son2", 1110, "point", flip=True)], [A("oldpc", 960, 720, 60)]),
    S("It's really good. Hardly anybody's heard of it yet.", "garage", [P("son2", 960, "shrug", size=1.3)], [A("search", 960, 560, 110, back=True)]),
    S("So they try to sell it.", "office", [P("man", [720, 850], "idle", then="give", item="drive"), P("ceo", 1120, "think", flip=True)], []),
    S("They go to Excite, one of the hottest websites around.", "wallst", [P("ceo", 960, "cheer", face="smug", size=1.3)], []),
    S("The price? A million bucks.", "office", [P("man", 960, "talk", face="happy", size=1.3)], [W("$1 MILLION", .4, Y, size=210)], cap="The price? $1 million."),
    S("Excite's boss says no.", "office", [P("ceo", 960, "shrug", size=1.3)], [ST("NO", .4, 220)]),
    S("Okay. How about seven hundred fifty thousand?", "office", [P("son2", 960, "give", item="paper", face="worried", size=1.3)], [W("$750,000", .3, Y, size=230)], cap="Okay. How about $750,000?"),
    S("Still no.", "burstred", [P("ceo", 960, "facepalm", size=1.3)], [ST("STILL NO", .1, 200)], pause=.25),
    S("Here's his side. Google wanted Excite to rip out its own search, and use theirs.", "office", [P("ceo", 960, "talk", face="worried", size=1.3)], []),
    S("He figured that'd wreck his company.", "office", [P("ceo", 850, "sad"), P("girl", 1120, "sad", flip=True)], [A("trash", 985, 830, 40)]),
    S("Two years later, his company went bankrupt anyway.", "dump", [P("ceo", 960, "sad", size=1.3)], [ST("BANKRUPT", .5, 180)], cap="2 years later, his company went bankrupt anyway."),
    S("And Google? Worth trillions.", "burstdark", [P("buck", 960, "shock", size=1.3)], [dict(k="rain"), W("TRILLIONS", .4, Y, size=250)]),
    S("He's not even the worst one. That story's on the channel.", "living", [P("buck", 960, "point", face="smug", size=1.3)], [], pause=.0),
  ])

coke = dict(meta=dict(title="Coke Changed Its Recipe. It Lasted 79 Days.", post="2027-01-06",
    description="On April 23, 1985, Coca-Cola changed its formula for the first time in 99 years. Nearly 200,000 people had liked it in taste tests. Then it went on sale. The old Coke was back on July 11." + DISC,
    tags=["new coke", "coca cola", "new coke 1985", "business fails", "marketing fail", "true story", "shorts"], no_product=True),
  sources=["The Coca-Cola Company, New Coke: the most memorable marketing blunder ever? - https://www.coca-colacompany.com/about-us/history/new-coke-the-most-memorable-marketing-blunder-ever",
    "ABC7 News, Beverage backlash: history of New Coke (launch April 23, 1985; return July 11, 1985) - https://abc7news.com/post/new-coke-ii-coca-cola-classic-history-of/5266029/"],
  scenes=[
    S("Coke changed its recipe. And people lost it.", "burstred", [P("buck", [1160, 960], "run", then="shock", size=1.3)], [A("newcan", 1150, 560, 75), W("NEW COKE", 0, size=230)]),
    S("Calls. Protests. Panic buying. Over a soda.", "bankfront", [], [dict(k="crowd", act="angry", y=640), W("BRING IT|BACK!", 0, Y, size=200)]),
    S("It's 1985. Coke's been losing ground to Pepsi for years.", "board", [P("ceo", 960, "sad")], [dict(k="chart", kind="crash", box=[700, -330, 520, 330], at=0)]),
    S("So they cook up a new formula, and they test it.", "office", [P("man", 960, "hold", item="newcan", size=1.3)], []),
    S("On almost two hundred thousand people.", "grocery", [P("girl", 850, "hold", item="newcan", face="happy"), P("buck", 1120, "cheer", flip=True)], [W("200,000 PEOPLE", 0, size=180)], cap="On almost 200,000 people."),
    S("And they like it better!", "burst", [P("ceo", 960, "cheer", face="happy", size=1.3)], []),
    S("Easy call, right? In April, new Coke's in. Old Coke's gone.", "grocery", [P("ceo", 960, "point", face="smug", size=1.3)], [A("newcan", 1160, 600, 60)]),
    S("First change in ninety nine years.", "burstblue", [], [A("newcan", 960, 600, 180), W("99 YEARS", 0, size=240)], ZOOM, cap="First change in 99 years."),
    S("The phones blow up.", "office", [P("girl", 850, "phone", face="shock"), P("man", 1120, "phone", flip=True, face="shock")], []),
    S("People start hoarding the old stuff.", "garage", [P("buck", 960, "shrug", face="worried", size=1.3)], [A("crate", 960, 700, 105, back=True)]),
    S("One guy in Texas buys a thousand dollars' worth.", "garage", [P("farmer", 960, "cheer", face="happy", size=1.3)], [A("crate", 960, 700, 105, back=True), W("$1,000", .4, GRN, size=250)], cap="One guy in Texas buys $1,000 worth."),
    S("See, the test asked if it tasted good.", "office", [P("ceo", 960, "think", size=1.3)], []),
    S("It didn't show how people felt about losing the old one.", "living", [P("buck", 960, "hold", item="cola", face="sad", size=1.3)], []),
    S("Seventy nine days in, Coke gives up.", "board", [P("ceo", 960, "facepalm", size=1.3)], [W("79 DAYS", 0, RED, size=250)], cap="79 days in, Coke gives up."),
    S("The old recipe comes back. It makes the front page everywhere.", "grocery", [P("buck", 850, "cheer"), P("girl", 1120, "cheer", flip=True)], []),
    S("Two hundred thousand people said yes. They just never asked the right question.", "burstred", [P("buck", 960, "shrug", size=1.3)], [A("newcan", 1160, 560, 60)], cap="200,000 people said yes. They just never asked the right question.", pause=.0),
  ])

if __name__ == "__main__":
    for name, d in (("2027-01-04-yahoo-said-no", yahoo), ("2027-01-05-google-for-750k", google), ("2027-01-06-new-coke-79-days", coke)):
        d["style"], d["captions"] = {"look": "toon"}, False
        (HERE / (name + ".json")).write_text(json.dumps(d, indent=1, ensure_ascii=False))
        print(name, len(d["scenes"]), "shots", sum(len(s["say"].split()) for s in d["scenes"]), "words")
