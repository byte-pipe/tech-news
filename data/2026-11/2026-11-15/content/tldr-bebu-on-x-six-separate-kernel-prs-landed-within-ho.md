---
title: 'bebu on X: "Six separate kernel PRs landed within hours of each other today across vLLM, Unsloth, llama.cpp, vLLM-Ascend, and PegaInfer, and together they lay out the full internal blueprint of Alibaba''s Qwen4Exp architecture (also labeled qwen4 in csrc and used by Qwen3.8-Flash-Next). Instead of… / X'
url: https://x.com/bebuu_ai/status/2121830613317738542
site_name: tldr
content_file: tldr-bebu-on-x-six-separate-kernel-prs-landed-within-ho
fetched_at: '2026-11-15T22:28:20.706616'
original_url: https://x.com/bebuu_ai/status/2121830613317738542
date: '2026-11-15'
published_date: '2026-11-15T05:00:14.000Z'
description: Six separate kernel PRs landed within hours of each other today across vLLM, Unsloth, llama.cpp, vLLM-Ascend, and PegaInfer, and together they lay out the full internal blueprint of Alibaba's Qwen4Exp architecture (also labeled qwen4 in csrc and used by Qwen3.8-Flash-Next). Instead of standard att…
tags:
- tldr
---

## Post

Log in
Sign up

## Post

Log in
Sign up

# bebu on X: "Six separate kernel PRs landed within hours of each other today across vLLM, Unsloth, llama.cpp, vLLM-Ascend, and PegaInfer, and together they lay out the full internal blueprint of Alibaba's Qwen4Exp architecture (also labeled qwen4 in csrc and used by Qwen3.8-Flash-Next).

Instead of standard attention everywhere, Qwen4Exp mixes fast Gated DeltaNet linear layers with 12 Qwen Sparse Attention (QSA) layers that only score the top 2,048 tokens per step. It also splits its 2,560 hidden width into four parallel Hyper-Connection streams (10,240 wide), pairs its speculative drafter with dual-width Gemma-style norms, and carries a massive 102.4 GB frozen Per-Layer Embedding (PLE) n-gram lookup table in memory. On a single AMD MI355X GPU today (vLLM PR #67706), fusing an entire Qwen4Exp decoder layer into one persistent kernel jumped output speed by 37.4%, from 564.6 to 775.5 tok/s.

Honestly, pairing tiny active compute with a giant 102 GB frozen memory lookup table is such a smart direction for fast models, even if local runners are going to feel that RAM footprint."

## Conversation

bebu
@bebuu_ai
Six separate kernel PRs landed within hours of each other today across vLLM, Unsloth, llama.cpp, vLLM-Ascend, and PegaInfer, and together they lay out the full internal blueprint of Alibaba's Qwen4Exp architecture (also labeled qwen4 in csrc and used by Qwen3.8-Flash-Next).

Instead of standard attention everywhere, Qwen4Exp mixes fast Gated DeltaNet linear layers with 12 Qwen Sparse Attention (QSA) layers that only score the top 2,048 tokens per step. It also splits its 2,560 hidden width into four parallel Hyper-Connection streams (10,240 wide), pairs its speculative drafter with dual-width Gemma-style norms, and carries a massive 102.4 GB frozen Per-Layer Embedding (PLE) n-gram lookup table in memory. On a single AMD MI355X GPU today (vLLM PR #67706), fusing an entire Qwen4Exp decoder layer into one persistent kernel jumped output speed by 37.4%, from 564.6 to 775.5 tok/s.

Honestly, pairing tiny active compute with a giant 102 GB frozen memory lookup table is such a smart direction for fast models, even if local runners are going to feel that RAM footprint.
5:00 AM · Nov 15, 2026
·
394
Views
5
2