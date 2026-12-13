---
title: 'GitHub - Tencent/LoopForge: Self-hosted workflows for coding-agent delivery. Orchestrate CodeBuddy, Codex and Claude Code with scripts and human approval gates. Includes Local workflows for coding assistants. · GitHub'
url: https://github.com/Tencent/LoopForge
site_name: github
content_file: github-github-tencentloopforge-self-hosted-workflows-for
fetched_at: '2026-11-15T22:28:05.193679'
original_url: https://github.com/Tencent/LoopForge
author: Tencent
description: Self-hosted workflows for coding-agent delivery. Orchestrate CodeBuddy, Codex and Claude Code with scripts and human approval gates. Includes Local workflows for coding assistants. - Tencent/LoopForge
---

main
Branches
Tags
Go to file
Code
Open more actions menu

## Latest commit

 

## History

324 Commits
324 Commits

## Folders and files

Name
Name
Last commit message
Last commit date
.github
.github
 
 
chatbot
chatbot
 
 
cmd
cmd
 
 
deploy
deploy
 
 
docs
docs
 
 
e2e
e2e
 
 
internal
internal
 
 
local
local
 
 
migrations
migrations
 
 
scripts
scripts
 
 
skills/
report-workflow-usage
skills/
report-workflow-usage
 
 
third_party/
go
third_party/
go
 
 
web
web
 
 
webtest
webtest
 
 
.dockerignore
.dockerignore
 
 
.env.example
.env.example
 
 
.gitattributes
.gitattributes
 
 
.gitignore
.gitignore
 
 
.gitleaks.toml
.gitleaks.toml
 
 
AGENTS.md
AGENTS.md
 
 
CHANGELOG.md
CHANGELOG.md
 
 
CODE_OF_CONDUCT.md
CODE_OF_CONDUCT.md
 
 
CONTRIBUTING.md
CONTRIBUTING.md
 
 
CONTRIBUTING.zh-CN.md
CONTRIBUTING.zh-CN.md
 
 
Dockerfile
Dockerfile
 
 
LICENSE
LICENSE
 
 
Makefile
Makefile
 
 
README.md
README.md
 
 
README.zh-CN.md
README.zh-CN.md
 
 
SECURITY.md
SECURITY.md
 
 
SECURITY.zh-CN.md
SECURITY.zh-CN.md
 
 
THIRD_PARTY_NOTICES.md
THIRD_PARTY_NOTICES.md
 
 
compose.dev.yaml
compose.dev.yaml
 
 
compose.yaml
compose.yaml
 
 
design.md
design.md
 
 
go.mod
go.mod
 
 
go.sum
go.sum
 
 
start.sh
start.sh
 
 
View all files

## Repository files navigation

English·简体中文

Two ways to work·Quick start·SOPs·Features·Local·FAQ·Docs

loopforge-promo-v11-en.mp4

80-second product tour (1080p, with sound).

LoopForgeis a self-hosted workspace where your team ships software with coding agents. Describe what you need toMain Botin chat: it opens a Docker sandbox, checks out your repositories, delegates to project roles, and opens the PR. When a way of working proves itself, save it as anSOP(a standard workflow of agents, scripts and human gates) so the next requirement is delivered the same way, with review and approval built in.

Coding-agent CLIs do the work: CodeBuddy, Codex, Claude Code, OpenCode, Cursor CLI, Antigravity, Kimi Code, Pi, DeepSeek Harness and ZCode. LoopForge adds the roles, sandboxes, checkpoints and history around them, all on your own infrastructure under the MIT license.

## Two ways to work

Chat with Main Bot

Run an SOP

Best for

Exploring, quick fixes, iterating with the agent

Repeatable delivery with fixed stages and sign-off

How it runs

Main Bot opens a 
conversation workspace
 (a Docker sandbox with your repos) on demand and calls project roles as subagents

The engine runs Agent, Script, Human-gate and sub-SOP nodes in order, in their own sandbox

You stay in control by

Queuing or steering messages mid-reply, and pausing, resuming or taking over a running SOP from chat

Approving at human gates, sending work back to a chosen step, retrying or rerunning from any node

Delivers

A PR/MR, or a direct merge into a shared branch (
mode=direct
)

Documents, code or a PR, plus per-node artifacts and logs

Both paths track the samerequirements, so every change, whether made in chat or by an SOP, links back to what was asked for and counts toward delivery and cost reports.

The chat home. Type a request,@a role, skill, requirement, SOP or repository, and pick the executor, model and permission mode per conversation.

