---
title: 'Ask HN: Were you notified by DoorDash about its 274M-account data breach? | Hacker News'
url: https://news.ycombinator.com/item?id=50795410
site_name: hnrss
content_file: hnrss-ask-hn-were-you-notified-by-doordash-about-its-274
fetched_at: '2026-12-08T07:07:33.137751'
original_url: https://news.ycombinator.com/item?id=50795410
date: '2026-12-07'
description: 'Ask HN: Were you notified by DoorDash about its 274M-account data breach?'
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
Ask HN: Were you notified by DoorDash about its 274M-account data breach?
439 points
 by 
jamesdwilson
 
5 hours ago
 
 | 
past
 | 
favorite
 | 
129 comments
This morning, I received a notification from Have I Been Pwned that my personal information was exposed in the October 2026 DoorDash data breach.

According to HIBP, the compromised data includes names, email addresses, phone numbers and physical addresses.What caught my attention was this statement regarding DoorDash's disclosure:DoorDash advised that they had shut down the unauthorised access and had "directly notified affected users as required".I've searched my email history and found no such notification from DoorDash.Curious how many others on HN received their first notification of this breach from HIBP rather than DoorDash itself.Also curious how much legal latitude companies have in determining which affected users qualify for direct notification under the "as required" language.

 
help

4chandaily
 
5 hours ago
 
 | 
next
 
[–]

I have a couple doordash accounts on different domain names, both with HIBP domain monitoring. I received HIBP warnings for both addresses this morning. Doordash is the only entity I have ever given either address to.

Door dash did not bother notifying either one....

reply

kay_o
 
4 hours ago
 
 | 
parent
 | 
next
 
[–]

I also have both randomly generated, unguessable emails for 2 DD accounts. No notification on either, no in app notification, both show up on HIBP

reply

mancerayder
 
4 hours ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

What automation or just mechanisms do you use to manage multiple emails and accounts? I recently started making non Gmail accounts, but already it's a struggle remembering what mails have gone where when. I have several 10 year old gmail messes with all my personal information. I wouldn't even know how to begin to fix that, much less protect already exposed information. It feels hopeless.

reply

4chandaily
 
4 hours ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

Short answer: I own a bunch of domains and use keepassxc.

longer answer: when someone asks me for an email address, I note two things about the asking party and give them those two words @ one of my domains. (eg: amazon.com could be something like "bigforest@example.com" or "tallwomen@example.com" or "archerystore@example.com" - it just has to be something I would connect to the party were I to see it again). That becomes the login associated with that account. If I ever get spam to that address, I consider it burned, and it is trivial to forward all future mail to spam. a password manager (like keepassxc) remembers all of the email/password/domain combinations, and I just use that to log in. When a breach like this happens, I burn the addresses and move on with my life. If I need to resubscribe to a company that sold/lost/gave away my details, for whatever reason, I add a number to the end of the email address I give them to remind me later they are bad actors.

reply

stvltvs
 
3 hours ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

I have two inboxes, one <johndoe@example.com> that I give out to people I know and to my employer, and the other <john@example.com> I use plus addressing with and give out to everyone else.

For Amazon, I would use <john+amazon@example.com>. This is super quick, requires no setup on my email host, and makes it obvious who I gave the address to.I automatically mark anything that comes directly to <john@example.com> as spam in case anyone tries to get smart and strip the plus part of the address off.For places that think plus addresses are invalid, I evaluate whether it's worth the time to create a new address like <amazon@example.com> that forwards to <john@example.com>. Often it isn't, and I don't bother to sign up.

reply

sam1r
 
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

I do something like this as well. Wildcard forwarding setup with my domain.

It’s pretty fun to just come up with something on the fly.And then later you’ll have to mark it as spam or not.

reply

PennRobotics
 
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

Fastmail has masked email addresses, where they generate a random address redirected to your main email, you can then filter messages that were sent to that address plus enter an associated label/description so you remember why you originally created the masked address.

They also provide aliases; same concept as masked addresses, but you explicitly provide the address and have finer-grained control over how to handle the messages.With these, nobody should know your actual email address unless you've provided it to them directly, and you can disable a leaked alias if it becomes annoying.Couple this with a password manager, and you shouldn't need to remember login information for most sites anymore.

reply

bborrez
 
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

I use StartMail. For each email account, they let you create an unlimited number of "aliases." An alias is simply another email address whose emails are sent into your inbox. (You are provided with, and only need, one account and one inbox.) I filter the emails my aliases receive into folders named for wherever I used each alias. Let's say one of my aliases is amazonshopper1, which I provided to Amazon. I have a folder named Amazon amazonshopper1.

