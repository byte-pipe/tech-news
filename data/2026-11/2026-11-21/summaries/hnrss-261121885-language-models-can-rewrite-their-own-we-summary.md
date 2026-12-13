---
title: [2611.21885] Language Models Can Rewrite Their Own Weights
url: https://arxiv.org/abs/2611.21885
date: 2026-11-20
site: hnrss
model: llama3.2:1b
summarized_at: 2026-11-21T10:22:45.198372
---

# [2611.21885] Language Models Can Rewrite Their Own Weights

## Self-Rewriting Language Models: A Novel Approach to Improving Accuracy

### Overview

Language models have achieved remarkable success in natural language processing tasks, but the current architecture limits their ability to improve without additional training or computation. This paper introduces self-rewriting, a novel approach to retraining language models without gradients or training. We demonstrate that a language model can rewrite its own weights by its own reasoning, leading to significant improvements in accuracy and robustness.

### Key Points

* Self-rewriting language models can improve accuracy without additional training or computation.
* A 27B model rewrites its own weights by its own reasoning, surpassing itself in accuracy.
* Self-rewriting allows for recursive self-improvement, enabling models to keep upgrading themselves for life.
* No gradients or training required, unlike traditional models.
* Self-rewriting repairs a damaged copy of itself, like a broken robot that fixes itself without rebuilding.

### Summary

A language model is trained once and frozen. However, making it better takes another training run or a prompt. We introduce self-rewriting, a novel approach to retraining language models without gradients or training. Our method enables a language model to rewrite its own weights by its own reasoning, leading to significant improvements in accuracy and robustness. Self-rewriting allows for recursive self-improvement, enabling models to keep upgrading themselves for life. This approach has the potential to transform the field of artificial intelligence, enabling models to learn and improve without human intervention.

### Technical Details

* We demonstrate that self-rewriting is possible in a language model with a significant improvement in accuracy.
* Our method involves retraining the model with new weights, which are determined by the model's reasoning and behavior.
* Self-rewriting repairs a damaged copy of itself, like a broken robot that fixes itself without rebuilding.
* We show that self-rewriting can be implemented using only forward passes, as serving does.

### Future Work

* Expanding self-rewriting to larger models and more complex tasks.
* Investigating the potential benefits and challenges of self-rewriting in other natural language processing tasks.
* Developing more efficient methods for training and optimizing self-rewriting models.