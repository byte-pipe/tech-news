---
title: 'GitHub - langbot-app/LangBot: Production-grade platform for building agentic IM bots - 生产级多平台智能机器人开发平台/ Agent、知识库编排、插件系统 / Bots for Discord / Slack / LINE / Telegram / WeChat(企业微信, 企微智能机器人, 公众号) / 飞书 / 钉钉 / QQ / Matrix e.g. Integrated with ChatGPT(GPT), DeepSeek, Dify, n8n, Langflow, Coze, Claude, Gemini, GLM, Ollama, SiliconFlow, Kimi, openclaw / hermes agent, deerflow · GitHub'
url: https://github.com/langbot-app/LangBot
site_name: github
content_file: github-github-langbot-applangbot-production-grade-platfor
fetched_at: '2026-12-10T06:49:51.802126'
original_url: https://github.com/langbot-app/LangBot
author: langbot-app
description: Production-grade platform for building agentic IM bots - 生产级多平台智能机器人开发平台/ Agent、知识库编排、插件系统 / Bots for Discord / Slack / LINE / Telegram / WeChat(企业微信, 企微智能机器人, 公众号) / 飞书 / 钉钉 / QQ / Matrix e.g. Integrated with ChatGPT(GPT), DeepSeek, Dify, n8n, Langflow, Coze, Claude, Gemini, GLM, Ollama, SiliconFlow, Kimi, openclaw / hermes agent, deerflow - langbot-app/LangBot
---

master
Branches
Tags
Go to file
Code
Open more actions menu

## Latest commit

 

## History

6,449 Commits
6,449 Commits

## Folders and files

Name
Name
Last commit message
Last commit date
.github
.github
 
 
dev-docs
dev-docs
 
 
docker
docker
 
 
docs
docs
 
 
examples
examples
 
 
packaging/
fnos
packaging/
fnos
 
 
plugins
plugins
 
 
res
res
 
 
scripts
scripts
 
 
sdk
sdk
 
 
skills
skills
 
 
src/
langbot
src/
langbot
 
 
tests
tests
 
 
tools
tools
 
 
web
web
 
 
.dockerignore
.dockerignore
 
 
.gitattributes
.gitattributes
 
 
.gitignore
.gitignore
 
 
.mcp.json
.mcp.json
 
 
.pre-commit-config.yaml
.pre-commit-config.yaml
 
 
AGENTS.md
AGENTS.md
 
 
ARCHITECTURE.md
ARCHITECTURE.md
 
 
CLA.md
CLA.md
 
 
CLAUDE.md
CLAUDE.md
 
 
CONTRIBUTING.md
CONTRIBUTING.md
 
 
Dockerfile
Dockerfile
 
 
Dockerfile.acceptance
Dockerfile.acceptance
 
 
LICENSE
LICENSE
 
 
MANIFEST.in
MANIFEST.in
 
 
Makefile
Makefile
 
 
README.md
README.md
 
 
README_CN.md
README_CN.md
 
 
README_ES.md
README_ES.md
 
 
README_FR.md
README_FR.md
 
 
README_JP.md
README_JP.md
 
 
README_KO.md
README_KO.md
 
 
README_RU.md
README_RU.md
 
 
README_TW.md
README_TW.md
 
 
README_VI.md
README_VI.md
 
 
codecov.yml
codecov.yml
 
 
context7.json
context7.json
 
 
main.py
main.py
 
 
pyproject.toml
pyproject.toml
 
 
pytest.ini
pytest.ini
 
 
run_tests.sh
run_tests.sh
 
 
uv.lock
uv.lock
 
 
View all files

## Repository files navigation

### Production-grade platform for building agentic IM bots.

#### Quickly build, debug, and ship AI bots to Slack, Discord, Telegram, WeChat, and more.

English /简体中文/繁體中文/日本語/Español/Français/한국어/Русский/Tiếng Việt

Website｜Features｜Docs｜API｜Cloud｜Plugin Market｜Roadmap

## What is LangBot?

LangBot is anopen-source, production-grade platformfor building AI-powered instant messaging bots. It connects Large Language Models (LLMs) to any chat platform, enabling you to create intelligent agents that can converse, execute tasks, and integrate with your existing workflows.

### Key Capabilities

* AI Conversations & Agents— Multi-turn dialogues, tool calling, multi-modal support, streaming output. Built-in RAG (knowledge base) with deep integration toDify,Coze,n8n,Langflow,Deerflow,Weknora.
* Workflows (Beta)— Arrange fixed steps on a visual canvas: start from a message, command, schedule, platform event or webhook, then classify, call a model, Agent or API, store data and reply. Describe it in one sentence and the Workspace assistant builds it on the canvas, tests it and switches it on for you.Learn more
* Universal IM Platform Support— One codebase for Discord, Telegram, Slack, LINE, QQ, WeChat, WeCom, Lark, DingTalk, KOOK.
* Production-Ready— Access control, rate limiting, sensitive word filtering, comprehensive monitoring, and exception handling. Trusted by enterprises.
* Plugin Ecosystem— Hundreds of plugins, event-driven architecture, component extensions, andMCP protocolsupport.
* Web Management Panel— Configure, manage, and monitor your bots through an intuitive browser interface. No YAML editing required.
* Multi-Pipeline Architecture— Different bots for different scenarios, with comprehensive monitoring and exception handling.

