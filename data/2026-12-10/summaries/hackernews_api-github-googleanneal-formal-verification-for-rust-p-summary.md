---
title: GitHub - google/anneal: Formal verification for Rust programs in Lean 4 · GitHub
url: https://github.com/google/anneal
date: 2026-12-09
site: hackernews_api
model: llama3.2:1b
summarized_at: 2026-12-10T07:07:35.998673
---

# GitHub - google/anneal: Formal verification for Rust programs in Lean 4 · GitHub

Here is a concise and informative summary of the article:

**Overview**

The article discusses the GitHub repository for Anneal, a formal verification tool for Rust programs. Anneal is designed to extend the idea that if a program compiles, it works, beyond just ensuring memory safety.

**Key Points**

* Anneal is a formal verification tool for Rust programs
* It requires three ingredients: program code, specification of intended behavior, and proof of correctness
* Anneal validates these artifacts against each other to produce a human-readable receipt of correctness
* Warning: Anneal is alpha quality software and not yet a trustworthy oracle for program correctness

**Main Points**

* Rust promises memory safety, but safe Rust code is not necessarily memory safe
* Safe implementation of a function must handle all possible values of the function's input
* Anneal is designed to extend the idea of memory safety to other safety or correctness properties
* Anneal is built on top of Rust's type system, which ensures memory safety

**Additional Information**

* Anneal requires three separate artifacts: the program code, specification of intended behavior, and proof of correctness
* Anneal is designed to validate these artifacts against each other to produce a comprehensive verification report
* The article notes that Anneal is still in rapid development and is not yet a trustworthy oracle for program correctness