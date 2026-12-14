---
title: 'GitHub - abhinavxd/libredesk: Open-source, self-hosted customer support desk in a single binary. A lightweight alternative to Intercom, Zendesk, Chatwoot. · GitHub'
url: https://github.com/abhinavxd/libredesk
site_name: github
content_file: github-github-abhinavxdlibredesk-open-source-self-hosted
fetched_at: '2026-12-14T06:01:08.913725'
original_url: https://github.com/abhinavxd/libredesk
author: abhinavxd
description: Open-source, self-hosted customer support desk in a single binary. A lightweight alternative to Intercom, Zendesk, Chatwoot. - abhinavxd/libredesk
---

main
Branches
Tags
Go to file
Code
Open more actions menu

## Latest commit

 

## History

2,951 Commits
2,951 Commits

## Folders and files

Name
Name
Last commit message
Last commit date
.github
.github
 
 
cmd
cmd
 
 
frontend
frontend
 
 
i18n
i18n
 
 
internal
internal
 
 
scripts
scripts
 
 
static
static
 
 
.gitattributes
.gitattributes
 
 
.gitignore
.gitignore
 
 
.goreleaser.yaml
.goreleaser.yaml
 
 
CONTRIBUTING.md
CONTRIBUTING.md
 
 
Dockerfile
Dockerfile
 
 
LICENSE
LICENSE
 
 
Makefile
Makefile
 
 
README.md
README.md
 
 
ROADMAP.md
ROADMAP.md
 
 
SECURITY.md
SECURITY.md
 
 
VERSION
VERSION
 
 
config.sample.toml
config.sample.toml
 
 
docker-compose.yml
docker-compose.yml
 
 
go.mod
go.mod
 
 
go.sum
go.sum
 
 
schema.sql
schema.sql
 
 
View all files

## Repository files navigation

Open source, self-hosted customer support software for email, live chat, and WhatsApp. Distributed as a single binary.

Visitlibredesk.iofor more info. Check out thelive demo.

## Features

### Inbox and channels

* Shared inbox:Handle email, live chat, and WhatsApp conversations in one place.
* Live chat:Add a real-time chat widget to your website.
* WhatsApp:Connect a number through the Meta Cloud API.
* Inbox organization:Use teams, tags, custom statuses, custom attributes, snoozing, and search.

### Help center and AI

* Help center:Publish a searchable, multilingual knowledge base.
* AI assistant:Answer live chat questions using your knowledge base and hand conversations to an agent when needed.
* Agent copilot:Draft replies, summarize conversations, and find answers without leaving the inbox.

### Workflow and reporting

* Automations:Tag, assign, and route conversations using rules you define.
* Macros:Send saved replies and apply conversation actions in one step.
* Auto assignment:Distribute incoming conversations by agent capacity or your own criteria.
* SLA management:Set response targets and get notified about conversations at risk of breaching them.
* CSAT and analytics:Collect customer ratings and track response times, resolution rates, and agent activity.

### Administration and integrations

* Permissions and SSO:Create roles with per-action permissions and sign in through Google, Microsoft, or another OIDC provider.
* Activity logs:Review actions performed by agents and admins.
* API and webhooks:Connect LibreDesk to other systems and workflows.

Seelibredesk.iofor the full feature set, or try thelive demo.

## Installation

### Railway (1-click deploy)

The fastest way to get a libredesk instance running. Railway provisions the app, Postgres, and Redis for you.

### Docker

The latest image is available on DockerHub atlibredesk/libredesk:latest

#
 Download the compose file and sample config file in the current directory.

curl -LO https://github.com/abhinavxd/libredesk/raw/main/docker-compose.yml
curl -LO https://github.com/abhinavxd/libredesk/raw/main/config.sample.toml

#
 Copy the config.sample.toml to config.toml and edit it as needed.

cp config.sample.toml config.toml

#
 Run the services in the background.

docker compose up -d

#
 Setting System user password.

docker 
exec
 -it libredesk_app ./libredesk --set-system-user-password

Go tohttp://localhost:9000and login with usernameSystemand the password you set using the--set-system-user-passwordcommand.

Seeinstallation docs

### Binary

* Download thelatest releaseand extract the libredesk binary.
* Edit config.toml as needed.
* ./libredesk --installto setup the Postgres DB.
* Run./libredesk --set-system-user-passwordto set the password for the System user.
* Run./libredeskand visithttp://localhost:9000and login with emailSystemand the password you set using the --set-system-user-password command.

Seeinstallation docs

## Developers

* If you are interested in contributing,please readCONTRIBUTING.mdfirst.
* For local development and setup, refer to thedeveloper setup.
* For planned features and project direction, seeROADMAP.md.

The backend is written in Go and the frontend is Vue.js 3 with Shadcn UI.

## Translators

You can help translate libredesk into your language onCrowdin.