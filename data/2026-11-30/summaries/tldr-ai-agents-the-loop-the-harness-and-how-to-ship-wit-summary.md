---
title: AI Agents: the loop, the harness, and how to ship with them
url: https://avidlive.ai/ai-agents
date: 2026-11-30
site: tldr
model: llama3.2:1b
summarized_at: 2026-11-30T06:08:51.888082
---

# AI Agents: the loop, the harness, and how to ship with them

# A Guide to Agents: The Loop, Harness, and How to Ship with Them

## What are Agents?

An agent is a model that can choose its next step, call tools, and keep going until the job is done or a gate stops it. It is not a chatbot with extra buttons, but rather a model placed in a loop, given tools, some form of memory, and a way to plan. The main difference that matters is whether it picks its own path at runtime or follows a pre-written path.

## Architectures

There are various architectures that agents can use, including:

*   **Single Task Flow**: A simple workflow where the agent performs a single task and returns a result.
*   **Workflow Encoding**: A more complex architecture where the agent can call multiple tasks in a specific order.
*   **State Machines**: An architecture that uses state machines to model the agent's behavior.

## The Harness

The harness is responsible for enforcing the rules and constraints that govern the agent's behavior. It ensures that the agent follows a predefined sequence of steps and that it does not wander or take unnecessary actions.

## Templates

Templates are pre-defined code snippets that can be easily pasted into the agent's workflow. They provide a starting point for the agent's development and can be customized to suit specific requirements.

## Failure Modes

There are various failure modes that agents can encounter, including:

*   **Token Exhaustion**: The agent runs out of tokens, making it unable to perform any further actions.
*   **Budget Exhaustion**: The agent's budget is depleted, forcing it to stop performing tasks.
*   **Approval**: The agent is blocked or unable to proceed due to an approval gate.

## The Loop

The loop is the fundamental unit of work for agents. It consists of four main steps:

1.  **Observe**: The agent observes the environment and decides what actions to take.
2.  **Plan**: The agent plans the next steps based on its observations.
3.  **Act**: The agent performs the planned actions.
4.  **Observe**: The agent observes the results of its actions and repeats the process.

## Tools

Agents use various tools to perform their tasks, including:

*   **MCP (Model Communication Protocol)**: A protocol for communicating with agents.
*   **File System**: An external system that provides access to files and other resources.
*   **Hooks**: A way to attach custom code to the agent's workflow.

## Coding Workflows

Coding workflows refer to the specific sequence of tasks that an agent performs. They can be used to develop and deploy agents for specific use cases.

## Frameworks

Frameworks provide a set of tools and guidelines for developing and deploying agents. They can be used to create custom frameworks or integrate existing ones.

## Failures and Templates

Failures and templates are essential components of an agent's development and deployment process. They provide a starting point for the agent's development and can be customized to suit specific requirements.

## Glossary

*   **Agent**: A model that can choose its next step, call tools, and keep going until the job is done or a gate stops it.
*   **Harness**: The component that enforces the rules and constraints that govern the agent's behavior.
*   **Templates**: Pre-defined code snippets that can be easily pasted into the agent's workflow.
*   **Workflow**: A sequence of tasks that an agent performs.
*   **Tools**: External systems that provide access to resources and data.
*   **MCP**: Model Communication Protocol.
*   **File System**: An external system that provides access to files and other resources.