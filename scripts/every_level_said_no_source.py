"""Python source of every-level-said-no.json (Tue Jan 5, 2027 ladder). Same helpers as every_level_jackpot_source.py,
plus "shot" presets (wide / medium / close / push) from ANIMATION UPGRADE step 3."""
import json
S=[]
HUD=None
def sh(say,set_,cast=(),fx=(),cam=None,night=False,pause=.12,hud=True,shot=None):
    t={"set":set_,"cast":list(cast),"fx":list(fx)}
    if cam:t["cam"]=cam
    elif shot:t["shot"]=shot
    if night:t["night"]=True
    if hud and HUD:t["hud"]=list(HUD)
    S.append({"type":"text","text":"","say":say,"pause":pause,"toon":t})
def P(who,x,act="idle",**k): return dict(who=who,x=x,act=act,**k)
B=lambda x,act="idle",**k:P("buck",x,act,**k)
def F(k,at=0,**a): return dict(k=k,at=at,**a)
def bub(t,x,y,at=0,**a): return F("bubble",at,t=t,x=x,y=y,**a)
def W(t,at=.3,**a): return F("words",at,t=t,**a)
def prop(art,at=.15,x=1380,y=420,size=90): return F("prop",at,art=art,x=x,y=y,size=size)
def level(n,name,amt,bg,say):
    global HUD
    HUD=None
    sh(say,bg,[],[F("level",n=n,t=name)],[960,540,1,960,540,1.05],pause=.25)
    HUD=[f"LEVEL {n}",amt]
WIDE=[960,600,1.05,960,600,1.15]

# ---- COLD OPEN
sh("Yahoo said no to forty four point six billion dollars.","burstred",[P("ceo",700,"shrug",face="smug")],
   [W("$44,600,000,000",0,y=200,size=150,col="#FFD84D"),F("stamp",.45,t="NO",x=1350,y=560,size=200)],[960,560,1,960,540,1.1])
sh("Eight years later, it sold its main business for under five billion.","burstdark",[P("ceo",960,"facepalm")],
   [W("UNDER $5 BILLION",.3,y=190,col="#FFD84D")],shot="push")
sh("And back in nineteen ninety nine, another company could've bought all of Google for under a million dollars. It passed.","office",
   [P("boss",700,"think")],[prop("search",.1),W("UNDER $1 MILLION",.5,y=940,col="#FFD84D")],WIDE)
sh("These are six levels of turning down a fortune. Every one of them really happened.","burst",[B(960,"point")],
   [W("6 LEVELS. ALL REAL.",.25,y=170)],[960,560,1,960,560,1.1])
sh("This is Buck. Buck gets offered a fortune on every level. And Buck keeps saying no.","burst",[B(960,"wave",face="happy")],
   [F("tag",.1,x=960,y=948,t="BUCK",size=46),bub("No thanks.",1300,330,.55)],shot="medium")
sh("And here's the part nobody tells you. Almost every one of these no's made sense on the day it was said.","burstblue",[B(960,"think")],
   [W("IT MADE SENSE",.4,y=190,col="#FFD84D")],shot="close",pause=.3)

# ---- 1 APPLE
level(1,"THE PARTNER","$800","burst","Level one. The partner.")
sh("Nineteen seventy six. Two young guys are starting a computer company in California.","garage",
   [P("son",620,"type"),P("son2",980,"talk",flip=True)],[F("date",.05,top="1976",t="CA",x=330,y=330),prop("oldpc",.2,x=1400,y=520)],WIDE)
sh("They bring in a third partner. He's forty one, the grown up in the room.","garage",[P("man",[300,820],"walk",then="wave")],
   [F("tag",.5,x=1300,y=360,t="AGE 41")],[880,600,1.05,860,600,1.15])
sh("You know the two young guys. Steve Jobs and Steve Wozniak. The third man is Ronald Wayne.","garage",[P("son",520,"type"),P("son2",880,"talk",flip=True),P("man",1300,"wave",flip=True)],
   [F("tag",.2,x=520,y=330,t="JOBS"),F("tag",.4,x=880,y=330,t="WOZNIAK"),F("tag",.6,x=1300,y=330,t="WAYNE")],WIDE)
