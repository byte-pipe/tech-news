---
title: Agents, Who You Gonna Call? - by David Levy
url: https://dslevy.substack.com/p/agents-who-you-gonna-call
site_name: tldr
content_file: tldr-agents-who-you-gonna-call-by-david-levy
fetched_at: '2026-12-11T01:24:52.456012'
original_url: https://dslevy.substack.com/p/agents-who-you-gonna-call
author: David Levy
date: '2026-12-11'
description: Startups’ code says the workbench first. Will the business stack come after?
tags:
- tldr
---

# Agents, Who You Gonna Call?

### Startups’ code says the workbench first. Will the business stack come after?

David Levy
Dec 10, 2026
Share

A STAX Note from Porch Capital.

In October I argued thatsoftware is meant to be called, not clicked; i.e., agents will use more software than end users. Not a particularly profound observation at this point. 🙄 Agents already dominate AI token use onOpenRouter, where agentic API keys used 76% of all tokens in October, up from 8% a year earlier. The harder questions are who is wiring this up now and what they’re calling.

So I asked STAX to look in the one place startups can’t help but show their work: their code.

Short answer: agents are wired to call your developers’ tools. Not your CRM. Yet. The AI money took the same road (coding first; support, legal, and healthcare all under 3 cents on the wage dollar), and I’m betting the calls follow it into the business stack. When they do, “can an agent call it?” becomes the question every software buyer, and investor, has to ask.

### MCP, in English.

MCP (Model Context Protocol) is a standard, not a product. Anthropic ($ANT) created it in late 2024, and everybody, well, standardized on it. A year later, Anthropic gave it to the Linux Foundation’s new Agentic AI Foundation, whose top-tier members include OpenAI, Google ($GOOGL), Microsoft ($MSFT), and AWS ($AMZN). It’s the plug that lets an AI agent call a piece of software. (It’s also theMaster Control PrograminTron, the original rogue AI, which absorbed every program it could reach. No comment. Also, Tron was my favorite movie when I was about ten.) Two things show up in a startup’s public code, and they mean different things:

* Building with MCP(the SDK in their dependencies): the startup is building MCP into its software, often to make its own product callable by agents. Call it a rough proxy for supply.
* An MCP config file:the team is wiring its own AI coding tools to other apps. That’s demand, and the servers listed in those files are breadcrumbs of what their AI coding tools are pointed at.

### What STAX can see, and what it can’t.

Before the numbers, the fine print, up front (again) where it belongs.

Everything about MCP below comes from public code: the dependency files and config files in startups’ public GitHub repos. That’s about 3,400 of the ~12K startups STAX tracks, and plenty of those repos are side projects rather than the “real” product. A startup that builds with MCP in a private repo is invisible to STAX. So the counts are floors, and the shares lean toward companies that work in the open, which likely skew technical.

STAX reads more than code (sites, docs, DNS, job posts), but today none of those STAX channels flags MCP use. That’s next on the list. The only outside view we use isthe official MCP Registry, which counts what’s published, not what’s used.

It’s not the whole picture, but it’s the part STAX can measure honestly right now, and the curves go back two years because code carries its own dates. They’re reconstructed from today’s repos rather than monthly snapshots, and STAX reads the 30 newest repos per company, so the early months may run low.

### Building for agents went from rounding error to one in six.

Among the ~2,500 startups STAX tracks with readable dependency files:

* Building with MCPwent from 0.4% in December 2024 to about 10% by October 2025, and 16.0% in November 2026 (405 of 2,538). It’s flattening now, as early curves often do once the early adopters are in.
* MCP config fileswent from almost nothing in early 2025 to 2.6% by December 2025 and 15.2% in November 2026 (385 of 2,538), and that one hasn’t topped out. It started bending up in February 2026.

So the supply side came first and is leveling off. The wiring side came later and is still climbing, though November’s gain was the smallest since December 2025. The gap is nearly closed: in September, 49 more startups were building with MCP than wiring it into their own work; by November, just 20 (405 to 385 of the same 2,538). In other words, almost as many startups now wire agents into their own work as build products for agents to call, and the wiring line has the momentum.

### The integrators tell you where the demand is.

Some startups build tools that other AI teams plug in: model gateways likeLiteLLM, evals and observability likeBraintrustandArize, agent tools and hosting likeArcadeandBlaxel(now part ofBaseten), and chat interfaces likeassistant-ui. To be useful, their code has to work with whatever model or framework the customer already picked, so many support five or more rivals in the same category. STAX counts 69 of these integrators among startups with public code. They’re a small panel, not the market, but when they add support for something new, it’s usually in response to, or ahead of, customer demand, which makes them a decent early read on demand.

* Anthropic:supported by 6 of them in January 2024; 60 now.
* OpenAI:21 to 63.
* Building with MCP:0 to 51.
* Claude Agent SDK:0 to 26 in about a year.
* OpenAI Agents SDK:0 to 31.

