# Publish queue (Money Gone Wrong)
The nightly task publishes WAITING rows, soonest first, up to 3 a night. vidIQ's own draft list comes back empty for this
channel, so this table is the only list of what is waiting. Every new vidIQ draft gets a row here the moment it is made.

| Publish time (Central) | Type | Title | postId | Status |
|---|---|---|---|---|
| 2026-12-30 17:07 -06:00 | Short | This Company Lost $440 Million in 45 Minutes | d5e93572-3716-480e-b8fe-1952767f8226 | DONE youtu.be/6j6HqwLieIw |
| 2026-12-31 17:07 -06:00 | Short | An Iced Tea Company Added 'Blockchain' to Its Name | 8fb1cdb5-6afc-4d55-8c09-58a39cfb309b | DONE youtu.be/i9TMyVODEKI |
| 2027-01-01 17:07 -06:00 | Short | Ford Spent Years on a Car Nobody Wanted | 9a5da0ab-822b-4970-9d3c-439206c9dba2 | DONE youtu.be/9FeNcJyfpe8 |
| 2027-01-01 18:07 -06:00 | Long | Google and Facebook Paid $122 Million in Fake Bills | 095869b8-3c40-4835-88f3-95aa04e4b901 | DONE youtu.be/7_JPHNVIIQs |
| 2027-01-02 17:07 -06:00 | Short | They Paid $1.7 Billion for Snapple. Sold It for $300 Million. | 204f1b98-7729-4b75-9b2b-18185add0b84 | DONE youtu.be/7J6jf5-k7v8 |
| 2027-01-03 17:07 -06:00 | Short | He Paid 10,000 Bitcoin for Two Pizzas | 2a2a86c1-d01a-4162-a5cc-28e9921c7841 | DONE youtu.be/Azu9MtNoT5Q |
| 2027-01-05 18:07 -06:00 | Long | Every Level of Turning Down a Fortune | 0cc24c19-6015-45dd-97fd-28b576757edc | DONE youtu.be/ea4QkhjPCY8 |
| 2027-01-04 17:07 -06:00 | Short | Yahoo Said No to $44.6 Billion | 819409f4-4aad-4ffe-99af-de8829f9e33e | HOLD for Andy's OK |
| 2027-01-05 17:07 -06:00 | Short | He Could Have Bought Google for $750,000 | 93b58761-8eb3-4e21-a9a7-f6210ad9b391 | HOLD for Andy's OK |
| 2027-01-06 17:07 -06:00 | Short | Coke Changed Its Recipe. It Lasted 79 Days. | a8bf5077-b234-46d2-bb6a-73dd24741d2b | HOLD for Andy's OK |

HOLD rows are not WAITING: don't publish them until Andy says yes in chat and the row is changed to WAITING.
Fixed versions of Dec 31-Jan 5 (new voice) are in ready/. Swapping them in also needs Andy's yes (iced tea draft: fef18212-b515-4e64-8e41-87b1f85557f7).

NEW COKE, JAN 6 (Andy said yes Dec 31, with Roger only): get Roger's recording
https://assets.vidiq.com/voiceovers/18b9bff2-337f-4044-bc1f-1a1284f3a9a3/abe189b1-c366-405b-8e09-ad0a134ad75b.mp3 (or the copy Andy attaches), run
python3 mix_narrator.py ready/shorts/2027-01-06-new-coke-roger <mp3>, push, import to vidIQ, put the new video in draft a8bf5077 and schedule it for
2027-01-06T17:07:00-06:00. The video in that draft right now is the OLD VOICE: never publish it as it is. Yahoo and Google stay on HOLD.
