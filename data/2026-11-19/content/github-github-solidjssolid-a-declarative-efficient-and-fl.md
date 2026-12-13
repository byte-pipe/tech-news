---
title: 'GitHub - solidjs/solid: A declarative, efficient, and flexible JavaScript library for building user interfaces. · GitHub'
url: https://github.com/solidjs/solid
site_name: github
content_file: github-github-solidjssolid-a-declarative-efficient-and-fl
fetched_at: '2026-11-19T00:41:47.681624'
original_url: https://github.com/solidjs/solid
author: solidjs
description: A declarative, efficient, and flexible JavaScript library for building user interfaces. - solidjs/solid
---

main
Branches
Tags
Go to file
Code
Open more actions menu

## Latest commit

 

## History

4,878 Commits
4,878 Commits

## Folders and files

Name
Name
Last commit message
Last commit date
.changeset
.changeset
 
 
.cursor/
rules
.cursor/
rules
 
 
.github
.github
 
 
assets
assets
 
 
documentation
documentation
 
 
examples
examples
 
 
packages
packages
 
 
scripts
scripts
 
 
.editorconfig
.editorconfig
 
 
.gitattributes
.gitattributes
 
 
.gitignore
.gitignore
 
 
.gitpod.yml
.gitpod.yml
 
 
.nvmrc
.nvmrc
 
 
.prettierrc
.prettierrc
 
 
AGENTS.md
AGENTS.md
 
 
CHANGELOG.md
CHANGELOG.md
 
 
CODE_OF_CONDUCT.md
CODE_OF_CONDUCT.md
 
 
CONTRIBUTING.md
CONTRIBUTING.md
 
 
LICENSE
LICENSE
 
 
README.md
README.md
 
 
banner.png
banner.png
 
 
package.json
package.json
 
 
pnpm-lock.yaml
pnpm-lock.yaml
 
 
pnpm-workspace.yaml
pnpm-workspace.yaml
 
 
tsconfig.json
tsconfig.json
 
 
tsconfig.test.json
tsconfig.test.json
 
 
turbo.json
turbo.json
 
 
View all files

## Repository files navigation

Website•Docs•Tutorial•Playground•Discord

Solid is a declarative JavaScript library for building user interfaces. Instead of a Virtual DOM, it compiles templates to real DOM nodes and updates them with fine-grained reactivity. Declare your state and use it throughout your app — when a piece of state changes, only the code that depends on it re-runs.

## At a glance

import
 
{
 
createSignal
 
}
 
from
 
"solid-js"
;

import
 
{
 
render
 
}
 
from
 
"@solidjs/web"
;

function
 
Counter
(
)
 
{

 
const
 
[
count
,
 
setCount
]
 
=
 
createSignal
(
0
)
;

 
const
 
doubled
 
=
 
(
)
 
=>
 
count
(
)
 
*
 
2
;

 
// The component body runs once. Only `{doubled()}` updates when count changes.

 
return
 
<
button
 
onClick
=
{
(
)
 
=>
 
setCount
(
c
 
=>
 
c
 
+
 
1
)
}
>
{
doubled
(
)
}
</
button
>
;

}

render
(
(
)
 
=>
 
<
Counter
 
/>
,
 
document
.
getElementById
(
"app"
)
!
)
;

Try it in ourPlayground.

Explain this!

Solid compiles your JSX to real DOM operations at build time. The component function runs once on mount; reactivity is per-expression, not per-render. The{doubled()}expression compiles to a tracked update that only touches that one DOM position whencount()changes.

import
 
{
 
template
,
 
delegateEvents
,
 
insert
 
}
 
from
 
"@solidjs/web"
;

import
 
{
 
createSignal
 
}
 
from
 
"solid-js"
;

const
 
_tmpl$
 
=
 
/*#__PURE__*/
 
template
(
`<button>`
)
;

function
 
Counter
(
)
 
{

 
const
 
[
count
,
 
setCount
]
 
=
 
createSignal
(
0
)
;

 
const
 
doubled
 
=
 
(
)
 
=>
 
count
(
)
 
*
 
2
;

 
return
 
(
(
)
 
=>
 
{

 
const
 
_el$
 
=
 
_tmpl$
(
)
;

 
_el$
.
_$$click
 
=
 
(
)
 
=>
 
setCount
(
c
 
=>
 
c
 
+
 
1
)
;

 
insert
(
_el$
,
 
doubled
)
;

 
return
 
_el$
;

 
}
)
(
)
;

}

delegateEvents
(
[
"click"
]
)
;

Reads update on the next microtask (or callflush()for synchronous interop). Effects are split into a trackingcomputephase and a side-effectingapplyphase — see thedocsfor the full model.

## Key features

* Fine-grained updates to the real DOM — no virtual DOM diff.
* Declarative reactive primitives (createSignal,createMemo,createStore).
* Render-once components — your component function is plain JavaScript that runs once.
* Automatic dependency tracking — reading reactive state subscribes to it.
* Microtask-batched updates withflush()for synchronous interop.
* First-class async: any computation can return aPromise/AsyncIterable;<Loading>is the boundary.
* Optimistic UI primitives (createOptimistic,createOptimisticStore) and structuredaction(...)mutations.
* Streaming SSR and progressive hydration.
* TypeScript-first, JSX-first, web-component friendly.
* Universal: write custom renderers via@solidjs/universalto target non-DOM platforms.

