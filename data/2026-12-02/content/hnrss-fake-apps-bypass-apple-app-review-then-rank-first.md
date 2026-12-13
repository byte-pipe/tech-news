---
title: Fake Apps Bypass Apple App Review, Then Rank First as Apple Ads | Hussein Saleh
url: https://husseinsaleh.com/2026/12/01/fake-meta-ads-manager-apps-pass-app-store-review-apple-ads/
site_name: hnrss
content_file: hnrss-fake-apps-bypass-apple-app-review-then-rank-first
fetched_at: '2026-12-02T08:50:24.705921'
original_url: https://husseinsaleh.com/2026/12/01/fake-meta-ads-manager-apps-pass-app-store-review-apple-ads/
date: '2026-12-01'
published_date: '2026-12-01T13:45:00+02:00'
description: Fake apps pass Apple's App Review as harmless tools, then a remote switch turns them into Meta Ads Manager. 19 apps in 12 days, two paid Apple Ads above the real app.
tags:
- hackernews
- hnrss
---

Investigations
 
13 min read
 

# 19 Fake Meta Ads Manager Apps Passed App Store Review in 12 Days. Apple Sold Two of Them Its Top Ad Slot

 
* AuthorHussein
* PublishedDecember 1, 2026
* 0commentsJoin the Conversation
 
 
 
 
 
 
 
 

Apple reviews every app before it reaches the App Store. That review is the reason people trust what they download. But review happens once, and an app can show the reviewer one thing and everyone else something else. The attacker decides which.

On November 30, 2026 I searched the App Store for"ads manager". The first result, markedAd, was not Meta's app. It wasAdCampaign Analytics, a two-week-old app with no ratings, an icon that looks like Meta's, and a developer account in an individual's name. Meta's real Ads Manager and Business Suite came after it. The next day a different fake app held the same paid slot.

Apple approved these apps as a quotes tool, a shop ledger and an audience map. When you open one, it becomes"Meta Ads Manager", opens Facebook's real login inside the app, and takes your logged-in session.

I reported this exact scheme to Apple inJuly 2025(reportOE110287657691), with samples, hashes, network captures and recordings. Apple removed the apps one at a time and closed the report as out of scope. Sixteen months later there are19 new ones, released in 12 days, and Apple is selling them its top search ad slot.

App Store search, November 30, 2026, 11:29. The paid "Ad" slot goes to AdCampaign Analytics, above Meta's own apps.

## Summary

* The flaw:Apple's App Review sees only what the attacker lets it see. Each app carries a harmless decoy for review and a hidden part that a switch on the attacker's side turns on after approval. No update, nothing new to review.
* The ad problem:two of these apps bought Apple's paid Search Ad slot for "ads manager" on two days in a row, placing themabove Meta's real app, with a lookalike icon and the brand's name in the title. The same happened in 2025.
* What they take:the apps open the real facebook.com login inside their own browser, so they can read Facebook's session cookies. All three I downloaded contain those cookie names (c_user,xs,datr…) and storage keys likesaved_fb_c_user. Two-factor authentication doesn't help.
* What happens next:when I logged in to one with a Meta test account in 2025, its ad account and business portfolio vanished within two to four hours, and posts promoting dangerous organizations appeared under my name.
* Proof of the switch:with airplane mode on, one of the apps works as a harmless business tool. Seconds after going online, the same app turns into Meta Ads Manager. Recorded December 1, 2026.
* The scale:19 apps in 12 days, November 18–30, 2026, from 19 different developer accounts.
* Not only Meta:nothing in the method is specific to Facebook. The same decoy, switch and in-app login work for any company whose customers log in.
* Apple knew:I reported it on July 19, 2025. Apple's rules already forbid hidden features and misleading ads, and on October 16, 2026 Apple made the hidden-features rule stricter, six weeks before this wave.

## The flaw: the attacker decides what App Review sees

Each app istwo apps in one:

