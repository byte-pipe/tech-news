---
title: GitHub - Tencent/LoopForge: Self-hosted workflows for coding-agent delivery. Orchestrate CodeBuddy, Codex and Claude Code with scripts and human appro...
url: https://github.com/Tencent/LoopForge
date: 
site: github
model: llama3.2:1b
summarized_at: 2026-11-15T22:43:00.313862
---

# GitHub - Tencent/LoopForge: Self-hosted workflows for coding-agent delivery. Orchestrate CodeBuddy, Codex and Claude Code with scripts and human appro...

**Main Workflow for Self-Hosted Code Deployment**

The main workflow for self-hosted code deployment using LoopForge involves the following steps:

*   Check out repositories and delegate to project roles
*   Open a PR or merge into a shared branch
*   Follow a standardized workflow of agents, scripts, and human gates
*   Review and approve work at each stage
*   Deliver the code in the requested format (PR, merge, or direct merge)

**Key Components**

*   **LoopForge Engine**: The central component that orchestrates the workflow, including the sandbox, engine, and sub-SOP nodes
*   **Coding Agent CLI**: Client-side tools that interact with the LoopForge Engine, such as CodeBuddy, Codex, and Claude Code
*   **Human Gates**: Automated approval process that ensures review and validation of work before delivery
*   **SOP (Standard Workflow)**: A standardized workflow of agents, scripts, and human gates that defines the delivery process

**Benefits**

*   **Autonomous**: The workflow is self-hosted, allowing teams to maintain control and consistency across their codebase
*   **Repeatable**: The workflow is designed to be repeatable, with fixed stages and sign-off, ensuring consistent delivery
*   **Flexibility**: The workflow can be customized to meet specific requirements and needs

**Use Cases**

*   **Exploring**: Quick fixes and exploratory work using the SOP
*   **Iterating**: Repetitive work with fixed stages and sign-off, suitable for rapid prototyping or refactoring
*   **Repeatable Delivery**: Standardized workflow for delivering code in a consistent manner, suitable for large-scale projects