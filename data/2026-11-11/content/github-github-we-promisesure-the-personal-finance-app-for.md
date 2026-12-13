---
title: 'GitHub - we-promise/sure: The personal finance app for everyone (by everyone) · GitHub'
url: https://github.com/we-promise/sure
site_name: github
content_file: github-github-we-promisesure-the-personal-finance-app-for
fetched_at: '2026-11-11T06:01:43.386586'
original_url: https://github.com/we-promise/sure
author: we-promise
description: The personal finance app for everyone (by everyone) - we-promise/sure
---

main
Branches
Tags
Go to file
Code
Open more actions menu

## Latest commit

 

## History

4,081 Commits
4,081 Commits

## Folders and files

Name
Name
Last commit message
Last commit date
.cursor/
rules
.cursor/
rules
 
 
.devcontainer
.devcontainer
 
 
.gemini
.gemini
 
 
.github
.github
 
 
.junie
.junie
 
 
app
app
 
 
bin
bin
 
 
charts/
sure
charts/
sure
 
 
config
config
 
 
db
db
 
 
design/
tokens
design/
tokens
 
 
desktop
desktop
 
 
docs
docs
 
 
lib
lib
 
 
log
log
 
 
mobile
mobile
 
 
public
public
 
 
spec
spec
 
 
storage
storage
 
 
test
test
 
 
tmp
tmp
 
 
vendor
vendor
 
 
.coderabbit.yaml
.coderabbit.yaml
 
 
.dockerignore
.dockerignore
 
 
.editorconfig
.editorconfig
 
 
.env.example
.env.example
 
 
.env.local.example
.env.local.example
 
 
.env.test.example
.env.test.example
 
 
.erb_lint.yml
.erb_lint.yml
 
 
.gitattributes
.gitattributes
 
 
.gitignore
.gitignore
 
 
.rspec
.rspec
 
 
.rubocop.yml
.rubocop.yml
 
 
.ruby-version
.ruby-version
 
 
AGENTS.md
AGENTS.md
 
 
CLAUDE.md
CLAUDE.md
 
 
CONTRIBUTING.md
CONTRIBUTING.md
 
 
Dockerfile
Dockerfile
 
 
Gemfile
Gemfile
 
 
Gemfile.lock
Gemfile.lock
 
 
LICENSE
LICENSE
 
 
Procfile.dev
Procfile.dev
 
 
README.md
README.md
 
 
Rakefile
Rakefile
 
 
SECURITY.md
SECURITY.md
 
 
biome.json
biome.json
 
 
compose.example.ai.yml
compose.example.ai.yml
 
 
compose.example.yml
compose.example.yml
 
 
config.ru
config.ru
 
 
package-lock.json
package-lock.json
 
 
package.json
package.json
 
 
perf.rake
perf.rake
 
 
pipelock.example.yaml
pipelock.example.yaml
 
 
View all files

## Repository files navigation

Deutsch|Español|Français|日本語|한국어|Português|Русский|中文

# Sure: The personal finance app for everyone

Get
involved:Discord•Website•Issues

Important

This repository is a community fork of the now-abandoned Maybe Finance project.Learn more in theirfinal releasedoc.

## Backstory

TheMaybe Finance(archived/abandoned repo) team spent most of 2021–2022 building a full-featured personal finance and wealth management app. It even included an “Ask an Advisor” feature that connected users with a real CFP/CFA — all included with your subscription.

The business end of things didn't work out, and so they stopped developing the app in mid-2023.

After spending nearly $1 million on development (employees, contractors, data providers, infra, etc.), the team open-sourced the app. Their goal was to let users self-host it for free — and eventually launch a hosted version for a small fee.

They actually did launch that hosted version … briefly.

That also didn’t work out — at least not as a sustainable B2C business — so now here we are: hosting a community-maintained fork to keep the codebase alive and see where this can go next.

Join us!

## Hosting Sure

Sure is a fully working personal finance app that can beself hosted with Docker.
Sure can be accessed from a browser, the macOS desktop app, the mobile app, API
clients, and LLM agents. SeeSure Clientsfor an overview.

## Forking and Attribution

This repo is a community fork of the archived Maybe Finance repo.
You’re free to fork it under the AGPLv3 license — but we’d love it if you stuck around and contributed here instead.

To stay compliant and avoid trademark issues:

* Be sure to include the originalAGPLv3 licenseand clearly state in your README that your fork is based on Maybe Finance but isnot affiliated with or endorsed byMaybe Finance Inc.
* "Maybe" is a trademark of Maybe Finance Inc. and therefore, use of it is NOT allowed in forked repositories (or the logo)

## Performance Issues

With data-heavy apps, inevitably, there are performance issues. We've set up a public dashboard showing the problematic requests seen on the demo site, along with the stacktraces to help debug them.

https://www.skylight.io/app/applications/s6PEZSKwcklL/recent/6h/endpoints

Any contributions that help improve performance are very much welcome.

## Local Development Setup

If you are trying toself-hostthe app,read this guide to get started.

The instructions below are for developers to get started with contributing to the app.

### Requirements

* See.ruby-versionfile for required Ruby version
* PostgreSQL >9.3 (latest stable version recommended)
* Redis > 5.4 (latest stable version recommended)

### Getting Started

cd
 sure
cp .env.local.example .env.local
bin/setup
bin/dev

#
 Optionally, load demo data

rake demo_data:default

Visithttp://localhost:3000to view the app.

If you loaded the optional demo data, log in with these credentials:

* Email:user@example.com
* Password:Password1!

For further instructions, see guides below.

### Setup Guides

* Mac dev setup
* Linux dev setup
* Windows dev setup
* Dev containers - visitthis guide

### One-click Install

Render expects each button target branch to have arender.yamlat the repository root. The branch-ready Blueprint files live inbranches/<branch-name>/render.yamlin a separate repo and can be copied to each corresponding branch root.

Option

What it deploys

latest

stable

Sure - No AI

Sure web, Sidekiq worker, Render Postgres, and Render Key Value. AI tokens are intentionally blank.

Sure - Simple AI

Sure with OpenAI-backed AI settings, pgvector-ready Postgres, Sidekiq, and Render Key Value. Render prompts for the OpenAI token.

Sure - External AI

Sure with external assistant settings plus AlphaClaw, which manages the OpenClaw gateway on Render.

## License and Trademarks

Maybe and Sure are both distributed under
anAGPLv3 license.

* "Maybe" is a trademark of Maybe Finance, Inc.
* "Sure" is not, and refers to this community fork.