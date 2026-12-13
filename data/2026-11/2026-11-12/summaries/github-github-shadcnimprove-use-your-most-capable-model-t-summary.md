---
title: GitHub - shadcn/improve: Use your most capable model to audit your codebase and write plans for cheaper models to execute. · GitHub
url: https://github.com/shadcn/improve
date: 
site: github
model: llama3.2:1b
summarized_at: 2026-11-12T06:15:58.577884
---

# GitHub - shadcn/improve: Use your most capable model to audit your codebase and write plans for cheaper models to execute. · GitHub

**Improving Code Audit with shadcn/improve**

### Overview

The `shadcn/improve` agent skill automates code audits and generates plans for other agents to execute. It uses the most capable model to understand the codebase, identify intelligent suggestions, and hand execution to cheaper models.

### Key Features

* **Expensive model**: The expensive model advises, prioritizes findings, and writes plans.
* **Cheap model**: The cheap model executes, tests, and ships the changes.
* **Multi-functionality**: Supports various tasks, including:
 + Hotspots and top findings
 + Exhaustive audits
 + Security-focused audits
 + Branch audits
 + Feature suggestions
 + Plan summaries
 + Review plans
 + Execute plans
* **Customization**: Allows users to customize the skill's behavior through input files (`plans/`) and repository files (`README.md`).

### Usage

1. Install the `shadcn/improve` agent skill: `npx skills add shadcn/improve`
2. Run the skill: `improve full audit` (prioritized findings), `improve quick cheap pass` (hotspots and top findings), `improve deep exhaustive` (every package and category), etc.
3. Review the findings and plans.
4. Plan a specific task: `plan <description> skip the audit, spec one thing`, `review-plan <file> critique and tighten an existing plan`, etc.
5. Hand the plan to an agent or let the skill execute it: `implement plans/001-*.md` or `execute <plan>`.

### Benefits

* **Improved code quality**: The expensive model provides intelligent suggestions, while the cheap model executes and tests the changes.
* **Increased efficiency**: The multi-functionality of the skill enables users to tackle various tasks efficiently.
* **Customization**: Users can customize the skill's behavior to suit their specific needs.

### Example Use Case

Before a PR, run the `shadcn/improve` agent skill against the branch to get the following findings:

| # | Finding | Category | Effort | Confidence |
|---|------------------------------------------------|-----------|--------|------------|
| 1 | shadow-config duplicated in search.ts/view.ts, | tech-debt | M | HIGH |
| | copies already drifted (TODO at search.ts:31) | | | |
| 2 | O(n²) icon mi | perf | M | HIGH |

The user can then review the findings and plans and decide on the next steps.