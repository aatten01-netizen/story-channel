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
sh("A bank once paid two hundred and forty two million dollars for an airport that did not exist.","field",
   [P("boss",560,"cheer",face="happy")],[F("sign",0,x=1330,y=800,t="AIRPORT|COMING SOON"),F("plane",0,ghost=True,y=230),W("$242,000,000",.35,y=960)],[960,560,1.0,960,540,1.1])
sh("A company sent twenty five million after a video call where every single face was fake.","office",
   [B(400,"idle",switch=[.6,"shock"],flip=False)],[F("callw",0,mask=.6,box=[640,100,1000,560])],[960,480,1.05,1060,440,1.25])
sh("And it all starts with a text message about a package.","living",[B(620,"hold",item="phone",face="worried")],
   [F("phone",0,x=1400,name="Delivery",msgs=[["them","Your package is on hold. Pay a small fee to release it."]])],[760,600,1.1,700,620,1.25],True)
sh("These are ten levels of getting scammed, and every one of them really happened.","burst",[B(960,"point")],
   [W("10 LEVELS. ALL REAL.",.25,y=170)],[960,560,1,960,560,1.1])
sh("This is Buck. Buck is going to fall for all ten, so you don't have to.","burst",[B(960,"wave",face="happy")],
   [F("tag",.1,x=960,y=948,t="BUCK",size=46),bub("Wait, all ten?",1300,330,.6)],[960,600,1.1,960,600,1.3])
sh("Watch for one thing. The same trick shows up at every level, and it's the only part you need to remember.","burstblue",
   [P("crook",960,"think",face="smug")],[W("THE SAME TRICK",.35,y=170)],[960,600,1.1,960,580,1.35],pause=.3)

# ---- 1
level(1,"THE TINY FEE","","burst","Level one. The tiny fee.")
sh("Your phone buzzes. It says your package couldn't be delivered.","living",[B([250,760],"walk",then="hold",item="phone")],
   [F("phone",.35,x=1420,name="Postal Service",msgs=[["them","We could not deliver your package."],["them","Pay a small redelivery fee here."]],gap=.25)],[820,600,1.05,820,600,1.15])
sh("And the thing is, you really are waiting on a package. Almost everybody is.","living",[B(960,"think")],
   [F("prop",.3,art="parcel",x=1290,y=330,size=80),F("prop",.45,art="parcel",x=1440,y=300,size=60)],[960,600,1.25,960,590,1.4])
sh("It only wants a small redelivery fee. So you type in your card.","living",[B(960,"type")],
   [F("doc",.25,x=1430,y=520,title="REDELIVERY",rows=[["Fee","small"],["Card number","**** ****"]],w=520)],[1000,620,1.2,1020,620,1.3])
sh("But nobody wanted the fee. They wanted the card.","burstdark",[P("crook",960,"hold",item="cards",face="smug")],
   [W("THEY WANTED THE CARD",.45,y=180,col="#FFD84D")],[960,600,1.2,960,600,1.45])
sh("The Federal Trade Commission says fake deliveries were the most reported text scam of twenty twenty four.","burstblue",
   [],[F("doc",0,x=960,y=540,w=820,s=1.5,title="MOST REPORTED TEXT SCAMS, 2024",rows=["1.  Fake package delivery","2.  Fake job offers","3.  Fake bank fraud alerts"])],[960,540,1,960,540,1.06])
sh("Put every kind of text scam together, and people reported losing four hundred and seventy million dollars in one year.","burstred",
   [],[F("count",0,to=470000000,label="reported lost to text scams in 2024")],[960,540,1,960,540,1.05])
sh("Level one costs you a new bank card and a bad afternoon. It goes up from here.","living",[B(820,"facepalm")],
   [W("IT GETS WORSE",.6,y=200)],[860,620,1.2,840,620,1.4],pause=.3)

# ---- 2
level(2,"THE GIFT CARD","$1,000","burstred","Level two. The gift card.")
sh("Now the phone rings, and the voice on the other end says you owe money. Today.","living",[B(620,"phone",face="worried"),P("crook",1330,"phone",flip=True,face="angry")],
   [bub("You owe us. Pay today.",1180,280,.35,w=420,tail=1)],[960,580,1.1,960,580,1.2],True)
sh("They might say they're the government. Or your power company. Or your own grandson.","burstdark",
   [P("gov",480,"point",mute=True),P("boss",960,"shrug"),P("son",1440,"wave")],[F("tag",.1,x=480,y=360,t="Government?"),F("tag",.4,x=960,y=360,t="Power company?"),F("tag",.7,x=1440,y=330,t="Grandson?")],[960,620,1.05,960,620,1.15])
sh("Then comes the strange part. They want to be paid in gift cards.","store",[B(760,"shrug")],
   [bub("In what?",960,320,.5)],[960,600,1.1,900,600,1.25])
