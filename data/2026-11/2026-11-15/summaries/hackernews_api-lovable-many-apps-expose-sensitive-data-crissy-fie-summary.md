---
title: Lovable: Many Apps Expose Sensitive Data — Crissy Field GmbH
url: https://www.crissyfield.de/research/lovable-en/
date: 2026-11-15
site: hackernews_api
model: llama3.2:1b
summarized_at: 2026-11-15T22:42:48.194707
---

# Lovable: Many Apps Expose Sensitive Data — Crissy Field GmbH

**All Research Reports (German)**

# Lovable: Many Apps Built on the Platform Expose Sensitive Data

AI makes it easier to build your own web applications, but handling sensitive data still requires special care. We examined 159,041 Lovable projects and found many cases where personal and confidential information was accessible without logging in.

## About Lovable

Lovable is a Swedish AI startup founded in Stockholm in 2023 by Anton Osika and Fabian Hedin. The platform turns plain-language descriptions into web applications and is designed to be accessible even to people with little or no programming experience.

## The Promise

Lovable can build impressively sophisticated web projects with AI, from static websites to full applications with user management and database connections. However, the platform promises that no technical knowledge is needed to build projects.

## Research Question

We wanted to find out whether sensitive data in Lovable applications was accessible without logging in. We looked separately at data sent when a website first loaded and additional content we checked by making further read-only requests with the same API key.

## Methodology

We focused on the database service Supabase. Its integration is relatively easy to analyze, and we believe it is the most widely used database service among Lovable projects.

## Findings

We found many clear examples of sensitive data left unprotected. Specifically, we analyzed 159,041 Lovable projects from December 2025 to September 2026. Of these, 34,545 used Supabase.

*   24,664 websites sent database records from Supabase as soon as they loaded, without requiring a login or any other interaction.
*   By making additional read-only requests with the same API key, we found that many more projects exposed sensitive data.

## Implications

Our findings suggest that many Lovable projects may not be taking adequate measures to protect sensitive data. This raises concerns about the security and privacy of users who interact with these applications.

## Conclusion

Lovable's marketing and customer support may be misleading, as the platform takes care of security and data handling. However, the findings of this study highlight the importance of responsible data handling and security practices in AI-powered applications.

## Related Research

*   "AI-Generated Web Applications: A Study of Sensitive Data Exposure"
*   "The Security Risks of AI-Driven Web Applications"
*   "Lovable: A Case Study of Sensitive Data Exposure in AI-Powered Applications"