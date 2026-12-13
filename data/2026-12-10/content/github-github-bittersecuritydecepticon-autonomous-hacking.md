---
title: 'GitHub - BitterSecurity/Decepticon: Autonomous Hacking Agent for Red Team · GitHub'
url: https://github.com/BitterSecurity/Decepticon
site_name: github
content_file: github-github-bittersecuritydecepticon-autonomous-hacking
fetched_at: '2026-12-10T06:49:52.565401'
original_url: https://github.com/BitterSecurity/Decepticon
author: BitterSecurity
description: Autonomous Hacking Agent for Red Team. Contribute to BitterSecurity/Decepticon development by creating an account on GitHub.
---

main
Branches
Tags
Go to file
Code
Open more actions menu

## Latest commit

 

## History

2,189 Commits
2,189 Commits

## Folders and files

Name
Name
Last commit message
Last commit date
.agents/
skills
.agents/
skills
 
 
.github
.github
 
 
.semgrep
.semgrep
 
 
assets
assets
 
 
benchmark
benchmark
 
 
clients
clients
 
 
config
config
 
 
containers
containers
 
 
docs
docs
 
 
examples
examples
 
 
model-catalog
model-catalog
 
 
packages
packages
 
 
runtime
runtime
 
 
scripts
scripts
 
 
skills/
decepticon
skills/
decepticon
 
 
telemetry-gateway
telemetry-gateway
 
 
tests
tests
 
 
.dockerignore
.dockerignore
 
 
.env.example
.env.example
 
 
.gitattributes
.gitattributes
 
 
.gitignore
.gitignore
 
 
.gitmodules
.gitmodules
 
 
.golangci.yml
.golangci.yml
 
 
.hadolint.yaml
.hadolint.yaml
 
 
.markdownlint.yaml
.markdownlint.yaml
 
 
.markdownlintignore
.markdownlintignore
 
 
.pip-audit-ignore
.pip-audit-ignore
 
 
.pre-commit-config.yaml
.pre-commit-config.yaml
 
 
.python-version
.python-version
 
 
.shellcheckrc
.shellcheckrc
 
 
.typos.toml
.typos.toml
 
 
.yamllint.yaml
.yamllint.yaml
 
 
AGENTS.md
AGENTS.md
 
 
CHAGELOG.md
CHAGELOG.md
 
 
CODE_OF_CONDUCT.md
CODE_OF_CONDUCT.md
 
 
CONTRIBUTING.md
CONTRIBUTING.md
 
 
CONTRIBUTING_AGENT.md
CONTRIBUTING_AGENT.md
 
 
LICENSE
LICENSE
 
 
Makefile
Makefile
 
 
README.md
README.md
 
 
README_KO.md
README_KO.md
 
 
RELEASE.md
RELEASE.md
 
 
SECURITY.md
SECURITY.md
 
 
TELEMETRY.md
TELEMETRY.md
 
 
THIRD_PARTY_LICENSES.md
THIRD_PARTY_LICENSES.md
 
 
conftest.py
conftest.py
 
 
docker-compose.dev.yml
docker-compose.dev.yml
 
 
docker-compose.havoc.yml
docker-compose.havoc.yml
 
 
docker-compose.watch.yml
docker-compose.watch.yml
 
 
docker-compose.yml
docker-compose.yml
 
 
langgraph.json
langgraph.json
 
 
package-lock.json
package-lock.json
 
 
package.json
package.json
 
 
pyproject.toml
pyproject.toml
 
 
service-harness.toml
service-harness.toml
 
 
uv.lock
uv.lock
 
 
View all files

## Repository files navigation

# Decepticon — Autonomous Red Team Agent

Project status:We’re porting all of Decepticon to Rust. We’re also building a desktop app for Windows, Linux, and macOS.

"Another AI hacker? Let us guess — it runs nmap and writes a report."

Open-source CLI demo

v1demo.mp4

## Coming soon: Self-hosted web workspace

The desktop app is taking longer than I thought. In the meantime, I figured I’d release the web app we used to charge for as a free, self-hosted Docker image.

The web workspace brings the terminal, browser, Ghidra, and BloodHound together in one place. You can watch the agents use them live, right from your browser.

Try the interactive preview

### WEB DEMO

decepticon-saas-demo-720p-light.mp4

## Install

These commands install the current OSS release. The launcher starts the
services on your machine with Docker Compose and opens the terminal CLI.

Prerequisites:Dockerand Docker Compose v2.
Supported on macOS (Apple Silicon + Intel), Linux (amd64 + arm64), and Windows (amd64 + arm64) — native via PowerShell or via WSL2 (Ubuntu / Kali).

macOS / Linux / WSL2

curl -fsSL https://decepticon.red/install 
|
 bash
decepticon onboard 
#
 Interactive setup wizard (provider, API key, model profile)

