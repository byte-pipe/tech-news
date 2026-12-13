---
title: Agents write 99% of my code. Here is what I still do.
url: https://newsletter.techworld-with-milan.com/p/agents-write-99-of-my-code-here-is
site_name: tldr
content_file: tldr-agents-write-99-of-my-code-here-is-what-i-still-do
fetched_at: '2026-11-27T10:36:32.730069'
original_url: https://newsletter.techworld-with-milan.com/p/agents-write-99-of-my-code-here-is
author: Dr Milan Milanović
date: '2026-11-27'
description: 'AI and me in 2026, part 1: how I build software with agents, and the two things I keep.'
tags:
- tldr
---

# Agents write 99% of my code. Here is what I still do.

### AI and me in 2026, part 1: how I build software with agents, and the two things I keep.

Dr Milan Milanović
Nov 26, 2026
13
1
1
Share

Now, after three years of using AI tools, we all have the same question: how much should you use AI for different parts of your job and life? Today, I use it in different cases, and I’m going to explain it in two parts. This is the first part, where we talk mostly about my job, coding, and some side projects I've done. In Part 2, we are going to talk more about my writing, how I use AI daily, which tools I pay for, how I rank them currently, etc. So stay tuned in two weeks.

When I try to remember which tools I used in 2023, there were only ChatGPT for research and Copilot for coding. But today, agents write 99% of my code, AI sends emails for me, and I've also managed to build some great stuff on the side with it. I’m always an early adopter or in the majority, so I tend to push AI to the limits, but first I try to see real, proven results. Yet I try not to make things as complex as many do.

In all of these cases, my workflow is a short loop: I define what I want, check what I got back, and give feedback. After 25 years of building software, this short loop is the core of what I do know. AI is doing everything else.

For me, a major change happened in November 2025. This is when Opus 4.5 was released as a breaking point (exactly one year ago). From that moment on, I knew agents could code as we do. You could not see hallucinations anymore, and the model was rarely wrong. Of course, I kept reviewing every line of code for several months, but now I do that only for important changes.

So, today’s issue will cover:

1. Coding, where agents write 99% of my code* How I code in three parts, and which two parts I managed to keep even with AI agents.
* How I make changes: a real plan, reviewed by a second model.
* You will see one example of a change from start to finish.
* The rules file and my AGENTS.md I use every day, now open-sourced on GitHub.
* Six prompts you can copy, and my Claude Code sheet.
* What services I enable for agents so they can reach everything they should, via the command line, MCP, a read-only database, and Azure.
* Skills I use daily, including eight public sets and the ones I use most.
2. Side projects next to my main job* A webshop I built for my wife’s business, where I read almost no code.
* Google Ads for the shop, run by the agent.
* Some smaller tools I built in the meantime.

So, let’s dive in.

## Black Friday: 40% off my book and everything in my shop

This issue is about what AI changed in my work. My book,Laws of Software Engineering, covers the laws about systems, teams, and decisions that AI did not change. Until Monday, November 30, at 11 pm CET, it is $14.39 instead of $23.99, and theaudiobookis $11.99 instead of $19.99. The links apply codeHIPP0J8for you.

Everything inmy Patreon shopis 40% off too, with code26670. There are 20+ products there currently: The Ultimate .NET Bundle, Design Patterns in Use, my LinkedIn course, the Premium Resume Package (2026 edition), Notion and Miro templates, e-books and essay collections.

Get the book for $14.39

## 1. Coding, where agents write 99% of my code

I split my work into three parts. First, I define what I want to do, then the implementation, and then judge whether it is done properly. Then, I adjust in a feedback loop.

A few years ago, I did this myself from start to end, but today AI agents handle the middle part. Defining and judging the results now take more time than before, because I need to be sure I got what I wanted, at the quality I need. These two parts matter more for the results than the model itself.

A few years ago I did all three parts. Now the middle goes to AI.

How I define what I want is usually as simple as these four lines:

1. What I need, in one sentence.
2. Who it is for.
3. Any limits: budget, time, or what I don’t want to change.
4. How we will know that the result is good (validation).

