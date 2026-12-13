---
title: Announcing Rust 1.100.0 | Rust Blog
url: https://blog.rust-lang.org/2026/11/12/Rust-1.100.0/
site_name: hackernews_api
content_file: hackernews_api-announcing-rust-11000-rust-blog
fetched_at: '2026-11-14T06:00:23.323769'
original_url: https://blog.rust-lang.org/2026/11/12/Rust-1.100.0/
author: mbStavola
date: '2026-11-13'
description: Empowering everyone to build reliable and efficient software.
tags:
- hackernews
- trending
---

Nov. 12, 2026 · The Rust Release Team
 
 

The Rust team is happy to announce a new version of Rust, 1.100.0. Rust is a programming language empowering everyone to build reliable and efficient software.

If you have a previous version of Rust installed viarustup, you can get 1.100.0 with:

$
 rustup update stable

If you don't have it already, you can getrustupfrom the appropriate page on our website, and check out thedetailed release notes for 1.100.0.

If you'd like to help us out by testing future releases, you might consider updating locally to use the beta channel (rustup default beta) or the nightly channel (rustup default nightly). Pleasereportany bugs you might come across!

## What's in 1.100.0 stable

* Never type
* AllocatorAPI
* DropGuardAPI
* Conjuring zero-sized types
* Reporting unused dependencies in Cargo
* Reducing Cargo cache collisions
* Cargo min-publish-age
* Stabilized APIs

### Never type

After 10 years and 5 failed stabilization attempts,thenever typeis finally stable! This also completes theproject goalfor this work.

The never type, spelled!in code, is the canonical uninhabited type. It represents the type of diverging computations – computations which never resolve to any value – where any code that follows is unreachable. Expressions that terminate control flow, such asreturn,break, andstd::process::exit, also have the type!.

Since having a value of the never type is impossible, Rust permits a never-to-any coercion, allowing to turn!into any other type (this is what distinguishes it from any other uninhabited types). This can be used, for example, to not return a value from one of the branches of amatchor anif:

fn
 mrrrow
(
option
:
 Option
<
u32
>
)
 {

 let
 value
 =
 match
 option
 {

 //
 `x` has type `u32`

 Some
(
x
)
 =>
 x
,

 //
 `return` has type `!`, which is then coerced to `u32`,

 //
 allowing the `match` to pass type checking.

 None
 =>
 return
,

 }
;

 //
 ...

}

While the never type could already be used and observed this way, and even named in the return type of functions (-> !), this release allows naming the never type anywhere:

fn
 infallible_unwrap
<
T
>
(
res
:
 Result
<
T
,
 !
>
)
 ->
 T
 {

 //
 ^^ writing `Result<_, !>` was not allowed before

 let
 Ok
(
v
)
 =
 res
;

 v

}

Additionally this release changesInfallibleto be an alias to the never type. That makes all old APIs that usedInfalliblebe compatible with using!. This was the plan ever since the introduction ofInfallibleand is one of the reasons why the never type stabilization was so hard (waffle gave atalkabout some of the troubles of the stabilization).

Unfortunately, to allow changingInfallible, we had to introduce a breaking change. This release changes the "never type fallback" from()to!in editionsbefore2024 (i.e. 2015, 2018, and 2021), similarly to what hasalready been done in edition 2024. This should largely be unnoticeable, but can affect code in some rare cases (for example when ignoring a result of a function returning a generic parameter). Note that this change might also make the compiler detect more code as unreachable.

We tried to minimize the impact of this breaking change as much as possible, by providing future compatibility warnings far in advance and releasing fixes to public crates that have been broken by this. If a dependency is failing due to issues with the never type, consider updating it, as a fix might have already been released for it.

### AllocatorAPI

This release brings about the stabilization of the core parts ofallocator_api, enabling library authors to define custom allocators that can be used together with certain standard library types - currentlyVecandBox. These are enabled through the newly-stabilizedAllocatortrait.

This is the foundation of theAllocators 1.0 project goal. A lot remains to be done still, including expanding the API surface usable with custom allocators and stabilizing their use on more collections and pointer types; with the core trait and design out of the way though, expect to see more being stabilized soon!

### DropGuard: run a closure on every exit path

TheDroptrait in Rust makes it possible to run code when a variable goes out of scope, regardless of whether wereturn,?, or panic.Dropbeing a part of types means thatin Rust you never have to close a socket.

