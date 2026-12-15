---
title: GitHub Sponsors is still not paying thousands of dollars to open source devs
url: https://tadhglewis.dev/github-sponsors-not-paid/
site_name: hackernews_api
content_file: hackernews_api-github-sponsors-is-still-not-paying-thousands-of-d
fetched_at: '2026-12-15T11:39:00.657991'
original_url: https://tadhglewis.dev/github-sponsors-not-paid/
author: Tadhg Lewis
date: '2026-12-14'
description: recently GitHub Sponsors took a $1k fee on a $1k donation from @hyperknot, while GitHub quickly fixed that bug due to bad publicity, they’re still ignoring another bug I reported in 2025 that’s withholding thousands of dollars from open source devs.
tags:
- hackernews
- trending
---

# GitHub Sponsors is still not paying thousands of dollars to open source devs

ByTadhg Lewis· 14 Dec 2026

TLDR: recentlyGitHub Sponsors took a $1k fee on a $1k donationfrom @hyperknot, while GitHub quickly fixed that bug due to bad publicity, they’re still ignoring another bug I reported in 2025 that’s withholding thousands of dollars from open source devs.

In 2025, I had A$750 withheld for 131 days (months after their 60 day Terms of Service) and only received it after hassling support.

This bug is still present today andI tracked over A$5,553 that is unpaid or paid VERY late only after complaining. This is on the very low end and is likely tens of thousands as I only counted people complaining publicly.

What’s worse isI directly contacted the COO and 2 other GitHub staff who apologised to @hyperknot and was blatantly ignored.

“Do I need to make a Hacker News post before you care?” ~me

Original discussion: GitHub Sponsors no payout received after over 131 days (beyond Terms of Service timeframes)

### Backstory & triaging reports of missing funds

On Jul 24, 2025, I received my first A$750 sponsorship fromTailscale. Awesome right??

So I waited… and waited.. to receive MY money for open source contributions. Still waiting after 60 days despite their own Terms of Service.

GitHub will remit to you all Sponsored Developer Payments 60 days after the first sponsorship is initiated

Ref

EDIT: this is also a violation of Stripe Connect terms of service

You must pay out the funds within the time period specified below, based on the business’s country

COUNTRY

HOLDING PERIOD

Thailand

10 days

United States

2 years

All other countries

90 days

Ref

Okay benefit of the doubt, maybe it’s on the 1st of each month… NOPE 90 days later still waiting.

After 123 days of waiting, I created

1. A support ticket
2. https://github.com/orgs/community/discussions/180328
3. Tried contacting GitHub support on Twitter

It took a few weeks but I got a reply on the support ticket:

It looks like your profile remained on manual payouts pending a manual review to ensure the integrity of the program

...

I've also checked that going forward you're set to receive funds automatically, monthly, around the 22nd.

Weird considering I received an email saying my GitHub Sponsors account was APPROVED.

It seems there’s a bug that permanently puts your account in manual payout mode without notice AND they only fix it if you complain??but whatever. I got paid after 131 days, 71 days past their own ToS.

Then last week on Hacker NewsGitHub Sponsors took a $1k fee on a $1k donation. IT TOOK 2 YEARS AND BAD PUBLICITY before staff actually cared!

So I go back and check my originalGitHub Discussionand surprise surprise other people are running into my issue since 2025 too! AND multiple other discussions on it

So if you don’t hassle support GitHub just keeps your money? On the low end, there are 13 people who ran into this same issue and over A$5,553 that was either paid VERY late or still NOT paid!

Considering how helpful the COO and 2 staff members were to Hyperknot (AFTER the bad publicity), I thought I’d reach out to them multiple times across GitHub and Twitter…Post ref

1. Asked @cassidoo for help- IGNORED
2. Asked @ashleywolf for help- IGNORED
3. Sent followup message- IGNORED

Edit: maybe I was a little harsh. employees should be encouraged/resourced to proactively fix this stuff
Original:Absolutely unprofessional and unacceptable form from them. I guess they only care when Hacker News flames them.

## My request to GitHub