### How I make changes

I mostly code by using Claude Code, a coding agent from Anthropic, in 80% of cases; in 20% I use Codex. Until June, I mainly used GitHub Copilot, but when they changed pricing policies and it became much more unstable, I stopped using it.

I moved all my coding work from my laptop to a Mac Mini (M4 Pro with 48 GB of memory and 2 TB SSD storage) this summer, so I just SSH into it and run.

When I need to do anything non-trivial, I first define and give my spec to Claude in Markdown file withOpenSpec, so it writes a plan based on the current codebase. Then I do a few rounds of feedback before Claude starts implementing because it is cheaper to do it when it is on plan. Then I give the plan to another model (e.g., GPT-6 Astra).

A plan for a feature usually has a goal and a few rules, such as “the test suite stays green”, “no secrets in the repo”, etc. It finishes with a list of what the review must cover.

Here is an example for one of my recentside projects:

The plan from one of my side projects. It includes the goal, the constraints, and what the review should focus on.

Usually, when another model reviews the plan, I get some things to improve before we implement. This is the case because models are trained differently, so they don’t share the same blind spots.

Implementation is always done with proper code coverage (I tend to be 80%+). For bugs, Claude Code first writes a failing test before fixing it. For a while, I tried running multiple Claude Code sessions at the same time, but I found it time-consuming, so I tend to focus on one or two at a time today.

When finished, Claude Code must check that all tests pass, that the command ran, and that a file with notes that includes all changes is created. This file explains if we changed anything in the plan. A new Claude Code session first reviews these changes.

What I usually do is check the main and critical parts of the diff. I then try using the app from the user side to see if everything works as it should. Just a few months ago, models weren't as good as they are now, so I reviewed their output much more than I do today. For one of my projects, I don’t review code at all (more about this in section 2).

The image below shows the whole process for complex changes and how I do it:

Green steps belong to the agent, purple steps to me.

Yet, I still check all the important, major changes. For example, when I recently updated myAzure Cheat Sheet, it had wrong counts and missed some important Azure services. I caught it this time because I added a script that fails when a similar issue occurs. I added a green run to the definition of done for that project.

I do this for two reasons: I need to be sure what we are going to do is correct, and I also need to understand what the agent will do. Thistalk on understanding AI-generated codehas some great ideas for asking Claude Code to check your changes step by step.

My 
Azure Cheat Sheet
 side project

Another thing I use is theClaude in Chrome extension, which lets Claude access and test apps on my behalf (since I’m already logged in). When something needs to be checked in the web app, Claude can do this in this way. Also, sometimes I define tests in Markdown and let Claude test them for me by using this extension.

Claude in Chrome extension (Source: Anthropic)

### One change from start to finish

Let’s look at an example of a real change I made for my latest side project,aztree. This is an open-source tool that shows Azure usage as a map. In version0.4, I added the following features: bill split by tag, a monthly Azure forecast, and a list of resources that spend money even though they weren't used.

1. The definition.First, we did a quick brainstorm of what I wanted and settled on a few open questions. Then the agent wrote this down into a design file. The agent called three different Azure APIs and noted what they returned. Then it wrote down the plan, including the goal, constraints, review points, and seven tasks. I checked it and adjusted a few things I wanted to see in the app (seeing side-panel lists read as a plain ledger).
2. The middle.Then the agent implemented all seven tasks, with each task starting with a failing test and ending with a commit.
3. The judgment.Now a new session reviews the whole branch, and a new commit fixes what was found. The last two steps are mine; I checked the real Azure usage on our Azure subscription and said to release it.Version 0.4.0went out.The commits are public.

### The rules file

For every project, I have a few rules that I defined over time that every agent reads before every session (noted down in CLAUDE.md). It includes what it needs to do before, while, and after writing code. I also added a self-correction rule at the end, so this file extends over time: every time I correct a mistake, the agent adds a new rule. This ensures I don’t get the same problem twice.

The first section of the rules file in one of my work projects.

