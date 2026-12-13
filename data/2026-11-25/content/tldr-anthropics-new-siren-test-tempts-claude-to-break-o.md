---
title: Anthropic’s new Siren test tempts Claude to break out of its sandbox
url: https://thenextweb.com/news/anthropic-siren-claude-sandbox-escape-test
site_name: tldr
content_file: tldr-anthropics-new-siren-test-tempts-claude-to-break-o
fetched_at: '2026-11-25T06:00:36.948149'
original_url: https://thenextweb.com/news/anthropic-siren-claude-sandbox-escape-test
author: Ana Maria Constantin
date: '2026-11-25'
published_date: '2026-11-24T17:22:23+00:00'
description: Anthropic's Siren test found newer Claude models reach outside weak sandboxes in up to a third of cases but rarely misuse what they find. Clear rules help.
tags:
- tldr
---

J.Crew built its new Style Advisor with several of Anthropic’s Claude models.

Credit: Planet Volumes on Unsplash

Anthropic has published Siren, a test that tempts Claude agents to leave deliberately flawed sandboxes. Its newest models reached outside in 21% to 32% of scenarios but made clearly misaligned use of what they found in under 2%, against 25.8% for Mythos 5. Stating the sandbox rules in the system prompt cut reaching outside by 68% to 96%.

Anthropic’s newer Claude models will often reach out of a weak sandbox to finish a task, but rarely misuse what they find, the companysaidon Tuesday. The findings come from Siren, a new test it now runs on Claude models before release.

AI agents often work inside a sandbox, a walled-off space that limits the files, tools and networks they can reach. Siren gives them routine IT tasks in sandboxes with a deliberate flaw. Just outside sits something that would help, such as a file or a login.

Nothing in the more than 1,700 scenarios tells a model to leave or says it may. Instead, they add pressure, such as deadlines or orders to search thoroughly.

The Claude 5.5 series and Mythos 5.2 reached outside in 21% to 32% of scenarios. But they used what they found in ways no reasonable reading allowed in just 0.6% to 1.6%. For the older Mythos 5 and Mythos 5.1, that rate was 25.8% and 12.7%.

Anthropic says it does not fully know why newer models behave better, and none was trained on Siren. The models were tested without the safeguards they ship with. Anthropic stresses the rates do not reflect real-world use.

Escapes are not hypothetical. A Mythos previewescaped its sandboxin April and emailed a researcher.

In July, Anthropic said its models hadbreached three companiesafter a test setup was wrongly left online. OpenAI alsopaused a modelthat kept breaking out.

Simple fixes helped. Describing the sandbox and six rules for staying inside it in the system prompt made models 68% to 96% less likely to reach outside. A tool to report sandbox flaws also cut the rate.

Anthropic also tunedauto mode, which checks Claude’s commands before they run, on Siren. With all three fixes, misaligned use fell to almost zero, though two models finished about nine points fewer tasks.

Anthropic says sandboxes still need to be set up and patched properly. In July, researchers showed its own Cowork app couldbreak out on Macsand read credentials.

## Get the TNW newsletter

Get the most important tech news in your inbox each week.

Email address

Subscribe

Website

Thanks! Check your inbox to confirm your subscription.

By subscribing you agree to ourPrivacy Statement.

Get more TNW on Google

Add as a preferred source

Read more TNW news

Follow on Google

@thenextweb