→ Learn more about all features

📍 Practical guides:deploy a multi-platform AI bot in 5 minutes,connect DeepSeek to WeChat, Discord, and Telegram,run a Dify Agent in Discord, Telegram, and Slack, andbuild an n8n-powered chatbot.

## 😎 Stay Updated

Click the Star and Watch buttons in the top-right corner of the repository to get the latest updates.

## Quick Start

### ☁️ LangBot Cloud (Recommended)

space.langbot.app/cloud

Zero deployment, ready to use.

### One-Line Install (Recommended for Self-Hosting)

macOS / Linux:

curl -fsSL https://langbot.app/install.sh 
|
 bash

Windows (PowerShell):

irm https:
//
langbot.app
/
install.ps1 
|
 iex

Installslbctl(the LangBot CLI), then deploys LangBot — natively by default, with Python set up automatically, or with Docker. No admin rights needed. When it finishes, openhttp://localhost:5300. Upgrade later withlbctl upgrade.

### Docker Compose

git clone https://github.com/langbot-app/LangBot

cd
 LangBot/docker
docker compose --profile all up -d

### One-Click Cloud Deploy

More options:Docker·Manual·BTPanel·Kubernetes

## Supported Platforms

Platform

Status

Notes

Discord

✅

Official

Telegram

✅

Official

Slack

✅

Official

LINE

✅

Official

QQ

✅

Personal & Official API (Channel, DM, Group)

WeCom

✅

Enterprise WeChat, External CS, AI Bot

WeChat

✅

Personal & Official Account

Lark

✅

Official

DingTalk

✅

Official

KOOK

✅

Official

Satori

✅

Email

✅

Matrix, Satori

Matrix

✅

Supports multiple bridged platforms such as Signal, WhatsApp, Messenger, iMessage, Mattermost, Google Chat, IRC, XMPP, Zulip, and more

## Supported LLMs & Integrations

Provider

Type

Status

OpenAI

LLM

✅

Anthropic

LLM

✅

DeepSeek

LLM

✅

Google Gemini

LLM

✅

xAI

LLM

✅

Moonshot

LLM

✅

Zhipu AI

LLM

✅

Ollama

Local LLM

✅

LM Studio

Local LLM

✅

Dify

LLMOps

✅

MCP

Protocol

✅

SiliconFlow

Gateway

✅

Aliyun Bailian

Gateway

✅

Volc Engine Ark

Gateway

✅

ModelScope

Gateway

✅

GiteeAI

Gateway

✅

CompShare

GPU Platform

✅

PPIO

GPU Platform

✅

ShengSuanYun

GPU Platform

✅

接口 AI

Gateway

✅

302.AI

Gateway

✅

Qiniu

Gateway

✅

→ View all integrations

## Why LangBot?

Use Case

How LangBot Helps

Customer Support

Deploy AI agents to Slack/Discord/Telegram that answer questions using your knowledge base

Internal Tools

Connect n8n/Dify workflows to WeCom/DingTalk for automated business processes

Community Management

Moderate QQ/Discord groups with AI-powered content filtering and interaction

Multi-Platform Presence

One bot, all platforms. Manage from a single dashboard

## Built for AI Agents 🤖

LangBot isagent-friendly by design— your coding agents (Claude Code, Codex, Copilot, Cursor, …) can operate, extend, and deploy LangBot with first-class support:

* MCP Server— LangBot exposes a built-inModel Context Protocolendpoint at/mcp, mirroring the HTTP API so an agent can manage bots, pipelines, plugins, and models programmatically. Authenticate with the same API key (set a global key inconfig.yamlor use a per-user key) — no login flow required. Configure it in the Web panel'sAPI & MCPtab.
* CLI (lbctl)— The standaloneLangBot CLIlets agents manage a running LangBot Workspace from a terminal through the Service API. It uses an API key and supports bots, pipelines, knowledge bases, models, plugins, skills, and MCP servers. See the CLI repository for installation and commands.
* In-repo Skills— Theskills/directory is thesingle source of truthfor working with LangBot: plugin development, core development, end-to-end testing, deployment, and operating the LangBot / LangBot Space MCP servers. Point your agent at this directory and it knows how to build.
* AGENTS.md— Every repo ships anAGENTS.md(symlinked toCLAUDE.md) describing architecture, conventions, and the rule that API changes must keep the MCP server and skills in sync.
* llms.txt— Machine-readable project context for LLMs is published on the website.

Cloud / Marketplace:LangBot Spacealso exposes an MCP server so agents can search and inspect the plugin / MCP / skill marketplace, authenticated with a Personal Access Token.

## Community

* Discord Community

## Contributors

Thanks to allcontributorswho have helped make LangBot better:

Documentation source·langbot-docs archive