There are lots of email services that offer aliases. I like StartMail because they have a very basic, simple UI, and they don't limit the number of aliases you can create. Fastmail is another service and seems really popular here on HN. They have lots of powerful filtering and customization options. Last I heard, FastMail lets you have around 600 aliases (I have about half that much, but the number grows every month).

reply

zf00002
 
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

I have my domains with Cloudflare, you can do it manually in their panel. You can also setup API access and have your own app manage it. I had AI write one for me.

reply

kugelblitz
 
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

Use a password manager, a mail provider that can handle catch-all email addresses and to go one step further, buy a domain for non-critical things, e.g. coolemailbox12.com

Something like bitwarden can generate random users with a domain. So you could very easily generate an account login / password such as:login: glwvak27@coolemailbox12.compassword: iwyobv95d9a9bmrn951c0m9zwf

reply

TheDong
 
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

Don't use gmail.

It's easy enough to run your own email server, and then you can make it so "*@mydomain.com" all goes to one inbox by default with a catchall setup.First, just buy a block of ipv4 addresses (they're not super expensive right now, under $10k for a clean /24).Second, get a server and router in a colo (also not super bad, typically under $300/mo). Setup BGP etc etc.Third, install your email server of choice, setup the catchall, setup SPF and DKIM and DMARC, and use the email regularly for about 2 years without sending any spam so you build a reputation and stop ending up in other people's spam folder sometimes.Easy.Or buy a domain and pay for fastmail, they support configuring a catchall and are quite reasonable.Once you've done that, you can just give out "doordash12345@mydomain.com" to doordash, know you'll get email to "*@mydomain.com", and bam done.

reply

rheisen_
 
3 hours ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

Only on HN would someone suggest casually dropping over 10 grand on an ipv4 namespace, then spending hundreds of dollars a month for servers, and finally committing to hours of self configuration and maintenance all in order to self host a service most can get for free or under $20/mo for the privacy conscious. Gotta be the definition of over engineering

reply

kay_o
 
3 hours ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

I think this is a Dropbox joke

reply

kay_o
 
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

I don't have automation, Doordash allows more than one account signed in at a time.

I have one for work and one for personal, the personal is a random (as in literal random characters) apple email, provisioned by apple

reply

abawany
 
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

I've been using the Firefox Relay service and have been happy with it. Its filters for disabling "promos" while allowing transaction-related emails to come through has been great.

reply

puffybuf
 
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

I own domains and just use catch-all to redirect to a single address. You can also make a gmail and add +doordash to the end of the name. Mygmail+doordash@gmail.com. Apple lets you make fake email redirects but I prefer to keep my own db

reply

pkilgore
 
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

1password + fastmail.

Its a pain to leave Gmail, but I forward it to a new dedicated alias and treat that inbound like a quarantine folder.

reply

SoftTalker
 
2 hours ago
 
 | 
parent
 | 
prev
 | 
next
 
[–]

I rarely get notified by email about these things. In my experience the usual notification is a form letter in the postal mail, clearly this is farmed out to a printing/bulk mail service provider. Since this is obviously costly I had assumed the law required postal mail notification.

reply

root_axis
 
4 hours ago
 
 | 
prev
 | 
next
 
[–]

Absolutely crazy that these types of data breaches have zero consequences. The fact that they have your name, email, and physical address is seriously alarming - I know this is nothing new, but this kind of thing is a real threat if you have stalkers or other types of people trying to target you.

reply

Hnrobert42
 
2 hours ago
 
 | 
parent
 | 
next
 
[–]

> The fact that they have your name, email, and physical address is seriously alarming

Is it alarming? (not trolling. genuine question.)My DD name is Enigo Montoya. If I was being stalked I would have burner email addresses. And/or I wouldn't use delivery services.I'm not minimizing the risk to victims. I just imagine few of those facing real risks are predicating their safety on DD never getting breached.

reply

AyyEye
 
54 minutes ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

I have a family member that got rape threats. They called them by both their real name and a throwaway they sometimes use "we'll find out which name it is". so they used a combo of leaked data and public records. When they (family) hung up on them (assholes) they messaged repeatedly saying if they didn't play along they were going to get swatted. The police weren't even interested in taking a report "I'll tell the night shift your address but we don't just kick in doors for fun"... Yes you get tricked into it! That's the entire point. What about if they do it next week/month when you've forgotten? It was a nervous week and they had to bring the kids to a different family member's house to avoid traumatizing them should the assholes follow through.

