---
title: A deterministic polynomial-time algorithm for discrete logarithms in binary fields · Hexagon
url: https://hexagonmath.org/2612.02048v1
date: 2026-12-15
site: tldr
model: gemma3:12b
summarized_at: 2026-12-15T11:41:54.786756
---

# A deterministic polynomial-time algorithm for discrete logarithms in binary fields · Hexagon

## Summary of "A deterministic polynomial-time algorithm for discrete logarithms in binary fields · Hexagon"

This article presents a groundbreaking achievement: a deterministic polynomial-time algorithm for solving the discrete logarithm problem in binary fields (F<sub>2</sub><sup>n</sup>). The research, largely AI-generated with significant contributions from OpenAI Codex, leverages formal verification in Lean 4 to ensure correctness and polynomial running time.

Here's a breakdown of the key points:

*   **Problem Solved:** The discrete logarithm problem (g<sup>x</sup> = h) in finite binary fields (F<sub>2</sub><sup>n</sup>).
*   **Algorithm:** A deterministic polynomial-time algorithm is introduced.
*   **Time Complexity:** The algorithm runs in O(n<sup>14</sup>) time, including preprocessing.
*   **Space Complexity:** It requires O(n<sup>9</sup>) space.
*   **No Prerequisites:** The algorithm doesn't require a supplied generator, order, advice, or factorization.
*   **Methodology:**
    *   The approach involves working modulo a cofactor after removing small prime powers from 2<sup>n</sup>-1.
    *   It utilizes a cyclic isogeny of elliptic curves and plane sections of an elliptic quartic to construct a linear system.
    *   A weighted incidence argument determines logarithms of selected ratios of linear factors.
    *   Polynomial interpolation is used to recover the logarithms of g and h.
*   **Verification:** Correctness and polynomial running time are formally verified using Lean 4. Explicit bit bounds are derived separately.
*   **Authorship & Tools:** Kaiyi Zhang initiated the research, with substantial contributions from OpenAI Codex. Tools used include OpenAI Codex, Lean FRO, Lean 4 (version 4.33.1).
*   **Limitations:** Section 29 of the article details the scope and limitations of the checks performed.



**Provenance and AI Involvement:** The work is primarily AI-generated, with OpenAI Codex playing a significant role in algorithm design, mathematical derivations, formalization, testing, and drafting. Human review and understanding were lacking at the time of this version.