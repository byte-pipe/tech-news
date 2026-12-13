---
title: Agentic Algorithm Engineering (AAE)
url: https://chszlab.github.io/AgenticAlgorithmEngineering
site_name: tldr
content_file: tldr-agentic-algorithm-engineering-aae
fetched_at: '2026-11-24T06:00:37.662617'
original_url: https://chszlab.github.io/AgenticAlgorithmEngineering
date: '2026-11-24'
description: 'Agents that optimize code like an algorithm engineer: falsifiable hypotheses, benchmarks, verified patches, and a PDF report. A skill for Claude Code and Codex.'
tags:
- tldr
---

Agents that optimize your code like an algorithm engineer: a falsifiable hypothesis before every experiment, correctness checked after every change, one reviewable patch per accepted change, and a PDF report of the whole session.

A skill for Claude Code and Codex, from the Algorithm Engineering Group at Heidelberg University.

GitHub

Paper (DIMACS 2027)

Quick start

Example report

## Results on established open-source codes

Every kept change was checked against the original output.

Code
Problem
Result
Correctness
Details

VieCut
exact minimum cut
8.9x faster
every cut unchanged
v2.0
, 
paper

KaHIP
 
kaffpa
graph partitioning
3.9x faster
partition quality unchanged
v3.26
, 
report

KaHIP 
ultra
graph partitioning quality
2.2% smaller cuts
same balance rule as 
strong
v3.28

Hochbaum's pseudoflow
maximum flow
3.0x faster
flow value verified on 164 instances
KB 039

FREIGHT
streaming hypergraph partitioning
1.82x faster
bit-identical output
KB 035

ParHIP
distributed graph partitioning (MPI)
1.61x faster
byte-identical partitions
KB 040

ScalableCorrelationClustering
correlation clustering
1.24x faster
identical solution quality
v1.2

## How it works: theAlgorithm Engineeringcycle

Algorithm Engineering is a cycle of design, analysis, implementation and experiment, driven by falsifiable hypotheses. AAE hands this cycle to an autonomous agent. During setup you agree with the agent on the benchmark, the metric, the correctness assertions and the budget; then it runs on its own.

### Design

A falsifiable hypothesis: "changing X will improve the metric by roughly Z, because ..."

### Analyze

Predict direction and size of the effect before measuring, from profiling and analysis.

### Implement

A minimal change, committed to Git, with the correctness assertions checked.

### Experiment

Run the benchmark; keep the change only if it is better and still correct, otherwise revert.

## What you get

Faster, still correct code
Every change is checked against assertions you agreed on, e.g. bit-identical output.

One patch per accepted change
Numbered Git patches in 
patches/
, each with its hypothesis, easy to review and apply.

A PDF report
The trajectory of the metric and one page per tested hypothesis: intuition, prediction, measurements, verdict.

From the report of the KaHIPkaffpasession: 122 experiments, 69 hypotheses, 41 patches, 3.9x faster in total.

## Quick start

In Claude Code:

/plugin install aae --marketplace CHSZLab/AgenticAlgorithmEngineering
/aae:aae make the solver in src/ faster on the graphs in data/

In Codex, install the skill withscripts/install_codex_skill.pyand call it with$aae; any other agent can followAAE.md. To try it first, run the10-minute quick-start example: a slow but correct shortest-path program with a benchmark and a correctness check.

## How AAE compares

autoresearch
AlphaEvolve, OpenEvolve, ShinkaEvolve
AAE

Works on
one training script
code blocks scored by an evaluator
any existing code base and language

Search
one agent, keep or discard
language-model mutations and an evolutionary population
one agent following the Algorithm Engineering cycle

Before each experiment
the agent's next idea
a proposed mutation
a falsifiable hypothesis with its predicted effect

Correctness
the metric
the evaluator score
assertions agreed with you, checked after every change

What you get
improved script and log
best program and population
one patch per change, a PDF report, lessons in a shared knowledge base

## Knowledge base

Sessions share what they learned: theknowledge basecollects optimization techniques and experiment results, and agents read it before they start. Contributions from your own sessions are welcome.

## Citation

David A. Bader, Adil Chhabra, Ernestine Großmann, Monika Henzinger, Alexander Noe, and Christian Schulz.Agentic Algorithm Engineering: Improving Shared-Memory Exact Minimum Cuts.In 13th DIMACS Implementation Challenge Workshop: Network Flows 2.0, OASIcs, 2027. To appear. Preprint:arXiv:2609.07204.

@inproceedings{bader2027agenticalgorithmengineering,
 title = {Agentic Algorithm Engineering: Improving Shared-Memory Exact Minimum Cuts},
 author = {David A. Bader and Adil Chhabra and Ernestine Gro{\ss}mann and Monika Henzinger and Alexander Noe and Christian Schulz},
 booktitle = {13th DIMACS Implementation Challenge Workshop: Network Flows 2.0},
 series = {OASIcs},
 publisher = {Schloss Dagstuhl -- Leibniz-Zentrum f{\"u}r Informatik},
 year = {2027},
 note = {To appear},
 eprint = {2609.07204},
 archivePrefix = {arXiv},
 url = {https://arxiv.org/abs/2609.07204}
}