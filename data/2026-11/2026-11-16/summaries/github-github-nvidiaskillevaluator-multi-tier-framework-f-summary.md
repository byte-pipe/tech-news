---
title: GitHub - NVIDIA/SkillEvaluator: Multi-tier framework for evaluating AI agent skills with quality gates, semantic overlap detection, synthetic evaluati...
url: https://github.com/NVIDIA/SkillEvaluator
date: 
site: github
model: llama3.2:1b
summarized_at: 2026-11-16T06:10:53.343340
---

# GitHub - NVIDIA/SkillEvaluator: Multi-tier framework for evaluating AI agent skills with quality gates, semantic overlap detection, synthetic evaluati...

## SkillEvaluator Overview

* **Purpose**: SkillEvaluator is a multi-tier framework for evaluating AI agent skills, ensuring quality and measuring their impact on task results.
* **Features**:
	+ Quality checks
	+ Comparison with runs without skills
	+ Integration with NVIDIA Verified Skills pipeline
* **Installation**: Available as a CLI tool or via CI setup on GitHub, GitLab, and other platforms.
* **Usage**: Three methods:
	1. Run the CLI directly
	2. Add it to your repository via CI
	3. Integrate it with your agent

## Getting Started

### Installing SkillEvaluator

* **Using CLI**: `pip install skillevaluator`
* **Using Repository**: Add `skills add NVIDIA/SkillEvaluator` to your repository to enable integration.

### Quickstart

* Clone the repository and run `git clone --depth 1 https://github.com/NVIDIA/SkillEvaluator.git`
* `cd` into the cloned repository
* Run `uv provisions Python 3.13 and dependencies`
* Run `uv run --python 3.13 skillevaluator quality-check src/skillevaluator/tier3/reference_skills/text-analyzer -r cli -r json -o reports/first-quality`

## Technical Details

* **CI Setup**: GitHub, GitLab, and other platforms support CI setup with the SkillEvaluator skill.
* **Integration**: NVIDIA Verified Skills pipeline is part of the SkillEvaluator framework.
* **Model-Backed Rubric Scores**: Provides model-backed rubric scores and feedback to improve agent performance.