1. The decoy, a real, working, harmless app. In 2025 it was a notepad, a map or a wallet. In 2026 it's a "sample workspace" sales, catalog or gift-card dashboard filled with placeholder data. This is what the App Store screenshots and description show, and what Apple's reviewer sees.
2. The hidden part:the Meta splash screen, the "Log in with Facebook" screen and the in-app browser that loads facebook.com.

A switch on the attacker's side decides which one opens.

* During review the switch is off.The reviewer gets a plain business tool with no Facebook and no login, and approves it.
* After approval the attacker turns it on.From then on, people who open the app get the Meta screens and the Facebook login, while the App Store page still shows the decoy.
* The app itself never changes.No update is submitted, so there is nothing new for Apple to review. The switch can be turned off again whenever someone looks closer.

That's why the listing and the app don't match at all.

I watched the switch happen.In July 2025 I checked the App Store every day for a week for new apps from this group. When a new one appeared, I downloaded it within a few hours of it going live. When I opened it, it was a plainnotepad, a working app with nothing about Facebook. I left it installed and didn't update it.The next day I opened the same app again, and it was a fake "Meta Business Suite" asking me to log in with Facebook.Same app, same version, no update in between. Only the attacker's switch had changed. I recorded this and sent the recordings to Apple on July 25, 2025.

I tested it again today, offline.On December 1, 2026 I opened another of the apps,Ads Manager Offer Lap(developer shown:RECHELLE MARFORI), withairplane mode on. It worked as a normal business tool: offers, price scenarios, stock, a decision journal, all filled with demo data. That is the version a reviewer would see if the switch is off. Then I turned airplane mode off. A few seconds later the same app, with no update, became"Meta Ads Manager"and showed the Facebook login.

December 1, 2026, 16:51. Left: airplane mode on. Right: seconds after turning it off.

Screen recording: the app offline, airplane mode turned off, then the switch to the Meta login.

### Apple's own rules already forbid this

Apple's App Review Guidelines have banned hidden features for years. The version in force when I filed my report (June 9, 2025), guideline2.3.1(a):

"Don't include any hidden, dormant, or undocumented features in your app; your app's functionality should be clear to end users and App Review."

OnOctober 16, 2026Apple moved the rule into its own guideline,2.5.19, and made it stricter:

"Attempting to hide undocumented features in your app binary, such as through code obfuscation or other methods, is grounds for removal of your app from the App Store and termination of your developer account."

Six weeks later, between November 18 and 30, 19 apps built around a hidden Facebook login passed App Review, and Apple Search Ads put two of them first. A rule checked at submission can't catch a feature that's turned on afterwards. Enforcing it means watching what live apps actually do after approval.

### Why deleting apps doesn't stop it

The scheme doesn't live in any one app. It's a template plus a remote switch. When an app is removed, a new one appears under a new developer account, with a new name, icon and bundle ID and the same decoy-then-switch design. Removing apps takes care of each copy, but the gap in review that lets them through stays open.

## Then Apple Ads puts the fake app first

Getting past review is half of it. The other half is being found, and Apple sells that.

Anyone can bid on a search term in Apple's ad system. When a business owner types"ads manager"looking for Meta's app, the paid result appearsfirst, above the real one, in the same layout as a normal result. The only difference is a small blueAdlabel.

December 1, 2026, 10:46. Ads Manager Marketing Suit in Apple's paid "Ad" slot, above Meta Ads Manager.

Everything else is built to blend in:

* The iconcopies Meta's: a blue circle with a white arrow or chevron.
* The namestarts with "Ads Manager", the brand's own product name.
* The positionis above the official app, which most people tap without reading the developer name.

Apple's ownadvertising policies(last updated February 26, 2025) rule this out:

"1.4 … The inclusion or use of any other party's intellectual property, logo, graphic, artwork … must be properly licensed for use.""1.7 Ad content may not deceive users into providing personal information … under misleading or false pretenses …""1.8 Your app title, description, images, and previews on the App Store must accurately reflect the app's intent …"

