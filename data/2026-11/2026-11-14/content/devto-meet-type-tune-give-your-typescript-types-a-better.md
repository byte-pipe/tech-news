---
title: Meet type-tune! 🦀 Give Your TypeScript Types a Better Home! 😸 - DEV Community
url: https://dev.to/necoz/meet-type-tune-give-your-typescript-types-a-better-home-1p6l
site_name: devto
content_file: devto-meet-type-tune-give-your-typescript-types-a-better
fetched_at: '2026-11-14T06:00:27.330089'
original_url: https://dev.to/necoz/meet-type-tune-give-your-typescript-types-a-better-home-1p6l
author: nyaomaru
date: '2026-11-11'
description: Hoi hoi! 👋 I'm @nyaomaru, a frontend engineer who is actually allergic to crabs! 🙀🦀 Today, I have... Tagged with rust, typescript, showdev, opensource.
tags: '#showdev, #rust, #typescript, #opensource'
---

Addresses type clutter from AI-generated code

Hoi hoi! 👋

I'm@nyaomaru, a frontend engineer who is actually allergic to crabs! 🙀🦀

Today, I have another exciting announcement!

I've just released a new open-source tool calledtype-tune! 🦀🎉

## necoz-oss/type-tune

### A Rust-powered CLI to find shared TypeScript types and move them safely. 🦀

# type-tune

### Give shared TypeScript types a better home. 😸

Scan. Review. Move. Validate.

type-tuneis a Rust-powered CLI that finds shared TypeScripttypealiases andinterfacedeclarations and helps move them without manually chasing imports.

It creates a reviewable plan, updates supported type imports and re-exports, and validates the rewrite with TypeScript.You decide what moves and where.

Guides for installation, the first scan, and the review workflow live in theofficial documentation. Releases are listed onGitHub Releases, and the package istype-tuneon npm.

## Why type-tune?

Types often start next to a component or utility, then end up shared across a project. Moving them later means tracking imports, local dependencies, and barrels by hand.

* Discovershared types with deterministic candidate IDs.
* Reviewplan.mdand choose the destination before making changes.
* Rewritesupported type-only imports, aliases, and simple barrels while keeping compatibility re-exports at the original…

View on GitHub

type-tune-docs.vercel.app

It's a small CLI tool built with Rust 🦀 that helps you find shared TypeScript types and move them to a better place.

Scan. Review. Move. Validate.

Sounds simple, right?

Well, that's exactly the idea! 😸

## 🐈 What Is type-tune?

If you've worked on a large TypeScript project, you've probably used tools likeKnip.

Knipis awesome! 🎉

It helps us find unused files, exports, and dependencies, making it easier to clean up our codebases.

But there's another problem I've been thinking about.

What about types that are still being used, but aren't organized very well?

TypeScript types are incredibly reusable.

A type declared in one component might eventually be needed by another component, an API module, or even an entire feature.

But in practice, we don't always pay much attention to maintaining our type declarations.

For example, imagine we have this

// src/features/order/OrderPage.tsx

export
 
type
 
OrderSummary
 
=
 
{

 
id
:
 
string
;

 
total
:
 
number
;

}
;

Enter fullscreen mode

Exit fullscreen mode

At first,OrderSummarymight only be used byOrderPage.

But as the feature grows, other files start importing it.

And sometimes, developersend up declaring similar types againbecause they don't realize something reusable already exists.

Eventually, we might have:

* Types scattered across components and utilities.
* Similar type declarations repeated within the same feature.
* Shared types living in files that don't really belong to them.
* Imports that make refactoring unnecessarily complicated.

Everything still works!

But is it easy to maintain?

Hmm, not really. 😹

That's where type-tune comes in!

type-tune finds exported types and interfaces that are already shared across multiple files and helps relocate them to more appropriate locations.

It can also update supported imports and preserve compatibility re-exports, so we don't have to manually chase references around the project.

UnlikeKnip, which focuses on unused code, type-tune focuses onorganizing types that are actually being used.