sh("So you stand at the register, reading the numbers off the back, out loud, to a stranger.","store",[B(820,"phone",item=None)],
   [bub("Four, nine, two, seven...",1100,300,.35,w=420),F("prop",.1,art="cards",x=700,y=760,size=56)],[860,600,1.25,840,600,1.45])
sh("That's as good as handing over cash. The moment they have the numbers, the money is gone.","burstred",[P("crook",1380,"cheer",face="happy"),B(520,"sad")],
   [F("fly",0,path=[560,640,1330,560])],[960,600,1.05,960,600,1.15])
sh("In the government's numbers from twenty twenty one, the typical person who paid this way lost a thousand dollars.","burstblue",[],
   [F("count",0,to=1000,label="typical reported loss, first nine months of 2021")],[960,540,1,960,540,1.05])
sh("So here's a rule with no exceptions. No real bill in the world gets paid in gift cards.","store",[B(760,"point",face="angry")],
   [F("stamp",.5,t="NEVER",x=1330,y=520,size=170)],[960,600,1.1,960,600,1.2],pause=.3)

# ---- 3
level(3,"THE SHOEBOX","$50,000","burstblue","Level three. The shoebox.")
sh("In October of twenty twenty three, a woman in New York got a call that seemed to come from Amazon.","living",[P("her",760,"phone")],
   [F("date",.1,top="OCT 2023",t="31",x=330,y=330)],[900,600,1.05,840,610,1.2])
sh("And here's what she did for a living. She wrote advice about money.","living",[P("her",960,"type",face="happy")],
   [F("desk",0,x=940,w=560),W("MONEY COLUMNIST",.5,y=940)],[1020,600,1.15,1020,600,1.25])
sh("The call got passed along. To a man who said he was with the Federal Trade Commission. Then to another, who said he was C I A.","burstdark",
   [P("gov",560,"talk"),P("gov",1360,"talk",flip=True)],[F("tag",.2,x=560,y=340,t='"FTC"'),F("tag",.65,x=1360,y=340,t='"CIA"')],[960,600,1.05,960,600,1.15])
sh("They told her that her identity had been stolen, that her family could be in danger, and that she couldn't tell a soul.","living",
   [P("her",700,"phone",face="worried"),P("crook",1250,"think",face="smug",flip=True)],[bub("Don't tell anyone.",1080,290,.6,w=420,tail=1)],[960,600,1.15,960,600,1.35],True)
sh("That same day she went to the bank, took out fifty thousand dollars, and put it in a shoebox.","bankin",[P("her",[300,900],"walk",then="hold",item="box")],
   [],[820,600,1.1,900,620,1.35])
sh("Then she walked outside and handed it through the window of a car.","paris" if False else "office",[P("her",700,"give",item="box",face="worried"),P("crook",1180,"give",flip=True,face="smug")],
   [W("$50,000",.55,y=200,col="#FFD84D")],[940,600,1.15,960,610,1.35],True)
sh("She told the story herself, so other people would recognize it. Because if it can happen to her, smart has nothing to do with it.","burst",
   [P("her",960,"talk")],[W("SMART DOESN'T|PROTECT YOU",.6,y=200)],[960,600,1.05,960,620,1.2],pause=.3)

# ---- 4
level(4,"THE EIFFEL TOWER","$70,000","burstred","Level four. The Eiffel Tower.")
sh("Paris. Nineteen twenty five. The Eiffel Tower is rusting, and it costs a fortune to look after.","paris",[],
   [F("date",.2,top="PARIS",t="1925",x=400,y=330)],[1100,560,1.0,1200,470,1.2])
sh("A very well dressed man invites the city's biggest scrap metal dealers to one of its finest hotels.","hotel",
   [P("count",960,"wave"),P("buyer",430,"idle",),P("man",640,"idle"),P("buyer",1290,"idle",flip=True),P("man",1490,"idle",flip=True)],[],[960,600,1.0,960,580,1.2])
sh("He says he works for the government, and he has a secret. They're tearing the tower down, and selling it for scrap.","hotel",
   [P("count",760,"talk"),P("buyer",1220,"think",flip=True)],[bub("Seven thousand tons of iron.",1010,270,.4,w=460)],[960,600,1.15,920,600,1.35])
sh("He was not from the government. He was a con man named Victor Lustig, and the tower was not for sale.","burstdark",
   [P("count",960,"idle",switch=[.45,"cheer"],face="smug")],[F("stamp",.55,t="CON MAN",x=1390,y=420,size=120),F("tag",.1,x=560,y=560,t="VICTOR LUSTIG",size=50)],[960,600,1.15,960,600,1.35])
sh("He picked one buyer. The one who was new in town, and wanted to be taken seriously.","hotel",[P("buyer",960,"think",face="worried")],
   [],[960,620,1.1,960,600,1.6])