sh("He draws their very first logo and writes up the partnership papers.","office",[P("man",760,"type")],
   [F("desk",0,x=760,w=520),F("doc",.3,x=1380,y=460,w=520,title="PARTNERSHIP",rows=["Partner 1: 45%","Partner 2: 45%","Partner 3: 10%"])],shot="medium")
sh("For that, he gets ten percent of the company. That company is Apple.","burstred",[P("man",820,"cheer",face="happy")],
   [W("10% OF APPLE",.35,y=190,size=180,col="#FFD84D")],shot="push")
sh("But there's a catch. If the company runs up debts, every partner can be on the hook.","bankin",[P("man",760,"shock")],
   [F("stamp",.45,t="DEBTS",x=1330,y=480,size=150)],WIDE)
sh("And he's the one who has a house and savings to lose.","living",[P("man",760,"sad")],
   [bub("That's everything I own.",1250,300,.4,w=420)],shot="medium")
sh("So twelve days in, he walks away. His ten percent goes back for eight hundred dollars.","burstblue",[P("man",820,"give")],
   [F("count",0,to=800,label="for 10% of Apple"),F("fly",.3,path=[880,560,1500,420])],[960,560,1,960,550,1.06])
sh("A little later he signs away any other claim for fifteen hundred more.","office",[P("man",760,"hold",item="paper")],
   [F("count",.1,to=1500,label="to sign away any claim")],[960,560,1,960,550,1.06])
sh("Ten percent of Apple today would be worth hundreds of billions of dollars.","burstred",[],
   [W("HUNDREDS OF BILLIONS",.25,y=540,size=170,col="#FFD84D")],[960,540,1,960,540,1.06])
sh("And he says he doesn't regret it. With what he knew that day, getting out looked like the safe move.","living",[P("man",820,"shrug")],
   [W("THE SAFE MOVE",.4,y=190)],shot="close",pause=.3)
sh("He was protecting his house. Hard to call that dumb.","burst",[B(960,"shrug")],[],WIDE,pause=.3)

sh("Buck's version? A buddy asks him to go halves on a food truck. Buck says no, because he's got rent due.","living",[B(700,"phone",face="worried")],
   [bub("Halves on a food truck?",1150,320,.3,w=420)],WIDE)
sh("Most of the time, that's the right call. Most food trucks aren't Apple. That's what makes this so hard.","burstblue",[B(960,"shrug")],
   [W("MOST AREN'T APPLE",.4,y=190,col="#FFD84D")],WIDE,pause=.3)
sh("Now let's go bigger.","burst",[B(960,"point")],[],shot="medium",pause=.3)
# ---- 2 GOOGLE
level(2,"THE SEARCH ENGINE","$750,000","burstblue","Level two. The search engine.")
sh("Nineteen ninety nine. The internet is booming, and one of the hottest websites around is called Excite.","office",
   [P("boss",760,"cheer",face="smug")],[F("date",.05,top="1999",t="WEB",x=330,y=330),prop("search",.25)],WIDE)
sh("Two grad students have built a better way to search. They call it Google.","garage",[P("son",620,"type"),P("son2",980,"point",flip=True)],
   [prop("oldpc",.1,x=1400,y=520),W("GOOGLE",.5,y=190,col="#FFD84D")],shot="medium")
sh("Their names are Larry Page and Sergey Brin. They're students at Stanford, running it out of a tiny office.","garage",[P("son",620,"type"),P("son2",980,"talk",flip=True)],
   [F("tag",.2,x=620,y=330,t="PAGE"),F("tag",.45,x=980,y=330,t="BRIN")],shot="medium")
sh("And they want to sell it. They offer the whole thing to Excite.","office",[P("son",1300,"talk",flip=True),P("boss",620,"think")],
   [F("desk",0,x=620,w=480),bub("Want to buy us?",1300,280,.35)],WIDE)
sh("The price got talked down to about seven hundred fifty thousand dollars.","burstblue",[],
   [F("count",0,to=750000,label="for all of Google, 1999")],[960,540,1,960,540,1.05])
