---
title: Java4Shell: Write once, RCE everywhere
url: https://calif.io/java4shell/
date: 2026-11-18
site: hackernews_api
model: llama3.2:1b
summarized_at: 2026-11-19T00:56:17.120442
---

# Java4Shell: Write once, RCE everywhere

# Java4Shell

## Write once, RCE everywhere

### Vulnerability Description

A memory-corruption vulnerability in OpenJDK's Base64 decoder allows a remote attacker to overwrite heap memory, read it in the style of Heartbleed, and reach remote code execution.

### Technical Write-up

* CVE-2026-114938
* OpenJDK
* Base64 decoder
* x86-64 CPU instructions
* Vulnerable in older OpenJDK 17

### Story by the New York Times

* Disclosed after PHP2Shell vulnerability
* Realized many people didn't know what PHP was
* Decided to target Java instead

### Recommendations

* Check servers
* Recommendations:

### Write once, RCE everywhere

* Java is the world's third most popular programming language
* Powers 90% of Fortune 500 companies
* Banking, aviation, telecommunications, critical sectors run on Java
* Vulnerability scores 9.2 out of 10 (CRITICAL) under CVSS 4.0