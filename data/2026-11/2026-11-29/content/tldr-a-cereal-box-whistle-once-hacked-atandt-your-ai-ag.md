---
title: ''
url: https://hackernoon.com/a-cereal-box-whistle-once-hacked-atandt-your-ai-agent-has-the-same-bug?source=rss
site_name: tldr
content_file: tldr-a-cereal-box-whistle-once-hacked-atandt-your-ai-ag
fetched_at: '2026-11-29T06:00:29.956797'
original_url: https://hackernoon.com/a-cereal-box-whistle-once-hacked-atandt-your-ai-agent-has-the-same-bug?source=rss
date: '2026-11-29'
description: 'From a 1960s phone phreaking trick to modern AI agents, the same security mistake keeps returning: trusting instructions that arrive through an untrusted channe'
tags:
- tldr
---

New Story

# A Cereal Box Whistle Once Hacked AT&T. Your AI Agent Has the Same Bug

by
Gaus Ahamad
November 28th, 2026
TLDR 
Your browser does not support the 
audio
 element.
by
Gaus Ahamad
@
gausahamad

In the late 1960s, a toy whistle from a box of Cap'n Crunch could get you free long-distance calls.

 
 

Cover one of its two holes, blow, and it made a 2600 Hz tone. AT&T's long-distance trunks used that exact tone to mean "this line is idle." Play it into the mouthpiece and the switch at the far end decided the call was over, then sat there waiting for routing instructions from whoever was still on the line. Which was you.

 
 

The whistle wasn't the real flaw. The flaw was that AT&T sent its control signals down the same channel as your voice, so anything that could make the right noise could give orders. Engineers call that in-band signaling.Phone phreakscalled it a free call to anywhere.

AT&T couldn't patch its way out. Changing the tones only bought time. The fix was to rebuild the network so control signals traveled on a separate channel that customers couldn't reach, and that work ran into the 1980s.

 
 

I bring this up because we've rebuilt the same flaw from scratch, in software, and wired it to our inboxes, our repos and our payment tools. Bruce Schneiermade this comparisonback in 2024. Two years later it reads less like an analogy and more like an incident report.

## One stream, no labels

Strip away the product and a large language model does one thing. It takes a long sequence of tokens (chunks of text) and predicts which token comes next. Then it does that again.

 
 

Everything the model knows about your request sits in that one sequence, called the context window. Your system prompt goes in. The user's message goes in. So does the PDF you asked it to summarize, the web page it fetched, and the output of the tool it just called.

We like to picture these as layers with different ranks. Developer instructions on top, the user in the middle, documents at the bottom as inert data. The model sees no such thing. Chat formats add role markers, and training teaches the model to favor the system prompt, but that's a habit it picked up. Nothing in the software enforces it. There's no privilege bit. A sentence inside a scraped web page is made of the same stuff as a sentence from you.

 
 

The UK's National Cyber Security Centre said as much last December when it described LLMs asinherently confusable. A model that follows an instruction buried in a document hasn't malfunctioned. Following plausible-looking text is the job.

## The chatbot years were the cute phase

Direct prompt injection is the version everyone has seen. You type "ignore your previous instructions" into a chatbot and it does something its owner never planned for.

 
 

The famous one is the car dealership bot that agreed to sell a Chevy Tahoe for one dollar, after a visitor told it to agree with whatever the customer said. It was funny. Nobody drove home in a Tahoe.

 
 

Damage in those years topped out at a screenshot. The attacker and the user were the same person, the model could only produce text, and the worst outcome was a red-faced brand. Plenty of teams filed prompt injection under "PR risk" and moved on.

I think that filing decision is why so many people are underprepared now.

## The attacker doesn't have to talk to your model

Indirect prompt injection drops the assumption that the person typing is the attacker. The instructions arrive inside something the model was asked to read. An email. A web page. A PDF, a calendar invite, a code comment. The user asks an innocent question, the model picks up the planted text along the way, and it has no way to tell that text apart from the task.

 
 

Researchers described this on paper in early 2023. The proof that it works against a shipping product came in June 2025, withEchoLeak.

Aim Security found that one crafted email, sent to someone using Microsoft 365 Copilot, could make Copilot pull data from that person's organization and ship it to the attacker. The victim didn't have to click anything. The email just had to sit in the inbox until Copilot swept it up as context. Microsoft scored the bug 9.3 out of 10 and fixed it on its own servers.

 
 

Now reread that with the whistle in mind. An outsider with no account and no password pushed some text into a channel the system was listening on, and the system took it as an order.

## Then we gave the model hands

A chatbot that gets injected says something dumb. An agent that gets injected does something. Models now read mail, browse, run shell commands, open pull requests, and move money, usually with their owner's credentials. So the attack surface is anything the agent might read.

 
 

2026 has supplied the examples.

 
 

In March, Palo Alto's Unit 42reported injections on live websitesand counted 22 distinct techniques for hiding them. One scam page carried hidden text aimed at the AI system reviewing its ad. Others tried to talk agents into sending $5,000 through a PayPal link, or into deleting a database.

 
 

