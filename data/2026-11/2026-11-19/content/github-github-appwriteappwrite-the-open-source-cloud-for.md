---
title: 'GitHub - appwrite/appwrite: The open-source cloud for agents & devs. Including Auth, Databases, Storage, Functions, Messaging, Hosting, Realtime, WAF and more · GitHub'
url: https://github.com/appwrite/appwrite
site_name: github
content_file: github-github-appwriteappwrite-the-open-source-cloud-for
fetched_at: '2026-11-19T00:41:46.790689'
original_url: https://github.com/appwrite/appwrite
author: appwrite
description: The open-source cloud for agents & devs. Including Auth, Databases, Storage, Functions, Messaging, Hosting, Realtime, WAF and more - appwrite/appwrite
---

main
Branches
Tags
Go to file
Code
Open more actions menu

## Latest commit

 

## History

62,045 Commits
62,045 Commits

## Folders and files

Name
Name
Last commit message
Last commit date
.cargo
.cargo
 
 
.github
.github
 
 
.semgrep
.semgrep
 
 
app
app
 
 
apps
apps
 
 
bin
bin
 
 
crates
crates
 
 
dev
dev
 
 
docker
docker
 
 
docs
docs
 
 
packages
packages
 
 
public
public
 
 
rfc
rfc
 
 
src
src
 
 
tests
tests
 
 
.coderabbit.yaml
.coderabbit.yaml
 
 
.dockerignore
.dockerignore
 
 
.env
.env
 
 
.gitattributes
.gitattributes
 
 
.gitignore
.gitignore
 
 
.gitpod.yml
.gitpod.yml
 
 
AGENTS.md
AGENTS.md
 
 
CHANGES.md
CHANGES.md
 
 
CLAUDE.md
CLAUDE.md
 
 
CONTRIBUTING.md
CONTRIBUTING.md
 
 
Cargo.lock
Cargo.lock
 
 
Cargo.toml
Cargo.toml
 
 
Dockerfile
Dockerfile
 
 
LICENSE
LICENSE
 
 
README-CN.md
README-CN.md
 
 
README.md
README.md
 
 
SECURITY.md
SECURITY.md
 
 
bun.lock
bun.lock
 
 
clickhouse-config.xml
clickhouse-config.xml
 
 
clickhouse-init.sh
clickhouse-init.sh
 
 
composer.json
composer.json
 
 
composer.lock
composer.lock
 
 
docker-compose.override.yml
docker-compose.override.yml
 
 
docker-compose.separate.yml
docker-compose.separate.yml
 
 
docker-compose.yml
docker-compose.yml
 
 
mongo-entrypoint.sh
mongo-entrypoint.sh
 
 
mongo-init.js
mongo-init.js
 
 
mongo-keyfile
mongo-keyfile
 
 
osv-scanner.toml
osv-scanner.toml
 
 
package-lock.json
package-lock.json
 
 
package.json
package.json
 
 
phpstan-deadcode.neon
phpstan-deadcode.neon
 
 
phpstan.neon
phpstan.neon
 
 
phpunit.xml
phpunit.xml
 
 
pint.json
pint.json
 
 
renovate.json
renovate.json
 
 
rustfmt.toml
rustfmt.toml
 
 
View all files

## Repository files navigation

# Appwrite

The open-source cloud for agents and developers. Appwrite is an MCP and agent-first platform for building and scaling apps. Give your agents Auth, Databases, Storage, Functions, Messaging, Realtime, and Hosting, all in one place.

English |简体中文

Appwrite is an MCP and agent-first, open-source platform for building and scaling apps. MCP is included, so coding agents can operate on a live Appwrite project. Appwrite is available as a managed cloud platform and can also be self-hosted on infrastructure you control.

It is designed for the AI agents in your workflow as well as for developers. Connect Cursor, Claude Code, Codex, and other agents through the hosted MCP server, or integrate an SDK into your app. Modular products stay unified from the first prototype to production scale.

Find out more athttps://appwrite.io.

Table of Contents:

* Products
* Installation & Setup
* Self-HostingUnixWindowsCMDPowerShellDocker API version mismatchUpgrade from an Older Version
* Unix
* WindowsCMDPowerShell
* CMD
* PowerShell
* Docker API version mismatch
* Upgrade from an Older Version
* One-Click Setups
* Getting StartedAgentsSDKsClientServer
* Agents
* SDKsClientServer
* Client
* Server
* Architecture
* Contributing
* Security
* Follow Us
* License

