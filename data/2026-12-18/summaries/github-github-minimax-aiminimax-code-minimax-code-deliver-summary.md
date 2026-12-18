---
title: GitHub - MiniMax-AI/minimax-code: MiniMax Code: Delivering Intelligence Under Cost and Attention Constraints · GitHub
url: https://github.com/MiniMax-AI/minimax-code
date: 
site: github
model: gemma3:12b
summarized_at: 2026-12-18T11:42:47.055941
---

# GitHub - MiniMax-AI/minimax-code: MiniMax Code: Delivering Intelligence Under Cost and Attention Constraints · GitHub

## MiniMax Code: Delivering Intelligence Under Cost and Attention Constraints

This GitHub repository contains MiniMax Code (mcode, v0.8.5), an open-source agentic coding harness and local runtime designed for efficiency and cost-effectiveness. It combines an interactive terminal coding agent with an in-process agentic runtime, supporting MiniMax accounts or bring-your-own API keys for OpenAI, Anthropic, and Google Gemini.

### Key Components and Features:

*   **Bunny Coordinator (Preview):** A long-lived "AI Chief" runtime with SQLite ledger, segment compaction, parallel worklines, delegated assignments, and deliverable browser.
*   **PTC & Context Engineering:**  Utilizes QuickJS WebAssembly for tool orchestration (run_code), session store/load, reusable scripts, and cache-friendly auto-compaction.
*   **Multi-Surface Runtime:**  Includes an interactive terminal TUI, headless CI runner, TypeScript & Python SDKs, and an Agent Client Protocol (ACP) editor server.
*   **Open Models & Extensibility:** Supports MiniMax accounts or BYOK, multimodal inputs, remote MCP OAuth, Plugin V1, Hooks, headless Chrome automation, and OS sandboxing.
*   **Agentic Harness & Programmatic Tool Calling (PTC):** Enables batching tool calls, filtering outputs, and compacting results.
*   **Multi-Agent Execution:** Allows delegation of tasks to subagents and concurrent side questions.
*   **Technical Report:**  Highlights how MiniMax Code achieves frontier quality with 57% fewer tokens compared to Claude Code, demonstrating efficiency across token usage, attention management, and workflow leverage.

### Repository Structure:

The repository is organized into several folders and files, including:

*   `.agents/skills`: Agent skills
*   `.github`: GitHub configuration
*   `docs`: Documentation
*   `examples`: Example usage
*   `packages`: Packages
*   `patches`: Patches
*   `release`: Release files
*   `schemas/plugins`: Plugin schemas
*   `scripts`: Scripts
*   `test-vectors/plugins`: Test vectors for plugins
*   `test`: Test files
*   `third_party`: Third-party libraries
*   `tools/plugins`: Tools and plugins
*   `README.md`: Main README file
*   `LICENSE`: License information
*   `package.json`: Project dependencies

### Programmatic Surfaces:

MiniMax Code offers multiple access points:

*   **CLI:** Command-line interface.
*   **SDKs:** Software Development Kits for TypeScript and Python.
*   **ACP:** Agent Client Protocol for integration with editors.



The project is open-sourced under the MIT license and aims to improve agent efficiency by optimizing token usage, attention management, and workflow leverage.