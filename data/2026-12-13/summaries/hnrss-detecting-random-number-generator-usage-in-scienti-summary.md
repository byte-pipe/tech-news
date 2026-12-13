---
title: Detecting random number generator usage in scientific datasets
url: https://moreisdifferent.blog/p/detecting-random-number-generator
date: 2026-12-11
site: hnrss
model: llama3.2:1b
summarized_at: 2026-12-13T00:16:25.539677
---

# Detecting random number generator usage in scientific datasets

## Detecting Unreported Random Number Generator Usage in Scientific Datasets

### Introduction

The Metascience Observatory's latest work on forensic metascience has identified large amounts of unreported random number generator (RNG) usage in scientific datasets, tables, and vector graphics figures. This issue is crucial in maintaining the integrity of scientific research.

### The Method

A new research integrity company, todayBlacklight, has developed an initial tranche of 500 papers suspected of having unreported RNG usage, after conducting a large-scale screen using a custom code. The detection code has been released, allowing for public use and analysis.

### The OG PubPeer Comment

A PubPeer comment from 2026 Nature Biomedical Engineering article sparked the development of this method. The commenter used a random number generator in NumPy to generate points in a vector graphic, which were then matched to high precision within the PDF. The generated x-coordinates were indistinguishable from the actual values.

### Insights from the Comment

* The generation algorithm used within each group of 300, 80, and 10 values (centered around 42) suggests that the commenter may be an insider, given the complexity and the fact that they use an anonymous account handle.
* The fact that the commenter uses an example seed (42) in Python tutorials suggests that they may be afraid of retaliation for exposing RNG usage.

### Implications and Future Work

This discovery highlights the need for improved data quality control and auditing in scientific research. The development of this detection code and its release by todayBlacklight demonstrate the potential for leveraging AI and data analytics for research integrity. Future work could focus on expanding the detection capabilities and applying this method to other areas of research.