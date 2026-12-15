---
title: AI Undermines Decades of Research on Human Happiness – fast.ai
url: https://www.fast.ai/posts/2026-12-15-ai-miserable
site_name: tldr
content_file: tldr-ai-undermines-decades-of-research-on-human-happine
fetched_at: '2026-12-15T11:39:08.585135'
original_url: https://www.fast.ai/posts/2026-12-15-ai-miserable
author: Rachel Thomas
date: '2026-12-15'
description: Understanding why the current AI trajectory is making you miserable
tags:
- tldr
---

This is part 2 in a series. Readpart 1 here, about how the current AI trajectory undermines decades of research on effective problem solving. These essays are based on an invited keynote I gave at NeurIPS (Neural Information Processing Systems Conference)Education Track 2026.

AI is making a lot of people unhappy. A successful and well-respected developer wrote that he spent two months barely sleeping, wasting excessive tokens manically creating numerous software projects. Once his initial enthusiasm wore off, he realized his projects weren’t actually useful and didn’t work as intended. He titled his post“Agent Psychosis”. Another engineer wrote of thefutility and isolationhe feels now that he can no longer connect with other humans through open-source contributions, since projects are so flooded with AI-generated code. OnHacker News, people commiserate over the frustration of arguing with AI agents that over-complicate their requests and assume constraints they never specified. There is anentire genre of academic papersdocumenting the stubborness with which AI resists doing what you ask it to.

Decades of psychology research and empirical studiesgive a clear reason on why humans would be so miserable in this situation. Humans find the most fulfillment when three core needs are met: mastery, autonomy, and connection. Yet our current approach to AI is deeply corrosive to all three of these needs.

This isn’t a property inherent to technology or to AI, and we could choose to design systems to support human flourishing. But the major AI companies have chosen other priorities.

There are many paths for potential AI development; let’s explore some that strengthen human autonomy and human mastery. (Photograph by Nik Lemesh)

I amnot against AI. In fact, I’ve been working in AI for the last 10+ years. AI is a powerful and useful technology. The most influential AI companies are ignoring and actively undermining what we know about human flourishing, and this disturbs me.

## AI over-helpfulness undermines human mastery

AI often tries to do too much for us. It’s overly helpful. Take a student who’s stuck on an algebra problem. The classic thing that an LLM does is to give a thorough solution, explaining each step in detail, even providing an overarching principle such as “use inverse operations to isolate the variable.” In contrast, what learners want and need is much simpler: a hint that still leaves them room for the satisfaction of figuring out the answer.

With LLMs, less would be more useful

Decades of research and experimentation went into the development ofself-determination theory, the findings that mastery, autonomy, and connection are critical for human well-being. Jeremy Howard gave an excellent overview of the topic in his recent keynote,Growing on Purpose: The work that makes you. When AI is too “helpful”, it undermines our ability to maintain and develop mastery.

A team of Google researcherswrote about how current LLMs contradict best practices on teaching and learning. They were trying to steer LLMs with prompts containing state-of-the-art instructions on what makes for good tutoring, yet found that the LLMs often ignored their directions. “There are limits to how much you can push the behavior of generative AI away from the core principles that were ingrained into it during the pre-training and instruction tuning phases of its development.” Our prompts at the end are relatively small compared to that training.

Pre-training and instruction tuning is focused on values contradictory to best practices for teaching, learning, and problem finding

This is often framed as a problem in education, but it’s a problem for all of us. My colleagues and I want to keep our skills sharp. We want to continue to master new skills and learn new topics. Learning isn’t just for students. It’s something that anyone who is trying to stay at the top of their field needs.

## It’s dangerous to outsource everything

There are tasks that I want to outsource completely. For instance, I have been driving since I was a teenager, but just a few years ago, for the first time, I got a car that has a rear-facing camera. So when I put it in reverse, I can see a camera image on the dashboard of what’s behind me. It makes parallel parking so much easier. I’ve been de-skilled in this area, and I don’t mind. I’m happy to outsource this and use this tool that helps me.

However, there are other tasks where it’s super important to me to build my own understanding, and writing is one of those. Whether I am writing essays or talks, I put a lot of time into my writing. This is not something I would outsource, because the writing process is part of how I make my own thoughts more precise, and better clarify my own understanding, and that is essential. It is also part of how I show respect for my readers’ and my audience’s time. There are other tasks that I would rate in between these extremes on the outsouce to understanding continuum.

The companies building the AI models aren’t interested in helping you build your own understanding

The issue is that the default with most AI systems is to outsource everything completely. The idea that humans should be outsourcing everything is quite dangerous, particularly in light of what we know from self-determination theory, where mastery is a core part of human flourishing and human well-being.

The aptly-named paper“AI Agents Push Humans Out of the Loop”observes that human cognitive requirements are treated as “governance add-ons that can be adapted into AI agent systems after they are developed”, not as first-class concerns.

## AI undermines our autonomy

I think we’ve all had the frustration of pleading or arguing with an LLM to do what we want.This website is a parody(not actually Claude) where you want to change the “add to cart” button of a website to be blue, but not the other buttons. And this shows an extended argument in which the LLM makes mistakes and then overcomplicates things, using 23 different agents. It does a forensic analysis of the token architecture to see what went wrong with the earlier attempts.

This was a parody, but the frustration it captured was relatable for me and many others.Hacker News readerscommented about how AI will often rigorously try to ensure backwards compatibility for a project that is two hours old and has zero users. This also illustrates a common pattern of LLMs imposing additional constraints that you never set, and not necessarily telling you what those constraints are.