## Why LoopForge

Ask a coding agent to "fix this bug" and the result depends on that run. It might skip the plan, forget the tests, review its own code, or stop halfway without anyone noticing. That's fine for a demo, but it isn't how a team ships.

* Repeatable.Same SOP, same stages, same checks for every requirement. Start from built-in backend, frontend, bug-fix and product SOPs.
* Separated roles.Planning, implementation, review and testing each get their own prompt, executor, model, rules, Skills and MCP tools. A role works as an SOP node or as a subagent in chat.
* Human in the loop.Approval gates where they matter. Read the report, approve, or send the work back to a chosen step.
* Observable and resumable.Node status, tool traces, logs and artifacts in one place. Pause, retry a failed step, or rerun from any node.
* Your stack, your servers.Ten coding-agent CLIs as executors, from CodeBuddy, Codex and Claude Code to OpenCode, Cursor CLI and more. GitHub, Skills and MCP as tools. Docker sandboxes or your own machine as the runtime.

## Quick start

InstallGitand clone the repository first. The installer checks Docker, Compose, Python 3 and curl and offers to install missing components. Python/curl installation supports apt, dnf and yum on Linux; the Compose plugin supports x86_64/arm64 and verifies the official release SHA-256. macOS needs a working Python 3 and Docker Desktop; Homebrew can install missing components. Ordinary Linux users are supported through Docker group access or sudo. SetLOOPFORGE_YES=1to accept installation prompts. Package and image downloads require internet access.

git clone https://github.com/Tencent/LoopForge.git

cd
 LoopForge
./start.sh

./start.shpulls the GHCR release image pinned incompose.yamlwithout building locally (bash scripts/install.shdoes the same). It creates the MySQL and platform services, generates configuration and session secrets, and installs the built-in sandboxes, starter SOPs and welcome project. Host Go and Node.js installations are not required. Configure model API keys and GitHub authorization after startup. Use./start.sh logs,stop,restartorpullto manage it, and./start.sh devto build the checkout from source.

If downloads fromghcr.iostall, setMIRRORto a registry host that can stand in forghcr.io../start.shpulls from that host and tags the image back to the name pinned incompose.yaml. SettingMIRRORtrusts that host, because the download is tagged with the official name. The GitHub Release records the digest;docker image inspect --format '{{index .RepoDigests 0}}' ghcr.io/tencent/loopforge:<pin>should show the same digest after@. WithoutMIRROR,./start.shstill pullsghcr.iodirectly, andcompose.yamlstays unchanged. Upgrade with the same variable and./start.sh pull.ghcr.nju.edu.cnis one such host. A Dockerregistry-mirrorsentry such ashttps://docker.nju.edu.cnonly accelerates Docker Hub and is not a value forMIRROR.

MIRROR=ghcr.nju.edu.cn ./start.sh

Open the address printed by the installer and create your account; the first one becomes the administrator. The service listens on0.0.0.0:8090by default. On a cloud host, the installer reads the public IP from the provider's metadata service and prints it; allow the port in your security group, or put an HTTPS reverse proxy in front. Restrict access to your own IP until the administrator account exists. The home page's quick-access guide walks you through adding a model key, connecting a repository and choosing an SOP.

For GitLab, Gitea, Gogs and other Git hosts,set up Git SSHto check out and push branches with a personal key. PR/MR and Issue automation requires a hosting API token or a separately configured MCP.

### Try it without an API key

New accounts join theLoopForge demo project, which includes an SOP made only of a script and a human gate:

1. Switch to the demo project, openTemplates, and openPlatform check · script & approval.
2. ClickRun SOP. A real script writes a report, then the run waits for you at the approval step.
3. Approve it fromNeeds reviewor the run page, and watch the run continue to its final artifact.

### What you need for real work

I want to…

You need

Run the script + approval demo

Nothing

Chat with Main Bot, generate a document or a new project

An API key for the selected executor

Change an existing repository (in chat or via an SOP) and open a PR

Model credentials and a GitHub repository (connect GitHub in personal settings)

More setup details
: executors, GitHub, sandboxes, access model

