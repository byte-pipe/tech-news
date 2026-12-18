---
title: Goodbye Electron: Native Desktop and Web on Rune | OpenCode
url: https://opencode.ai/changelog/v2.6.0
date: 2026-12-17
site: hnrss
model: gemma3:12b
summarized_at: 2026-12-18T12:07:33.715110
---

# Goodbye Electron: Native Desktop and Web on Rune | OpenCode

# OpenCode Desktop: Major Updates and Changes

Here's a summary of the recent updates to OpenCode Desktop, focusing on key changes and new features:

*   **Electron Replacement:** OpenCode Desktop has transitioned from Electron to Rust on Rune, resulting in significant performance improvements (up to 100x faster), reduced resource usage (lower CPU/GPU), and smaller installer sizes.
*   **Psychoscript GUI Plugins:** A new experimental feature allows extending the desktop with plain JavaScript plugins using a manifest file.
*   **Automations Workbench:** A redesigned workbench provides a better interface for managing and editing automations, including inline script viewing and live editing capabilities.
*   **Subagent Delegation:** Subagents can now delegate tasks to other subagents, increasing complexity and flexibility.
*   **Navigation and Sidebar Changes:** The sidebar and navigation have been reworked, with top tabs as the default. Users can switch between top and side tab layouts.
*   **Tab Management:** New tab tear-out and reopen functionalities have been added for improved workflow.
*   **Image Generation & Video Progress:** Enhanced image generation supports more reference images and live video progress streaming.
*   **GPT-6.3 Integration:** Includes a dedicated system prompt for GPT-6.3 Astra, persistent mode, and cache statistics.
*   **Browser Improvements:** The built-in browser now runs in a sandbox with improved media playback and tab muting controls.
*   **Delta Updates & Auto-Updates:** Smaller delta updates and auto-updates for Linux AppImages have been implemented.
*   **MCP Server Skills & Sign-In:** Connected MCP servers expose their skills, and company sign-in is enabled by default.

## Breaking Changes & Important Notes

*   **GUI Plugin Runtime Change:** GUI plugins now run on Psychoscript instead of Electron/SolidJS, requiring plugin updates.
*   **Navigation Changes:** The legacy sidebar and Inbox view have been removed.
*   **Web Link Behavior:** Web links now open in the user's default browser.
*   **System Requirements:** Desktop requires newer operating system versions (macOS 13.0+, Windows 10 1803+, Linux glibc 2.31+).
*   **Embedded Web UI:** Requires newer browsers (Chrome 137+, Firefox 153+, Safari 27+).
*   **Cookie Handling:** The browser pairing process has changed, eliminating the use of cookies.
*   **Nix Package:** The Nix flake package temporarily excludes the embedded Web UI.
*   **Context Limits:** Claude models above 432k tokens are capped, and OpenAI models have adjusted context limits.
*   **Configuration Changes:** Several configuration options have been removed or modified.