You are very limited when the only interaction modality is typing into a box, and that’s the one way you have to plead with the AI to do what you want. This does not give you the sense of autonomy crucial to self-determination theory. WithSolveIt, we have given users a much broader range of ways to interact and direct the AI, but this is unusual compared to other AI products.

## AI violates flow

For many of us who have gone into coding or other creative work, part of what we like about it is flow: that full absorption and energized focus. This concept was first formalized by the psychologist Csikszentmihalyi in the 1970s. He asked, “What constitutes a good life? Viewed through the experiential lens of flow, a good life is one that is characterized by complete absorption in what one does” (Csikszentmihalyi and Nakamura, 2002).

In his 1990 best-selling book, he described flow as “a sense that one’s skills are adequate to cope with the challenges at hand, in a goal-directed, rule-bound action system that provides clear clues as to how well one is performing.” You can see in the charts below that skill and challenge should be adequately matched. In his later work, he increasingly focused on how the optimal state is tasks that require both high challenge and high skill.

Optimal flow occurs when high challenges can be met with a high level of skill

The way that AI agents are currently designed violates these requirements of flow. When the AI is overly helpful and does too much for us, it doesn’t let us experience that higher level of challenge that we could meet with a higher level of skill. Another characteristic of flow is that a person has a sense of control over themselves and their environment. But when we’re pleading with AI about what we want it to do, we do not get a sense of control.

AI often offers us pseudo-choices, but these are not true autonomy. Giving overly complicated choices, where the user likely may not understand either option, is not actually autonomy, even if it might feel similar to it in the short term.

This is pseudo-autonomy

## Design Fixation

Now I have an activity for you. Pause for a moment and try to design an inexpensive, disposable, spill-proof coffee cup. Here’s an example that doesn’t really work, because the straw will leak when the cup is tipped over on its side. And as you can see in the diagram, this cup would also leak if it was squeezed, and then the hot liquid shooting out of the straw could burn somebody’s mouth. So take a few moments and see if you can come up with a better design. You should pause now.

Coffee cup design from Jansson & Smith, 1991. This one will leak.

I actually made this task a lot harder for you by giving you this flawed example. It probably contaminated your thoughts and made it tougher to think of a good design. This is whatresearchers found in the early ’90swhen they tested this with a group of industrial design students. One group was shown that diagram when they were given the task; the other group did not see the example. The students who were shown the diagram were much more likely to come up with designs that leaked, as well as designs that had straws and mouthpieces like the one they were shown. Their designs were less flexible and less original.

This is known as design fixation, and this trait makes it hard for us to truly ignore or disregard AI’s unsolicited suggestions. They did a number of variations on this and in all cases, those that were shown an example first were much more likely to come up with similarly flawed designs that didn’t meet the requirements.

Even if I reject AI’s unsolicited suggestions here, they will likely influence my ability to brainstorm my own ideas (as shown by the research on design fixation)

So when we ask AI to do something, such as come up with a function that loads your results, and AI not only does that, but then goes on to give us suggestions of what to do next, this is causing design fixation. These suggestions are going to shape what you can then think of on your own, if you haven’t had time to think about where you’re going with your project. They can limit our creativity and undermine our autonomy.

## There isn’t just one path for AI

The reason I share these failures (how AI can limit our thoughts, undermine our autonomy, and make it harder for us to do the hard work of problem finding by only emphasizing the problem solving step) is because there’s not just one fixed path for AI. People often talk about AI or superintelligence as if we’re going in a very clear, linear direction. Debates focus on whether we should slow down, pause, or even stop AI development. But people far, far less often talk about questioning the direction itself, and whether we should continue working on AI but in different directions from the ones we’re going in.

I am more interested in changing directions altogether

Helen Toner wrotean interesting essayin which she proposed that instead of asking “can you scale language models to AGI?”, it would be more useful to ask “are we on a good branch of the tech tree?” Helen describes both sides of this issue without weighing in. As downsides of our current branch of the tech tree, she lists issues such as: the capability-reliability gap, where AI can do very impressive things but not reliably, and depending on your application, that may not be that useful; that there isn’t a good middle ground between the broad, general-purpose training of the models and narrow context windows; and that the cost of continued scaling is hundreds of millions of dollars.

We are on just one possible branch of the tech tree. Image from Helen Toner’s “Unresolved debates about the future of AI”

Different approaches are needed at every level of what we’re doing: design and user interfaces, the granularity of user controls, product decisions, what to optimize for, what values are embedded. All of these things depend on the underlying systems. With different answers to this list, we might find that the underlying systems we are using are not the best approach.

I want people from varied backgrounds involved in the design and development of AI because I want us to consider different directions we could go in, and different values and goals that could motivate our work. I think that understanding AI well is just as important as ever. You don’t have to follow the path that everyone else is laying out for you. And we need people to understand how these models work so that they can innovate, propose alternative options, or push back on misaligned values.

Nobel laureatesDaron Acemoglu and Simon Johnson wrote: “Do not be fooled by the monumental technological achievements of humankind. Shared visions can just as easily trap us. If most researchers are working on a particular way of advancing machine intelligence, others may follow faithfully or even blindly in their footsteps. Although general-purpose technologies can be developed in many different ways, once a shared vision locks in a specific direction, it becomes difficult for people to break out of its hold and explore different trajectories that might be socially more beneficial.”

This was part 2 of a 2-part series. You canread part 1 hereor watch the video version of both:

Thank you to Jeremy Howard for his feedback on earlier drafts, to Nathan Cooper for telling me about design fixation & problem finding, and to the organizers of the NeurIPS education track for inviting me to keynote.