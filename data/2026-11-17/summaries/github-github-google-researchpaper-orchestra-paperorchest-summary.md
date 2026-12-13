---
title: GitHub - google-research/paper-orchestra: PaperOrchestra is a multi-agent framework for automated AI research paper writing. · GitHub
url: https://github.com/google-research/paper-orchestra
date: 
site: github
model: llama3.2:1b
summarized_at: 2026-11-17T02:42:12.979176
---

# GitHub - google-research/paper-orchestra: PaperOrchestra is a multi-agent framework for automated AI research paper writing. · GitHub

# GitHub - google-research/paper-orchestra: A Multi-Agent Framework for Automated AI Research Paper Writing

## Overview

PaperOrchestra is a multi-agent framework for automated AI research paper writing. It combines the efforts of specialized agents to transform unconstrained pre-writing materials into submission-ready LaTeX manuscripts.

## Key Components

* **Multi-Agent Pipeline**: A coordinated system of agents that work together to generate a paper from scratch.
* **Comprehensive Literature Synthesis**: The system searches, prioritizes, and integrates relevant literature into the manuscript.
* **Visuals Generation**: Agents create plots and support the inclusion of conceptual diagrams.
* **LaTeX Automation**: The system produces submission-ready LaTeX manuscripts adhering to target conference templates.

## Installation

* **Environment Setup**: Set up a Conda environment with Python 3.11 and install the required dependencies.
* **Environment Variables**: Add API keys, such as Google Cloud AI Research API keys or Gemini API keys, to the environment variables.
* **Optional**: Create an .envfile and set environment variables for Gemini models or OpenAI models.

## Dataset

The dataset used for paper generation is not included in the repository.

## Usage

1. Create a new Conda environment with Python 3.11.
2. Install the required dependencies using pip.
3. Set up environment variables for Gemini models or OpenAI models (if applicable).
4. Run the paper generation script using the following command:
```
paper_writing_cli.py
```

## Example Use Case

The example code generates a LaTeX manuscript for a research paper on machine learning. The system uses a combination of agents to transform the pre-writing materials into a submission-ready paper. The generated manuscript includes literature synthesis, visuals generation, and LaTeX automation.

## Requirements

* Python 3.11
* Conda environment namedpaper_orchestra
* Gemini API keys or OpenAI API keys
* LaTeX distribution

## Notes

* The repository does not include a dataset for demonstration purposes.
* The system requires a Conda environment and LaTeX distribution to function.
* The paper generation script is provided as an example and may need to be adapted to specific use cases.