1. Immediately pay all owed sponsorships from#180328,#187512and#208563which are all the same bug as me
2. Fix the root cause and pay anybody who hit this bug
3. Publish a postmortem including how many users had money withheld, how much and for how long
4. Why does your Terms of Service state 60 days but the dashboard sometimes show 90 days payout? - Edit: also fyi >90 days also violates Stripe Connect Terms of Service

In addition, bloody hell all of this could have been avoided if you actually cared enough to triage GitHub discussions.It’s not a lot of effort!

There are11 total discussions on Sponsorsfive of which (#146835,#180328,#15446,#187512,#208563)result in financial loss to devs!!

Data I found in 5 minutes and a basic af search - why am I doing GitHub’s job here??

Unpaid as of their last post

Handle

Thread

First posted

Last posted

Amount

Notes

@devcool20

#180328
, 
#208563

23 Sep 2026

27 Sep 2026

about $1,000 (₹94,352.20 in Stripe)

First $ 26 Jun 2026. Stripe: manual, GitHub has to release. Ticket #4779738 ignored. Support "literally non existent"

@mercuryy-1337

#208563

24 Sep 2026

19 Oct 2026

over $2,000

Past 60 and 90 days. Tickets ignored. Flipped to automatic 19 Oct, never said if paid

@WILLFX

#180328

18 Nov 2026

18 Nov 2026

not given

Payout started 28 Jun 2026. 144 days, nothing, no contact

@wallacemartinss

#208563

23 Nov 2026

23 Nov 2026

about R$760

Paid fine Apr 2025 to Aug 2026. Stopped after bank update 17 Aug. Tickets #4891807, #5028759 ignored

@yatotm

#208563

30 Sep 2026

16 Nov 2026

not given

Last paid 21/22 Jul. Jul 28, Aug 14, Aug 31 income never paid. Tickets #4780316, #4825217. Waits "at least three to four months"

@gosom

#208563

8 Nov 2026

8 Nov 2026

not given

Stuck since June. Ticket #4638654

@SikandarJODD

#208563

24 Nov 2026

24 Nov 2026

not given

2 months no payout. Ticket #4910681 closed

@NevermindNilas

#208563
(OP)

22 Sep 2026

11 Oct 2026

not given

~2 months no payout. Stripe: manual. Ticket #4700909 open since 26 Aug

@mohan-bee

#208563

24 Sep 2026

19 Oct 2026

not given

Payout date slid 22 Sep to 22 Oct. Funds sitting in Stripe, manual. Ticket ignored

@bobsingor

#208563

28 Sep 2026

28 Sep 2026

not given

Was being paid, then stopped. Stripe: "Contact GitHub Sponsors to get paid out." Ticket #4722880 from 2 Sep

@herobuxx

#180328
, 
#208563

27 Sep 2026

27 Sep 2026

not given

Sponsored 16 May 2026. 2 tickets (Jul, Aug), no reply

@Keavon

#180328

11 Sep 2026

11 Sep 2026

not given

Support never answers. "clearly requires a human"

@GearsDatapacks (probably)

#208563

15 Nov 2026

15 Nov 2026

not given

Asked how long others waited. Own ticket 2 weeks, no answer. Didn't say outright

Stale: last heard over a year ago

Handle

Thread

First posted

Last posted

Amount

Notes

@colecrouter

#180328

25 Nov 2025

4 Dec 2025

"Thousands of dollars"

First $ late Jul/early Aug 2025, unpaid. Ticket #3923292. Stripe: nothing wrong on their end

Paid, but only after chasing support

Handle

Thread

First posted

Paid

Amount

Notes

@alyssaxuu (org @seriallabs)

#187512

19 Feb 2026

Fixed 2 Mar 2026, ~116 days after first sponsorship (6 Nov 2025)

"several thousand dollars"

Ticket #4035595 ignored. 2nd ticket: org stuck on manual after probation. Didn't confirm money landed

@potatameister

#208563

24 Sep 2026

19 Oct 2026, after 3 to 4 months

not given

Ticket #4594910. GitHub flipped manual to automatic