sh("And then he did something brilliant. He hinted that he'd like a bribe.","hotel",[P("count",800,"think",face="smug"),P("buyer",1160,"idle",flip=True,switch=[.5,"shock"])],
   [W("HE ASKED FOR A BRIBE",.5,y=200)],[960,600,1.2,960,600,1.35])
sh("Because who asks for a bribe, except a real official? That's what closed it.","hotel",[P("buyer",760,"give",item="cash"),P("count",1180,"give",flip=True,face="smug")],
   [F("fly",.2,path=[850,640,1110,640],n=6,arc=90)],[960,620,1.25,970,620,1.4])
sh("According to Smithsonian magazine, he walked away with seventy thousand dollars, and was on his way out of the country within the hour.","paris",
   [P("count",[500,1500],"run",item="bag")],[W("$70,000",.4,y=200)],[960,580,1.0,1060,580,1.1])
sh("The buyer was too embarrassed to call the police. So Lustig came back to Paris, and tried to sell it again.","paris",
   [P("count",1000,"wave",face="smug")],[F("sign",.5,x=500,y=800,t="FOR SALE|(AGAIN)")],[900,600,1.05,860,580,1.2],pause=.3)

# ---- 5
level(5,"THE MOVIE STAR","$850,000","burstblue","Level five. The movie star.")
sh("A woman in France gets a message on social media. It says it's from Brad Pitt's mother.","bedroom",[P("girl",760,"hold",item="phone")],
   [F("phone",.25,x=1420,name="New message",msgs=[["them","Hello. I am Brad Pitt's mother."],["them","My son needs a woman like you."]],gap=.3)],[820,600,1.1,800,610,1.25],True)
sh("Then he writes to her himself. She thinks it's fake. But he keeps writing, and it goes on for about a year.","bedroom",[P("girl",820,"hold",item="phone",face="worried",switch=[.7,"think"])],
   [F("phone",0,x=1420,name="Brad",msgs=[["them","Good morning."],["me","Is this really you?"],["them","Ask me anything."],["them","I think about you every day."]],gap=.2)],[840,600,1.2,820,610,1.4],True)
sh("First he wants to send her luxury gifts. There's just a customs fee. Nine thousand euros.","bedroom",[P("girl",760,"think")],
   [F("prop",.1,art="parcel",x=1160,y=480,size=90),F("count",.4,to=9000,pre="€",x=1280,y=260,size=150)],[960,580,1.1,960,580,1.15],True)
sh("Then he's sick. He needs surgery, and he says his divorce has frozen all of his accounts.","bedroom",[P("girl",700,"idle",switch=[.3,"shock"])],
   [F("phone",0,x=1380,name="Brad",msgs=[["them","IMG"],["them","I can't reach my money."],["them","Please help me."]],gap=.25)],[820,600,1.15,800,600,1.3],True)
sh("He even sends photos from the hospital bed. They were made with a computer.","burstdark",[P("crook",960,"type",face="smug")],
   [F("desk",0,x=940,w=560),F("stamp",.6,t="FAKE PHOTOS",x=960,y=230,size=120)],[1060,600,1.15,1060,600,1.3])
sh("Her own daughter tried to warn her. But by then, this was the person she talked to every morning.","bedroom",[P("girl",680,"sad"),P("her",1180,"talk",flip=True,face="worried")],
   [bub("Mom. It's not him.",960,300,.15,w=430,tail=1)],[940,600,1.15,940,600,1.3],True)
sh("She sent eight hundred and thirty thousand euros. About eight hundred and fifty thousand dollars.","burstred",[],
   [F("count",0,to=850000,label="€830,000, over about a year")],[960,540,1,960,540,1.05])
sh("Then one day she saw the real Brad Pitt in the news. With his real girlfriend.","living",[P("girl",760,"hold",item="phone",switch=[.5,"shock"])],
   [],[860,600,1.15,780,560,1.6])
sh("When she went on television to warn people, strangers made so much fun of her that the channel took the interview down.","burstdark",[P("girl",960,"sad")],
   [bub("HA HA",480,330,.35,w=300,tail=1),bub("HA HA HA",1450,300,.5,w=360),bub("LOL",1380,600,.65,w=260)],[960,600,1.1,960,620,1.3])
sh("And that's a big reason these scams keep working. The people who know the most are scared to talk.","burstdark",[P("girl",960,"sad"),B([200,790],"walk",then="give")],
   [],[960,620,1.15,900,620,1.35],pause=.35)

# ---- 6
level(6,"THE VIDEO CALL","$25 MILLION","burst","Level six. The video call.")
sh("January, twenty twenty four. A man in the finance department in Hong Kong gets an email from his boss.","office",[P("son2",900,"type")],
   [F("desk",0,x=880,w=580),F("date",.1,top="JAN",t="2024",x=330,y=330)],[1000,600,1.1,1000,600,1.2])
