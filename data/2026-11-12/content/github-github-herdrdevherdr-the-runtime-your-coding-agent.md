---
title: 'GitHub - herdrdev/herdr: the runtime your coding agents live on · GitHub'
url: https://github.com/herdrdev/herdr
site_name: github
content_file: github-github-herdrdevherdr-the-runtime-your-coding-agent
fetched_at: '2026-11-12T06:00:12.153290'
original_url: https://github.com/herdrdev/herdr
author: herdrdev
description: the runtime your coding agents live on. Contribute to herdrdev/herdr development by creating an account on GitHub.
---

master
Branches
Tags
Go to file
Code
Open more actions menu

## Latest commit

 

## History

1,880 Commits
1,880 Commits

## Folders and files

Name
Name
Last commit message
Last commit date
.agents/
skills
.agents/
skills
 
 
.cargo
.cargo
 
 
.githooks
.githooks
 
 
.github
.github
 
 
.pi
.pi
 
 
.zed
.zed
 
 
assets
assets
 
 
crates/
ghostty-vt
crates/
ghostty-vt
 
 
distribution
distribution
 
 
docs
docs
 
 
nix
nix
 
 
packaging/
windows
packaging/
windows
 
 
scripts
scripts
 
 
skills/
herdr
skills/
herdr
 
 
src
src
 
 
tests
tests
 
 
vendor
vendor
 
 
.gitattributes
.gitattributes
 
 
.gitignore
.gitignore
 
 
AGENTS.md
AGENTS.md
 
 
CHANGELOG.md
CHANGELOG.md
 
 
CONTRIBUTING.md
CONTRIBUTING.md
 
 
Cargo.lock
Cargo.lock
 
 
Cargo.toml
Cargo.toml
 
 
LICENSE
LICENSE
 
 
README.md
README.md
 
 
README.zh-CN.md
README.zh-CN.md
 
 
SPONSORS.md
SPONSORS.md
 
 
build.rs
build.rs
 
 
clippy.toml
clippy.toml
 
 
flake.lock
flake.lock
 
 
flake.nix
flake.nix
 
 
justfile
justfile
 
 
rust-toolchain.toml
rust-toolchain.toml
 
 
View all files

## Repository files navigation

# herdr

herdr.dev·install·quick start·docs

English ·简体中文

v.0.4.0.mp4

the runtime your coding agents live on.

* detach without stopping work— herdr keeps terminals running in a background server when you close the client or lose your SSH connection. after a server or machine restart, herdr restores the saved layout and can resume supported agent sessions; the original processes do not survive.session state →
* several machines, one window— keep local work and saved ssh machines together, with a combined agent list and independent reconnects.remote machines →
* never hunt for the stuck one— every pane is marked working, blocked, or idle. when an agent stops and needs an answer, herdr says so.
* agent-native— agents drive herdr through the cli and socket api: they can spawn panes, prompt each other, and wait until another agent is genuinely blocked.agent skill →
* runs what you already run— claude code, codex, cursor, opencode, grok and the rest. herdr doesn't wrap or replace them; it owns their terminals. building an agent?add herdr support →
* keyboard and mouse, both first-class— tmux-style prefix keysandclick, drag, split. pick per moment, not per tool.
* plugins— extend panes and workflows.browse the marketplace →
* one rust binary, no electron— runs in whatever terminal you already use.

## install

curl -fsSL https://herdr.dev/install.sh 
|
 sh

orbrew install herdr·mise use -g herdr· windows:powershell -ExecutionPolicy Bypass -c "irm https://herdr.dev/install.ps1 | iex"·endpoint-protected Windows·binaries

then start it where the work lives:

herdr

run your agents, split panes, walk away.ctrl+b qdetaches,herdrreattaches.quick start →

## docs

everything lives atherdr.dev/docs:quick start·concepts·supported agents·keyboard·configuration·session state·connecting machines·remote·integrations·add herdr support to your agent·plugins·socket api

## thanks

every past sponsor and backer is listed inSPONSORS.md— thank you 🐑

enterprise / partnership:hey@herdr.dev

## agent instructions

if you are an ai agent helping with this repository, readAGENTS.mdbefore making changes and readCONTRIBUTING.mdbefore opening issues or PRs.

## development

git clone https://github.com/herdrdev/herdr

cd
 herdr
cargo build --release

just 
test
 
#
 unit tests

just check 
#
 formatting, tests, and maintenance checks

## license

Herdr is licensed under theApache License 2.0.