reply

alex1138
 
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

Okay. Now what of people who use their real names?

HN is full of this. "Is this surprising?" "Is this alarming?" "I don't see what <company> did illegally here?"

reply

yunesj
 
2 hours ago
 
 | 
parent
 | 
prev
 | 
next
 
[–]

If consumers cared about privacy, they could stop using companies that get breached, and insist on using companies with security practices or privacy guarantees.

But they don’t care and don’t want to pay for it. You shouldn’t force companies to secure their systems if it’s not something their customers want.IMO, the best and most ethical thing you can do is educate people on why security and privacy are important, and create businesses that give people safer options.

reply

privacyishuman
 
2 hours ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

Customers do want it, they just don't know they want it.

People don't understand the second third order effects. That doesn't mean they shouldn't be protected.Unfortunately for convenience, the best thing to do is just minimize data, not trust a company to protect it better. Email aliases, fake name. Definitely no ID or Social Security number. Not because the feds are after you, but because you don't want to get your bank account hacked.

reply

notnullorvoid
 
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

It's obviously something customers want, they expect all companies to keep data private and secure. However there's not really any way for them to verify that. Security breaches can happen to even the most secure companies, and we won't know until after it happens how the companies will respond. Doordash seems to be responding very poorly.

reply

yunesj
 
5 minutes ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

> There's not really any way for them to verify that.

Customers can very easily look at the DoorDash contract and see that does not have guarantees to publish independent security audits, notify users of breaches, or compensate affected customers.I care about security and privacy, and Imightpay an extra $5 for food delivery from a company with good security practices. I just think most people don't care and we shouldn't make them pay $$ for a guarantee they don't want to pay for.

reply

ted_bunny
 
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

This is an "If only everyone would just..." solution. Everyone will not just. The problem should be addressed at a bottleneck, as far upstream of everyone just-ing as possible.

reply

shiandow
 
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

At this point you could permanently stop using every company that was breached and still end up in multiple breaches.

reply

red-iron-pine
 
19 minutes ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

like literally, today, stop using the internet entirely. not one more byte of it.

your data could still be breached like a mofo, multiple times.and that would be true if you stopped using the internet 5 years ago. your 4 year old kid, who never used a tablet, is now profiled in pictures by facebook and google.

reply

x0x0
 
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

> 
If consumers cared about privacy, they could stop using companies that get breached, and insist on using companies with security practices or privacy guarantees.

Right, because I notably have a choice about which credit reporting agency is used. And three delivery companies exist: competition abounds.

reply

basch
 
2 hours ago
 
 | 
parent
 | 
prev
 | 
next
 
[–]

What do you do, make attacked businesses pay into an insurance fund in perpetuity?

Having stacked credit monitoring that lasts a year or two is worthless. What do i do with 20 subscriptions to the same service through 2028?The state Attorney Generals should be pooling all the resources that companies put towards restitution, reparation, compensation, and letting people pick from a marketplace of providers. Once youre in the club, youre in for life, which at this point is everybody born young enough to not have an email address.

reply

howmayiannoyyou
 
4 hours ago
 
 | 
parent
 | 
prev
 | 
next
 
[–]

This is how Congress wants it, because its how lobbyist working for tech want it. Tort law did a great job cleaning up products liability, and could do the same for IT security and as a byproduct, US national security. But, it requires attention voters won't give and priorities big tech won't reshuffle.

reply

GJim
 
3 hours ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

Sad to see a genuine an sincere statement of your opinion (not to mention one I agree with!) has been drive-by downvoted by somebody who could not be bothered to type a rubuttal to your argument.

The US tech industry (lead by some unsavoury people) have a lot of political clout. For one thing, this is holding back the adoption of decent privacy and data protection law in the USA.

reply

mihaaly
 
4 hours ago
 
 | 
parent
 | 
prev
 | 
next
 
[–]

I believe you talk about other kind of consequences, but one is that when a 'thing' (some call themselves service) ask for account creation or any kind of personal data more and more people just turn around. The probably decades old of sloppy and ignorant - or outright arrogant and offensive - behaviour have consequences for the whole ... lets call them industry.

reply

root_axis
 
3 hours ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

In practical terms that's not really the case, especially for monopoly platforms like DoorDash. That's the reason why the breach has 300m records in the first place.

reply

rafram
 
1 hour ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

There’s no monopoly. But delivery apps offer good sign-up promos, so there’s an incentive to sign up for all of them.

reply

yunwal
 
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

