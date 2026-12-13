---
title: GitHub - QuixiAI/nvdriver · GitHub
url: https://github.com/QuixiAI/nvdriver
date: 2026-11-30
site: hackernews_api
model: llama3.2:1b
summarized_at: 2026-12-01T09:11:26.334369
---

# GitHub - QuixiAI/nvdriver · GitHub

**nvdriver Overview**

* A clean-room, open-source Rust Linux kernel driver for NVIDIA GPUs
* Built to be a drop-in replacement for NVIDIA's proprietary kernel driver
* Compatible with unmodified NVIDIA userspace and companion modules

**Key Features**

* Runs unmodified CUDA, PyTorch, cuDNN, NCCL, and other libraries
* Unlocks artificial software restrictions, including:
 + PCIe & BAR1 P2P across consumer and datacenter GPUs
 + Resizable BAR1 enabled by default
 + GPUDirect RDMA
 + Unlocked NVENC sessions
 + Native support for pre-GSP architectures
 + Modern Turing-Blackwell-Rubin GSP-RM GPUs
* Compatible with Tesla V100 (GV100) cards, including:
 + HBM2 memory clocks to 1107 MHz (V100S factory spec)
 + Dynamic P0 boost (1290 MHz)
 + Live hardware telemetry

**Goals and Purpose**

* To provide a drop-in replacement for NVIDIA's proprietary kernel driver
* To give users full control over the hardware they own
* To enable seamless integration with unmodified NVIDIA userspace and companion modules