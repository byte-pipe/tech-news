---
title: 'GitHub - ag-ui-protocol/ag-ui: AG-UI: the Agent-User Interaction Protocol. Bring Agents into Frontend Applications. · GitHub'
url: https://github.com/ag-ui-protocol/ag-ui
site_name: github
content_file: github-github-ag-ui-protocolag-ui-ag-ui-the-agent-user-in
fetched_at: '2026-11-15T22:28:03.723456'
original_url: https://github.com/ag-ui-protocol/ag-ui
author: ag-ui-protocol
description: 'AG-UI: the Agent-User Interaction Protocol. Bring Agents into Frontend Applications. - ag-ui-protocol/ag-ui'
---

main
Branches
Tags
Go to file
Code
Open more actions menu

## Latest commit

 

## History

5,467 Commits
5,467 Commits

## Folders and files

Name
Name
Last commit message
Last commit date
.claude-plugin
.claude-plugin
 
 
.claude
.claude
 
 
.github
.github
 
 
apps
apps
 
 
docs
docs
 
 
integrations
integrations
 
 
middlewares
middlewares
 
 
patches
patches
 
 
scripts
scripts
 
 
sdks
sdks
 
 
skills/
ag-ui-a2ui-integration
skills/
ag-ui-a2ui-integration
 
 
spec
spec
 
 
.gitattributes
.gitattributes
 
 
.gitignore
.gitignore
 
 
.mcp.json
.mcp.json
 
 
.node-version
.node-version
 
 
.npmrc
.npmrc
 
 
.pnpmfile.cjs
.pnpmfile.cjs
 
 
AGENTS.md
AGENTS.md
 
 
CLAUDE.md
CLAUDE.md
 
 
CONTRIBUTING.md
CONTRIBUTING.md
 
 
DEPRECATIONS.md
DEPRECATIONS.md
 
 
LICENSE
LICENSE
 
 
README.md
README.md
 
 
SECURITY.md
SECURITY.md
 
 
eslint.config.base.mjs
eslint.config.base.mjs
 
 
jitpack.yml
jitpack.yml
 
 
lefthook.yml
lefthook.yml
 
 
nx.json
nx.json
 
 
package.json
package.json
 
 
pnpm-lock.yaml
pnpm-lock.yaml
 
 
pnpm-workspace.yaml
pnpm-workspace.yaml
 
 
render.yaml
render.yaml
 
 
renovate.json
renovate.json
 
 
View all files

## Repository files navigation

# AG-UI: The Agent-User Interaction Protocol

AG-UI is an open, lightweight, event-based protocol that standardizes how AI agents connect to user-facing applications.
Built for simplicity and flexibility, it enables seamless integration between AI agents, real time user context, and user interfaces.

Join our Discord →Read the Docs →Go to the AG-UI Dojo →Follow us →

## 🚀 Getting Started

Create a new AG-UI application in seconds:

npx create-ag-ui-app my-agent-app

### Useful Links:

* The AG-UI Dojo
* Build AG-UI-powered applications(Quickstart)
* Build new AG-UI framework integrations (Quickstart)
* Book a call to discuss an AG-UI integration with a new framework
* Join the Discord Community

## What is AG-UI?

AG-UI is an open, lightweight, event-based protocol for agent-human interaction, designed for simplicity & flexibility:

* During agent executions, agent backendsemit eventscompatiblewith one of AG-UI's ~16 standard event types
* Agent backends canaccept one of a few simple AG-UI compatible inputsas arguments

AG-UI includes a flexible middleware layerthat ensures compatibility across diverse environments:

* Works withany event transport(SSE, WebSockets, webhooks, etc.)
* Allows forloose event format matching, enabling broad agent and app interoperability

It also ships with areference HTTP implementationanddefault connectorto help teams get started fast.

Learn more about the specs →

## Why AG-UI?

AG-UI was developed based on real-world requirements and practical experience building in-app agent interactions.

## Where does AGUI fit in the agentic protocol stack?

AG-UI is complementary to the other 2 top agentic protocols

* MCP gives agents tools
* A2A allows agents to communicate with other agents
* AG-UI brings agents into user-facing applications

## 🚀 Features

* 💬 Real-time agentic chat with streaming
* 🔄 Bi-directional state synchronization
* 🧩 Generative UI and structured messages
* 🧠 Real-time context enrichment
* 🛠️ Frontend tool integration
* 🧑‍💻 Human-in-the-loop collaboration

## 🛠 Supported Integrations

AG-UI was born from CopilotKit's initialpartnershipwith LangChain and CrewAI - and brings the incredibly popular agent-user-interactivity infrastructure to the wider agentic ecosystem.