### My AGENTS.md

As this file grew over time for each project, I decided to create a clean, short version based on what I learned from different projects and put it on GitHub.My AGENTS.mdhas 63 lines and is free, so you can copy it. In this version, the agent will propose a new rule, but you decide whether to include it.

Why I prefer AGENTS.md today is because it is anopen formatthat Codex, Cursor, Copilot, and many other coding agents can read. It is used now by more than 60,000 open-source projects. Since September, Claude Code can read it too, so you don’t need CLAUDE.md anymore (Claude will read AGENTS.md if there is no CLAUDE.md in the project). For Gemini CLI, you need just one setting, and the README will show it.

Why I tend to keep it short: because all the evidence favors it. Astudy from ETH Zurichtested rules files on real GitHub issues. What they found is that those files didn’t raise the success rate for the agents, but the costs went up by 20% or more. The thing is, these repo overviews didn’t help much. So I don’t include an overview; each line is a clear instruction.

One line in my file comes from asecond study. This study ran two agents on 40 Python projects, and the rule files and code didn't match. The agents followed the old file in 90% of cases. So, in my file, I tell the agent to follow the existing code structure.

Here is an example of my AGENTS.md file:

The first half of my AGENTS.md. The full file has 63 lines and is on GitHub.

Even with this short file, agents forget a rule from time to time or do it the wrong way. So I then correct it, and the agent proposes a line for the file.

### My six prompts you can copy

Here are prompts I use on a daily basis:

1. Ask for a plan first. You can write: “Let’s first write a plan, and don’t implement anything yet.” Then, you review it and comment. You start implementation when the plan is good enough.
2. Let it ask you. You may add: “If you have any doubts, ask, don’t guess.” Aguide from the Claude Code teamadds a second step. You can also ask a model what you have forgotten to ask.
3. Use a second model. When you create a plan, you can give it to another model for review and ask: “Review the plan and find if there is anything wrong.”
4. Review in a fresh session. Always use a new session when you do a review, because new sessions didn’t see the reasoning behind changes you made. This helps with the problem of the agent grading its own work.
5. Ask for evidence. You may say: “Give me a test output and the commands you ran. Give me all places you moved out of the plan.”
6. Ask for one more check. Before you finish, you can ask, “Check all once again and tell me if you left out anything.”

You may find all of these prompts inmy AGENTS.md repo. It’s sitting next to a plan template and my four-line definition.

If you use Claude Code for coding as I do, here is the sheet with commands and best practices you may find handy.

My Claude Code sheet

### What the agent can see

In general, when I define a goal and a plan, I want my agents to finish everything without me babysitting them, while also giving them enough context so they make fewer mistakes.

In my projects, I allow agents to access a few things:

#### 1. Command line

I tend to use CLIs from many vendors, and agents can use them too. In this way, agents can run programs I already use, such as dotnet, git, sqlcmd, terraform, Azure CLI, and more. In one repo, I have more than 200 command patterns and no MCP tools at all.

In July, our website was slow every afternoon for several days, but we wanted to keep load times under one second during peak periods. Then, the agent ran this check and wrote a result in the plan.

One of the checks the agent ran in July

The average was between 22 and 177 ms. In the second check we did for another service, this target wasn't met, and we fixed it the same day.

