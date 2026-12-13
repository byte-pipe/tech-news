---
title: A Language Model Architecture Whose Initial Weights an LLM Can Write as Code
url: https://weights-as-code.pages.dev
date: 2026-12-01
site: tldr
model: llama3.2:1b
summarized_at: 2026-12-01T09:11:56.345058
---

# A Language Model Architecture Whose Initial Weights an LLM Can Write as Code

## Weight-Space Programming for Language Models

Weight-space programming (WSP) is an approach that enables a frontier language model to read and write the weights of a neural network directly, bypassing gradient descent. In this paper, the authors demonstrate WSP using a compiler that converts corpus statistics into sparse tables, which are then used to train a 103M-parameter language model.

## Summary

* **WSP Overview**: WSP is a new approach that allows a language model to read and write its own weights directly, without the need for gradient descent.
* **Compiler Creation**: The authors create a compiler that takes corpus statistics and converts them into sparse tables, which are then used to train a language model.
* **Training Process**: The trained language model is used to train a new network, which is then frozen and used for continual knowledge updates.
* **Advantages**: WSP achieves state-of-the-art results on a variety of benchmarks, including FineWeb-Edu documents, WikiBigEdit edits, and task-specific evaluations.
* **Comparisons**: The authors compare WSP with other approaches, including gradient descent and LoRA, and find that WSP can achieve comparable results while using a fraction of the computational resources.

## Key Points

* WSP enables a language model to read and write its own weights directly.
* The authors create a compiler that converts corpus statistics into sparse tables.
* The trained language model is used to train a new network for continual knowledge updates.
* WSP achieves state-of-the-art results on a variety of benchmarks.
* The approach can be used to build language models from scratch.

## Maintained Original Perspective

The authors' approach to weight-space programming (WSP) is a novel method for building language models directly, bypassing the traditional gradient descent optimization process. By using a compiler to convert corpus statistics into sparse tables, the authors demonstrate a way to train a language model without gradient descent. This approach has several advantages over traditional methods, including reduced computational resources and improved performance. The authors' results show that WSP can achieve state-of-the-art results on a variety of benchmarks, including fine-grained evaluations and large-scale task-specific tasks. Overall, the WSP approach presents a promising new direction for building language models and improving their performance.