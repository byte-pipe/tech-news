---
title: Amazon saves millions by replacing Sonnet 4.6 with Strands Decider | Strands Agents
url: https://strandsagents.com/blog/amazon-saves-millions-replacing-sonnet-with-strands-decider/
date: 2026-11-10
site: hackernews_api
model: llama3.2:1b
summarized_at: 2026-11-11T06:15:54.441773
---

# Amazon saves millions by replacing Sonnet 4.6 with Strands Decider | Strands Agents

## Amazon and AWS Teams Replaced Sonnet 4.6 with Strands Decider for Improved Ticket Labeling

Amazon and AWS teams have replaced Sonnet 4.6, a labeling model, with Strands Decider, a decision model, to improve ticket labeling efficiency. Strands Decider offers better performance at 98% less cost.

## Key Points:

* Sonnet 4.6 was used to label tickets in an internal system without breaking the bank, but it was replaced by Strands Decider after evaluating its performance.
* Strands Decider is a decision model that can generate text, with a fixed set of options, and returns a probability for each option plus a confidence score.
* The decision model was tested on a test set of tickets, with E4B Gemma 4B build getting better results than Sonnet 4.6.
* Strands Decider was deployed on a large internal ticketing system, with the option to use either Sonnet 4.6 or Strands Decider.

## Replacement Process

* The decision model was integrated into the internal ticketing system, with the option to switch between Sonnet 4.6 and Strands Decider.
* The labeling Lambda function was modified to read a three-way setting from AWS AppConfig:
	+ BEDROCK: Sonnet labels every ticket, but Strands Decider isn't called.
	+ DUAL: Both the Sonnet and Strands Decider models are called in parallel.
	+ DECIDER: Strands Decider labels every ticket and Bedrock isn't called.
* The results from the Sonnet model were applied to the ticket and compared with Strands Decider results.

## Benefits

* Improved ticket labeling efficiency with Strands Decider, at 98% less cost than Sonnet 4.6.
* Better performance on a large internal ticketing system.
* Easy integration with other AWS services, including SQS, Lambda, and CloudWatch.