An app titled "Ads Manager", with a Meta-style icon, listed as a quotes tool and opening a Facebook login, breaks all three. It still got the ad slot, twice in two days, and in 2025 as well.

## What the victim sees

The whole trick in three screens, from my December 1, 2026 recording.

On December 1, 2026 I installedAds Manager Marketing Suit(developer shown:Bochu Anantha Rao) from that paid ad on an iPad, and recorded the screen.

1. The App Store listing describes a wholesale quotes app.Its description begins:"Ads Manager Marketing Suit — Wholesale Quotes & Orders. Business Quote Flow is a practical business management application…"The screenshots show quote lists and catalogs. Nothing mentions Facebook or logging in.

The listing: "Business Quote Flow", wholesale quotes and orders.

2. On launch, it shows Meta Ads Manager.A white screen with Meta's logo and "Meta Ads Manager", then"Log in to Meta Ads Manager with Facebook"and a blueContinuebutton. Both screens are the app's own.

The first screen after launch.

The app's own "Log in with Facebook" screen.

3. Continue opens the real Facebook login, inside the app.A sheet slides up showing facebook.com's own login page: "You must log in first", email and password fields, "Meta © 2026". There isno address bar, and iOS doesnotshow its normal"[App] wants to use facebook.com to sign in"prompt.

Facebook's real login page, running inside the app's own browser.

The recording, shortened to the key moments: the paid ad, the listing, the install, the launch and the Facebook login:

Screen recording, December 1, 2026, 10:46–10:48: listing, install, launch, real Facebook login.

The victim logs in with their real password and real 2FA code, because itisFacebook. The app then seems not to work. They close it and move on. Nothing looked fake, so they have no reason to change their password.

## Why a real login page is worse than a fake one

A fake login page steals a password, and two-factor authentication often stops that. This scheme gets around 2FA:

* The page is the real facebook.com, so the password and the 2FA code work, and Facebook creates a fully logged-in session.
* That session lives in the app's own browser. An app that owns its browser can read every cookie in it, including Facebook'sc_user(the account ID) andxs(the session secret).
* Those two cookies are the session. Loaded into another browser, they open the account as the victim, 2FA already passed, includingMeta Business Suite and Ads Manager on the web, ad accounts, payment methods and Pages.
* The victim saw a real Facebook page, so they don't change their password or log out other sessions, and the access stays open.
* Checking Facebook's list of logged-in devices doesn't help. The session was created on the victim's own phone, from their own location, so it shows up as a normal login of theirs.

Apple provides a safe way to "Log in with Facebook": the system sign-in window (ASWebAuthenticationSession), which shows the website's name and keeps its cookies away from the app. Meta's own login kit uses it. These apps use neither.

### What happened when I logged in

In 2025, before reporting to Apple, I logged in to one of these apps myself with aMeta test account, a separate account Meta provides for security testing that doesn't belong to a real person. I didn't touch the account afterwards.Within two to four hours:

* the test account'sad account and business portfolio disappearedfrom it;
* posts promoting dangerous organizationsappeared on the account, published as me. I never wrote them.

That's the full pattern: take the business assets, then post content that Meta bans accounts for. On a real account, that ban is what locks the owner out for good. The ad accounts and payment methods stay with the attacker, and the owner is left appealing a ban for posts they never made.

Because it was a test account, no real person or business lost anything. On a normal account the same two to four hours would cost the owner their ad accounts, their business portfolio and the Facebook account itself.

## Inside the apps: a hidden Facebook cookie stealer

On December 1, 2026 I downloaded three of the apps from the App Store and looked inside them. They come from three different developer accounts and use different names and categories:

App
Developer shown
Internal name
Released

Ads Manager Marketing Suit
id6838785836
 (the paid Apple Ad on Dec 1)
Bochu Anantha Rao
BusinessQuoteFlow
2026-11-25

