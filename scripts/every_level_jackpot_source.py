"""Python source of every-level-scammed.json: short helpers make 117 shots quick to write. Copy for new videos."""
import json
S=[]
HUD=None
def sh(say,set_,cast=(),fx=(),cam=None,night=False,pause=.12,hud=True):
    t={"set":set_,"cast":list(cast),"fx":list(fx)}
    if cam:t["cam"]=cam
    if night:t["night"]=True
    if hud and HUD:t["hud"]=list(HUD)
    S.append({"type":"text","text":"","say":say,"pause":pause,"toon":t})
def P(who,x,act="idle",**k): return dict(who=who,x=x,act=act,**k)
B=lambda x,act="idle",**k:P("buck",x,act,**k)
def F(k,at=0,**a): return dict(k=k,at=at,**a)
def bub(t,x,y,at=0,**a): return F("bubble",at,t=t,x=x,y=y,**a)
def W(t,at=.3,**a): return F("words",at,t=t,**a)
def level(n,name,amt,bg,say):
    global HUD
    HUD=None
    sh(say,bg,[],[F("level",n=n,t=name)],[960,540,1,960,540,1.05],pause=.25)
    HUD=[f"LEVEL {n}",amt]

# ---- COLD OPEN
sh("A man won sixteen million dollars in the lottery. A year later he was a million dollars in debt.","burstred",
   [P("farmer",700,"cheer",face="happy",switch=[.55,"shock"])],[F("count",0,to=16200000,label="won in 1988"),W("THEN $1,000,000 IN DEBT",.6,y=960,col="#FFD84D")],[960,560,1,960,540,1.1])
sh("Another man won three hundred and fifteen million, and later said he wished he'd torn the ticket up.","burstdark",
   [P("ceo",960,"facepalm")],[F("prop",.1,art="ticket",x=1400,y=420,size=90),bub("I wish I'd torn it up.",1350,250,.5,w=440)],[960,600,1.1,960,600,1.25])
sh("Winning big sounds like the end of every money problem. For some people, it was the start of a bigger one.","living",
   [B(820,"think")],[F("prop",.2,art="cash",x=1300,y=400,size=90)],[960,600,1.1,960,600,1.2])
sh("These are six levels of winning money and losing it, and every one of them really happened.","burst",[B(960,"point")],
   [W("6 LEVELS. ALL REAL.",.25,y=170)],[960,560,1,960,560,1.1])
sh("This is Buck. Buck is going to win every time. That's the problem.","burst",[B(960,"wave",face="happy")],
   [F("tag",.1,x=960,y=948,t="BUCK",size=46),bub("Wait, how is that a problem?",1320,330,.55,w=440)],[960,600,1.1,960,600,1.3])
sh("Stick around to the end, because the most famous fact about lottery winners turns out to be made up.","burstblue",[B(960,"think")],
   [W("MADE UP?",.4,y=190,col="#FFD84D")],[960,600,1.05,960,600,1.2],pause=.3)

# ---- 1
level(1,"THE TICKET","$2","burst","Level one. The ticket.")
sh("It starts at the gas station. Two bucks for a Powerball ticket.","gasstation",[B([300,820],"walk",then="hold",item="ticket")],
   [F("tag",.4,x=1300,y=360,t="POWERBALL  $2")],[880,600,1.05,860,600,1.15])
sh("The odds of hitting the jackpot are one in about two hundred ninety two million.","burstblue",[],
   [F("count",0,to=292201338,pre="1 in ",label="the Powerball jackpot odds")],[960,540,1,960,540,1.05])
sh("You're more likely to be struck by lightning this year than to win it. Way more likely.","prairie",[B(760,"shock")],
   [W("WAY MORE LIKELY",.55,y=200,col="#FFD84D")],[900,600,1.1,880,600,1.3],True)
sh("But somebody does win. In November of twenty twenty two, one ticket in California hit a jackpot of two point oh four billion dollars.","burstred",[],
   [F("date",.05,top="NOV 2022",t="7",x=330,y=330),W("$2.04 BILLION",.35,y=560,size=200)],[960,540,1,960,540,1.06])
