---
title: GitHub - ShinMegamiBoson/lookatmyquant: A quantization compiler that delivers 12× lower KL than Q4_K_M at the same file size · GitHub
url: https://github.com/ShinMegamiBoson/lookatmyquant
date: 2026-11-21
site: hnrss
model: llama3.2:1b
summarized_at: 2026-11-23T01:03:26.715581
---

# GitHub - ShinMegamiBoson/lookatmyquant: A quantization compiler that delivers 12× lower KL than Q4_K_M at the same file size · GitHub

# LookAtMyQuant Overview

## Quantization Compiler

LookAtMyQuant is a quantization compiler that measures the impact of compressing a model on its output. It analyzes how much each stored piece of a model hurts the output when compressed and selects optimal code for each piece to fit a given budget with the least damage.

## Key Features

* Measures KL (Kullback-Leibler) to quantify the impact of compression
* Optimizes code selection for each stored piece
* Fits a given budget with the least damage
* Under the MIT license
* Successfully reduced KL from the original model to 0.45 nats on a 1.23 GB file

## Methodology

* Post-training quantization using trellis codes
* Calibrated on the model's own worked math solutions with digit tokens weighted 10×
* Allocates bits per row by Fisher information

## Results

* 1.23 GB file with 330 exact-answer math problems solved
* 1.23 GB file with 7.2 GB file with 2.1 bits per weight solved
* 1.23 GB file with 53.7 GB file with 2.1 bits per weight solved (successively)

## Code and Resources

* LookAtMyQuant 2 recipe: [here](https://github.com/ShinMegamiBoson/lookatmyquant/blob/master/lookatmyquant-2-recipes.py)
* Theorem 2.lmth2-qwen35-4b-1.2gbrelease.py: [here](https://github.com/ShinMegamiBoson/lookatmyquant/blob/master/lookatmyquant-2-recipes/theorem2.lmth2-qwen35-4b-1.2gbrelease.py)
* 1.23 GB file: [here](https://github.com/ShinMegamiBoson/lookatmyquant/blob/master/lookatmyquant-2-recipes/theorem2.lmth2-qwen35-4b-1.2gbrelease.lmth2)