---
title: [Bug]: agy acp --agent <custom-agent> consumes 4x Gemini quota per token in 1.5.17 vs 1.5.16 · Issue #1890 · google-antigravity/antigravity-cli · GitH...
url: https://github.com/google-antigravity/antigravity-cli/issues/1890
date: 2026-11-29
site: hackernews_api
model: llama3.2:1b
summarized_at: 2026-11-30T06:09:12.217899
---

# [Bug]: agy acp --agent <custom-agent> consumes 4x Gemini quota per token in 1.5.17 vs 1.5.16 · Issue #1890 · google-antigravity/antigravity-cli · GitH...

# [Bug]: agy acp --agent <custom-agent> consumes 4x Gemini quota per token in 1.5.17 vs 1.5.16

## Summary

The agy acp client in version 1.5.17 is consuming 4 times more quota per token compared to version 1.5.16. This is despite running the client with the same custom agent, model, and prompt. This bug is considered a regression issue as it affects the baseline quota consumption.

## Key Points

* Version 1.5.17 of agy acp is consuming 4 times more quota per token compared to version 1.5.16.
* The bug is affecting the same custom agent, model, and prompt in both versions.
* The issue is not mentioned in the 1.5.17 release notes.

## Environment Context

* OS: Linux x86_64 (Fedora 45)
* Shell: Bash
* Terminal Emulator: Not applicable (reproduced via headless)
* Runtime Version: Antigravity CLI 1.5.16 vs 1.5.17 (consumer OAuth plan, Gemini Models)
* Hardware Details: x86_64 desktop, single isolated process per run (no concurrent sessions)

## Steps to Reproduce

1. Create an empty directory with a `.git/folder` and a minimal custom agent (no tools, minimal 1-line prompt) at `agents/agents/notools-custom.md`.
2. Check the baseline quota until two consecutive reads agree: `AGY_CLI_DISABLE_AUTO_UPDATE=1 agy -p "/usage" --output-format json`.
3. Run one turn against agy acp --agent notools-custom with Gemini 4 Neon (XHigh) using a minimal stdio ACP client (initialize → authenticate → session → new with MCP servers: []) and no meta → session → set_model → session → prompt, then exit.

## Minimal Reproduction

* Create a minimal custom agent with a single line prompt.
* Check the baseline quota until two consecutive reads agree.
* Run agy acp against the custom agent with Gemini 4 Neon (XHigh) using a minimal stdio ACP client.

## Regression Issue

* This bug is a regression issue that affects the baseline quota consumption of agy acp in version 1.5.17.