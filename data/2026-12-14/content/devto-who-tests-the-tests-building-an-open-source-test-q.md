---
title: Who Tests the Tests? Building an Open Source Test Quality Analyzer - DEV Community
url: https://dev.to/m4rri4nne/who-tests-the-tests-building-an-open-source-test-quality-analyzer-1hm4
site_name: devto
content_file: devto-who-tests-the-tests-building-an-open-source-test-q
fetched_at: '2026-12-14T06:01:19.362946'
original_url: https://dev.to/m4rri4nne/who-tests-the-tests-building-an-open-source-test-quality-analyzer-1hm4
author: Alicia Marianne Gonçalves
date: '2026-12-07'
description: Nowadays there are a lot of tools to help teams check the quality of the code they are building, and... Tagged with testing, opensource, ai, devops.
tags: '#testing, #opensource, #ai, #devops'
---

Comments debate if tests can actually fail

Nowadays there are a lot of tools to help teams check the quality of the code they are building, and it made me think: how are we measuring the quality of our tests themselves? This is what made me start this small project, and in this article I'll explain how I've built it.

## Before coding, what do we want to measure?

That was my first question while talking with Claude. If we look into code quality tools, they follow a pattern of checking security, reliability, maintainability, coverage and duplication, but what do we want to pay attention to when we talk about automated tests? Before, creating automated tests was a challenge, due to priorities, complexity and other reasons. With AI, this problem was mainly "solved", since it is easier to create them, and another problem arises: tests that don't follow the correct patterns, tests that are slow or even skipped without a good context. This project is a way to identify these problems and avoid issues in the future.

While thinking about what to measure and what to consider a good test, I read a few of theDORA capabilitiesto use as a reference, and this is what I decided to measure:

* suite_duration: when looking at thecontinuous integrationandtest automationcapabilities, we see that tests should provide fast feedback to developers and run in less than ten minutes, locally or in the pipelines, and that's why we check the sum of all test executions;
* slow_tests: following the same principle, this metric checks the number of tests that are slow;
* self_sufficient_tests_pct: it is important that the test data for automated tests can be acquired on demand, so this metric checks the % of tests that are not blocked by data;
* data_blocked_tests: the number of tests blocked by data or environment, such as a missing file, table or dataset, or a refused connection.

These are metrics that we can obtain after the tests run, but what can we identify before that? There is a set of rules that we can check by looking at the code itself, such as:

* A test with no assertion
* A trivial assertion: a constant (assert True), a value compared with itself, or only "not null"
* A skip or xfail with no reason, or with a marker that can't carry one

And of course, we can add the main DORA metrics to this:

* deployment_frequency: successful workflow runs per week
* change_failure_rate: % of workflow runs that failed
* lead_time_for_changes: median time from commit to the end of a successful run
* time_to_restore: median time from a failure to the next success

## Quick overview of the project

Knowing what we want to measure, creating it becomes simpler. At the time of writing, the project has the following architecture:

quality-gate-frame/
├── src/tqf/
│ ├── cli.py 
# Entry point: `tqf analyze` and `tqf rules`

│ │
│ ├── core/ 
# Language-agnostic domain

│ │ ├── engine.py 
# Orchestrates adapters -> rules -> analyzers -> Report

│ │ ├── models.py 
# TestCase, Finding, Metric, Run, Report, AgentReview

│ │ ├── context.py 
# RunContext: maps test results back to the source tests

│ │ └── rule.py 
# Base class for static rules

│ │
│ ├── adapters/ 
# Input layer: turns files into core models

│ │ ├── base.py 
# Adapter contract (find_files, parse_file)

│ │ ├── paths.py 
# File-system helpers and ignored directories

│ │ ├── _xml.py 
# Shared helpers for the result parsers

│ │ ├── python/ 
# pytest / unittest discovery (ast)

│ │ │ ├── adapter.py 
# finds the tests

│ │ │ └── facts.py 
# extracts assertions and skip markers

│ │ ├── csharp/ 
# NUnit / xUnit / MSTest discovery (tree-sitter)

