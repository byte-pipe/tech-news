---
title: 'GitHub - ethanplusai/sellbird: Sellbird (formerly Harvey): the open-source outreach platform that runs on your Claude or ChatGPT plan. Finds companies and decision makers, verifies emails, writes personal cold email, sends it and handles the replies. · GitHub'
url: https://github.com/ethanplusai/sellbird
site_name: github
content_file: github-github-ethanplusaisellbird-sellbird-formerly-harve
fetched_at: '2026-12-10T06:49:53.275185'
original_url: https://github.com/ethanplusai/sellbird
author: ethanplusai
description: 'Sellbird (formerly Harvey): the open-source outreach platform that runs on your Claude or ChatGPT plan. Finds companies and decision makers, verifies emails, writes personal cold email, sends it and handles the replies. - ethanplusai/sellbird'
---

main
Branches
Tags
Go to file
Code
Open more actions menu

## Latest commit

 

## History

584 Commits
584 Commits

## Folders and files

Name
Name
Last commit message
Last commit date
.github
.github
 
 
docs
docs
 
 
harvey
harvey
 
 
prompts
prompts
 
 
scripts
scripts
 
 
sellbird
sellbird
 
 
skills
skills
 
 
tests
tests
 
 
.dockerignore
.dockerignore
 
 
.env.example
.env.example
 
 
.gitignore
.gitignore
 
 
CHANGELOG.md
CHANGELOG.md
 
 
CLA.md
CLA.md
 
 
CLAUDE.md
CLAUDE.md
 
 
CODE_OF_CONDUCT.md
CODE_OF_CONDUCT.md
 
 
CONTRIBUTING.md
CONTRIBUTING.md
 
 
Dockerfile
Dockerfile
 
 
LICENSE
LICENSE
 
 
NOTICE
NOTICE
 
 
README.md
README.md
 
 
SECURITY.md
SECURITY.md
 
 
SUPPORT.md
SUPPORT.md
 
 
docker-compose.yml
docker-compose.yml
 
 
pyproject.toml
pyproject.toml
 
 
requirements.txt
requirements.txt
 
 
sellbird.yaml
sellbird.yaml
 
 
View all files

## Repository files navigation

The open-source outreach platform that lives inside your agent, on your Claude or ChatGPT plan.

Sellbird finds companies that need what you sell, finds the person who decides, checks their email address, writes each one a personal cold email, sends it and handles the replies.
It runs on your own machine, and by default nothing goes out until you approve it.

Harvey is now Sellbird.Same project, same history, new name. Already running Harvey? Your setup carries over: seeUpgrading from Harvey.

New releases, features and the roadmap go out first on X:follow @sellbirdagent.

Coming soon: a hosted version of Sellbird, at sellbird.ai.

## Inside your agent

New in 0.5: Sellbird lives where you already work, in Claude Code, Claude desktop and Codex. Runsellbird connectonce (or pressConnectin the dashboard), then ask your agent"What needs me?"or"What did you do overnight?". It answers with a card in the chat: what Sellbird did, what waits for your OK, how each campaign is doing. One click opens the full app beside the chat, already signed in.

Your agent can read everything, draft, plan and explain. Approving, sending, buying and resuming are always your clicks, in the app. Your agent gets its own key with limited reach, never your dashboard token, and Set up, Your agent logs every call it makes and has a switch that cuts it off. More:Sellbird inside your agent app.

## The app

