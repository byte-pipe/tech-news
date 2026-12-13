---
title: AI Compiler & Heterogeneous Programming-Model Landscape
url: https://stateofthefuture.io/compute/compute-architecture/ai-compiler-landscape
site_name: tldr
content_file: tldr-ai-compiler-heterogeneous-programming-model-landsc
fetched_at: '2026-11-17T02:32:13.497455'
original_url: https://stateofthefuture.io/compute/compute-architecture/ai-compiler-landscape
author: Lawrence Lundy-Bryan
date: '2026-11-17'
description: 'The competitive map for "the software layer that lets one workload run across genuinely different silicon." The question it answers: when someone claims…'
tags:
- tldr
---

Home
›
 
Compute
›
 
Compute architecture
›
 AI Compiler & Heterogeneous Programming-Model Landscape 
 
 Entry · updated 16 Nov 2026 
 
 
 
 
 
 
 
COMPILER
Turns a trained model
into steps this exact
hardware can run
MEMORY TOWER
Chip speed grew 60,000x
in 20 years; memory
speed only about 100x
THE WAIT
Fetching a number
costs far more energy
than the sum done
CHIPLET
One of several smaller
chips, made and tested
apart, joined in here
DIE-TO-DIE LINK
A short, wide bridge
to a shared standard
SILICON BASE
Joins memory and chips;
the step in short supply
LINK TO THE NEXT
Joins up to 1,024
accelerators as one
TRANSISTOR, CUT
The gate wraps right
round each stacked
sheet of silicon, each
5 to 8 nm thick
POWER FROM BELOW
Power wires moved under
the transistors, leaving
the top for signals
 
1
2
3
4
5
6
7
8
9
 
 
 
Fig. 1
 An AI chip today is a package: compute chiplets and towers of stacked memory on a silicon base, with a compiler turning the model into steps for it. Most of the time and energy goes on moving data from memory, not on the maths. Heights are exaggerated and nothing is to scale. 
Play ›
 
 
1. 1The compiler turns a trained model into the exact steps this hardware can run. Most new ones are built on one shared toolkit, MLIR.
2. 2A tower of stacked memory chips. Over twenty years chip speed grew about 60,000 times but memory speed only about 100 times, so the chips wait on it.
3. 3Fetching a number from memory costs hundreds of times more energy than the sum done with it, so moving data, not maths, sets the cost.
4. 4A chiplet: one of several smaller chips, each made and tested apart, then joined inside one package, since small chips come out of the factory working more often.
5. 5The die-to-die link: a short, wide bridge between chiplets. A shared standard, UCIe, aims to let chiplets from different makers work together.
6. 6A silicon base joins the memory towers and the chiplets. This packaging step, and the memory itself, are in short supply and mostly booked by the biggest buyers.
7. 7A link to the next package. The open UALink standard joins up to 1,024 accelerators so they work as one.
8. 8One transistor cut across: the gate wraps right round two to five stacked sheets of silicon, each 5 to 8 nanometres thick, for tighter control of the current.
9. 9Power wires run under the transistors, through the thinned silicon, which frees the wiring on top for signals.
 
 
 
 

## What it is

The competitive map for “the software layer that lets one workload run across genuinely different silicon.” The question it answers: when someone claims CUDA-like single-source languages structurally fail for heterogeneous hardware (SYCL as the cautionary tale) and offers a new programming model,who are they actually competing with?The answer is not CUDA. It is this stack. Companion toCuda Moat(the incumbent moat) andCompiler as Bottleneck for Novel Hardware(why novel silicon dies without a compiler).

This reference is the working file behind the State of the Future newsletter: a weekly dispatch and longer essays on frontier tech.Subscribe free

## Where it sits

### The one framing that matters

The naive read is “CUDA vs the challengers.” The correct read hasfour distinct layers, and most analytical errors come from comparing things at different layers:

Layer

What it is

The players

Heterogeneity it delivers

IR / substrate

Reusable compiler plumbing everything else is built on

MLIR (Multi-Level Intermediate Representation)

None by itself — it’s the 
toolkit
 for building per-target paths

Graph compiler

Compile a whole model graph, fuse ops, emit device code

XLA / OpenXLA
 (OpenXLA), 
Apache TVM

Closest to “one graph, many silicon” — 
already in frontier production

Kernel language

Write a kernel once at tile/block level, above raw CUDA

Triton (OpenAI Triton)
, Mojo (
Modular
)

One kernel across GPU 
family
 (NVIDIA+AMD), not beyond SIMT

End-to-end + runtime

Compiler + runtime that deploys & executes the artefact

IREE (Intermediate Representation Execution Environment)
, MAX (
Modular
), 
MLC-LLM (Machine Learning Compilation for LLMs)
, 
Zml
 (🇫🇷 EU, Zig/MLIR)

Functional cross-backend portability; uneven performance

A fifth layer sits above all of these: a runtime thatdecomposes a workload and places each sub-task on the chip whose execution model fits it, rather than making one kernel or graph run everywhere (Callosumbuilds here). Its competitive set is less this stack and more orchestration and scheduling (NVIDIA Dynamo, the clouds). A “new programming model” that is really a new IR or kernel language collides head-on with the mature, well-funded, vendor-backed players below.

### The players (one line each, detail on the linked pages)