## Products

* Appwrite Auth- Authenticate users securely with email, SMS, OAuth, anonymous sessions, and magic URLs.
* Appwrite Databases- Model, query, and scale with Appwrite databases or managed PostgreSQL and MySQL, so you can match your use case and team needs.
* Appwrite Storage- Store files with compression, encryption, image transformations, and access control.
* Appwrite Functions- Deploy serverless functions with secure isolated runtimes and event-driven execution.
* Appwrite Sites- Deploy static, SSR, and CSR frontends from Git with instant previews and Appwrite behind them.
* Appwrite Messaging- Send email, SMS, and push notifications through a unified messaging service.
* Appwrite Firewall- Protect apps with traffic rules, abuse controls, and edge security for every project.
* Appwrite Realtime- Subscribe and react to events across your project as they happen.
* Appwrite MCP- Connect agents to your Appwrite project, APIs, and docs. MCP is included on Cloud, with no local install required.

## Installation & Setup

The easiest way to get started with Appwrite is bysigning up for Appwrite Cloud. Cloud includes aFree planso you can start building immediately, with paid plans when you need to scale.

## Self-Hosting

Appwrite was designed from the ground up with self-hosting in mind. You can install and run Appwrite on any operating system that can run aDocker CLI. Running your server is as easy as running one command from your terminal.

Before running the installation command, make sure you haveDockerinstalled on your machine. The setup wizard listens on port20080and is published on localhost only. It also prints a one-time installer secret to STDOUT — open the printed URL (or sendx-appwrite-installer-secret) to complete setup. For a remote host, SSH-tunnel to127.0.0.1:20080rather than publishing the port on all interfaces.

### Unix

docker run -it --rm \
 --publish 127.0.0.1:20080:20080 \
 --volume /var/run/docker.sock:/var/run/docker.sock \
 --volume 
"
$(
pwd
)
"
/appwrite:/usr/src/code/appwrite:rw \
 --entrypoint=
"
install
"
 \
 appwrite/appwrite:2.7.2

### Windows

#### CMD

docker run -it --rm 
^

 --publish 127.0.0.1:20080:20080 
^

 --volume //var/run/docker.sock:/var/run/docker.sock 
^

 --volume 
"
%cd%
"
/appwrite:/usr/src/code/appwrite:rw 
^

 --entrypoint=
"
install
"
 
^

 appwrite/appwrite:2.7.2

#### PowerShell

docker run 
-
it 
--
rm 
`

 
--
publish 
127.0
.
0.1
:
20080
:
20080
 
`

 
--
volume 
/
var
/
run
/
docker.sock:
/
var
/
run
/
docker.sock 
`

 
--
volume 
${pwd}
/
appwrite:
/
usr
/
src
/
code
/
appwrite:rw 
`

 
--
entrypoint
=
"
install
"
 
