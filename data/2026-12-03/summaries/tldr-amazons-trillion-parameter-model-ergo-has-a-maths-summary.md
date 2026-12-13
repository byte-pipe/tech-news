---
title: "Amazon's trillion-parameter model Ergo has a maths expert · Siddhant Khare"
url: https://siddhantkhare.com/writing/amazon-ergo-has-a-maths-expert
date: 2026-12-03
site: tldr
model: llama3.2:1b
summarized_at: 2026-12-03T06:10:31.967665
---

# Amazon's trillion-parameter model Ergo has a maths expert · Siddhant Khare

# Amazon's Open-Weights Model: Ergo

## Overview

Amazon's open-weights model, Ergo, is a new approach to natural language processing (NLP) that uses a mixture of experts to process text. The model consists of 1.1 trillion parameters in 64 layers, with 256 experts per layer and a router that selects the top 8 experts and a shared expert for each token.

## Key Features

* **Layered architecture**: Each layer has 256 small feed-forward networks, experts, and a router. The router selects the top 8 experts and a shared expert for each token.
* **Fine-grained design**: The model uses a fine-grained architecture, where each routed expert holds focused knowledge.
* **Open-weights model**: The model uses an open-weights approach, where the weights are learned based on the context rather than the topic.
* **Mixture of experts**: The model consists of a mixture of experts, with each token picking 8 experts out of 256.

## The Experiment

The authors conducted an experiment to test the effectiveness of Ergo. They fine-tuned the model on a set of math identities and observed the performance of the selected expert. They then compared the performance of the selected expert with a Python implementation of the same identities and observed the performance in words.

## Results

* **Math identities**: The expert that selected 179 out of 256 experts on the math identities took 84% of the tokens.
* **Python implementation**: The Python implementation took 83% of the tokens.
* **LaTeX document**: The LaTeX document took 3% of the tokens.

## Why the Results are Not Obvious

The results of the experiment are not obvious due to the open-weights approach of the model. The model learns to assign experts based on the context rather than the topic, which leads to a mixture of experts in each layer.

## Conclusion

The Ergo model represents a significant advancement in NLP, as it uses a mixture of experts to process text. The open-weights approach and fine-grained design of the model are key features that contribute to its effectiveness. The experiment conducted in this article provides valuable insights into the performance of the model and its effectiveness in different tasks.