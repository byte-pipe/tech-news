---
title: GitHub - anthropics/formal-math · GitHub
url: https://github.com/anthropics/formal-math
site_name: github
content_file: github-github-anthropicsformal-math-github
fetched_at: '2026-12-06T00:07:57.538128'
original_url: https://github.com/anthropics/formal-math
author: anthropics
description: Contribute to anthropics/formal-math development by creating an account on GitHub.
---

main
Branches
Tags
Go to file
Code
Open more actions menu

## Latest commit

 

## History

41 Commits
41 Commits

## Folders and files

Name
Name
Last commit message
Last commit date
.github
.github
 
 
3sum-apsp
3sum-apsp
 
 
eth
eth
 
 
isp-hilbert-spaces
isp-hilbert-spaces
 
 
lattices
lattices
 
 
vp-vnp
vp-vnp
 
 
zeta23
zeta23
 
 
.gitignore
.gitignore
 
 
LICENSE
LICENSE
 
 
README.md
README.md
 
 
View all files

## Repository files navigation

# formal-math

Machine-checked Lean 4 formalizations published by Anthropic. Each subdirectory is a self-contained Lake project with its own toolchain pin, README and build instructions; build from inside the subdirectory. Projects follow the layout of thePalomarsubmission template (Challenge.lean/Solution.lean/comparator.json/formalization.yamlat the project root) and are submitted to Palomar with the subdirectory as the selected project; the licence file Palomar reads is this repository's rootLICENSE.

Project

Statement

Lean / Mathlib

zeta23/

More than two thirds of the zeros of the Riemann zeta function are simple and on the critical line (Alpöge–Furman, arXiv:2608.13637)

leanprover/lean4:v4.33.0-rc2
 / Mathlib 
v4.33.0-rc2

3sum-apsp/

Programs of a word RAM solve 3SUM in O(n^1.9992) steps and the (min,+)-product and APSP in O(n^2.99942) steps, on integers of polynomial size; also bounds for Exact Triangle and Zero-Weight k-Clique, and further results of the paper, item by item (Alman–Vassilevska Williams, arXiv:2610.06783)

leanprover/lean4:v4.33.1
 / Mathlib 
v4.33.1

eth/

One deterministic Turing machine counts the satisfying assignments of every k-CNF with m ≥ 2 clauses on n ≥ 4 variables, each of which occurs, in 2^O(min{k^2 n log log n/√log n, km/√log m}) steps, which refutes the Exponential Time Hypothesis (Claude, 
paper
 in the folder)

leanprover/lean4:v4.33.1
 / Mathlib 
v4.33.1

vp-vnp/

For every field, circuits for the Hamiltonian cycle polynomial, and for the permanent outside characteristic 2, need more than m^(c (log m)^(1/3)) gates for all large m, also for approximating circuits; so VP ≠ VNP and VNP is not contained in the closure of VP (Claude, 
paper
 in the folder)

leanprover/lean4:v4.33.1
 / Mathlib 
0df444a

lattices/

The main theorems of four papers on lattice problems and lattice-based cryptography, among them galactic quasi-polynomial quantum algorithms for integral and module lattices, stated for programs of a quantum word RAM (Claude, 
papers
 in the folder)

leanprover/lean4:v4.34.1
 / Mathlib 
d13f23b7

isp-hilbert-spaces/

There is a bounded operator on ℓ² whose only closed invariant subspaces are {0} and ℓ², so the invariant subspace problem on separable complex Hilbert space has a negative answer (Claude, 
paper
 in the folder)

leanprover/lean4:v4.34.1
 / Mathlib 
v4.34.1

lattices/is not submitted to Palomar for now. It has noformalization.yaml, and CI verifies it only in a manual run (workflow_dispatch, projects =lattices), at tool pins of its own (.github/pins/lattices.env).

## CI

Pull requests and pushes tomainrun.github/workflows/lean-projects.ymlon each project folder whose files changed, and only on those; a change confined to CI configuration or documentation (.github/, this README, ...) verifies nothing, except that a change of.github/pins/<project>.envverifies that project, and a full run of every project withoutMANUAL_ONLY=1is started manually from the Actions tab (workflow_dispatch, projects =all). Theverifyjob runs on the runner label in the repository/organization variableLEAN_CI_RUNNERwhen it is set (e.g. a GitHub larger runner such asubuntu-latest-16-cores), otherwise onubuntu-latest. Pull-request runs reuse the project's previous Lake build for the same toolchain and manifest (only changed modules are rebuilt); merges tomainand manual runs build from scratch. A project whose pins file setsSPLIT_JOBS=1is verified from scratch by one job for the build and one for each comparator configuration; one that setsMANUAL_ONLY=1is verified only by a manual run that names it. A project passes whenlake buildsucceeds on its pinned toolchain with nosorryoutside the trusted comparator statement files (Challenge.lean,Challenge/<Topic>.lean), and when thePalomar registry's acceptance check —leanprover/comparatorwith a toolchain-matchedlean4export, the independentnanodakernel and thelandrunsandbox, at the registry's tool pins, or at the project's own pins in.github/pins/<project>.envwhere that file exists — printsYour solution is okay!for every comparator configuration the project declares (.github/scripts/comparator-check.sh; run it locally withcd <project> && bash ../.github/scripts/comparator-check.sh).

To add a project: create a top-level directory withlakefile.toml(orlakefile.lean),lean-toolchain,lake-manifest.json, a Mathlib-onlyChallengemodule stating the headline theorems, aSolutionmodule proving them from the library, and at least one comparator configuration (comparator.jsonnext to the lakefile, orcomparator/config*.json); add a row to the table above.

## License

Apache-2.0 — seeLICENSE. Individual projects may carry additional NOTICE files.