sh("Excite's boss said no.","burstred",[P("boss",960,"shrug")],[F("stamp",.3,t="NO",x=1380,y=480,size=200)],shot="close")
sh("Here's his side. Google's founders said Excite would have to rip out its own search and put in theirs.","office",[P("boss",760,"shock")],
   [F("doc",.25,x=1380,y=460,w=540,title="THE DEAL",rows=["Rip out Excite search","Put in Google"])],shot="medium")
sh("His team had built that search. He later said, I chose culture over opportunity.","office",[P("boss",760,"talk")],
   [bub("I chose culture over opportunity.",1250,300,.35,w=480)],shot="wide")
sh("Excite went bankrupt a couple of years later. Google is now worth trillions.","burstdark",[P("boss",820,"sad")],
   [W("TRILLIONS",.45,y=190,size=200,col="#FFD84D")],WIDE)
sh("Picture having that on your resume. The guy who could've owned Google for seven hundred fifty thousand dollars.","burstdark",[B(960,"facepalm")],
   [W("LESS THAN A HOUSE",.4,y=190)],shot="close")
sh("Seven hundred fifty grand. A lot of people pay that for a house today.","living",[B(760,"facepalm")],
   [F("count",.1,to=750000,label="all of Google")],[960,560,1,960,550,1.06],pause=.3)
sh("But in nineteen ninety nine, search looked like a side feature, not the whole business. Next, candy.","burst",[B(960,"think")],[],WIDE,pause=.3)

# ---- 3 CANDY
level(3,"THE CANDY","$1,000,000","burstred","Level three. The candy.")
sh("Nineteen eighty two. A movie studio is making a film about a kid who finds a lost alien.","office",[P("ceo",760,"talk")],
   [F("date",.05,top="1982",t="FILM",x=330,y=330),F("tv",.2,x=1380,y=620,t="1982")],WIDE)
sh("In one scene, the kid leaves a trail of candy to lead the alien home. They want M and M's.","living",[B([300,900],"walk",then="give")],
   [prop("candy",.2,x=1350,y=700,size=70)],[880,600,1.05,860,600,1.15])
sh("The company that makes M and M's says no.","burstred",[P("ceo",960,"shrug")],
   [F("stamp",.3,t="NO",x=1380,y=480,size=200)],shot="close")
sh("So the studio goes to Hershey, and its Reese's Pieces get the part.","shop",[P("her",760,"hold",item="candy",face="happy")],
   [W("REESE'S PIECES",.4,y=190,col="#FFD84D")],shot="medium")
sh("Reese's Pieces weren't new. They'd been around since nineteen seventy eight. Hardly anybody talked about them.","grocery",[P("man",760,"shrug")],
   [prop("candy",.2,x=1380,y=420)],WIDE)
sh("Hershey agreed to put about a million dollars of advertising behind the movie.","burstblue",[],
   [F("count",0,to=1000000,label="of ads for the movie")],[960,540,1,960,540,1.05])
sh("Then the movie comes out. And it's the biggest movie of the year.","burstblue",[P("man",600,"cheer",face="happy"),P("her",1000,"cheer",face="happy"),P("son",1400,"cheer",face="happy")],
   [F("crowd",0)],WIDE)
sh("Within weeks, Reese's Pieces sales jumped about sixty five percent.","burstred",[],
   [W("+65%",.25,y=540,size=260,col="#FFD84D")],[960,540,1,960,540,1.06])
sh("A candy most people had barely noticed was suddenly everywhere.","grocery",[P("her",760,"hold",item="candy",face="happy")],
   [prop("candy",.2,x=1380,y=420)],shot="medium",pause=.3)
sh("All from one candy trail in one movie. And M and M's watched it happen.","burstred",[P("ceo",960,"sad")],
   [W("ONE CANDY TRAIL",.4,y=190,col="#FFD84D")],shot="push",pause=.3)
sh("Why say no? Nobody knew this was going to be a hit. It was a strange little movie about an alien.","burstdark",[B(960,"shrug")],
   [W("NOBODY KNEW",.4,y=190)],WIDE,pause=.3)

# ---- 4 NETFLIX
level(4,"THE DVD COMPANY","$50,000,000","burstblue","Level four. The DVD company.")
sh("Two thousand. Friday night means a trip to the video store, and the biggest name is Blockbuster.","videostore",
   [P("her",620,"hold",item="tape"),B(1100,"idle",flip=True)],[F("date",.05,top="2000",t="TX",x=330,y=330)],WIDE)
