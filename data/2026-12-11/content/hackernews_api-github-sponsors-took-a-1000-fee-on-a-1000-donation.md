---
title: GitHub Sponsors took a $1,000 fee on a $1,000 donation
url: https://hyperknot.com/blog/github-sponsors-fee-bug/
site_name: hackernews_api
content_file: hackernews_api-github-sponsors-took-a-1000-fee-on-a-1000-donation
fetched_at: '2026-12-11T01:24:42.540222'
original_url: https://hyperknot.com/blog/github-sponsors-fee-bug/
author: hyperknot
date: '2026-12-10'
published_date: '2026-12-10T10:46:31.473Z'
description: GitHub Sponsors never paid out OpenFreeMap's one-time sponsorships. Receipts show the donation booked as GitHub's fee and only the 6% fee paid out.
tags:
- hackernews
- trending
---

A bit over 2 years after launching,OpenFreeMapgrew to 219 million (!) monthly unique visitors, serving 2 PB (!) of data each month. But this is not why I’m writing today, I’ll be sharing more about those stats soon!

OpenFreeMap’s single donation platform isGitHub Sponsors. It’s been working really nicely since day one - or so I thought!

About 5 months after launching, donations grew to cover the servers used for hosting and generation, and with Cloudflare’s donation of free bandwidth and planet downloads since March 2025, OpenFreeMap became a self-sustaining platform.

(Hetzner also helped a lot here: they only raised prices on the existing auction servers by 3%, even as RAM prices exploded and new dedicated servers got about 3 times more expensive. Not sure I could launch this project today at current server prices.)

During the 2 years, the sponsorships slowly grew to about 1,100 EUR per month. Considering that it’s serving over 200 million monthly visitors, I believe it’s quite an efficient use of the money. It’d be great to raise more donations of course, but that’s not why I’m writing today.

The reason I’m writing is that I just found out GitHub has never paid out OpenFreeMap’s one-time sponsorships.

What do I mean by that? For example, I receive an email from GitHub:

Yay, hurray, I try to find who they are (an almost impossible task, as GitHub doesn’t even allow me to send a message to sponsors) and write them a personal thank you email. At this point, I trust that GitHub will pay it at the end of the month, together with monthly sponsorships.

In the meantime, GitHub does NOT pay out that money, it just silently goes missing.

Where did that go? Upon looking, I found they paid me $60 instead of $1,000.

Wait a minute, GitHub’s processing fee happens to be …. 6% for organization accounts! No, this cannot be true. They swapped the donation amount and processing fees?!?

No, this seriously cannot be, let’s check it.

I exported the transactions from GitHub Sponsors. Only organization donations are listed: 6% fee for each, and exactly 6% was paid out for each.

Transaction Date

Tier Name

Processed Amount

Status

2026-12-07

$1,000 one time

$60.00

settled

2025-12-01

$50 one time

$3.00

settled

2025-07-07

$100 one time

$6.00

settled

2025-06-07

$100 one time

$6.00

settled

This table in itself is quite a thing to look at, but let’s continue. Personal donations are totally missing. Since the fee is 0%, I received $0, absolutely makes sense by GitHub’s logic!

The project should have received over $4,200 from personal donations. $0 arrived.

But what were the sponsors actually charged? Maybe they only took the 6%? I asked recent sponsors who I could reach (did I say it’s impossible to send a message to sponsors?).

One organization donor shared this:

So, they really did it. They charged the sponsor the full $1,060, sent me the $60 fee, and booked the $1,000 donation as GitHub’s fee.

A personal donor received this:

Even worse: Sponsorship Amount: $0.00. Sponsorship Fees: $200.00.

In total, GitHub collected about $5,400 in one-time sponsorships for OpenFreeMap and kept it as “fees”.

This is absolutely crazy. Microsoft is the 3rd biggest company in the world and they just let this through?

What about other developers? OpenFreeMap is a small fish in the ocean of open source projects, so I’m wondering: how many other projects might be affected?

GitHub Sponsors proudly says:

How much of that $40M has been mishandled for years? And how long has this bug been present? For OpenFreeMap, it’s been happening since the very first one-time sponsorship in September 2024, so two years at least.

Aside: for those shouting AI introduced bugs now: September 2024 is way before coding harnesses like Claude Code became mainstream, and I firmly believe a review session on any frontier model today would have caught this immediately. Having said that, GitHub Copilot AI autocompletewasavailable back then, and given the unbelievable silliness of this bug, I can actually imagine it originated from a GPT 3.5 level autocomplete recommendation.

Three favors to ask:

1. If you know someone at GitHub, please ask them to look into this and help me get my support ticket resolved, it’s a lot of money hanging in the air right now.
2. If you are an open source developer who receives donations via GitHub Sponsors, please check your Sponsors Activity Feed against your Transaction Export CSV and let me know athi@hyperknot.com. I’d be very surprised if OpenFreeMap were the only project affected.
3. If you want to support OpenFreeMap, please do it viamonthly sponsorships, which you can cancel immediately. Please don’t use one-time sponsorships until this is fixed.