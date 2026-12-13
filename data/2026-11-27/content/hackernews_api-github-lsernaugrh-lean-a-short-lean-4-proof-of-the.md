---
title: 'GitHub - lsernau/grh-lean: A short Lean 4 proof of the Generalized Riemann Hypothesis · GitHub'
url: https://github.com/lsernau/grh-lean
site_name: hackernews_api
content_file: hackernews_api-github-lsernaugrh-lean-a-short-lean-4-proof-of-the
fetched_at: '2026-11-27T10:36:18.669484'
original_url: https://github.com/lsernau/grh-lean
author: nb-t
date: '2026-11-26'
description: A short Lean 4 proof of the Generalized Riemann Hypothesis - lsernau/grh-lean
tags:
- hackernews
- trending
---

main
Branches
Tags
Go to file
Code
Open more actions menu

## Latest commit

 

## History

1 Commit
1 Commit

## Folders and files

Name
Name
Last commit message
Last commit date
grh-compact
grh-compact
 
 
grh
grh
 
 
LICENSE
LICENSE
 
 
README.md
README.md
 
 
View all files

## Repository files navigation

# GRH for Dirichlet L-functions, in Lean 4

Research artifact. Not maintained and not accepting contributions.

A Lean 4 proof of the Riemann Hypothesis and of the Generalized Riemann
Hypothesis for Dirichlet L-functions, built on Mathlib and using only the
axiomspropext,Classical.choiceandQuot.sound.

The proof is based on Levent Alpöge's, with Claude (https://alpo.ge/remark.pdf).
This repository is a shorter version, produced in collaboration with my
colleagues at Anthropic, and Claude.

## Two editions

* grh/: readable edition, about 300,000 lines. Start atgrh/GUIDE.md.
* grh-compact/: the same five theorems, about 76,000 lines.

Each folder is its own Lake project with its own README.

## Build

Needs Lean v4.35.0 and Mathlib at commit 56a00585. In either folder:

lake exe cache get
lake build
lake env lean scripts/PrintAxioms.lean

A build takes one to two hours on 12 cores with 24 GB of memory (about
85 minutes more if the Mathlib cache is missing).

## Status

The proof has passed machine checks only, listed in each folder's README.
No mathematician has read it through, and no paper comes with it.

## License

Apache 2.0, Copyright 2026 Anthropic, PBC. SeeLICENSE, andNOTICEandATTRIBUTION.mdin each folder.