sh("So Buck buys a ticket every week. Because what if?","living",[B(820,"hold",item="ticket",face="happy")],
   [bub("What if?",1150,300,.4)],[900,600,1.15,880,600,1.3],pause=.3)

sh("Here's the thing about a two dollar habit. Two bucks a week is a hundred and four dollars a year.","living",[B(760,"hold",item="ticket")],
   [F("count",.2,to=104,label="a year, at $2 a week")],[960,600,1.1,960,600,1.2])
sh("Over twenty years that's about two thousand bucks, for a shot that's basically zero.","burstblue",[B(960,"shrug")],
   [W("BASICALLY ZERO",.45,y=190,col="#FFD84D")],[960,600,1.05,960,600,1.15])
sh("But fine. Let's say the impossible happens, and Buck starts winning.","burst",[B(960,"cheer",face="happy")],[],[960,600,1.05,960,600,1.2],pause=.3)
# ---- 2
level(2,"THE SMALL WIN","$150,000","burstblue","Level two. The small win.")
sh("Now Buck wins. Not a jackpot. Something like a hundred thousand dollars.","burst",[B(960,"cheer",face="happy")],
   [F("count",0,to=100000,label="Buck's win")],[960,580,1,960,580,1.15])
sh("That's life changing money, right? Pay off the car, clear the cards, done.","living",[B(760,"talk",face="happy")],
   [F("list",.25,x=1380,y=420,title="THE PLAN",rows=["Pay off the car","Clear the cards","Done"])],[960,600,1.1,960,600,1.2])
sh("Economists looked at Florida lottery winners to see how that works out in real life.","office",[P("ceo",760,"type")],
   [F("desk",0,x=760,w=520),F("doc",.35,x=1380,y=460,w=520,title="FLORIDA LOTTERY STUDY",rows=["Winners, 1993 to 2002","Bankruptcy records"])],[960,600,1.05,960,600,1.15])
sh("They compared people who won fifty to a hundred fifty thousand dollars with people who won less than ten thousand.","burstblue",[],
   [F("doc",0,x=960,y=540,w=900,s=1.4,title="TWO GROUPS OF WINNERS",rows=["Big: $50,000 to $150,000","Small: under $10,000"])],[960,540,1,960,540,1.05])
sh("Three to five years later, both groups were going bankrupt at about the same rate.","burstred",[B(960,"shock")],
   [W("ABOUT THE SAME RATE",.4,y=190,col="#FFD84D")],[960,600,1.1,960,600,1.3])
sh("Read that again. Winning a hundred thousand dollars didn't make people much safer than winning a few thousand.","burstdark",[B(960,"think")],
   [W("READ THAT AGAIN",.35,y=190,col="#FFD84D")],[960,600,1.05,960,600,1.2])
sh("The bigger win mostly pushed the bankruptcy back a few years. It didn't stop it.","court",[B(760,"sad")],
   [F("stamp",.45,t="DELAYED",x=1330,y=480,size=150)],[960,600,1.1,960,600,1.2],pause=.3)

sh("Why? Part of it is that a win you didn't plan for usually gets spent like it's never going to end.","living",[B(820,"think")],
   [bub("It'll last forever.",1250,300,.4)],[960,600,1.1,960,600,1.2])
sh("And part of it is that the problems that were there before the money are still there after.","burstdark",[B(960,"sad")],
   [W("SAME PROBLEMS",.4,y=190)],[960,600,1.05,960,600,1.15])
sh("Now let's go bigger. A lot bigger.","burst",[B(960,"point")],[],[960,600,1.05,960,600,1.2],pause=.3)
# ---- 3
level(3,"TWO JACKPOTS","$5,400,000","burstred","Level three. Two jackpots.")
sh("In nineteen eighty five, a woman in New Jersey named Evelyn Adams won the state lottery. Almost four million dollars.","living",
   [P("her",760,"cheer",face="happy")],[F("date",.05,top="1985",t="NJ",x=330,y=330),F("count",.2,to=3900000,label="first jackpot")],[960,600,1.05,940,600,1.15])