Genuine question: what does DoorDash have a monopoly on? I can name maybe 30 competitors to their main line of business.

reply

root_axis
 
1 hour ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

Ok, monopoly is a bit harsh, they "only" control like 70% of the market, but the point is they are overwhelmingly dominant.

reply

Hnrobert42
 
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

I mean, even if it wasn't a monopoly, it's hard to deliver to a physical address without the physical address. And most people want the convenience of it being saved to their account.

reply

jghn
 
4 hours ago
 
 | 
parent
 | 
prev
 | 
next
 
[–]

It would never happen cuz oligarchy, but it'd be real nice if laws could get passed putting real teeth into this. If companies started paying severe fines for data leakage like this, it'd go a long way.

reply

apercu
 
4 hours ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

Yea, maybe they wouldn’t all lay off their security staff if there were actual consequences.

reply

Kd368
 
5 hours ago
 
 | 
prev
 | 
next
 
[–]

I also own a restaurant and they did send out on the 3rd

Extract of the email is below. Also DoorDash acquired Sevenrooms which is the reservation platform that many use - not sure if that is also affected.Email:Valued Partner,A recent cybersecurity incident at DoorDash involved some information connected to your business.What it means for youWhat happenedIn November, we discovered that unauthorized actors used AI tools to gain access to information about our users. We shut down the unauthorized access, launched an investigation, and quickly patched the affected systems.What we're doingWe're taking steps to prevent this from happening again, including strengthening our defenses with the assistance of outside experts and expanding our use of AI to find and fix vulnerabilities. We’ve also reported this incident to law enforcement.

reply

ChrisMarshallNY
 
4 hours ago
 
 | 
parent
 | 
next
 
[–]

Is that all it said?

It seems a bit ...sparse.

reply

alibarber
 
4 hours ago
 
 | 
parent
 | 
prev
 | 
next
 
[–]

Ah so it wasn't their fault - it was the AI that did it!

Worry not, AI will for sure fix it.

reply

sorokod
 
3 hours ago
 
 | 
parent
 | 
prev
 | 
next
 
[–]

"AI ate my homework" is rapidly replacing "Foreign state actor ate my homework"

reply

jen_h
 
4 hours ago
 
 | 
prev
 | 
next
 
[–]

No notification, US citizen.

It also doesn’t appear to be possible to find all historical orders to understand the extent of the data they have, app stalls on scroll down, and many older orders’ now-closed restaurant names have been changed (a few like “Graveyard *DO NOT USE*”).You could try to practice data hygiene and delete addresses after orders, but that’s pretty useless as the orders and invoices still exist. This data isreallysensitive, hospitals when you sent food to nurses, family members, random hotels and rentals, your home and gate codes…

reply

dejaydev
 
1 hour ago
 
 | 
prev
 | 
next
 
[–]

Adding that like others, I also did not receive a notice from DoorDash as a California resident. If not for the HIBP notification I would have not known about this breach or my involvement in it.

reply

tmyrden
 
4 hours ago
 
 | 
prev
 | 
next
 
[–]

I was notified December 3rd. Email titled: “Important notice about your DoorDash information”

reply

TheDong
 
4 hours ago
 
 | 
parent
 | 
next
 
[–]

What legal jurisdiction are you in, i.e. are you in the EU or a US state with particularly strong legal protection that would require doordash to notify you?

I got no notification for my account with a US address.

reply

macintux
 
4 hours ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

Looks like Canada based on comment history.

reply

HnUser12
 
3 hours ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

I am in Canada and have no email but HIBP lists my email.

reply

neilk
 
4 hours ago
 
 | 
parent
 | 
prev
 | 
next
 
[–]

I suggest this should be upvoted for everyone who also received it.

reply

donohoe
 
5 hours ago
 
 | 
prev
 | 
next
 
[–]

Same. No comms from DoorDash. Had no idea until now.

reply

flanbiscuit
 
2 hours ago
 
 | 
prev
 | 
next
 
[–]

I just checked HIBP and I was part of that data breach. I have not received a notice from DoorDash, nor from HIBP. I've definitely signed up for notifications from HIBP and received them in the past.

I'm also part of 25 other data breaches so it looks like it's nothing new that wasn't already out there. I already use a password manager with strong individual passwords. I have all my credit frozen at the 3 credit agencies. I've setup passcodes at my cell service provider. The thing I worry about most now is someone using all of this knowledge to say they are me and gain access to my account (social engineering).

reply

simbleau
 
37 minutes ago
 
 | 
prev
 | 
next
 
[–]

