---
title: A Visual Guide to Agent Harnesses - by Maarten Grootendorst
url: https://newsletter.maartengrootendorst.com/p/a-visual-guide-to-agent-harnesses
date: 2026-12-01
site: tldr
model: llama3.2:1b
summarized_at: 2026-12-01T09:11:53.517557
---

# A Visual Guide to Agent Harnesses - by Maarten Grootendorst

## A Visual Guide to Agent Harnesses

### Exploring Pi, OpenCode, Hermes, and OpenClaw

Maarten Grootendorst
Nov 30, 2023
46
4
4
This article provides an overview of four different agent harnesses: Pi, OpenCode, Hermes, and OpenClaw. Each harness has its own philosophy and capabilities, and choosing the right one can significantly impact the performance of the application.

### Key Points

* **Pi**: A minimalistic agent with a shared server for client management.
* **OpenCode**: Uses a shared server for different clients, loops skills back into memory.
* **Hermes**: Loops skills back into memory and has over 30 chat channels.
* **OpenClaw**: Has over 30 chat channels and a more complex architecture.
* **TinyAgent**: An educational harness that demonstrates the usage of the other three frameworks.
* **Snapshots**: Available for each framework, providing a detailed look at the code.

### What Are Agent Harnesses?

Agent harnesses are frameworks that augment and interact with a Language Model (LLM) to create more powerful agents. They consist of two main components: the LLM and the agent harness.

### The Difference Between an LLM and an Agent Harness

The LLM itself is stateless and doesn't remember past interactions. The agent harness is everything around the LLM, creating prompts, executing tools, storing sessions, and enforcing guardrails.

### Choosing the Right Harness

The choice of harness depends on the specific needs of the application. Factors such as scalability, complexity, and the number of tools and guardrails used can influence the decision.

### Conclusion

This article provides a comprehensive overview of four different agent harnesses: Pi, OpenCode, Hermes, and OpenClaw. By understanding the key points and differences between these frameworks, developers can make informed decisions about which harness to use for their specific needs.