* MLIR (Multi-Level Intermediate Representation)(Lattner, 2018-19, Google→LLVM) — thesubstrate. Dialects = composable IR levels designed for heterogeneity. Everyone serious builds on it: XLA, IREE, Triton, Mojo, plus vendor stacks (AMD AIE, Tenstorrent tt-mlir, SOPHGO). A new programming model would almost certainlybuild onMLIR, not compete with it. Framing MLIR as a rival is a founder red flag.
* XLA / OpenXLA/ OpenXLA(Google, ~2017; OpenXLA 2023) — thegraph compilerand the real incumbent for “one graph, many silicon.” Compiles JAX/TF/PyTorch to TPU, NVIDIA, AMD, Apple, Trainium.XLA:TPU is what lets Google and Anthropic train frontier models without NVIDIA(Anthropic’s ~1M-TPU / multi-GW bet runs through it). The asterisks: performance portability is uneven (TPU excellent, GPU good, rest patchy) and the best backend (TPU) is closed and Google-owned.Largely already “the CUDA of heterogeneous compute” at the graph layer— its only hard limit is exotic non-matmul silicon.
* Apache TVM(Tianqi Chen, UW, 2017; Apache) — thebreadth/edge compiler. Distinctive forsearch-based auto-tuning(AutoTVM/Ansor — “ML to optimise ML compilation”) and uniquely deepedge/MCUreach (microTVM) plusBYOC(“Bring Your Own Codegen”), the standard on-ramp for novel silicon (Tenstorrenttt-tvm, Qualcomm Hexagon). Still maintained (v0.25, Jun 2025) but mindshare fornewcompilers has moved to MLIR-based stacks.MLC-LLM (Machine Learning Compilation for LLMs)is its on-device-LLM flagship.
* IREE (Intermediate Representation Execution Environment)(Google, ~2019; LF AI & Data) — theMLIR-native end-to-end compiler+runtime, the most direct realisation of “compile one model → run on CPU/GPU via Vulkan/CUDA/ROCm/Metal/WebGPU.” Now effectivelyAMD-backed(via the Nod.ai/SHARK acquisition; AMD ran an IREE-based SDXL MLPerf submission Apr 2025). The closest open, vendor-backed competitor on the literal portability claim.
* Triton (OpenAI Triton)(Philippe Tillet, 2019; OpenAI) — thekernel language. Tile-over-SIMT, the default kernel backend in PyTorch 2.x (torch.compile→TorchInductor emits Triton). Runs on NVIDIA + AMD + experimental Intel/CPU.NVIDIA shipped a CUDA Tile-IR backend for Triton (30 Jan 2026)— the incumbent endorsing the higher-level model and pulling it into its orbit. Partiallyrefutesthe “single-source fails across hardware” claim, but onlywithinthe GPU/SIMT family.
* Mojo / MAX (Modular)— thebest-funded direct attemptat a new programming model for AI hardware. Chris Lattner (created LLVM + MLIR) + Tim Davis.$380M total raised, last round $250M at $1.6B (Sept 2025). Mojo (MLIR-based Python-superset) + MAX (inference platform) now run unmodified kernels acrossNVIDIA + AMD + Apple GPUs— delivered, not vapour. But: nothing beyond the GPU family, compiler still closed (open-source promised end-2026), 1.0 not yet shipped, no independent revenue, CUDA’s moat intact.

### What the precedents teach (the investor lesson)

Two hard datapoints bound any “new programming model for heterogeneous compute” bet:

1. OctoML is the cautionary tale on the business.The TVM creators’ venture-backed “cross-hardware compiler company” (~$132M raised) could not sell compiler tooling as a standalone market,pivoted to inference-serving (OctoAI), and was absorbed by NVIDIA (~Sept 2024)— which promptlysunset the cross-hardware product. The category’s strongest independent attempt ended upinside the dominant silicon vendor, and the portability product died there. SeeOctoml.Exit gravity in this category points toward acqui-hire by a chip champion, not standalone IPO.
2. Modular is the cautionary tale on difficulty + timeline.Four years, ~$380M, the literal inventor of MLIR/LLVM, and the deliverable isGPU-family portability with a still-closed compiler and no shipped 1.0.If that is what world-class pedigree and a third of a billion dollars buys, a sub-$10M seed company claiming a “fundamentally new programming model” spanningexoticsilicon is a 7-10 year, capital-hungry infrastructure bet whereadoption (unseating CUDA mindshare) is harder than the technology.

The corollary for the white space:GPU-family portability (NVIDIA↔AMD↔Apple) is now demonstrably tractable — Triton, Mojo and IREE all do it. So the strongest form of the “single-source structurally fails” claim ispartly false at the GPU layer. The genuinely open frontier — where CUDA, SYCL,andMojo all stop — is portability acrosscategorically different execution models: wafer-scale dataflow (Cerebras), in-memory/analog, optical. A smaller player’s only defensible wedge isnarrow architectural depth(own one genuinely-different silicon class end-to-end) or a layerabovethe compiler (runtime workload decomposition + placement), not head-on competition for the GPU-portability layer the incumbents already occupy.

### Confidence flags

Mojo cross-GPU benchmarks and MAX “beats vLLM” numbers are first-party (Modular), not independently reproduced at scale. OctoML acquisition price (~$165M base / >$250M with earnouts) is trade-press only; NVIDIA did not disclose terms. XLA’s exact original year (~2017) and OpenXLA’s current formal governance are not pinned to a primary source.

 
 

## What would change the view

 
* Does the winning layer for heterogeneous compute end up being the IR substrate (MLIR), the graph compiler (XLA), the kernel language (Triton/Mojo), or a runtime workload-placement layer above all of them (the Callosum shape)?
* Every independent attempt at 'the cross-hardware compiler company' so far either pivots (OctoML) or stays GPU-family-only (Modular). Does a standalone heterogeneous-compute software company ever reach durable independence, or is the exit always absorption by a silicon vendor?
* Where does the abstraction stop working? GPU-family portability (NVIDIA+AMD+Apple) is now demonstrably tractable; portability across categorically different execution models (wafer-scale dataflow, in-memory/analog, optical) is unsolved by anyone. Is that white space or a wall?