---
title: 'Safe C and Safe C++: memory safety checked at compile time'
url: https://safe-c-project.github.io/
site_name: hnrss
content_file: hnrss-safe-c-and-safe-c-memory-safety-checked-at-compile
fetched_at: '2026-12-14T06:01:33.971658'
original_url: https://safe-c-project.github.io/
date: '2026-12-13'
description: A static analyzer built into Clang that checks C and C++ for memory safety at compile time.
tags:
- hackernews
- hnrss
---

“Within C++, there is a much smaller and cleaner language struggling to get out.”

Bjarne Stroustrup, 
The Design and Evolution of C++

## Make your C and C++ verifiably memory safe.

Safe C and Safe C++ accept a subset of ISO C and C++ that can be checked. Footguns likenew/delete, pointer math, and dangling references are rejected. The compiler rejects unsafe code and guides you to a correct, safe replacement.

### Adopt it with no risk

The analysis can run statically, without replacing your existing toolchain. Run it locally or in CI to get a list of errors, and work through them at your own pace.

your code
src/*.cpp, src/*.c

your compiler
gcc, clang, MSVC, as today

safec++ / safecc
-fsyntax-only

app.o, app.exe
same as before

a list of errors
no files generated

your code
src/*.cpp, src/*.c

your compiler
as today

safec++ / safecc
-fsyntax-only

app.o, app.exe
same as before

a list of errors
no files generated

It can also run as your compiler. Then it adds run-time bounds checks where indexing can't be proven safe statically, which adds 0% to 9% run time overhead for most ofour ports, depending on how much indexing your code does. Hot loops can opt out with__unsafe.

your code
src/*.cpp, src/*.c

safec++ / safecc
as your compiler

app.o, app.exe
with bounds checks

your code
src/*.cpp, src/*.c

safec++ / safecc
as your compiler

app.o, app.exe
with bounds checks

Install

### A subset, not a new language

Most fixes are small rewrites into plain ISO C++. For example, acrossour ports, the two most common errors were taking the address of an object and creating a temporary of a class that holds a borrow. Both have straightforward, safe replacements.

- int sum(const int *a, int n)

+ int sum(std::span<const int> a)
See the rules

### Errors with a fix

Every error points to the safe alternative, so a person or a coding agent can fix it in one step.

error:
 indexing a C array or raw pointer is not
allowed in Safe C++; use std::array, std::vector
or std::span, whose operator[] is checked
Adopting Safe C++

### Evidence and proof

The core logic is proven sound in Lean. The implementation is tested against fuzzing, NIST's Juliet suite, real-world rewrites, historical CVEs and user issue reports.

21/21
real CVEs blocked
8,330
NIST Juliet cases, none missed
46/46
rules proved in Lean
23
libraries ported
See the evidence

### Incremental adoption

You can gradually adopt Safe C/C++. Adopt one file at a time, or opt code out with the__unsafeannotation.

__unsafe {
 
// legacy code, still yours to review

}
Adopting

### Works on C code too

To analyze C code, the Safe C project uses recent improvements in bounds checking and lifetime annotations, and adds new compiler-specific macros to express ownership. For example:

char *_Owned buf = malloc(n);
Adopting Safe C

## User feedback

"safecc uncovered 3 bugs after few hours annotating my code."

Zabrane
, on their C code

"I think this is very very promising and I found some problems in our code!"

Martin Webrant
, running safec++ on his team's codebase

"Super cool"

Filip Pizło
, creator of Fil-C

## Try it on your code

Try it with no change to your existing toolchain and no risk. Install it and runsafec++ -fsyntax-onlyfor C++ andsafecc -fsyntax-onlyfor C.

Install
Try it in the browser first

## What's next?

How it works
The borrow checker, lifetimes, bounds and the rules behind them.

Adopting Safe C++
Move a C++ codebase over one file at a time.

Adopting Safe C
Annotations and the order to add them in a C codebase.

Compared to other approaches
Rust, Fil-C, Circle, profiles and more.

Evidence
Real CVEs blocked, NIST Juliet, Lean proofs, ported libraries.

FAQ
Annotations, aliasing, performance, and how it compares to Carbon.

## About

Made by Chad Smith, LLVM contributor and creator ofgdbguiandpipx. I created it after over a decade of frustration and unease shipping C and C++ for avionics, and at scale at Meta. This is the experience I always felt C and C++ developers deserved, and I am thrilled to finally deliver it. It builds on years of work by the LLVM community, including Clang's lifetime analysis,-fbounds-safetyand thread safety analysis, and on ideas from Rust and Sean Baxter's Circle. Thanks for checking this project out. Please considerfiling issuesto improve things or to share success stories; I'd love to hear both. If you would like to follow me, I can be found onGitHubandX.