---
title: 'Eric S. Raymond on X: "12 days. 1013 defects. I''ve just been through a marathon that reveals some interesting things about AI-assisted coding as it is now. 12 days ago I got a bug report in reposurgeon. Reposurgeon is the most complex and original program I''ve ever written. It edits version contr… / X'
url: https://x.com/esrtweet/status/2126312548098044183
site_name: tldr
content_file: tldr-eric-s-raymond-on-x-12-days-1013-defects-ive-just
fetched_at: '2026-11-28T02:26:17.667777'
original_url: https://x.com/esrtweet/status/2126312548098044183
date: '2026-11-28'
published_date: '2026-11-27T13:49:51.000Z'
description: 12 days. 1013 defects. I've just been through a marathon that reveals some interesting things about AI-assisted coding as it is now. 12 days ago I got a bug report in reposurgeon. Reposurgeon is the most complex and original program I've ever written. It edits version control histories and transl…
tags:
- tldr
---

## Post

Log in
Sign up

## Post

Log in
Sign up

# Eric S. Raymond on X: "12 days. 1013 defects. I've just been through a marathon that reveals some interesting things about AI-assisted coding as it is now. 

12 days ago I got a bug report in reposurgeon. Reposurgeon is the most complex and original program I've ever written. It edits version control histories and translates histories among version control systems. 44KLOC of Go; mature, tried in the fires of battle, and with over 1,500 tests. I don't get bug reports very often anymore.

I fixed the bug. Then, as is my habit now whenever I have to touch one of my 65 or so codebases, I prompted the current version of robot friend (Sol 6.2 xhigh) "Audit this code for bugs and suggest improvements."

Aaaaand promptly fell down the rabbit hole. Because by damn, if you ask robot friend to do this, it will do it. Welcome to the firehose, try not to let it rip your lips off while drinking.

Over the next 12 days, I went through the loop of "ask for defects, then fix all of them" 131 times by the robot's count. I usually got somewhere between 6 and 12 reports per cycle, and let me tell you going through them was exhausting. I had to make judgment calls on each one; and the first judgment call was, do I just let the robot fix this based on the description I see, or do I need to look deeper into the problem first?

Another major question was: it's reporting a fix, and the tests all pass. Do I need to look at the code differences? Understand that on most projects, I always look at the diff - but reposurgeon's test suite is so good that I feel like I can be a bit more hands-off then is usual for me.

My robot friend notices the existence of the test suite, and writes tests for every fix and new feature. If your robot doesn't do this for you, tell it to.

Now for some statistics. Here's the most important one; in the entire process of resolving 1, 013 defects, I did not have to write even one single line of code by hand.

That's pretty huge. 

You may be wondering how my claim that this is mature and well-tested code squares with having that many defects. And I'm going to tell you, because this is close to the heart of the whole story. 

The program is an interpreter for a domain-specific language. The DSL describes surgical operations on repositories. To give you an idea of scale, there are 78 primitives. The core is essentially a structure editor for attributed graphs. The code is extremely algorithmically dense, full of tricky network structures with backpointers and topological algorithms.

The potential state space implied by inputs and programs in the DSL is staggeringly huge and gnarly. But most users never have to venture off of a few relatively well-beaten paths. One of the most common is "Read in this Subversion repository, tweak a few things, then write it out as a Git repository."

Out of over a thousand defects, robot friend found maybe two or three that might become visible in the course of normal operations. But then we hit the edge cases - things that might happen if you do weird stuff. And there are a *lot* of edge cases.

Probably the most common class of defect, maybe up to 80% of them, was "if you accidentally misuse the DSL it will mug you".

Here's one of the takeaways: the robot made it comparatively easy to fix things. But it also means that I no longer really have the option of marking bugs in edge cases as a won't-fix - because if I do that every one of them is going to keep showing up as distracting noise in my audit reports for the rest of time. That might cause me to risk missing real bugs.

So I gritted my teeth and fixed everything. Well, almost everything; I'll get back to that.

How the defect reports changed over time is also interesting. The few real bugs surfaced very quickly. Later on, they tended to be triggered by odder and odder edge cases until near the end of the process most of the "defects" were downright silly, only triggerable if the user were almost attempting to foot-gun himself.

1/2"

## Conversation