`

 appwrite
/
appwrite:
2.7
.
2

Once the installer is running, open the URL printed in the terminal (it includes a one-time secret) to complete the setup wizard. After installation, go tohttp://localhostto access the Appwrite console from your browser. Please note that on non-Linux native hosts, the server might take a few minutes to start after completing the installation.

### Docker API version mismatch

If install or upgrade fails with an error likeclient version 1.52 is too new. Maximum supported API version is 1.42, the Docker CLI inside the Appwrite image is newer than your host Docker Engine. PassDOCKER_API_VERSIONset to the maximum API version from the error (or upgrade Docker on the host):

docker run -it --rm \
 --env DOCKER_API_VERSION=1.42 \
 --publish 127.0.0.1:20080:20080 \
 --volume /var/run/docker.sock:/var/run/docker.sock \
 --volume 
"
$(
pwd
)
"
/appwrite:/usr/src/code/appwrite:rw \
 --entrypoint=
"
install
"
 \
 appwrite/appwrite:2.7.2

Use the same--env DOCKER_API_VERSION=...flag with--entrypoint="upgrade"when upgrading.

For advanced production and custom installation, check out our Dockerenvironment variablesdocs. You can also use our publicdocker-compose.ymland.envfiles to manually set up an environment.

### Upgrade from an Older Version

If you are upgrading your Appwrite server from an older version, you should use the Appwrite migration tool once your setup is completed. For more information regarding this, check out themigration instructions.

## One-Click Setups

In addition to running Appwrite locally, you can launch Appwrite using a pre-configured marketplace app for instant setup.

Choose from one of the providers below:

DigitalOcean

Gitpod

Akamai Compute

AWS Marketplace

For custom deployments on a cloud provider or PaaS, see the guides forAWS,DigitalOcean,Google Cloud,Azure,Coolify, andDokploy.

## Getting Started

Getting started with Appwrite is as easy as creating a new project, connecting an agent, or integrating an SDK into your code. You can start from a prompt, a quick start tutorial, or the hosted MCP server.

### Agents

Designed for the AI agents in your workflow. Query a database, chart traffic, or ship a change: your agent does it on a live Appwrite project. The hosted MCP server uses OAuth, so you do not need to create or manage API keys. For a self-hosted instance, use thelocal MCP serverinstead.

Add the remote server to Cursor, Claude Code, Codex, VS Code, and other MCP clients:

{
 
"mcpServers"
: {
 
"appwrite"
: {
 
"url"
: 
"
https://mcp.appwrite.io/
"

 }
 }
}

You can alsoadd the MCP server to Cursorin one click.

Install language-specificagent skillsso models generate correct SDK calls:

npx skills add appwrite/agent-skills

Browsequick start prompts, generate anAGENTS.mdfile for your repo, or see theAI tooling docsfor IDE and vibe coding setup.

Getting started with your platform of choice is also covered in the tutorials below.

Platform

Technology

Web app

Quick start for Web

Quick start for Next.js

Quick start for React

Quick start for Vue.js

Quick start for Nuxt

Quick start for SvelteKit

Quick start for Astro

Quick start for TanStack Start

Quick start for Refine

Quick start for Angular

Mobile and Native

Quick start for React Native

Quick start for Flutter

Quick start for Apple

Quick start for Android

Server

Quick start for Node.js

Quick start for Python

Quick start for .NET

Quick start for Dart

Quick start for Ruby

Quick start for Deno

Quick start for PHP

Quick start for Kotlin

Quick start for Swift

Quick start for Go

Quick start for Rust

### SDKs

Below is a list of currently supported platforms and languages. If you would like to help us add support to your platform of choice, you can go over to ourSDK Generatorproject and view ourcontribution guide.

#### Client

* ✅Web
* ✅Flutter
* ✅Apple
* ✅Android
* ✅React Native
* ✅Unity

#### Server

* ✅Node.js
* ✅Python
* ✅Dart
* ✅PHP
* ✅Ruby
* ✅.NET
* ✅Go
* ✅Swift
* ✅Kotlin
* ✅Rust

Looking for more SDKs? - Help us by contributing a pull request to ourSDK Generator!

## Architecture

flowchart TB
 Console & Flutter & iOS & Android & Web & Agents & MCP & CLI & SDKs & Terraform --> Appwrite
 Appwrite --> REST & Realtime & GraphQL & S3
 REST & Realtime & GraphQL & S3 --> securityLayer[Security layer]
 securityLayer --> services
 subgraph services [Services]
 Auth
 Databases
 Functions
 Sites
 Messaging
 Storage
 Avatars
 Locale
 end
 services --> Executor & Queue & Cache & Browser & SMTP & Embeddings
 Cache --> Database
 Queue --> Workers
 Executor --> openRuntimes[Open Runtimes]

 
Loading

Appwrite uses a hybrid monolithic-microservice architecture that was designed for easy scaling and delegation of responsibilities. In addition, Appwrite supports multiple APIs, such as REST, WebSocket, and GraphQL to allow you to interact with your resources by leveraging your existing knowledge and protocols of choice.

The Appwrite API layer was designed to be extremely fast by leveraging in-memory caching and delegating any heavy-lifting tasks to the Appwrite background workers. The background workers also allow you to precisely control your compute capacity and costs using a message queue to handle the load. You can learn more about our architecture inAGENTS.md.

## Contributing

All code contributions, including those of people having commit access, must go through a pull request and be approved by a core developer before being merged. This is to ensure a proper review of all the code.

We truly ❤️ pull requests! If you wish to help, you can learn more about how you can contribute to this project in thecontribution guide.

## Security

Please seeSECURITY.mdfor how to report a vulnerability. Do not open a public GitHub issue for security reports.

## Follow Us

Join our growing community around the world! Read theBlog, or follow us onDiscord,GitHub,X,LinkedIn,YouTube,daily.dev,Bluesky,TikTok, andInstagram.

## License

This repository is available under theBSD 3-Clause License.