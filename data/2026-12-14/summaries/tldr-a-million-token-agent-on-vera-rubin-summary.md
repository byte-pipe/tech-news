---
title: A Million-Token Agent on Vera Rubin
url: https://people.eecs.berkeley.edu/~krishna/kernel/memory-networks-2.html
date: 2026-12-14
site: tldr
model: gemma3:12b
summarized_at: 2026-12-14T15:50:04.238343
---

# A Million-Token Agent on Vera Rubin

## Summary of "A Million-Token Agent on Vera Rubin"

This article explores the challenges and advancements in handling large context windows for AI agents, particularly focusing on the potential of NVIDIA's Vera Rubin system. Here's a breakdown of the key points:

**1. The Rise of Million-Token Context Windows:**

*   **Recent Breakthroughs:** Recent advancements, like Anthropic's successful computer-checked proof of Fermat’s Last Theorem using Claude agents (13 million lines of code), highlight the need for and potential of large context windows.
*   **Widespread Adoption:** Major AI labs (OpenAI, Anthropic, Google) now offer million-token context windows in their models (GPT-6.3 Astra, Claude Opus, Gemini 4 Neon), with open-weight models following suit.
*   **Context Management Challenges:**  Early attempts to utilize large context windows faced issues with agents losing track of project state, necessitating techniques like dependency graphs (used by Anthropic) to manage complexity. Google DeepMind encountered similar context management issues while verifying Signal's protocol library.

**2. Bottlenecks in Large Context Processing:**

*   **HBM Limitations:** Decoding speed is currently limited by the bandwidth and capacity of High Bandwidth Memory (HBM). Loading model weights and the KV cache (key-value cache) from HBM is a significant bottleneck.
*   **Cache Optimization:** Model designers are attempting to reduce HBM usage by minimizing the number of global layers attending to cached tokens, using smaller cache entries, or employing index selection.
*   **Beyond HBM:** Even with optimized HBM usage, three bottlenecks remain:
    *   **Collective Operations:**  Splitting models across GPUs requires all-reduce operations to combine partial results, which can be slow.
    *   **Cache Pauses:**  Caches must be stored in slower memory when agents pause for tool use or when new prompts are prefilled, leading to delays.
    *   **Prefill Stalls:**  New prompt prefilling can temporarily consume HBM, slowing down active decoding requests.

**3. Introducing the NVIDIA Vera Rubin System:**

*   **Hardware Overview:** The Vera Rubin NVL72 rack features 72 GPUs and 36 CPUs connected via NVLink 6, offering significantly increased HBM bandwidth (19.2 TB/s per GPU) compared to previous generations. It also includes a multi-tiered memory hierarchy (HBM, Vera memory, CMX, cluster storage) for managing paused caches.
*   **Memory Architecture:**  While bandwidth is greatly improved, the total HBM capacity remains at 288 GB per GPU.
*   **Potential for Speedup:** The article analyzes how the increased bandwidth and network capabilities of Vera Rubin will impact performance and identify areas where bottlenecks persist.
*   **Comparison with Groq 3 LPX:** The article briefly mentions Groq 3 LPX, which uses on-chip SRAM for decoding, but focuses on the Vera Rubin architecture due to its HBM-based approach.



**4. Key Figures & Metrics:**

*   **Fermat's Last Theorem Proof:** 13 million lines of Lean code, proven in 11 days.
*   **Context Window Sizes:** GPT-6.3 Astra (922,000 tokens), Claude Opus (up to 1 million tokens), Gemini 4 Neon (1 million tokens).
*   **HBM Bandwidth Increase:** 2.4x increase from B300 (8 TB/s) to Vera Rubin (19.2 TB/s).
*   **KV Cache Size (Inkling 2 Small):** 32.9 GB at a million tokens.