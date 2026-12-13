---
title: We promoted developers into architects without informing them
url: https://manidoraisamy.com/developer-to-architect.html
site_name: hackernews_api
content_file: hackernews_api-we-promoted-developers-into-architects-without-inf
fetched_at: '2026-11-22T06:00:17.859270'
original_url: https://manidoraisamy.com/developer-to-architect.html
author: QueensGambit
date: '2026-11-21'
description: If you hate vibe coding, it’s because you’re still trying to do the old job. AI does what you ask and won’t push back on requirements that slows your app or delete tables you created for testing. Be an architect instead of developer.
tags:
- hackernews
- trending
---

Yesterday, I was debugging a performance problem with our Google Forms addon. It turned out my colleague had vibe coded the logging part, so that he could monitor the new installs every week. Monitoring new customers is the most important part of running a business, so he is absolutely right in doing that. Except, he was logging the user’s email and Google has severely restricted how much detail you can get about the user since last December. So, AI had written a series of try/catch statements:

1. First, try to get the email if the user gave consent to share it during installation.
2. If it fails, it would try to fetch his user ID.
3. If that fails, it would log an error saying the user has installed, but we don’t know his email or user ID.
All of these are one line of code, but internally each of these makes multiple API calls to Google servers. Since logging was the first line to execute after installation, the welcome screen took 15 seconds to load.

### What is the right code for this?

If you are a senior developer or architect who understands the number of API calls behind each method, you would have:
1. Logged just the timestamp of the install instead of trying to fetch the email or user ID, and told the marketing team they won’t be able to send the follow-up email based on installation alone.
2. Or, if marketing wants the user’s email on install, you would have shown the welcome screen first and logged the email or user ID asynchronously from the browser, while the user is looking at the welcome screen. But calling your server from the addon’s welcome screen might require your server to bypass security and log an unauthenticated payload.
In other words, your job as an architect is to push back on requirements that can slow down the app. Or, find a way to work around the performance and security issues by making it async or accepting a reasonable hack.

### Why AI won’t push back

AI is great at writing code. But it doesn’t know if you are launching the app or have millions of users, which it needs to make the right architecture call to log a timestamp vs email. It is also sycophantic and tries to execute your requirements exactly without pushing back, which means you end up with a slow app that takes 15 seconds to load a static welcome screen.
Essentially, if you generate code by specifying your requirements instead of specifying your architecture, AI will decide the architecture on your behalf. It is so paranoid about security that it will never write code to accept an unauthenticated payload. Even if you write it yourself, it will rewrite it into an authenticated payload and screw up performance or force users to sign in again on your app.

### Your new job is to architect

AI coding tools are tuned to implement your functional requirements and two non-functional requirements, i.e. security and backward compatibility to avoid breaking your app. This invariably leads to:
1. Architecture that trades off performance for security and slows down the app.
2. Multiple versions of datamodel design with redundant tables, columns and code.
You can be the solution to this problem. You can understand the tradeoffs[1] and define the architecture, design the datamodel first and ask AI to code within that constraint. Every time you give a requirement to coding tools that changes your architecture or design, they have to ask you before changing it, instead of changing it on their own. You have to tell it when it needs to be backward compatible, so it’s ok to keep multiple versions of logic or database tables, and when to delete the old logic and tables and keep a single version for maintainability.
If you are an architect who is used to designing the datamodel, delegating the implementation to developers and then reviewing their code to see if they have implemented it correctly, this should be natural to you. But the problem is that today we have taken developers who were great at coding and moved them into an architect’s job. They see that the job they love, i.e. coding, is now completely done by AI. But nobody has told them about the new job of pushing back on requirements, designing the datamodel, constraining AI to their architecture and reviewing that it falls in line. This is the reason for all the confusion and hate among developers about vibe coding.

### Your future as a developer

In our case, the right fix is simple. Log the timestamp, show the welcome screen first and tell marketing what they can’t get on install. But AI will never make that call for you, because it doesn’t know your users and it won’t push back on your requirements. That is the architect’s job. If you are a developer, the coding job is going away. But it doesn’t mean your job is going away. Non-developers who don’t understand architecture and design will end up with bad performance and unmaintainable database tables. So, stop missing the coding and become an architect[2]. Learn to push back on requirements, design the datamodel, constrain AI to it and review the code the way an architect reviews a developer’s code. You got promoted. Nobody told you, so I am telling you.

Notes:[1] Ultimately, you have limited resources. Architecture is about trading off some requirement, so that your app can run with limited resources. Take CAP theorem as an example. You have to trade off consistency or availability or partition tolerance for your database. If you don't understand the tradeoff and ask AI to build a database that has all 3, it would reinvent Google Spanner++ and expect Google scale datacenter to run it.[2] This post istrending on HN. Many have correctly pointed out that good developers already do architecture and bad architects propose ivory tower architecture that falls apart during implementation. I have built ivory tower architecture whenever I am handsoff. This will become more common with AI, if we don't debug its code or don't hand code critical parts of the app from time to time. So, don't stop coding, but it's not a full time job either.