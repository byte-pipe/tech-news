---
title: Deploying agents safely in your enterprise | Google Cloud Blog
url: https://cloud.google.com/blog/products/identity-security/deploying-agents-safely-in-your-enterprise
date: 2026-11-25
site: tldr
model: llama3.2:1b
summarized_at: 2026-11-25T06:11:29.851836
---

# Deploying agents safely in your enterprise | Google Cloud Blog

# Building Trust and Control with AI Agents in Google Workspace and Google Cloud

## Overview

Google Workspace and Google Cloud are designed to provide a secure and controlled environment for AI agents to operate. This article discusses the built-in security features and interfaces that enable developers to build reliable AI agents faster.

## Key Points

* Google Workspace provides a built-in interface for developers to build AI agents, including:
	+ Workspace MCP servers: dedicated remote servers for specific Workspace services
	+ Workspace CLI: a local interface for terminal workflows and automation
	+ Google Cloud Agent Gateway: a protocol-native gateway for LLM, MCP, and Agent2Agent (A2A) traffic
* These interfaces provide features such as:
	+ Permission and DLP checks
	+ Human-in-the-loop (HITL) confirmations
	+ Rejecting non-agent OAuth clients
	+ Model Armor: prompt-injection screening service
* The interfaces are designed to work together to provide a secure and controlled environment for AI agents.

## Purpose

The purpose of this article is to highlight the built-in security features and interfaces that enable developers to build reliable AI agents in Google Workspace and Google Cloud.

## Technical Details

* Workspace MCP servers and the Workspace CLI are available for builders to use.
* The Google Cloud Agent Gateway is a protocol-native gateway for LLM, MCP, and A2A traffic.
* Model Armor is a screening service that verifies Agent identities against the Agent Registry.

## Benefits

* Faster development of AI agents
* Improved security and control
* Enhanced visibility and trust for organizations