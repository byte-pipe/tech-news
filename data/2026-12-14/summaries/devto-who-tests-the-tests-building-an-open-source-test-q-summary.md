---
title: Who Tests the Tests? Building an Open Source Test Quality Analyzer - DEV Community
url: https://dev.to/m4rri4nne/who-tests-the-tests-building-an-open-source-test-quality-analyzer-1hm4
date: 2026-12-07
site: devto
model: gemma3:12b
summarized_at: 2026-12-14T15:30:18.028936
---

# Who Tests the Tests? Building an Open Source Test Quality Analyzer - DEV Community

## Summary of "Who Tests the Tests? Building an Open Source Test Quality Analyzer"

This article details the creation of an open-source project, Test Quality Framework (TQF), designed to analyze and improve the quality of automated tests themselves. The author was motivated by the ease of test creation with AI and the subsequent need to ensure those tests are well-written and effective.

**Key Points:**

*   **Problem:** While tools exist for code quality, there's a lack of focus on the quality of automated tests, particularly with the rise of AI-generated tests which can be problematic (slow, skipped, poorly structured).
*   **Goals:** TQF aims to identify and prevent issues in automated tests by measuring and enforcing best practices.
*   **Metrics Measured:**
    *   **Suite Duration:**  Ensuring tests run quickly (under 10 minutes).
    *   **Slow Tests:** Identifying and addressing slow-running tests.
    *   **Self-Sufficient Tests Percentage:**  Measuring the percentage of tests that don't rely on external data.
    *   **Data Blocked Tests:** Tracking tests blocked by missing data or environment issues.
    *   **DORA Metrics:** Incorporating Deployment Frequency, Change Failure Rate, Lead Time for Changes, and Time to Restore.
*   **Static Rules:** The tool checks test code for issues like:
    *   Tests without assertions
    *   Trivial assertions (e.g., `assert True`)
    *   Skips without explanations
*   **Dynamic Analysis:** Analyzes test run results (primarily JUnit XML) to identify slow tests and data-related issues.
*   **Project Architecture:**
    *   **CLI:** Provides commands for analysis (`tqf analyze`) and rule display (`tqf rules`).
    *   **Core:**  Language-agnostic domain logic, including models, engine, context, and rule definitions.
    *   **Adapters:**  Parse tests from various languages (Python, C#, TypeScript) and frameworks.
    *   **Analyzers:**  Perform static and dynamic analysis.
    *   **Reporters:**  Generate reports (currently console-based).
*   **Key Design Choice:** Separating test parsing from evaluation allows for language independence. Adapters translate code into a neutral format ("TestFacts") that the core rules can read.
*   **Optional Features:** `--dora` for DORA metrics and `--agent` for AI-powered review of findings.