I received the email from Have I Been Pwned as well and got no notification from Doordash.

reply

SamWhited
 
2 hours ago
 
 | 
prev
 | 
next
 
[–]

Got a notification from the Mozilla Breach Monitor, did not get a notification from DoorDash. Also don't have a DoorDash account, so no idea what that's about. I assume I tried it once when they first started up, deleted my account, and they didn't bother to actually remove my information.

reply

nan60
 
4 hours ago
 
 | 
prev
 | 
next
 
[–]

Same here. HIBP has my email in their database and no email from DoorDash. And its clearly not just me.

reply

pjsg
 
2 hours ago
 
 | 
prev
 | 
next
 
[–]

I use dedicated email addresses for websites, but some many have now been breached that HIBP wants to charge me to see which ones were in each breach. Checking 'likely' addresses that I would have used reveals nothing. I suspect that DoorDash got my email from somewhere else....

reply

ChanchalPathak
 
2 hours ago
 
 | 
prev
 | 
next
 
[–]

Yes I was, I got an email. I see there are many data breaches in the past few months not just doordash but many other software as well, I keep getting emails about data breach and compromised personal information

reply

dbliss
 
5 hours ago
 
 | 
prev
 | 
next
 
[–]

The first thing I did when I saw the email from Have I been Pwned was look for any comms from door dash about this as well. I have not found any emails related to it from them. I suspect the "as required" is doing some heavy lifting?

reply

Barbing
 
4 hours ago
 
 | 
prev
 | 
next
 
[–]

I technically have an account, but haven't used it in a long time. Although I wasn't notified by DoorDash, I wasn't notified by HIBP either.

reply

chopete3
 
3 hours ago
 
 | 
prev
 | 
next
 
[–]

The companies have the policies that use max allowed time for notifications.

HIPAA itself has 60 days after the investigation is complete.California or similar states have 30 days limit, again after the investigation is complete.They are likely using the max investigation time to delay the eventual notification time.

reply

dgrin91
 
5 hours ago
 
 | 
prev
 | 
next
 
[–]

I had the same thought and have not recieved anything from doordash directly

reply

al_borland
 
5 hours ago
 
 | 
prev
 | 
next
 
[–]

Same here. I assumed I wasn’t involved, because I didn’t hear from them, but I just checked Have I Been Pwned and I’m in there.

I wonder if this is more incompetence within DoorDash or a deliberate.

reply

privacyishuman
 
2 hours ago
 
 | 
prev
 | 
next
 
[–]

The main leak of most breaches is your email address. So you should use email aliasing. Not talked enough about.

It's as essential as a pw manager in my opinion.

reply

MoisterOysterMu
 
2 hours ago
 
 | 
prev
 | 
next
 
[–]

I've not been notified yet though I've had accounts through both personal and company accounts.

reply

danayfm
 
3 hours ago
 
 | 
prev
 | 
next
 
[–]

Back on July 22, 2026 I had an unauthorized access to my DoorDash account in an email and account that is barely used, with a unique password. I assumed back then that account had been compromised. Why is it disclosed now?

reply

johnshahbazian
 
1 hour ago
 
 | 
prev
 | 
next
 
[–]

No, I haven't received anything

reply

ghastmaster
 
1 hour ago
 
 | 
prev
 | 
next
 
[–]

I was not notified and I have two accounts listed in HIBP.

reply

baby_souffle
 
4 hours ago
 
 | 
prev
 | 
next
 
[–]

I was wondering the same thing. I don’t have any notifications from them, just HIBP. My account was dormant, though. Perhaps they only notified people with recent activity?

reply

hougaard
 
3 hours ago
 
 | 
prev
 | 
next
 
[–]

Got noticed from 
https://haveibeenpwned.com/

reply

ljosa
 
3 hours ago
 
 | 
prev
 | 
next
 
[–]

I was notified by haveibeenpawned but not by DoorDash. What’s interesting is that I have never used DoorDash.

reply

nicce
 
3 hours ago
 
 | 
parent
 | 
next
 
[–]

Have you used Wolt for example, very curios if this exposed Wolt accounts as well.

reply

ljosa
 
3 hours ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

No. Neither has any coverage where I live.

reply

jandrese
 
2 hours ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

I have hundreds of accounts on services that don't do proper email validation thanks to my email appearing in a data breach sometime in the past and bots on the Internet that sign up for every service under the sun using the data from whatever breach it was. It can be interesting to do an account recovery on those services from time to time to see what the bots are up to. Even more interesting that whatever the data breach was it apparently didn't include my name so they are always making up crazy stuff to put in the name field.