sh("It's about a secret transaction. And he does the right thing. He gets suspicious.","office",[P("son2",800,"think",face="worried")],
   [F("doc",.1,x=1400,y=500,title="FROM: THE CFO",rows=["Confidential.","Tell no one.","We need a transfer."],w=500),W("SMELLS FISHY",.65,y=960,x=800,size=100)],[900,600,1.15,880,600,1.3])
sh("So he gets on a video call. And there's his boss. And there are his coworkers. All of them talking.","office",[P("son2",330,"idle",face="happy")],
   [F("callw",0,box=[640,100,1060,600])],[960,480,1.0,1120,430,1.25])
sh("He relaxes. You can fake an email. You can't fake a whole room full of people.","office",[P("son2",960,"shrug",face="happy")],
   [],[960,620,1.2,960,600,1.45])
sh("They faked the whole room.","burstred",[],[F("call",0,mask=.35,box=[360,190,1200,700])],[960,540,1,960,540,1],pause=.5)
sh("Hong Kong police said everyone else on that call was a computer generated copy. He was the only real person there.","office",[P("son2",960,"shock")],
   [W("EVERYONE ELSE WAS FAKE",.35,y=200,col="#FFD84D")],[960,600,1.2,960,580,1.6],True)
sh("By the time he checked with the head office, he had made fifteen transfers. Two hundred million Hong Kong dollars.","office",[P("son2",[500,900],"walk",then="phone",face="worried")],
   [F("fly",0,path=[980,600,1900,200],n=10)],[960,580,1.05,980,580,1.15],True)
sh("That's more than twenty five million, in U S money. From the engineering firm behind the Sydney Opera House.","burstblue",[],
   [F("count",0,to=25600000,label="15 transfers, 5 bank accounts")],[960,540,1,960,540,1.05],pause=.3)

# ---- 7
level(7,"THE BANK BOSS","$47 MILLION","burstred","Level seven. The bank boss.")
sh("We're in a small town in Kansas. About two thousand people, one little bank, and the man who runs it.","bankfront",[P("ceo",760,"wave")],[],[960,560,1.0,1000,560,1.15])
sh("Late in twenty twenty two, a stranger messages him about crypto. He puts in five thousand dollars.","bankin",[P("ceo",780,"hold",item="phone",face="happy")],
   [F("phone",.1,x=1420,name="New friend",msgs=[["them","I can show you how I invest."],["me","How much to start?"],["them","$5,000 is fine."]],gap=.22)],[840,600,1.1,820,600,1.25])
sh("On the screen, it grows. So he puts in more. Over a million dollars of his own.","bankin",[P("ceo",420,"cheer")],
   [F("chart",0,kind="up",title="YOUR BALANCE (TRUST US)",box=[700,170,960,600])],[800,600,1.1,800,600,1.15])
sh("But every time he tries to take it out, there's a problem. And the fix is always more money.","bankin",[P("ceo",760,"shrug")],
   [F("doc",.15,x=1380,y=500,w=600,title="WITHDRAWAL",rows=[["Status","LOCKED","#D9483B"],["To unlock","send more"]]),F("stamp",.6,t="DENIED",x=1380,y=560)],[960,600,1.05,960,600,1.15])
sh("So he takes forty thousand dollars from his church.","burstdark",[P("ceo",960,"hold",item="cash",face="worried")],
   [W("CHURCH: $40,000",.25,y=200)],[960,600,1.15,960,600,1.3])
sh("Ten thousand from an investment club. Sixty thousand from his daughter's college fund.","burstdark",[P("ceo",960,"hold",item="bag",face="worried")],
   [W("CLUB: $10,000",.02,y=150,size=100),W("COLLEGE FUND: $60,000",.45,y=290,size=100)],[960,600,1.25,960,600,1.4])
sh("And then he starts wiring the bank's money.","bankin",[P("ceo",760,"type",face="worried")],
   [F("desk",0,x=740,w=560),F("fly",.2,path=[1100,560,1900,120],n=10)],[960,580,1.1,960,600,1.35],True,pause=.35)
sh("One day he visits his neighbor, and asks to borrow twelve million dollars. For ten days. He offers him a million for the favor.","prairie",
   [P("ceo",700,"talk",face="worried"),P("farmer",1200,"idle",flip=True,switch=[.45,"shock"])],[bub("I need twelve million dollars.",880,270,.15,w=480)],[960,590,1.1,960,600,1.25])
sh("The neighbor sees it right away, and tells him. You're in a scam. Get out.","prairie",
   [P("ceo",700,"sad"),P("farmer",1200,"talk",flip=True,face="angry")],[bub("You're in a scam. Get out.",1030,270,.35,w=480,tail=1)],[980,600,1.15,1040,600,1.35])
