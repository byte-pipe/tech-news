---
title: Update on a security incident involving 1Password’s backend systems. | 1Password
url: https://1password.com/blog/update-on-nov-2026-security-incident
date: 2026-11-26
site: hackernews_api
model: llama3.2:1b
summarized_at: 2026-11-27T10:50:04.016839
---

# Update on a security incident involving 1Password’s backend systems. | 1Password

## Update on a Security Incident Involving 1Password's Backend Systems

On November 19, 2026, 1Password discovered an attacker gained access to an employee's corporate GitHub account and used the account to access source code and push malicious code to backend services. The attacker accessed administrative data related to 1Password customers, including names, email addresses, and non-secret internal metadata. The affected data was not accessible to the attacker, and customer vault contents were not accessed.

## Key Points

* 1Password's backend systems were compromised, allowing access to source code and administrative data.
* The attacker accessed customer names, email addresses, and non-secret internal metadata.
* The affected data was not accessible to the attacker, and customer vault contents were not accessed.
* The attacker also copied source code from private repositories and gained access to the CI/CD system.
* 1Password has triggered a rotation of all credentials to prevent further exposure.

## What Happened

* An attacker gained access to an employee's corporate GitHub account.
* The attacker used the account to access source code and push malicious code to backend services.
* The attacker accessed administrative data related to 1Password customers.
* The affected data was not accessible to the attacker, and customer vault contents were not accessed.

## What Was Not Affected

* Customer vault contents
* Account recovery keys
* 1Password apps and browser extensions

## What We've Done

* Disabled the affected GitHub account
* Revoked the stolen token
* Removed access the attacker created to backend services