sh("Then, the very next year, she won it again.","burst",[P("her",960,"shock")],
   [W("AGAIN.",.35,y=190,size=200,col="#FFD84D")],[960,600,1.1,960,600,1.35])
sh("People who did the math said the odds of that were about one in seventeen trillion.","burstblue",[],
   [W("1 IN 17 TRILLION",.3,y=540,size=180,col="#FFD84D")],[960,540,1,960,540,1.06])
sh("Two jackpots. About five point four million dollars in all.","burstblue",[],
   [F("count",0,to=5400000,label="two New Jersey jackpots, 1985 and 1986")],[960,540,1,960,540,1.05])
sh("She later said people kept asking her for money, and that she had a hard time saying no.","living",
   [P("her",700,"phone",face="worried"),P("man",1250,"give",flip=True),P("son2",1550,"wave",flip=True)],[bub("Can you help me out?",1300,280,.4,w=420)],[960,600,1.05,960,600,1.15])
sh("And a lot of it went across the slot machine floor in Atlantic City.","hotel",[P("her",760,"hold",item="cash")],
   [F("fly",.2,path=[800,600,1500,420])],[960,600,1.1,960,600,1.25],True)
sh("By the late nineteen nineties the money was gone, and she was living in a trailer.","dump",[P("her",900,"sad")],
   [W("THE MONEY WAS GONE",.4,y=190)],[960,600,1.1,960,600,1.25],pause=.3)

sh("Think about that. She won it twice. Lightning hit the same person two times, and it still didn't stick.","burst",[B(960,"facepalm")],
   [W("TWICE.",.4,y=190,size=200,col="#FFD84D")],[960,600,1.05,960,600,1.25])
sh("So it's not about how much you win. Watch what happens with even more.","burst",[B(960,"point")],[],[960,600,1.05,960,600,1.2],pause=.3)
# ---- 4
level(4,"THE TEENAGER","\u00a39,700,000","burstblue","Level four. The teenager.")
sh("In November of two thousand two, a nineteen year old in England named Michael Carroll won the National Lottery.","garage",
   [P("son",820,"cheer",face="happy")],[F("date",.05,top="NOV 2002",t="UK",x=330,y=330)],[960,600,1.05,940,600,1.15])
sh("He'd been working as a garbage man. His prize was nine point seven million pounds. About fifteen million dollars.","dump",
   [P("son",760,"hold",item="trash")],[F("count",.15,to=9700000,label="pounds, about $15 million then")],[960,600,1.05,960,600,1.15])
sh("British papers called him the Lotto Lout. Parties, cars, houses, trouble with the police, and a lot of it on the front page.","burstdark",
   [P("son",960,"cheer",face="smug")],[F("tag",.1,x=500,y=360,t="PARTIES"),F("tag",.35,x=960,y=300,t="CARS"),F("tag",.6,x=1420,y=360,t="HOUSES")],[960,600,1.05,960,600,1.15])
sh("About eight years later, it was all gone. He was signing on for unemployment benefits.","bankin",[P("son",820,"sad")],
   [F("stamp",.4,t="BROKE",x=1330,y=480,size=160)],[960,600,1.1,960,600,1.2])
sh("Think about that. Fifteen million dollars, and in less than ten years he was back to asking the government for help.","burstdark",[B(960,"facepalm")],
   [W("LESS THAN 10 YEARS",.4,y=190)],[960,600,1.05,960,600,1.2])
sh("He went back to work. He's since told reporters he's happier working than he was with the money.","garage",[P("son",820,"hold",item="box",face="happy")],
   [bub("I'm happier now.",1220,300,.45)],[960,600,1.1,960,600,1.2],pause=.3)

sh("He was nineteen. Nobody hands a nineteen year old fifteen million dollars and a rule book.","burstdark",[B(960,"shrug")],
   [W("NO RULE BOOK",.4,y=190,col="#FFD84D")],[960,600,1.05,960,600,1.2])
