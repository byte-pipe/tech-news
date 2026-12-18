---
title: AI-assisted coding will increase your incident rate
url: https://www.sylvainkalache.com/blog/ai-assisted-coding-will-increase-your-incident-rate
site_name: tldr
content_file: tldr-ai-assisted-coding-will-increase-your-incident-rat
fetched_at: '2026-12-18T11:37:13.850329'
original_url: https://www.sylvainkalache.com/blog/ai-assisted-coding-will-increase-your-incident-rate
author: Sylvain Kalache
date: '2026-12-18'
published_date: '2026-12-17'
description: AI raises the number of changes reaching production. Incident rate is changes times the chance each one breaks something, so reliability work has to lower the second number.
tags:
- tldr
---

Back to the blog

AI-assisted coding will increase your incident rate unless you do something about it. I first askedwhether AI-assisted coding is an incident magnetin 2025, and today I believe the answer is yes and that it fits in one formula.

## More changes mean more incidents#

Incident rate is roughlyCtimesP, whereCis the number of changes that enter your systems in a given amount of time, andPis the probability that one of those changes breaks something.

Changes are getting bigger and there are more of them.Median pull request size grew 64%between July 2025 and June 2026, and the companies adopting AI the most havetwice the pull request throughputof those adopting it the least, so AI is pushing C up drastically.

IfCgoes up andPstays where it was, incidents go up, and I predict that is what will happen to any team that ships at the new speed with the guardrails it had before.

## Incidents are already going up#

I work atRootly, an incident management company, so I looked at our customers' incident rate, and among the customers who were on our platform throughout the last three years, incidents per customer nearly tripled on average. I cannot show that AI is the cause, and correlation is not causation, but there are signs, and I am not the only one seeing them:deployment frequency is up and so is the incident rate at most companies.

For example, earlier this year Amazon's retail site had four high-severity incidents in a week, and an executive's note to engineers acknowledged thatsafeguards around generative AI were not yet fully established.

More incidents is only half of what worries me, because more code reaches production, so more things break, and the people who would normally help you fix them are harder to find.

Engineering leaders have always worried about the bus factor, meaning how many engineers would have to be hit by a bus before nobody left on the team understands a critical system, and good leaders spent years spreading knowledge around so that number stayed above one. With AI, the person who merged the change may never have understood it in the first place, so the bus factor of that code starts at zero.

Now you are on call with an incident you cannot solve, so you run git blame, find who wrote the code, and ask them to sit next to you, and the answer you get might be: "Sorry mate, I didn't really write this. I just prompted an agent." Domain experts are thinning out too, because engineers are asked to do more and have less time to specialize, so the day you get a sev zero on one specific database, the person who really knows it may be out of reach. That means more incidents and less help, with a manager telling you to do more with less because you have AI by your side.

## We never made humans perfect, we built guardrails#

The instinct is to keep LLMs away from production, and a lot of reliability practitioners say they make mistakes, so they should not write code or push it.

But most LLM mistakes have a human equivalent: an agent deleting your database is the same mistake as an engineer running rm -rf on the wrong server. The argument sounds familiar too, because before DevOps, system administrators said the same thing about developers: they break stuff, so do not let them touch production.

We did not solve that by turning developers into perfect coding machines but by building guardrails and making our systems resilient, so that when a human was wrong, it was safe.

I believe the same strategy applies to LLMs, because GenAI screws up too, only ten times faster than us, so we need to scale up our guardrails.

## To keep P in check, use AI too#

To keep P itself in check, practitioners have to use AI too.

We cannot read every line anymore, because models write code much faster than we can, so AI has to review it for us. And it works: after letting AI approve its pull requests, Intercom reported thatdowntime from breaking changes dropped 35% while their deployments doubled.

AI also opens other avenues, and mutation testing is one: you inject small bugs on purpose to see whether your tests catch them. It was rarely used because it was too expensive to run, but LLMs make it cheap, and ina 2025 paperMeta reported that engineers accepted 73% of the tests its LLM-based system generated this way.

Risk triage is another. At Rootly, an agent in our CI/CD pipeline looks at every pull request and asks four questions: what is the blast radius if this breaks, does it touch the data layer, what type of change is it, and can we reverse it? If the combined answers add up to a high or very high risk, a human reviews the change, and otherwise it goes through without one.

Reversibility matters most to me, because we know faulty code will get in, so we made it safe to be wrong: at Rootly, everything ships behind a feature flag. If you can revert the moment you see a bad signal, a mistake costs very little. That is how we keep up while C goes up.

## AI can carry more of the pager#

Guardrails lower P, but some incidents will still get through, and AI SREs lower the cost of those and help you absorb the volume. They speed up investigation and let you look at more, because when the cost of looking is low you can investigate even the small glitches you used to ignore.

Google describesfive levels of autonomyfor AI in SRE, and at level 3 the AI acts without waiting for approval on bounded, well-defined cases. Not many teams are there yet, but some of our customers are, and they let Rootly's AI SRE investigate and resolve incidents on its own. I believe that is where the industry is heading: AI takes the routine incidents, humans keep the complicated ones, and an engineer can absorb a volume that no human could handle alone.

The catch is thatthe hardest incidents are what is left for people, who now get less practice. Aviation has a name for pilots who forgot how to fly without the automation: in 1997 American Airlines captain Warren Vanderburgh called them thechildren of the magenta, after the line a flight display draws for the autopilot to follow, and airlines answer with simulators and regular proficiency checks.

I think incident responders should do the same, practicing running incidents and sometimes investigating on their own, alongside the AI. At Rootly AI Labs we are exploring using LLMs to simulate incidents for engineers to troubleshoot, and we partnered with Uptime Labs so responders can practice their incident management skills.

Finally, keep an eye on the people carrying the pager, because if C keeps rising their load will too, so track the volume and type of alerts, the number of incidents, and the after-hours work. How we write software is changing, but that does not mean humans should be overworked.

AI-assisted coding is not going anywhere, and neither is the need for reliability, so when it all feels overwhelming, go back to the formula: C will keep rising, and P is the part you can work on.

Considersharing this post on Hacker Newsandsubscribing to email updatesto receive new posts.

## Sylvain Kalache

AI Labs lead and DevRel at Rootly. Former LinkedIn SRE and co-founder of Holberton School.

## Related writing

blog
Can Claude fix itself? From no to maybe
blog
AI handles incidents, engineers lose touch with their systems