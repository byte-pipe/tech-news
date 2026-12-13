---
title: 'GitHub - google/anneal: Formal verification for Rust programs in Lean 4 · GitHub'
url: https://github.com/google/anneal
site_name: hackernews_api
content_file: hackernews_api-github-googleanneal-formal-verification-for-rust-p
fetched_at: '2026-12-10T06:50:01.366573'
original_url: https://github.com/google/anneal
author: droidjj
date: '2026-12-09'
description: Formal verification for Rust programs in Lean 4. Contribute to google/anneal development by creating an account on GitHub.
tags:
- hackernews
- trending
---

main
Branches
Tags
Go to file
Code
Open more actions menu

## Latest commit

 

## History

1,123 Commits
1,123 Commits

## Folders and files

Name
Name
Last commit message
Last commit date
.agents
.agents
 
 
.config
.config
 
 
.github
.github
 
 
ci
ci
 
 
correspondence/
Anneal
correspondence/
Anneal
 
 
crates/
exocrate
crates/
exocrate
 
 
docs
docs
 
 
experimental
experimental
 
 
site
site
 
 
skills
skills
 
 
tests
tests
 
 
theory
theory
 
 
tools
tools
 
 
trusted
trusted
 
 
vendor
vendor
 
 
.dockerignore
.dockerignore
 
 
.gitignore
.gitignore
 
 
ACKNOWLEDGMENTS.md
ACKNOWLEDGMENTS.md
 
 
AGENTS.md
AGENTS.md
 
 
CLAUDE.md
CLAUDE.md
 
 
CODE_OF_CONDUCT.md
CODE_OF_CONDUCT.md
 
 
CONTRIBUTING.md
CONTRIBUTING.md
 
 
Cargo.lock
Cargo.lock
 
 
Cargo.toml
Cargo.toml
 
 
LICENSE-APACHE
LICENSE-APACHE
 
 
LICENSE-BSD
LICENSE-BSD
 
 
LICENSE-MIT
LICENSE-MIT
 
 
META_PRINCIPLES.md
META_PRINCIPLES.md
 
 
PRINCIPLES.md
PRINCIPLES.md
 
 
README.md
README.md
 
 
SECURITY.md
SECURITY.md
 
 
THIRD_PARTY_NOTICES.md
THIRD_PARTY_NOTICES.md
 
 
THREAT_MODEL.md
THREAT_MODEL.md
 
 
flake.lock
flake.lock
 
 
flake.nix
flake.nix
 
 
rustfmt.toml
rustfmt.toml
 
 
View all files

## Repository files navigation

# Anneal

Annealis a formal verifier for Rust. As the Rust aphorism goes, if it compiles,
it works. Anneal is built to extend this aphorism beyond safe Rust (to unsafe Rust)
and beyond memory safety (to other safety or correctness properties).

Anneal requires three ingredients: yourprogram, yourspecificationof
intended program behavior, and yourproofthat your program conforms to your
specification. Anneal validates these artifacts against each other and produces
a human-readablereceiptof what has beenprovento be correct, what isassumedto be correct, and whatisn'tcorrect.

Warning

Anneal is alpha quality software in rapid development. While it is not yet a
trustworthy oracle for program correctness, itisa useful oracle for program
bugginess. Proceed with cautious excitement.

## Why safe Rust is not enough forunsafecode

Rust promises that all safe Rust code is memory safe. It does this by encoding
the requirements for memory safety in the type system, ensuring that if a
program type checks, then it is memory safe.1The same is not true of unsafe
Rust code.

One way to understand this distinction is that a safe Rust function must be
memory safeno matter what value is passed in. Considerusize::strict_div:

impl
 
usize
 
{

 
/// # Panics

 
///

 
/// This function will panic if `rhs` is zero.

 
pub
 
fn
 
strict_div
(
self
,
 
rhs
:
 
usize
)
 -> 
usize
;

}

A safe implementation ofstrict_divis forced to handleall possible valuesofselfandrhs, includingrhs == 0. It can choose to return an arbitraryusizeor, as it does in practice, panic — but it cannot exhibit a memory safety
bug, becauserustcwill reject any safe implementation that could.

