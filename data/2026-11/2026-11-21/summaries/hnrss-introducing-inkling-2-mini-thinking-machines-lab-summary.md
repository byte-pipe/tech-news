---
title: Introducing Inkling 2 Mini - Thinking Machines Lab
url: https://thinkingmachines.ai/news/inkling-2-mini/
date: 2026-11-20
site: hnrss
model: llama3.2:1b
summarized_at: 2026-11-21T10:28:17.657995
---

# Introducing Inkling 2 Mini - Thinking Machines Lab

# Introducing Inkling 2 Mini

## Quick Facts

* Inkling 2 Mini is a fast, powerful model running on laptops
* Loops the middle layers three times for every token, increasing reasoning quality
* Leads all open-weights models with less than 100B total parameters
* Runs faster than similar models on benchmarks
* Supports decoding speeds of up to 614 GB/s

## Key Features

* Mixture-of-Experts model with 26.4B total parameters, 3.4B active, and 5.4B weight activations
* Looping allows for longer reasoning without writing down the reasoning
* Preserves CoT (Chain of Thought) for monitoring and understanding the model's thought process
* Variable-loop variant releasing alongside Inkling 2 Mini for improved monitorability

## Benchmarks

* SWE-bench Pro v2 Hard: 80% tasks resolved with 614 GB/s decoding speed
* Looped variant: 37 seconds time horizon, 51 tasks resolved, 80% tasks resolved

## Comparison

* Inkling 2 Mini leads all open-weights models with less than 100B total parameters
* Supports decoding speeds of up to 614 GB/s
* Preserves CoT for monitoring and understanding the model's thought process

## Technical Details

* Uses Mixture-of-Experts model architecture
* Supports looping for increased reasoning quality
* Supports variable-loop variant for improved monitorability