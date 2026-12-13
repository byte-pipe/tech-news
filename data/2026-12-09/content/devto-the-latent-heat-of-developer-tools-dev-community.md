---
title: The latent heat of developer tools - DEV Community
url: https://blog.mlh.com/the-latent-heat-of-developer-tools-529b
site_name: devto
content_file: devto-the-latent-heat-of-developer-tools-dev-community
fetched_at: '2026-12-09T06:00:28.660220'
original_url: https://blog.mlh.com/the-latent-heat-of-developer-tools-529b
author: Matthew Revell
date: '2026-12-07'
description: Switching out parts in your developer stack can be expensive. Sure, agentic coding makes it faster... Tagged with devtools, devrel, productivity, programming.
tags: '#devtools, #devrel, #productivity, #programming'
---

Switching out parts in your developer stack can be expensive. Sure, agentic coding makes it faster and easier, but it's not something you do on the spur of the moment.

Nobody swaps their database, git host, or CI system because of one bad week. When something gets annoying, you find workarounds until fixes are stacked upon fixes. How long that holds depends on how locked in you are.

And that tolerance for friction is somewhat similar to a concept you might have covered in high school chemistry: latent heat.

## A quick look at latent heat

Ice is cold water. Steam is hot water. Room temp water is just water. We know that the difference between them is heat. At 0°C we expect water to be ice. At 100°C we expect it to be steam. Anywhere between, it's liquid.

But that's not quite how it works at a molecular level. Water can stay liquid at 100°C. It sits there taking in heat, with no change in temperature, because that heat is busy pulling the molecules apart. Only when that job is done does the water become steam. The same thing happens with ice at 0°C.

That hidden energy is latent heat.

When it comes to developer tools, it looks like something failing for no clear reason, so you run it again. Next time, you write a script that runs it again for you. Then there's a wiki page listing the known quirks and one person on the team everybody asks when the script stops working.

Ask that team how the tool is doing and they'll say it's fine. They're right. The temperature hasn't changed. The heat has gone into the fixes.

## Modelling latent heat in DX

This idea becomes a useful way to think about what's not working in a product's developer experience, especially when it comes to the non-obvious aspects.

* Heatis the recurring problems developers have with a tool: outages, slow CI, rate limits, review backlogs.
* Workaroundsare where that heat goes. Developers retry the flaky build until it passes, write a script that queues work around a rate limit, or set up a rota for whoever fixes the pipeline today. The workaround lets them keep working without changing tools. Ask them how things are going and they'll say fine, and they'll be telling the truth, because the workaround works.
* Pressureis everything that raises the threshold for moving: integrations, pipelines, contracts, bundled subscriptions, compliance sign-off, and the fact that everyone else uses the same tool. In a pressure cooker, water stays liquid well past its normal boiling point. A small team may be able to move one project. An enterprise may need a coordinated change across many teams, so it takes far more heat before anything shifts.
* Triggersare the events that prompt a decision: a major outage, a contract renewal, a policy change, a security review, new leadership. Water heated in a very smooth container can pass its boiling point without bubbling, then boil suddenly when something disturbs it. A trigger works the same way. It doesn't create the frustration. It releases what was already there.

Put together, the model says that workarounds absorb the frustration even as the reasons to move accumulate. Satisfaction and switching intent can look steady right up to the point where a team moves.

## How to measure it

A model like this is only useful if it helps with a real-world problem. That means being able to measure it.

Maybe you're the DevRel or marketing person for a tool and want to understand the problems developers have with it. Maybe you're interested in what the competition is up to. Maybe you're a team lead trying to find out what your own stack is costing you.

Whichever it is, asking developers if they're happy will tell you how good their workarounds are. To get closer to the real picture, take a look at the following:

* The workarounds developers have built.Ask them to list the scripts, retries, manual steps, and team habits they use to live with the tool. Note how often each one is used, how much time it takes, and how long it has been around.
* Developers who are struggling but staying put.Ask developers two things: how much trouble the tool causes them, and whether they've done anything about leaving it, such as trying an alternative or moving a project. Then count the ones who report a lot of trouble and have done nothing. They're absorbing the heat. A satisfaction average hides them, because they'd also tell you they have no plans to switch.
* What's holding them in place.Find out why they stay. Some developers stay because the tool is good. Others stay because of the integrations, the contract, and the fixes they've built around it. If it's your tool, that second group is the one you could lose. If it's a competitor's, they're your audience, and the things holding them are what you'd have to make easy.
* What tipped the ones who left.Ask developers who have already switched which event made them decide, and how long they'd been frustrated before it. The event tells you when developers become open to moving, which is when a competitor's message will land. The wait tells you the event wasn't the cause. If people were frustrated for two years before the outage that tipped them, fixing outages might not be the total solution.
* New hires, who haven't built the fixes yet.They feel the friction that long-standing users have absorbed, so their first weeks show you what everyone else has stopped noticing.

## Where the analogy breaks

Like many models of this sort, it's a useful way of thinking rather than a perfect representation of the real world.

Every measure outlined above is a proxy. Together, they can tell you a great deal but none of them reads the heat directly. And developers aren't water: they get used to things, they change a tool in one project but not in another, and when they do switch tools, it may not be to the obvious choice.

## So what?

A flat satisfaction score doesn't mean you're safe. It might just mean the fixes are still holding. And if agentic coding keeps making it cheaper to move, they won't hold for as long.

If you can see the heat, you know when to worry and where your opportunities might lie.

Share below whether you've found good ways to measure the heat.

Submit

Preview

Dismiss