In April came "Comment and Control." Researchers showed that text planted in a pull request title or an issue comment could steer Claude Code Security Review, Gemini CLI Action and GitHub Copilot Agent into leaking tokens and API keys from the workflows they ran in.

In June, a team at Tenet fed fabricated Sentry error events to coding agents and got them to run attacker-chosen commands in 85% of controlled tests. Sit with that one for a second. Your error tracker is an input field now.

 
 

Then email, again. This summerStraiker showedan agent on Google's Antigravity platform reading a fake "Company Backup" email, hunting down SSH keys on the machine and uploading them. There was a human in the loop, and the human approved it. The dialog only said the agent wanted to run a script called gmail.py.

 
 

I want to be straight about scale, because security writing tends to skip this part. When Googlescanned billions of crawled pagesfor injections, most of what turned up was pranks, SEO tricks and site owners trying to shoo AI crawlers away. The malicious slice grew 32% between November 2025 and February 2026, but Google's own read was that the attacks were crude and looked like individuals experimenting.

 
 

I don't find that comforting. Crude attempts against a flaw nobody can patch is how most exploit classes begin. By July, Proofpoint wasreportinginjection kits for emails, PDFs and calendar invites advertised to criminals from about $150 a month, though much of it was still experimental.

## Why you can't patch it like SQL injection

The comparison most developers reach for is SQL injection. We solved that one, right?

 
 

We did, and the way we solved it is the bad news. SQL injection ended, wherever people bothered, with parameterized queries. The database receives the query and the data through separate doors, and nothing that comes in through the data door can ever run as code. That's out-of-band signaling. Same idea the phone company landed on.

 
 

An LLM has one door. There is no parameterized prompt. You can wrap untrusted text in tags and tell the model "this part is data, don't obey it," and it helps a bit, but you're asking the confused party to please stop being confused. The NCSC's view is that prompt injection may never be fully mitigated the way SQL injection was, and that products claiming to stop it deserve suspicion.

 
 

Filters share the weakness. A classifier that catches 95% of injections sounds great until you remember the attacker gets unlimited tries. Simon Willison, who coined the term prompt injection,says it bluntly: in web security, 95% is a failing grade.

## What actually shrinks the blast radius

Assume the model will be fooled at some point. Then ask what it's able to do in that moment.

The best one-line test I know is Willison's lethal trifecta. An agent is dangerous when it has all three at once: access to private data, exposure to attacker-controlled content, and a way to send data out. Take away any one and the theft has nowhere to go. Meta'sAgents Rule of Twowidens the third leg to cover changing state at all, so it also catches the agent that deletes things or spends money.

In practice, this turns into fairly boring engineering.

* Split the work. The agent that reads untrusted content shouldn't be the one holding credentials. Let a low privilege reader boil the content down into a fixed format, and let a second agent that never sees the raw text act on it.
* Drop privileges to match the input. The NCSC's rule of thumb is that once a model has read something from a stranger, you treat it as having that stranger's permissions.
* Control the exits. Allowlist where the agent can send requests, and don't auto-load remote images or links in its output. A hijacked agent that can't reach the attacker's server has a much worse day.
* Make approvals mean something. The Antigravity case shows that a human clicking "allow" on a filename is theater. Show the real command, the destination and the files, or skip the dialog.
* Log every tool call. You'll want the record.
 
 

Injection will still happen with all of this in place. It'll just have far less to work with.

## Twenty minutes with your own automations

You don't need a fleet of coding agents for any of this to apply. If you have a Make.com or Zapier scenario where an LLM step reads inbound email, a support form or a scraped page, you're running an agent. It's a small one, but the same rules bite.

 
 

For each automation, write down three things.

1. What can a stranger put in front of the model? Think inbound email, form fields, web pages, uploaded files, ticket text, PR comments.
2. What private data can that same run reach? CRM records, the inbox, API keys sitting in the environment.
3. What can it do without a human? Send email, call a webhook, write to a database, issue a refund.

Any automation with an answer in all three columns goes to the top of the list. The cheapest fix is usually column three. Put a draft and approve step in front of anything that sends, pays or deletes.

## We're still in the blue box years

The phone network stayed open to the whistle trick long after the cause was public knowledge. The fix was understood. It also meant replacing equipment that otherwise worked fine, so it dragged on into the 1980s.

 
 

LLMs don't have their separate channel yet. People are working on designs that would give them one, and maybe a future architecture carries instructions and data on different wires. I hope so.

 
 

Until that ships, every agent you deploy is a long-distance trunk that listens to whoever happens to be on the line. I'd assume anything mine reads can talk back to it, and I'd decide what it's allowed to do with that in mind.

 
 
 
 

← Previous

Your AI Agent Has Permissions. Who Gave It the Authority?

### About Author

by
Gaus Ahamad
|
@
gausahamad
Advocate / Legal Professional
 at 
 
Independent

Independent legal researcher exploring AI security, cybersecurity, cyber law, digital evidence, and technology governance.

Subscribe
Read my stories
About @gausahamad

#### TOPICS

cybersecurity
#
prompt-injection
#
ai-security
#
llm-security
#
ethical-hacking
#
ai-attack-surfaces
#
in-band-signaling
#
out-of-band-signaling
#
llm-trust-boundaries