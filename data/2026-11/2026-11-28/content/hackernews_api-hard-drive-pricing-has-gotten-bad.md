---
title: Hard Drive pricing has gotten bad.
url: https://blog.ktz.me/black-friday-hard-drive-prices-are-messed-up/
site_name: hackernews_api
content_file: hackernews_api-hard-drive-pricing-has-gotten-bad
fetched_at: '2026-11-28T02:26:07.041288'
original_url: https://blog.ktz.me/black-friday-hard-drive-prices-are-messed-up/
author: zdw
date: '2026-11-27'
published_date: '2026-11-26T15:43:54.000Z'
description: The same 20TB drive went from $249.99 to $549.99 in two Black Fridays. I dug through eight years of receipts, including my ServerPartDeals orders.
tags:
- hackernews
- trending
---

For years now, I’ve made it an annual tradition to replace one or two hard drives on Black Friday. I typically run around ten physical disks, and swapping a couple out each year means I almost never have a drive older than five years in my systems. I’ve even previously made videos aboutshucking disks around this time of year.

But current hardware pricing is totally screwed. So what is a lifelong self-hoster to do in times like these? With disk capacities increasing massively over the last 10 years I can now fit 20TB per slot. This means I could realistically go from ten spinners to five, and not really feel it too acutely. This will mean redoing my zpool layouts, which in turn means shuffling some data around as ZFS doesn’t like changes to the layout of existing pools. But, at these prices, I’m starting to think the hassle might be worth it.

Let’s take a look at disk prices over the past 8 years in today’s post.

The 20TB WD EasyStore I bought for$249.99in November 2024 is, today, on sale,$549.99this Black Friday. $300 more than 2 years ago for the same product, from the same store. It shows just how bad hard drive pricing has gotten (BestBuy 20TB listing).

What a terabyte cost me

Nov 2018 (10TB), $18.00 per TB; Oct 2020 (12TB), $14.58 per TB; Nov 2021 (14TB), $14.29 per TB; May 2022 (14TB), $17.86 per TB; Aug 2022 (14TB), $17.14 per TB; Oct 2023 (18TB), $11.11 per TB; Nov 2024 (20TB), $12.50 per TB; May 2025 (20TB), $14.00 per TB; Nov 2026 (20TB), $27.50 per TB

What a terabyte cost me

$0

$10

$20

$30

2018

2020

2022

2024

2026

Nov 2018 (10TB) · $18.00/TB

Oct 2020 (12TB) · $14.58/TB

Nov 2021 (14TB) · $14.29/TB

May 2022 (14TB) · $17.86/TB

Aug 2022 (14TB) · $17.14/TB

Oct 2023 (18TB) · $11.11/TB

Nov 2024 (20TB) · $12.50/TB

May 2025 (20TB) · $14.00/TB

Nov 2026 (20TB) · $27.50/TB

$18.00 (10TB)

$11.11 (18TB)

$27.50 (20TB)

Price per TB before tax.

Shucking is homelab speak for taking a perfectly good external drive out of its USB enclosure and sticking the SATA drive in your server. At $12.50/TB it was a fantastically affordable way to get massive amounts of storage. At $27.50/TB, absolutely not.

## I dug through my receipts

In November 2018 I bought five 10TB EasyStores for $179.99 each. At the time I wrote about doing the rounds of my local Best Buys to pickup more drives on Black Friday as quantities were limited at each location (My 2018 server build log).

Order date
Drives
Each
$/TB

Nov 8, 2018
5 × 10TB
$179.99
$18.00

Oct 13, 2020
2 × 12TB
$174.99
$14.58

Nov 1, 2021
2 × 14TB
$199.99
$14.29

May 11, 2022
1 × 14TB
$249.99
$17.86

Aug 29, 2022
1 × 14TB
$239.99
$17.14

Oct 28, 2023
3 × 18TB
$199.99
$11.11

Nov 21, 2024
1 × 20TB
$249.99
$12.50

May 5, 2025
1 × 20TB
$279.99
$14.00

October 2023 was my best haul on a per-TB basis. Three 18TB drives put 54TB in my hands for $599.97. This year’s “deal” is fifty bucks shy of thatentire order. Best Buy was still advertising those 18TB drives for $199.99 in November 2023.November 2023 deal archive

Same 20TB drive, three prices

November 2024 purchase, $249.99. May 2025 purchase, $279.99. November 2026 listing, $549.99.

Same 20TB drive, three prices

$0

$150

$300

$450

$600

Nov 2024 purchase

$249.99

May 2025 purchase

$279.99

Nov 2026 listing

$549.99

WD EasyStore 20TB, SKU 6500985. Prices are before tax.

## What about ServerPartDeals?

Buying refurbished or recertified enterprise drives used to be an easy way to bring the cost down. In August 2024 I bought four recertified 14TB Ultrastars from ServerPartDeals for$529.96 before tax. That was 56TB at$9.46/TB, even cheaper than the EasyStores and no shucking to do.

ServerPartDeals price per TB

Ultrastar 14TB 4Kn, 2024: $9.29 per TB, 2026: $14.64 per TB, sold out. Ultrastar 14TB 512e, 2024: $9.64 per TB, 2026: $30.64 per TB, sold out. Exos X20 20TB, 2024: $11.80 per TB, 2026: $29.45 per TB, in stock. Exos X22 20TB, 2024: $11.25 per TB, 2026: $32.45 per TB, sold out.

ServerPartDeals price per TB

2024 order (top) · Nov 2026 listing (bottom)

$0

$5

$10

$15

$20

$25

$30

$35

Ultrastar 14TB 4Kn

$9.29

$14.64 · Sold out

Ultrastar 14TB 512e

$9.64

$30.64 · Sold out

Exos X20 20TB

$11.80

$29.45 · In stock

Exos X22 20TB

$11.25 · refunded

$32.45 · Sold out

US dollars per TB. Hatched bars mark equivalent sold-out listings as of Nov 2026.

Drive
2024 price per drive
Nov 26, 2026 listing
Change per TB
WD Ultrastar HC530 14TB 4Kn, recertified (
WUH721414ALN604
)
$129.99 · $9.29/TB
$204.99 · $14.64/TB · 
Sold out
+58%
WD Ultrastar HC530 14TB 512e, recertified (
WUH721414ALE6L4
)
$134.99 · $9.64/TB
$429.00 · $30.64/TB · 
Sold out
+218%
Seagate Exos X20 20TB, refurbished (
ST20000NM007D
)
$235.94 · $11.80/TB
$589.00 · $29.45/TB · 
In stock
+150%
Seagate Exos X22 20TB, recertified (
ST20000NM004E
)
$224.99 · $11.25/TB · later refunded
$649.00 · $32.45/TB · 
Sold out
+188%

The sad truth is that across the board prices are up a minimum of 58%, and sometimes as much as 218% in just a year or two.

## How we got down to three HDD makers

When the EasyStore is that bad, my first instinct is to shop around. Maybe I should try another retailer (to be clear I’m not blaming BestBuy for any of this), buy an enterprise drive, see what’s available recertified. But follow those listings back to the companies that actually make the drives and the choices narrow pretty quickly. There are three big HDD makers left. How did we end up with so few?

Maxtor bought Quantum’s hard drive business in 2001, then Seagate bought Maxtor in 2006. Hitachi combined IBM’s disk business with its own to form HGST in 2003, and Toshiba bought Fujitsu’s HDD business in 2009. Seagate bought Samsung’s HDD business in December 2011, and Western Digital bought HGST in March 2012. The FTC required WD to sell desktop-drive manufacturing assets to Toshiba to keep a third supplier in that market. That left Seagate, Western Digital and Toshiba.

How the HDD market narrowed to three

Quantum’s HDD business went to Maxtor in 2001, then Maxtor went to Seagate in 2006. Seagate bought Samsung’s HDD business in 2011. IBM’s HDD business became part of Hitachi GST in 2003, which Western Digital bought in 2012. Toshiba bought Fujitsu’s HDD business in 2009 and received desktop HDD assets from the WD and HGST deal in 2012.

How the HDD market narrowed to three

Quantum HDD

2001

Maxtor

2006

Samsung HDD

2011

Seagate

IBM HDD

2003

Hitachi GST

2012

Western Digital

Fujitsu HDD

2009

WD–HGST desktop assets

2012

Toshiba

Selected HDD acquisitions by closing year. The dashed arrow shows the desktop-drive assets transferred to Toshiba as a condition of the WD–HGST deal.

The 2011 Thailand floods hit while those last two deals were underway. WD halted production at all its Thai plants, and its average hard drive selling price went from $45 in fiscal 2011 to $62 in fiscal 2012. There was also a price-fixing case further up the supply chain. NHK Spring pleaded guilty in 2019 to fixing prices for the suspension assemblies that hold the read/write heads, and the court approved a $28.5 million fine.WD’s 2012 annual report·Ninth Circuit opinion

## Market collusion and cartel pricing

It’s hard to have anything positive to say in this post. The HDD manufacturing market is so consolidated nowadays - just like the memory market which is equally screwed - that it’s hard to see this as anything but mass market collusion by the HDD manufacturing cartel.

Three companies is an awfully short list when you need to buy a hard drive. And with 89% of WD’s revenue coming from its cloud business in fiscal 2026, I don’t reckon those of us buying a couple of drives for a home server have much impact here. Just like with Nvidia and Micron, consumer markets just aren’t valuable enough so we have to make do with the crumbs instead.

As of November 26, 2026, the 20TB is2.2×what I paid for the exact same SKU in 2024. It’s also $270 more than I paid for it in May 2025. And if you’re thinking you’ll just buy a smaller one, Best Buy’s 8TB Black Friday special is $299.99. That’s $37.50/TB and fifty bucks more than my 20TB cost two years ago.Best Buy’s EasyStore listings

The jump gets sillier when you price a whole NAS. Four of those 20TB drives would have been $999.96 at my 2024 price. This week they’d be $2,199.96. That’s another $1,200 before you’ve bought a case, a board or a single stick of RAM. And the price perusableterabyte only gets worse once you set aside a drive for parity.

If I can wish for one thing in 2027, it would be for hardware pricing to return to reasonable levels. I fear it may take a lot longer than that, though. So making do with less is going to be the new normal for a while. And in that creative constraint, maybe we’ll have some fun along the way instead.