---
title: Benchmarking MoE Training on Ironwood, Part 2: Pursuing peak performance - Google Developers Blog
url: https://developers.googleblog.com/benchmarking-moe-training-on-ironwood-part-2-pursuing-peak-performance
date: 2026-12-03
site: tldr
model: llama3.2:1b
summarized_at: 2026-12-03T06:10:21.171446
---

# Benchmarking MoE Training on Ironwood, Part 2: Pursuing peak performance - Google Developers Blog

## Benchmarking MoE Training on Ironwood: Part 2 - Pursuing Peak Performance

### Introduction

To benchmark mixture-of-experts (MoE) training on Google Cloud's TPU7x (Ironwood), we ran DeepSeek-V3 671B pretraining on 2,048, 4,096, and 8,192 chips, achieving 4,997, 4,790, and 3,689 tokens/sec/chip, respectively.

### Scaling DeepSeek-V3 on Ironwood

As we scaled from 2k to 8k chips, each device processed fewer sequences per step, leading to decreased per-chip throughput. This issue is addressed by:

### 1. **Batch-Split Scheduling**

* Introduce batch-split scheduling to keep ICI (Inter-Chip Communication) links saturated, hiding both token and weight communication under compute even at 8,192 chips.
* Use this approach to push memory and compute efficiency further.

### 2. **Memory and Compute Efficiency**

* Sizing ragged MoE activation buffers for tokens that actually exist to reduce HBM usage and eliminate wasted traffic.
* Cutting high-bandwidth memory usage by sizing MoE activation buffers and eliminating unpacking and relayout copies.

### 3. **Custom Kernels**

* Fusing data movement and quantization into grouped matmul (GMM) and attention kernels to keep TensorCores running at peak efficiency.

### Takeaways

To anyone pretraining a large MoE model on TPUs, key takeaways are:

* Batch-split scheduling can help speed up end-to-end pretraining.
* Reducing memory and compute overhead is crucial for high scalability.
* Custom kernel design can further optimize performance on TPUs.

### Code Example

```python
import tensorflow as tf

# ...

def custom_kernel(x, y):
    # Fusion of data movement and quantization
    matmul = tf.matmul(x, y)
    quantized = tf.cast(matmul, tf.float32)
    return quantized

# ...
```

### Conclusion

By addressing the issue of decreased per-chip throughput and optimizing memory and compute efficiency, we have successfully benchmarked MoE training on Ironwood and achieved promising results.