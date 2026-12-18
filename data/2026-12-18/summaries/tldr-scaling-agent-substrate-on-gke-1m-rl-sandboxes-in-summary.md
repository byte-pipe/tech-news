---
title: Scaling Agent Substrate on GKE: 1M RL sandboxes in 28s | Google Cloud Blog
url: https://cloud.google.com/blog/topics/ai-infrastructure/scaling-agent-substrate-on-gke-1m-rl-sandboxes-in-28s
date: 2026-12-18
site: tldr
model: gemma3:12b
summarized_at: 2026-12-18T12:13:36.406873
---

# Scaling Agent Substrate on GKE: 1M RL sandboxes in 28s | Google Cloud Blog

# 1M Sandboxes in Under 28 Seconds: Scaling Agent Substrate on GKE for RL

This article announces the expansion of Agent Substrate on Google Kubernetes Engine (GKE) for large-scale agentic reinforcement learning (RL) and evaluations, introducing env-rl, an RL rollout stack built on Substrate. The goal is to enable teams to keep expensive GPU and TPU accelerators busy by launching sandboxes quickly and minimizing overhead.

## Key Highlights:

*   **Performance:** Agent Substrate on GKE launched 1 million concurrent sandboxes in under 28 seconds, a 1.9x improvement over the nearest public benchmark.
*   **Agent Substrate & env-rl:** These tools provide million-sandbox scale, multi-terabyte image streaming, and durable isolation within a single GKE cluster.
*   **Agent Substrate Architecture:** It combines standard Kubernetes with a new abstraction layer called "stateful agent actors," multiplexing dozens of sandboxes onto each node and utilizing a dedicated control plane.
*   **Addressing Limitations of Standard Kubernetes:** Standard Kubernetes Pods are not optimized for the high churn and stateful nature of RL sandboxes. Agent Substrate addresses this with its new abstraction layer.
*   **Five Key Characteristics for RL Success:** The article outlines five critical factors for successful RL runs:
    *   **Large Image Sizes:** The Image Streaming plugin supports on-demand streaming of large container images, avoiding lengthy pre-pulls.
    *   **High Churn:** Agent Substrate's control plane handles the continuous creation, reset, and teardown of sandboxes.
    *   **Low Latency:** On-demand image streaming and fast resumes minimize startup times.
    *   **Compute Density:** Efficient CPU and memory management allows for packing more sandboxes per core.
    *   **Reliability & Isolation:** Durable state commits and strong isolation (via gVisor or microVMs) are maintained.
*   **Benchmark Results:** A comprehensive benchmark demonstrated:
    *   Streaming of 55 TB of images on demand.
    *   Sustained over 1 million active sandboxes and 5,000 starts/resumes per second.
    *   Sub-second P95 cold starts and P99 resumes.
    *   Over 85 active sandboxes per vCPU.
    *   Zero failures across 6.57 million tasks.