* Executors.Pick one of ten CLIs beside the home composer, then a model. Every SOP role can choose its executor independently (built-in roles default to CodeBuddy). Requirement clarification, AI notification summaries, Bot replies and run evals currently use CodeBuddy, so their model pickers list CodeBuddy models only and the server refuses a model of another CLI instead of switching it to CodeBuddy; scheduled assistant tasks run on the CLI the task selects.ExecutorCredentialsInstallationCodeBuddyPersonal key, or a shared key an administrator configures for chat and SOP runsIn the Docker imageCodexPersonal key; a connected execution machine can use its local loginIn the Docker imageClaude CodePersonal key; a connected execution machine can use its local loginInstalled from npm on first use, then cachedOpenCode · Kimi Code · PiPersonal key onlyInstalled from npm on first use, then cachedDeepSeek HarnessPersonal key onlyIn the Docker imageCursor CLI · AntigravityPersonal key onlyProvider installer on first chat use; not installed into SOP sandboxesZCodePersonal key onlyNot bundled; install it on the service or execution machine PATHThe seven agent CLIs after Claude Code keep their model and MCP configuration in a private home directory per run, so they always use the responsible user's own key and Base URL from personal settings, even on a connected execution machine. When rolling them out to a team, each member configures their own credentials. First-use installs need npm or provider access;native deploymentsneed the CLI for the executor you choose.
* GitHub is optional.All built-in generic SOPs run without a repository: product SOPs deliver documents, and new frontend/backend projects deliver source files in the task workspace. Bug fixes still need source code and reproduction details. Connect a repository when you work on existing code or want PRs.
* Delivering to a repository.ChooseConnect GitHubin personal settings, approve the device code on GitHub and pick your repository (the LoopForge OAuth App is built in; no PAT required, manual PAT entry still works). Set executor credentials (or bind a local execution machine), then either run a project SOP or ask Main Bot to change the code and submit a PR/MR.
* Sandboxes.In the default Compose installation, SOP runs and conversation workspaces both use Docker sandbox containers started through the host Docker socket. Default sandboxes reuse the installed runtime image, so nothing extra is built after installation; custom Dockerfiles still build their own images. Docker socket access grants control of the host daemon, so this setup is for trusted teams, not untrusted multi-tenant isolation. Seedeployment boundaries. Re-running the installer keeps your data.
* Accounts and access.New installations listen on all interfaces (existing bind settings are kept) and are designed for a trusted team: signed-in users can read project data across the instance, and teammates can sign up from the login page (AGENTFLOW_ALLOW_SIGNUP=falsein.envturns that off). Read theaccount and access modelbefore exposing it beyond your team.
* Remote access, HTTPS, separate workers.SeeDeployment.
* Hacking on LoopForge itself?bash scripts/dev.shruns it natively (Go 1.26.11+).

## How SOPs work

AnSOPis the workflow a delivery follows. Agents, scripts and people take part in the same run:

The SOP designer with the built-in bug-fix SOP. Each step picks a role; failed checks can send the work back to an earlier step.

Node

What it does

Agent

A role (prompt, executor, model, rules, Skills and MCP tools) that designs, implements, reviews or tests.

Script

A deterministic shell step: build, test, lint, generate a report. No AI where AI is not needed.

Human gate

Pauses the run until someone checks the artifacts and approves, or sends the work back to a step.

Sub-SOP

Runs another SOP as a sub-workflow.

Preview build

Builds a static site and archives it for review.

Each node declares its artifacts and dependencies, and the engine starts each step once its dependencies complete. Start from a built-in SOP, adapt its roles, rules and environment to your project, and publish versions as it evolves.

A run waiting at a human gate: approve and continue, add context and rerun the step, or send the work back upstream.

A delivery we actually ran:four CodeBuddy roles planned a Python fix, implemented it, reviewed it independently and summarized the delivery. Three real tests passed; the run waited for human approval, then verified the accepted code had not changed. Thereusable acceptance casechecks the files and results. See thevalidation recordfor scope and known gaps.

## Features

Area

What you get

Chat workbench

Main Bot with per-conversation executor, model and permission mode. 
@
 references for roles, skills, requirements, SOPs and repositories. Messages queue while a reply runs; 
Steer
 interrupts and sends now. Generated files open in a side panel with preview, source and download.

Conversation workspaces

On-demand Docker sandboxes with the project's repositories checked out, project roles as native subagents, and direct control of a running SOP workspace: pause, resume or take over.

SOP designer

Visual canvas with Agent, Script, Human gate, Sub-SOP and Preview nodes, rework-on-failure edges, validation, version history and publishing. Built-in backend, frontend, bug-fix and product SOPs.

Roles

Reusable definitions: prompt, executor, model, rules, Skills, MCP tools, artifacts and gates, shared across SOP nodes and chat subagents.

Requirement → delivery

