---
title: Anthropic Model 7 and Astra Without CoT | Sebastian Raschka, PhD
url: https://sebastianraschka.com/blog/2026/gpt-competition-math-without-chain-of-thought.html
site_name: tldr
content_file: tldr-anthropic-model-7-and-astra-without-cot-sebastian
fetched_at: '2026-12-13T00:01:53.347573'
original_url: https://sebastianraschka.com/blog/2026/gpt-competition-math-without-chain-of-thought.html
author: Sebastian Raschka
date: '2026-12-13'
published_date: '2026-12-11T09:15:05-06:00'
description: Anthropic’s Model 7 and OpenAI’s first GPT-6 Astra both made gains without chain-of-thought. What could looped transformers explain, and where does generating reasoning tokens still help?
tags:
- tldr
---

I’ve been seeing images and hype around Anthropic’s model 7’s that shows a relatively big leap in performance without Chain of Thought (CoT) due to a recurrent looped transformer architecture. Looks impressive, and what we can conclude is that looped transformer designs definitely help.

Figure 1.
 Model 7 scored at least 2.9 on Anthropic’s no-CoT synthetic reasoning index. Anthropic sets Claude Opus 4.6 at 0 and Claude Mythos 5.2 at 1 on this scale. 
Anthropic’s December 2026 Alignment Risk Update, Figure 5.1.2.A, p. 20

However, in my view, this is not a new breakthrough here. We saw the same thing for Astra many months ago (also a looped architecture).

Figure 2.
 GPT-6 Astra and GPT-5.6 Sol scored 61.2 and 60.9 on the Artificial Analysis Intelligence Index v4.1.1. On the same 1,306 competition math problems, Astra solved 69.8% without CoT and Sol solved 36.3%. 
Artificial Analysis leaderboard
, 
UK AI Security Institute math results, Table 5

Also, it doesn’t mean that CoT is dead. This plot shows the performance of models without CoT. A looped transformer that uses CoT reasoning, in addition to the increased computation (reasoning) in latent space, can be even better.

Figure 3.
 Both Astra markers use its Artificial Analysis index score of 61.2. Without CoT, Astra solved 16 of 42 OTIS Mock AIME problems (38.1%). In a separate evaluation with CoT at max effort, it solved all 45 problems on the original exams, including those 42. 
Artificial Analysis leaderboard
, 
UK AI Security Institute no-CoT results
, 
Epoch AI mock AIME results

Blog archive