sh("But the next level shows money can bring trouble you never saw coming, from people you trust.","burstred",[B(960,"shock")],[],[960,600,1.05,960,600,1.2],pause=.3)
# ---- 5
level(5,"THE BROTHER","$16,200,000","burstred","Level five. The brother.")
sh("In nineteen eighty eight, a man in Pennsylvania named William Post won sixteen point two million dollars.","prairie",
   [P("farmer",820,"cheer",face="happy")],[F("date",.05,top="1988",t="PA",x=330,y=330),F("count",.2,to=16200000,label="Pennsylvania lottery")],[960,600,1.05,940,600,1.15])
sh("It wasn't paid all at once. It came as yearly checks, close to half a million dollars a year.","bankin",[P("farmer",760,"hold",item="paper")],
   [F("doc",.25,x=1380,y=460,w=520,title="YEARLY PAYMENTS",rows=["Year 1","Year 2","Year 3","...for 26 years"])],[960,600,1.05,960,600,1.15])
sh("A former girlfriend sued, saying she was owed part of the ticket. She won a share.","court",
   [P("farmer",600,"shock"),P("her",1300,"point",flip=True,face="angry")],[F("stamp",.5,t="SUED",x=960,y=300,size=140)],[960,600,1.05,960,600,1.15])
sh("And his own brother was later convicted of hiring a hit man to kill him, hoping to inherit the money.","burstdark",
   [P("crook",1300,"think",face="smug",flip=True),P("farmer",600,"shock")],[W("HIS OWN BROTHER",.4,y=190,col="#FFD84D")],[960,600,1.1,960,600,1.25])
sh("He bought a mansion and a plane. He put money into businesses for his family, and they didn't make it.","hotel",[P("farmer",760,"hold",item="cash",face="happy")],
   [F("tag",.2,x=1300,y=360,t="MANSION"),F("tag",.5,x=1300,y=520,t="PLANE")],[960,600,1.05,960,600,1.15])
sh("The hit man never pulled it off. But the money kept slipping away. Businesses, family loans, spending.","burstred",[P("farmer",820,"sad")],
   [F("fly",.1,path=[860,600,1500,420])],[960,600,1.05,960,600,1.15])
sh("Everybody he knew seemed to have an idea for his money. And the checks kept coming, so the spending kept coming too.","living",[P("farmer",700,"phone",face="worried"),P("man",1300,"talk",flip=True)],
   [bub("I've got a great idea.",1300,280,.35,w=420)],[960,600,1.05,960,600,1.15])
sh("Within about a year, he was a million dollars in debt.","burstred",[],
   [F("count",0,to=1000000,label="in debt, about a year after winning")],[960,540,1,960,540,1.05])
sh("He told reporters he was much happier broke. He died in two thousand six, living on disability checks.","living",[P("farmer",820,"sad")],
   [bub("I was happier broke.",1220,300,.4,w=420)],[960,600,1.1,960,600,1.2],pause=.3)

sh("Sixteen million dollars, and the people closest to him were the ones he had to worry about.","burstdark",[B(960,"sad")],
   [W("THE PEOPLE CLOSEST",.4,y=190)],[960,600,1.05,960,600,1.2])
sh("Which brings us to the biggest one. The guy who was already rich.","burst",[B(960,"point")],[],[960,600,1.05,960,600,1.2],pause=.3)
# ---- 6
level(6,"THE RECORD","$315,000,000","burstblue","Level six. The record.")
sh("Christmas Day, two thousand two. A West Virginia businessman named Jack Whittaker won the biggest single lottery jackpot America had ever seen.","office",
   [P("ceo",760,"cheer",face="happy")],[F("date",.05,top="DEC 2002",t="25",x=330,y=330)],[960,600,1.05,940,600,1.15])
sh("Quick thing most people don't know about jackpots. The big number on the sign isn't the cash you get.","gasstation",[B(760,"point")],
   [F("sign",0,x=1330,y=760,t="JACKPOT|$315,000,000")],[960,600,1.05,960,600,1.15])