One interesting thing is how the bots will be focused on specific things for a few weeks at a time and then go quiet for awhile. At one point my email was petitioning the White House like crazy to oppose gay marriage. Then it was signing up for test drives of vehicles at car dealerships all over the country. Then it was joining so many random dating sites and responding to messages. It signed up for what seemed like every single politicians mailing list at one point, that was a real nightmare to undo. Later it was making reservations at restaurants all across Europe. It's kind of shocking how much you can apparently do without ever having to verify the email address given how I can't ever seem to use it for anything before going through the whole verification step.

reply

loremm
 
3 hours ago
 
 | 
prev
 | 
next
 
[–]

No email from me, for a custom per-domain email address. Also mine was for caviar, acquired by doordash

reply

jblakey
 
3 hours ago
 
 | 
prev
 | 
next
 
[–]

When are we going to start holding companies financially responsible for failing to secure user data?

reply

lkbm
 
1 hour ago
 
 | 
parent
 | 
next
 
[–]

You might not think the penalties are sufficient, but they're clearly being held responsible: 
https://www.infosecurity-magazine.com/news-features/biggest-...

reply

jacob_rezi
 
4 hours ago
 
 | 
prev
 | 
next
 
[–]

There are more AI-driven breach attempts recently. Is there anything written/noted on the increased frequency of these attacks?

reply

zyntlox
 
3 hours ago
 
 | 
prev
 | 
next
 
[–]

Data leaked, phishing incoming. If you use it, stay alert they've got your address.

reply

mrmuagi
 
1 hour ago
 
 | 
prev
 | 
next
 
[–]

No notification over here in Canada.

reply

radicality
 
4 hours ago
 
 | 
prev
 | 
next
 
[–]

Was thinking same thing when I read the HIBP email yesterday, also no comms from DoorDash for me

reply

magneticnorth
 
5 hours ago
 
 | 
prev
 | 
next
 
[–]

I just checked HIBP and my email history and I also was affected but not contacted by DoorDash.

reply

zacharytamas
 
4 hours ago
 
 | 
prev
 | 
next
 
[–]

No comms from DoorDash here. I learned about it from an IT slack channel.

reply

a13n
 
5 hours ago
 
 | 
prev
 | 
next
 
[–]

"DoorDash has directly notified affected users as required”

“As required” is doing some very heavy lifting here. Their position is likely that they were not legally required to notify most of those 274M users.Could also be read “where required”. Definitely written by a lawyer.Probably trying to minimize the potential cost of a class action by minimizing awareness.

reply

y-c-o-m-b
 
38 minutes ago
 
 | 
prev
 | 
next
 
[–]

It shows breached in haveibeenpwned, but I received no email from DoorDash on it.

It changes nothing though, as I've been breached more times than Bonnie Blue by now.My health info was probably the most valuable and they got that a few times thanks to the various health insurance companies suffering from a breach. Then Equifax got breached and there went my credit history too.

reply

devy
 
2 hours ago
 
 | 
prev
 | 
next
 
[–]

DoorDash doesn't currently have a CTO role. DoorDash does not currently have a Chief Technology Officer (CTO). Co-founder Andy Fang originally served as DoorDash's CTO from May 2013 until February 2019. Since stepping down from that title, the company has not appointed a replacement CTO; instead, its technical leadership is split across other senior roles:
- Andy Fang (Co-Founder & Head of LaunchPad): After serving as Head of Consumer Engineering until November 2022, Fang transitioned to leading LaunchPad, DoorDash’s internal team focused on building new software products.
- Ryan Sokol (Vice President of Engineering): Leads DoorDash's core engineering organization and functions.
- Stanley Tang (Co-Founder & Head of DoorDash Labs): Oversees DoorDash's internal robotics, AI, and autonomous delivery initiatives.

They do have a CISO equivalent role oversees cybersecurity through its Vice President & Chief Security Officer (CSO), Suha Can. However, the guy's LinkedIn recent post a month ago was about drone hacking.Yes, my PII was leaked according to HIBP in the November 2026 DoorDash breach. And no, they did not notify me as of today.

reply

jaredandrews
 
2 hours ago
 
 | 
prev
 | 
next
 
[–]

Same situation here, got it from "Have I Been Pwned" but no DoorDash contact. Funny enough I cancelled my account with DoorDash over a year ago due to their political spending decisions. I had to call them to get the account cancelled. I guess they didn't entirely delete my information hmmmmm.

reply

tobinfricke
 
1 hour ago
 
 | 
