---
title: "bebu on X: \"Six separate kernel PRs landed within hours of each other today across vLLM, Unsloth, llama.cpp, vLLM-Ascend, and PegaInfer, and together..."
url: https://x.com/bebuu_ai/status/2121830613317738542
date: 2026-11-15
site: tldr
model: llama3.2:1b
summarized_at: 2026-11-15T22:42:56.359609
---

# bebu on X: "Six separate kernel PRs landed within hours of each other today across vLLM, Unsloth, llama.cpp, vLLM-Ascend, and PegaInfer, and together...

# Qwen4Exp Architecture Overview

Qwen4Exp is a neural network architecture developed by Alibaba, consisting of multiple kernel PRs (previously released) that are used to build a fast and efficient decoder. The architecture combines fast Gated DeltaNet linear layers with 12 Qwen Sparse Attention (QSA) layers, which only score the top 2,048 tokens per step.

## Key Components

*   **Fast Gated DeltaNet Linear Layers**: These layers are designed for speed and efficiency, allowing for fast calculations and computations.
*   **12 Qwen Sparse Attention (QSA) Layers**: These layers focus on attention mechanisms, allowing the model to selectively focus on specific parts of the input data.
*   **Parallel Hyper-Connection Streams**: These streams are used to process data in parallel, further improving the model's performance.
*   **Frozen Per-Layer Embedding (PLE) N-gram Lookup Table**: This large table stores the model's learned embeddings, allowing for fast lookups and calculations.

## Advantages

*   **Speed**: Qwen4Exp combines multiple kernel PRs to achieve a significant speedup over traditional architectures.
*   **Efficiency**: The use of fast Gated DeltaNet linear layers and parallel Hyper-Connection streams enables efficient computations.
*   **Scalability**: The architecture can be easily scaled to accommodate large input datasets.

## Disadvantages

*   **Ram Footprint**: Pairing tiny active compute with a giant 102 GB frozen memory lookup table can be inefficient and may lead to local runners feeling that RAM footprint.