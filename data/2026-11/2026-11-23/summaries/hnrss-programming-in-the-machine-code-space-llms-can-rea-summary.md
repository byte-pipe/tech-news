---
title: Programming in the Machine Code Space: LLMs can read & write executables byte by byte
url: https://sgiannopoulos.github.io/blog/machine-code-programming/
date: 2026-11-18
site: hnrss
model: llama3.2:1b
summarized_at: 2026-11-23T01:03:08.282724
---

# Programming in the Machine Code Space: LLMs can read & write executables byte by byte

# Machine Code Programming: LLMs Read & Write Executables Byte by Byte

## Introduction

* Large Language Models (LLMs) can now understand and write machine code.
* This breakthrough enables them to program directly in binary.

## Key Findings

* GPT-6.1 Sol can read and write executables byte by byte without any tools or disassemblers.
* The model successfully analyzed:
 + A known malware sample correctly identifying its behavior and extracting IoCs.
 + An unknown malware sample correctly identifying its behavior.
 + Three unknown malware samples correctly identifying their behavior.
 + An open-source statistics tool.
* These findings suggest that LLMs can program directly in machine code instead of using high-level languages.
* Preliminary evidence that this isn't limited to closed models.

## Machine Code Programming Process

* DefineMachine Code Programming as a general-purpose LLM reasoning directly about an executable's bytes, with no compiler, assembler, disassembler, or execution between the LLM and the file.
* Test three abilities:
 + Reading: Understand what a program does from its hex dump.
 + Extending: Make a feature by editing the bytes in place.
 + Writing: Produce a working executable from a description alone.
 + Applying it: Analyze real malware the same way.

## Experimental Results

* **Reading:** The model successfully identified the behavior of wordcount, a program that counts words in a given text.
* **Extending:** The model added a feature to wordcount by editing the bytes in place.
* **Writing:** The model wrote wordcount from scratch.
* **Applying it:** The model analyzed a malware sample correctly identifying its behavior.

## Future Implications

* LLMs may write machine code directly in the future.
* This breakthrough raises interesting questions about the future of reverse engineering, malware analysis, and programming.

## Related Research

* Takehi et al. recently showed that LLMs can read and write neural network weights directly.
* Other research on machine code programming and LLMs is ongoing.