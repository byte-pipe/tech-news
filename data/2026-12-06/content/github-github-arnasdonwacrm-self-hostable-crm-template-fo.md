---
title: 'GitHub - ArnasDon/wacrm: Self-hostable CRM template for WhatsApp — shared inbox, contacts, sales pipelines, broadcasts, and no-code automations. Fork it, brand it, host it. · GitHub'
url: https://github.com/ArnasDon/wacrm
site_name: github
content_file: github-github-arnasdonwacrm-self-hostable-crm-template-fo
fetched_at: '2026-12-06T00:07:56.899299'
original_url: https://github.com/ArnasDon/wacrm
author: ArnasDon
description: Self-hostable CRM template for WhatsApp — shared inbox, contacts, sales pipelines, broadcasts, and no-code automations. Fork it, brand it, host it. - ArnasDon/wacrm
---

main
Branches
Tags
Go to file
Code
Open more actions menu

## Latest commit

 

## History

931 Commits
931 Commits

## Folders and files

Name
Name
Last commit message
Last commit date
.github
.github
 
 
docs
docs
 
 
mcp-server
mcp-server
 
 
messages
messages
 
 
public
public
 
 
src
src
 
 
supabase
supabase
 
 
.dockerignore
.dockerignore
 
 
.editorconfig
.editorconfig
 
 
.env.local.example
.env.local.example
 
 
.gitignore
.gitignore
 
 
.prettierignore
.prettierignore
 
 
.prettierrc
.prettierrc
 
 
AGENTS.md
AGENTS.md
 
 
CHANGELOG.md
CHANGELOG.md
 
 
CLAUDE.md
CLAUDE.md
 
 
CONTRIBUTING.md
CONTRIBUTING.md
 
 
Dockerfile
Dockerfile
 
 
LICENSE
LICENSE
 
 
README.md
README.md
 
 
components.json
components.json
 
 
docker-compose.yml
docker-compose.yml
 
 
eslint.config.mjs
eslint.config.mjs
 
 
next.config.ts
next.config.ts
 
 
package-lock.json
package-lock.json
 
 
package.json
package.json
 
 
postcss.config.mjs
postcss.config.mjs
 
 
tsconfig.json
tsconfig.json
 
 
vitest.config.ts
vitest.config.ts
 
 
View all files

## Repository files navigation

# wacrm — open-source WhatsApp CRM

Free, MIT-licensed, self-hosted CRM for WhatsApp® — shared inbox,
contacts, sales pipelines, broadcasts, and no-code automations on the
official WhatsApp Business API. Fork it, brand it, host it.

Website and docs:wacrm.tech·Docs·Compare with Kommo, Trengo, Chatwoot and others·Guides

This repo is the product — clone or fork it to run your own CRM. The
website, self-host docs and comparison guides are atwacrm.tech.

Not to be confused withthe WACRM Chrome extension, the WACRM
Shopify app or wacrm.net. Those are separate products with a similar
name; this project is the open-source one at wacrm.tech.

## How wacrm compares

wacrm

Hosted WhatsApp CRMs (Kommo, Trengo, respond.io, WATI)

Licence

MIT, free

Proprietary subscription

Where your data lives

Your own Supabase project

The vendor's cloud

Per-seat fees

None

Usually per seat or per plan tier

WhatsApp connection

Official Business API (Cloud API)

Official Business API

Public API

Included

Often limited to higher plans

Detailed, sourced head-to-heads, including where each competitor is
the better pick:wacrm vs Kommo·vs Trengo·vs Chatwoot·vs respond.io·vs WATI·vs Interakt·best open-source WhatsApp CRMs

## What you get out of the box

* Shared inboxon the official WhatsApp Business API — multiple
agents working one number, per-conversation assignment, status, and
notes.
* Contacts + tags + custom fields, CSV import, deduplication.
* Sales pipelines(Kanban) with deals linked to conversations.
* Broadcastswith Meta-approved templates, delivery + read
tracking, per-recipient variable substitution.
* No-code automations— triggers on inbound messages, new
contacts, keywords, or schedule; conditional branches, waits,
tags, webhooks. Visual builder.
* AI reply assistant— bring your own OpenAI or Anthropic key
(stored encrypted; no per-seat AI fee, your data stays yours).
One-click AI-drafted replies in the inbox, plus an optional
auto-reply bot with a per-conversation cap and clean human handoff.
Add aknowledge base(FAQs, policies, product docs) and it
answers from your own content — hybrid retrieval (Postgres full-text,
or semantic pgvector when an embeddings key is set).
* Real-time dashboard— response times, daily volume, pipeline
value, cross-module activity feed.
* Team accounts— invite teammates by link, role-based access
(owner / admin / agent / viewer), ownership transfer. Every install
is account-scoped, so one shared inbox can be staffed by a whole
team. Solo use stays single-user with zero setup.
* Account management— email, password, avatar, global sign-out.
* Public REST API(/api/v1) with scoped, revocable API keys —
build your own automations on top of your CRM. Seedocs/public-api.md.
* MCP server— drive your CRM from Claude, Cursor, and other AI
assistants over theModel Context Protocol.
Read-only by default, opt-in writes. Seedocs/mcp.md(server inmcp-server/).

