---
title: 'Ask HN: Google disabled my company''s billing mail out of the blue | Hacker News'
url: https://news.ycombinator.com/item?id=50936177
site_name: hnrss
content_file: hnrss-ask-hn-google-disabled-my-companys-billing-mail-ou
fetched_at: '2026-12-18T11:37:19.379110'
original_url: https://news.ycombinator.com/item?id=50936177
date: '2026-12-17'
description: 'Ask HN: Google disabled my company''s billing mail out of the blue'
tags:
- hackernews
- hnrss
---

Hacker News
new
 | 
past
 | 
comments
 | 
ask
 | 
show
 | 
jobs
 | 
submit
login
Ask HN: Google disabled my company's billing mail out of the blue
617 points
 by 
natezwe
 
10 hours ago
 
 | 
past
 | 
favorite
 | 
235 comments
Hey,

Long time lurker here.I simply don't know where to ask for advice.
My company's billing email, where ALL subscriptions and bills land, got disabled out of the blue by google. I can't login because of the broken SMS loop so I can't appeal. Called google one from my recovery email and it didn't work. Already filed a BBB complaint but they give me copy paste answers to use the recovery tool.I cannot access multiple accounts that I accessed through oauth (foolish, I know, but I never expected a ban), can't cancel some very expensive subscription and can't receive any bills per mail.This account was subscribed to Gemini (google one or whatever they call it).Words can't describe in how difficult of a spot I'm now in. There are multiple accounts I can't reach, with subscriptions that keep charging me, etc.Does anyone have any advice? I'm honestly baffled that this is even possible and that this is still happening even after the recent high profile case on XIs google taking any measures to prevent this from happening to people? Why is it linked to Gemini accounts?Edit: before you ask me why I used a standart account for business; I was broke when I started this. I have workspace accounts for everything else now, but kept this out of handyness

 
help

macrolime
 
8 hours ago
 
 | 
next
 
[–]

This should be illegal.

It just shows though that nobody who actually uses a gmail address for anything even remotely important, should ever consider signing up for any of Google's AI products. It is highly dangerous to do so and the risk can never be justified.Now I saw a few days ago even proton mails do this kind of shenaniganshttps://www.reddit.com/r/ProtonMail/comments/1ybjbfs/just_sa...

reply

sigmoid10
 
8 hours ago
 
 | 
parent
 | 
next
 
[–]

>This should be illegal.

In the EU you could at least force them to hand over your data they keep hostage. But few will chose to go up against Google lawyers who are no strangers to anticompetitive (or straight up illegal) practices and have deep pockets for regulatory fines.

reply

jeroenhd
 
6 hours ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

Note that companies can still refuse to hand over your data by just paying the fine. Microsoft will rather pay the maximum fine than hand over data from a banned account for some reason.

reply

pocksuppet
 
4 hours ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

This is not generally how court systems work. You can pay a fine for non-compliance and then you still have to comply or go around the circuit again, with increasing penalties each time.

reply

taikon
 
3 hours ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

Is that only if the user has not given up? I can see most people giving up and moving on with their lives after a couple months of this kind of thing

reply

OkayPhysicist
 
7 hours ago
 
 | 
root
 | 
parent
 | 
prev
 | 
next
 
[–]

California also gives you that right.

reply

0x262d
 
5 hours ago
 
 | 
root
 | 
parent
 | 
prev
 | 
next
 
[–]

Deep pockets is right - they just casually paid out $1 billion for arrogantly trying to disallow all public schools in the US from disabling AI results in search.

https://www.theguardian.com/technology/2026/dec/16/google-ai...

reply

varispeed
 
5 hours ago
 
 | 
root
 | 
parent
 | 
prev
 | 
next
 
[–]

> In the EU you could at least force them to hand over your data they keep hostage.

Not true. Regulator will unlikely do anything. At best, if you are high profile, they might issue a token fine, but usually they'll just tell you to use different provider next time.I know this from experience when I tried to get my data from Meta.

reply

sigmoid10
 
2 hours ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

>they'll just tell you to use different provider next time.

That is not an option if the provider actively violates GDPR. You can force regulators' hands through courts too. The law is pretty clear here. The problem is that almost no individual person wants to deal with that hassle. Especially since the (quite hefty) fines won't be used to compensate you. If you had a chance of getting a percentage of the fine, then I guess people would be lining up to stand up for their rights. €20 million or 4% of global annual turnover can be a lot of money, even if you only get a small share.

reply

wolfi1
 
3 hours ago
 
 | 
root
 | 
parent
 | 
prev
 | 
next
 
[–]

depends on which regulator you are contacting. from what I've heard the Irish one is very reluctant

reply

dotancohen
 
5 hours ago
 
 | 
parent
 | 
prev
 | 
next
 
[–]

I happily send and receive email in Gmail using a custom domain. I access it via Thunderbird. Any problems, I can update the MX records and be on another IMAP server in a TTL hour.

reply

idiotsecant
 
4 hours ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

Do you have any issues with people not receiving your emails?

reply

dotancohen
 
1 hour ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

Because I send from a variety of FROM addresses, I use AWS SES for SMTP. No problems there.

reply

patja
 
44 minutes ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

There are blocklists that tell their subscribers to reject all mail from AWS SES addresses. They are not very good ones and they only seem to be used by people who are using the free email that came with their cheap webhosting subscription. But you will have some people who will never get your email from SES. I've been running it for my business for over 10 years. Overall I still think it is worth it (can't beat the price for low volume), but it is not perfect.

reply

IG_Semmelweiss
 
3 hours ago
 
 | 
root
 | 
parent
 | 
prev
 | 
next
 
[–]

Not parent, but not for a while. It did happen at the very beginning. Cant recall if it was with Fastmail or Proton (same domain).

reply

mattmaroon
 
6 hours ago
 
 | 
parent
 | 
prev
 | 
next
 
[–]

That's not protonmail. If I understand correctly, they used Simplelogin to connect to protonpass, violated Simplelogin's ToS and thus lost access to protonpass (and presumably, anything else they logged into with simplelogin.)

Simplelogin has little choice but to have/enforce those policies if it is to continue to exist. And if I understand it correctly, which I may not, Proton did not block access to his emails directly. And they have actual customer support too, as you can see in that Reddit thread.So I don't think these are analogous.

reply

drdexebtjl
 
5 hours ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

I didn’t get that from the messages. SimpleLogin is owned by Proton, and while its available as a separate product, it is also included as a feature of Proton Pass.

They didn’t log into Proton Pass with SimpleLogin, they logged in to SimpleLogin with their Proton account.

reply

IG_Semmelweiss
 
3 hours ago
 
 | 
parent
 | 
prev
 | 
next
 
[–]

Question.

