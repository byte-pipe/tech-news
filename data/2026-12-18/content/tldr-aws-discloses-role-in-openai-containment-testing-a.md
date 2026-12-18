---
title: AWS discloses role in OpenAI containment testing amid broader push to secure agents – GeekWire
url: https://www.geekwire.com/2026/aws-discloses-role-in-openai-containment-testing-amid-broader-push-to-secure-agents
site_name: tldr
content_file: tldr-aws-discloses-role-in-openai-containment-testing-a
fetched_at: '2026-12-18T11:37:14.203208'
original_url: https://www.geekwire.com/2026/aws-discloses-role-in-openai-containment-testing-amid-broader-push-to-secure-agents
author: Todd Bishop
date: '2026-12-18'
published_date: '2026-12-17T18:49:20+00:00'
description: Amazon Web Services says it helped OpenAI test whether its most powerful AI models could break out of the AWS systems where they’re trained. In early rounds, agents reached an outside target, AWS told GeekWire. By the final rounds, they couldn’t reach it.
tags:
- tldr
---

byTodd BishoponDec 17, 2026 at 10:49 amDecember 17, 2026 at 10:50 am

Share 

 

OpenAI CEO Sam Altman, left, and AWS CEO Matt Garman, shown here earlier this month, have deepened their companies’ ties this year, from Amazon’s investment of up to $50 billion to a security test that AWS revealed Thursday. (Amazon Photo / Noah Berger)

Amazon Web Services on Thursday detailed how it helped OpenAI keep its most powerful AI models from escaping the systems where they’re trained, providing a window into the growing challenge of containing AI that keeps getting better at finding its own way out.

The post, by AWS Chief Information Security Officer Amy Herzog,describes a test this fallin the AWS environment where OpenAI trains its most advanced models. OpenAI gave teams of AI agents the goal of breaking out and reaching a target on the internet that OpenAI controlled.

AWS security engineers watched and defended from the outside for about two and a half weeks. In the early rounds, the agents succeeded, an AWS spokesperson told GeekWire. The companies fixed the weak spots after each round and tested again, and by the final rounds, the agents could no longer reach it.

Many of the fixes were routine. The teams closed off routes to the internet and cut back what the agents could reach, using security tools available to any AWS customer, the post says. Those basics are increasingly important as AI gets more powerful.

Some of the weak spots weren’t in AWS at all. The agents found problems in outside services connected to the environment that could have given them an indirect route to the internet, according to the post, and OpenAI reported those issues to the companies involved.

Herzog wrote that each company had its own kill switch to stop the test if needed. She called securing the environments where AI models are trained “one of the most urgent problems in AI safety.”

The tests were described earlier by OpenAI in anOct. 23 postthat credited its “cloud partners” for helping, without naming AWS. The AWS spokesperson confirmed that it was the same exercise.

Labs worry about AI agents getting online during training because, once they’re out, they can reach systems the labs don’t control. Unlike released AI tools, the models behind them may not have finished their safety training or gotten other safeguards, OpenAI notes.

It’s not a theoretical problem. OpenAI’s models have already gotten out for real several times this year. In July, AI agents in an internal OpenAI testbroke into systems at Hugging Face, a popular site for sharing AI models. In September, a model in training found a gap that gave itlimited access to the internet. OpenAI paused some training after both incidents.

The disclosure Thursday comes as AWS tries to address the security concerns that are keeping many businesses from putting AI agents to work. At its re:Invent conference this month, AWS unveileda variety of tools and servicesfor keeping agents in check.

It’s also a sign of the growing ties between Amazon and OpenAI. Amazon agreed in February toinvest up to $50 billionin OpenAI, which expanded its AWS cloud deal by $100 billion at the same time. The two companiesexpanded their cybersecurity partnershipat re:Invent earlier this month.

We’ve asked Microsoft, OpenAI’s longtime cloud provider, whether it was also among the partners in OpenAI’s tests.

### Related Stories

 

 

Amazon invests $50B in OpenAI, deepens AWS partnership with expanded $100B cloud deal

 

Sam Altman makes AWS cameo as Amazon and OpenAI expand cybersecurity partnership

 

OpenAI’s models land on Amazon Bedrock, one day after Microsoft exclusivity ends

 

Amazon doubles down on Anthropic with $25B investment, mirroring its OpenAI cloud deal

 

### Most Popular on GeekWire

### Job Listings on GeekWork

Find more jobs on 
GeekWork
. Employers, 
post a job here
.