---
title: e-means: 10x faster k-means at equal loss - Blog
url: https://e-means.github.io/
date: 2026-11-10
site: hackernews_api
model: llama3.2:1b
summarized_at: 2026-11-11T06:16:34.695842
---

# e-means: 10x faster k-means at equal loss - Blog

**e-means: 10x Faster k-means at Equal Loss**

**Overview**
e-means is a modern optimization rule for the k-means problem that provides a significant speedup over traditional mini-batch k-means methods. This paper explores the advantages of e-means, including its ability to reduce training time by up to 45x on GPUs and 8x-15x on CPUs.

**Key Points**

* e-means is a batch and step-based algorithm that uses exponential moving averages to optimize the k-means problem.
* It requires no hyperparameter tuning, as it automatically sets the batch size and step size with scaling laws.
* e-means improves the initialization and dead-cluster revival strategy, adds a cosine-scheduled decay rate, and introduces a finalization stage to reduce the training loss.
* e-means is highly parallelizable and comes with specialized kernels that translate its algorithmic advantage into significant speedups.

**Speedup Achievements**

* Up to 45x reduction in wall-clock time on GPUs
* Up to 8x-15x reduction in wall-clock time on CPUs

**Comparison to Traditional Mini-batch K-means**

* e-means is significantly faster than traditional mini-batch k-means methods, such as those using the MacQueen update rule.
* e-means achieves both better speed and loss, making it a compelling alternative to traditional methods.

**Advantages**

* No hyperparameter tuning required, as e-means automatically sets the batch size and step size with scaling laws.
* Improved initialization and dead-cluster revival strategy.
* Novel initialization and finalization methods.
* Highly parallelizable and comes with specialized kernels that translate its algorithmic advantage into significant speedups.

**Limitations**

* e-means requires the use of mini-batch updates, which can be less efficient than single-epoch methods for certain datasets.
* e-means may not be suitable for datasets with very large numbers of clusters.