prev
 | 
next
 
[–]

Maybe I was, maybe I wasn't -- notifications about data breaches are just a sort of background radiation these days.

reply

withinrafael
 
1 hour ago
 
 | 
prev
 | 
next
 
[–]

No notification until HIBP email came in. Go get 'em.

reply

ethin
 
4 hours ago
 
 | 
prev
 | 
next
 
[–]

That's funny, I have received absolutely no notification. I can't wait to join the class-action that is (hopefully) coming! Because let's face it, however the breach happened should probably not have been feasible in the first place.

reply

vavkamil
 
1 hour ago
 
 | 
prev
 | 
next
 
[–]

It's crazy to me that these companies keep repeating: "We leaked all your PII, like email, home address, phone number and all your habits and history of what you do. But all is good, since payment info and passwords were not accessed."

Like, ffs, I can rotate my password and credit card in 20 seconds, but I can’t change my phone number or home address.

reply

zug_zug
 
4 hours ago
 
 | 
prev
 | 
next
 
[–]

No doordash did NOT notify me.

Yes my email is in the HIBP list for doordash.

reply

medbar
 
3 hours ago
 
 | 
prev
 | 
next
 
[–]

Nothing in my inbox besides HIBP.

reply

ta988
 
5 hours ago
 
 | 
prev
 | 
next
 
[–]

Nope on neither of the two accounts I had in the breach.

reply

RyJones
 
5 hours ago
 
 | 
prev
 | 
next
 
[–]

I got the note from HIBP, nothing from door dash

reply

xyst
 
1 hour ago
 
 | 
prev
 | 
next
 
[–]

I haven’t used DoorDash in a long time (since the covid pandemic), and have long since deleted their app.

But it’s likely they notified users via an app notification or very small banner. Most likely dismissed immediately by most users. This coincidentally leaves no paper trail like an email notification.Like you, I was only notified via email in via a third party service, HIBP. Since I own the domain and generate service specific emails, HIBP immediately notifies for _any_ email address for my domain if found in a hacked db.

reply

yoru-sulfur
 
3 hours ago
 
 | 
prev
 | 
next
 
[–]

No, I was not notified

reply

nijave
 
5 hours ago
 
 | 
prev
 | 
next
 
[–]

>users as required

Probably some weasel wording here. I'm not sure there's anything requiring them to contact U.S. users (EU would be required under GDPR)Got HIBP but no DD email.

reply

newterminus
 
3 hours ago
 
 | 
prev
 | 
next
 
[–]

i notified doordash of their issues november 21st

reply

Catloafdev
 
3 hours ago
 
 | 
prev
 | 
next
 
[–]

No email here.

reply

spike021
 
4 hours ago
 
 | 
prev
 | 
next
 
[–]

No notification here.

reply

nekusar
 
4 hours ago
 
 | 
prev
 | 
next
 
[–]

This is why I download breaches against my accounts, my SO, and friends. I want to see what the attackers already see, so we can plan better, close accounts, or other safeguards.

I'm aware of the gray nature of that. I'm not using it to attack people, so I honestly don't care about the questionable ethics of it. The attackers already do this, AND are harming people. I have a right at minimum to defend myself, family, and friends.

reply

lofaszvanitt
 
4 hours ago
 
 | 
prev
 | 
next
 
[–]

It's more like DoorTrash, they dngaf about security.

reply

throwitaway222
 
3 hours ago
 
 | 
prev
 | 
next
 
[–]

So at this point we simply have blatant disregard for laws in this country. What are we doing?

reply

pkilgore
 
3 hours ago
 
 | 
prev
 | 
next
 
[–]

No for both accounts/emails I use with doordash.

This was a huge fuckup.

reply

AndrewKemendo
 
5 hours ago
 
 | 
prev
 | 
next
 
[–]

This was posted last week:

https://help.doordash.com/en-us/dashers/article/dx-november-...—————How do I know if I was impacted by this incident?DoorDash has directly notified affected users as required, published information about the incident on our website, and set up a dedicated call center to answer questions from users.———————-If they didn’t actually do that then they could face a class action

reply

jamesdwilson
 
5 hours ago
 
 | 
parent
 | 
next
 
[–]

But what about this part? "DoorDash has directly notified affected users as required,"

I am open to being wrong here but, ... they didn't contact me and many others it seems. That AND clause is seemingly a problem in that sentence. I don't know.

reply

AndrewKemendo
 
4 hours ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

Yeah I think that’s the main question here, poor communication from DD at best, and a class action lawsuit at worst

reply

