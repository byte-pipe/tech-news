---
title: "Anthropic suspended us in the most critical time of the year | Weli's blog"
url: https://weli.dev/blog/anthropic-suspended-us-in-the-most-critical-time-of-the-year/
date: 2026-12-01
site: hnrss
model: llama3.2:1b
summarized_at: 2026-12-02T09:02:03.849077
---

# Anthropic suspended us in the most critical time of the year | Weli's blog

## The Anthropic Suspension: A Critical Breakpoint in the Holiday Season

On December 1, 2026, the main Claude model, a AI support agent for online stores, stopped working, leaving us suspended in the most critical time of the year. Our team had been monitoring the model's performance and noticed a sudden spike in "where is my order" messages, returns, and refunds from merchants we work with.

## The Trigger: Inconsistent Traffic

A week earlier, our inference provider's Trust & Safety team flagged that some of our traffic "appeared inconsistent with Anthropic's Usage Policy." We were asked to explain ourselves and risk losing access to the model. We didn't train models and didn't have models of our own, but we run a fixed set of scripted support conversations against our test suite before any changes to the agent ship.

## The Investigation

We investigated the flagged traffic and replied, explaining where it came from, what keys it ran on, and what prompts were used. We also asked what we should do to prevent further flagging. We offered to allowlist a specific key, request metadata, or set up a different provider for our merchants.

## The Response: Silence

We never received a response from our merchants, not even a "thank you, we're looking into it" or request for more information. After a week of silence, the model was simply gone.

## The Impact

The Anthropic suspension highlights the potential risks of relying on AI models and the importance of understanding the limitations and edge cases. Our merchants never noticed the suspension, as our calls to the fallback model by themselves moved on to OpenAI's GPT models, without anyone knowing about the Anthropic suspension.

## Lessons Learned

*   Be aware of the potential risks of relying on AI models.
*   Understand the limitations and edge cases of AI models.
*   Communicate with merchants to prevent further flagging.
*   Keep logs and metadata to demonstrate compliance with usage policies.