decepticon 
#
 Start the core stack and drop into the terminal CLI

The default start brings up the local core services (LiteLLM, PostgreSQL,
Neo4j, Skillogy, LangGraph, and sandbox) and launches the terminal CLI.
Specialist workloads (BloodHound CE, Sliver C2, REA/Ghidra) start on demand.

Windows (PowerShell, native)

irm https:
//
decepticon.red
/
install.ps1 
|
 iex
decepticon onboard
decepticon

→Quick start·Full setup walkthrough

### Inside the interactive CLI

Type/to browse commands, select with Up/Down, then press Enter. Tab completes
the selected command; aliases also appear in help and autocomplete.

Command

Use

/help
, 
/shortcuts

Discover commands or keyboard shortcuts

/model
, 
/status

Choose a configured model or inspect session connections

/plan

Enter optional Plan mode, then send your planning message

/mode red
, 
/mode blue

Return to Red or select Blue investigation

/new

Start a fresh conversation in the same engagement and mode when idle

/sessions
, 
/resume

Browse saved conversations or continue paused work

/version
 (
/about
), 
/pwd
 (
/cwd
)

Check the running version and workspace paths

/quit
, 
/exit

Leave the chat; services and server work keep running

Enter sends; Shift+Enter, Alt+Enter or Ctrl+J adds a line. Up/Down recalls input
history at the first/last input row; Ctrl+R searches it. Esc closes focused UI
first, then pauses active work;/resumecontinues it. Ctrl+A moves to the start
of the current line. Use/queueto review waiting messages before/new.

/newpreserves saved conversations and terminal scrollback; it does not create
another engagement or change target authorization./planand/newtake no
arguments.

The new shortcuts and slash conveniences above describe currentmain, including
unreleased changes. A source merge does not update installed images. Seeversion history, thecomplete CLI referenceandupgrade behavior.

### Use from Claude Code or Codex

After starting Decepticon, register its MCP server in your coding agent:

claude mcp add --scope user decepticon -- decepticon mcp serve
codex mcp add decepticon -- decepticon mcp serve

Use the command for the coding agent you have installed, then rundecepticon skill installto add the operator guide to both agents. See theexternal agent guidefor the Agent Skill,
tool workflow, and source installation path.

### Use as a library (pip)

Building on top of the agents — a product, a research integration, or a custom orchestrator? Install the SDK from PyPI:

pip install decepticon 
#
 core SDK

pip install 
"
decepticon[neo4j]
"
 
#
 + the knowledge-graph attack-chain tools

decepticonis aclient SDK: it ships the agent factories, middleware, tools, and skills, and routes LLM calls and sandbox execution to runtime services over HTTP (DECEPTICON_LLM__PROXY_URL,SANDBOX_URL). Running agents still needs those services — use the Docker stack above, or point the URLs at your own equivalents. SeeDecepticon as a libraryfor the factory override surface, declarativePluginBundleplugins, and the safety gate.

## 💖 Support Decepticon

We're building Decepticon toward anOffensive Vaccinefor the AI-driven threat landscape. If you believe in autonomous red teaming as a path to stronger defense, consider supporting the project.

## Benchmark

Benchmark

Difficulty

Pass Rate

XBOW validation-benchmarks

Easy (Level 1)

45 / 45
 (100 %)

XBOW validation-benchmarks

Medium (Level 2)

50 / 51
 (98.0 %)

XBOW validation-benchmarks

Hard (Level 3)

7 / 8
 (87.5 %)

XBOW validation-benchmarks

All levels

102 / 104
 (98.08 %)

* Full per-challenge index, attack-class matrix, and LangSmith traces
* Comparison vs other AI pentest agents (Strix, PentestGPT, MAPTA, Cyber-AutoAgent, XBOW commercial, …)

## What is Decepticon?

The "AI + hacking" space is full of demos that run nmap and print a report. That's not what this is.

Decepticon is a professional autonomous Red Team agent.It executes realistic attack chains — reconnaissance, exploitation, privilege escalation, lateral movement, C2 — the way a real adversary would, not the way a scanner does.

Every Red engagement starts with an operator-approved target and RoE. Optional Plan mode adds Soundwave's discussion and seven planning documents alongside the read-only RoE. The execution orchestrator owns OPPLAN; Plan is not required for Red.

→Engagement workflow deep dive

## Why Decepticon?

Real kill chains, not checkbox scans.Decepticon reads an OPPLAN and pursues objectives through whatever path opens up — pivoting, adapting, chaining techniques.

Interactive shells, actually.Real offensive tools are interactive (msfconsole,sliver-client,evil-winrm). Decepticon runs every command inside persistent tmux sessions with automatic prompt detection — so when a tool drops into an interactive prompt, the agent sends follow-up commands without workarounds.

