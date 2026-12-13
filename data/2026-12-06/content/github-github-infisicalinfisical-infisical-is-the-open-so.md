---
title: 'GitHub - Infisical/infisical: Infisical is the open-source platform for securing secrets, certificates, access, and AI Agents. · GitHub'
url: https://github.com/Infisical/infisical
site_name: github
content_file: github-github-infisicalinfisical-infisical-is-the-open-so
fetched_at: '2026-12-06T00:07:55.262365'
original_url: https://github.com/Infisical/infisical
author: Infisical
description: Infisical is the open-source platform for securing secrets, certificates, access, and AI Agents. - Infisical/infisical
---

main
Branches
Tags
Go to file
Code
Open more actions menu

## Latest commit

 

## History

34,458 Commits
34,458 Commits

## Folders and files

Name
Name
Last commit message
Last commit date
.agents/
skills
.agents/
skills
 
 
.github
.github
 
 
.greptile
.greptile
 
 
.husky
.husky
 
 
.zed
.zed
 
 
backend
backend
 
 
cloudformation
cloudformation
 
 
docker-swarm
docker-swarm
 
 
docker
docker
 
 
docs
docs
 
 
e2e
e2e
 
 
frontend
frontend
 
 
helm-charts
helm-charts
 
 
img
img
 
 
nginx
nginx
 
 
sink
sink
 
 
tests
tests
 
 
upgrade-impact
upgrade-impact
 
 
wasm/
ironrdp-decoder
wasm/
ironrdp-decoder
 
 
.dockerignore
.dockerignore
 
 
.env.dev.example
.env.dev.example
 
 
.env.example
.env.example
 
 
.env.migration.example
.env.migration.example
 
 
.env.test.example
.env.test.example
 
 
.envrc
.envrc
 
 
.gitignore
.gitignore
 
 
.infisicalignore
.infisicalignore
 
 
.nvmrc
.nvmrc
 
 
AGENTS.md
AGENTS.md
 
 
ANALYTICS.md
ANALYTICS.md
 
 
CLAUDE.md
CLAUDE.md
 
 
CODE_OF_CONDUCT.md
CODE_OF_CONDUCT.md
 
 
CONTRIBUTING.md
CONTRIBUTING.md
 
 
DESIGN.md
DESIGN.md
 
 
Dockerfile.fips.standalone-infisical
Dockerfile.fips.standalone-infisical
 
 
Dockerfile.standalone-infisical
Dockerfile.standalone-infisical
 
 
LICENSE
LICENSE
 
 
Makefile
Makefile
 
 
README.md
README.md
 
 
SECURITY.md
SECURITY.md
 
 
build-versions.env
build-versions.env
 
 
ct.yaml
ct.yaml
 
 
cypress.config.js
cypress.config.js
 
 
docker-compose.dev-read-replica.yml
docker-compose.dev-read-replica.yml
 
 
docker-compose.dev.yml
docker-compose.dev.yml
 
 
docker-compose.e2e-dbs.yml
docker-compose.e2e-dbs.yml
 
 
docker-compose.prod.yml
docker-compose.prod.yml
 
 
docker-compose.test.yml
docker-compose.test.yml
 
 
flake.lock
flake.lock
 
 
flake.nix
flake.nix
 
 
otel-collector-config.yaml
otel-collector-config.yaml
 
 
package-lock.json
package-lock.json
 
 
package.json
package.json
 
 
prometheus.dev.yml
prometheus.dev.yml
 
 
render.yaml
render.yaml
 
 
servers.json
servers.json
 
 
sso.md
sso.md
 
 
standalone-entrypoint.sh
standalone-entrypoint.sh
 
 
View all files

## Repository files navigation

The open-source security infrastructure platform: Manage secrets, certificates, keys, privileged access, and AI agent access in one platform.

#### Community|Infisical Cloud|Self-Hosting|Docs|Website|X|Hiring (Remote/SF)

## Introduction

Infisicalis the open source security infrastructure platform that teams use for secrets, certificates, privileged access management, and AI agent access.