Today, Outbound, Calendar and Numbers each open with one sentence on where things stand. A dock at the bottom holds six places:Today(what your agent did and what only you can decide),Outbound(drafts waiting for you, replies, campaigns, finding businesses, signals, social),Inbound(leads from your site's forms, texts, mentions),People(and companies),Calendar(week and month, with meetings and scheduled sends) andNumbers(charts over time and a found-to-meeting funnel), plusSet up. It fits a phone and the narrow side panel of an agent app the same way.

The demo data is invented: "Bookwell" selling online booking to roofers, dental practices and HVAC shops, on.exampleand.testdomains.

## What it does

Sellbird is a pipeline you can run end to end, or stop at any step.

What happens

More

Find companies

Searches for businesses that match your customer: free on OpenStreetMap, or on a paid source you pick. Every paid search shows its cost before it runs.

Discovery

Learn why they'd buy

Reads each company's own website for the buying signals you confirmed, like no online booking, ads running or a role they're hiring for. No model calls, no cost.

Signals

Find who decides

Finds the owner or manager named on the company's own pages, two people per company at most.

Enrich

Check the address

Learns the company's email pattern and verifies one address. Every address is marked verified, risky, guess or invalid, and only deliverable ones are ever sent to.

Verify

Write and send

Writes a short sequence for each person from what it found, then sends from your Gmail, Microsoft 365 or SMTP mailbox inside your daily limit and their office hours.

Sending

Handle replies

Reads every reply, drafts an answer, sets auto-replies aside, honours opt-outs at once, and hands you anything it shouldn't answer alone.

Dashboard

Only want the list? Stop after verifying and runsellbird exportfor a sequencer-ready CSV of everything it found.

$ sellbird run

============================================================
Sellbird is online.
============================================================
Checking pipeline state...
Decision: write_campaign (3 new prospects with no drafts)
 handler → Elena Park, Harbor Dental Studio interested, answer drafted
 handler → Priya Nair, Highline Roofing objection, answer drafted
 writer → 2-email sequence: Phoenix HVAC hiring a dispatcher
 outbox → 5 emails waiting for your approval
Cycle complete. Sleeping for 15 minutes.

## No model API bill

Sellbird thinks through the Claude Code CLI on your Claude Pro or Max plan, or through Codex on a ChatGPT plan. There's no API key and no per-token billing, and Sellbird throttles itself to leave room for your own work.

Claude Pro or Max, or a ChatGPT plan with Codex

the subscription you already have

Finding businesses

$0
 on the default source, or about $0.37 per 1,000 on the cheapest paid one

Reading their websites

$0
: three HTTP requests each, no model call

Writing and sending

your subscription and a mailbox (about $7 a month for Google Workspace)

Prospecting tools

None.
 No Apollo, ZoomInfo, Clearbit or Clay.

How the loop, the budget and the isolation work:How Sellbird works.

## Quick start

You need:

* Python 3.11 or newer.macOS ships 3.9, so runbrew install python@3.13first ifpython3 --versionsays so.
* Claude Pro or Maxwith the CLI signed in (claude login), or aChatGPT plan with the Codex CLI(Codex setup).
* A mailbox to send from, ideally Google Workspace on a separate sending domain.Microsoft 365and SMTP work too.
* Warmup on that mailbox.We recommendTrulyInbox: it warms a new mailbox before cold email and keeps it out of spam after, and Sellbird reads its inbox rate to tell you when you're ready.
* An address checker.Without one, found addresses are guesses and are never sent. We recommendReoonfor its free tier (600 checks a month), andZeroBounceas well if you write to Microsoft 365 or Google Workspace domains.

Finding businesses and people is free: businesses come from OpenStreetMap, people from each company's own site. When that runs thin, we recommendDataForSEOfor more businesses (about $0.37 per 1,000, $1 free to try) andHunterfor the right person at each (25 searches a month free).sellbird recommendedlists the one service we recommend for each job, and why.

### Let Claude set it up

git clone https://github.com/ethanplusai/sellbird.git

cd
 sellbird
claude

Then say"set up Sellbird for me". The repo'sCLAUDE.mdturns Claude Code into the setup guide: it checks where you are, installs what's missing, asks what it needs and trains Sellbird on your product.

### Or do it yourself

#
 1. Install. Use python3.13, not python3: on macOS bare python3 is 3.9.

python3.13 -m venv .venv 
&&
 
source
 .venv/bin/activate 
&&
 pip install -e 
.

#
 2. Add credentials. Every variable is documented inline.

cp .env.example .env 
&&
 
$EDITOR
 .env

#
 3. Learn your product from your website (writes sellbird.local.yaml).

sellbird train https://your-company.com

#
 4. Confirm what makes a good prospect.

sellbird signals --confirm free

#
 5. Find businesses. The default source is free and needs no account.

sellbird discover

#
 6. Open the dashboard and start the loop.

sellbird dashboard 
#
 prints a private link to http://127.0.0.1:5555

sellbird run

On Linux you can alsorun it with Docker.

### Connect your agent

sellbird connect

It finds Claude Code, Claude desktop and Codex on your machine, shows the line it will add to each, and adds them all on one yes. Then ask your agent "Open Sellbird" or "What needs me?":

* Claude CodeandCodex(the CLI and the app): start a new session.
* Claude desktop: quit it completely and open it again. It can open the dashboard in its side panel and show cards in the chat.

Or clickConnectin the dashboard, under Set up, Your agent: one row per agent, with Connect, Reconnect (when Sellbird has moved) or Remove. It works on macOS and Windows, including the Microsoft Store build of Claude desktop.

sellbird connect claude-desktop(orclaude,codex) does just one.sellbird connect --removetakes Sellbird out again. Nothing goes into those configs but the command and Sellbird's folder: no key, no token.

ChatGPT and claude.ai in a browser connect from their own servers, so they can't reach Sellbird on your machine. On a ChatGPT plan, use Codex.

## Nothing sends without you

Every outgoing email waits in the Outbox for your approval until you turn on autopilot yourself. Before anything leaves, a pre-send check with no model involved rejects unfilled merge tags, banned phrases, overlong emails, extra links and undeliverable addresses. Autopilot still holds back any email that links to a domain that isn't yours or quotes Sellbird's own instructions.sellbird sending pausestops everything at once.

Details:Approval and sendingandLegal and deliverability.

## Upgrading to 0.5

git pull
pip install -e 
.

sellbird connect 
#
 once: adds Sellbird to Claude Code, Claude desktop and Codex

sellbird dashboard

Your config, data and dashboard sign-in carry over, and nothing needs editing. If you added Sellbird to an agent by hand before,sellbird connectshows the change and replaces that entry on your yes, keeping a copy of each settings file. Thechangeloghas the full list, under "Upgrading from 0.3 and 0.4".

## Upgrading from Harvey

Harvey was renamed Sellbird in 0.4.0. Your configuration, data and dashboard sign-in carry over:

git pull
pip install -e 
.
 
#
 once, to get the new `sellbird` command

sellbird dashboard

* On first run Sellbird renamesharvey.local.yamltosellbird.local.yamlanddata/harvey.db(and its log) todata/sellbird.*. It never overwrites a file that already exists under the new name, and waits if a Harvey process is still running from the folder. Stop that first.
* HARVEY_*environment variables still work when theSELLBIRD_*one isn't set; rename them when convenient.
* Theharveycommand andpython -m harveystill work for now and say they moved. They will be removed in a later release.
* If you edited the trackedharvey.yamldirectly,git pullstops with "your local changes would be overwritten". Rungit stash,git pull, thengit stash pop. Git carries your edits intosellbird.yaml. If it reports a conflict there, keep your lines, delete the conflict markers, and rungit stash drop. Better still, put your settings insellbird.local.yaml, which git never touches.
* Docker: the service is nowsellbird. Rundocker compose down,git pull,docker compose build, thendocker compose up -d.HARVEY_UID/HARVEY_GIDare still read.

Links togithub.com/ethanplusai/harveykeep working: GitHub redirects them here.

## Where your files live

Your config, knowledge and data live in one home folder. Which one, first match wins:

1. SELLBIRD_HOME, if you set it (the Docker image sets it to/app).
2. A checkout: the checkout folder itself, as before.
3. Otherwise, for an installed package (piporpipx), your user data folder:

Home folder

macOS

~/Library/Application Support/sellbird

Windows

%APPDATA%\sellbird

Linux

~/.local/share/sellbird
 (or 
$XDG_DATA_HOME/sellbird
)

Inside it aresellbird.yaml(andsellbird.local.yamlonce you train),.env,prompts/andskills/, all yours to edit. An installed package copies the defaults in on
first run and never overwrites them, so your edits survive upgrades.data/holds the
database, the logs and the dashboard token.

## Documentation

Guide

What's in it

How Sellbird works

The heartbeat loop, the subscription budget, project structure and the ideas behind it

Signals and the prospecting pipeline

The 29 signals, cohorts, and the discover, profile, enrich and verify stages

Skills and sub-agents

The editable sales playbooks and which agent uses which

Approval and sending

The Outbox, autopilot, office hours and email signatures

The dashboard and the data

Every screen, how sign-in works, and how the data is stored

Configuration and commands

.env
, 
sellbird.yaml
 and every command

Extensions

Adding routes, heartbeat steps and commands from a separate package

Using a ChatGPT plan (Codex)

Running on Codex instead of Claude

Sellbird inside your agent app

Connecting your agent, cards in the chat, and the dashboard in its side panel

Inbound leads
 · 
Texting
 · 
Mentions
 · 
Social
 · 
Events

Leads from your forms, consent-first texts, brand mentions, social playbooks and webhooks

Legal and deliverability

The rules you're sending under, and warmup

Microsoft 365
 · 
Precleared

Provider setup guides

Docker
 · 
Troubleshooting
 · 
Roadmap

Running, fixing and what's next

## Contributing

Pull requests are welcome. ReadCONTRIBUTING.mdfirst: it covers keeping real contact data out of the repo, test email, signing off your commits, and the one-timeContributor License Agreement. Found a security problem? FollowSECURITY.mdinstead of opening an issue.

SeeCHANGELOG.mdfor what changed in each release, andfollow @sellbirdagent on Xto hear about new ones first.

## License

Sellbird is licensed under theGNU Affero General Public License v3.0. Harvey releases up to 0.3.x were released under MIT, and that code keeps its MIT notice inNOTICE.

TrulyInbox links in this project are affiliate links: the maintainer may earn a commission, at no extra cost to you.