If you use a custom (personal) email domain that you choose to host with email services like Fastmail, Proton, or Google (don't know whether to call this Workspace, or something else) ...Is that considered "safe" ?

reply

flanz_10
 
3 hours ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

it's safer, for sure. domain registrars (generally) have a de-facto mandate to not confiscate your domain unless it's for an insanely illegal reason. and paid email hosts generally have a phone number or contact... you're paying them, after all!

and if you're lucky, firstname@lastna.me is always really cute :)another issue is that google has many services, and if you violate the tos in one, you're out in all of the rest. in cases like gemini or photos, that can be unpredictable.personally, i use namecheap and fastmail for email. it's not perfect, and it may also not be ideal for your (you! the person reading this) regulatory needs or domain. but i like it! all said and done, the whole setup is $200 for three years.

reply

malshe
 
1 hour ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

$200 for 3 years sounds fantastic. I had a wrong idea about how much it costs. I was thinking more like $200 per year.

reply

allarm
 
1 hour ago
 
 | 
root
 | 
parent
 | 
prev
 | 
next
 
[–]

> namecheap

Bad advice. There’s multiple alarming reports on this site. I’m migrating my domains to porkbun.

reply

giancarlostoro
 
7 hours ago
 
 | 
parent
 | 
prev
 | 
next
 
[–]

> It just shows though that nobody who actually uses a gmail address for anything even remotely important, should ever consider signing up for any of Google's AI products. It is highly dangerous to do so and the risk can never be justified.

This is the main reason why myself, and many others who would love to dump into the highest tiers and pay for tokens from Google do not even bother trying a beta, on the off chance we somehow get banned because we made something at Google HQ unhappy. It is basically mission impossible to get unbanned, to this day I'm not sure why they can't ban you from specific services instead of the whole thing.

reply

InsidiousWombat
 
8 hours ago
 
 | 
parent
 | 
prev
 | 
next
 
[–]

It is going to be in EU, once new bill passes

reply

alpineman
 
7 hours ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

It's not included in the Digital Fairness Act - if you want it added please write to your MEPs

reply

joemi
 
2 hours ago
 
 | 
parent
 | 
prev
 | 
next
 
[–]

I might just be thick, but what does this have to do with Google's AI products?

reply

Animats
 
5 hours ago
 
 | 
prev
 | 
next
 
[–]

As of January 1, 2027, all large businesses in California must provide live human customer service by phone.

22627. (a) During at least a large private business’s regular business hours, a large private business shall provide customers who require customer assistance with goods or services offered by or provided from the large private business with a simple customer service feature on all platforms through which the large private business provides customer service, including online chatbot customer service and telephonic customer service platforms, that allows customers to request to connect to a customer service agent. A large private business satisfies this subdivision if its customer service platform enables a customer to request a customer service agent through commonly understood commands, prompts, menu selections, or verbal requests during the customer interaction.(b) (1) A large private business shall make a good faith effort to provide a customer who requests to connect to a customer service agent through the feature described in subdivision (a) with one of the following:(A) Connection to a customer service agent within 15 minutes of the request.(B) A specific appointment time within one business day of the request at which a customer service agent will call or connect with the customer.(2) A large private business subject to Section 1707.2 of Title 16 of the California Code of Regulations may satisfy the requirements in paragraph (1) by returning a phone call within one business hour.(c) A large private business shall make a good faith effort to ensure a customer is not placed on hold or made to wait for more than 15 minutes at any time after connection with a customer service agent, and that cumulative hold or wait times or escalation queues do not exceed more than one hour total.(d) Large private businesses who provide goods and services to customers in California through online platforms and who have a telephonic customer service platform shall post their telephonic customer service telephone number clearly and conspicuously on their internet website.(e) This section does not require a large private business to do any of the following:(1) To connect or respond within 15 minutes if the request or connection is made via electronic mail, web-based contact form, or voicemail message.(2) To offer customer service through a communication platform that the business has not otherwise made available to customers as of January 1, 2027.It's going to be interesting to see what happens with this.[1]https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml...

reply

qingcharles
 
3 hours ago
 
 | 
parent
 | 
next
 
[–]

I'm hoping after being stuck in a similar situation to OP for the last four years I might finally be able to reaccess my Google account. I'm calling at midnight on the 1st.

reply

fencepost
 
4 hours ago
 
 | 
parent
 | 
prev
 | 
next
 
[–]

Holy smokes that sounds amazing, I wonder what kind of limitations will end up being applied as this goes live (e.g. can companies limit access to only calls coming from within California, can they limit it to only accounts owned by Californians, etc.). How are companies likely to try to work around this?

Edit: D'oh, idiot commenter here who was thinking Canada not California.

reply

Animats
 
4 hours ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

This is California law. Google HQ is in California.

reply

fencepost
 
3 hours ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

Argh I'm an idiot and was just reading a couple of the articles on CA-22

reply

jrockway
 
5 hours ago
 
 | 
parent
 | 
prev
 | 
next
 
[–]

None of this appears to require them to be helpful and to not use AI. "Thank you for calling Google! What's your problem?" "My account died" "This decision is final, goodbye."

reply

dotancohen
 
5 hours ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

As I understand, the law requires a live human customer service agent.

Though I fear that this may have the unintended consequences of some services not being available in California, or being more expensive in California, rather than better customer service in California.

reply

aperrien
 
5 hours ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

A human agent who will relay that the account deletion is final...

reply

quietsegfault
 
5 hours ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

It's been my experience specifically with the CA Attorney General office that they do not take kindly with efforts to skirt the law. I have experience with this. It wasn't a slam dunk response, but they did help "encourage" the business I had a dispute with to reasonably come to the table and engage with me.

reply

roenxi
 
3 hours ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

In what sense would that be skirting the law? Is Google not allowed to ban accounts?

Google are going to, at some point, make a decision that account deletion is final. Without a radical rethink of how the lifecycle of an account is managed nobody denies that they should be able to make that decision. The law snippet requires that they provide customer support. If they have made that decision the live customer support has little to do but relay the decision to the customer.

reply

0xWTF
 
4 hours ago
 
 | 
root
 | 
parent
 | 
prev
 | 
next
 
[–]

I look forward to talking with a human agent with the thickest Bangalorean accent available on Earth and a English CEFR fluency of A2.

reply

idiotsecant
 
4 hours ago
 
 | 
root
 | 
parent
 | 
prev
 | 
next
 
[–]

Just farm customer service out to a dirt cheap call center in a third world country somewhere and have the human representative read word for word what the AI tells them to say. Marginally more expensive, exactly as useless.

reply

Marsymars
 
4 hours ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

I'm not convinced that's not already happening.

reply

warkdarrior
 
3 hours ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

It's already happening and now it's required by law.

reply

Marsymars
 
3 hours ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

I mean also outside of California/USA jurisdictions.

reply

rexreed
 
9 hours ago
 
 | 
prev
 | 
next
 
[–]

This is why I completely avoid Google / Gemini models no matter how good people they say they are. The blast radius on any problems is just too huge and impactful and Google does not adequately separate AI usage and bans from general account usage / bans.

reply

BoxOfRain
 
9 hours ago
 
 | 
parent
 | 
next
 
[–]

Yeah I de-googled in general once I realised what an enormous single point of failure Google represented to me. If some automated system can lock me out of my life with no recourse to a human, then I'm not interested in giving it the keys to my life in the first place as far as possible.

reply

rexreed
 
8 hours ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

What phone do you use? Out of curiosity. I'd love to 100% de-google, but that's my current barrier.

reply

BoxOfRain
 
8 hours ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

A Bigme Hibreak Pro black and white e-ink phone of all things, its running its own network monitoring and has the Google packages removed along with the other bloatware.

Highly recommend the Bigme, most of the problems I've had with it are to do with removing google packages rather than it being e-ink, and the screen is brilliant to read on (far nicer than an LCD) while being rubbish at all the addictive video-based stuff. Honestly I know I bang on about this on HN like a broken record, but having a black and white phone with a lousy screen update time is life-improving. For a good while after getting it, everything looked intense and colourful in real life after I wasn't staring at intentionally oversaturated graphics all day for example.

reply

MisterTea
 
6 hours ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

What email have you chosen to use? I want an alternative that is not prone to being nuked at the whim of a wonky algorithm.

reply

BoxOfRain
 
4 hours ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

Personally I've used Protonmail for a good while, the service has never given me reason to complain. I've finally got around to registering a personal domain I'm planning to migrate to while remaining on proton so I'm not screwed if this changes for whatever reason. I use them for my VPN too so the paid Protonmail tier is bundled in as well. Fastmail is another one I see spoken of quite often on here, although I can't vouch for it directly.

reply

Peacefulz
 
5 hours ago
 
 | 
root
 | 
parent
 | 
prev
 | 
next
 
[–]

I started a fastmail subscription a year ago, and I'm very pleased with the service.

reply

reaperducer
 
6 hours ago
 
 | 
root
 | 
parent
 | 
prev
 | 
next
 
[–]

A Bigme Hibreak Pro black and white e-ink phone

It would be really funny if it only took black-and-white photos.

reply

BoxOfRain
 
6 hours ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

The debate I'd be interested in is whether if I were to start watching BBC iPlayer on it as the only device, would I be eligible for the reduced black and white TV licence?

Apparently there's still about 3000 of them in force in Britain.

reply

StingyJelly
 
7 hours ago
 
 | 
root
 | 
parent
 | 
prev
 | 
next
 
[–]

A second-hand relatively recent android phone with opensource rom is a good cheap start, but you will have to tinker with it to set it up.

If you have a budget to buy used pixel 7 or newer to try this, I would go for grapheneos as there you can still install sandboxed google play services in a separate profile and lean off the reliance on them slowly.If you have tighter budget, Lineageos wiki [1] has a pretty useful filter where you can select your requirements and list phones that match them. Check to hide devices without official BL method and only select latest lineageos and your remaining requirements. Then pick whatever you can find cheaply. Lineageos somes without google play services and you can install them but a better approach is to ditch apps that require them. If you absolutely need notifications and maps in the apps you are currently using and there is no opensource alternative, there is a good chance you can still get them working on "LineageOS for microG".[1]https://wiki.lineageos.org/devices/

reply

natezwe
 
8 hours ago
 
 | 
root
 | 
parent
 | 
prev
 | 
next
 
[–]

also would like to hear what good alternatives ppl recommend. Definitely will try to get out of there on my workspace accounts too now...

reply

BoxOfRain
 
4 hours ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

There's already a discussion on email, but for search paid Kagi is worth every penny. I recommend them both on a usability level (on par with google search before it turned to dreck in my opinion) and on an incentives level. Google had strong incentives to turn into what it became due to the combination of businesses that it's in; Kagi specifically are not in the ad business and they target the privacy-conscious so they'd be creating more of a liability for themselves than an asset by spying on you. Not saying they're necessarily incapable of being shady, but I'll trust incentives over professed beliefs any day.

reply

natezwe
 
3 hours ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

thanks

reply

WarmWash
 
9 hours ago
 
 | 
parent
 | 
prev
 | 
next
 
[–]

>Google does not separate AI usage and bans from general account usage / bans.

They have for a few months now. The most recent wave of bans around gemini was from people using multiple accounts to stack gemini annual plan promos for new users. Google had a gangbusters "50% off annual pro/ultra gemini plans for new users" around black friday, and people tried to fill all their google accounts with that promo plan. You will get a full account ban for backdooring a new user promo. Doing stuff with gemini that isn't allowed will just get you a gemini ban now.

reply

sillysaurusx
 
8 hours ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

I too think that being banned for this means you were banned for trying to use Gemini. Stacking account promos should never result in a ban anyway. If it’s detectable, remove the promos. Otherwise accept it as the cost of doing business and be happy that users are using your product.

I took advantage of multiple promos when I was first starting out in ML on gcloud and never ran into this. If I’d known that it would get mymain Gmail bannedI wouldn’t have even tried. I was broke and trying to find storage for some very large datasets.

reply

WarmWash
 
6 hours ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

The promo was specifically for 
new users
. Anyone making a new account (or resurrecting an old one) to appear as a new user is obviously aware that they are going outside the lines.

That being said, I'm not why they don't block it immediately, but I do know it becomes obvious you are account switching when you run out of quota on an agy project and switch to another account to continue...

reply

Wowfunhappy
 
6 hours ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

If you make a new user account, you are a new user. Yes this is somewhat motivated reasoning, and I can understand why Google would disagree, but it doesn't strike me as so far outside the lines that Google should do a full ban.

reply

breakwaterlabs
 
7 hours ago
 
 | 
root
 | 
parent
 | 
prev
 | 
next
 
[–]

These seem like the sort of (voluntary) distinctions that someone doing threat modeling should not rely upon.

reply

natezwe
 
3 hours ago
 
 | 
root
 | 
parent
 | 
prev
 | 
next
 
[–]

I have many accounts; but all subscriptions on there are old. this one in particular was not used in month. I literally do not even use gemini; am fully on Codex/Claude code

reply

lucasarruda
 
7 hours ago
 
 | 
root
 | 
parent
 | 
prev
 | 
next
 
[–]

Is that really what's happening, though, with people getting locked out of their email accounts?

reply

egorfine
 
8 hours ago
 
 | 
root
 | 
parent
 | 
prev
 | 
next
 
[–]

> They have for a few months now

Theyclaimthey did, but they didnot. There is an ongoing discussion on twitter where googlers claim they will help and that should not be the case while at the same time it is the case and google absolutely does ban your whole life for barely looking at their AI from the wrong angle.

reply

mitchdoogle
 
9 hours ago
 
 | 
root
 | 
parent
 | 
prev
 | 
next
 
[–]

If you get a full account ban for trying to stack Gemini promos, then it's very clearly NOT separate.

reply

WarmWash
 
8 hours ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

You would get a full account ban for stacking any google promo on any service. The ban is for promo stacking, nothing to do with using gemini.

To put another way; the origin of the ban is Google's general ToS, not gemini's ToS, hence the full account ban.

reply

stevenhubertron
 
8 hours ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

Seems like the system should prevent promo stacking vs ban a user for it?

reply

handoflixue
 
6 hours ago
 
 | 
root
 | 
parent
 | 
prev
 | 
next
 
[–]

Why is Google offering promotions that violate their own TOS?

If every one of the accounts is registered to my phone number, surely it's reasonable to assume Google knows they are all MY accounts. If Google themselves can't work out that the promotion is illegal stacking, how is it reasonable to expect me to do that?

reply

pocksuppet
 
4 hours ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

Your bank lets you write more cheques than you have money for

reply

WarmWash
 
6 hours ago
 
 | 
root
 | 
parent
 | 
prev
 | 
next
 
[–]

They didn't, it's also not clear if they even banned people who signed up on multiple accounts. Google might be cool with it if you never let those accounts touch.

What is definitely clear though, is that people were rotating accounts on agy that they had created or resurrected to take advantage of the promo. Some people had upwards of 6 accounts and where sharing this "hack" on social media to gas your quota...."Hey if you make a new google account, you can get the 50% off promo, and then when you need more quota, just switch to that account in agy."I'm sorry, but it's an incredibly tough sell to reason that people were innocently unaware that they were cheating the system. To me this is an obviously bannable offense on any platform I have ever been a part of. I use agy myself, I saw the "hack" when it was being shared, and I reasoned myself "Not gonna gamble my google account".Play stupid games, win stupid prizes

reply

matkoniecz
 
5 hours ago
 
 | 
root
 | 
parent
 | 
prev
 | 
next
 
[–]

If ban is for trying to exploit Gemini promotion, then it is in fact Gemini-related

reply

Larrikin
 
6 hours ago
 
 | 
root
 | 
parent
 | 
prev
 | 
next
 
[–]

Yea I'll just continue to move everything off, I don't care about their specific rules

reply

swingboy
 
8 hours ago
 
 | 
parent
 | 
prev
 | 
next
 
[–]

Can you just create a new Gmail for the sole purpose of subscribing to Gemini?

reply

jasode
 
8 hours ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

Google requires a phone number to send SMS verification to activate new Gmail accounts if you use a desktop browser. If you use existing phone # that's already tied to previous Google accounts, then obviously, Google will know they're all the same identity. (I think Google unofficially allows up to ~5 accounts for the same phone number.) To avoid Google banning adjacent accounts requires buying another phone or SIM card (and paying the associated ongoing monthly cellular plan payments) to input a different phone number so that the new Gmail account is truly a separate identity.

One way people recommend avoiding SMS phone verification is to use an Android phone to create new Gmail accounts. But Google only skips phone verification in that case because Android tells Google that the multiple Gmail accounts are linked.

reply

brudgers
 
5 hours ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

Google requires a phone number to send SMS verification to activate new Gmail accounts

That costs about two hundred bucks and about two hours effort.I’m not saying that’s nothing.But it’s not much to solve a big problem.And more likely to solve the OP’s problem than creating an account to post on HN.

reply

phoghed
 
8 hours ago
 
 | 
root
 | 
parent
 | 
prev
 | 
next
 
[–]

Probably on their list of fraudulent / bannable offenses. They will link your accounts together somehow and probably ban them all.

reply

mitxela
 
8 hours ago
 
 | 
root
 | 
parent
 | 
prev
 | 
next
 
[–]

Not safe. Google does unknown correlations between accounts. It happened a few times that some employee got banned from Gmail leading the whole business to get banned.

4/5

reply

matkoniecz
 
5 hours ago
 
 | 
root
 | 
parent
 | 
prev
 | 
next
 
[–]

This rather increases your risk, especially if you would ever use any promotions for new users.

Including not avoidable ones.

reply

onemoresoop
 
7 hours ago
 
 | 
parent
 | 
prev
 | 
next
 
[–]

Yeah, paranoid about this too. As a result I stay away from anything google to keep my gmail and youtube. I don't even sign into youtube for that reason.

reply

breakwaterlabs
 
7 hours ago
 
 | 
parent
 | 
prev
 | 
next
 
[–]

A more sensible / comprehensive threat mitigation might be to not use Google services, since that's actually the source of the risk.

reply

throw73839390
 
8 hours ago
 
 | 
parent
 | 
prev
 | 
next
 
[–]

I see it in a similar, but opposite way. I started "degoogling" and migrating my stuff out of google. Sometimes it means cancelling and resubscribing under different identity.

With AI there is real reason to migrate away from gmail, and Gemini deals are too good to pass on.

reply

exe34
 
7 hours ago
 
 | 
parent
 | 
prev
 | 
next
 
[–]

Same, I'll never be a Google customer, because any one thing can lead to a ban on everything. Most of my new services use my domain email, but I still need to migrate a few old stuff from there.

reply

fluidcruft
 
7 hours ago
 
 | 
parent
 | 
prev
 | 
next
 
[–]

Has Apple been this bad?

reply

patja
 
39 minutes ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

Apple is a very opaque postmaster. But in my experience you do get responses from humans when you send them a serious inquiry about a problem. Also in my experience, when they tell you why they are blocking some email, the reason can be due to something that happened years ago and is no longer applicable...they block once and never revisit. Not a fan.

They have a certain arrogance about them, what with the refusal to participate in common practices like feedback loops and DMARC reporting.

reply

plagiarist
 
9 hours ago
 
 | 
parent
 | 
prev
 | 
next
 
[–]

100%. Also: migrate off of Google entirely.

reply

rexreed
 
8 hours ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

My challenge is the Android / Phone part of that. I have yet to figure out a solid replacement. I'd love a real, usable Linux phone or something not Android or iOS but the problem is all the banking apps. We've got a duopoly going on.

reply

foxygen
 
8 hours ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

Just don't make your Google Account your primary account. Create one for using with your Android phone, but don't use Gmail, Drive, Docs, Photos or whatever other apps. And GrapheneOS supports many banking apps if you want to completely de-google.

reply

sersi
 
8 hours ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

Unfortunately I tested, none of my banking apps work on GrapheneOS. I don't use gmail (I self host my emails), I don't use most google services but I use android and losing access to the google account I use for android would be very annoying.

reply

mitxela
 
8 hours ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

Go to your bank and say, your app doesn't work on my phone, please fix it or close my account.

5/5. My HN account is temporarily banned for the next few hours so I won't reply to replies. I don't know why this happens, you'd have to ask dang.

reply

sersi
 
8 hours ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

Yeah, I'm pretty sure the response to that would be that they're sorry to see me leave. If there was a bank account that worked without that I'd be happy to switch but haven't found any in Hong Kong.

reply

warkdarrior
 
7 hours ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

We need an open-source bank, that uses GNU/Linux for all of their infra.

reply

mitxela
 
4 hours ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

Make one.

1/5

reply

matkoniecz
 
5 hours ago
 
 | 
root
 | 
parent
 | 
prev
 | 
next
 
[–]

Ok, I closed my account. How it fixes mentioned problem?

reply

everybodyknows
 
3 hours ago
 
 | 
root
 | 
parent
 | 
prev
 | 
next
 
[–]

> Create one for using with your Android phone, but don't use Gmail, Drive, Docs, Photos or whatever other apps

Generalizing to a principle: Limit all providers to a single service (and have a plan to migrate if necessary).So Google or Apple for the smart phone, but someone else for email, cloud storage, cellular, business apps, ...

reply

SoftTalker
 
8 hours ago
 
 | 
root
 | 
parent
 | 
prev
 | 
next
 
[–]

Does this "random" account locking happen if there's a phone attached to the account? Google often uses YouTube on the phone as a 2FA. I'd think it's at least less likely, but don't know.

reply

natezwe
 
8 hours ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

I had a phone attached

reply

anjel
 
7 hours ago
 
 | 
root
 | 
parent
 | 
prev
 | 
next
 
[–]

Create a gmail account for your phone. Use it for nothing else, at all. If it is deactivated, blast damage is well contained, rather than spinal.

reply

VLM
 
8 hours ago
 
 | 
root
 | 
parent
 | 
prev
 | 
next
 
[–]

I have the insecure $50 android that's locked down (only to me, wide open to attackers and MITM and never gets software updates of course) and that is sitting under my monitor on my desk right in front of me. It's perfect for security theater apps that are rarely used. Usually its powered off. I don't use it for "real phone stuff" it has my bank app on it and a few client things that need security theater but not real security.

I have a real phone, it was kind of expensive but not really, its my daily driver, that phone is much more secure because I can update it, its rooted, I have dev access on it to use ADB and fdroid and all that "real phone stuff" Thats the phone I use every day and its in my pocket.I'm on a family phone plan and the cost of security to have an insecure security theater phone AND a real, updated, rooted, secure phone is minimal, about $15 (plus tax etc), but not $0. My provider makes most of their money off $10/GB data and my second phone hasn't been off home wifi in years. What's security and privacy worth to you?

reply

rexreed
 
7 hours ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

Got it - not a bad idea. So your Google account-linked phone sits on an Android with its own phone number that nobody uses that you use only for certain apps. Your other phone... what OS is it, and what kind of phone? Just curious. I assume it is not linked to your Android / Google account or linked to a different Google account?

reply

Peacefulz
 
4 hours ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

I do the same thing. My Galaxy 10 is still Googled. I still need to access a few apps that are locked into the walled garden.
I leave it on airplane mode and turn it off while traveling with it.

I also have a Pixel 7 on GrapheneOS. I dont interface with Google at all with this phone. It's usage resembles the useage of my computer. Media consumption, development, and communication. It is high utility and low distraction.

reply

0x262d
 
5 hours ago
 
 | 
root
 | 
parent
 | 
prev
 | 
next
 
[–]

I don't understand this. What's the point of the insecure phone with banking apps on it??

reply

idiotsecant
 
4 hours ago
 
 | 
root
 | 
parent
 | 
prev
 | 
next
 
[–]

but presumably if it's on your desk you could just use a web browser for bank interactions, right?

reply

natezwe
 
8 hours ago
 
 | 
root
 | 
parent
 | 
prev
 | 
next
 
[–]

yes, planning to

reply

drtournier
 
8 hours ago
 
 | 
prev
 | 
next
 
[–]

Since this can be related to Gemini, as you mentioned, I would email Logan lkilpatrick@google.com

He mentioned on his X/twitter (https://x.com/OfficialLoganK) he should be reached out for any case of account ban related to geminiI wish you good luck and wish this can be solved as soon as possible.

reply

qingcharles
 
3 hours ago
 
 | 
parent
 | 
next
 
[–]

I tried this when he first posted. Also tried DM'ing him. Tried sending him money over X too to see if he noticed that. No luck.

reply

ripbozo
 
1 hour ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

> Tried sending him money over X too to see if he noticed that

grim.

reply

natezwe
 
8 hours ago
 
 | 
parent
 | 
prev
 | 
next
 
[–]

Saw that and tried it too, unfortunately without having his network, it's impossible to reach anyone.

reply

choxi
 
8 hours ago
 
 | 
prev
 | 
next
 
[–]

You could try contacting the Google Workspace X/Twitter account, that’s the only way I could reach a human when I got locked out of my Workspace account.

I had a Workspace account for my solo business and my user got locked out, I tried submitting an appeal twice and they kept charging me for 3 months while I was waiting and trying different ways to contact them. I saw on Reddit or somewhere that you can DM the X/Twitter account and they eventually got me back into my account.When I asked for a refund for the months I was locked out, they said they couldn’t because my account wasn’t locked only my user, with the implication that I wasn’t technically locked out of the account (even though they acknowledged that I only had one user and it was also the admin).When I asked why I got locked in the first place they said it was from repeated login attempts, which I know I didn’t do.Anyway I use Fastmail now and I will never use a Google service again from this experience.

reply

reneberlin
 
8 hours ago
 
 | 
prev
 | 
next
 
[–]

You need to contact every single partner and update your email-adress after you own your own domainname and email on a provider with a good reputation. And never return to the spot you came from. It was a bad idea in the first place to do business with a free email-provider, but i know how we got lured into it.

reply

iphonecorridor
 
8 hours ago
 
 | 
parent
 | 
next
 
[–]

Not saying this was wrong but it’s funny how advice changes. Years ago someone had an incident that led to the exact opposite advice. In his case, he used a custom domain. Someone went through an ICANN dispute process which at least at the time was easy to do… and got control of his domain! When you use a custom domain you introduce more security surfaces like this or registrars and name servers etc.

reply

alpineman
 
7 hours ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

Yeah it's hard to say domain is much safer. For now I'm with Posteo and pretty happy.

reply

ibizaman
 
7 hours ago
 
 | 
root
 | 
parent
 | 
prev
 | 
next
 
[–]

Can’t you have both and use a custom domain with say Proton? Could this still get you in a similarly problematic situation?

reply

IshKebab
 
1 hour ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

That's no different. If your email is anything@yourdomain.com and someone takes over yourdomain.com it doesn't make a difference what email provider you used under the hood.

reply

parasti
 
8 hours ago
 
 | 
parent
 | 
prev
 | 
next
 
[–]

OP paid for Gemini, so not like it was free to them.

reply

treebrained
 
9 hours ago
 
 | 
prev
 | 
next
 
[–]

No good advice for you, unfortunately, but another story: I paid for Gemini earlier this month, used it for 2 days with a >10 year-old account, then got a message "Eligibility check failed: Your current account is not eligible for Antigravity" with a link to "verify your account" via either face scan (no, yuck!) or SMS (ends in a blank screen). My refund request was refused.

I'm now degoogling.

reply

fuomag9
 
7 hours ago
 
 | 
parent
 | 
next
 
[–]

I got the sms verification as well, thankfully it did work for me at least.

reply

natezwe
 
8 hours ago
 
 | 
parent
 | 
prev
 | 
next
 
[–]

there are so many out there

reply

WarmWash
 
9 hours ago
 
 | 
prev
 | 
next
 
[–]

The takeaway from bans as of late is that if you are one entity using multiple google accounts, you're highly liable to trip something bad.

Many people got bans recently because they signed up for gemini's "new user" promo despite not actually being a new user. Instead being a "new account".

reply

mitchdoogle
 
8 hours ago
 
 | 
parent
 | 
next
 
[–]

The takeaway for me is that I should try to stop using Google for important communications because they don't respect end users and have seemingly no customer service, even for paid users.

Whatever rule tripped their systems to ban users doesn't matter. This kind of thing has happened for years. We need legislation that requires companies to give notice before locking people out of important digital accounts.

reply

hattar
 
9 hours ago
 
 | 
prev
 | 
next
 
[–]

I saw this happen to my partner. I immediately bought a domain and shifted all important email to go to that domain. If I ever get locked out, I may lose the email (working on backups) but I won't lose the entire address.

It's a shame most people won't tackle this because it is a bit of a "techy" process, because losing email is a big deal. The loss of access to an email account effectively locks out out every other product with which the address is associated.

reply

gpugreg
 
9 hours ago
 
 | 
parent
 | 
next
 
[–]

It would be nice if you could buy a domain for real instead of just renting it, but domains can be taken away just as easily as a Gmail account. Now you depend on your domain registrar instead of Google.

reply

antihero
 
4 hours ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

Yes but it's all about how risky the basket is if your eggs are in it.

The more you depend on one provider for services, not only is the blast radius bigger, but due to the increased amount of services youuse, the more likely it is to fall afoul of one ToS somehow.Diversification, this is hackernews, we should understand this.

reply

foxygen
 
8 hours ago
 
 | 
root
 | 
parent
 | 
prev
 | 
next
 
[–]

Not nearly as easy as a Gmail account. Unless you are using a shitty domain.

reply

aenis
 
9 hours ago
 
 | 
parent
 | 
prev
 | 
next
 
[–]

Out of curiosity, what provider do you do to handle your email server under that domain? Self hosting a SMTP server?

I am getting the creeps while reading about google account bans and lack of effective remedies. It feels like using it for oauth and anything remotely meaningful is just dangerous.

reply

Quinner
 
9 hours ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

You don't need to self-host, honestly email is a a bit of a pain and unless you enjoy that sort of thing its better not to. Fastmail is often recommended.

reply

hackyhacky
 
8 hours ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

It's cliche to say at this point but I'll add that I have good experience with FastMail. I too was locked out of Gmail and got my own domain thereafter. FastMail has been easy and effective.

reply

LetsGetTechnicl
 
8 hours ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

My grandparents got locked out of their Yahoo account so I added them to my Fastmail account and switched everything over. Yahoo magically unlocked their account but we're still staying away since they apparently could take it away so easily and without warning.

reply

hattar
 
7 hours ago
 
 | 
root
 | 
parent
 | 
prev
 | 
next
 
[–]

I may get flamed for admitting this, but I hooked it up to Apple mail. Apple lets you set your email up with a custom domain if you're paying for even the cheapest iCloud+ account. I pay a few bucks a month for storage anyway and the email capability was just sitting there unused.

Previously I was using some other hosting I had but I like the apple interface better and migrating away is pretty easy.

reply

wafflebot
 
6 hours ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

The reason I left Apple for email was the silent and aggressive spam filtering.

I had logins linked to my Apple email, and I could not receive verification emails because iCloud was silently dropping the messages. They don't go to spam or to any user-accessible quarantine, just dropped. No notification, no digest, nothing.Also, with Apple I have the same worry Gmail users have about what happens if my Apple account were ever locked or disabled. Since I have a lot of eggs in the Apple basket, I need my main email to be on a non-Apple service.

reply

hattar
 
5 hours ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

> Also, with Apple I have the same worry Gmail users have about what happens if my Apple account were ever locked or disabled. Since I have a lot of eggs in the Apple basket, I need my main email to be on a non-Apple service.

The difference is the domain mobility. With Gmail I can't use a custom domain unless I get a Google Workspace account. If I'm locked out that @gmail.com address is lost forever. With the configuration I have, I can use any provider. If they lock me out I migrate the domain to a new provider and retain access to the address.

reply

T4iga
 
6 hours ago
 
 | 
root
 | 
parent
 | 
prev
 | 
next
 
[–]

Framing doesn't sound like a mature response. I have also heard from a fried doing the same thing for their family domain that it was quite painless and easy and he is happy with the service. He is paying for a large storage tier so the whole family can keep their photos in icloud. The email domain was just the cherry on top.

reply

reaperducer
 
6 hours ago
 
 | 
root
 | 
parent
 | 
prev
 | 
next
 
[–]

The lowest iCloud+ tier is 99¢ per month. I think it comes with 20GB of storage.

Hook up your domain for mail, and it's a bargain, even compared to Fastmail.

reply

fauigerzigerk
 
4 hours ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

>I think it comes with 20GB of storage.

50GB

reply

natezwe
 
8 hours ago
 
 | 
parent
 | 
prev
 | 
next
 
[–]

Not that hard to do. Will put that in place, thanks

reply

jve
 
8 hours ago
 
 | 
parent
 | 
prev
 | 
next
 
[–]

> It's a shame most people won't tackle this because it is a bit of a "techy" process

Understatement of the year.Do you expect people worry about self hosting an email? Even if they'd use LLM to do it... there is just too much one needs apart from installing and configuring receiving/sending email: Domain, VM (which allows port 25) or physical computer at home wired. Backups, maintenance (like updates)I'm a techy person that has domain, remote VM, physical computer, backups, automatic updates, VPN, various isolations, a sense of how to secure things. But I'm still not sure I want to host an email server.

reply

hattar
 
7 hours ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

For me, it's not about avoiding loss of access to the past email, it's about the ability to migrate and still get/send mail if my account is locked out. I mentioned it in another comment, but I set up a custom domain email with Apple.

Is Apple a better company than Google when it comes to customer support? I don't know, probably not. But if I get locked out of my Apple account I can just update my domain and start getting my email on a new service very quickly.

reply

phainopepla2
 
8 hours ago
 
 | 
root
 | 
parent
 | 
prev
 | 
next
 
[–]

You don't have to self-host to reduce your lockout risk, you could just switch to an email provider that doesn't have a history of arbitrarily banning accounts, and has human support representatives that can be contacted in the rare instances that it does happen.

reply

glenstein
 
9 hours ago
 
 | 
prev
 | 
next
 
[–]

Plenty of people have a standard account for business, you shouldn't have to justify that to anyone. Upvoting for visibility, and using as a reminder to get my degoogling fully done in 2027. Wish you the best.

reply

philipallstar
 
9 hours ago
 
 | 
parent
 | 
next
 
[–]

That doesn't make it a good idea. Google is also training it's AIs on that data if that's what you use. Use a proper account.

reply

glenstein
 
8 hours ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

No, its ordinary merits in typical circumstances make it a good idea. I don't know what background assumptions you're measuring this against so it's hard to communicate about good/bad without making those assumptions more clear, and those may or may not have anything to do with OP's use case.

reply

lp0_on_fire
 
6 hours ago
 
 | 
root
 | 
parent
 | 
prev
 | 
next
 
[–]

There's no reason to think they aren't training on the data of paying customers too besides a "trust me bro".

Google hasn't exactly earned the benefit of the doubt here.

reply

goosejuice
 
8 hours ago
 
 | 
parent
 | 
prev
 | 
next
 
[–]

It's a terrible idea. I think zoho does custom domain for $12 a year. With a cheap domain that's around $20/year for email that can't be taken away from you.

reply

jMyles
 
8 hours ago
 
 | 
parent
 | 
prev
 | 
next
 
[–]

What's your degoogling tool of choice?

reply

SanjayMehta
 
8 hours ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

Zoho.

If you have a custom domain, you can use Zoho's transfer tools to pull old emails over to Zoho. The entry level email subscription is less than $12 per year.

reply

natezwe
 
8 hours ago
 
 | 
parent
 | 
prev
 | 
next
 
[–]

thanks

reply

NostraDavid
 
9 hours ago
 
 | 
prev
 | 
next
 
[–]

I know this won't help OP, but for everyone else: 
https://takeout.google.com/

Make a copy of your data. Don't be stupid.

reply

parampampam
 
9 hours ago
 
 | 
parent
 | 
next
 
[–]

It won’t help accessing services registered via GMail.

reply

ryandrake
 
8 hours ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

Almost every service lets you change your account E-mail address. Do it before you lose your GMail account.

reply

david422
 
9 hours ago
 
 | 
parent
 | 
prev
 | 
next
 
[–]

504 right now :(

reply

kpbogdan
 
9 hours ago
 
 | 
parent
 | 
prev
 | 
next
 
[–]

This is exactly why we are building sovrain.app

selfhosted idp, mail, calendar, slack/zoom (chat+calls), disc (gdrive/dropbox), pass manager, and more; with web/desktop/phone client.

reply

hackyhacky
 
8 hours ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

How do you handle IP address reputation for sending mail?

reply

sillysaurusx
 
8 hours ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

Spam filters are good enough now. Reputation systems for email probably shouldn’t exist.

reply

hackyhacky
 
7 hours ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

You misunderstood my question. I'm concerned about the reputation for sending mail, not receiving it. Most mail servers, including Gmail, will bounce or send to spam a message coming from an IP address that has a history of sending spam. That can easily happen if you are running your own mail server on an IP address with an uncertain history.

The question of whether such systems should not exist is irrelevant: they do exist, and if you care that your mail is delivered, then you need to be concerned about reputation.

reply

micw
 
4 hours ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

I'm self hosting my family's email for years. Low traffic, so not much reputation. The _only_ large mail provider that constantly is blocking is Microsoft. And as far as I know it's related to my low traffic.

reply

hackyhacky
 
4 hours ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

"Low reputation" is not the same as "bad reputation."

Had you inherited an IP range with bad sender reputation, you would definitely know about it.

reply

nutjob2
 
1 hour ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

There are no SMTP services that you can buy for sending email on your own domain?

reply

hackyhacky
 
1 hour ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

Sure there are, such as fastmail. But then you're not self hosting, you're paying for someone else's hosting.

reply

lucasarruda
 
8 hours ago
 
 | 
prev
 | 
next
 
[–]

I am generally against adding more legislation or bureaucracy, but it feels like email has become such an important part of our lives (with logins, personal data, a unique identifier & means of contact, etc), like energy or the Internet, that it should be regulated.

Not sure what's the best way of doing that, since many are free services, but we need a bill to pass to protect users from being locked out of their entire lives.

reply

fluidcruft
 
7 hours ago
 
 | 
parent
 | 
next
 
[–]

An idea that comes to mind is to add regulations to any site that has accessed government ID for identity verification. And if Google wants to store drivers licenses etc, they shouldn't be able to get away with this bullshit. And if they detect users doing illegal things, then they have verified ID of who is doing it.

Obviously there are different use cases for verified and unverified accounts.

reply

rationalist
 
7 hours ago
 
 | 
prev
 | 
next
 
[–]

Hail Mary: Try contacting your Senator's office and asking them for help. Maybe something like: I am a resident and business owner in ____, what is Senator ____ doing about businesses like Google that ____, because it just happened to my company, and now we are going out of business and will no longer be contributing to the economy and paying taxes.

It's possible yhat they might have a contact that can help resolve it.

reply

mcoliver
 
4 hours ago
 
 | 
prev
 | 
next
 
[–]

Yes it's a free account. Also people have become reliant on it for many services (2fa, sign-in links, sign-in with Google, family photos, etc..).

Google if you are reading this. Lock things down and block access to some services if you must but keep the email and (sign-in with Google) working (at least for a period of time so people can migrate).Heck even a read only version of Gmail/drive/photos/calendar would allow people to get 2fa codes and url links.It's the morally correct thing to do.

reply

londons_explore
 
39 minutes ago
 
 | 
prev
 | 
next
 
[–]

What is the broken SMS loop?

Do you have Google voice as the recovery number or something.

reply

yshvrdhn
 
4 hours ago
 
 | 
prev
 | 
next
 
[–]

https://x.com/OfficialLoganK
 tweet to him I have seen him help here as a backup.

reply

qingcharles
 
3 hours ago
 
 | 
parent
 | 
next
 
[–]

I've tried DMing him, reply to him, emailing him and tried sending him money via X to get his attention. Nada.

reply

theflyinghorse
 
7 hours ago
 
 | 
prev
 | 
next
 
[–]

OP, I am very sorry for the incredible stress you are going through right now and hope for the quickest resolution for you.

The lesson for years now has been to not use Google for anything remotely serious UNLESS you are spending into hundreds of millions with them, that is unless when you call someone will pick up.

reply

khalidxv1
 
2 hours ago
 
 | 
prev
 | 
next
 
[–]

Google should separate its AI services from its other services, so that any issues affecting the AI components do not impact your account.

reply

OnlineTux
 
1 hour ago
 
 | 
parent
 | 
next
 
[–]

Or even target bans at specific services. You violated TOS for Gemini, Gemini is disabled for your account. No need to block access to all Google services.

Out of curiosity, does Google Search block searches for banned accounts? Especially since now you need an account to get more than 30 results.

reply

Shorel
 
7 hours ago
 
 | 
prev
 | 
next
 
[–]

This is why the Google Cloud services are the worst platform for any company.

It doesn't matter if the tech is good or the prices are low.The risk of a blocked account for any reason with no recourse is just too high for any standard company.

reply

bilalq
 
5 hours ago
 
 | 
prev
 | 
next
 
[–]

Google could ban a workspace account just the same. Reliance on Google services for your company is an existential and business continuity risk.

reply

tomrod
 
9 hours ago
 
 | 
prev
 | 
next
 
[–]

Disconnect your account from Google right away.

Where is your DNS registered / maintained? I assume not Google, they pushed everything to SquarespaceIt makes it public, but you can force email address forwarding if needs be. I've done it in Cloudflare before (in fact, you can manage the entire domain in cloudflare).

reply

joshuat
 
8 hours ago
 
 | 
parent
 | 
next
 
[–]

This will help with email routing, but for OAuth, they'll still be stuck without a way into their accounts unless the providers support account reclamation without the original associated profile.

reply

tomrod
 
8 hours ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

Email is the starting point.

reply

natezwe
 
8 hours ago
 
 | 
parent
 | 
prev
 | 
next
 
[–]

My DNS's are on a good platform. But as this is a standart account, there's no domain associated.

reply

CircuitSeuss
 
5 hours ago
 
 | 
prev
 | 
next
 
[–]

Here are some options for setting up your own mail server.
If you rely on it, you should own it and operate it.

https://www.privacyguides.org/en/self-hosting/email-servers/

reply

natezwe
 
3 hours ago
 
 | 
parent
 | 
next
 
[–]

thanks

reply

mitchdoogle
 
8 hours ago
 
 | 
prev
 | 
next
 
[–]

Well it's pretty clear you should get your other business emails off of Google ASAP before they discover they're connected to your banned account.

reply

igleria
 
8 hours ago
 
 | 
prev
 | 
next
 
[–]

There needs to be an enforcement by law that a company must have X amount of human customer support for every Z amount of customers.

reply

alpineman
 
7 hours ago
 
 | 
prev
 | 
next
 
[–]

If you live in Europe, email your MEP to ask them to include the right to maintain/transfer your email address (or to forward for say 6 months) as part of the deliberations around the upcoming Digital Fairness Act

reply

wombat-man
 
9 hours ago
 
 | 
prev
 | 
next
 
[–]

ok it looks like you just used a regular gmail.com address?

Why was your SMS linked to this? were you also using the account's google voice number for 2fa or something?That's tough if you lost both the gmail and the phone number you were using for your business.I think you might actually just have to start blocking the charges and letting those accounts die. I think if you contact the providers from another email telling them to move it to another email/sms they will be pretty suspicious, it's going to look like you're trying to steal the account.The only thing that might work is if your business is registered legally, maybe showing you control the business will convince them but this sounds pretty bad.

reply

qingcharles
 
3 hours ago
 
 | 
parent
 | 
next
 
[–]

My Google account did not have 2FA enabled, but it did have an old cell phone number from 22 years ago attached to it. One day it said my username/password/recovery email wasn't enough to log in and I needed to get an SMS to that old cell phone. I haven't been able to log in to it for over four years now.

I have another account I use for some work stuff. I can log into that, but some features don't work as it now says I need to "verify". First it said I needed to log in from a familiar device, so I did that, and now it is saying I need to log in from a network I previously logged in from. Sadly I just moved and no longer have access to the old IP, so I don't know how to resolve that.

reply

natezwe
 
8 hours ago
 
 | 
parent
 | 
prev
 | 
next
 
[–]

Hey,
I'm using a real number. I have access to that number and it works perfectly fine. But the loop is still broken, I assume because they disabled the account.
And, regular gmail.com address. Only possibility on a free account.

reply

wombat-man
 
6 hours ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

oh right, because you used login with google.

hmmm. yeah idk.

reply

LoganDark
 
9 hours ago
 
 | 
parent
 | 
prev
 | 
next
 
[–]

> Why was your SMS linked to this?

Google has been requiring a phone number for account creation for many years now (would not be surprised if decade+) and more recently has been starting to spring surprise phone-verification flows on accounts without a phone number to force them to enroll one. ("Scan this QR code with your phone to log in")Even on accounts with strong multi-factor authentication (TOTP or passkey) I've had Google decide they needed a phone number for the account to continue and at that point the account is lost.

reply

mitchdoogle
 
8 hours ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

They meant why is the user locked up of receiving SMS as a result of the ban. Presumably OP is using a Google Voice number for verification on their Google account, which honestly seems like a design flaw in Google's system.

reply

Froedlich
 
5 hours ago
 
 | 
root
 | 
parent
 | 
prev
 | 
next
 
[–]

I got locked out of my GMail account in 2010 when they turned "two-factor authentication" on. "Two-factor" means "SMS to a cellular phone", apparently.

Since I didn't have a cellular phone, that was the end of that.Google's help pages had various procedures to fix the problem... but in the end, the last step was always "SMS to a cellular phone."

reply

LoganDark
 
4 hours ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

Any criminal can pull a phone number off the shelf to verify a Google account, while a legitimate user is SOL if they don't have a phone number or if Google decides it's not good enough.

Perfect security measure -- keeps the legitimate users out and the criminals in. If I didn't know any better, I'd imagine POSIWID.

reply

flaxxer
 
9 hours ago
 
 | 
prev
 | 
next
 
[–]

you can self-host mail -- use a trusted service for sending (mailgun or etc), but then host your mail on your own machine (or vps) -- using mailcow -- highly recommended

reply

jve
 
8 hours ago
 
 | 
parent
 | 
next
 
[–]

> Minimum system requirements start at 6 GB of RAM. For real traffic, 8 GB is the floor. CPU needs are light—2 cores handle low-to-medium volume

Quite some requirements for mailcow if you'd want to rent some cheap VM and run a mailbox or two.

reply

vel0city
 
7 hours ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

I can't speak for this particular platform, but I've often found a lot of apps which claim certain minimum requirements work just fine under very light loads even on boxes which don't come close to meeting the minimum requirements. The minimum requirements are often just a thing so support can say "don't talk to us until you're running on a supported configuration", as I can see a lot of people experiencing problems having things grossly under-provisioned and then bugging support or dropping the product when things don't work well for their workloads.

reply

starky
 
6 hours ago
 
 | 
parent
 | 
prev
 | 
next
 
[–]

From everything I read when I was looking into it, self-hosting email seems like a bad idea. There are plenty of services out there that do it all for a reasonable price. As long as you own your own domain, you can have your emails switched to another provider in the time it takes to enter your payment details and update a couple MX records.

reply

egorfine
 
8 hours ago
 
 | 
prev
 | 
next
 
[–]

> I never expected a ban

This is a grave mistake. Not only you shouldexpecta ban, you should treat this possibility as inevitable.

reply

VLM
 
8 hours ago
 
 | 
parent
 | 
next
 
[–]

And in your business plan, "technology" section, "disaster recovery" section it should have at least a paragraph or two.

A big company locking you out of your own paid account is probably the most realistic and common cybersecurity threat to a small business. It should be number one on the list unless you're living somewhere with special environmental conditions (on top of an earthquake fault, hurricane path, tornado alley, etc)I don't think business education was very good about this topic. I don't know if its any better now but it used to be awful. Disaster Recovery Plans should be written in order of likelihood to happen, not how cool it'll look on the resume or how similar it is to a legacy Hollywood movie.

reply

OnlineTux
 
1 hour ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

"Most realistic and common"? There are probably millions of businesses/sole traders using Google accounts and a very small percentage of them have been locked out. If it was that common it'd be all over the internet, not just on specific communities.

Disaster Recovery Plans are about compliance first and foremost, and most small businesses don't have one unless they have to comply with some regulation or are seeking certification. Sole traders certainly have no formal plans.

reply

ddxv
 
7 hours ago
 
 | 
prev
 | 
next
 
[–]

I believe the title of this post was changed? The heavy editorializing of post titles is getting a bit much.

reply

samat
 
7 hours ago
 
 | 
prev
 | 
next
 
[–]

This should be illegal.

We need laws to force due process on the megaplaftorms.

reply

sneak
 
7 hours ago
 
 | 
prev
 | 
next
 
[–]

Change your MX servers in the DNS settings on your company's domain to a new email host, and your emails will start coming in.

If your company's main address was @gmail.com, you were a sharecropper, and now you've learned your lesson. Go register a domain, and buy email hosting, and know that as long as you own your email domain name, you can point it at any email hosting service you wish.You needed to migrate it all over to an address at your own domain anyway - now's your chance.I wrote a guide on how to do this some years ago. It's a little out of date and I prefer Fastmail to Protonmail these days, but the gist is the same.https://sneak.berlin/20201029/stop-emailing-like-a-rube/

reply

LoganDark
 
9 hours ago
 
 | 
prev
 | 
next
 
[–]

Don't use Workspace either! You need to use your own email server or at least a vendor that still believes in customer service.

reply

matssvensson
 
8 hours ago
 
 | 
prev
 | 
next
 
[–]

Never ever, F ever, build anything on top of anything from Google.

Remember that scene from Titanic, with thousands of desperate screaming people in the cold water?
That's your standard help forum for any of Googles products or services, whenever something suddenly stops dead.
And then you drop in later and the screaming has died down.
Tip: That's never because things worked out.

reply

JohnMakin
 
2 hours ago
 
 | 
prev
 | 
next
 
[–]

Yea, this is google's standard move. I got hit some years ago for a service I was paying for, account disabled but still charging me, and you needed to log in to raise a support claim. Well, I can't. Outright theft, in a company as large as Google you can't blame much. It's on purpose. Like much of Google's offerings, it's a blatant middle finger.

reply

rdtsc
 
5 hours ago
 
 | 
prev
 | 
next
 
[–]

> his account was subscribed to Gemini (google one or whatever they call it).

People on HN still don't believe it's possible Google would ever do thishttps://news.ycombinator.com/item?id=50896196> I haven't seen any account be blocked/closed for content of a chatThe problem is Google doesn't tell you why they banned you and a chat or anything payment related or anything else can trigger it. Gemini just opens much wider surface for them to ban you.The solution is to have friend at Google to help or get luck in Ask HN.That's why I am not messing with their Gemini or whatever until they'll fix their recovery flow or provide proper reasons for bans.

reply

motoboi
 
8 hours ago
 
 | 
prev
 | 
next
 
[–]

I know we all are talking about this, but do not touch google products for companies, except maybe workspace.

Google do not want costumers, except maybe ads. They want you to use their product and pay them money, but not to have a relationship with you.I know this is a bitter truth, but still.Also, if you can avoid, never touch your personal google profile on a work machine. Because a ban on the business account can extend beyond the company and vice versa.

reply

jwr
 
6 hours ago
 
 | 
prev
 | 
next
 
[–]

Don't use Gmail for anything important. In fact, don't use it at all. Google filters your mail and only chooses to show you some of it. That alone should give you pause. But the fact that there is no recourse when they simply suspend your account ("suspend" is a nice word for deletion), there is no customer service, no one to contact, that should be an absolute red flag.

reply

acheron
 
8 hours ago
 
 | 
prev
 | 
next
 
[–]

“We don’t care, we don’t have to.”

https://vimeo.com/355556831

reply

gamblor956
 
2 hours ago
 
 | 
prev
 | 
next
 
[–]

This is why businesses pay Microsoft for 365 even when there are technically better options available...

Microsoft segregates accounts for different products so issues with one don't affect others even though they superficially appear (to the user) to be the same account. This can also be super annoying, because changes to your account settings for one product frequently don't carry over to account settings for another product even when you're using the same 365 email.However, Nadella is doing his best to destroy Microsoft and turn it into Gooracle so it's not clear how long this will remain the case.

reply

joe_the_user
 
3 hours ago
 
 | 
prev
 | 
next
 
[–]

Never use gmail for anything whatsoever where you can avoid it.

Google has too many agendas and too many things depend on a Google account.

reply

attels33
 
5 hours ago
 
 | 
prev
 | 
next
 
[–]

Looks like this is a day of Google doing stuff. Good luck, I hope I get back your mail.

reply

PunchTornado
 
9 hours ago
 
 | 
prev
 | 
next
 
[–]

Can't google employees here solve a one of case like this?

reply

mindwork
 
8 hours ago
 
 | 
parent
 | 
next
 
[–]

if they solve at least one-off case like this, can you imagine barrage of request s that is incoming?

reply

PunchTornado
 
8 hours ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

I know, but it's hard to say pass when you read a situation like this.

reply

ssl-3
 
2 hours ago
 
 | 
root
 | 
parent
 | 
prev
 | 
next
 
[–]

I, for one, welcome such a barrage 
as long as people get the results they need
. That'd be a positive.

And it would be so, so much more preferable to the barrage we have now, wherein: People beg for help and complain into the void, and all evidence quite clearly shows that Google does not give a fuck about it at all. It's is fucked up.

reply

qingcharles
 
3 hours ago
 
 | 
parent
 | 
prev
 | 
next
 
[–]

Logan @ Google offered this a while back and I imagine he got flooded since he doesn't respond to anyone any longer (unless you have >500K followers).

reply

mitxela
 
9 hours ago
 
 | 
prev
 | 
next
 
[–]

Your account is toast. There is no way to recover a Google account - it's not possible. You will either deal with it or go bankrupt - there isn't a third option. Workspace accounts are not immune.

reply

natezwe
 
8 hours ago
 
 | 
parent
 | 
next
 
[–]

slowly settling in; making as much as i can rn

reply

oybng
 
8 hours ago
 
 | 
prev
 | 
next
 
[–]

another day, another person begging for google support on hn. went through this myself over a decade ago, haven't used goolag since

reply

mococa
 
9 hours ago
 
 | 
prev
 | 
next
 
[–]

They are Googslppers

reply

Beijinger
 
6 hours ago
 
 | 
prev
 | 
next
 
[–]

Welcome to the world buddy. You learned that you should always own your email domain.

But you can still lose things like Android Apps or software locked into your google account (e.g. insync).

reply

r_lee
 
8 hours ago
 
 | 
prev
 | 
next
 
[–]

I was actually thinking about maybe in the near future try out a Gemini sub for Neon

but yeah... nope. this would be catastrophic.again we can see that Google is totally incompetent.I'm also having to deal with GCP billing support currently and its a total mess.

reply

esseph
 
7 hours ago
 
 | 
prev
 | 
next
 
[–]

I have no idea if this is real, but it definitely would be an effective PR tactic for Anthropic or OpenAI to use social media to try and make people be afraid of using Google for AI.

reply

musha68k
 
9 hours ago
 
 | 
prev
 | 
next
 
[–]

One of these days we will see Google infra get invaded by renegade users, desperately trying to unban themselves with the help of another well meaning Gemini hired through a third party API.

reply

SanjayMehta
 
8 hours ago
 
 | 
prev
 | 
next
 
[–]

This just happened to my elderly relative. I set up the account for him, with my alternative email and mobile so we were able to download his emails.

The appeal to unlock was first accepted and then almost immediately the account got locked again.I've now moved his account to Zoho.

reply

ChrisArchitect
 
9 hours ago
 
 | 
prev
 | 
next
 
[–]

OP: suggest changing your title to something less declarative and more about your particular case;

Another: Google accounts for company billing, everything, disabled out of blueor something

reply

natezwe
 
8 hours ago
 
 | 
parent
 | 
next
 
[–]

changing

reply

ndriscoll
 
9 hours ago
 
 | 
prev
 | 
next
 
[–]

FYI BBB is boomer Yelp. "Complaining" to them is leaving a Yelp review. Google doesn't care if you give them a bad review.

reply

natezwe
 
8 hours ago
 
 | 
parent
 | 
next
 
[–]

Lol I'm aware but I've come accross some cases where it helped

reply

lousken
 
4 hours ago
 
 | 
prev
 | 
next
 
[–]

Always. Use. Api.

reply

Nomlab
 
9 hours ago
 
 | 
prev
 | 
next
 
[–]

Redirect your mx records to another email provider. Fastmail etc are much better.

reply

natezwe
 
8 hours ago
 
 | 
parent
 | 
next
 
[–]

it's a free account. @gmail.com. I own my records for the workspace accounts.

reply

newsclues
 
7 hours ago
 
 | 
prev
 | 
next
 
[–]

Identity (especially digital) has become so important and apparently no one foresaw or planned for how it would become such a critical part of life, it needs a serious overhaul.

Should the government do it? Should it be private business? Should it be centralized or should their be choice?I hate the patchwork of broken systems. We need are real solution, not just hacking on layers of “security” to a pre digital system that was based on high trust society.

reply

1970-01-01
 
9 hours ago
 
 | 
prev
 
[–]

This is going to seem asinine, but it needs to be stated. You have the right to sue. That is the proper channel. Please stop begging HN for help and contact your attorney. This is what they are for. Then, if it is allowed, update us on how it went.

reply

bborrez
 
8 hours ago
 
 | 
parent
 | 
next
 
[–]

I was going to suggest the same thing. OP doesn't mention what country they live in, but it seems to be the United States since they talk about the BBB. In that case, they can sue in their state's small claims court. Since they are paying money for a product (Gemini) and Google is failing to deliver that product, I, as a non-lawyer, believe that they will be able to plead their case and win.

reply

steeleyespan
 
8 hours ago
 
 | 
parent
 | 
prev
 | 
next
 
[–]

You have to actually take it to court, Google will ignore all letters etc. by default from lawyers for users.

reply

gricardo99
 
7 hours ago
 
 | 
parent
 | 
prev
 | 
next
 
[–]

You have the right to sue.Not necessarily. Not a lawyer, but I think you’d have to check the terms of service that may have included an arbitration clause.

reply

natezwe
 
8 hours ago
 
 | 
parent
 | 
prev
 | 
next
 
[–]

Of course, but it's not as easy as that. An attorney is expensive, and I don't think asking for advice is foolish. Trying to do everything step by step.

reply

nullc
 
8 hours ago
 
 | 
parent
 | 
prev
 
[–]

Your attorney, if competent will tell you that suing google is a waste of time, their legal resources outweigh states. They will just tank your lawsuit efforts until you're broke.

reply

1970-01-01
 
8 hours ago
 
 | 
root
 | 
parent
 
[–]

This is outright "wrong" legal advice. A company does not automatically win a majority of cases because they have more resources.

reply

wombatpm
 
4 hours ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

It’s reality. They can spend you into oblivion. Even if you have a lawyer working on contingency, there are only so many hours in a day to respond to a 50 page motion to dismiss.

reply

natezwe
 
3 hours ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

Yes. I'm just f'd.

reply

nullc
 
1 hour ago
 
 | 
root
 | 
parent
 | 
prev
 
[–]

certainly it does not automatically win, but as I say this as someone who has had >$10 million spent on defense (thanks to generous sponsors) in litigation against an opponent whose strategy was to win by bankrupting the other side, and someone who knows people who have litigated with Google... the ability to outspend has an overwhelming impact, even if it isn't quite determanitive.

Andgoodlegal advice will consider those factors, because they have a big impact on the results you get.

reply

Consider applying for YC's Spring 2027 batch! 
Applications
 are open till February 15.

Guidelines
 | 
FAQ
 | 
Lists
 | 
API
 | 
Security
 | 
Legal
 | 
Apply to YC
 | 
Contact

Search: