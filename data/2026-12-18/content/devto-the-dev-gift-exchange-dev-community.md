---
title: The DEV Gift Exchange - DEV Community
url: https://dev.to/javz/the-dev-gift-exchange-2ob8
site_name: devto
content_file: devto-the-dev-gift-exchange-dev-community
fetched_at: '2026-12-18T11:37:07.586621'
original_url: https://dev.to/javz/the-dev-gift-exchange-2ob8
author: Julien Avezou
date: '2026-12-14'
description: At the office we are doing Secret Santa this year with my colleagues! Secret Santa is a holiday... Tagged with community, showdev, discuss, devto.
tags: '#showdev, #community, #discuss, #devto'
---

An independent holiday article-swapping project

At the office we are doing Secret Santa this year with my colleagues!

Secret Santa is a holiday gift-exchange tradition where members of a group are randomly assigned one person to buy a gift for without revealing who the giver is until the exchange.

It got me thinking. Why not share a similar experience here on DEV as a community?

Instead of physical gifts we can share virtual ones: our favorite posts.

So I built a little festive feature for the DEV community:

🎁 The DEV Gift Exchange 🎁

the-dev-gift-exchange.vercel.app

Disclaimer:This is an independent community project built for the DEV community. Not affiliated with or endorsed by DEV or Forem.

### How does it work?

The idea is simple:

1. Submit one of your own DEV articles.
2. Get randomly matched with another developer.
3. Return on reveal day to unwrap your gift.
4. Discover an article you might never have come across otherwise.

Every participant gives an article, and every participant receives one.

No login required.

### What should I gift?

Anything you've written that you'd love someone else to discover.

* An article you're particularly proud of.
* Something you learned this year.
* An experiment.
* A personal story.

### When do we unwrap our gifts?

🎁 Submissions close: December 22

✨ Reveal day: December 23, 18:00 UTC

Once you've submitted your article, you'll receive a personal reveal page. Make sure to bookmark it and come back on reveal day!

### The gift of sharing

When you unwrap your gift, take a moment to read the article.

If you enjoyed it, leave a reaction and thoughtful comment.

Behind every article is someone who took the time to share their knowledge with the world.

That is worth celebrating!

Join the DEV Gift Exchange!

### How did I build this?

#### Tech stack

* Next.js
* Tailwind
* Supabase
* DEV / Forem API
* Vercel

#### System overview

#### Design principles

I wanted to build a system on the principles ofsimplicity, no friction, with user experience in mind.

There isno login required. Instead I use personal reveal pages using Next.js dynamic routing by looking up the participant in the database.

I make use of the public Forem API to support retrieving public articles directly by username and slug.

GET https://dev.to/api/articles/{username}/{slug}

To prevent spam I enforce uniqueness using the DEV article ID and DEV user ID.

For thematching algorithm, I use a shuffled circular assignment which guarantees that:

* Nobody receives their own post.
* Nobody receives two posts.
* Every submitted post gets a recipient.
* Odd participant counts are supported.
* The matching complexity is O(n).

import
 
{
 
randomInt
 
}
 
from
 
"node:crypto"
;

function
 
generateMatches
(
participantIds
:
 
string
[
]
)
 
{

 
if
 
(
participantIds
.
length
 
<
 
2
)
 
{

 
throw
 
new
 
Error
(
"At least two participants required"
)
;

 
}

 
const
 
shuffled
 
=
 
[
.
.
.
participantIds
]
;

 
// Fisher-Yates shuffle

 
for
 
(
let
 
i
 
=
 
shuffled
.
length
 
-
 
1
;
 
i
 
>
 
0
;
 
i
--
)
 
{

 
const
 
j
 
=
 
randomInt
(
i
 
+
 
1
)
;

 
[
shuffled
[
i
]
,
 
shuffled
[
j
]
]
 
=

 
[
shuffled
[
j
]
,
 
shuffled
[
i
]
]
;

 
}

 
// Assign the next participant's article to each recipient

 
return
 
shuffled
.
map
(
(
id
,
 
index
)
 
=>
 
(
{

 
participantId
:
 
id
,

 
matchedParticipantId
:

 
shuffled
[
(
index
 
+
 
1
)
 
%
 
shuffled
.
length
]
,

 
}
)
)
;

}

Enter fullscreen mode

Exit fullscreen mode

### Closing thoughts

It's that time of the year when we reflect on what we've learned, what we've built and the people we met along the way.

Throughout this year, I've discovered incredible perspectives through posts shared by this community.

I hope this feature also brings you a little extra spark of inspiration to end the year.

Looking forward to hearing which post you receive as a gift!

Happy festive season, DEV! 💙

Submit

Preview

Dismiss

 View full discussion (34 comments)