---
title: 'GitHub - weave-os/router: Model router for agentic systems. Routes every prompt to the right model in <50ms. Cut costs 40-70% with just an endpoint change. · GitHub'
url: https://github.com/weave-os/router
site_name: github
content_file: github-github-weave-osrouter-model-router-for-agentic-sys
fetched_at: '2026-12-13T00:01:32.896901'
original_url: https://github.com/weave-os/router
author: weave-os
description: Model router for agentic systems. Routes every prompt to the right model in <50ms. Cut costs 40-70% with just an endpoint change. - weave-os/router
---

main
Branches
Tags
Go to file
Code
Open more actions menu

## Latest commit

 

## History

2,371 Commits
2,371 Commits

## Folders and files

Name
Name
Last commit message
Last commit date
.agents/
skills
.agents/
skills
 
 
.claude
.claude
 
 
.conductor
.conductor
 
 
.github
.github
 
 
.weave-checks
.weave-checks
 
 
bench
bench
 
 
cmd
cmd
 
 
db
db
 
 
deploy/
selfhosted
deploy/
selfhosted
 
 
docs
docs
 
 
export
export
 
 
frontend
frontend
 
 
install
install
 
 
internal
internal
 
 
scripts
scripts
 
 
sidecars
sidecars
 
 
smoke
smoke
 
 
.dockerignore
.dockerignore
 
 
.env.example
.env.example
 
 
.gitignore
.gitignore
 
 
.golangci.yml
.golangci.yml
 
 
AGENTS.md
AGENTS.md
 
 
CLAUDE.md
CLAUDE.md
 
 
CONTRIBUTING.md
CONTRIBUTING.md
 
 
Dockerfile
Dockerfile
 
 
LICENSE
LICENSE
 
 
Makefile
Makefile
 
 
NOTICE
NOTICE
 
 
README.md
README.md
 
 
THIRD_PARTY.md
THIRD_PARTY.md
 
 
docker-bake.smoke.hcl
docker-bake.smoke.hcl
 
 
docker-compose.yml
docker-compose.yml
 
 
go.mod
go.mod
 
 
go.sum
go.sum
 
 
ruff.toml
ruff.toml
 
 
View all files

## Repository files navigation

# Weave Router

Weave Router is a proxy that selects a model for each API request. It works with
Anthropic, OpenAI, and Gemini APIs, so you can use it with coding tools or your
own application. You can use the hosted router or run it yourself with your own
provider keys. For the best experience, use the managed router hosted by Weave.

Tip

Want to use the router to get the most out of open source models for $10/month? TryWeave Max, first month free!

The router uses an HMM classifier policy to choose from enabled models.
It supports streaming, tool calls, and vision.

## Get started

For the hosted router, run the installer and follow the setup prompts:

npx @weave-os/router

You'll need Node 18 or later. The hosted setup page can help you get a router
key; you can also create one in theWeave dashboardunder Settings → API keys. To choose a tool directly, use one of these commands:

npx @weave-os/router --claude
npx @weave-os/router --codex
npx @weave-os/router --copilot
npx @weave-os/router --opencode
npx @weave-os/router --pi

The installer configures your selected tool to use Weave. For Copilot, it adds
Weave Router to the model picker; you can also start it withcopilot --model weave/auto.

For example, to switch Codex back to its previous provider, runnpx @weave-os/router off --codex. Useon --codexto switch back to Weave,
or--uninstall --codexto remove the configuration. See theinstallation guidefor
what changes for each tool, project-level setup, and all available options.

For client-specific setup, connection checks, switching back, and uninstall, see theRouter quickstart,Claude Code guide,
andCodex CLI guide.

### FreeHand (bring your own harness)

SetWEAVE_ROUTER_API_KEYto a Weave Router routing key (rk_…) and use
FreeHand's OpenAI Responses provider. No separate FreeHand login is required.

freehand --provider openai-responses \
 --api-base https://router.weaveos.com/v1 \
 --api-key-env WEAVE_ROUTER_API_KEY \
 --model weave-auto

For self-hosted setups, use your router's URL ending in/v1. FreeHand can
run shell commands without confirmation; use a sandbox with no unrelated
credentials for untrusted workspaces or prompts.

## Run it yourself

You'll need Docker, Go 1.26 or later, a provider API key, and a local checkout.
For example, with an OpenRouter key:

git clone https://github.com/weave-os/router.git

cd
 router

echo
 
'
OPENROUTER_API_KEY=sk-or-v1-...
'
 
>>
 .env.local

echo
 
