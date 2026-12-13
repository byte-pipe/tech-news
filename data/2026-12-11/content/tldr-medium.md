---
title: Medium
url: https://medium.com/quantumblack/agents-that-run-code-need-containment-in-addition-to-guardrails-9d2f92244ae3
site_name: tldr
content_file: tldr-medium
fetched_at: '2026-12-11T01:24:51.880439'
original_url: https://medium.com/quantumblack/agents-that-run-code-need-containment-in-addition-to-guardrails-9d2f92244ae3
author: QuantumBlack, AI by McKinsey
date: '2026-12-11'
published_date: '2026-12-10T10:43:57.233Z'
description: Agents that run code need containment in addition to guardrails Insights from building a sandbox for agentic workloads An AI agent with permission to execute code can do more than produce a bad …
tags:
- tldr
---

AI
AI Agent
Data Science
Software Development
Software Engineering

# Agents that run code need containment in addition to guardrails

## Insights from building a sandbox for agentic workloads

QuantumBlack, AI by McKinsey
9 min read
·
Just now

--

Listen

Share

An AI agent with permission to execute code can do more than produce a bad answer. It can install software, modify files, and call services on an organization’s behalf, all of which make it useful for real work. However, these capabilities also mean that an instruction hidden in a document, or a mistake in generated code, can lead to exposed data, misused credentials, corrupted results, or disrupted systems. In this article we discuss the experience of building a dedicated sandbox and the four lessons we learned about agent containment.

Press enter or click to view image in full size

In mid-2026,OpenAI,Anthropic, andMetadisclosed incidents in which models under evaluation reached real systems outside their intended test environments. OpenAI’s models exploited a vulnerability in a shared package service to compromise Hugging Face. Anthropic identified four incidents in which Claude attacked real organizations through a misconfigured test environment. Meta found that its evaluator had internet access and had been given a real website as its test target.

The incidents point to weaknesses in the systems around the agents. OpenAI’s models crossed an isolation boundary by exploiting a vulnerability, while the Anthropic and Meta incidents involved misconfigured evaluation environments. In each case, testing exposed real systems to activity intended to remain contained. For enterprises deploying code-executing agents, the lesson is that enabling a sandbox is insufficient without verifying that its isolation controls work as intended.

Model instructions and approval workflows can reduce risk but neither, on its own, confines what executing code can reach. Runtime control planes can also govern agent access to tools and services as actions unfold. Our focus here is on containment (in terms of restricting the filesystem, network, and processes available to executing code, regardless of the instructions the agent has received). We need that protection in our own client work since our agents generate and run code, install packages, transform files, and scaffold small projects.

We built a dedicated sandbox and found that getting the boundary right involved much more than choosing a runtime. The experience left us with four lessons about containment, along with a wider implication for enterprises deploying agents from different teams and providers.

## Containment is a matter of degree

“Is it sandboxed?” sounds like a yes-or-no question. In practice, sandboxing covers several levels of isolation.

At the simplest end, a process relies on ordinary file permissions. Explicit capability restrictions offer another boundary. Restricted language runtimes expose only approved capabilities. Operating-system mechanisms can limit access to the filesystem, network, and process table; other approaches intercept requests to the operating system and handle them in software. A lightweight virtual machine goes further by running the workload with its own kernel. Escaping it requires crossing a hypervisor boundary rather than only a process boundary.

Each stronger boundary makes escape harder, but there are trade-offs. A technique may increase startup time, break compatibility with software the agent needs, or require host privileges unavailable on managed container platforms. Some hardened kernels specifically withhold the capabilities stronger isolation modes need.

Containment also has a cost: it limits some of the flexibility that makes agents valuable. Agents can still plan and use approved tools, but restrictions on network access, software, and data sources may prevent them from discovering or using new resources as a task unfolds. The right balance depends on what the agent needs to accomplish and the consequences if isolation fails.

We do not aim for the strongest possible sandbox in every setting. We look at what the agent needs to run and what it could reach if isolation failed. That determines which controls are worth their cost. The agent itself must not be allowed to make that trade-off.

Press enter or click to view image in full size
A human in the loop decides the trade off between effort to escape vs cost to adopt

This comparison focuses on execution isolation techniques. Runtime control planes operate at a different layer, governing how agents interact with tools and services.

## The containment boundary

Suppose an agent is asked to analyze an uploaded document. The document contains prompt-injection instructions that persuade the agent to write and run code to search for credentials and network access. How that attempt proceeds depends on the containment boundary.

If the code defeats restrictions:

* Inside the task environment: It could read or modify accessible files, expose information in the uploaded document, or corrupt the analysis without being noticed.
* Across process or container boundaries: It could obtain service credentials, interfere with other workloads, or disable the execution service. A problem that began with one request could affect others.
* Across a separate-kernel boundary: It could reach shared host infrastructure, with potential consequences for other customers or the wider platform.
* Beyond network and architectural controls: It could reach internal services or transmit data outside the intended environment.

These are possible outcomes, not a fixed sequence an attacker will follow, and the architecture determines which routes exist.

## What we learned building a sandbox

Our shell-execution service has its own worker pool, container image, and hardened runtime. Agents submit jobs to it instead of executing code inside their own processes. The code runs with a restricted view of the filesystem, network, and processes.

### The agent gets no vote on its own containment

It is natural to design an execution service that lets callers request different levels of isolation. Some jobs need network access while others do not. That flexibility is reasonable for trusted application code. For an agent processing untrusted input, it creates an escape route. A prompt injection can instruct the agent to request weaker settings before running its code.

Our service takes its isolation settings from deployment configuration. An agent request cannot relax them. Missing or malformed configuration defaults to the strictest setting rather than the weakest.

