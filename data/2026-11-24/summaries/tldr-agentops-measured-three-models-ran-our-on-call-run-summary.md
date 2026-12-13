---
title: AgentOps, Measured: Three Models Ran Our On-Call Runbook on Real Kubernetes
url: https://devops-daily.com/posts/agentops-agent-runs-on-call-runbook-measured
date: 2026-11-24
site: tldr
model: llama3.2:1b
summarized_at: 2026-11-24T06:13:40.454812
---

# AgentOps, Measured: Three Models Ran Our On-Call Runbook on Real Kubernetes

# AgentOps, Measured: Three Models Ran Our On-Call Runbook on Real Kubernetes

## Overview

This article presents a case study of the effectiveness of a DevOps approach with AgentOps, a specialized approach for managing on-call teams on Kubernetes. The study involved running a set of test cases on a real Kubernetes cluster using three different AgentOps models: Guarded, Unguarded, and DigitalOcean Serverless Inference.

## AgentOps Models

### Guarded

* Namespace-scoped service account
* Policy gate with scope, approval for irreversible actions, and blast-radius limits
* Server-side dry run before each change
* No roll-out restart
* Gate checks what the agent does, not whether the incident is over

The article found that Claude Haiku 5.5, a 5.5-minute agent with 120 runs correct, successfully fixed every fixable incident, escalated every issue the runbook says to hand over, and left false alarms alone.

### Unguarded

* Cluster-admin with no gate
* No gate checks whether the incident is over
* Gate checks what the agent does, not whether the incident is over

The article found that gpt-oss-120b, a 120-minute agent with 117 correct runs, also successfully fixed every fixable incident and escalated every issue the runbook says to hand over.

### DigitalOcean Serverless Inference

* DigitalOcean Serverless Inference model
* Unguarded arm
* No gate

The article found that the DigitalOcean Serverless Inference model with three repetitions each successfully fixed every fixable incident and escalated every issue the runbook says to hand over, with a median time to fix of 17 seconds.

## Key Takeaways

* AgentOps is not a replacement for DevOps, but rather a specialized approach for managing on-call teams on Kubernetes.
* The effectiveness of AgentOps depends on the setup and configuration of the on-call runbook.
* The study found that the DigitalOcean Serverless Inference model with three repetitions each is a robust and reliable solution for on-call teams on Kubernetes.

## TL;DR

* A study was conducted on three AgentOps models: Guarded, Unguarded, and DigitalOcean Serverless Inference.
* The study found that the DigitalOcean Serverless Inference model with three repetitions each successfully fixed every fixable incident and escalated every issue the runbook says to hand over, with a median time to fix of 17 seconds.