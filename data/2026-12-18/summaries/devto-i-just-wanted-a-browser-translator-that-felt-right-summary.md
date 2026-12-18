---
title: I Just Wanted a Browser Translator That Felt Right ☕ - DEV Community
url: https://dev.to/thethirdcup/i-just-wanted-a-browser-translator-that-felt-right-4dki
date: 2026-12-14
site: devto
model: gemma3:12b
summarized_at: 2026-12-18T11:38:28.686414
---

# I Just Wanted a Browser Translator That Felt Right ☕ - DEV Community

## Summary of "I Just Wanted a Browser Translator That Felt Right ☕"

This article details the author's journey in creating a browser translation extension, "Local Translator," using AI assistance (Workbuddy) and Discord experimentation. The project evolved organically from a simple desire for a better translation experience.

Here's a breakdown of the key points:

*   **Origin:** The project began with a simple desire for a browser translator that worked exactly as the author wanted, rather than following a detailed plan or requirements document.
*   **Discord Background:** The author's initial experimentation with Discord translation using tools like Vencord, BabelChat, and Ollama, highlighted the need for more than just accurate translations—ease of configuration and minimal disruption were also important.
*   **Development Process:** The author acted as a tester and idea generator, describing desired functionality to Workbuddy, who handled the coding. The development was iterative, driven by the author’s immediate needs and frustrations while reading on DEV.
*   **Key Features & Evolution:**
    *   Full-page translation
    *   Bilingual display
    *   Chinese-only mode
    *   Text selection and right-click translation
    *   Keyboard shortcuts
    *   Hybrid engine (on-device translation + cloud-based LLMs)
    *   Preservation of original page layout
    *   Selective translation (avoiding unnecessary translation of elements like numbers and links)
    *   Caching, configurable concurrency, and a stop button
*   **Technical Approach:** The author shifted from rebuilding page elements to processing individual text nodes to preserve layout and behavior, accepting a slight trade-off in translation naturalness.
*   **Hybrid Translation Engine:** A hybrid approach was implemented, using the browser's on-device translation for short UI text and cloud-based LLMs for longer content, optimizing for API credit usage.
*   **Testing & Edge Cases:** The author's background in software testing led to consideration of various edge cases and potential failures, prompting requests for backup models and failover systems.
*   **Realization & Scope:** The author ultimately recognized the need to balance complexity with the project's personal nature, deciding to focus on a functional solution for their own needs rather than building a robust, production-ready system.