ImplementingDropcan however feel a little inconvenient when all you want is to run some code unconditionally when a function exits. This is why we’re introducingcore::mem::DropGuard: a new helper type that runs a closure when dropped.

DropGuardtakes two arguments: a variable and a closure. It implementsDerefandDerefMutso you can keep working with the variable as normal. But when dropped it runs the closure and consumes the variable.

DropGuardalso implements adismissassociated function[1]which returns the variable from the guard without running the destructor. This makes it possible to quickly implement all-or-nothing transaction-like APIs with a rollback. Here is an example implementing a parser which uses a guard to roll back mutations in case of failure:

use
 std
::
mem
::
DropGuard
;

use
 std
::
num
::
ParseIntError
;

///
 Attempt to parse all `strings` and push them into `nums`.

///
 If parsing any of them fails, `nums` remains unchanged.

fn
 parse_all
(
nums
:
 &
mut
 Vec
<
u32
>
,
 strings
:
 &
[
&
str
]
)
 ->
 Result
<
(
)
,
 ParseIntError
>
 {

 let
 len
 =
 nums
.
len
(
)
;

 let
 mut
 nums
 =
 DropGuard
::
new
(
nums
,
 move
 |
nums
|
 {

 nums
.
truncate
(
len
)
;
 //
 ← 1. Reset the vec on failure

 }
)
;

 for
 s
 in
 strings
 {

 nums
.
push
(
s
.
parse
(
)
?
)
;
 //
 ← 2. If `?` returns an error, roll back

 }

 DropGuard
::
dismiss
(
nums
)
;
 //
 ← 3. Parsing successful, dismiss the guard

 Ok
(
(
)
)

}

### Conjuring zero-sized types

As Rust'sunsafe code guidelinesare still being decided, it became clear that it would be very useful to decide what exactly it means to create zero-sized types in an unsafe way, and what we should recommend for people to do this.

This question is answered in Rust 1.100 with a single function:std::mem::conjure_zst.

Instead of transmuting(),MaybeUninit::uninit().assume_init(), or various other incantations, this is the dedicated way to create a value of a zero-sized type when you know that doing so is safe to do. If an inhabited type has no size, we know exactly what value it must be: nothing.

Of course, APIs often rely on the inability to construct such types for safety, and that's why this function is unsafe. For example, PyO3'sPython<'py>is a zero-sized marker token that represents holding the Python GIL (global interpreter lock). Many of Python's APIs require holding this lock to be safe, but conjuring a token from thin air would allow safe PyO3 calls to violate that precondition.

### Reporting unused dependencies in Cargo

Building dependencies that are no longer used or are only needed for specific platforms can slow down builds.
Rustc has theunused_crate_dependencieslint for this but it has false positives when used with Cargo because dependencies may be shared between multiple build targets, e.g.dependencies.tracing-subscriberbeing available for everybinin a package when only some may use it.

Cargo now reports unused dependencies to users, e.g.

warning: unused dependency `tracing-subscriber`

 --> Cargo.toml:23:1

 |

23 | tracing-subscriber.workspace = true

 | ^^^^^^^^^^^^^^^^^^

 |

 = note: `cargo::unused_dependencies` is set to `warn` by default

help: consider removing the dependency on `tracing-subscriber`

A limitation of this warning is that it will only appear when building every build target that may use an entry in a dependencies table.
For example, runningcargo check --bin foowon't show warnings for unused[dependencies]because anotherbinmay be present that uses them.
No warning will be shown for unuseddev-dependenciesbecause there isn't a way to ensure every development build target is built.

This warning is being introduced as part of a new linting system for Cargo, controlled by the[lints.cargo]table inCargo.toml, completing thisproject goal. See also theother lints that have been introduced.

### Reducing Cargo cache collisions

Cargo builds all libraries and binaries in thebuild-dirand then uplifts final artifacts to thetarget-dir. At this time, these share a common parent directory.
Different build configurations, like--features, can lead to different copies of libraries and binaries in thebuild-dir.
These copies are kept unique by a build-configuration hash but this hash was not always applied due to platform constraints.
This can lead to extra rebuilds, missed rebuilds, confusion over what binaries or libraries are used, and so on.
These problems get exacerbated when sharing abuild-diracross git worktrees.

Thebuild-dirnow consistently applies the build-configuration hash to all content by organizing the directories around their build step, rather than their file type, and moving the hash from a file's name to the parent directory.