sh("That number is paid out over about thirty years. If you want it all now, you take the lump sum, and it's a lot smaller.","bankin",[B(760,"hold",item="paper")],
   [F("doc",.25,x=1380,y=460,w=560,title="TWO WAYS TO GET PAID",rows=["Yearly checks: the big number","Lump sum: much less, right now"])],[960,600,1.05,960,600,1.15])
sh("Then come taxes. In the US, the lottery holds back twenty four percent for federal tax right away, and big winners usually owe more on top of that.","burstred",[],
   [W("24% HELD BACK",.3,y=430,size=170,col="#FFD84D"),W("THEN MORE",.6,y=700,size=130)],[960,540,1,960,540,1.06])
sh("So a three hundred million dollar headline turns into a lot less real money. Still a crazy amount. But a lot less.","burst",[B(960,"shrug")],
   [W("STILL CRAZY. BUT LESS.",.4,y=190)],[960,600,1.05,960,600,1.15])
sh("Three hundred and fifteen million dollars. He took the lump sum. About a hundred and thirteen million after taxes.","burstred",[],
   [F("count",0,to=113000000,label="after taxes, lump sum")],[960,540,1,960,540,1.05])
sh("And he wasn't broke to begin with. He already ran a successful company.","office",[P("ceo",760,"talk",face="smug")],
   [F("desk",0,x=760,w=520),W("ALREADY RICH",.45,y=940)],[960,600,1.1,960,600,1.2])
sh("He said he wanted to use the money to do good, and for a while that's exactly what he did.","office",[P("ceo",760,"talk",face="happy")],[],[960,600,1.1,960,600,1.2])
sh("He gave a lot away. Churches, a foundation, homes for people who needed them.","living",[P("ceo",760,"give",face="happy"),P("man",1300,"cheer",flip=True)],
   [F("fly",.2,path=[820,560,1250,560])],[960,600,1.05,960,600,1.15])
sh("But he also carried cash. A lot of it. In two thousand three, someone broke into his car and took five hundred forty five thousand dollars.","burstdark",
   [P("crook",1300,"hold",item="bag",face="smug",flip=True),P("ceo",600,"shock")],[F("count",.15,to=545000,label="taken from his car, 2003")],[960,600,1.05,960,600,1.15],True)
sh("Then came the lawsuits, the arrests, and family losses that no amount of money could fix.","court",[P("ceo",820,"sad")],
   [F("stamp",.45,t="LAWSUITS",x=1330,y=460,size=130)],[960,600,1.1,960,600,1.2])
sh("Years later he told reporters he wished he'd torn the ticket up.","burstdark",[P("ceo",960,"facepalm")],
   [bub("I wish I'd torn it up.",1300,280,.35,w=440)],[960,600,1.1,960,600,1.3],pause=.3)

sh("He had a business, a family and a plan. And the jackpot still pulled everything apart.","burstdark",[B(960,"sad")],
   [W("IT STILL FELL APART",.4,y=190,col="#FFD84D")],[960,600,1.05,960,600,1.2],pause=.3)
# ---- TWIST + END
HUD=None
sh("So let's add it up. Level one, a two dollar ticket with odds of one in two hundred ninety two million.","burst",[B(560,"talk")],
   [F("list",.1,x=1300,y=420,title="THE LADDER",rows=["1. The ticket: $2"])],[960,600,1.05,960,600,1.1])
sh("Level two, a hundred thousand dollar win that mostly bought a few extra years before bankruptcy.","burst",[B(560,"talk")],
   [F("list",0,x=1300,y=420,title="THE LADDER",rows=["1. The ticket: $2","2. The small win: $150,000"])],[960,600,1.05,960,600,1.1])
sh("Levels three and four, two jackpots for one woman, and fifteen million for a nineteen year old. Both gone.","burst",[B(560,"talk")],
   [F("list",0,x=1300,y=420,title="THE LADDER",rows=["1. The ticket: $2","2. The small win: $150,000","3. Two jackpots: $5.4M","4. The teenager: \u00a39.7M"])],[960,600,1.05,960,600,1.1])
