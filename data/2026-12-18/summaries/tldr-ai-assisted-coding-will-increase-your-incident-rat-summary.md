---
title: AI-assisted coding will increase your incident rate
url: https://www.sylvainkalache.com/blog/ai-assisted-coding-will-increase-your-incident-rate
date: 2026-12-18
site: tldr
model: gemma3:12b
summarized_at: 2026-12-18T12:11:55.837282
---

# AI-assisted coding will increase your incident rate

# AI-Assisted Coding and the Rising Incident Rate

This article explores how AI-assisted coding is impacting incident rates and proposes strategies to mitigate the risks.

## Key Concerns and the Incident Rate Formula

*   **Incident Rate Formula:** The author introduces a formula: Incident Rate = C x P, where C represents the number of changes entering systems, and P represents the probability of a change breaking something.
*   **Increasing Changes (C):** AI-assisted coding is significantly increasing the number of changes, with median pull request sizes growing and companies using AI experiencing higher pull request throughput.
*   **Rising Incident Rates:** The author observes a nearly threefold increase in incidents per customer at Rootly (an incident management company), suggesting a correlation with the rise in changes.
*   **Diminishing Expertise:**  The "bus factor" – the number of engineers needed to be unavailable before a system becomes unmanageable – is being eroded as AI-generated code may be poorly understood by those merging it, and domain experts are stretched thin.
*   **Increased Workload:**  The combination of more incidents and fewer available experts leads to overworked engineers.

## Addressing the Problem: Guardrails and AI

*   **Beyond Restriction:** The author argues against simply restricting AI from production, as human error is still a factor.
*   **Building Guardrails:**  The solution lies in building robust guardrails and system resilience, similar to how developers were integrated into production environments in the past.
*   **AI for Review:** AI can be used to review code and identify potential issues, as demonstrated by Intercom's 35% reduction in downtime from breaking changes.
*   **Mutation Testing:**  AI can automate mutation testing, a technique for identifying weaknesses in testing suites.
*   **Risk Triage:** AI can assess pull requests based on factors like blast radius, data layer impact, and reversibility.
*   **Feature Flags:**  Shipping code behind feature flags allows for easy rollback in case of issues.

## The Future of Incident Response

*   **AI SREs:**  AI can automate incident investigation and resolution, absorbing a larger volume of incidents.
*   **Maintaining Human Expertise:**  To avoid a decline in incident response skills, engineers need to practice incident handling and troubleshooting without AI assistance, similar to pilot proficiency checks.
*   **Monitoring Engineer Load:**  It is crucial to track alert volume, incident numbers, and after-hours work to prevent engineer burnout.
*   **Focus on P:**  The author reiterates that while changes (C) will continue to increase, focusing on reducing the probability of failure (P) through guardrails and AI is key to managing incident rates.



## Author Information

Sylvain Kalache, AI Labs lead and DevRel at Rootly, shares insights from his experience as a former LinkedIn SRE and co-founder of Holberton School.