'
ROUTER_ADMIN_PASSWORD=replace-with-a-strong-password
'
 
>>
 .env.local
make full-setup

This starts the router and Postgres, creates a router key, and offers to set up
Claude Code. The router listens athttp://localhost:8080and the dashboard is
athttp://localhost:8080/ui/. The router key (rk_...) is printed during
setup; use it to authenticate clients. Your provider key is separate and stays in.env.local. Without an admin password, inference still works but dashboard
administration is disabled.

To connect another supported tool to the local router, add--localto its
installer command, for example:

npx @weave-os/router --codex --local

Cursor routes its Agent and Ask chats through the router. Cursor calls the base
URL from its own servers, not from your machine, so alocalhostrouter is
unreachable: use the hosted router or a publicly reachable self-hosted URL. In
Cursor, open Settings → Models, turn onOpenAI API Keywith yourrk_...router key, setOverride OpenAI Base URLto<base-url>/v1, and add a custom
model namedWeave Auto(the router also acceptsweave-autoand rejects otherweave-names). Tab
completion and Apply stay on Cursor's own models, and BYOK needs a paid Cursor
seat.

The self-hosted router sends prompts to your configured provider. It also
supports OpenTelemetry for tracing. For configuration, deployment details, and
other provider options, see theconfiguration reference.

### Self-hosted HMM

The optional self-hosted HMM is a barebones, frozen version of the policy. It
doesn't include the managed service's training, online learning, or registry.
For the best experience, use theWeave-managed router. The
self-hosted stack defaults to it (hmm_embedding). The local compose stack
boots on a local-dev-only stub classifier (smoke/hmmstub) that puts every
turn in one routing group;make up-hmm(also local dev only) swaps in the
real sidecar. See theHMM guidefor setup.

### Architecture

The router, HMM policy sidecar, database, and dashboard run locally. Requests go
from the router to your configured model provider; you can also send traces to
an OpenTelemetry collector. The HMM sidecar uses a compatible embedding
service; its default configuration calls Google's embedding API.

flowchart LR
 client["Claude Code, Codex, opencode,<br/>pi, Cursor, your own app"]
 router["Router :8080<br/>/v1/messages · /v1/chat/completions<br/>/v1beta/models · /v1/route"]
 hmm["HMM policy sidecar :8093<br/>local dev: stub by default, make up-hmm"]
 pg[("Postgres<br/>installations, rk_ keys,<br/>encrypted BYOK keys, usage")]
 ui["Dashboard /ui<br/>selfhosted mode only"]
 providers["Anthropic · OpenAI · Gemini<br/>OpenRouter and any<br/>OpenAI-compatible endpoint"]
 otel["Your OTLP collector<br/>Honeycomb, Datadog, Grafana"]

 client -->|"rk_… bearer token,<br/>streamed response back"| router
 router -->|"classify the turn"| hmm
 router -->|"auth, config, usage"| pg
 pg --> ui
 router -->|"provider key from env or BYOK"| providers
 router -.->|"spans and usage logs"| otel

 classDef external fill:#f4f4f5,stroke:#a1a1aa,color:#3f3f46
 class providers,otel external

 
Loading

Multi-replica deployments also need Pub/Sub for cache invalidation; Docker
Compose runs an emulator locally.

## API

The router accepts Anthropic Messages (/v1/messages), OpenAI Chat Completions
(/v1/chat/completions), OpenAI Responses (/v1/responses), and Gemini requests
(/v1beta/models/:action). To inspect a routing decision without sending a
request to a model, usePOST /v1/route. Theendpoint referencecovers health
checks, response costs, and the other endpoints.

For example, using the local router:

curl http://localhost:8080/v1/chat/completions \
 -H 
'
Authorization: Bearer rk_...
'
 \
 -H 
'
Content-Type: application/json
'
 \
 -d 
'
{"model":"gpt-4o-mini","messages":[{"role":"user","content":"Hi"}]}
'

See theconfiguration referencefor router settings,
theanalytics guidefor exporting routing decisions,
and thesession cost guidefor usage and savings.

For the rest of the documentation, including routing terminology and policy
integration, see thedocumentation index.

## Contributing

SeeCONTRIBUTING.mdfor development setup and tests. Thearchitecture guidedescribes the package layout and thebenchmark guidecovers the evaluation harness.

## License

Apache License 2.0. SeeNOTICEandTHIRD_PARTY.mdfor attribution and third-party licenses.
The Apache-2.0 release line begins withrouter-v0.2.24; earlier releases
retain the licenses they shipped with.