AdCampaign Analytics
id6833897528
 (the paid Apple Ad on Nov 30)
VIPUL MADOTRA
AudienceMap
2026-11-18

Ads Manаger Retail Ledger
id6837371173
ALLOUBANI AMIRA
ShopLedger
2026-11-20

On the surface they're a quotes app, an audience map and a shop ledger. Underneath,all three contain the same hidden code:

1. The names of Facebook's session cookies:c_user,xs,datr,fr,sb,fbl_st,wl_cbv. A quotes app has no reason to know them.
2. Keys for keeping them:saved_fb_c_user,saved_user_name,saved_chec,pending_switch_backup_cookies.
3. A Facebook page detector:words and title patterns such as "ads manager", "meta business", "checkpoint", "security check", "news feed", "| Facebook", "on Facebook", "| Meta". This lets the app recognise when the victim is logged in, or stuck at a Facebook security check.
4. Vietnamese textin the same kit:trình duyệt(browser),hỗ trợ(support),Trên Facebook(on Facebook).
5. The tools to take the cookies:Apple's in-app browser cookie store (WKWebsiteDataStore),NSHTTPCookie, scripts injected into the loaded page (WKUserScript), base64 encoding and network upload (URLSession).

What'smissingmatters as much. None of the three use Apple's safe sign-in framework (AuthenticationServices), Safari's (SafariServices) or Meta's official Facebook SDK, and none declare a Facebook app ID. A real "Log in with Facebook" app has those. These apps load facebook.com in theirownbrowser (WebKit) instead, where they can read the cookies.

Three "different" developers shipping the same cookie list, the same storage keys and the same Vietnamese strings means one template and one operator.

How I checked: Apple encrypts an app's main code, but the part of the file with text constants and the list of system functions the app calls stays readable. File hashes are in theindicatorsbelow. The server address isn't in plain text, since the apps decode it at runtime.

## How I investigated it, step by step

### 2025