By contrast, consider the unsafeusize::unchecked_div_exact:

impl
 
usize
 
{

 
/// # Safety

 
///

 
/// This results in undefined behavior when `rhs == 0` or `self % rhs != 0`.

 
pub
 
unsafe
 
fn
 
unchecked_div_exact
(
self
,
 
rhs
:
 
usize
)
 -> 
usize
;

}

The Rust type system has no way to express "a pair ofusizes such thatrhs != 0andself % rhs == 0". The type signature ofunchecked_div_exactis thereforetoo permissive. While the type system still rules out some invalid inputs
(for example,-1), other illegal values compile and trigger undefined behavior at
runtime:

let
 res
:
 
usize
 = 
unsafe
 
{
 
1usize
.
unchecked_div_exact
(
0
)
 
}
;

In this view, unsafe Rust differs from safe Rust in thatsome type-safe values
are still illegal, while in safe Rustall type-safe values are legal(where "illegal" means "will trigger undefined behavior").

Anneal's goal is to extend Rust's compile-time promise tounsafecode — and
beyond memory safety to developer-defined contracts — by making those contracts
machine-checked just like types already are.

Rust

Anneal

Command

cargo check

cargo anneal verify

Contract surface

Rust types

Rust types + formal specifications
2

Guarantee

Safe code is memory safe

Verified code is UB-free and obeys its stated specifications
3

Boundary

unsafe
 code is unchecked

Code outside the Rust Abstract Machine (FFI, inline asm) is unchecked and must be axiomatized

Human review surface

All 
unsafe
 blocks and their safety invariants

Specifications + TCB audit log

## How Anneal earns your trust

Anneal is a large codebase which aspires to be used in security-critical domains.So why should you trust Anneal?

Our answer is this: Anneal's architecture, development infrastructure, and team
practices follow three core principles:

1. Keep the TCB simple, small, and auditable: Anneal separatesfindinga
proof fromcheckingit. Every verification obligation is stated inLean 4, a proof assistant whose small typechecking kernel checks
proof terms from first principles. Untrusted tactics, proof libraries, and
proof scripts do the heavy lifting, while Anneal enforces strict isolation
so a buggy or adversarial proof can make verification fail, but cannot
smuggle a false theorem past the kernel. That confines soundness-critical
code to a small Trusted Computing Base (TCB) undertrusted/with four components:* Compiler-to-MIR capture: translatesrustc's Mid-level Intermediate
Representation (MIR) faithfully and records the exact compilation flags,
target layout, and scope.
* Boundary and specification auditing: ensures untrusted Lean code cannot
exploit macros, elaborators, namespaces, or compiler overrides to bypass
the kernel.
* Orchestration and receipt integrity: binds source inputs, compiler
configuration, specifications, and verification results into an auditable
receipt so human review can stay bounded to stated specifications and the
TCB audit log (automated complete review-surface reporting is still in
progress).
* Mechanized Rust MIR semantics: defines a semantics for MIR syntax that
has been mechanically lowered to Lean data types.
2. Ground semantics in existing semantic authorities: Rather than judging
our Rust MIR model solely by tests or definitions we wrote ourselves, we
anchor it against established compilers, interpreters, and formal
specifications:* Formal refinement proofs against reference semantics (lean-miriandMiniRust): in blocking CI onmain, Anneal proves kernel-checked
refinement and fault-equivalence theorems showing that its MIR semantics
soundly abstract a pinnedlean-mirireference model, complemented by
correspondence proofs anchored to a pinnedMiniRustspecification.4
* Differential testing and fuzzing against realrustcand Miri: we
execute real and generated Rust programs throughrustc, Miri, and
Anneal's MIR semantics to surface semantic divergences that no internal
proof can catch.5
3. Continuously check meaningfulness: No model or boundary check is
perfect, so we deploy continuous testing and structural defenses to surface
bugs quickly and rule out whole classes of mistakes by construction:* Mutation testing and adversarial red-teaming: a continuous agent-driven
red teaming harness deliberately mutatestrusted/guards, semantic rules,
and real user code, and runs red-team campaigns against the capture, sandbox,
and audit boundaries to verify that broken code and hostile inputs fail
closed rather than silently passing.
* Structural containment and non-oracle invariants: we enforce dependency
boundaries that align with our model of the TCB, isolate Lean elaboration
inside OS sandboxes, enforce default-deny syntactic pre-flight checks
before Lean elaboration, check proofs across independent kernels, and run
structural lints to eliminate classes of bugs by construction.6

