---
title: Building z86: Lessons from Implementing an Out-of-Order x86 CPU on FPGA - Small Things Retro
url: https://nand2mario.github.io/posts/2026/z86
date: 2026-12-03
site: tldr
model: llama3.2:1b
summarized_at: 2026-12-03T06:10:13.525303
---

# Building z86: Lessons from Implementing an Out-of-Order x86 CPU on FPGA - Small Things Retro

**Building z86: Lessons from Implementing an Out-of-Order x86 CPU on FPGA - Small Things Retro**

The project aims to create an open-source superscalar out-of-order x86 CPU core, addressing a gap in the market. The core is based on Tomasulo's algorithm, register renaming, and reorder buffers, which are commonly used in universities and is not widely available in open-source FPGA or chip projects.

**Key Points:**

* The project started with collecting Intel P6 materials, including software developer's manuals, patents, and community microcode notes.
* A vintage Dell OptiPlex GXpro (Pentium Pro stepping 6.19) was acquired in early September 2026, marking the beginning of the project.
* The project grew into a dual-board release targeting the Xilinx ZCU104 and Kria KV260.
* The architectural mechanisms, engineering challenges, and lessons learned from implementing an out-of-order x86 CPU are discussed in the article.

**Main Ideas:**

* The project aims to fill a gap in the open-source CPU space by creating an out-of-order superscalar x86 core.
* The core is based on Tomasulo's algorithm, register renaming, and reorder buffers, which are commonly used in universities.
* The project started with collecting Intel P6 materials and acquired a vintage Dell OptiPlex GXpro in early 2026.
* The project grew into a dual-board release targeting Xilinx and Kria FPGAs.

**Architectural Mechanisms:**

* In-order and out-of-order processors are fundamentally different machines.
* z486 is a classic 5-stage in-order pipeline, while a P6-class CPU is a 14-stage out-of-order machine.
* Dynamic scheduling is used to improve real-world performance, especially on x86.

**Engineering Challenges:**

* Compilers only have eight integer GPRs and memory latency dominates, making dynamic scheduling crucial.
* Register renaming and reorder buffers are essential for out-of-order execution.

**Lessons Learned:**

* Out-of-order processors can be more efficient in real-world scenarios.
* Dynamic scheduling is a crucial aspect of out-of-order execution.
* Open-source FPGA and chip projects often focus on RISC-V, but an out-of-order x86 core can serve as a teaching artifact and practical foundation for future projects.