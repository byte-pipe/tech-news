---
title: GitHub - MervinPraison/PraisonAI: Private AI agents for highly regulated teams, and for anyone who wants AI on their own computer. Open-source Python...
url: https://github.com/MervinPraison/PraisonAI
date: 
site: github
model: gemma3:12b
summarized_at: 2026-12-14T15:32:52.907271
---

# GitHub - MervinPraison/PraisonAI: Private AI agents for highly regulated teams, and for anyone who wants AI on their own computer. Open-source Python...

## PraisonAI: Private AI Agents for Regulated Teams

This document summarizes the PraisonAI project, an open-source Python agent framework designed for private, offline AI applications.

**Key Features & Overview:**

*   **Private and Offline AI:** PraisonAI enables teams and individuals to run AI agents entirely on their own computers, ensuring data privacy and security.
*   **Open-Source:** The framework is open-source and available on GitHub under the MIT license.
*   **Five-Layer Agent Stack:** PraisonAI provides a comprehensive framework covering five layers for agent development, including prompt engineering, context management, harness, loop control, and graph management.
*   **Rapid Deployment:** Offers easy installation and setup with pip.
*   **Integration:** Supports various platforms and tools, including Telegram, Discord, Slack, WhatsApp, Cursor, Claude Desktop, and Ollama.

**Getting Started & Usage:**

*   **Installation:**
    *   Core Agent Framework: `pip install praisonaiagents`
    *   Bot Integration: `pip install "praisonai-bot[gateway,bot]"`
    *   Code Agent: `pip install praisonai-code`
    *   MCP Integration: `pip install praisonai-mcp`
    *   Training: `pip install "praisonai-train[llm]"`
    *   Dashboard: `pip install "praisonai[dashboard]"`
*   **Basic Agent Example:**
    ```python
    from praisonai import Agent
    agent = Agent(instructions="You are a helpful assistant.")
    print(agent.start("In two sentences, why do some companies keep their data on their own computers?"))
    ```
*   **Offline Operation:**
    *   Install PraisonAI and pull a local model (e.g., Llama 3.2) using Ollama.
    *   Set `DO_NOT_TRACK=true` to disable telemetry.
    *   Specify the local model: `model="ollama/llama3.2"`
    *   For remote Ollama instances: `base_url="http://192.168.1.10:11434"`

**Key Components & Functionality:**

*   **Bots:** Integration with messaging platforms for 24/7 availability.
*   **Code Agent:**  An agent for reading and editing code within the terminal.
*   **MCP (Model Context Protocol):** Integration with Cursor, Claude Desktop, and other MCP clients.
*   **Train:** Fine-tuning open models on local GPUs and training agents on past runs.
*   **Dashboard:** A centralized interface for managing agents, memory, knowledge, and channels.
*   **Multi-Agent Teams:**  Support for handoffs, routing, parallel processing, and looping.
*   **Memory & RAG (Retrieval Augmented Generation):**  Memory management and knowledge retrieval capabilities.
*   **Tools & MCP:**  Integration with custom tools and MCP servers.
*   **Sandboxes:**  Isolated environments for running tools in Docker, E2B, and Modal.
*   **YAML Configuration:** Define agents and workflows using YAML files.
*   **Deploy:**  Ship agents as APIs or to the cloud.

**The Five-Layer Agent Stack (Detailed):**

| Layer | Question Answered | Description |
|---|---|---|
| 1. Prompt | Did I say it clearly? | Defines the agent's role, goal, instructions, output format. |
| 2. Context | Is the right thing in the window? | Manages memory, knowledge, and context compression. |
| 3. Harness | Can it act, and be checked? |  Includes tools, MCP integration, approval gates, and sandboxes. |
| 4. Loop | When do we stop? | Controls iteration limits, budget ceilings, and progress detection. |
| 5. Graph | Who runs when, and who checks whom? | Manages agent workflows, routing, and parallel processing. |

**Open Products:**

*   **PraisonAI Ship (OpenShip):** Open-source PR shipping, self-review, and declarative approval workflows.