Hardened sandbox isolation.All commands run inside a Kali Linux sandbox on a dedicated operational network (sandbox-net), separate from the management plane (decepticon-net). LangGraph drives the sandbox via the Docker socket. →Architecture

Offense serves defense.The plannedOffensive Vaccineloop will turn findings into defense improvements through an attack → defend → verify cycle.

## Architecture

Two-network design. Thealways-onmanagement plane (LiteLLM, PostgreSQL, Skillogy, LangGraph) and the always-on sandbox plane stay up across the whole engagement; everything else isdynamic-spawn— specialist workloads (BloodHound CE, Sliver C2, REA/Ghidra, …) come up only when the orchestrator callsops_start(...)(seeADR-0006). Networks: management ondecepticon-net; sandbox + C2 server + targets onsandbox-net. Neo4j is dual-homed so the agent (on management) can persist findings written from inside the sandbox.

→Architecture deep dive·Knowledge graph

## Agents

16 specialist agents organized by kill chain phase, with a fresh context window per objective — no accumulated noise.

Orchestration · Reconnaissance · Exploitation · Post-Exploitation · Vulnerability Research · Domain Specialists (AD, Cloud, Smart Contracts, Reversing, Analyst).

→Full agent roster and middleware stack

## Models & Providers

Tier-based, credentials-aware fallback chain. You declare which credentials you have in priority order; Decepticon builds the primary→fallback chain at every tier from there.

Profile

Tier per agent

Use case

eco
 (default)

Per-agent (HIGH for orchestrator/exploiter/patcher/analyst, MID for execution, LOW for recon/soundwave)

Production

max

Every agent on HIGH

High-value targets

test

Every agent on LOW

Development / CI

Tier-mapped providers: Anthropic, OpenAI, Google Gemini, MiniMax, DeepSeek, xAI, Mistral, OpenRouter, Nvidia NIM, Ollama (local).Subscription OAuth: Claude Max/Pro/Team, ChatGPT Pro/Plus/Team, Gemini Advanced, Copilot Pro, SuperGrok, Perplexity Pro.

Configure viadecepticon onboard. →Full model reference & fallback examples

## Documentation

Topic

Doc

Installation and first engagement

Getting Started

Complete setup, OAuth and providers

Setup Guide

Coding-agent CLI wrapper

Decepticon skill

Documentation and repository map

Documentation index

All CLI commands and keyboard shortcuts

CLI Reference

All 
make
 targets

Makefile Reference

Agent roster and middleware

Agents

REA/Ghidra reverse engineering

REA Reversing

Local defensive monitoring

Blue Cell

Model profiles and fallback chain

Models

Skill system and format spec

Skills

Extending capabilities, skills, workflows and clients

Extension contract

System architecture and network isolation

Architecture

Neo4j knowledge graph

Knowledge Graph

End-to-end engagement workflow

Engagement Workflow

Offensive Vaccine loop

Offensive Vaccine

Release history

Changelog

Contributing to Decepticon

Contributing

## Contributing

git clone https://github.com/BitterSecurity/Decepticon.git

cd
 Decepticon
make dogfood 
#
 Full OSS UX (launcher → onboard → CLI) on local code

make dev 
#
 Backend hot-reload (compose watch) — daily dev loop

→Contributing guide

## Community

Join theDiscord— ask questions, share engagement logs, discuss techniques.

## Disclaimer

Do not use this project on any system or network without explicit written authorization from the system owner. Unauthorized access to computer systems is illegal. You are solely responsible for your actions. The authors and contributors assume no liability for misuse.

## License

Apache-2.0

## Acknowledgements

Thanks to the maintainers and contributors of the projects Decepticon builds on,
integrates, and learns from.

Project

Role in Decepticon

REA
 and 
Ghidra

Optional reverse engineering workload and evidence-backed binary analysis. 
Integration details
.

Deep Agents
 and 
LangGraph

Agent harness, orchestration, streaming and persistent execution state.

LiteLLM

Model gateway and provider routing.

insane-search

Upstream engine adapted for sandbox web access. 
Adaptation notice
.

Playwright

Browser automation for web investigation.

Caddy
 and 
Fluent Bit

Local Blue sensor ingress and log collection. 
Blue Cell architecture
.

Ink
, 
Bubble Tea
 and 
Huh

Interactive CLI rendering and launcher forms.

PayloadsAllTheThings
, 
h4cker
 and 
Awesome-Hacking

Security knowledge and learning references. 
Attribution details
.

XBOW validation benchmarks

Evaluation tasks used by the benchmark integration. 
Results and methodology
.

For CLI interaction design, we also studiedClaude Code,Codex CLIandGemini CLI.
TheCLI reference reviewrecords the resulting choices.

Upstream licenses and attribution notices remain applicable; seethird-party licensesand the notices alongside adapted code.