sh("That same day, he had the bank wire another eight million.","burstred",[],
   [F("count",0,to=8000000,label="sent the same day he was warned")],[960,540,1,960,540,1.06],pause=.4)
sh("Eleven wires. Forty seven million dollars. The bank was shut down that July.","bankfront",[P("farmer",420,"sad"),P("her",600,"sad"),P("man",780,"sad")],
   [F("stamp",.55,t="CLOSED",x=1350,y=600,size=170)],[960,560,1.05,1000,560,1.15])
sh("He was the victim of the scam. He was also a thief. A judge gave him more than twenty four years.","jail",[P("ceo",960,"cuffed")],
   [F("bars",.45),W("24 YEARS",.65,y=930)],[960,600,1.1,960,600,1.25])
sh("There is one good part. The F B I tracked down about eight million of it, and the shareholders in that little town were told they'd be paid back.","bankfront",
   [P("farmer",420,"cheer"),P("her",620,"cheer"),P("man",820,"cheer")],[F("fly",.1,path=[1900,100,620,560],n=8)],[900,570,1.05,800,590,1.2],pause=.3)

# ---- 8
level(8,"THE FAKE BILL","$122 MILLION","burstblue","Level eight. The fake bill.")
sh("What if you didn't have to trick a person at all? What if you could just send a bill?","burstdark",[P("crook",960,"hold",item="paper",face="smug")],
   [],[960,600,1.15,960,600,1.4])
sh("A man in Lithuania notices that two huge companies buy their hardware from the same supplier in Taiwan.","burst",[P("crook",420,"think")],
   [F("tag",.2,x=1300,y=300,t="BIG COMPANY 1",size=62,col="#2F6DB5"),F("tag",.35,x=1300,y=480,t="BIG COMPANY 2",size=62,col="#2FAE7B"),F("tag",.6,x=1300,y=700,t="SAME SUPPLIER",size=72,col="#D9483B")],[960,560,1,960,560,1.08])
sh("So he registers his own company. With the exact same name.","office",[P("crook",760,"wave",face="smug")],
   [F("doc",.1,x=1330,y=430,w=560,title="COMPANY NAME",rows=[["Real one","Same name"],["His one","Same name","#D9483B"]])],[960,580,1.1,960,580,1.2])
sh("And he starts sending invoices. For millions.","office",[P("crook",420,"give",item="paper",face="smug")],
   [F("doc",.05,x=900,y=430,w=430,rot=-.12,title="INVOICE",rows=[["Servers","$$$"]],total="PAY NOW"),F("doc",.35,x=1200,y=520,w=430,rot=.06,title="INVOICE",rows=[["Servers","$$$"]],total="PAY NOW"),F("doc",.6,x=1500,y=430,w=430,rot=-.03,title="INVOICE",rows=[["Servers","$$$"]],total="PAY NOW")],[960,560,1,960,560,1.1])
sh("And they paid. For about two years. The companies were Facebook and Google.","burstred",[P("boss",560,"give",item="cash",face="happy"),P("boss",960,"give",item="cash",face="happy"),P("crook",1480,"cheer",face="happy")],
   [F("fly",0,path=[700,600,1420,560],n=9),W("FACEBOOK AND GOOGLE",.6,y=180)],[960,590,1.0,960,590,1.1])
sh("Ninety nine million dollars from one. Twenty three million from the other.","burstdark",[],
   [F("count",0,to=99000000,y=330,size=170,label="from Facebook"),F("count",.5,to=23000000,y=690,size=170,label="from Google")],[960,540,1,960,540,1.04])
sh("He got five years in prison. And both companies say they got most or all of their money back.","jail",[P("crook",960,"cuffed")],
   [F("bars",.15)],[960,600,1.1,960,600,1.25])
sh("You probably won't. Which is why you check every bill against something you actually bought.","living",[B(960,"hold",item="paper",face="worried")],
   [W("DID I BUY THIS?",.5,y=200)],[960,600,1.15,960,610,1.35],pause=.3)

# ---- 9
level(9,"THE AIRPORT","$242 MILLION","burst","Level nine. The airport.")
sh("Nineteen ninety five. A director at a bank in Brazil hears from the head of Nigeria's central bank.","board",[P("boss",800,"phone")],
   [F("date",.1,top="BRAZIL",t="1995",x=330,y=330)],[900,600,1.1,860,600,1.25])
sh("There's a new airport going up, and he can get in early. There's a ten million dollar commission in it, just for him.","board",[P("boss",560,"think",face="happy"),P("gov",1300,"talk",flip=True)],
   [bub("Ten million. For you.",1090,270,.5,w=440,tail=1)],[960,600,1.1,960,600,1.25])
sh("Except the man on the phone isn't the head of any central bank.","burstdark",[P("gov",960,"phone",face="smug")],
   [F("stamp",.5,t="NOT HIM",x=1380,y=420,size=140)],[960,600,1.15,960,600,1.4])