Requirements tracked end to end, whether shipped by an SOP or straight from chat, with PR/MR status tracking, merge detection and direct-branch merges.

Runs & approvals

Live node status, tool traces, worker logs, per-node artifact snapshots and workspace previews. A single 
Needs review
 inbox for every gate waiting on you.

AI scheduled tasks

Recurring agent tasks with full workspace, SOP and MCP access; a shared market of versioned, parameterized task templates; automatic SOP dispatch for new requirements.

Insights & cost

Engineering metrics, business-domain reports with static HTML/SVG export, and token/cost accounting for SOPs and conversations at public list prices.

Execution environments

Platform workers, Docker sandboxes, or a connected local execution machine using your own tools and repositories.

Team-ready

Password accounts, projects and members, light/dark/system themes, an OpenAPI-described HTTP and MCP API. Management pages are in English and Chinese; the chat workbench is Chinese for now.

Built-in SOPs are read-only blueprints; copy one into your project to run and edit it.

## LoopForge Local

Don't want to run a server?LoopForge Localbrings the built-in delivery workflows straight into the coding assistant you already use:

#
 Run inside your target project, e.g. for Claude Code

npx -y loopforge-cli@latest install claude

Then run/start-devflow "<your request>"in Claude Code.

Host

Supported

Claude Code · CodeBuddy · Codex · Cursor

Classic (default) and Portable editions

Pi

Portable edition

DeepSeek Harness

Portable edition

Hermes Agent

Portable edition

See thelocal guidefor each host's entry point andeditionsfor the differences. Source lives inlocal/. Local runs the built-in workflows today; exporting a platform SOP for standalone local execution is planned.

Platform

Local

Best for

Teams sharing chat workspaces, SOPs, approvals and history

One developer inside an IDE or CLI

Needs

Docker + Python 3

Node.js 20+, Python 3.8+ and a coding assistant

Workflows

Chat with Main Bot + custom SOPs on a visual canvas

Built-in Classic / Portable workflows

Evidence

Shared run details, approvals and metrics in the web workspace

Artifacts under 
artifacts/{task_slug}/
 + optional local dashboard

## FAQ

Do I need an API key to try it?No. The demo SOP uses only a script and a human gate. Chat and agent steps need a key for the executor you pick. Model usage is not included; you bring your own credentials.

Do I need GitHub?No. Chat, documents and new projects run in the task workspace. Connect GitHub when you want to change an existing repository or open PRs.

Should I use chat or an SOP?Use chat to explore and iterate; Main Bot can still open a PR. Once you find a way of working you want every requirement to follow, with fixed reviewers, tests and sign-off, put it in an SOP. Main Bot can start, pause and take over SOP runs, so the two paths work together.

How is this different from Dify, n8n or Flowise?Those are general-purpose AI and automation workflow builders. LoopForge is built forsoftware delivery with coding agents: implementer and reviewer roles, Docker sandboxes with real repositories, GitHub delivery, human acceptance gates and run evidence.

How is this different from using Claude Code, Codex, CodeBuddy or another coding CLI directly?LoopForge doesn't replace them; it orchestrates them. Each agent step and each chat turn runs one of those CLIs. LoopForge adds what surrounds it: who does what, in which sandbox, in which order, with which checks, and who signs off.

Is it safe to expose on the internet?New installations listen on all interfaces and target a trusted team. Read theaccount and access modeland set up HTTPS before opening it up. Report vulnerabilities privately via thesecurity policy.

## Documentation

I want to…

Start here

Deploy, manage accounts, connect execution machines

Deployment

Understand chat workspaces, scheduled AI tasks and token pricing

Conversation workspaces
 · 
AI scheduled tasks
 · 
Token pricing

Install local workflows or choose an edition

LoopForge Local
 · 
Editions

Extend the platform or use the HTTP / MCP API

Architecture
 · 
API reference
 · 
Shared schedules API

Contribute to the UI

Frontend design conventions
 (Chinese)

Check functional coverage and release readiness

Validation record
 · 
Acceptance matrix
 · 
Release review

Understand source provenance and maintenance

Public scope
 · 
Upstream synchronization

## Community

Scan the QR code to join the LoopForge community group.

## Contributing

Issues and PRs are welcome: share a use case, report a bug, or improve workflows, integrations and the platform experience. Start with thecontributing guide. Security issues go through thesecurity policy.

If LoopForge is useful to you, a star helps others find it.

## License

MIT. Third-party components keep their own licenses and notices; seeTHIRD_PARTY_NOTICES.md.