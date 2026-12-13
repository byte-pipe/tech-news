---
title: A Language Model Architecture Whose Initial Weights an LLM Can Write as Code
url: https://weights-as-code.pages.dev/
date: 2026-11-30
site: hnrss
model: llama3.2:1b
summarized_at: 2026-12-01T09:11:50.853050
---

# A Language Model Architecture Whose Initial Weights an LLM Can Write as Code

**Weight-Space Programming (WSP) Architecture for Language Models**
=================================================================

The article presents a novel architecture for building language models, which leverages weight-space programming (WSP). WSP is a technique that allows a language model to read and write its own weights directly, without the need for gradient descent. This approach is designed to significantly improve the performance of language models, particularly in tasks that require knowledge updates.

**Key Components**
------------------

1. **LLM Compiler**: An LLM writes a compiler program (P) that compiles a text corpus (D) into frozen sparse tables (T). These tables are then used to train a neural network (the model).
2. **Transformer**: The Transformer model is used to read the tables at specific positions and perform gated fusion with its output logits. The trained model is then used to predict the table entries.
3. **External Edit Layer**: An external edit layer is used to add new facts to the model without training. This allows for continual knowledge updates.

**Advantages**
--------------

1. **Improved Performance**: The WSP architecture can train language models on large amounts of data, leading to improved performance in tasks that require knowledge updates.
2. **Reduced Training Requirements**: The external edit layer allows for continual knowledge updates without retraining the entire model.
3. **Increased Scalability**: The WSP architecture can handle large amounts of data and scale up to much larger models.

**Results**
----------

1. **Word-Level Perplexity**: The trained model achieves a word-level perplexity of 46.4 on held-out FineWeb-Edu documents.
2. **Accuracy**: The model achieves a 1.2-point increase in mean zero-shot accuracy on ten tasks compared to a parameter-matched model without tables.
3. **Table Size**: The model uses over 97% of the model's stored bytes, creating a 7.96 GB bank of frozen sparse tables.
4. **Edit Layer Performance**: The edit layer answers 99.9% of the edited questions and 97.4% of their paraphrases, leaving 98.2% of unrelated answers unchanged.

**Code and Results**
--------------------

The code and results are available at the GitHub repository.