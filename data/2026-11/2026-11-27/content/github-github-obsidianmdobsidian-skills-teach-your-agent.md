---
title: 'GitHub - obsidianmd/obsidian-skills: Teach your agent to use Obsidian and open formats including Markdown, Bases, JSON Canvas. · GitHub'
url: https://github.com/obsidianmd/obsidian-skills
site_name: github
content_file: github-github-obsidianmdobsidian-skills-teach-your-agent
fetched_at: '2026-11-27T10:36:12.130003'
original_url: https://github.com/obsidianmd/obsidian-skills
author: obsidianmd
description: Teach your agent to use Obsidian and open formats including Markdown, Bases, JSON Canvas. - obsidianmd/obsidian-skills
---

main
Branches
Tags
Go to file
Code
Open more actions menu

## Latest commit

 

## History

111 Commits
111 Commits

## Folders and files

Name
Name
Last commit message
Last commit date
.agents/
plugins
.agents/
plugins
 
 
.claude-plugin
.claude-plugin
 
 
.cursor-plugin
.cursor-plugin
 
 
.github/
workflows
.github/
workflows
 
 
plugins/
obsidian
plugins/
obsidian
 
 
scripts
scripts
 
 
.gitignore
.gitignore
 
 
LICENSE
LICENSE
 
 
README.md
README.md
 
 
View all files

## Repository files navigation

Agent Skills for use with Obsidian.

These skills follow theAgent Skills specification, so they work with any agent that supports skills, including Claude Code, Claude, ChatGPT, Antigravity, Cursor, GitHub Copilot, Grok Bot, Hermes Agent, Kiro, Muse, OpenCode, andmany more.

## Installation

Obsidian is an official plugin for Claude, ChatGPT, Dots, Cursor, Grok Bot, Hermes, and Kiro. Most other agents can install the skills from GitHub.

### Claude

AddObsidianfrom the official Claude plugin directory.

For the Claude Code CLI use:

claude plugin marketplace add obsidianmd/obsidian-skills
claude plugin install obsidian@obsidian-skills

From within a Claude Code session:

/plugin marketplace add obsidianmd/obsidian-skills
/plugin install obsidian@obsidian-skills

To get new skills later, runclaude plugin update obsidian@obsidian-skills.

### ChatGPT

AddObsidianfrom the ChatGPT plugin directory. The plugin works in ChatGPT, Codex, and Dots.

To install from this repo instead:

codex plugin marketplace add obsidianmd/obsidian-skills

Then install Obsidian from the plugin directory in Codex or the ChatGPT desktop app.

### Antigravity

In the Antigravity CLI, run:

agy plugin install https://github.com/obsidianmd/obsidian-skills

### Grok Bot

OpenObsidian for Grok Botand selectAdd to Grok Bot.

### Muse

Ask Muse to install the skills fromhttps://github.com/obsidianmd/obsidian-skills.

Muse runs in Meta's cloud, so theobsidian-cliskill doesn't work there. If you use Obsidian Headless in Muse, you sign in and sync your vault in Meta's cloud.

### Cursor

InstallObsidianfrom the Cursor Marketplace.

### Hermes Agent

InstallObsidianfrom the Hermes Marketplace, or run:

hermes plugins install obsidian

### Kiro

kiro-cli powers install obsidian

### GitHub Copilot, OpenCode, and other agents

Install withnpx skills, which asks which agents to install into:

npx skills add https://github.com/obsidianmd/obsidian-skills

To install by hand, copy the folders inplugins/obsidian/skills/into your agent's skills folder, e.g.~/.copilot/skills/for GitHub Copilot.

## Release maintenance

Update the plugin version in every manifest with:

./scripts/bump.sh patch

The script also acceptsmajor,minor, or an explicit version like1.1.0.

Gemini CLI installs from the latest GitHub release, so publish a release for each version, tagged with the version number. TheGemini release archiveworkflow then attachesobsidian-gemini.tar.gz, which has real copies of the skills. Don't attach other files to a release, because Gemini CLI only picks a file when there's exactly one; otherwise it falls back to the source archive, which has no Gemini manifest. To build the archive locally, run./scripts/package-gemini.sh.

## Skills

Skill

Description

obsidian-markdown

Create and edit 
Obsidian Flavored Markdown
 (
.md
) with wikilinks, embeds, callouts, properties, and other Obsidian-specific syntax

obsidian-bases

Create and edit 
Obsidian Bases
 (
.base
) with views, filters, formulas, and summaries

json-canvas

Create and edit 
JSON Canvas
 files (
.canvas
) with nodes, edges, groups, and connections

obsidian-cli

Interact with Obsidian vaults via the 
Obsidian CLI
 including plugin and theme development

obsidian-headless

Sync and publish vaults from the command line with 
Obsidian Headless
, without the desktop app

defuddle

Extract clean markdown from web pages using 
Defuddle
, removing clutter to save tokens

knap

Render Markdown templates from JSON or CSV data using 
Knap
, including batch file generation