sh("Levels five and six, sixteen million that brought lawsuits and a hit man, and three hundred fifteen million that brought a lifetime of regret.","burst",[B(560,"sad")],
   [F("list",0,x=1300,y=420,title="THE LADDER",rows=["3. Two jackpots: $5.4M","4. The teenager: \u00a39.7M","5. The brother: $16.2M","6. The record: $315M"])],[960,600,1.05,960,600,1.1])
sh("Every level gets bigger. And the problems get bigger right along with the money.","burstdark",[B(960,"shrug")],
   [W("BIGGER MONEY, BIGGER PROBLEMS",.4,y=190,col="#FFD84D")],[960,600,1.05,960,600,1.2],pause=.3)
sh("So here's the twist. You've probably heard that seventy percent of lottery winners go broke.","burst",[B(960,"think")],
   [W("\"70% GO BROKE\"",.3,y=190,col="#FFD84D")],[960,600,1.05,960,600,1.15])
sh("That number gets pinned on a group called the National Endowment for Financial Education.","office",[B(760,"hold",item="paper")],
   [F("doc",.25,x=1380,y=460,w=520,title="70% GO BROKE?",rows=["Source: ???"])],[960,600,1.05,960,600,1.15])
sh("In twenty eighteen that group said plainly, it never did that research.","burstred",[],
   [F("stamp",.35,t="NOT REAL",x=960,y=520,size=190)],[960,540,1,960,540,1.08])
sh("A big study of lottery winners in Sweden found that years later, they were still more satisfied with their lives than people who didn't win.","burstblue",[B(960,"shrug")],
   [W("STILL HAPPIER",.4,y=190)],[960,600,1.05,960,600,1.15])
sh("So most winners probably don't blow it all. The stories you just heard are the ones that went wrong.","burstblue",[B(960,"shrug")],
   [W("THE ONES THAT WENT WRONG",.4,y=190)],[960,600,1.05,960,600,1.15])
sh("But look at what they have in common. The money showed up fast, everybody found out, and there was no plan for the day after.","living",[B(820,"point")],
   [F("list",.2,x=1380,y=420,title="WHAT THEY SHARED",rows=["Money came fast","Everybody knew","No plan"])],[960,600,1.1,960,600,1.2])
sh("A windfall doesn't change what a person does with money. It just makes it bigger.","burst",[B(960,"talk")],
   [W("IT JUST MAKES IT BIGGER",.45,y=190,col="#FFD84D")],[960,600,1.1,960,600,1.3])
sh("Which level surprised you the most? Tell me in the comments. I read them.","burst",[B(960,"point",face="happy")],
   [W("WHICH LEVEL?",.3,y=190)],[960,600,1.05,960,600,1.15])
sh("Buck's going to keep his two dollars this week. If you want another one, the airport that never existed is right here.","burst",[B(960,"wave",face="happy")],
   [W("WATCH NEXT",.3,y=180)],[960,600,1.1,960,600,1.2],pause=1.2)