We're on a mission to make security tooling more accessible to everyone, not just security teams, and that means redesigning the entire developer experience from ground up.

## Features

### Secrets Management

Centralize your application secrets and configuration across every environment, with versioning, rotation, and leak prevention built in.

* Dashboard: Manage secrets across projects and environments (e.g. development, production, etc.) through a user-friendly interface.
* Secret Syncs: Sync secrets to platforms likeGitHub,Vercel,AWS, and use tools likeTerraform,Ansible, and more.
* Secret versioningandPoint-in-Time Recovery: Keep track of every secret and project state; roll back when needed.
* Secret Rotation: Rotate secrets at regular intervals for services likePostgreSQL,MySQL,AWS IAM, and more.
* Dynamic Secrets: Generate ephemeral secrets on-demand for services likePostgreSQL,MySQL,RabbitMQ, and more.
* Secret Sharing: Share a secret with anyone through a link that expires after a set time or number of views.
* Infisical Kubernetes Operator: Deliver secrets to your Kubernetes workloads and automatically reload deployments.
* Infisical Agent: Inject secrets into applications without modifying any code logic.
* Honey Tokens: Plant decoy credentials alongside your real secrets, and get an alert as soon as someone tries to use them.

### Secret Scanning

Find secrets that were committed to your code, and block commits that add new ones.

* Repository Scanning: Scan the full history of yourGitHub,GitLab, andBitbucketrepositories and each new push, then review thefindingsin Infisical.
* Local Scanning: Scan files, directories, and git history from the CLI, and install apre-commit hookthat blocks any commit containing a secret.

### Certificate Management

Issue, track, and renew X.509 certificates from internal or external CAs, and sign software artifacts.

* Internal CA: Create and manage a private CA hierarchy directly within Infisical.
* External CA: Integrate with third-party certificate authorities such as Let’s Encrypt, DigiCert, Microsoft AD CS, and more to leverage existing PKI infrastructure or issue publicly trusted certificates.
* Certificate Lifecycle Management: Create certificateprofilesandpoliciesto control how certificates are issued, includingenrollment methodssuch as API, ACME, EST, or SCEP. Manage the full lifecycle from issuance to renewal andrevocationwith CRL and inventory tracking.
* Certificate Discovery: Scan your network to find certificates and track them in Infisical.
* Certificate Syncs: Sync certificates to external platforms likeAWS Certificate ManagerandAzure Key Vault.
* Alerting: Get notified when certificates are issued, renewed, revoked, or about to expire.
* Code Signing: Sign software artifacts like containers, installers, and packages with managed code-signing certificates, central approval, and a full audit trail.

### Infisical Key Management System (KMS)

Keep cryptographic keys in Infisical and use them through the API, so your applications never hold the keys.

* Cryptographic Keys: Create keys in the Infisical UI or through the API, thenrotate,import, and exportthem.
* Cryptographic Operations:Encrypt and decryptdata,sign data and verify signatures, andgenerate and verify MACs.
* KMIP: Let storage arrays, databases, and other KMIP clients manage their keys in Infisical.
* Integrations: Use your keys forKubernetes encryption at restandSigstore Cosignsigning.

### Privileged Access Management (PAM)

Manage and secure access to critical infrastructure like databases and servers with policy-based controls, approvals, and full session visibility.

* Privileged Access Management: Decouple user identity from infrastructure credentials. Users authenticate with their SSO identity while Infisical brokers just-in-time access to resources likePostgreSQL,SSH servers,Kubernetes,Active Directory, and more.
* Session Recording: Capture and replay privileged sessions for audit and compliance.
* Credential Rotation: Rotate the passwords of your PAM accounts on a fixed schedule.
* Web Access: Connect from the browser to SSH servers, Windows servers over RDP, and databases such as PostgreSQL, MySQL, and Redis.
* Access Requests: Require approval before a member can use a sensitive account.
* Discovery: Scan Active Directory, databases, and Unix servers for privileged accounts and import them into PAM.

### Agent Vault

Give AI agents access to the APIs they call, like LLM providers, GitHub, and Slack, without ever handing them a real credential.

