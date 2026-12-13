---
title: MaskRay • A direct -O0 code generator for LLVM
url: https://maskray.me/blog/llvm-direct-o0-code-generator
date: 2026-11-27
site: tldr
model: llama3.2:1b
summarized_at: 2026-11-27T10:49:40.463050
---

# MaskRay • A direct -O0 code generator for LLVM

## A Direct -O0 Code Generator for LLVM

The article presents an experiment that compiles a function directly from LLVM IR to machine code bytes without building a `MachineFunction`. This approach falls back to the regular pipeline one function at a time. The results show that `-O0` builds take 14% fewer instructions on x86-64 and 21% fewer on AArch64.

## Where -O0 Back-End Time Goes

The back-end's share of aclang `-O0` compilation ranges from 13% for `ScalarEvolution.cpp` to 39% for `sqlite3`. Within the back-end, the cost is spread across various passes, including `FastISel`, `RegAllocFast`, `prologue/epilogue insertion`, and others. The article highlights the shared cost and the spread of the cost across different passes.

## What "Direct" Means

The article explains that the "direct" approach involves compiling a function directly from LLVM IR to machine code without building a `MachineFunction`. This is done by skipping the pipeline and building one function at a time. The article notes that this approach creates an obligation and most of the post falls to the `Claude Code` agent to write and edit the code.

## The Value Model

The article outlines a value model for the experiment, which includes the expected performance and code size changes. The value model states that `-O0` builds take 14% fewer instructions on x86-64 and 21% fewer on AArch64. The generated code is also 10% larger on x86-64 and similar in size on AArch64.

## How it Was Tested

The article mentions that the post relied heavily on an LLM agent (Claude Code), which wrote most of the code and drafted the post. The author then edited the post, playing a part in steering the content.

## Compared with FastISel and GlobalISel

The article compares the performance of the direct approach with FastISel and GlobalISel, which are other LLVM IR to machine code compilers. The results show that the direct approach takes fewer instructions and generates less code on x86-64 and similar in size on AArch64.

## Open Questions

The article raises several open questions, including the impact of using a direct approach on the generated code's size, performance, and correctness. The author notes that the post relies heavily on the LLM agent and that more research is needed to fully understand the implications of this approach.