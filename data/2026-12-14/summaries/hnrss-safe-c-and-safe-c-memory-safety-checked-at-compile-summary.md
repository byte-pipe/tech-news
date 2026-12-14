---
title: Safe C and Safe C++: memory safety checked at compile time
url: https://safe-c-project.github.io/
date: 2026-12-13
site: hnrss
model: gemma3:12b
summarized_at: 2026-12-14T15:43:18.893677
---

# Safe C and Safe C++: memory safety checked at compile time

# Safe C and Safe C++: Memory Safety Checked at Compile Time

## Summary

This document introduces Safe C and Safe C++, tools designed to bring memory safety checking to C and C++ codebases, aiming to eliminate common pitfalls like dangling references and pointer arithmetic. The approach focuses on a subset of the languages that can be reliably checked, offering a path to safer code without requiring a complete overhaul of existing projects.

## Key Features and Benefits:

*   **Memory Safety Focus:** Safe C and Safe C++ identify and reject unsafe code patterns, guiding developers towards safe alternatives.
*   **Non-Intrusive Adoption:** The tools can be integrated into existing workflows without modifying the toolchain. They can be run statically to identify errors or used as a compiler with runtime bounds checks.
*   **Incremental Adoption:** Code can be adopted incrementally, one file at a time, or specific code blocks can be temporarily excluded using the `__unsafe` annotation.
*   **Clear Error Messages:** Errors point directly to safe alternatives, simplifying the remediation process.
*   **Proven and Tested:** The core logic is formally proven in Lean, and the implementation is rigorously tested using fuzzing, standard test suites (NIST Juliet), and real-world code rewrites.
*   **C Compatibility:** The tools also support analysis and safe adoption of C code.
*   **Community Driven:** The project welcomes contributions and feedback from the community.

## How it Works:

*   **Static Analysis:** Initially, the tools perform static analysis, identifying errors without generating output files.
*   **Runtime Checks (Optional):** As a compiler, Safe C/C++ can add runtime bounds checks, introducing a small performance overhead (0-9% typically).
*   **Code Transformation:** Many fixes involve relatively small rewrites to use safer alternatives like `std::span`, `std::vector`, or `std::array`.

## User Feedback:

Early adopters have reported success in uncovering bugs and improving code quality.

## Future Directions:

Future development will focus on:

*   Detailed explanations of the underlying mechanisms (borrow checker, lifetimes, bounds checking).
*   Guidance for adopting Safe C++ and Safe C.
*   Comparisons with other memory safety approaches (Rust, Fil-C, Circle).
*   Expanded documentation and FAQs.

## About the Creator:

Chad Smith, the creator, is an LLVM contributor and developer of gdbgui and pipx, motivated by a desire to improve the safety and reliability of C and C++ development, particularly in safety-critical applications.