The agent SDKs went from nothing to more than a third of the panel: Claude’s in about a year, OpenAI’s in about 20 months. Over the past year, the Claude Agent SDK climbed fastest of any tool on the panel, from 3 to 26.

The outside numbers point the same way, with a grain of salt. The official MCP Registry is growing fast:API Trackercounted 44,805 registry records on October 17, and53,075 recordson November 1. That’s up about 18% in two weeks, and those are listings, not products or users. There’s no shortage of them. Which servers get used is the question, and that’s what the config files below start to answer.

### What they connect to: mostly the workbench, so far.

STAX read all 1,079 config files, from ~410 startups with public code, that tell their AI coding tools which servers to connect to. The servers that recur are developer kit staples:Playwrightat 13 of the 388 startups whose files list servers,Chrome DevToolsandGitHubat 9 each,Figma($FIG) andLinearat 7, andSentryat 6. Business apps barely register:Slack,HubSpot($HUBS), andAtlassian($TEAM) at 2 startups each, and Salesforce ($CRM), Notion, and Intercom at 1. Most of the rest is a long tail: 541 of 579 servers show up at just one startup. Business-side connections may also live where STAX can’t see yet: private configs, hosted agents, and company-wide admin settings.

Per tool, those counts are thin. I wouldn’t hang a ticker on any one of them. But a connection is a breadcrumb of use, and the breadcrumbs say agents are being pointed at the build first. That’s partly by design: these files belong to AI coding tools, and the people writing them are engineers wiring agents into their own work. The business side is ready. Slack, HubSpot, and Atlassian already ship MCP servers. What STAX isn’t seeing much of yet is the wiring, and my, well, call is that it comes next, as agents move from writing code to doing the work around it: updating the CRM, closing the support ticket, sending the invoice.

### The precedent for what comes next.

AI money already took this path.Menlo Ventures estimatesenterprise spend on AI coding apps runs at roughly $34B a year, about 13.6 cents for every dollar of US software wages. Customer support gets 2.2 cents, legal 1 cent, and healthcare less than half a cent. Menlo’s explanation for why coding went first: it gives agents an environment where they can act, workflows they can learn, and results they can check. Coding came first for the spending, and it’s coming first for the wiring. My bet is the rest follows the same path for both: as support, finance, and legal give agents the same things (room to act, workflows to learn, results to check), the money moves, and so do the calls. (Menlo’s figures are its own estimates from a survey of US enterprises, so read the cents as rough. Menlo also invests in Anthropic.)

When that happens, being callable becomes part of the product, and the business apps reachable by agents get used more. STAX will be watching for it. Next, it counts these connections as a signal of their own, checked against each startup’s stack, and tracks the business-tool libraries (Slack, HubSpot, Salesforce, Stripe, and friends) in startups’ code. If business apps don’t start showing up there over the next couple of quarters, I’m early at best, and I’ll say so.

### Who you gonna call, From the Porch.

A year ago, 2.4% of startups with readable code had wired agents into their own work. Now it’s 15%, and those agents are pointed at the workbench: browsers, code hosts, design files, bug trackers. If the calls follow the money, the business stack is next, and that changes what makes a business app worth buying. Seats count the people who log in. Agents don’t log in; they call. The apps that pick up will get used. The ones that don’t will get routed around. For investors, that’s the new question to ask of any business app: can an agent call it, and does the app get paid when one does? Atlassian is already testing an answer: when an AI tool pulls enriched context through its MCP server, that usesRovo credits, and since December 3, use beyond the included allowance gets billed. The flip side: an app could get called more often than it was ever clicked and still make less money. That’s the tension to watch. Seat-priced apps with no way in for agents are the ones I’d ask harder questions of. And the first business apps to show up in these config files are worth watching closely, because if coding is any guide, that’s where the money goes next.

Who you gonna call? For now, GitHub. Next, I’m betting, your CRM. Then maybe your accountant. And your lawyer.

AI disclosure:I use Claude, ChatGPT, and Gemini to help research, edit, make pictures, and befriend agents and robots. The ideas, analyses, and opinions are mine (and when I’m wrong it means I was just kidding).

Financial disclosures:I’m long $NVDA, $CRWV, $NBIS, $AMZN, $MSFT, $GOOGL, and $NFLX and hold an equity interest in Crusoe through an SPV. I’m a venture partner atKarmel Capital, whose current portfolio includes Crusoe, Fluidstack, Lambda, and Nscale, and which previously invested in CoreWeave. I’m also a venture partner atEntrepreneurs Roundtable Accelerator, an LP inEniac Ventures,Factorial Capital, andSymmetry Peak, and an advisor toMakora. STAX is a Porch Capital product. These affiliations create potential conflicts; the views here are my own. Nobody paid me to write this (though I’m happy to take your money). Positions are subject to change. Not investment advice.

Share