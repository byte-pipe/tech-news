---
title: Why I Rewrote type-tune from TypeScript to Rust 🦀 - DEV Community
url: https://dev.to/necoz/why-i-rewrote-type-tune-from-typescript-to-rust-1egg
date: 2026-11-18
site: devto
model: llama3.2:1b
summarized_at: 2026-11-22T06:10:54.749936
---

# Why I Rewrote type-tune from TypeScript to Rust 🦀 - DEV Community

# Type-Tune: A Rust-Powered CLI for Finding Shared TypeScript Types

## Introduction

Type-tune is a CLI tool that helps find shared TypeScript types and move them to a better place without manual updates of imports, dependencies, and barrel exports. It was originally written in TypeScript, but has since been ported to Rust.

## Why Type-Tune?

Type-tune was initially created by a TypeScript lover as a tool to help identify and move shared types in a project. It was designed to be a more robust alternative to manual tracking of imports and barrel exports.

## The Story Behind Type-Tune

The original implementation of type-tune was written in TypeScript by the author, who had a working solution already in place. However, they decided to take advantage of the era to pursue a new project that genuinely excited them.

## From TypeScript to Rust

The author has been working on the project for some time, and has successfully translated their design documents, tests, and TypeScript types to Rust. They aim to use Rust for this project, as it aligns with their personal coding style and philosophy.

## Key Features

* Finds shared TypeScript types and helps move them to a better place without manual updates of imports, dependencies, and barrel exports
* Uses deterministic candidate IDs to discover shared types
* Includes a review plan and re-exports validation for a more robust workflow
* Guides are available in the official documentation, including installation, the first scan, and the review workflow

## Why Not Go Directly to Rust?

The author notes that they don't think it's feasible to simply hand over everything to AI without human oversight and maintenance. However, they do acknowledge that Rust is a great choice for this project, given its strong typing and performance features.

## Conclusion

Type-tune is a useful tool for finding shared TypeScript types and moving them to a better place, but its origins are rooted in TypeScript. The author's decision to port the tool to Rust reflects their commitment to using Rust for their personal projects and their desire to create a more robust and maintainable workflow.