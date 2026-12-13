---
title: I Built My First Multi-Agent System on AWS, and It Was Easier Than I Expected - DEV Community
url: https://dev.to/hemapriya_kanagala/i-built-my-first-multi-agent-system-on-aws-and-it-was-easier-than-i-expected-58c2
date: 2026-11-25
site: devto
model: llama3.2:1b
summarized_at: 2026-11-27T10:49:17.804015
---

# I Built My First Multi-Agent System on AWS, and It Was Easier Than I Expected - DEV Community

## Graduating with a Perfect 120/120 Score

After completing the final project of Udacity's Future AWS Agent Engineer Nanodegree Program, I successfully graduated from the program with a perfect 120/120 score. This achievement was made possible through the AWS AI & ML Scholarship.

## Project Overview

This project involved building a multi-agent system using Strands Agents and Amazon Bedrock AgentCore. The system consisted of four specialized agents: Inventory, Policy, Refund, and Communication, which coordinated their work, shared information, and retrieved information from three separate Knowledge Bases.

## Project Details

* The system used an Orchestrator to manage the agents' work.
* The agents shared information through a common WorkflowState in DynamoDB.
* The agents retrieved information from three separate Knowledge Bases: Returns, Shipping, and Warranty.
* The project tested for 120/120 points, a great way to finish the final project.

## Key Takeaways

* The project was not expected to be as easy as the previous two projects, but it turned out to be relatively straightforward.
* The system used many AWS resources, including Bedrock Guardrails, AgentCore Runtime, and Memory.
* The project taught me the importance of optimistic locking and logging/tracing to inspect application execution.

## Table of Contents

* I Thought This Was Going to Be My Hardest Project
* So, What Was I Actually Building?
* Understanding the Architecture Through the Agents
* The Orchestrator
* The Inventory Agent and Refund Agent
* The Policy Agent
* The Communication Agent
* Conclusion
* References