sh("Netflix is a tiny company mailing DVDs in envelopes. And it's losing money.","shop",[P("son",760,"hold",item="parcel")],
   [W("LOSING MONEY",.45,y=190)],shot="medium")
sh("Its founders are Reed Hastings and Marc Randolph. Blockbuster has thousands of stores.","videostore",[P("son",620,"talk"),P("man",950,"idle",flip=True)],
   [F("tag",.3,x=1400,y=360,t="THOUSANDS OF STORES")],WIDE)
sh("Its founders fly to Dallas to pitch Blockbuster's boss.","office",[P("son",[300,1200],"walk",then="talk",flip=True),P("ceo",620,"idle")],
   [F("desk",0,x=620,w=480)],WIDE)
sh("Their price for the whole company? Fifty million dollars.","burstblue",[],
   [F("count",0,to=50000000,label="for all of Netflix")],[960,540,1,960,540,1.05])
sh("One founder later wrote that the Blockbuster boss was trying not to laugh.","office",[P("ceo",760,"cheer",face="smug")],
   [bub("Ha. No.",1150,330,.4)],shot="medium")
sh("They flew home with nothing.","prairie",[P("son",[500,1300],"walk",face="sad")],[F("plane",.2)],WIDE,True)
sh("Then Netflix moved to streaming, and people stopped driving to the video store.","living",[B(820,"sit",face="happy")],
   [F("tv",.15,x=1380,y=620,t="DVD")],shot="medium")
sh("In twenty ten, Blockbuster filed for bankruptcy. Netflix is now worth hundreds of billions.","court",[P("ceo",820,"sad")],
   [F("stamp",.4,t="BANKRUPT",x=1330,y=460,size=140)],WIDE)
sh("Out of thousands of Blockbuster stores, one is left. In Bend, Oregon.","videostore",[B(960,"wave")],
   [F("tag",.3,x=960,y=360,t="1 STORE LEFT")],shot="medium",pause=.3)
sh("Buck still has a Blockbuster card somewhere. It's worth exactly nothing.","living",[B(820,"hold",item="cards")],
   [F("tag",.35,x=1350,y=380,t="LATE FEES: $0")],shot="medium")
sh("Fair to Blockbuster, though. Fifty million for a company that was losing money sounded like a lot.","burstdark",[B(960,"shrug")],
   [W("SOUNDED LIKE A LOT",.4,y=190)],WIDE,pause=.3)

# ---- 5 TOYS
level(5,"THE TOYS","$4,000,000,000","burstred","Level five. The toys.")
sh("Now flip it around. This time the studio is the one saying no, and it doesn't even know it.","burst",[B(960,"think")],[],WIDE)
sh("Because sometimes the person saying no doesn't even know there's a fortune on the table.","burstblue",[B(960,"think")],[],shot="medium")
sh("The mid nineteen seventies. A young director wants to make a big space movie.","office",[P("man",760,"talk",face="happy")],
   [F("date",.05,top="1970s",t="FILM",x=330,y=330),prop("toybox",.25)],WIDE)
sh("The studio has doubts. Space movies weren't a sure thing.","office",[P("ceo",760,"think")],
   [F("desk",0,x=760,w=520),bub("Space? Really?",1280,300,.35)],shot="medium")
sh("The studio is Twentieth Century Fox.","office",[P("ceo",760,"idle")],
   [F("tag",.2,x=1350,y=380,t="20TH CENTURY FOX")],WIDE)
sh("So he makes them a deal. He'll take about half a million dollars less in pay.","bankin",[P("man",760,"give")],
   [F("count",.1,to=500000,label="less in his director's pay")],[960,560,1,960,550,1.06])
sh("In return, he keeps the rights to the toys and merchandise, and the sequels.","burstblue",[P("man",520,"hold",item="toybox",face="smug")],
   [F("list",.25,x=1380,y=420,title="HE KEEPS",rows=["Toys","Merchandise","Sequels"])],[960,600,1.05,960,600,1.15])
sh("The studio says yes. Movie toys hardly ever made real money back then.","office",[P("ceo",760,"shrug")],
   [F("stamp",.4,t="DEAL",x=1330,y=480,size=150)],shot="close")