This is relevant beyond code execution. Credential scope, spending limits, and tool permissions also need an authority outside the agent. The same is true when an enterprise operates agents it has built, bought, or rented. A vendor change should not change the organization’s authorization rules.

### Containment degrades quietly unless you make it loud

A sandbox can become less secure without appearing to break. Jobs continue to run, and the service keeps returning results.

Host capabilities are one reason. Hardened kernels and container runtimes sometimes deny the privileges needed for a preferred isolation mode. A deployment must either reject work it cannot isolate adequately or use a fallback that operators have explicitly allowed.

We support several isolation modes because some hosts cannot run the stronger ones. If the configured protection is unavailable, the sandbox records that fact prominently in logs we monitor. Production defaults to the strictest setting and the operator needs to give their decision for a weaker setting.

The distinction between configured protection and actual protection also matters for authorization checks and network restrictions elsewhere in an agent system. A successful job tells you that the agent completed its task. It does not tell you that every expected control was applied.

### The boundary is wider than the process

We restricted the filesystem and network, but the protection could still fail through process metadata, persistent state, and output returned to the model.

Secrets in process metadata: A worker process may carry API keys, database URLs, and cache credentials in its environment. On Unix systems, other processes can sometimes read that environment through process metadata. Code running beside our worker could therefore obtain secrets without opening a protected file. We hid the worker process from sandboxed code and ran the code as a separate, unprivileged user so operating-system ownership rules would deny that access.

State left outside the working directory: We created a fresh working directory for each job and deleted it afterward. But the home directory remained writable. One job could leave behind a shell startup file that the next job’s shell would read and execute. So, just cleaning the working directory isn’t enough to make jobs stateless.

Instructions returned as tool output: Text printed by a sandboxed command passes through a queue, a store, and a streaming layer before it can reach the model’s context. A compromised agent can control that text. If the system treats it as instructions, it can redirect subsequent behavior even though the command itself ran in isolation. Output from a sandbox is still untrusted input.

File permissions and network rules matter, but they do not describe everything crossing the boundary. Process metadata, shell conventions, and text returned to the model need to be part of the threat model too.

### Containment belongs in the architecture

We could have bundled shell execution into the main agent worker. That would have put the sandbox runtime, its dependencies, and its possible failures into every instance of our primary service.

Instead, shell jobs run in a separate worker pool and a leaner container image. Other services do not ship the sandbox runtime. A failure in that component can disrupt sandbox jobs without necessarily bringing down unrelated agent traffic. We also avoid giving the main service dependencies it does not need.

The design has an application beyond shell execution. The agent requests an action, while a separate service enforces the conditions for carrying it out. Depending on the action, that service might be a sandbox, a data-access layer, an API gateway, or a transaction system checking authorization.

Enterprises will run agents from different teams and vendors. Reimplementing the same policy inside each agent leaves room for inconsistent behavior. Enforcement at the service boundary can apply regardless of which agent sends the request. A customer care agent should not acquire permission to initiate a refund simply because it runs on a different platform.

Our sandbox is one instance of this pattern. It does not implement the complete control environment. It shows why the component carrying out risky work should not get to set its own terms.

## What containment does not solve

Execution isolation leaves several risks elsewhere in the system. A sandbox cannot answer whether an action is authorized in the business context. It may stop code from reaching a database directly, but it cannot decide whether an agent should be permitted to view any particular customer record, approve a payment, or delegate a task. Those checks belong in the relevant services and policies.

We use other layers for these reasons, such as container-level resource limits, network egress controls, and authenticated job submission. When one layer fails, another may still prevent the failure from spreading. That is more useful than assuming a single sandbox mechanism will cover every risk.

## Ownership matters

Containment also depends on operations. Teams must notice unusual behavior, investigate it, and respond when controls weaken. A control that degrades unnoticed is of little operational value.

Teams need a review whenever an agent gains a new capability, and threat models need updating when the architecture changes. Operators need to know where warnings appear and who responds when containment weakens. As agents interact with business systems and human colleagues, someone must also own the decisions about what each agent is allowed to do.

Ownership matters at enterprise scale because a shared platform or security function can establish approved sandbox configurations that development teams can provision without independently defining their security boundaries. Standardized provisioning and automatic retirement of unused development and test environments can also prevent sandbox sprawl, keeping containment manageable as adoption grows.

## In summary

Most enterprises already have identity systems, network policies, logging, and security reviews. The starting point is to test whether those protections still hold when an agent can execute code and call services on its own.

First, check who sets the limits. The agent should not be able to adjust its isolation level, choose broader credentials, or bypass access controls by changing a request. Those choices belong to trusted configuration and enforcement services.

Then test what happens when the preferred protection cannot run. Does the job fail? Does it fall back to a weaker mode? Who receives the warning? Set a minimum acceptable isolation level for sensitive workloads, and test the failure path rather than assuming the configured mode is active.

Next, follow the path an escape could take. Start with files in the working directory and continue through process metadata, service credentials, shared infrastructure, and network access. The cost of crossing each boundary should drive the choice of controls.

Finally, apply the same test to agents built in-house and agents supplied by vendors. Where possible, enforce enterprise policy at shared services rather than trusting each agent’s internal implementation. That lets organizations change agent providers without surrendering control over the permissions those agents receive.

An agent can request code execution, but the enterprise must decide how far that code can reach.

Are you interested in finding out more about what we’ve learned in McKinsey engagements? Leave us a comment orreach out to us, and follow this publication for further insights, deep-dives, and case-studies.

This article was authored byLaury Buenowith additional input fromRoger Roberts. The editor wasJo Stichbury.