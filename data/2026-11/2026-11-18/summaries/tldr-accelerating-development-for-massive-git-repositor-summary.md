---
title: Accelerating development for massive Git repositories - Google Developers Blog
url: https://developers.googleblog.com/accelerating-development-for-massive-git-repositories
date: 2026-11-18
site: tldr
model: llama3.2:1b
summarized_at: 2026-11-18T06:09:51.791606
---

# Accelerating development for massive Git repositories - Google Developers Blog

## Accelerating Development for Massive Git Repositories

### Introduction

The Android ABFS Team is excited to announce the open-source implementation of Another Build File Service (ABFS), a full-stack solution for accelerating development in massive Git repositories.

### Key Features

* **Reduced Checkout Times**: ABFS can fetch Android Open Source Project (AOSP) source code in under 8 seconds and build it in under 2 minutes.
* **Reduced Full Build Times**: ABFS enables parallel workflows, resulting in full build times of just over 1 minute.
* **Shared Cache Reuses**: ABFS uses content-addressability to reuse build actions across CI and developer workspaces.
* **Parallel Agent Workflows**: ABFS supports parallel workflows for developers and agents, improving productivity and efficiency.

### Case Study: Android

* **AOSP Code Size**: The Android 17 open-source release contains 1,084 Git projects, 1,620,371 regular files, and 324,457 directories, with a total code size of 161 GB and 155 GB build output.
* **Build Cacheability**: The Cuttlefish emulator target builds can be executed in under 1 minute, resulting in a significant reduction in build times.

### Benefits

* **Improved Productivity**: ABFS enables parallel workflows, reducing setup times and improving overall productivity.
* **Increased Efficiency**: ABFS accelerates development, reducing full build times and checkout times.
* **Scalability**: ABFS is designed to scale to other massive Git-based projects, making it a valuable tool for developers and agents.