sh("The movie was Star Wars.","burstred",[],[W("STAR WARS",.15,y=540,size=230,col="#FFD84D")],[960,540,1,960,540,1.08])
sh("The toys sold like crazy, for years and years, and the money went to his company.","shop",[P("son",620,"cheer",item="toybox",face="happy"),P("girl",1100,"cheer",face="happy")],
   [prop("toybox",.1,x=1500,y=420,size=80)],WIDE)
sh("In twenty twelve, Disney bought his company for about four billion dollars.","burstblue",[],
   [F("count",0,to=4000000000,label="Disney buys Lucasfilm, 2012")],[960,540,1,960,540,1.05])
sh("The studio saved half a million dollars on his paycheck. That's the whole deal.","burstdark",[P("ceo",960,"facepalm")],
   [W("THAT'S THE WHOLE DEAL",.4,y=190,col="#FFD84D")],shot="push",pause=.3)
sh("Nobody had sold toys like that before. The studio wasn't dumb. It just couldn't see it coming.","burst",[B(960,"shrug")],[],WIDE,pause=.3)

# ---- 6 YAHOO
level(6,"THE GIANT","$44,600,000,000","burstblue","Level six. The giant.")
sh("Two thousand eight. Yahoo is one of the biggest names on the internet.","wallst",[P("ceo",760,"cheer",face="smug")],
   [F("date",.05,top="FEB 2008",t="1",x=330,y=330)],WIDE)
sh("Microsoft makes an offer to buy the whole company. Forty four point six billion dollars.","burstred",[],
   [W("$44.6 BILLION",.25,y=540,size=200,col="#FFD84D")],[960,540,1,960,540,1.06])
sh("That's more than sixty percent above what Yahoo's stock was worth the day before.","burstblue",[],
   [W("+62% OVER THE STOCK PRICE",.25,y=540,size=130,col="#FFD84D")],[960,540,1,960,540,1.06])
sh("Ten days later, Yahoo's board says no. They say the offer is too low.","board",[P("ceo",760,"talk"),P("boss",1250,"shrug",flip=True)],
   [F("stamp",.45,t="TOO LOW",x=1000,y=170,size=120)],WIDE)
sh("Too low. Forty four billion dollars was too low.","burstdark",[B(960,"shock")],
   [W("TOO LOW?",.3,y=190,size=200,col="#FFD84D")],shot="close")
sh("Microsoft kept pushing for a few months. Then in May it walked away.","office",[P("boss",[600,1500],"walk")],
   [F("stamp",.5,t="WALKED AWAY",x=960,y=300,size=120)],WIDE)
sh("Then Google kept winning search, and people spent their time on Facebook and their phones.","living",[B(760,"phone")],
   [F("chart",.2,kind="crash",title="YAHOO",box=[1040,200,780,440])],shot="medium")
sh("In twenty sixteen, Verizon agreed to buy Yahoo's main business for four point eight three billion.","bankin",[P("ceo",760,"sad")],
   [F("doc",.2,x=1380,y=460,w=540,title="VERIZON DEAL",rows=["Yahoo's main business","$4.83 billion"])],WIDE)
sh("Then the price got cut, to about four point four eight billion.","burstred",[],
   [F("count",0,to=4480000000,label="final price")],[960,540,1,960,540,1.05])
sh("That's about a tenth of what Microsoft offered.","burstblue",[],
   [F("doc",0,x=960,y=540,w=900,s=1.4,title="SAME COMPANY, 8 YEARS APART",rows=["2008 offer: $44.6 billion","2016 sale: $4.48 billion"])],[960,540,1,960,540,1.04])
sh("To be fair, Yahoo still owned a big stake in a Chinese company called Alibaba, and that wasn't part of the sale.","office",[P("ceo",760,"think")],
   [F("tag",.3,x=1120,y=420,t="NOT IN THE SALE")],shot="medium")
sh("But its main business, the one Microsoft wanted, sold for a fraction.","burstdark",[P("ceo",960,"facepalm")],
   [W("A FRACTION",.4,y=190,col="#FFD84D")],shot="push",pause=.3)
sh("In twenty oh eight, the board thought Yahoo was worth more. A lot of people agreed with them.","burst",[B(960,"shrug")],[],WIDE,pause=.3)

