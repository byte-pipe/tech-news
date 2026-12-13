---
title: CellGemma — Google DeepMind
url: https://deepmind.google/models/gemma/cellgemma/
date: 2026-12-02
site: hackernews_api
model: llama3.2:1b
summarized_at: 2026-12-03T06:10:23.168831
---

# CellGemma — Google DeepMind

# CellGemma: A Next-Generation Biological Foundation Model for Cancer Therapy Discovery

## Introduction

Google DeepMind's CellGemma is a next-generation biological foundation model designed to accelerate the discovery of new cancer therapies. It predicts how human cells react to medicine, enabling researchers to test thousands of treatment strategies virtually and identify promising new therapies.

## Model Capabilities

* **Built-in vocabulary of human genes**: nearly 20,000 dedicated tokens for identifying unfamiliar gene names, preserving each gene's identity and compressing data.
* **Built-in biological context**: pairs each "cell sentence" with rich biological context, including molecular structure and local protein networks for gene and cytokine targets.
* **Focus on treatment-specific changes**: generates a compact list of genes that shift upward or downward relative to the expected average response, capturing specific cell responses to drugs.

## Advantages

* **Efficient use of computational resources**: CellGemma's small footprint allows for virtual screening of thousands of treatment strategies on a single modern workstation GPU.
* **Improved accuracy**: CellGemma's compact list of specific cell responses to drugs beats the population average across all 32 benchmark evaluations.

## Get Started

* **Download the model**: download the CellGemma model from Hugging Face.
* **Install Google Colab**: access CellGemma in Google Colab.
* **Try in Google Colab**: run CellGemma in Google Colab to start testing treatment strategies virtually.