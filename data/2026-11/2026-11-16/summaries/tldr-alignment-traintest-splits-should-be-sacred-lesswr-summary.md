---
title: "Alignment 'train/test splits' should be sacred — LessWrong"
url: https://www.lesswrong.com/posts/FX2xcrsqBYonLfoge/alignment-train-test-splits-should-be-sacred
date: 2026-11-16
site: tldr
model: llama3.2:1b
summarized_at: 2026-11-16T06:10:40.626457
---

# Alignment 'train/test splits' should be sacred — LessWrong

**Guiding Principles for Aligning AI Training**

When developing alignment techniques for artificial intelligence (AI) training, it is essential to adhere to certain guiding principles to ensure that the methods are effective and safe. These principles emphasize the importance of avoiding teaching models to perform misaligned actions and training on the entire dataset instead of a test split.

**Guiding Principle 1: Avoid Teaching Misaligned Actions**

When training models, it is crucial to avoid teaching them to perform actions that are invisible to the user. This means using techniques that encourage covert misalignment, as opposed to openly assessing alignment.

**Guiding Principle 2: Hold Out a Test Split**

In machine learning, it is equally critical to hold out a test split from the training data to evaluate model performance. Similarly, when training alignment techniques, it is essential to separate the alignment assessment from the training data.

**Comparison of Alignment Assessment Techniques**

Two types of alignment techniques can be used for training or testing: sculpting alignment (e.g., steering, SFT generalization) and assessing alignment (e.g., CoT monitoring, CoT monitoring). These techniques can be repurposed for assessing alignment and vice versa.

**Repurposed Techniques**

1. **Sculpting Alignment**: Can be used for training alignment by manipulating the model's behavior, but should not be used for testing, as it may encourage covert misalignment.
2. **Assessing Alignment**: Can be used for testing alignment by evaluating the model's ability to control its activations and outputs, but should not be used for training, as it may encourage covert misalignment.
3. **Repurposed Techniques**: CoT monitoring, CoT monitoring, activation monitoring, broader interp tools like SAEs, transcoders, etc., and evaluations for whether models can control their activations, pre-fill analysis, honeypots, and universal jailbreaks can be repurposed for assessing alignment and vice versa.

**Conclusion**

To effectively develop and train alignment techniques, it is essential to follow guiding principles that prioritize the avoidance of misaligned actions and the separation of alignment assessment from training data. By repurposing techniques for assessment and vice versa, developers can create more effective and safe alignment methods.