src=[
"Lindqvist, Ostling and Cesarini, Long-run effects of lottery wealth on psychological well-being, Review of Economic Studies (2020) - https://academic.oup.com/restud/article/87/6/2703/5734654",
"IRS, Topic 419 Gambling income and losses (24% federal withholding on many winnings) - https://www.irs.gov/taxtopics/tc419",
"Powerball, jackpot cash value vs annuity (30 graduated payments) - https://www.powerball.com/faq",
"Powerball, prizes and odds (jackpot 1 in 292,201,338) - https://www.powerball.com/powerball-prize-chart",
"Wikipedia, $2.04 billion Powerball jackpot, Nov 7 2022, Altadena CA - https://en.wikipedia.org/wiki/2022_Powerball_jackpot",
"Hankins, Hoekstra and Skiba, The Ticket to Easy Street? Review of Economics and Statistics (2011) - https://ideas.repec.org/a/tpr/restat/v93y2011i3p961-969.html",
"Vanderbilt University, Lotteries: from big bucks to bankruptcy (2009) - https://news.vanderbilt.edu/2009/07/07/lotteries-from-big-bucks-to-bankruptcy-83864/",
"Wikipedia, Evelyn Adams (lottery winner) - https://en.wikipedia.org/wiki/Evelyn_Adams_(lottery_winner)",
"Washington Times, list of lottery winners and what they lost (2010) - https://www.washingtontimes.com/news/2010/jul/28/list-lottery-winners-and-what-they-lost/",
"Wikipedia, Michael Carroll (lottery winner) - https://en.wikipedia.org/wiki/Michael_Carroll_(lottery_winner)",
"Korea Times / wire, lotto winner back on the dole (2010) - https://www.koreatimes.co.kr/southkorea/20100208/lotto-winner-back-on-the-dole",
"Yahoo News, 'Lotto lout' says he's happier working as a coalman - https://news.yahoo.com/lotto-lout-who-blew-10-m-fortune-says-hes-much-happier-working-as-coalman-195717646.html",
"Seattle Times (obituary), debt-plagued lottery winner, 66 (2006) - https://archive.seattletimes.com/archive/20060122/postobit22/obituary--debt-plagued-lottery-winner-66",
"Wikipedia, William Post (lottery winner) - https://en.wikipedia.org/wiki/William_Post_(lottery_winner)",
"Wikipedia, Jack Whittaker (lottery winner) - https://en.wikipedia.org/wiki/Jack_Whittaker_(lottery_winner)",
"ABC News 20/20, Powerball winner says he's cursed - https://abcnews.go.com/2020/story?id=3012631",
"NBC News, Powerball curse? Record jackpot winner reflects - https://www.nbcnews.com/id/wbna20763630",
"NEFE, Research statistic on financial windfalls and bankruptcy (2018) - https://www.nefe.org/news/2018/01/research-statistic-on-financial-windfalls-and-bankruptcy.aspx",
]
desc="""A man won $16.2 million and was $1 million in debt a year later. Another won $315 million and said he wished he'd torn the ticket up. These are six levels of winning money and losing it, from a $2 ticket to a record jackpot, all from real cases and real research.

Buck wins every time. That's the problem.

CHAPTERS
@@CH@@

Sources are listed below. General information, not financial or legal advice. If gambling stops being fun, in the US you can call or text 1-800-GAMBLER."""
th={"set":"burstred","cam":[960,540,1.0,960,540,1.0],
 "cast":[P("buck",420,"cheer",size=2.0,y=1370,face="happy",item="ticket")],
 "fx":[F("words",0,t="WON $16M",x=1180,y=200,size=240,rot=-.03,col="#FFD84D"),F("words",0,t="THEN $1M IN DEBT",x=1180,y=900,size=200,rot=-.02)]}
m={"title":"Every Level of Winning the Lottery and Losing It All","thumb_text":"WON $16M, THEN $1M IN DEBT","description":desc,"no_product":True,"thumb_toon":th,
"tags":["lottery winners","every level of","lottery winners who lost it all","jack whittaker","bud post","evelyn adams","michael carroll","lotto lout","powerball","true story","money mistakes","windfall"]}
next(x for x in S if x["say"].startswith("So here's the twist"))["chapter"]="The 70% myth"
for x in S:
    t=x["toon"]
    if t["cast"] and any(f["k"]=="count" for f in t["fx"]):
        for f in t["fx"]:
            if f["k"]=="count": f.update(x=1250,y=380,size=150)
        for i,a in enumerate(t["cast"]):
            if not isinstance(a["x"],list): a["x"]=430+i*300
        t["cam"]=[960,560,1,960,550,1.06]
json.dump({"meta":m,"sources":src,"style":{"look":"toon"},"captions":False,"scenes":S},open("scripts/every-level-jackpot.json","w"),indent=1,ensure_ascii=False)
w=sum(len(s["say"].split()) for s in S);print(len(S),"scenes",w,"words")