sh("And the airport is a field.","field",[P("boss",700,"shrug",face="worried")],[F("sign",0,x=1300,y=800,t="AIRPORT|COMING SOON")],[960,560,1.0,1000,540,1.12],pause=.5)
sh("For about three years, the money goes out. And apparently, nobody checks that there's an airport.","field",[P("crook",1480,"cheer",face="happy")],
   [F("fly",0,path=[-100,150,1400,620],n=12,arc=60),F("plane",.5,y=200,x0=-900,x1=1500)],[960,560,1.0,1000,560,1.1])
sh("Then a Spanish bank offers to buy them. And in a meeting, somebody asks a very simple question.","board",
   [P("boss",1350,"sit",y=900,face="worried",flip=True),P("wolf",560,"talk")],[F("table",0),bub("Where is all your money?",820,250,.6,w=460)],[960,590,1.05,960,590,1.2])
sh("Two fifths of everything the bank was worth was supposedly sitting in an account in the Cayman Islands. With no one watching it.","board",
   [P("boss",960,"idle",face="worried",switch=[.6,"shock"])],[W("WHERE IS IT?",.65,y=200)],[960,600,1.2,960,570,1.6])
sh("Two hundred and forty two million dollars. The families who owned the bank had to cover it themselves.","burstred",[],
   [F("count",0,to=242000000,label="paid for an airport that was never built")],[960,540,1,960,540,1.05])
sh("The sale went through. But by two thousand and one, the bank was gone too.","bankin",[P("boss",960,"sad")],
   [F("stamp",.5,t="GONE",x=1420,y=470,size=170)],[960,600,1.05,960,600,1.2],True,pause=.35)

# ---- 10
level(10,"THE MAN EVERYONE TRUSTED","$65 BILLION","burstred","Level ten. The man everyone trusted.")
sh("At level ten, there's no strange phone call. No rush. Nobody even asks you for money.","wallst",[P("wolf",960,"idle",face="happy")],
   [],[960,560,1.0,960,570,1.3],True)
sh("You have to ask him. Because Bernie Madoff used to be the chairman of the Nasdaq stock market.","wallst",[P("wolf",1180,"think",face="smug"),B(700,"give",item="bag",face="happy")],
   [F("tag",.45,x=1180,y=370,t="BERNIE MADOFF")],[960,590,1.15,980,590,1.3],True)
sh("He didn't promise to make you rich. He promised something better. Boring.","burstblue",[P("wolf",380,"shrug",face="happy")],
   [F("chart",0,kind="steady",title="A LITTLE MORE, EVERY YEAR",box=[680,180,960,600])],[960,560,1,960,560,1.06])
sh("Good years, bad years, your account went up a little. Every month, a statement came in the mail.","living",[B(800,"hold",item="paper",face="happy")],
   [F("doc",.3,x=1400,y=500,w=520,title="STATEMENT",rows=[["January","up"],["February","up"],["March","up"]])],[960,590,1.1,940,600,1.2])
sh("The statements came off a printer. The trades on them never happened.","burstdark",[P("wolf",960,"type",face="smug")],
   [F("desk",0,x=940,w=560,screen="#F3EFE6"),F("stamp",.55,t="NEVER HAPPENED",x=960,y=230,size=120)],[1040,600,1.1,1040,600,1.25])
sh("When somebody wanted their money back, he paid them with the next person's money. That's a Ponzi scheme.","burstblue",
   [B(420,"give",item="cash"),P("wolf",960,"give",face="smug"),P("her",1480,"cheer")],[F("fly",0,path=[520,600,920,600],n=5,arc=90),F("fly",.35,path=[1040,600,1420,580],n=5,arc=90)],[960,590,1,960,590,1.1])
sh("One man did the math, and worked out it was impossible. He warned the government again and again, for eight years.","office",[P("son",700,"talk",face="angry")],
   [F("doc",.15,x=1200,y=420,w=420,rot=-.1,title="WARNING",rows=["The math","doesn't work."]),F("doc",.45,x=1390,y=520,w=420,rot=.05,title="WARNING",rows=["Please look","at this."]),F("doc",.7,x=1560,y=410,w=420,rot=-.03,title="WARNING",rows=["AGAIN."])],[960,580,1.05,960,580,1.12])
sh("They checked on Madoff more than once. And they missed it.","wallst",[P("cop",[300,860],"walk",then="shrug"),P("wolf",1200,"wave",flip=True,face="smug")],
   [],[960,590,1.1,1000,590,1.25],True)
sh("Then the two thousand eight crash hits, and everybody wants their money at the same time. Seven billion dollars of it.","burstred",[P("her",300,"run"),B(520,"point"),P("man",740,"point"),P("farmer",960,"point"),P("wolf",1540,"idle",face="worried",flip=True)],
   [F("chartw",0,kind="crash",box=[680,60,640,330],title="2008"),W("$7 BILLION. NOW.",.6,y=980)],[960,600,1,960,600,1.08])