This work began with thebuild directory layout project goalin 2025, and its stabilization is a milestone toward a newproject goal, unblocking future improvements such as cache garbage collection, cross-workspace cache de-duplication, cross-workspace caching, and fine grain locking.

We previously published acall for testingfor the changes that are now taking effect.
While this is an internal change, this may break build processes and tests that had workarounds for missing or incomplete features.
In some cases, the workaround is no longer needed.
Seecargo#17287for possible solutions and to add any new use cases.

### Cargo min-publish-age a.k.a. dependency cooldowns

Malicious versions of packages are often caught within hours or days after being published, by either automated scanners or by the community.
Rust 1.100 stabilizes Cargo's min-publish-age aware dependency resolution, which lets you wait for that window before it picks up newly published versions.
This practice is also known as dependency cooldowns.

You can opt in via.cargo/config.toml:

[
registry
]

global-min-publish-age
 =
 "
3 days
"

When selecting versions, Cargo now skips any version published more recently than that, and tells you what it held back:

$
 cargo update

 Updating crates.io index

 Locking 2 packages to highest compatible version as of min-publish-age

 Adding cc v1.11.0 (available: v1.18.0, published 3 hours ago)

 Adding clap 4.6.7 (available: 4.6.9, published 2 days ago)

When a new version is needed right away, you can override the check for a single update:

$
 CARGO_RESOLVER_INCOMPATIBLE_PUBLISH_AGE
=
a
l
l
o
w
 cargo
 update
 clap
 -
-precise
 4.6.9

 Updating crates.io index

 Updating clap 4.6.7 -> clap 4.6.9 (published 2 days ago, minimum age 3 days)

The newer version will be recorded inCargo.lockand kept from then on until a latercargo updatere-resolves it.

A few things to keep in mind:

* This depends on the registry recording when each version was published.
Versions without apubtimefield in the index are never held back.
* cargo installignores the minimum publish age, for both the installed crate and its dependencies.
Pin a version withcargo install foo@1.2.3if needed.
* Cooldowns reduce the risk from some supply chain attacks but are not a complete defense on their own.
Please keep reviewing dependency updates as you otherwise would.

Further work to protect the ecosystem is planned under thecrates.io supply chain hardening project goal, including quarantine support and automated detection of suspicious releases.

### Stabilized APIs

* impl PartialEq<Cow<'_, [U]>> for Vec<T, A>
* impl PartialEq<Cow<'_, [U]>> for &[T]
* impl PartialEq<Cow<'_, [U]>> for &mut [T]
* std::alloc::Allocator
* std::alloc::Global
* std::alloc::System
* impl Allocator for Global
* impl Allocator for System
* impl<A: Allocator> Allocator for &A
* impl<T: Allocator, A: Allocator> Allocator for Box<T, A>
* impl<A: Allocator> Allocator for &mut A
* impl<T: Allocator, A: Allocator> Allocator for Arc<T, A>
* impl<T: Allocator, A: Allocator> Allocator for Rc<T, A>
* Box::new_in
* Box::from_raw_in
* Box::from_non_null_in
* Box::into_raw_with_allocator
* Box::into_non_null_with_allocator
* Box::allocator
* Vec::new_in
* Vec::with_capacity_in
* Vec::from_raw_parts_in
* Vec::from_parts_in
* Vec::into_raw_parts_with_allocator
* Vec::into_parts_with_allocator
* Vec::allocator
* Child::main_thread_handle
* impl Default for std::sync::Once
* bool::toggle
* Box::take
* Box::map
* Rc::map
* Arc::map
* impl AsRef<T> for !
* impl AsMut<T> for !
* core::mem::DropGuard
* core::mem::conjure_zst
* UnsafeCell::replace
* UnsafeCell::as_ref_unchecked
* UnsafeCell::as_mut_unchecked
* str::trim_prefix
* str::trim_suffix
* [T]::trim_prefix
* [T]::trim_suffix
* Path::trim_prefix
* Vec::from_fn
* os::windows::process::CommandExt::show_window

### Other changes

Check out everything that changed inRust,Cargo, andClippy.

## Contributors to 1.100.0

Many people came together to create Rust 1.100.0. We couldn't have done it without all of you.Thanks!

1. it has deliberately been chosen not to be a method to avoid name collisions with theDerefMut-enabled method resolution on the inner type.↩