They're complementary tools!

One helps us remove what we don't need. The other helps us organize what we still need. 😸

## 💡 Why Did I Build It?

This idea actually came from my own experience.

I was working on refactoring a production codebase withmore than 300,000 lines of code.

And one thing kept bothering me.

We weren't making very good use of our existing types.

Even within the same feature, types that could have been shared were sometimes declared separately.

Some types had gradually become shared dependencies, but their locations still reflected where they were originally created.

As the codebase grew, maintaining those relationships became increasingly difficult.

And there was something else I noticed.

### 🤖 Types Are Even More Valuable in the AI Era

I've been working with AI-assisted development quite a lot recently.

And through that experience, I've come to appreciate TypeScript's type system even more.

Types aren't just there to catch mistakes.

They can also act as useful guardrails for AI coding agents.🛤️

Well-defined types help communicate the structure of our applications, the relationships between data, and the contracts our code is expected to follow.

In my experience, making those contracts clear is an important part of building an effective AI development workflow.

But there's a catch!

If our types are duplicated, scattered, or poorly maintained, we're not making full use of that information.

So I started wondering

Why don't we have a tool that helps us maintain the structure of our types automatically?

I looked around, but couldn't find a tool that quite solved the problem I had in mind.

So

I decided to build one myself!🦀🎉

YAY!!!

## 🚀 How to Use type-tune

Getting started is pretty simple!

### 📦 Installation

You can install type-tune fromnpm

npm install -D type-tune

Enter fullscreen mode

Exit fullscreen mode

Or withpnpm(My favorite 😸)

pnpm add -D type-tune

Enter fullscreen mode

Exit fullscreen mode

You can also try it without installing it into your project

npx type-tune scan --project tsconfig.json

Enter fullscreen mode

Exit fullscreen mode

The npm package requires Node.js v22 or later and runs a platform-specific native Rust binary.

And since type-tune is written in Rust, you can also build and install it directly from GitHub using Cargo! 📦

cargo install --git https://github.com/necoz-oss/type-tune --tag v1.0.0 type-tune

Enter fullscreen mode

Exit fullscreen mode

The Rust source requires Rust 1.99 or later.

### 🔍 Step 1. Find Shared Types

First, scan your TypeScript project

npx type-tune scan --project tsconfig.json

Enter fullscreen mode

Exit fullscreen mode

type-tuneanalyzes your project and finds candidates for relocation.

By default, it looks for exported types and interfaces referenced by at least two other files.

And don't worry!

Scanning doesn't modify your code.😸

### 📋 Step 2. Create a Refactoring Plan

Next, generate a plan

npx type-tune plan \
 --project tsconfig.json \
 --out .type-tune/plan.json \
 --markdown .type-tune/plan.md

Enter fullscreen mode

Exit fullscreen mode

This creates a JSON plan and a Markdown file you can review.

You can inspect which types were found, where they're currently declared, and where they could be moved.

### 🐈 Step 3. Review the Changes

Here's an important part!

type-tune doesn't decide to move everything automatically.

Every candidate starts asignore.

You can review the plan and choose which declarations should actually move.

npx type-tune review \
 --markdown .type-tune/plan.md

Enter fullscreen mode

Exit fullscreen mode

You can also edit the Markdown plan manually.

I wanted the tool to automate the tedious work while keeping architectural decisions in the developer's hands.

Automation is useful. But control matters too!😸

### 🦀 Step 4. Apply the Changes

Once you've reviewed your plan, you can preview the refactoring

npx type-tune apply \
 --plan .type-tune/plan.json \
 --markdown .type-tune/plan.md \
 --dry-run

Enter fullscreen mode

Exit fullscreen mode

type-tune performs the supported rewrites, validates them with TypeScript, and restores the changed files after a normal dry-run.

When you're happy with the plan, run

npx type-tune apply \
 --plan .type-tune/plan.json \
 --markdown .type-tune/plan.md

Enter fullscreen mode