For the full explanation of our assurance model—what does not need to be
trusted, where trust lives, and how we ground and test our trusted
components—readHow Anneal Earns Your Trust.

### Agent skills

Runcargo anneal skillto print the bundledcargo-annealSKILL.mdwithout setting up the Anneal toolchain, orcargo anneal skill listto list
all bundled skills. Alternatively, with GitHub CLI's experimentalgh skillpreview feature, install the skill into a project
repository by settingANNEAL_REVto an explicit release tag or source commit:

gh skill install google/anneal \
 trusted/cargo-anneal/skills/cargo-anneal/SKILL.md \
 --agent codex --scope project --pin 
"
${ANNEAL_REV
:?
set the source revision}
"

See theAnneal skills indexfor the companionspec-authoring,proof-scaling,
andboundary-auditskills.

## Acknowledgments

Anneal builds on decades of research and engineering in formal verification,
programming languages, proof checking, and systems isolation, and is only
possible thanks to the work of countless researchers and software engineers.
For the full list of external papers, tools, and libraries that have shaped
Anneal, seeACKNOWLEDGMENTS.md.

## Security

If you discover a security vulnerability in Anneal, please follow the reporting
instructions inSECURITY.md.

## License

Anneal is distributed under the terms of the 2-Clause BSD license
(LICENSE-BSD), the Apache License, Version 2.0
(LICENSE-APACHE), or the MIT license
(LICENSE-MIT), at your option (BSD-2-Clause OR Apache-2.0 OR MIT).

All contributions to Anneal are governed by Google's Contributor License
Agreement; seeCONTRIBUTING.md.

Committed third-party components and static assets (includingvendor/lean-miri/,vendor/minirust/, andsite/static/fonts/baskervville/) retain
their upstream open source licenses; seeTHIRD_PARTY_NOTICES.md.

## Footnotes

1. Barring compiler and platform bugs, which do exist.↩
2. In the current alpha, specifications live out-of-line in Lean modules
(with an untrusted Rust-syntax lowering tool intools/anneal-spec/);
first-class inline Rust specification syntax is roadmap work.↩
3. Anneal's conditional promise:ifthe code in the TCB audit log is
correct, its assumptions are valid,andAnneal emits no errors in an
uncompromised environment,thenthe verified code is UB-free and satisfies
its stated specifications. SeePrinciplesand thethreat model.↩
4. Onmaintoday, universallean-mirirefinement and fault-equivalence
proofs cover the default pointer-free scalar profile (Profile v1). The
experimental Profile v2 semantics (adding borrowed slices, arrays, and raw
pointers without a pointer aliasing model) are not yet universally bridged;
extending correspondence to Profile v2—starting with concrete canary proofs
and progressing toward per-primitive lemmas—is active work.↩
5. Today's differential harnesses (tests/differentialandtests/itree_diff) compare scalar return values, observable call and branch
traces, panics and aborts, divergence, and coarse UB/fault verdicts acrossrustc(-O0and-O2), Miri (with Tree Borrows), and Anneal's MIR
semantics. Ongoing hardening extends these comparators to verify full
provenance-aware caller memory images and exact fault classifications.↩
6. In blocking CI onmaintoday,anneal-auditenforces the Cargo
workspace zone boundary (trusted/cannot depend ontests/ortools/),
runs default-deny syntactic pre-flight checks, compiles and replays proofs
through Lean's standalone kernel, and enforces repository hygiene and pin
lints, whilecargo-annealsandboxes target Lean elaboration on Linux
(bwrapor Landlock+seccomp). Out-of-process proof replay across independent
external kernels (nanodaandcon-ron) is implemented onmainfor newer
Lean toolchains (v4.35.0+, opt-in via--allow-unpinned-lean), and
additional structural lints—such as exhaustive wildcard-match enforcement
acrosstrusted/and split spec/model cone hashing—are in progress.↩