* Agent Vault: Agents send requests through a proxy that attaches the real credential at the network boundary, so a prompt-injected agent has no secret to leak. Works with any agent, includingClaude Code,Codex,OpenCode, andagents you build yourself.
* Access Bundles: Group theservicesan agent can call, each with its host, authentication method, and credential.
* Sessions: Issue time-bound grants scoped to one access bundle, from theCLIfor cron jobs, containers, and CI, or from theAPIfor each run of your own code.
* Session Logs: Keep an encrypted record of every request an agent makes, stored in your own Amazon S3 bucket.

### General Platform

Capabilities that span every Infisical product.

* User Authentication: Sign users in withSSOorLDAP, and provision them withSCIM.
* Machine Authentication Methods: Authenticate machine identities with Infisical using a cloud-native or platform agnostic authentication method (Kubernetes Auth,GCP Auth,Azure Auth,AWS Auth,OIDC Auth,Universal Auth).
* Access Controls: Define advanced authorization controls for users and machine identities withRBAC,additional privileges,temporary access,access requests,approval workflows, and more.
* Audit logs: Track every action taken on the platform, with optionalaudit log streamingto external logging providers.
* Gateway: Securely reach private network resources from Infisical without opening inbound connections to your environment.
* Self-hosting: Deploy Infisical on-prem or cloud with ease; keep data on your own infrastructure.
* Infisical SDK: Interact with Infisical via client SDKs (Node,Python,Go,Ruby,Java,.NET,PHP,Rust,C++).
* Infisical CLI: Interact with Infisical via CLI; useful for injecting secrets into local development and CI/CD pipelines.
* Infisical API: Interact with Infisical via API.

## Getting started

Check out theQuickstart Guides

Use Infisical Cloud

Deploy Infisical on premise

The fastest and most reliable way to 
 get started with Infisical is signing up 
 for free to 
Infisical Cloud
.

 View all 
deployment options
 
 Already self-hosting? Plan version upgrades with the 
Infisical Upgrade Tool
.

### Run Infisical locally

To set up and run Infisical locally, make sure you haveGitandDockerinstalled on your system.

Linux/macOS:

git clone https://github.com/Infisical/infisical && cd "$(basename $_ .git)" && cp .env.example .env && docker compose -f docker-compose.prod.yml up

Windows (Command Prompt):

git clone https://github.com/Infisical/infisical && cd infisical && copy .env.example .env && docker compose -f docker-compose.prod.yml up

Once running, create an account athttp://localhost:80.

Contributing?Check out our guide to see how toget started.

### Scan and prevent secret leaks

With theInfisical CLI, you canscan for 140+ secret typesin your files, directories, and git repositories.

To scan your full git history, run:

infisical scan --verbose

To block any commit that contains a secret, install a pre-commit hook:

infisical scan install --pre-commit-hook

To scan every push to your GitHub, GitLab, and Bitbucket repositories, seeSecret Scanning.

## Open-source vs. paid

This repo is available under theMIT expat license, with the exception of theeedirectories, which contain premium enterprise features requiring an Infisical license.

If you are interested in managed Infisical Cloud or self-hosted Enterprise Offering, take a look atour websiteorbook a meeting with us.

## Security

Please do not file GitHub issues or post on our public forum for security vulnerabilities, as they are public!

Infisical takes security issues very seriously. If you have any concerns about Infisical or believe you have uncovered a vulnerability, please report it privately through our vulnerability disclosure policy athttps://infisical.com/vulnerability-disclosure. Scope, safe harbour and disclosure terms are all set out there. See alsoSECURITY.md.

Please report any security problems to us before disclosing them publicly. For compliance documentation and security questionnaires, usesecurity@infisical.cominstead.

## Contributing

Whether it's big or small, we love contributions. Check out our guide to see how toget started.

Not sure where to get started? You can:

* Join ourcommunity, and ask us any questions there.

## We are hiring!

If you're reading this, there is a strong chance you like the products we created.

You might also make a great addition to our team. We're growing fast and would love for you tojoin us.