Regarding MCP, I don’t use it much for coding, except for two.Microsoft Learngives my agents access to Azure docs, and I use it mostly for plans where the agent needs to check something against Azure docs. And another one isContext7, which does the same thing for libraries. Agents use it to read the current APIs (so they don't depend on training data, which can be outdated).

Outside of coding, I use MCP more, with each one connected to a different app I use daily, such as my Todo app, post scheduler, mail, calendar, docs, and more. But more on this in Part 2.

#### 2. Database

Another useful service I expose to my agents is the database, of course read-only. This is mostly for the development environment and local usage. How I use it: before writing a query, it can check column names and types; read a sample of real rows from the database; and check indexes. This helped me find empty values and duplicates that the code needed to handle.

For production databases, I also created a separate read-only login and gave it only light checks to run. For example, we checked what happens with a bad release when we added one column to a query on a table with millions of rows. The query made 1 GB index and started to read a 4.5 GB one. The development database doesn’t have so much data, so we cannot check it there. So, we added a check to verify the production index before any important change.

A month later, our nightly load took more than 30 minutes, up from 15-16 minutes before. Our query stats showed us that the load reads 41 columns, and six were missing from the index. So, we added them, and it again took only 11 minutes.

The check from our index script. Table, index, and column names are replaced.

#### 3. Infrastructure and monitoring

By infrastructure, I mean the stack we use in most of our projects: Azure, Terraform, and various services. We mainly use Azure CLI so the agent can use my login to read configuration, metrics, and app state. This is good when we need to debug or investigate something.

For example, in August our analytics showed about 1,600 active users in half an hour on a site built for one country, so I asked the agent to check if everything was OK. It went to read request logs, app metrics, and DB load. The app was good, with p95 under one second, but 95% of the traffic was bots scraping our website.

The agent provided some solutions, and we selected one and rolled it out. The agent then read the live firewall rules through the CLI to confirm the change had an effect. Only a day later, we saw 18% fewer requests.

The agent's report from August

### Skills I use on a daily basis

Agent skills became very popular in 2026. A skill is basically a folder that contains instructions in a .md file on how to do something. This is usually tied to some specific job (e.g., a specific prompt). Claude then loads it when it needs to, so you don’t need to explain it every time.

I use different skills, some open-source and some internal that I created myself. For open-source versions, I mostly foundSuperpowers useful for coding. This set of skills lets me handle the full SDLC properly. So you can create a design plan, move it to a plan file, and run it task by task; it suits my way of working.

I also use the systematic debugging part of the skill a lot. I found it very deep and complete when investigating issues in my apps.

Superpowers links its skills through files: a design file, then a plan file, then a runner that calls the helper skills

I also use others regularly or from time to time, such asMatt Pocock’s skills(grill-me, especially to better understand what we build),Karpathy's skills,Addy Osmani’s skills, andAnthropic’s own skills.

Here is a list of the most popular agent skills you can check out.

My eight picks among open-source skill sets

Other skills I use most are for content creation and other activities. For example, one edits my drafts, and another checks language and formatting. I also have skills that help me research a topic or write a post, but I cover more of this in Part 2.

If you ask yourself now “You don’t have your software factory already?” Yes I have, and I’m working on it daily in the last few months, but I feel it is still not in the state to be shared with public (yes, I’m perfectionist). Also I try to check it critically and see doeas it really brings me value more than only by using default agent harness and models. Stay tuned for next issues, when ready I’m happy to share it with you.

## 2. Side projects next to my main job

As coding agents get better, I made multiple small side apps last year and this year. And I will show you some of them here.

### A webshop for my wife’s bookstore

After many years of planning, my wife and I built a webshop calledKnjižara Negićfor the bookstore my wife and her family have run for more than 30 years. It is a WordPress (PHP) + WooCommerce + MySQL webshop. I built it via agents in two months. I created the design using Claude Design and then coded it with Claude Code.

One product page from the shop

The trickiest part with any webshop is importing and defining products from suppliers, and I managed to fully automate this with agents too. So, we basically scan a document, and the agent prepares it for import (finds and prepares text and photos), and we define prices. After the import, another agent opens the products in a real browser and checks them. One import takes 10 to 20 minutes for 10-100 articles.

The agent’s summary of the 9 November import, from its commit message

In this project, I never checked the PHP code because, even though I know it to some extent, it is not my primary tech stack. I defined a solid set of E2E tests and post-import checks so everything is covered there.

I also used agents to run Google Ads for the shop during the school season. I’m not a Google Ads expert, so I let a Claude agent define and run campaigns for me. Not only to run them, but to track them and adjust them during that period. This enabled us to improve targets and reduce spending.

### aztree

aztreeis a tool to visualize your Azure spending as a treemap. What I planned was a simple tool with one HTML page that works offline, which was a port of the AWS version.

aztree on demo data.

### Azure Developer Cheat Sheet

azurecheatsheet.comis a single page that contains all Azure services, sorted into 19 categories, as a live app (before this, I had astatic posteron the same topic). I added Tree views, List views, Roadmap to learn Azure, Azure architecture blueprints, Comparison to AWS and GCP, Certifications, and more. It refreshes its data automatically every month.

The tile view of the cheat sheet.

### todo-exit

As Microsoft recently announced (on 18 November) thatthey’re sunsetting To Do apps, and since it was my daily driver for many years (although I wasn't super happy with its performance), I decided to move to Todoist. But first I needed to export everything from To Do, and of course there was no regular way to do it. So I createdtodo-exit, an open-source tool to export Microsoft To Do tasks and import them into Todoist (but it can work with any other tool too).

The web page of todo-exit.

### X notifier

I struggled to check trending tweets and posts on X using its regular UI, so I built my own tool. Multiple times a day, it collects posts that matter to me and shows them on a private page, and it also works on my phone, where I get notifications when there is a viral tweet I should know about (or react to).

I still haven't open-sourced this tool, as it is a work in progress.

The top of the page with the feed of 24 October. Profile photos are left out.

### Smaller ones

There are also a bunch of other smaller projects I built. Here are some of them:

* MicroGPT.cs. It is a complete GPT language model in plain C#. It includes training and inference, has no dependencies, and is a port ofmicrogpt.py. I created it to learn more about GPTs.
* Linijegame (in Serbian). I created this game in 2004 in C++, while learning Windows programming with MFC. Now, I redid it so it can run on a phone or in a browser, with the original graphics and sounds.
* A resume template. I created a simple one-page resume for software engineers. There is a check on every change that confirms that the template follows my rules.
* Two Stream Deck plugins. A Stream Deck is a small keyboard with a screen on every key. I usually use it to manage my Elgato lights, volume, and date/time and similar stuff, but I created a plugin to check outside and inside air quality (outside from a government agency, and inside from my internal device). It looks like this:

And this is how I build software with AI (mainly). In two weeks, Part 2 will cover how it supports my writing, my everyday usage, the tools I use and pay for, and which models I prefer for each part of the job. But also, what my AI tools tier list is at the end of 2026.

See you in two weeks!

Liked this issue? Click the 💜 like button. It helps more readers find it.

Have something to add or disagree with? 💬 Leave a comment or do reply.

## 📔 The Laws of Software Engineering has passed 2,000 copies

56 laws across architecture, people, time, quality, scale, code, and decision-making. Each chapter covers what the law says, where it comes from, when it applies, and what it looks like in a real project.

With codeHIPP0J8, the e-book (PDF and ePub) is $14.39 instead of $23.99. Theaudiobookis $11.99 instead of $19.99. The links in this email apply the code for you.

Get the book

## More ways I can help you

* 🤝1:1 coaching. One session on your hardest engineering or leadership problem. You leave with concrete next steps. 100+ coachees.
* 📱You Can Build a LinkedIn Audience. The system behind my 400K+ followers, as a 6-module video course with 50 post ideas, swipe files, and a 30-page guide. 300+ members.
* 📚The Ultimate .NET Bundle. 500+ pages on modern C#, ASP.NET Core, and patterns from 30 real projects, plus 200+ interview Q&As. 1,000+ engineers.
* 📄Premium resume package. ATS-ready templates, cover letter, and AI prompts, built from 300+ interviews. 500+ people. Want my eyes on your CV instead?Resume reality check.
* ✨Patreon. Every book, template, and future drop, plus early access. 2,000+ insiders.

Until the end of the week, everything is 40% off. Enter code26670at checkout.

📰Want to reach 50,000+ engineers, founders, and CTOs?See the sponsorship options.

Know someone who should read this?Share it and earn my books and resources as your referrals grow.

Share Tech World With Milan Newsletter

Track your referrals here.

13
1
1
Share
Previous