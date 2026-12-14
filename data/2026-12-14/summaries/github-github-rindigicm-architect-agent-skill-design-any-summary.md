---
title: GitHub - RinDig/icm-architect: Agent skill: design any process, idea, or problem into an ICM workspace (folder structure as agent architecture), or re...
url: https://github.com/RinDig/icm-architect
date: 
site: github
model: gemma3:12b
summarized_at: 2026-12-14T15:33:25.900132
---

# GitHub - RinDig/icm-architect: Agent skill: design any process, idea, or problem into an ICM workspace (folder structure as agent architecture), or re...

# icm-architect: Agent Skill for Designing and Restructuring Workspaces

This document summarizes the GitHub repository 'RinDig/icm-architect', which provides an agent skill for designing and structuring work processes.

*   **Purpose:** The `icm-architect` skill enables users to design any process, idea, or problem into an Interpretable Context Methodology (ICM) workspace (a folder structure representing an agent architecture). It can also restructure existing folders into this ICM format.
*   **ICM Methodology:** ICM replaces traditional orchestration code with a structured folder system. Numbered folders represent sequencing, hierarchy defines context, and markdown files manage state. This allows a single agent to perform the work of a multi-agent framework, with human readability.
*   **Modes of Operation:**
    *   **Build:** Extracts existing structure and scaffolds a workspace.
    *   **Restructure:** Audits existing folders, classifies files, proposes a migration plan, and then executes the migration.
*   **Core Components:** ICM workspaces are built from sequences (numbered steps), shelves (folders of similar files), and catalogs (pointers to other files).  Forms like Pipelines, Record Libraries, and Knowledge Bundles nest these components.  Each step includes a check to ensure accuracy.
*   **Validation:** Workspaces are validated using the "walk test," ensuring an agent without memory can understand and operate within the structure.
*   **Installation:** The `icm-architect` folder must be placed in the appropriate skills directory for the agent being used (Codex, Gemini CLI, Hermes Agent, Claude Code, Cursor, GitHub Copilot, etc.).  The skill's name must match the folder name.
*   **Contents:**
    *   `SKILL.md`:  The primary method documentation.
    *   `references/`:  Detailed reference materials.
    *   `assets/templates/`: Starter templates for workspaces.
    *   `scripts/`: Optional Python 3 scripts for validation, graph generation, and indexing.
*   **Licensing:** MIT licensed.