# ---- END
HUD=None
sh("So let's line them up. Eight hundred dollars for ten percent of Apple.","burst",[B(560,"talk")],
   [F("list",.1,x=1300,y=420,title="THE LADDER",rows=["1. Apple: $800"])],WIDE)
sh("Google for seven hundred fifty thousand. The movie candy for a million in ads.","burst",[B(560,"talk")],
   [F("list",0,x=1300,y=420,title="THE LADDER",rows=["1. Apple: $800","2. Google: $750K","3. Candy: $1M"])],WIDE)
sh("Netflix for fifty million, the toys for half a million in pay, and Yahoo at forty four point six billion.","burst",[B(560,"talk")],
   [F("list",0,x=1300,y=420,title="THE LADDER",rows=["3. Candy: $1M","4. Netflix: $50M","5. The toys","6. Yahoo: $44.6B"])],WIDE)
sh("Here's what they have in common. Every no had a real reason behind it.","burstblue",[B(480,"point")],
   [F("list",.2,x=1380,y=420,title="THE REASONS",rows=["Protect the house","Protect the team","Too strange","Too pricey","Toys don't sell","Too low"])],[960,600,1.05,960,600,1.1])
sh("Protect your house. Protect your team. The price is too high. The offer is too low.","living",[B(820,"think")],[],shot="medium")
sh("Those are the same reasons any of us would give.","burstdark",[B(960,"shrug")],
   [W("ANY OF US",.4,y=190,col="#FFD84D")],shot="close")
sh("Think about your own life. The job you didn't take. The house you didn't buy. The stock somebody told you about.","living",[B(480,"think")],
   [F("list",.2,x=1380,y=420,title="YOUR NO'S",rows=["The job","The house","The stock tip"])],WIDE)
sh("Most of those no's were probably right. A few weren't. You just can't tell which ones on the day.","burstdark",[B(960,"shrug")],
   [W("YOU CAN'T TELL",.4,y=190,col="#FFD84D")],shot="close")
sh("What they couldn't see was the future. And you only find out which no was the big one years later.","burst",[B(960,"talk")],
   [W("YEARS LATER",.4,y=190)],WIDE,pause=.3)
sh("Which one would you have said yes to? Tell me in the comments. I read them.","burst",[B(960,"point",face="happy")],
   [W("WHICH ONE?",.3,y=190)],WIDE)
sh("Buck's still saying no to everything. If you want another one, the two tech giants that paid fake bills are right here.","burst",[B(960,"wave",face="happy")],
   [W("WATCH NEXT",.3,y=180)],[960,600,1.1,960,600,1.2],pause=1.2)

