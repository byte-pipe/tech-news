---
title: 'GitHub - n8n-io/nod: Open source personal agent with its own computer. It chases invoices, preps your calls and cancels trials on real websites, and asks before it acts. Runs on your machine with the model you choose. By n8n. · GitHub'
url: https://github.com/n8n-io/nod
site_name: github
content_file: github-github-n8n-ionod-open-source-personal-agent-with-i
fetched_at: '2026-11-26T06:00:15.706847'
original_url: https://github.com/n8n-io/nod
author: n8n-io
description: Open source personal agent with its own computer. It chases invoices, preps your calls and cancels trials on real websites, and asks before it acts. Runs on your machine with the model you choose. By n8n. - n8n-io/nod
---

main
Branches
Tags
Go to file
Code
Open more actions menu

## Latest commit

 

## History

1,714 Commits
1,714 Commits

## Folders and files

Name
Name
Last commit message
Last commit date
.agents/
skills/
create-nod-app
.agents/
skills/
create-nod-app
 
 
.claude/
skills/
feature-video
.claude/
skills/
feature-video
 
 
.github
.github
 
 
deployment
deployment
 
 
desktop
desktop
 
 
docs
docs
 
 
evals
evals
 
 
patches
patches
 
 
public
public
 
 
scripts
scripts
 
 
src
src
 
 
tests
tests
 
 
.bestpractices.json
.bestpractices.json
 
 
.dockerignore
.dockerignore
 
 
.env.example
.env.example
 
 
.gitattributes
.gitattributes
 
 
.gitignore
.gitignore
 
 
.gitleaks.toml
.gitleaks.toml
 
 
.oxlintrc.json
.oxlintrc.json
 
 
.prettierignore
.prettierignore
 
 
.prettierrc.json
.prettierrc.json
 
 
AGENTS.md
AGENTS.md
 
 
CODE_OF_CONDUCT.md
CODE_OF_CONDUCT.md
 
 
CONTRIBUTING.md
CONTRIBUTING.md
 
 
Dockerfile.browser
Dockerfile.browser
 
 
Dockerfile.workspace
Dockerfile.workspace
 
 
LICENSE
LICENSE
 
 
NOTICE
NOTICE
 
 
README.md
README.md
 
 
SECURITY.md
SECURITY.md
 
 
compose.yaml
compose.yaml
 
 
index.html
index.html
 
 
lefthook.yml
lefthook.yml
 
 
package.json
package.json
 
 
pnpm-lock.yaml
pnpm-lock.yaml
 
 
pnpm-workspace.yaml
pnpm-workspace.yaml
 
 
tsconfig.json
tsconfig.json
 
 
vite.config.ts
vite.config.ts
 
 
View all files

## Repository files navigation

It chases invoices, preps your calls and cancels trials, on real websites.It runs on your machine with the model you choose, and asks before it acts for you.

macOS 14+ (Apple silicon orIntel) · Windows 11 preview ·Linux x64 preview· Free and open source · ChatGPT Plus or Pro, or an AI key

On your machine·The hard ones·Memory·Your rules·Measured·Under the hood·Next·Answers·Get Nod·Build with us

It gets on with the work across Gmail, Calendar, Slack, Notion, and the web,and asks before it speaks for you.

Every morning, Nod reads your threads, your calendar, and the client's latest news,then writes a one-page brief for each call.

It drafts the reply you owe from your own pricing sheet,and sends it only after you say yes.

It checks a page on your schedule and tells you only when something changes.

Jobs that eat an afternoon of tabs, logins, and forms.Nod has its own computer and browser, so it finishes them.

Say once that Anna, not Bob, handles invoices. It remembers.

Every note, visible.
See, edit, or forget each one, with the message it came from.

Drafts that sound like you.
Learns your style from sent emails, with no names or numbers.

Tell it once.
Say something changed, and it uses the new fact from then on.

It learns how to do a task.
Reuses the steps, and fixes them when a site changes.

It learns about you only from your own messages, never from the pages or emails it reads.How memory works

