---
title: GitHub - lsernau/grh-lean: A short Lean 4 proof of the Generalized Riemann Hypothesis · GitHub
url: https://github.com/lsernau/grh-lean
date: 2026-11-26
site: hackernews_api
model: llama3.2:1b
summarized_at: 2026-11-27T10:49:07.613780
---

# GitHub - lsernau/grh-lean: A short Lean 4 proof of the Generalized Riemann Hypothesis · GitHub

## Overview

This is a GitHub repository that contains a Lean 4 proof of the Generalized Riemann Hypothesis (GRH) and the Riemann Hypothesis (RH) for Dirichlet L-functions, built on Mathlib and using only the axiomspropext, Classical.choice, and Quot.sound.

## Key Features

* The proof is based on Levent Alpöge's work with Claude (https://alpo.ge/remark.pdf)
* It is a shorter version of the proof, with two editions: grh/ (readable) and grh-compact/ (compact)
* Each folder has its own README file
* The proof requires Lean v4.35.0 and Mathlib at commit 56a00585
* A build process is available, but it can take several hours to complete on 12 cores with 24 GB of memory

## Status

The proof has been machine checked only and is not a published paper
No mathematician has reviewed the proof, and no paper is available to accompany it.

## License

The proof is licensed under the Apache 2.0 license, with copyright 2026 Anthropic, PBC
See LICENSE and NOTICE and ATTRIBUTION.md in each folder for more information.