1. Found the first apps.In July 2025, searching for Meta's ad apps, I found three lookalikes: "Ads Manager-Business Suites", "Ads Suite Manager" and "Suites Ads Manager-Business". One showed a notepad, one a map, one a wallet.
2. Opened the app files.All three were built with Flutter and contained the same server addresses in their code, an in-app browser framework (flutterinappwebviewios.framework) for loading remote pages, and an internal code package namedtry_hive.
3. Captured the traffic.With network monitoring running, I followed what the apps sent: data posted toopenapi[.]az-sellers[.]com/black-team/telegram-bot/test-flight-v2/send, a path that points to a Telegram bot, and the victim's IP looked up throughipinfo[.]io.
4. Logged in with a test account.I used a Meta test account (not a real person's). Within two to four hours its ad account and business portfolio disappeared, and posts promoting dangerous organizations appeared under my name (details above).
5. Reported it to Appleon July 19, 2025, with the three apps, their bundle IDs, SHA-256 hashes, the server address and steps to reproduce. When Apple asked for video on July 24, I sent two screen recordings the next day.
6. Watched for new apps for a week.I checked the App Store every day. New apps appeared under new names, and I downloaded each within hours of release. They opened as a notepad, then switched to a fake Meta Business Suite login the next day, with no update (details above).
7. Kept reporting.I sent Apple two new apps on July 31 and two more on August 12, including one running Apple Search Ads. I also reported the apps to Meta.
8. Checked again on September 6, 2025.One of the apps I'd reported on August 12 was still live and still markedAdabove Meta's apps, and another new one opened straight to a "Meta Business Suite" login.

### 2026

1. Searched the App Store againon November 30, 2026: "ads manager" showed AdCampaign Analytics as the paid Ad above Meta's apps. I screenshotted every lookalike in the results.
2. Mapped the whole wave.Using the App Store's own search, I ran 12 related search terms across 10 countries' stores and recorded each lookalike's ID, developer, bundle ID, size and release date. 19 apps, all released November 18–30.
3. Checked the 2025 apps.All 10 app IDs I had reported or recorded in 2025 now return nothing, so they were removed, and replaced.
4. Installed one from the ad.On December 1 I searched again. A different app, Ads Manager Marketing Suit, held the Ad slot. I installed it from the ad on an iPad and recorded everything from search to the real Facebook login inside the app (video above).
5. Downloaded three apps and opened them:Marketing Suit, AdCampaign Analytics and the "Ads Manаger Retail Ledger" with the Cyrillic letter. They came from three different developer accounts and all carry the same hidden Facebook cookie-stealing kit (details above).
6. Checked Apple's own rules.I compared archived copies of the App Review Guidelines from 2025 and 2026 to confirm when the hidden-features rule existed and when it became 2.5.19, and read Apple's advertising policies on logos and misleading ads.
7. Checked earlier reportingon fake Meta apps from 2022 onwards (below).

Every screenshot and recording in this article is mine, taken on the dates shown. The app files and the full Apple report thread are kept with their hashes.

## Not only Meta: this works on any company

Meta Ads Manager is the target here because business accounts with ad budgets and payment cards are worth a lot. But none of the method is specific to Meta:

* The decoy and the switchwork for any app. Review sees the decoy whatever the hidden part is.
* The in-app loginworks for any website. Load a bank's, Google's, Microsoft 365's, PayPal's or a crypto exchange's real login page inside the app's own browser, and the app can read that session the same way.
* The adworks for any brand name. Anyone can bid on "bank", "wallet", "authenticator" or a company's product name.

So the same template could put a fake banking app above the real bank, or a fake wallet above the real exchange, as long as review only checks the decoy and ads are sold without checking who's using the brand.

## The 2026 wave: 19 apps in 12 days

I searched the App Store for 12 related terms in 10 countries on December 1, 2026. These 19 apps match the pattern. Every one has no ratings, is 2.5–10 MB, uses an individual's name as developer, and was released November 18–30, 2026.

Ads Manager Offer Lap, between other apps

Commerce Studio, Sales Hub

Hub Suit, between Facebook and TikTok

All 19 were still live on the App Store on December 1, 2026.Each App ID below links to its App Store page.

All 19 App Store pages were archived on the Wayback Machine on December 1, 2026, so each listing stays checkable even if Apple removes the app. The "Archived copy" link next to each app opens that saved page.

Signs of one operator:

* Names built from the same parts:"Ads Manager" + Hub / Suit / Studio / Desk Pro / Offer Lap. "Suit" is misspelled on several.
* Icons copying Meta's:a blue circle with a white arrow or chevron.
* Bundle IDs unrelated to the name:com.dragon.audiencemap,com.giftcar.dledger,com.business.quoteflow. These are left over from the decoy app that went through review.
* A look-alike letter:app 6837371173 is named "Ads Manаger Retail Ledger", with a Cyrillicа(U+0430) where the Latin "a" should be, a known trick for slipping past name filters.
* Same screenshot style:"Sample data", "Sample workspace", "Demo workspace shown".

App ID (App Store link)
Name
Developer shown
Bundle ID
Released
Archived copy

6833897528
AdCampaign Analytics 
(Apple Ad #1)
 
(analyzed)
VIPUL MADOTRA
com.dragon.audiencemap
2026-11-18
Wayback

6836327657
Ads Smart Manager
Dharmakkolla Laxmi
com.booth.batch
2026-11-19
Wayback

6836773252
Ads Manager Commerce Studio
MCGANN DAVID FRANCIS
com.adscommercestudio.manager
2026-11-19
Wayback

6837339682
Business Tracking Manager Suit
DUPPATI NARESH
com.retailgrow.thcommand
2026-11-20
Wayback

6837371173
Ads Man
а
ger Retail Ledger (Cyrillic а) 
(analyzed)
ALLOUBANI AMIRA
com.shopledger.ios
2026-11-20
Wayback

6837755216
Ads Manager Campaign Planner
VON AULOCK ANTON PETER
com.formamarket.ads
2026-11-21
Wayback

6838016886
Ads Manager Sales Hub
Rian Hidayah
com.mocpho.shop
2026-11-22
Wayback

6837971499
Ads Manager Creative Studio
BRISSA GUADALUPE SANTANDER BONILLA
local.creativestudio.AdsManagerCreativeStudio
2026-11-22
Wayback

6838517983
Ads Digital Manager
ELLIS LINCOLN NOEL
com.repeatpurchase.planner
2026-11-24
Wayback

6839288525
Ads Manager Desk Pro
Thelapalli Aravind
com.judedawson.adsmanagerbusinesspro
2026-11-25
Wayback

6838811702
Ads Manager Offer Lap 
(airplane-mode test)
RECHELLE MARFORI
com.pulutus.adsmanagerofferlap
2026-11-25
Wayback

6838900571
Ads Manager Tracker Suit
AJENG HAWA NISHFIYAH AR
com.cataloglead.tracker
2026-11-25
Wayback

6839207182
Ads Manager Hub Suit
MCALISTER JASON ROBERT
com.giftcar.dledger
2026-11-25
Wayback

6838785836
Ads Manager Marketing Suit 
(Apple Ad #1 on Dec 1, recorded)
 
(analyzed)
Bochu Anantha Rao
com.business.quoteflow
2026-11-25
Wayback

6840089763
Ads Manager Parcel Studio
HERRON JASON L
studio.parcel.AdsManagerParcelStudio
2026-11-29
Wayback

6840560637
Ads Manager Tools Pro
Emre Sinan TOPRAK
com.return.costledger
2026-11-30
Wayback

6840600227
Ads Manager Consign Desk
Vuralcan SANDAL
com.local.consigndesk.app
2026-11-30
Wayback

6840375283
Ads Manager Retail Exchange
Phung Van Thanh
vn.nep.shop
2026-11-30
Wayback

6840379807
Ads Manager Shop Tracker
Nguyen Sam Duong Duc
com.milovance.adsmanagershoptracker
2026-11-30
Wayback

Developer names are shown as they appear on the App Store. Accounts like these are often bought or registered with other people's identities, so the names identify the listings and are not an accusation against those people. I analyzed three of these apps (marked(analyzed)above; see theanalysis). The rest match the pattern but weren't opened.

## 2025: what I reported, and what Apple said

OnJuly 19, 2025I filed reportOE110287657691with Apple Product Security:"Multiple Malicious Apps Bypassing App Store Review Using Polymorphic Evasion Techniques."It listed three live apps with their bundle IDs and SHA-256 hashes, the server they sent data to, and steps to reproduce.

The report's status on Apple's portal: "We're unable to identify a security issue in your report."

Over the next month I kept adding evidence, including screen recordings and new apps as they appeared. Apple's replies:

July 30, 2025: forwarded to "the appropriate team", with a suggestion to use Feedback Assistant.

August 12, 2025: I report "Ads Campaigns Manager", running Apple Search Ads to appear first. It was still running as an Ad on September 6.

August 12, 2025: "We have forwarded the additional apps to the appropriate team to investigate."

August 15, 2025: "This still falls under malicious apps, which is out of scope for the Product Security team."

On August 13, 2025 Apple also wrote that malicious apps were"out of scope for the product security team. The team responsible for investigating apps has other mitigating procedures to remove repeating offenders from the App Store."

Three weeks later, onSeptember 6, 2025, one of the apps I had reported on August 12 was still live, and still markedAdabove Meta's apps. Another new one opened straight to a "Meta Business Suite — Sign in with your Facebook account" screen.

September 6, 2025: "Ads Campaigns Manager", marked Ad, above Meta's apps.

September 6, 2025: another app opening as "Meta Business Suite".

### I asked Apple to fix the review, not just remove apps

From my first follow-up, my point was the same: the problem isn't these particular apps, it's that Apple's review can't see what an app does after approval. Removing apps one at a time leaves that open.

July 30, 2025 (excerpt): "this issue is not just a user-facing bug or a developer guideline violation — it's a systemic security vulnerability in the App Store review mechanism itself."

August 3, 2025: "Are you treating this as a security vulnerability in your review system that needs to be fixed, or just removing the individual apps? If you're only removing apps, the underlying security flaw remains and will be exploited again."

Apple never answered that question. Every reply was about the apps: forwarded, sent to the responsible team, "other mitigating procedures to remove repeating offenders." The apps were removed. The review process stayed the same. Sixteen months later the same operator is back with 19 apps, which is what I said would happen.

### Timeline

Date
What happened

2025-07-19
Report 
OE110287657691
 filed: 3 apps, hashes, server URL, steps.

2025-07-21
Status set to "We're unable to identify a security issue in your report."

2025-07-24
Apple asks for a video.

2025-07-25
I send two screen recordings showing the switch and the login.

2025-07-30
Apple: forwarded; suggests Feedback Assistant.

2025-07-31
Apple sends its standard Developer ID revocation notice. I report two new apps published under new names.

2025-08-12
Two more new apps, one running Apple Search Ads. Apple: forwarded.

2025-08-13
Apple: malicious apps are out of scope for Product Security; the App Store team "has other mitigating procedures to remove repeating offenders."

2025-08-15
Apple: "This still falls under malicious apps, which is out of scope."

2025-08-16 – 08-25
I follow up several times. No reply.

2025-09-06
A reported app is still live and still running as an Apple Ad above Meta's apps. A new app opens as "Meta Business Suite".

2026-10-16
Apple updates its guidelines: hidden features now get their own rule, 2.5.19.

2026-11-18 – 11-30
19 new lookalike apps published.

2026-11-30
AdCampaign Analytics holds the paid Ad slot for "ads manager", above Meta's apps.

2026-12-01
Ads Manager Marketing Suit holds the same Ad slot. I install it from the ad and record it opening as "Meta Ads Manager" with the real Facebook login inside.

2026-12-01
Airplane-mode test: Ads Manager Offer Lap shows a business tool offline and switches to the Meta login seconds after going online.

2026-12-01
All 10 app IDs from 2025 are gone from the App Store. I download three of the new ones and find the same cookie-stealing kit in each.

## This has been public for years

Fake Meta ad-manager apps on the App Store are not new, and that makes the lack of a fix harder to explain:

* 2022:Business Insiderreported a fake Ads Manager app locking business owners out. Metareported about 400 login-stealing apps, with many of the iOS ones posing as business tools.
* 2023:SMEXdocumented a fake Meta Business Manager app.
* September 2025:Sublime Securityfound a fake Meta Ads Manager on TestFlight and the App Store.

What this adds: Apple was told directly, with evidence, in July 2025. The current wave is19 apps in 12 days. Applesold the top search ad slotto two of them on consecutive days. And the apps use therealFacebook login inside their own browser to take the session.

## If you manage Facebook ads

* Meta's only official apps for this areMeta Ads ManagerandMeta Business Suite, both published byMeta Platforms, Inc.Check the developer name, not the icon.
* Ignore the first search result if it's markedAd.
* If you logged in through any other "Ads Manager" app:Change your Facebook password now, and when asked, choose to log out of all other sessions. That ends the stolen session too.Don't rely on "Where you're logged in" to tell you whether you were hit.The stolen session was created on your own phone, from your own location, when you logged in. InSettings → Accounts Center → Password and security → Where you're logged init looks like a normal login of yours. Nothing there looks wrong, so log out of everything anyway.InBusiness Settings, check people, partners and admins on your business portfolio and ad accounts, and remove anyone you don't know.Check your ad accounts' payment methods and recent spending.Delete the app and report it onreportaproblem.apple.com(Report a scam or fraud).
* Change your Facebook password now, and when asked, choose to log out of all other sessions. That ends the stolen session too.
* Don't rely on "Where you're logged in" to tell you whether you were hit.The stolen session was created on your own phone, from your own location, when you logged in. InSettings → Accounts Center → Password and security → Where you're logged init looks like a normal login of yours. Nothing there looks wrong, so log out of everything anyway.
* InBusiness Settings, check people, partners and admins on your business portfolio and ad accounts, and remove anyone you don't know.
* Check your ad accounts' payment methods and recent spending.
* Delete the app and report it onreportaproblem.apple.com(Report a scam or fraud).

## What Apple should change

* Flag apps that load a third-party login page (facebook.com, accounts.google.com…) inside their own browser, and require the system sign-in window, which shows the website and keeps its cookies from the app.
* Check approved apps again after approval, on real devices and from different regions, instead of only at submission.
* Check before selling Search Ads to brand-new developer accounts whose names and icons copy a major brand, and block look-alike letters in app names.
* Offer outside reporters a way to report abuse that repeats across many apps, separate from one-off app reports.

## Indicators

### 2026 (downloaded December 1, 2026)

App ID
Bundle ID
IPA SHA-256

6838785836
com.business.quoteflow
93cc0ced6103fda928ed627b4b65d1074f0e958809fc6eb52fd039fca9675a89

6833897528
com.dragon.audiencemap
b5b9cf7d556a7650d45d2fa3b6752957cb9f3465b02e4d8a8e0f6fd1406f3369

6837371173
com.shopledger.ios
439975cd408390eb5d7e6700afaef3d6f58542ce0993ab7eb6d6e1e6088cbcaf

Strings shared by all three:saved_fb_c_user,pending_switch_backup_cookies,saved_chec,saved_user_name, and the cookie listc_user, xs, datr, fr, sb, fbl_st, wl_cbv. App Store files are encrypted per download, so IPA hashes from another account will differ. The strings and bundle IDs are the stable markers. The 19 app IDs and bundle IDs are in thetable above.

### 2025 (all removed)

Type
Value

App IDs
6747973564, 6748696325, 6748807698, 6749048206, 6749757185, 6749569085, 6748263001, 6748263489, 6748690080, 6751633011

Bundle IDs
com.notepadchinsufut.muller
, 
Yourworld.Poii.Sewur
, 
com.lamlynescafe.three

SHA-256
666dd6b05d88143cd3dda984a9a409f284642c905ded7ac3c7563dda0e02af24
d93ef083944fb62db76b739ac62032b20f2ab2c8266910a8b88127818db187fe
a74c69d9627b5fb62698393496a7835aa303940bc04739f89be1787664173506

Exfiltration URL
hxxps://openapi[.]az-sellers[.]com/black-team/telegram-bot/test-flight-v2/send

Other
ipinfo[.]io
 token 
c6a999b738853f
; framework 
flutterinappwebviewios.framework

## Using this research

You're welcome to use the screenshots and video in this article with credit and a link to this page.

Not everything fits in an article. Security teams and journalists who want to verify the findings can ask via[email protected]or thecontact pagefor what isn't published here: theapp filesthemselves (for their own analysis), the2025 recordings and network capturesI sent to Apple, and theuncut 2026 recording.

 
 
Tagged with:
 
Apple
App Store
App Review
Apple Search Ads
Phishing
Meta
 
 
 
 
 
 
 

## Related Posts

 
 
 
 
 
 
 
November 17, 2026
 
7 min read
 
 

## Vulnerability in Instagram Ads | Bypassing the Ad Account Creation Limit via the Boost-on-Web pro2pro Controller

 
Vulnerabilities
 
Read More
 about Vulnerability in Instagram Ads | Bypassing the Ad Account Creation Limit via the Boost-on-Web pro2pro Controller