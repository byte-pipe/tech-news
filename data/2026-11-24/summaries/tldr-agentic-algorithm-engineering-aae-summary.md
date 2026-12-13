---
title: Agentic Algorithm Engineering (AAE)
url: https://chszlab.github.io/AgenticAlgorithmEngineering
date: 2026-11-24
site: tldr
model: llama3.2:1b
summarized_at: 2026-11-24T06:13:10.017248
---

# Agentic Algorithm Engineering (AAE)

## Agentic Algorithm Engineering (AAE)

### Overview

Agentic Algorithm Engineering (AAE) is a cycle of design, analysis, implementation, and experiment driven by falsifiable hypotheses. It is an autonomous agent that hands this cycle to an algorithmic engineer, ensuring faster, still correct code.

### Key Features

*   Falsifiable hypothesis: "changing X will improve the metric by roughly Z, because ..."
*   Predict direction and size of the effect before measuring
*   Minimal change, committed to Git, with correctness assertions checked
*   One patch per accepted change
*   PDF report of the whole session

### Benefits

*   Faster, still correct code
*   Every change is checked against assertions agreed upon
*   One patch per accepted change
*   PDF report of the whole session

### Example Report

| Hypothesis | Change | Results | Correctness |
| --- | --- | --- | --- |
| VieCut | exact minimum cut | 8.9x faster | every cut unchanged |
| KaHIP | kaffpa graph partitioning | 3.9x faster | partition quality unchanged |
| Hochbaum's pseudoflow | maximum flow | 3.0x faster | flow value verified on 164 instances |
| FREIGHT | streaming hypergraph partitioning | 1.82x faster | bit-identical output |
| ScalableCorrelationClustering | correlation clustering | 1.24x faster | identical solution quality |

### How it Works

The Algorithm Engineering cycle is driven by falsifiable hypotheses. An autonomous agent, AAE, hands this cycle to an algorithmic engineer, who agrees on the benchmark, metric, correctness assertions, and budget. The agent then runs on its own, predicting direction and size of the effect before measuring. The agent implements a minimal change, committed to Git, with correctness assertions checked. The agent runs the benchmark, keeps the change only if it is better and still correct, otherwise reverting. The agent maintains a PDF report of the whole session, containing intuition, prediction, measurements, and verdict.