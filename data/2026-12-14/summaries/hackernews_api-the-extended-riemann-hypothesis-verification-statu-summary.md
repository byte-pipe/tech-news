---
title: The extended Riemann hypothesis: verification status
url: https://math.mit.edu/~drew/erh/
date: 2026-12-13
site: hackernews_api
model: gemma3:12b
summarized_at: 2026-12-14T15:39:11.565844
---

# The extended Riemann hypothesis: verification status

# Summary of 'The extended Riemann hypothesis: verification status'

This document details the verification status of the Extended Riemann Hypothesis (ERH) and related conjectures using automated theorem proving within the Mathlib library. The checks were performed on a large computational infrastructure and have all passed.

## Key Points

*   **Verification Status:** All checks for the Extended Riemann Hypothesis, the Generalized Riemann Hypothesis (GRH), and the Riemann Hypothesis have passed. This signifies that the formalizations of these statements within the Mathlib library are consistent and do not contain detectable errors in the proof structure.
*   **Formalization Scale:** The formalization involves a substantial amount of code, comprising 1,081 modules and 199,784 lines of Lean code, built on top of Mathlib.
*   **Computational Infrastructure:** The checks were executed on a 192-core AWS machine with a sandboxed environment to ensure integrity and security.
*   **Scope:** The verification process focuses on the consistency of the formalizations, not on whether the formalizations accurately reflect the claims made in the original mathematical papers.
*   **Statements Checked:** The statements checked are those found in OpenAI's challenge files.
*   **Timeline and Reproducibility:** The document includes a timeline, machine specifications, and hashes of scripts and tools to ensure reproducibility of the verification process.

## Statements Verified

The following statements were formally verified:

*   **Riemann Hypothesis:** States that all non-trivial zeros of the Riemann zeta function have a real part of 1/2.
*   **Generalized Riemann Hypothesis:** States that all non-trivial zeros of the Dirichlet L-function of a primitive Dirichlet character have a real part of 1/2.
*   **Extended Riemann Hypothesis:** States that for every number field K, all zeros of the Dedekind zeta function ζK in the critical strip have a real part of 1/2.

## Technical Details

*   **Tools Used:** The verification process utilized Lean 4.34.1, Mathlibd13f23b7, and various replay mechanisms (leanchecker, lean4lean).
*   **Build Process:** The build process included a sandboxed compilation of the solution modules and verification of byte-identical copies of Mathlib dependencies.
*   **Module Analysis:**  A scan of the modules revealed counts of axioms, sorry statements, and other elements, providing insights into the formalization process.