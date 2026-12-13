---
title: Agent transcripts are the new .env. Make what leaks from them worthless · kosem
url: https://kosem.ai/blog/agent-transcripts-are-the-new-env
date: 2026-11-20
site: tldr
model: llama3.2:1b
summarized_at: 2026-11-20T22:25:34.276971
---

# Agent transcripts are the new .env. Make what leaks from them worthless · kosem

# Keeping Agent Transcripts Secure: What Leaks from .env Files Can't

## The Risk of Unintentional Credentials Exposure

*   An attacker obtained an access key by exploiting a vulnerability in Cursor, a vendor that used the file for training and inference.
*   The attacker used the access key to obtain a bucket of coding-agent traces from 2025, which were then shared with Fireworks for model training.
*   Some of these traces contained credentials that were not redacted, which were later used to install a malicious copy of the Claude Code extension on the cache behind Cursor's extension marketplace.

## The Impact of Leaked Credentials on SaaS Tools

*   The incident affected up to 5,000 people, who could have installed the malicious copy of the Claude Code extension in the 11 hours it was up.
*   Both Fireworks and Notion reported the incident to vendors that issued third-party keys, which had been compromised.

## The Importance of Keeping Agent Transcripts Secure

*   Agents keep records of their activities to prevent credentials from being exposed.
*   Keeping agent transcripts secure is a shared responsibility among tools that keep what an agent saw, such as `.env` files.

## The Need for Additional Security Measures

*   Care alone will not be enough to prevent credentials from being exposed in transcripts.
*   Additional security measures, such as redacting sensitive information, need to be implemented to prevent further exposure of credentials.

## Best Practices for Keeping Agent Transcripts Secure

*   Agents should be configured to keep sensitive information, such as credentials, redacted.
*   Tools should be designed to prevent sensitive information from being exposed in transcripts.
*   Regular security audits and penetration testing should be performed to identify and address potential vulnerabilities.