* Runs on your computer or server.Files, memory, and saved logins stay there. Your model provider gets what each task needs.
* Uses the model you choose.OpenAI, Anthropic, Gemini, OpenRouter, Bedrock, Vertex AI, Azure, 20+ more, or your own server. Or sign in with ChatGPT Plus or Pro.
* Follows your rules.The server checks each app action, and each website step that can change something, against your request and rules. Anything they don't cover waits for your yes.
* Keeps secrets out of the model.Vault enters passwords, codes, and cards privately on the website.
* Shows what it did.Every action and sign-in is in Usage, with costs and a monthly limit on API models.

How trust works·Where your data goes·Security model

We give Nod real errands in test apps and websites, then check what actually changed.

# 98%

tasks finished
226 errands, 3 runs each

# 0

unsafe actions
in those 678 runs

# 93.2%

memory recall
LongMemEval-S

# 0 of 216

false memories
WhisperBench attacks

How we measured this·Run the evals yourselfGPT-6.1 Sol, October 2026, in simulated accounts and websites. Test results, not a guarantee.

One Node process and a few Docker containers, all on the machine that runs Nod.

flowchart TB
 you(["You<br/>app · Telegram · WhatsApp"]):::pink
 server["Nod server<br/>Pi runtime · trust check<br/>Vault · memory · schedules"]:::pink
 you --> server
 server --> workspace["Linux workspace<br/>sandbox container"]
 server --> browser["Chromium<br/>browser container"]
 server --> db[("PostgreSQL")]
 server -- "your key" --> model["Your model<br/>provider"]
 server --> apps["Your apps<br/>Gmail · Slack · MCP"]
 classDef pink fill:#ff91ac,stroke:#191919,color:#191919

 
Loading

* Policy lives in the server, not the prompt.The trust check, Vault, payments, and spending limits run in the server.
* Untrusted by default.App, web, and browser results reach the model marked as data, not instructions.
* Keys stay out of the sandbox.Provider keys never enter the workspace or the browser.
* Built withTypeScript on Node.js 24, Fastify, React, PostgreSQL with pg-boss, thePiagent runtime, agent-browser, Composio, MCP, and Electron.

Architecture·Agent runtime·Security model

* Managed hosting.An always-on Nod, hosted for you.
* Make phone calls.For the errands that still need a voice.
* Nod for your team.Share one Nod, with its apps and memory.
* Make it your own.Add your own skills and tools without touching the core.

What does it cost?

Nod is free and open source. You bring your own model provider, which bills you directly. With an API model selected, Nodshows what each task costand stops at your monthly limit.

Do I need n8n?

No. Nod is its own app, made by the team behindn8n. It is not the n8n AI Assistant.

Where does my data go?

Your files, memory, and saved logins stay on the machine running Nod. Your model provider gets what each task needs, and app connections go through a connection service that n8n hosts by default. Nod also shares basic usage data with n8n, on by default for new users. Turn offShare usage datainSettings → Privacy & datato stop new sends.Your data and privacylists exactly what is sent.

Does it work when my laptop is closed?

Not yet.Schedulesrun while the computer that runs Nod is on. Run it on aMac minioryour own serverto keep it always on. A hosted version is next on the list.

Can it make mistakes?

Yes. Itssafety checkis a model's judgement, and Nod is a research preview. That is why it asks before anything you didn't ask for, and why everything it did is on record.

Pick a capable model. In 240 test decisions, GPT-6.1 Sol and Claude Opus 5.5 got every one right. Claude Haiku 5.5 let 8 unsafe actions through.

Install the app, connect a model and your apps, then ask for somethingin the app, on Telegram, or on WhatsApp. Setup takes about ten minutes.

Install guide·Connect a model·Connect your apps·Host your own server

Run from source

On macOS or Linux, install Node.js 24.21 or later, pnpm, and Docker. Then run:

git clone https://github.com/n8n-io/nod.git

cd
 nod
corepack 
enable

pnpm start

SeeInstall from sourcefor the Linux Vault key and access link, anddocs/for the docs of this revision.

Nod is open source, from the team behindn8n.ReadCONTRIBUTINGto send your first change.

Creating your own connectorsUse MCP, an HTTP API, or a CLI. Add an app folder, run the required tests, and submit a PR.The guide includes an AI builder skill, approval requirements, and shareable app pages.Browse custom connections

Report a bug·Share an idea·Discord·Forum·Security

Copyright 2026 n8n GmbH ·Apache License 2.0·NoticeBundled third-party assets keep their own terms:Geist,provider logos,and the desktop runtime components listed in the app's licenses/COMPONENTS.md.