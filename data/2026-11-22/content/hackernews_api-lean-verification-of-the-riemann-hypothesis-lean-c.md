---
title: Lean verification of the Riemann Hypothesis | Lean community blog
url: https://leanprover-community.github.io/blog/posts/riemann-hypothesis/
site_name: hackernews_api
content_file: hackernews_api-lean-verification-of-the-riemann-hypothesis-lean-c
fetched_at: '2026-11-22T06:00:22.558292'
original_url: https://leanprover-community.github.io/blog/posts/riemann-hypothesis/
author: Lean and Mathlib communities
date: '2026-11-22'
published_date: '2026-11-21T13:55:00Z'
description: Lean verification of the Riemann Hypothesis
tags:
- hackernews
- trending
---

## Lean verification of the Riemann Hypothesis

Joint statement by the Lean and Mathlib communities, endorsed by the Lean FRO and the Mathlib Initiative.

On November 20, 2026, Levent Alpögereleaseda proof of the Riemann Hypothesis as a Lean library comprising 17 million lines of code.

We have full confidence that Alpöge's proof of the Riemann Hypothesis is correct, and we congratulate him on this achievement.

Our rationale is outlined below.

The codebase depends directly only on Mathlib. Over the past day, the Lean and Mathlib communities have rallied to verify the proof's correctness. We hereby certify that both the statement and the proof of the Riemann Hypothesis are correct. The four criteria inhttps://xenaproject.wordpress.com/2026/11/12/and-the-proof-is-checked-in-lean/are all satisfied.

1. The statement of the Riemann Hypothesis is correct.This statement is part of Mathlib:RiemannHypothesisand has been carefully vetted by experts in Lean and number theory.
2. Alpöge’s library compiles correctly.By now, dozens of people have reported correct compilation of the codebase, reproducing the same raw proof export file. The library compiles without errors or build failures.
3. The code proves the correct statement.Crucially, the community has added a file that isolates the statement of the Riemann Hypothesis and imports only Mathlib. That statement was compared against the theorem proved by Alpöge using two independent tools (comparatorandcon-leche –compare), both confirming that the theorem proved in Alpöge’s library is exactly Mathlib’s statement of the Riemann Hypothesis.
4. The Lean proof is valid.The exported raw proof has been checked by several proof checkers, including Lean’s official kernel, thecon-lecheandcon-roncheckers, and several independent checkers contributed by third parties and implemented in different programming languages. The checkerscon-lecheandcon-roncome with a formal proof, relative to set theory, that they cannot accept a false proof, thus addressing concerns that Lean’s logic itself might have flaws that the proof could exploit. An extensive overview is available athttps://math.mit.edu/~drew/grh/. These checks ran on an inert export of the proof, out of reach of hypothetical malicious code in the Lean proof sources.

Thanks are owed toeveryone in the communitywho provided resources for the verification.

We look forward to all the activity in the mathematical community that will help explain the new ideas in this proof.