│ │ │ ├── adapter.py
│ │ │ ├── facts.py
│ │ │ ├── nunit.py 
# NUnit 3 result parser

│ │ │ └── xunit.py 
# xUnit.net v2 result parser

│ │ ├── typescript/ 
# Playwright / Jest / Vitest / Mocha discovery (tree-sitter)

│ │ │ ├── adapter.py
│ │ │ └── facts.py
│ │ └── results/ 
# Detects the result format and loads the runs

│ │ └── junit.py 
# JUnit XML parser

│ │
│ ├── analyzers/ 
# Analysis layer

│ │ ├── base.py 
# Dynamic analyzer contract

│ │ ├── static/
│ │ │ └── rules.py 
# TQ001, TQ002, TQ004, TQ005

│ │ ├── dynamic/ 
# Needs test results

│ │ │ ├── duration.py 
# TQ101, TQ102, suite_duration, slow_tests

│ │ │ └── data_constraint.py 
# TQ110, self_sufficient_tests_pct, data_blocked_tests

│ │ ├── delivery.py 
# DORA metrics from GitHub Actions history (--dora)

│ │ └── agent.py 
# Strands + Gemini review of the findings (--agent)

│ │
│ └── reporters/
│ └── console.py 
# Colored terminal report and agent verdicts

│
├── tests/ 
# TQF's own test suite

├── examples/ 
# Demo tests (Python, C#, TypeScript) and result files

├── .github/workflows/
│ └── test-quality.yml 
# CI: runs the examples and analyzes each suite

└── pyproject.toml 
# Dependencies; `agent` is an optional extra

Enter fullscreen mode

Exit fullscreen mode

And this is how the project works:

In this workflow we can see that the analysis works on two fronts:

* Static:checks the code of the tests itself and shows whether the tests follow the best practices or not;
* Dynamic:analyzes the results of the test runs. For this, I decided to use JUnit, since it is a common report across different languages and frameworks.

The key decision in the project is to separate the parsing of each language from the evaluation. Each adapter translates the code into a neutral format (TestFacts: assertions and skips), and the rules read only this format.In the end, it creates a report and prints it in the console. We also have two optional parameters,--doraand--agent, which I will give more details about later.

## Into each module of the project

Now let's go into more detail about the main modules of the project.

The whole project starts in thecli.pyfile. The commandtqf analyzeruns the analysis:

Andtqf rulesdisplays the static rules available in the project:

### core

* models.py: shared structures, such as TestCase (a test), Finding (an issue), Metric (a suite figure), Run (a run) and Report.
* engine.py: orchestrates the workflow. It discovers the tests, applies the rules, loads the results and runs the analyzers. An unreadable file results in an error in the report, without interrupting the analysis.
* context.py: associates each XML result with the test in the code. Each tool names the tests in its own way, and in case of ambiguity, TQF prefers not to make an association.
* rule.py: base class for the rules.

### adapters

Since each language has its own way of writing tests, the adapters are responsible for reading each file in the assigned repository and parsing the existing tests so the core module can read them. For now, the parsing works for:

* Python: pytest and unittest
* C#: NUnit, xUnit and MSTest
* TypeScript: Playwright, Jest, Vitest and Mocha

The results of the test executions may be in JUnit XML, NUnit 3 or xUnit.net v2. The format is detected by the file's root element.

### analyzers

#### static

These are static rules that can be defined based on your context and patterns. For this project, I have the following ones:

Rule

Severity

What it detects

Why it matters

TQ001

error

Test without assertion

It doesn't fail when the behaviour is wrong

TQ002

warn

Trivial assertion (
assert True
, 
x == x
, just "not null")

It looks as though it checks, but it doesn't

TQ004

warn

Skip without a reason

No one knows when to resume testing

TQ005

info

More than 10 assertions

It suggests that the test covers too many things

#### dynamic

