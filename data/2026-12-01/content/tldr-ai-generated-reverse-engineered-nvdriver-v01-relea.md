---
title: AI Generated, Reverse Engineered NVDRIVER v0.1 Released With Lofty Goals - Phoronix
url: https://www.phoronix.com/news/NVDRIVER-0.1
site_name: tldr
content_file: tldr-ai-generated-reverse-engineered-nvdriver-v01-relea
fetched_at: '2026-12-01T08:59:58.249912'
original_url: https://www.phoronix.com/news/NVDRIVER-0.1
date: '2026-12-01'
description: AI Generated, Reverse Engineered NVDRIVER v0.1 Released With Lofty Goals
tags:
- tldr
---

# AI Generated, Reverse Engineered NVDRIVER v0.1 Released With Lofty Goals

Written by 
Michael Larabel
 in 
NVIDIA
 on 29 November 2026 at 12:58 PM EST. 
38 Comments

In addition to the official NVIDIA Linux graphics driver stack that is with modern open-source kernel modules and the rest of the stack proprietary, the upstream but featured limited Nouveau kernel driver, and the in-development but not yet complete Rust-written Nova driver, there is now yet another NVIDIA Linux driver option... NVDRIVER is reverse engineered with the help of AI and Rust-based while promising great performance -- in some cases even better than the official NVIDIA driver -- and drop-in compatibility with NVIDIA user-space libraries and also supporting the very latest GPUs all the way back through pre-GSP NVIDIA graphics processors.
 
NVDRIVER v0.1 released today for this open-source Rust kernel driver for NVIDIA GPUs from Maxwell through Rubin. Though it's acknowledged that most of the testing so far has just been on NVIDIA Volta with the Tesla V100 cards while the newer Blackwell and Rubin back through Maxwell still need to be tested with actual hardware.
 
Tesla V100 benchmarks at least show performance from just under parity to the NVIDIA R580 driver up to 1.23x faster than the NVIDIA Linux driver in memory-bound tests.
 
The drop-in user-space compatibility works with the likes of the NVIDIA CUDA library (libcuda.so), the nvidia-smi utility, PyTorch, cuDNN, Llama.cpp, and more.
 
Those curious about the NVDRIVER can find this experimental, reverse-engineered driver via 
GitHub
. It's an interesting AI effort and will be interesting to see how well it works out in practice with the diverse range of NVIDIA graphics cards.