Exit fullscreen mode

That's it! 🎉

For supported transformations,type-tunehandles moving declarations, updating type imports, and validating the result with the TypeScript compiler.

Of course, you should still review the Git diff and run your project's own checks.

### ✨ Want to Move Just One Type?

There's also a direct extraction command!

npx type-tune extract OrderSummary \
 --from src/features/order/OrderPage.tsx \
 --to src/features/order/types/order.ts \
 --project tsconfig.json \
 --dry-run

Enter fullscreen mode

Exit fullscreen mode

Pretty handy, right?😸

## 🐈 Let's Build type-tune Together!

I released type-tune underNecozbecause I want to build it together with other developers! 😸💚

## Necoz · GitHub

A friendly open-source community building small, simple, and useful tools together. 😸 - Necoz

 github.com
 

And this time, with Rust! 🦀

I believe open source becomes even more exciting when we share ideas, learn from each other, and build things together.

So, if you have any ideas, suggestions, or want to contribute,I'd love to hear from you!

Let's grow type-tune together! 🐈

## 🌱 Just the Beginning!

This is the first public release,v1!

type-tune currently focuses on exported TypeScripttypealiases andinterfacedeclarations in.tsand.tsxfiles.

It doesn't automatically merge duplicate type definitions or handle every possible TypeScript refactoring yet.

But I think it's a useful first step toward making type maintenance easier.

And there's still plenty of room to improve!

We'd love to hear about the problems you've encountered while maintaining types in large TypeScript projects.

Maybe you've run into the same challenges!

Or maybe you've found a completely different approach.

Either way, I'd love to learn from your experience! 💚

## 💚 Check It Out!

type-tune is open source and available on GitHub!

## necoz-oss/type-tune

### A Rust-powered CLI to find shared TypeScript types and move them safely. 🦀

# type-tune

### Give shared TypeScript types a better home. 😸

Scan. Review. Move. Validate.

type-tuneis a Rust-powered CLI that finds shared TypeScripttypealiases andinterfacedeclarations and helps move them without manually chasing imports.

It creates a reviewable plan, updates supported type imports and re-exports, and validates the rewrite with TypeScript.You decide what moves and where.

Guides for installation, the first scan, and the review workflow live in theofficial documentation. Releases are listed onGitHub Releases, and the package istype-tuneon npm.

## Why type-tune?

Types often start next to a component or utility, then end up shared across a project. Moving them later means tracking imports, local dependencies, and barrels by hand.

* Discovershared types with deterministic candidate IDs.
* Reviewplan.mdand choose the destination before making changes.
* Rewritesupported type-only imports, aliases, and simple barrels while keeping compatibility re-exports at the original…

View on GitHub

If you find it interesting,please consider giving it a ⭐ on GitHub!😸

And if you have any ideas, suggestions, or bugs to report, feel free to open an issue or contribute!

Every bit of feedback helps make these little projects better.

### 🦀 Coming Up Next

Oh, and one more thing!

You might be wondering

Why did I choose Rust instead of TypeScript to build a TypeScript refactoring tool? Is nyaomaru a TypeScript lover, isn't it?🤔

That's actually an interesting story!

I'll talk about the reasons behind that decision, what I learned while building it, and my experience using Rust in my next article!

Stay tuned! 🦀

Thanks for reading, and happy coding! 😸🙌

## 💚 Join Our Necoz Community!

Oh, and one more thing! 😸

We also have aNecoz community on DEV! 🎉

## NecozFollow

 Necoz is a friendly open-source community building small, simple, and useful tools for developers. 🐈 

Everyone is welcome, from first-time contributors to experienced engineers. 

Let's build something awesome together! 😸
 

Everyone is welcome, whether you're a developer, a writer, or just curious!

Wanna join? Leave a comment below and I'll send you an invitation!💌

No pressure, no obligations. Just come hang out with us! 🐈

Small. Simple. Useful. Built Together!💚

Submit

Preview

Dismiss

 View full discussion (36 comments)