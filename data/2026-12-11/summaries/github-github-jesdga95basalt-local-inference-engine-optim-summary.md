---
title: GitHub - jesdga95/basalt: Local inference engine optimized for NVIDIA Blackwell · GitHub
url: https://github.com/jesdga95/basalt
date: 
site: github
model: llama3.2:1b
summarized_at: 2026-12-11T01:39:16.431048
---

# GitHub - jesdga95/basalt: Local inference engine optimized for NVIDIA Blackwell · GitHub

**Basalt: A Local Inference Engine for Large Language Models**

**Overview**
Basalt is a local inference engine optimized for NVIDIA Blackwell GPUs on Linux and Windows. It supports various language models, including those used in OpenAI and Anthropic projects. Basalt allows for efficient inference on systems with limited VRAM, making it suitable for various use cases.

**Key Features**

* Runs on NVIDIA Blackwell GPUs (sm_120) on Linux and Windows x64
* Optimized for systems with limited VRAM
* Supports various language models, including OpenAI and Anthropic projects
* Integrated Blackwell GPUs on DGX Spark and RTX Spark laptops
* Requires CMake, Ninja, GCC, Python, and CUDA

**Requirements**

* Linux x86-64 with AVX2 or Windows 10 1903+ x64 with NVIDIA Blackwell GPU (compute capability 12.0)
* Or a DGX Spark or RTX Spark laptop with NVIDIA Blackwell GPU (compute capability 12.1)
* CUDA 13.4+
* CMake 3.24+
* Ninja, GCC 13+
* Python 3.12+
* enough system RAM for experts

**Quick Start**

* Clone the repository using `git clone https://github.com/jesdga95/basalt`
* Build the project using `cmake -S` and `cmake --build build`
* Run the generated binaries, including `bin/basalt`, `bin/basalt-bench`, `bin/basalt-probe`, and `bin/basalt-vision`

**Platforms**

* Windows x64 with Arm64
* DGX Spark and RTX Spark laptops with Arm64
* Linux x86-64 with AVX2 or Windows 10 1903+ x64 with NVIDIA Blackwell GPU (compute capability 12.0)

**Contributing**

* Want to use Basalt in your project? See [Contributing](docs/Contributing.md)
* Join the Discord community to discuss further [help wanted: spare Blackwell compute for testing](docs/Help-Wanted.md)