src=[
"Microsoft, Microsoft proposes acquisition of Yahoo! for $31 per share (62% premium, Feb 1, 2008) - https://news.microsoft.com/source/2008/02/01/microsoft-proposes-acquisition-of-yahoo-for-31-per-share",
"ITPro, Timeline: how Microsoft and Yahoo nearly got together ($44.6 billion offer Feb 1, 2008; rejected Feb 11) - https://www.itpro.com/194529/timeline-how-microsoft-and-yahoo-nearly-got-together",
"Computerworld, Yahoo rejects Microsoft offer, says it undervalues company (Feb 2008) - https://www.computerworld.com/article/1583320/yahoo-rejects-microsoft-offer-says-it-undervalues-company.html",
"Axios, What Verizon paid for AOL and Yahoo ($4.83B announced, cut to $4.48B) - https://www.axios.com/2021/05/04/verizon-aol-yahoo-valuations",
"TechCrunch, Verizon to buy Yahoo's core business for $4.83 billion (2016) - https://techcrunch.com/2016/07/25/verizon-to-buy-yahoos-core-business-for-4-83-billion/",
"CNBC, Dot-com bubble CEO: why I passed on buying Google (George Bell, 1999, 'I chose culture over opportunity') - https://www.cnbc.com/2015/03/02/dotcom-bubble-ceo-why-i-passed-on-buying-google.html",
"TechCrunch, When Google wanted to sell to Excite for under $1 million and they passed (2010) - https://techcrunch.com/2010/09/29/google-excite/",
"Fortune, Excite passed up buying Google for $750,000 in 1999 - https://fortune.com/2010/09/29/excite-passed-up-buying-google-for-750000-in-1999/",
"Fortune, Apple cofounder Ronald Wayne sold his 10% stake for $800 in 1976 - https://fortune.com/2025/12/12/apple-cofounder-ronald-wayne-sold-10-percent-stake-early-today-worth-400-billion-steve-jobs-steve-wozniak/",
"Wikipedia, Ronald Wayne (first logo, partnership agreement, sold after 12 days, later $1,500) - https://en.wikipedia.org/wiki/Ronald_Wayne",
"Yahoo Finance, Apple cofounder says he doesn't regret selling his stake for $800 - https://finance.yahoo.com/markets/stocks/articles/apple-co-founder-says-doesn-165500440.html",
"TIME, Dividends: How Sweet It Is (1982, Reese's Pieces sales up 65%) - https://content.time.com/time/subscriber/article/0,33009,922960,00.html",
"Snopes, Say No to E.T.? (Mars declined, Hershey's $1 million promotion) - https://www.snopes.com/fact-check/say-no-to-et/",
"Fortune, Netflix cofounder Marc Randolph recalls Blockbuster rejecting the chance to buy it ($50 million, 2000) - https://fortune.com/2023/04/14/netflix-cofounder-marc-randolph-recalls-blockbuster-rejecting-chance-to-buy-it/",
"Newsweek fact check, did Blockbuster turn down a chance to buy Netflix for $50 million - https://newsweek.com/fact-check-did-blockbuster-turn-downchance-buy-netflix-50-million-1575557",
"Yahoo Finance, Blockbuster refused to buy Netflix and went broke a decade later (bankruptcy 2010, one store left in Bend) - https://au.finance.yahoo.com/news/blockbuster-refused-buy-netflix-went-broke-decade-later-001954645.html",
"Slashfilm, The Star Wars business decision that quietly changed Hollywood ($500,000 less pay for merchandising rights; Disney $4B, 2012) - https://www.slashfilm.com/2181632/star-wars-business-decision-toy-rights-changed-hollywood/",
"Business Insider, How Star Wars made George Lucas worth billions (merchandise and sequel rights) - https://businessinsider.in/entertainment/how-star-wars-made-george-lucas-worth-billions/slidelist/50046505.cms",
]
desc="""Yahoo said no to $44.6 billion. Excite passed on buying Google for under a million. These are six levels of turning down a fortune, from $800 for 10% of Apple to Microsoft's offer for Yahoo, all real, and the honest reason each no made sense that day.

Buck says no on every level.

CHAPTERS
@@CH@@

Sources are listed below. General information, not financial or investment advice."""
th={"set":"burstred","cam":[960,540,1.0,960,540,1.0],
 "cast":[P("buck",420,"shrug",size=2.0,y=1370,face="smug")],
 "fx":[F("words",0,t="HE SAID NO",x=1180,y=200,size=240,rot=-.03,col="#FFD84D"),F("words",0,t="TO $44.6 BILLION",x=1180,y=900,size=190,rot=-.02)]}
m={"title":"Every Level of Turning Down a Fortune","thumb_text":"HE SAID NO","description":desc,"no_product":True,"thumb_toon":th,
"tags":["every level of","turning down a fortune","yahoo microsoft","excite google","blockbuster netflix","ronald wayne","reeses pieces","star wars merchandise","biggest business mistakes","true story","money mistakes"]}
next(x for x in S if x["say"].startswith("So let's line them up"))["chapter"]="What they had in common"
for x in S:
    t=x["toon"]
    if t["cast"] and any(f["k"]=="count" for f in t["fx"]):
        for f in t["fx"]:
            if f["k"]=="count": f.update(x=1250,y=380,size=150)
        for i,a in enumerate(t["cast"]):
            if not isinstance(a["x"],list): a["x"]=430+i*300
        t.pop("shot",None); t["cam"]=[960,560,1,960,550,1.06]
json.dump({"meta":m,"sources":src,"style":{"look":"toon"},"captions":False,"scenes":S},open("scripts/every-level-said-no.json","w"),indent=1,ensure_ascii=False)
w=sum(len(s["say"].split()) for s in S);print(len(S),"scenes",w,"words")