1st party= the platforms that have AG‑UI built in and provide documentation for guidance.

## Frameworks

Framework

Status

AG-UI Resources

Built-in Agent

✅ Supported

➡️ 
Docs

### 🤝 Partnerships

Framework

Status

AG-UI Resources

LangChain

✅ Supported

➡️ 
Docs
 🎮 
Demos

CrewAI

✅ Supported

➡️ 
Docs
 🎮 
Demos

### 🧩 1st Party

Framework

Status

AG-UI Resources

Microsoft Agent Framework

✅ Supported

➡️ 
Docs
 🎮 
Demos

Google ADK

✅ Supported

➡️ 
Docs
 🎮 
Demos

Google Antigravity

✅ Supported

➡️ 
Docs
 🎮 
Demos

AWS Strands Agents

✅ Supported

➡️ 
Docs
 🎮 
Demos

Mastra

✅ Supported

➡️ 
Docs
 🎮 
Demos

Pydantic AI

✅ Supported

➡️ 
Docs
 🎮 
Demos

Agno

✅ Supported

➡️ 
Docs
 🎮 
Demos

LlamaIndex

✅ Supported

➡️ 
Docs
 🎮 
Demos

AG2

✅ Supported

➡️ 
Docs
 🎮 
Demos

AWS Bedrock Agents

🛠️ In Progress

–

### 🌐 Community

Framework

Status

AG-UI Resources

Claude Agent SDK

✅ Supported

🎮 
Demos

Claude Managed Agents SDK

✅ Supported

🎮 
Demos

Langroid

✅ Supported

🎮 
Demos

Omnara

✅ Supported

➡️ 
Docs
 🎮 
Demos

OpenAI Agents SDK

🛠️ In Progress

–

Cloudflare Agents

✅ Supported

➡️ 
Integration

## Agent Interaction Protocols

Protocols

Status

AG-UI Resources

Integrations

A2A

✅ Supported

➡️ 
Docs

Partnership

## Infrastructure / Deployment

Platform

Status

AG-UI Resources

Integrations

Amazon Bedrock AgentCore

✅ Supported

➡️ 
Docs

1st Party

## Specification (standard)

Framework

Status

AG-UI Resources

Oracle Agent Spec

✅ Supported

➡️ 
Docs
 🎮 
Demos

## Generative UI

Framework

Status

AG-UI Resources

MCP Apps

✅ Supported

➡️ 
Docs
 🎮 
Demos

## SDKs

SDK

Status

AG-UI Resources

Integrations

Kotlin

✅ Supported

➡️ 
Getting Started

Community

Golang

✅ Supported

➡️ 
Getting Started

Community

Dart

✅ Supported

➡️ 
Getting Started

Community

Java

✅ Supported

➡️ 
Getting Started

Community

Rust

✅ Supported

➡️ 
Getting Started

Community

Ruby

✅ Supported

➡️ 
Getting Started

Community

C++

✅ Supported

➡️ 
GitHub Source

Community

.NET

✅ Supported

➡️ 
Getting Started

Community

Nim

🛠️ In Progress

➡️ 
PR

Community

Flowise

🛠️ In Progress

➡️ 
GitHub Source

Community

Langflow

🛠️ In Progress

➡️ 
GitHub Source

Community

## Clients

Client

Status

AG-UI Resources

Integrations

CopilotKit

✅ Supported

➡️ 
Getting Started

1st Party

Terminal + Agent

✅ Supported

➡️ 
Getting Started

Community

Chat platforms (Slack, Microsoft Teams)

✅ Supported

➡️ 
Channels SDK
 🎮 
OpenTag example

1st Party

React Native

✅ Supported

➡️ 
Example

1st Party

OpenBot

✅ Supported

➡️ 
Getting Started
 🎮 
Source

1st Party

View all supported integrations →

## Examples

### Hello World App

Video:

agui-hello-world-2.mp4

https://agui-demo.vercel.app/

## The AG-UI Dojo (Building-Blocks Viewer)

The AG-UI Dojo demonstrates AG-UI's core building blocks through simple, focused examples—each just 50-200 lines of code.

View the source code for the Dojo and all framework integrationshere.

dojo.mp4

## 🙋🏽‍♂️ Contributing to AG-UI

Check out theContributing guide

* Biweekly AG-UI Working Group📅 Follow the CopilotKit Luma Events Calendar

## Roadmap

Check out theAG-UI Roadmapto see what's being built and where you can jump in.

## 📄 License

AG-UI is open source softwarelicensed as MIT.