sh("On December tenth, he told his two sons the truth.","living",[P("wolf",700,"sad"),P("son",1150,"idle",flip=True,switch=[.6,"shock"]),P("son2",1350,"idle",flip=True,switch=[.7,"shock"])],
   [bub("It's all just one big lie.",880,280,.45,w=470)],[960,600,1.1,960,600,1.3],True)
sh("His own sons turned him in. He was arrested the next day.","jail",[P("wolf",960,"cuffed")],[F("bars",.5)],[960,600,1.1,960,600,1.25],pause=.35)
sh("On paper, people thought they had sixty five billion dollars. Most of it had never existed.","burstdark",[],
   [F("count",0,to=65,suf=" BILLION",label="what the fake statements added up to")],[960,540,1,960,540,1.05])
sh("The real money they had put in, and couldn't get back, was about seventeen and a half billion.","burstred",[],
   [F("count",0,to=17.5,dec=1,suf=" BILLION",label="real money people had put in")],[960,540,1,960,540,1.05])
sh("He got a hundred and fifty years, and died in prison. And investigators spent sixteen years chasing that money down.","jail",[P("wolf",960,"sit",y=900)],
   [F("bars",0),W("150 YEARS",.3,y=930)],[960,600,1.1,960,620,1.3],True)
sh("And they found a lot of it. A Justice Department fund has paid forty thousand victims back about ninety four cents on the dollar.","burst",[P("her",560,"cheer"),B(960,"cheer"),P("farmer",1360,"cheer")],
   [F("rain",0),W("94% PAID BACK",.45,y=200)],[960,600,1,960,600,1.12],pause=.4)

# ---- the trick
HUD=None
sh("So. Ten levels. Did you catch the trick?","burstblue",[B(960,"think")],[W("DID YOU CATCH IT?",.4,y=190)],[960,600,1.1,960,600,1.25],pause=.5)
sh("The package text. The C I A man. The hotel in Paris. The boss on the video call.","burstdark",
   [P("crook",360,"idle",face="smug"),P("gov",760,"idle",face="smug"),P("count",1160,"idle",face="smug"),P("wolf",1560,"idle",face="smug")],[],[960,600,1,960,600,1.15])
sh("Every one of them borrowed a name you already trusted. And then they counted on you not to check.","burstdark",
   [P("crook",360,"wave",face="smug"),P("gov",760,"wave",face="smug"),P("count",1160,"wave",face="smug"),P("wolf",1560,"wave",face="smug")],
   [W("A NAME YOU TRUST|+ NOBODY CHECKS",.4,y=220,col="#FFD84D")],[960,600,1.05,960,580,1.1],pause=.35)
sh("So check. Hang up. Close the message. Then call them back yourself, on a number you already had.","burst",[B(420,"phone",mute=True,face="happy")],
   [F("list",.1,gap=.26,rows=["Stop and hang up","Find the real number yourself","Call them back"],x=1200)],[960,560,1,960,560,1.06])
sh("And if anyone tells you to keep it a secret, that's the moment to go tell somebody.","living",[B(760,"talk"),P("her",1180,"think",flip=True)],
   [bub("Hey. Does this sound weird to you?",960,260,.35,w=560)],[960,600,1.1,960,600,1.25])
sh("One phone call would have stopped the shoebox. It would have stopped the video call. It would have stopped the airport.","burstred",[B(960,"phone",mute=True,face="happy")],
   [F("stamp",.12,t="STOPPED",x=400,y=330,size=100),F("stamp",.42,t="STOPPED",x=1500,y=330,size=100,rot=.15),F("stamp",.75,t="STOPPED",x=960,y=170,size=100,rot=-.05)],[960,600,1,960,600,1.15])
sh("So which level would have got you? Be honest. Buck says six.","burst",[B(960,"shrug",face="happy")],
   [bub("The video call would've got me.",1330,290,.5,w=480)],[960,600,1.1,960,600,1.25])
sh("And if you want the whole story of the shoebox, all fifty thousand dollars of it, it's right here on the channel.","burstblue",[P("her",960,"hold",item="box",face="happy")],
   [W("WATCH NEXT",.3,y=180)],[960,600,1.1,960,600,1.2],pause=1.2)