* TQ101, slow test:warning from 1 s and error from 10 s.
* TQ102, duration regression:the test exceeded twice its own median, with an increase of at least 0.5 s. It requires three previous runs.
* TQ110, missing data:the test was skipped or failed with a message such asFileNotFoundErroror "connection refused".

The metrics include the duration of the suite, compared to a 10-minute budget, and the percentage of tests that run without being blocked by data, with a minimum of 90%.

### delivery

With the--doraoption, TQF estimates the deployment frequency, change failure rate, lead time and recovery time based on the GitHub Actions history from the last 30 days (up to 100 runs). This is an approximation: a push to the main branch with a successful workflow counts as a deployment.

### agent.py

With--agent, an agent built withStrands Agents, an open source SDK from AWS, reviews the findings. I chose Strands because creating agents with it is easy and integrating it with different AI models is pretty simple. In this project, I'm using a Gemini model that classifies each finding as valid, a false positive or uncertain, providing a justification and a suggested correction. About the agent, it is important to mention that:

* It is advisory:it does not add, remove or alter findings;
* It can read project files to check helpers, but not hidden files;
* It sends source code to the model provider, which should be assessed in private projects.

## How it works in a CI context

Now that we have more context about the modules, we need to think about how this will integrate into our CI process. The main challenge when integrating it into a CI pipeline is deciding when and where it should run. Since it is an analysis tool, I didn't make it a blocker in my example, but that will depend on how your project works. For my tutorial, the pipeline looks like this:

Since my repository has test examples in three different languages, the pipeline runs them and then analyzes each suite separately (Python, C#, Vitest and Playwright). We can also enable--dorawhen running the workflow manually, since the DORA metrics depend on the history of the GitHub pipeline executions.

## Limitations

This project has some limitations that are important to know before using it:

* Static analysis can't see everything:assertions inside helper functions or page objects, or from an assertion library that TQF doesn't know, may not be recognized, which can generate a false positive;
* It doesn't tell if your assertions are correct:it only finds signs that they are weak or missing;
* Some tests can't be matched to their results:for example, C# tests inherited from a base class, or TypeScript tests with titles built at runtime;
* Not every format is supported:NUnit 2 and the xUnit v3 native result format are not supported, and JavaScript test files are not discovered yet;
* History is needed for some checks:the duration regression rule needs previous result files, and my example pipeline doesn't keep them between runs;
* DORA metrics are an approximation:no real deployments are being read, and they only work inside GitHub Actions;
* It doesn't block the pipeline:TQF reports the problems, but what to do with them is up to you;
* The agent has a cost:it depends on a Gemini API key and sends your source code to Google.

## Next steps

There is still a lot of room to improve, and these are the ideas I have in mind:

* A visual report:today the results live only in the console. I'd like to have a front-end report where we can navigate through the findings and follow how the quality of the tests evolves;
* Integration with existing reports:exporting the analysis as JSON or SARIF would make it possible to plug it into other tools, such as GitHub code scanning, or to show it next to the test report we already use;
* Feedback in the pull request:a summary comment would bring the findings to where the review happens;
* A quality score:each finding already carries a penalty in the code, so the next step is to turn it into a score for the suite;
* An optional quality gate:letting each team choose thresholds that fail the pipeline;
* Keeping the history in CI:so the duration regression rule can compare the current run with the previous ones;
* More models for the agent:such as the ones available in Amazon Bedrock, since Strands supports it.

## Conclusion

AI made it much easier to create tests, but more tests don't mean better tests. A green pipeline can still hide tests without assertions, skips that nobody remembers, and suites that get slower every week. TQF is my attempt to make these problems visible. Today they show up in the console, and the next step is to take them to where the team already looks, such as a visual report or the pull request, so we can follow how the quality of the tests evolves.And it is an open source project! You can find it onGitHub. Feel free to try it in your own repository, open issues, suggest new rules, add support for another language or help me build one of these next steps. And I'd love to know: how are you measuring the quality of your tests?

Submit

Preview

Dismiss

 View full discussion (17 comments)
 

Some comments may only be visible to logged-in visitors.Sign into view all comments.