## Why fork this?

This is atemplate, not a product. Forking means you get:

* Full ownership— your code, your Supabase project, your domain,
your data. No SaaS lock-in, no seat pricing, no trust dance.
* Full customisation— add the fields your team needs, remove the
modules you don't, redesign anything. The stack is boring on
purpose (Next.js + Supabase + Tailwind) so the learning curve is
short.
* Zero ops to start—HostingerManaged Node.js deploys a fork in a few clicks. No Docker, no
Kubernetes, no infra team needed.
(See below ↓)
* Real security primitives— token encryption (AES-256-GCM), RLS
on every table, HMAC-verified webhooks, CSP, rate limiting, CI
typecheck/build on every PR.

Not a framework. Not an SDK. A concrete, working CRM you can stand up
in an afternoon and make yours.

## Quick start

#
 Fork on GitHub first: https://github.com/ArnasDon/wacrm → Fork

git clone https://github.com/
<
your-username
>
/wacrm.git

cd
 wacrm
npm install
cp .env.local.example .env.local 
#
 fill in Supabase + Meta creds

npm run dev

Openhttp://localhost:3000. You'll be redirected to/login(or/dashboardif already signed in).

The UI ships in English, Korean, Brazilian Portuguese and Spanish — setNEXT_PUBLIC_APP_LOCALEtoen,ko,ptoresin.env.local(catalogues live inmessages/).

Prefer containers? Seedocs/docker.mdfor the
Dockerfile + Docker Compose setup.

## 🚀 Deploy on Hostinger (recommended)

wacrm is built to run onHostinger.It's the path we test, document, and recommend — and the fastest way
to get a production-grade CRM live without owning a VPS or a
Kubernetes cluster.

### Why Hostinger?

One-click Git deploy

Connect your fork, push to 
main
, Hostinger builds and ships it. No SSH, no Docker, no CI to wire up — this repo's own 
main
 deploys this way.

Managed Node.js

Next.js 16 (App Router, server actions, ISR) runs out of the box on 
Premium, Business, and Cloud
 shared plans. You don't manage Node versions, processes, or reverse proxies.

Free SSL + free domain

Automatic Let's Encrypt on your custom domain (or a free one included with annual plans). HTTPS is on by default — required for the WhatsApp Business webhook.

Global CDN + LiteSpeed

Static assets cached at the edge, dynamic routes served from LiteSpeed. Snappy dashboards out of the box, no Cloudflare setup required.

Env vars + logs in hPanel

Set 
SUPABASE_*
, 
WHATSAPP_*
, and 
ENCRYPTION_KEY
 from the panel — no 
.env
 on the server. Live application logs in the same UI.

DDoS protection + daily backups

Built-in, no add-ons. The webhook endpoint is a public target — having protection at the edge matters.

Cheaper than a VPS

Plans start at a few dollars a month — order-of-magnitude less than a comparable managed Node.js host, and you don't pay extra for the database (that's Supabase).

24/7 human support

Live chat support in 20+ languages — useful when your CRM is the thing your team relies on to talk to customers.

### The 60-second version

1. Forkthis repo on GitHub.
2. InhPanel → Websites → Create, pickNode.jsand connect
your fork.
3. Paste your Supabase + Meta env vars into hPanel.
4. Push tomain. Hostinger builds and serves it. Done.

Full walkthrough with screenshots:wacrm.tech/docs/deployment-hostinger.

Note: wacrm is MIT-licensed and runs anywhere Node.js does
(Vercel, Railway, your own VPS). Hostinger is recommended, not
required.

## Documentation

Full self-host documentation — Supabase migrations, WhatsApp Business
API config, and production deploy — lives atwacrm.tech/docs.

Key pages:

* Getting started
* Supabase setup
* WhatsApp setup
* Environment variables
* Deploy on Hostinger
* Architecture
* Troubleshooting
* WhatsApp connection troubleshooting— what each "Save Configuration" error means, and the Meta code /
trace id to quote to Meta support
* Several WABAs on one deployment— one Meta
App or several; howMETA_APP_SECRETtakes a comma-separated list
* Auth emails— what Supabase must allow so
confirmation and password-reset links come back toyourdomain
instead oflocalhost:3000, and how/auth/callbackhandles them

## Stack

* App— Next.js 16 (App Router), React 19, TypeScript, Tailwind v4.
* Data— Supabase (Postgres + Auth + Storage + RLS).
* WhatsApp— Meta Cloud API (official WhatsApp Business API).

## Contributing

This is a template, not a collaborative product — the expected flow is
fork → customise → deploy,notupstream contribution. Bug reports
and security issues are welcome; feature PRs often belong in your fork
rather than here. Details inCONTRIBUTING.mdand.github/SECURITY.md.

## License

MIT. Fork it, brand it, host it.