src=[
"FTC, Top text scams of 2024 (fake package delivery most reported; $470M reported lost) - https://www.ftc.gov/news-events/data-visualizations/data-spotlight/2025/04/top-text-scams-2024",
"FTC, Scammers prefer gift cards (median reported loss $1,000, first nine months of 2021) - https://ftc.gov/news-events/blogs/data-spotlight/2021/12/scammers-prefer-gift-cards-not-just-any-card-will-do",
"ABC7 New York, finance columnist scammed out of $50K - https://abc7ny.com/phone-scam-artists-nyc-crime-fraud/14445289",
"Deseret News, the shoebox scam explained - https://www.deseret.com/u-s-world/2024/2/16/24075114/charlotte-cowles-50000-shoebox-scam-amazon-ftc-cia",
"Smithsonian, The Smoothest Con Man That Ever Lived ($70,000; other accounts give different amounts) - https://www.smithsonianmag.com/history/the-smoothest-con-man-that-ever-lived-29861908/",
"Smithsonian, The Man Who Sold the Eiffel Tower. Twice. - https://www.smithsonianmag.com/history/man-who-sold-eiffel-tower-twice-180958370/",
"Euronews, French woman duped by AI Brad Pitt scheme - https://www.euronews.com/2025/01/15/viral-scam-french-woman-duped-by-ai-brad-pitt-love-scheme-faces-cyberbullying",
"Global News, Brad Pitt scam - https://globalnews.ca/news/10959758/brad-pitt-scam",
"The Independent via AOL, customs fee, daughter's warning - https://www.aol.com/ai-brad-pitt-cons-woman-160839413.html",
"CNN via AOL, Arup revealed as $25 million deepfake victim - https://www.aol.com/british-engineering-giant-arup-revealed-030558591.html",
"SCMP, Arup confirmed as victim (15 transfers, 5 accounts) - https://scmp.com/news/hong-kong/law-and-crime/article/3263151/uk-multinational-arup-confirmed-victim-hk200-million-deepfake-scam-used-digital-version-cfo-dupe",
"U.S. Attorney, District of Kansas, former CEO of failed bank sentenced - https://www.justice.gov/usao-ks/pr/former-ceo-failed-bank-sentenced-prison",
"CNBC via AOL, the $12 million request and the $8 million wire the same day - https://www.aol.com/news/cryptocurrency-pig-butchering-scam-wrecks-202959513.html",
"AP via Fortune, church, club, college fund and the FBI recovery - https://fortune.com/2024/11/05/fbi-embezzled-kansas-banker-cryptocurrency-account-cayman-islands/",
"NPR, guilty plea in the Google and Facebook invoice scheme - https://www.npr.org/2019/03/25/706715377",
"CyberScoop, five years for the $120 million scheme ($99M and $23M) - https://cyberscoop.com/facebook-google-scam-man-sentenced/",
"The New Humanitarian (UN IRIN), the fictitious Abuja airport - https://www.thenewhumanitarian.org/news/2004/02/06",
"Wikipedia, Emmanuel Nwude (timeline and the Santander meeting) - https://en.wikipedia.org/wiki/Emmanuel_Nwude",
"U.S. Justice Department, Madoff Victim Fund final distribution (93.71%) - https://www.justice.gov/opa/pr/justice-departments-10th-distribution-brings-total-provided-over-43b-nearly-full-recovery",
"A&E, Bernie Madoff (confession, warnings, $65B on paper vs about $17.5B) - https://www.aetv.com/articles/bernie-madoff",
]
desc="""A bank paid $242 million for an airport that did not exist. A company wired $25 million after a video call where everyone else was fake. These are ten levels of getting scammed, from a tiny delivery fee to $65 billion, all from real cases and government fraud data.

Buck falls for all ten so you don't have to.

CHAPTERS
@@CH@@

Sources are listed below. General information, not financial or legal advice. If a call or message about your money feels off, stop and contact the company yourself on a number you already had. In the US you can report fraud at ReportFraud.ftc.gov."""
th={"set":"burstred","cam":[960,540,1.0,960,540,1.0],
 "cast":[P("buck",400,"shock",size=2.0,y=1370),P("crook",1520,"give",size=2.0,y=1370,flip=True,face="smug",item="bag")],
 "fx":[F("words",0,t="LEVEL 10",x=960,y=185,size=290,rot=-.03,col="#FFD84D"),F("words",0,t="$65 BILLION",x=960,y=930,size=230,rot=-.02)]}
m={"title":"Every Level of Getting Scammed (Up to $65 Billion)","thumb_text":"LEVEL 10: $65 BILLION","description":desc,"no_product":True,"thumb_toon":th,
"tags":["scams","every level of","scam stories","true story","bernie madoff","eiffel tower scam","deepfake video call","fake airport scam","pig butchering scam","gift card scam","stick figure story","money mistakes","how to spot a scam"]}
next(x for x in S if x["say"].startswith("So. Ten levels"))["chapter"]="The trick behind all ten"
json.dump({"meta":m,"sources":src,"style":{"look":"toon"},"captions":False,"scenes":S},open("scripts/every-level-scammed.json","w"),indent=1,ensure_ascii=False)
w=sum(len(s["say"].split()) for s in S);print(len(S),"scenes",w,"words")