## Quick start

Start from atemplate:

npx degit solidjs/templates/solid-v2/basic my-app

cd
 my-app
npm install
npm run dev

Or add Solid to an existing Vite project:

npm i solid-js @solidjs/web
npm i -D vite @solidjs/vite-plugin

// vite.config.ts

import
 
{
 
defineConfig
 
}
 
from
 
"vite"
;

import
 
solid
 
from
 
"@solidjs/vite-plugin"
;

export
 
default
 
defineConfig
(
{

 
plugins
: 
[
solid
(
)
]

}
)
;

and point TypeScript at the web JSX types:

{
 
"compilerOptions"
: {
 
"jsx"
: 
"
preserve
"
,
 
"jsxImportSource"
: 
"
@solidjs/web
"

 }
}

solid-jsowns renderer-neutral component types, while renderer packages such as@solidjs/weband@solidjs/hown their JSX namespaces andjsx-runtimetype entries.

### Coming from Solid 1.x?

Read themigration guide. Solid 1.x is maintained on the1.xbranch, installs withnpm i solid-js@v1-latest, and its docs are atv1.solidjs.com.

## For LLMs / AI assistants

The public API differs from any Solid examples that predate 2.0. Before generating Solid 2.0 code, read:

* packages/solid/skills/solid-2.0/SKILL.md— the primer: the three rules that matter most, the 1.x → 2.0 corrections, and the primitives to reach for, in under 8 KB.
* packages/solid/CHEATSHEET.md— one-page reference; the bottom enumerates patterns that changed from 1.x.
* documentation/solid-2.0/MIGRATION.md— full migration guide.
* docs.solidjs.com— the docs, with/llms.txtand/llms-full.txt.

The primer and the cheatsheet ship inside thesolid-jsnpm package (node_modules/solid-js/skills/solid-2.0/SKILL.md,node_modules/solid-js/CHEATSHEET.md; the build also emits the cheatsheet as thesolid-2.0-cheatsheetskill). The packages carry thetanstack-intentkeyword, so skill registries that scannode_modulesfind them.

## Repository

This is a PNPM workspaces monorepo. The core runtime (solid-js,@solidjs/signals,@solidjs/web,@solidjs/universal,@solidjs/diagnostics) always shares one version. The two compilers share a version when they release together, and@solidjs/h,@solidjs/htmland@solidjs/elementversion on their own.

Package

Path

Purpose

solid-js

packages/solid

Core runtime — components, flow controls, context, hydration.

@solidjs/signals

packages/signals

Reactive primitives — signals, memos, effects, stores.

@solidjs/web

packages/web

Web platform runtime — 
render
, 
hydrate
, SSR, 
Portal
, 
dynamic
.

@solidjs/h

packages/h

Hyperscript / JSX factory.

@solidjs/html

packages/html

Build-less tagged template literals.

@solidjs/universal

packages/universal

Universal runtime for custom renderers.

@solidjs/element

packages/element

Web Components wrapper.

@solidjs/compiler

packages/compiler

Native Oxc JSX compiler.

@solidjs/babel-plugin

packages/babel-plugin

Babel plugin for JSX compilation.

@solidjs/diagnostics

packages/diagnostics

Dev-only diagnostics and attribution harness for tests and agents.

Runtime DOM operations live in@solidjs/web(and@solidjs/universal/@solidjs/h/@solidjs/html). The JSX compilers and the DOM runtime live in this repo, so file their issues here, not onDOM Expressions. The API reference in one page ispackages/solid/CHEATSHEET.md, and the design notes are underdocumentation/solid-2.0/.

## Why Solid?

### Performant

Engineered for performance with years of research behind it — Solid's runtime cost is close to optimized vanilla JavaScript on theJS Framework Benchmark. Small, fully tree-shakable, fast on the server too. (Read moreabout Solid's performance.)

### Powerful

Performant state management is built in (Context, Stores, Projections). Async is a first-class capability of computations, with<Loading>/<Errored>boundaries andisPendingfor revalidation indicators. Full SSR, streaming, and progressive hydration when you're ready to move to the server.

### Pragmatic

Components are plain functions. Rendering is determined by how state is used — no rendering system to learn. Read-write segregation is encouraged but not enforced.

### Productive

Built on JSX and TypeScript, integrates with the Vite ecosystem. Bare-metal abstractions give you direct access to the DOM. Growing ecosystem ofprimitives,component libraries, and build-time utilities.

## More

* Documentation
* Tutorial
* Examples
* Playground

## Browser support

SolidJS Core supports the last 2 years of modern Firefox, Safari, Chrome, and Edge (desktop and mobile). IE and similar sunset browsers are not supported. For server environments, Node LTS, the latest Deno, and Cloudflare Worker runtimes are supported.

## Community

Come chat onDiscord. Solid's maintainers are active there, and we're always looking for contributions.

### Contributors

### Open Collective

Support us with a donation and help us continue our activities. [Contribute]

### Sponsors

Become a sponsor and get your logo on our README on GitHub with a link to your site. [Become a sponsor]