ethin
 
4 hours ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

"Poor communication"? Comon, this isn't some two-person company or something. DD knew exactly what it was doing when they wrote that part of that sentence and I will consider it malice that they didn't just notify all affected customers, as they should and as any reasonable entity would do if they suffered a breach this bad. No, they notified all affected customers "as required". Which is just them saying "we're too lazy to inform anybody unless we risk astronomical fines if we don't". Which, ironically, could open them up to a class-action or worse!

reply

bryceneal
 
4 hours ago
 
 | 
prev
 | 
next
 
[–]

Nope

reply

selimthegrim
 
5 hours ago
 
 | 
prev
 | 
next
 
[–]

Nope.

reply

npc99
 
5 hours ago
 
 | 
prev
 | 
next
 
[–]

I did not

reply

stronglikedan
 
4 hours ago
 
 | 
prev
 | 
next
 
[–]

Honestly this is all so exhausting. I don't even bother to check anymore. When I got to HIBP and even XKCD has leaked my email, what's even the point any longer? My permanent posture moving forward is "I'm constantly pwned".

reply

VLM
 
4 hours ago
 
 | 
parent
 | 
next
 
[–]

There was a VERY short era post landline and pre-AI where people were not constantly pwned.

Until at least 2010 everyone had a landline and they sold contact lists of names and numbers. Also they published a "phone book" which is probably hard to understand for younger than gen-x people but its more or less a printed high school yearbook with less pictures and more phone numbers and everyone in the city not just high schoolers. In the old days about a century ago they published "city directories" that did not always contain phone numbers so I wonder where the data came from.Anyway my point is for young people "all your data is public" is new, but for anyone over, 40 to 50, this is merely business as usual.

reply

Bender
 
5 hours ago
 
 | 
prev
 | 
next
 
[–]

I am not a DoorDash user and I am entirely guessing but if they are notifying 274M users, that is a lot of emails by any standard or metric. Even if they are using multiple email campaign providers that 
could
 take a while to send. If there is nothing in your spam folder find out when they purportedly started notifying people. If someone did receive an email it might be interesting to look at the headers and see who they are using to send out the messages.

reply

chuckadams
 
4 hours ago
 
 | 
parent
 | 
next
 
[–]

They could push a notification through the app. They obviously wouldn't want to, but in my fantasy universe it could be ordered by a judge.

reply

notnullorvoid
 
2 hours ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

That shouldn't qualify as adequate exposer notification. For one the app is buggy so you might not even see the full text of the notification. There's also no record on the customer side like with email, users can't go back to review the message or forward it to a lawyer.

reply

jamesdwilson
 
5 hours ago
 
 | 
parent
 | 
prev
 | 
next
 
[–]

That's fair, but the verbiage was they already contacted affected users. and yes I checked my spam folder too.

reply

Bender
 
5 hours ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

I am not a lawyer so perhaps a lawyer can correct me on this but it is my understanding that a company can say they have notified the customers if the email campaign jobs have been queued up, kicked off. It does not mean all 274M users have received or read the email. It would be problematic if they had to confirm all 274M people read the email as many people block tracking signals.

reply

k4rli
 
5 hours ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

email's read receipt != mailer's delivery status itself

They can be *unread*, but most importantly they need to be *delivered*.

reply

xnorswap
 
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

Do you work for DoorDash or a company hired by them?

You're deliberately introducing uncertainty around "read-receipts" that no-one even suggested.

reply

Bender
 
5 hours ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

Do you work for DoorDash or a company hired by them?

No, I have built and managed large email campaign infrastructure and had to chase down delivery issues with many ISP's and platforms.I fully expect people will not like my comments.

reply

prmoustache
 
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

From ehat I understand no email provider guarantee all emails will end up in your inbox or spam folder.

reply

Barbing
 
4 hours ago
 
 | 
root
 | 
parent
 | 
next
 
[–]

Tangential:

Gmail helps class action notifications end up in your spam folder. One reason to check spam, I suppose.

reply

stronglikedan
 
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

> already contacted affected users

That's PR verbiage for "we pushed the button to queue the notifications".

reply

proxyscore
 
4 hours ago
 
 | 
prev
 
[–]

No notification here , first and foremost because I never use them. I cook my food or go eat out, because I want good food. I know, terribly old fashioned.

reply

fortran77
 
4 hours ago
 
 | 
parent
 
[–]

I don’t understand your point.

reply

gdulli
 
3 hours ago
 
 | 
root
 | 
parent
 
[–]

We get the world we deserve?

reply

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