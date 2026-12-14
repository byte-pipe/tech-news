---
title: 'GitHub - RinDig/icm-architect: Agent skill: design any process, idea, or problem into an ICM workspace (folder structure as agent architecture), or restructure an existing folder into one · GitHub'
url: https://github.com/RinDig/icm-architect
site_name: github
content_file: github-github-rindigicm-architect-agent-skill-design-any
fetched_at: '2026-12-14T06:01:06.876674'
original_url: https://github.com/RinDig/icm-architect
author: RinDig
description: 'Agent skill: design any process, idea, or problem into an ICM workspace (folder structure as agent architecture), or restructure an existing folder into one - RinDig/icm-architect'
---

main
Branches
Tags
Go to file
Code
Open more actions menu

## Latest commit

 

## History

13 Commits
13 Commits

## Folders and files

Name
Name
Last commit message
Last commit date
assets/
templates
assets/
templates
 
 
references
references
 
 
scripts
scripts
 
 
LICENSE
LICENSE
 
 
README.md
README.md
 
 
SKILL.md
SKILL.md
 
 
View all files

## Repository files navigation

# icm-architect

An agent skill that designs any process, idea, or problem into anICM workspace(folder structure as agent architecture), or restructures an existing folder, repo, or vault into one. It follows the openAgent Skillsformat, so it works in any agent that readsSKILL.md(Codex, Gemini CLI, Hermes Agent, Claude Code, Cursor, GitHub Copilot and others) and in any model you hand the folder to.

ICM (Interpretable Context Methodology) replaces orchestration code with structure: numbered folders carry sequencing, hierarchy carries context scoping, plain markdown files carry state. One agent, reading the right files at the right moment, does the work of a multi-agent framework, and a person can open any folder and see what state the system is in.

* Paper:Interpretable Context Methodology: Folder Structure as Agent Architecture(Van Clief & McDermott)
* Community:Clief Notes

## What it does

Two modes:

* Build: extracts the structure already present in how you describe your work (the stages, the checks, what's stable vs. per-run), picks a form, and scaffolds the smallest workspace that carries it.
* Restructure: audits an existing folder, classifies every file (catalog / contract / factory / product / dead), finds what points at each one, proposes a migration map for approval, then migrates and validates.

Every ICM is built from three primitives: asequence(numbered steps, each one's output the next one's input), ashelf(a folder of same-shaped files), and acatalog(a small file that points down). The forms are recipes over them:Pipeline,Record library,Knowledge bundle(including one built from transcripts and research, with every quote checked against its source),Context map, andSystem map. They nest.

Every step ends at acheck(a person, a script, or a small model) so a wrong turn is caught before the next step amplifies it. Every result is validated with thewalk test: an agent with no memory must orient, act, and report status from the files alone.

The workspaces it builds are plain folders and markdown withAGENTS.mdas the entry file, the name most agents read by default; tools that look for another name get a one-line pointer to it. Nothing in a workspace depends on one vendor.

## Install

Keep the folder namedicm-architect: a skill's name must match its folder.

Agent

Put the 
icm-architect/
 folder in

Codex

~/.agents/skills/
 (all projects) or 
.agents/skills/
 in a repo

Gemini CLI

~/.gemini/skills/
 or 
~/.agents/skills/
, or install it with 
gemini skills install
 and this repo's Git URL

Hermes Agent

~/.hermes/skills/
, or list 
~/.agents/skills
 under 
skills.external_dirs
 in its config

Claude Code

~/.claude/skills/
 or 
.claude/skills/
 in a project

Claude apps

zip the folder (the folder itself is the zip root) and upload it under Customize → Skills

Cursor, GitHub Copilot and other Agent Skills clients

that client's skills folder

Any other agent or model

give it the folder and say "use this skill", or paste 
SKILL.md
 and then each file it points you to

One copy in~/.agents/skills/serves Codex and Gemini CLI, and Hermes can be pointed at it.

Then ask your agent to "ICM this", "structure this for agents", or "build me a workspace for X".

## What's inside

* SKILL.md: the method. Load it first; it routes to the rest.
* references/: the detail, read only when a step needs it.
* assets/templates/: blank starters a workspace copies.
* scripts/: optional standard-library Python 3 that a workspace copies into_tools/. They check that links and input paths resolve, draw a workspace (or several) as one interactive graph, generate indexes, and check quotes against their sources. An agent without a shell can skip them.

MIT licensed, like the protocol it serves.