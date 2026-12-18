---
title: 'GitHub - MiniMax-AI/minimax-code: MiniMax Code: Delivering Intelligence Under Cost and Attention Constraints · GitHub'
url: https://github.com/MiniMax-AI/minimax-code
site_name: github
content_file: github-github-minimax-aiminimax-code-minimax-code-deliver
fetched_at: '2026-12-18T11:36:54.251498'
original_url: https://github.com/MiniMax-AI/minimax-code
author: MiniMax-AI
description: 'MiniMax Code: Delivering Intelligence Under Cost and Attention Constraints - MiniMax-AI/minimax-code'
---

main
Branches
Tags
Go to file
Code
Open more actions menu

## Latest commit

 

## History

194 Commits
194 Commits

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
 
 
docs
docs
 
 
examples
examples
 
 
packages
packages
 
 
patches
patches
 
 
release
release
 
 
schemas/
plugins
schemas/
plugins
 
 
scripts
scripts
 
 
test-vectors/
plugins
test-vectors/
plugins
 
 
test
test
 
 
third_party
third_party
 
 
tools/
plugins
tools/
plugins
 
 
.eslintrc.cjs
.eslintrc.cjs
 
 
.gitattributes
.gitattributes
 
 
.gitignore
.gitignore
 
 
.gitleaks.toml
.gitleaks.toml
 
 
.npmrc
.npmrc
 
 
AGENTS.md
AGENTS.md
 
 
CONTRIBUTING.md
CONTRIBUTING.md
 
 
LICENSE
LICENSE
 
 
LICENSE-STATUS.md
LICENSE-STATUS.md
 
 
NOTICE
NOTICE
 
 
README.md
README.md
 
 
README_ZH.md
README_ZH.md
 
 
SECURITY.md
SECURITY.md
 
 
THIRD_PARTY_NOTICES.md
THIRD_PARTY_NOTICES.md
 
 
package.json
package.json
 
 
pnpm-lock.yaml
pnpm-lock.yaml
 
 
pnpm-workspace.yaml
pnpm-workspace.yaml
 
 
tsconfig.node.json
tsconfig.node.json
 
 
tsconfig.standalone.json
tsconfig.standalone.json
 
 
vitest.oss.config.mjs
vitest.oss.config.mjs
 
 
View all files

## Repository files navigation

# MiniMax Code

Open-source agentic coding harness and local runtime — terminal TUI, headless CLI, TypeScript & Python SDKs, ACP server, and the Bunny multi-workline coordinator.

Download MCode·Install CLI·Technical Report·Capabilities·SDKs & ACP·Bunny (Preview)·Documentation·Contributing

English·简体中文

MiniMax Code (mcode, v0.8.5)pairs an interactive terminal coding agent with an in-process agentic runtime. Use it with a MiniMax account / Token Plan or bring your own API key across OpenAI, Anthropic, and Google Gemini protocols—from an interactive terminal, CI pipelines, Node.js and Python applications, or Agent Client Protocol (ACP) editors.

Pillar

What ships in this repository

Bunny Coordinator (Preview)

Long-lived "AI Chief" main conversation backed by a SQLite working-state ledger, segment compaction, parallel 
Spaces
 (
/space
), delegated 
Assignments
, and a deliverable browser (
/library
).

PTC & Context Engineering

Default-on QuickJS WebAssembly tool orchestration (
run_code
), session 
store
 / 
load
, reusable scripts, and cache-friendly auto-compaction that preserves working commands and dead ends.

Multi-Surface Runtime

Interactive terminal TUI (
mcode
), headless CI runner (
mcode exec
 & 
exec review
), official 
TypeScript
 & 
Python
 SDKs, and 
ACP
 editor server.

Open Models, MCP & Sandbox

MiniMax Token Plan or 4-protocol BYOK (OpenAI, Anthropic, Gemini), multimodal media budgeting, remote MCP OAuth + 
tool_search
, Plugin V1 + Hooks, headless Chrome 
run_script
, and OS sandboxing.

Read the Technical Report on arXiv →·Explore the runtime architecture →·What's new in 0.8.5 →·Watch recorded demos →

## Technical Report

MiniMax Code: Harness Engineering for Agent Efficiency—arXiv:2612.13801·arXiv PDF·GitHub PDF·简体中文 PDF

Agent harnesses are often dismissed as thin wrappers around a model, yet running the same M4 checkpoint across eight mainstream coding harnesses on 230 tasks shows that while top-tier scores converge, per-task token cost varies nearly threefold. Because an agent that saves compute by exhausting its user merely shifts the bill into a human attention tax, we formulate whole-system efficiency—accepted work per unit of scarce resource under a non-inferiority quality gate—across three human-centered layers:Token Efficiency(eliminating quadratic context re-reading),Attention Efficiency(freeing developers from multi-window supervision via asymmetric model coordination), andLeverage Efficiency(packaging proven workflows into reusable skills, plugins, and Mini Apps that compound across tasks). Engineered across all three layers, MiniMax Code stands on the Pareto frontier—matching Claude Code's frontier quality using57% fewer tokens(less than half the token cost per task), with no harness scoring higher on fewer tokens—and is open-sourced under the MIT license.

## Core capabilities

### Agentic harness & Programmatic Tool Calling (PTC)

* Default-on QuickJS tool orchestration (run_code): Instead of round-tripping one tool call per turn, the agent writes sandboxed JavaScript programs in an embedded QuickJS WebAssembly worker to batch parallelread,grep,glob, andweb_fetchcalls, filter large outputs locally, and return compact structured results into model context. Optional session-localstore/load(beta.ptcStore) and reusable scripts (beta.ptcScripts) keep multi-step state out of prompt history; pass--no-ptcfor direct tool calls.
* Cache-friendly context engineering: Token-budgeted auto-compaction (compactionTriggerAt, dedicatedcompaction.model, and BYOK prompt-cache prefix reuse) summarizes long trajectories while retaining copy-ready commands and ruled-out dead ends. Inspect and reshape history anytime with/context,/compact,/fork, and/rewind.
* Resilient long-horizon turns: Unified retry budgets honorRetry-Afterand rate-limit reset headers, recover interrupted streams, detect repetition loops, and automatically retry turns that exhaust output budgets during reasoning.

### Multi-agent execution, side questions & Bunny coordinator

* Subagents & 24-hour background work: Delegate bounded exploration, implementation, or verification to built-in (explore,worker,verifier), custom, or Plugin-defined subagents. Run background shell commands withtimeout_msup to 24 hours (86400000ms) and inspect live progress via/tasks.
* Concurrent side questions (/btw): Ask a side question from the latest committed session boundary while a long turn is still running—available in both the interactive TUI (/btw) and ACP editors (mcode/session/btw) without interrupting or polluting the main conversation.
* Plan, Review & Autonomous Goal Mode: Toggle Plan Mode (Shift+Tab//plan, full view viaCtrl+O), audit local diffs with/reviewormcode exec review, run bounded multi-turn objectives with/goaltoken budgets, and pair an optional second model for architectural checks in source/test builds (/advisor/--advisor).
* Bunny coordinator (Preview): Open-sourced multi-workline AI Chief runtime (packages/local-runtime-v2/src/service/bunny) featuring a persistent SQLite working-state ledger, segment compaction,Spacesworklines (/space), delegatedAssignments, and a delivered-artifact browser (/library).

### Open model ecosystem, multimodal inputs & extensibility

* MiniMax account or 4-protocol BYOK: Sign in with a MiniMax account (cnorglobal), or connect third-party and self-hosted endpoints speakinganthropic-messages,openai-completions,openai-responses, or nativegoogle-generative-ai(Gemini), with multi-key rotation (options.apiKeys) and custom relay headers.
* Multimodal & media budgeting: Process images, PDFs, audio, and video on models that declare support, backed by unifiedrequestMediaencoding limits and automatic oversized-request (HTTP 413) fallback recovery, plusmcode-toolsmedia and managed connectors.
* Remote MCP OAuth & progressive tool disclosure: Authorize OAuth-protected MCP servers via/mcpormcode mcp login <name>(including--project.mcp.jsonservers, local--pluginservers, and--no-browserURL paste-back over SSH). Catalogs exceeding 64 MCP tools load schemas on demand throughtool_search.
* Plugin V1, Hooks & OS sandboxing: Extend MCode with official Marketplace or local Plugins (Plugin V1 specification, public JSON Schemas, andpnpm check:plugin), synchronous lifecycleHooks, controlled-tab headless Chrome automation (run_script), recoverable trash-delete guardrails, and native OS sandboxing (third_party/sandbox-runtime).

Account features, updates, feedback, and bounded diagnostics are also included. Managed services require network access and account authorization; seecapabilities and service boundaries.

## Programmatic surfaces: CLI, SDKs, and ACP

Every surface drives the same local runtime and persisted session store (~/.minimaxby default, or~/.minimax-<name>with--profile <name>/MINIMAX_PROFILE).

Surface

Entry point

Best for

Interactive TUI

mcode [prompt]

Daily terminal coding, plan/diff review, interactive permissions, 
/btw
, and session management.

Headless CLI

mcode exec [prompt]

CI pipelines, shell automation, structured 
--output-schema
 runs, and batch evaluations.

Headless Diff Review

mcode exec review

Automated code review of staged, unstaged, and untracked local changes.

TypeScript SDK

@minimax-ai/code-sdk

Embed 
mcode
 in Node.js services, CI bots, or orchestrators with zero runtime dependencies.

Python SDK

minimax-code-sdk

Drive multi-turn async (
MCode
) or blocking (
SyncMCode
) threads from Python 3.10+ workflows.

ACP Server

mcode acp
 / 
@minimax-ai/code-acp

Connect editors and clients supporting Agent Client Protocol (Zed, JetBrains, Neovim, and others).

TypeScript SDK example
 (
npm install @minimax-ai/code-sdk
)

import
 
{
 
MCode
 
}
 
from
 
"@minimax-ai/code-sdk"
;

const
 
mcode
 
=
 
new
 
MCode
(
)
;

const
 
thread
 
=
 
mcode
.
startThread
(
{

 
cwd
: 
"/path/to/repo"
,

 
permission
: 
"smart"
,

}
)
;

const
 
turn
 
=
 
await
 
thread
.
run
(
"Diagnose and fix the failing test suite"
,
 
{

 
files
: 
[
"./ci.log"
]
,

 
timeoutMs
: 
10
 
*
 
60_000
,

}
)
;

console
.
log
(
thread
.
id
,
 
turn
.
finalResponse
,
 
turn
.
usage
)
;

Seepackages/code-sdk/README.mdfor streaming (runStreamed), thread resumption (resumeThread), and CLI binary resolution.

Python SDK example
 (
pip install minimax-code-sdk
 or 
uv add minimax-code-sdk
)

import
 
asyncio

from
 
minimax_code
 
import
 
MCode
, 
ThreadOptions

async
 
def
 
main
() 
->
 
None
:
 
client
 
=
 
MCode
()
 
thread
 
=
 
client
.
start_thread
(
ThreadOptions
(
cwd
=
"."
, 
permission
=
"smart"
))

 
turn
 
=
 
await
 
thread
.
run
(
"Summarize this repository in one sentence."
)
 
print
(
turn
.
final_response
, 
turn
.
usage
)

 
# Resume the same workspace session later by thread.id

 
resumed
 
=
 
client
.
resume_thread
(
thread
.
id
, 
ThreadOptions
(
cwd
=
"."
))
 
print
((
await
 
resumed
.
run
(
"List its top-level packages."
)).
final_response
)

asyncio
.
run
(
main
())

A synchronousSyncMCodeclient andrun_streamed()async generator are also included; seepackages/code-sdk-python/README.md.

Headless CLI & ACP launcher examples

#
 Headless JSON streaming or schema-constrained output in CI

mcode 
exec
 --cwd /path/to/repo --permission smart --output-format stream-json 
"
Fix lint errors
"

#
 Automated review of uncommitted workspace changes

mcode 
exec
 review --cwd /path/to/repo -o review-report.md

#
 Zero-dependency ACP launcher (answers ACP initialize immediately while reusing or bootstrapping mcode)

npx -y @minimax-ai/code-acp@latest acp

mcode acpsupports--profile <name>,contextWindowconfiguration and usage reporting, structuredmodelscatalogs withsession/set_model, and concurrentmcode/session/btwside questions.

## Quick start

### 1. Install MCode

Looking for the desktop app?Download MiniMax Code for macOS or Windows →(seeDesktop app and support).

Use the official installer for your platform. It installs the latest CLI, prepares a compatible Node.js runtime when needed, and does not requiresudoor administrator privileges. Alpine / musl Linux is not supported by the one-command installer.

macOS / Linux / WSL

curl -fsSL https://filecdn.minimax.chat/public/install.sh 
|
 bash

Windows (PowerShell)

irm https:
//
filecdn.minimax.chat
/
public
/
install.ps1 
|
 iex

The scripts install into~/.minimax-codeon macOS / Linux / WSL and%USERPROFILE%\.minimax-codeon Windows. The launchers arebin/mcodeandbin/mcode-toolson POSIX, ormcode.cmd/mcode.ps1andmcode-tools.cmd/mcode-tools.ps1on Windows. SetMCODE_INSTALL_DIRbefore installation to choose a different location. SeeUninstallto remove the CLI.

npm— if you already haveNode.js 22.19+ (22.x), 24.2+ (24.x), 25, or 26:

npm install -g @minimax-ai/code@latest --registry=https://registry.npmjs.org/ --ignore-scripts=false --include=optional --allow-scripts=@minimax-ai/code,better-sqlite3

The npm command uses the public registry, includes the optional SQLite dependency, and permits the package and SQLite installation scripts. See theinstallation guidefor version pinning and Node.js compatibility.

Reopen your terminal and verify the installation:

mcode --version
mcode --help

See the officialquick start,features, andtroubleshooting.

### 2. Sign in or bring your own API key

For a mainland China account:

mcode login

For a Global account:

mcode login --region global

Complete sign-in in your browser, then openmcodeand use/statusto check your account,/providerto manage credentials, and/modelto switch models or thinking effort. Runmcode logoutto sign out.

Token Plan requires an account with available credits. Builds from this repository and the published npm CLI@minimax-ai/code@0.8.5default to~/.minimaxfor user data (or~/.minimax-<profile>when--profile <profile>orMINIMAX_PROFILEis selected).MINIMAX_DATA_DIRorMAVIS_DATA_DIRcan override the data directory. The installer's~/.minimax-codeinstallation directory is separate from user data. SeeAccounts and databefore locating or removing configuration and sessions.

Use your own API key (BYOK: OpenAI, Anthropic, or Google Gemini)

BYOK does not require a MiniMax login. SetMCODE_PROVIDER_API_KEYin your current shell, then add a provider. Replace the example URL, API format, and model name with your provider's values:

mcode provider add --name my-provider --base-url https://example.com/v1 \
 --api-format openai-completions --model my-model \
 --api-key-env MCODE_PROVIDER_API_KEY --use
mcode

Supported--api-formatprotocols:openai-completions,openai-responses,anthropic-messages, andgoogle-generative-ai.

--usetests the first listed model before saving and selecting it; a failed connection test saves nothing. Omit--useto save without testing or changing the default model. For custom or local models, add--context-limit 32768 --output-limit 4096(positive safe integers applied to every repeated--model) and--support-imagewhen applicable. Inspect configured limits withmcode provider list --json. See themodel examplesfor environment setup, connection checks, and single-run--modeloverrides.

Providers added this way are stored undercustom_providerin the active profile'sconfig.yaml(including optional multi-key rotation viaoptions.apiKeys), whileminimax_apistays reserved for the official MiniMax API. Relays requiringAuthorization: Beareron an Anthropic-compatible endpoint can configure custom headers inconfig.yaml; seeThird-party relays and custom auth headers.

### 3. Work in your project

Open any repository and launch the interactive TUI, or pass an initial task directly:

cd
 /path/to/your/project
mcode 
"
Find a failing test, fix the implementation, and run the relevant tests.
"

Runmcode init .to analyze the codebase and generate project guidance inAGENTS.md. Resume work later withmcode --continue(latest workspace session) ormcode --session(interactive picker).

Action

Shortcut / Command

Send a message or steer the running turn

Enter
 (or 
/steer <message>
)

Queue a follow-up while a turn is running

Alt+Enter

Ask a concurrent side question without interrupting

/btw <question>

Reference a workspace file or directory

@

Toggle Plan Mode / review full plan

Shift+Tab
 (
Ctrl+O
 in Plan Review)

Switch permission modes (
ask
, 
auto
, 
full
)

Alt+M
 (or 
/permission
)

Review local git changes / manage Goal or Tasks

/review
 · 
/goal
 · 
/tasks

Inspect context, compact, fork, or rewind history

/context
 · 
/compact
 · 
/fork
 · 
/rewind

Manage models, MCP servers, plugins, and preferences

/model
 · 
/mcp
 · 
/plugins
 · 
/settings

Interrupt a running task or close a panel

Esc

Lightweight conversational mode & interactive starter examples

Lightweight conversations (--mode lightweight): For quick Q&A without workspace context or tool schemas, start a new root session withmcode --mode lightweight "Explain how DNS caching works."ormcode exec --mode lightweight "Summarize the CAP theorem."Lightweight mode omits workspace instructions, Skills, memory blocks, MCP schemas, and local file tools. Session mode is fixed at creation (cannot combine with--sessionor--continue; subagents,/compact, and ACP remain standard).

Hands-on Pocket Pet example: Build a zero-dependency browser focus companion in two prompts:

git clone https://github.com/MiniMax-AI/minimax-code.git

cd
 minimax-code
node examples/pocket-pet/setup.mjs ../my-pocket-pet

cd
 ../my-pocket-pet 
&&
 node serve.mjs

Openhttp://127.0.0.1:4173(or preview the finished app directly from this checkout withnode examples/pocket-pet/serve.mjs finishedand?demo=1). Asking the CLI to edit code requires a MiniMax account with available credits or a compatible BYOK API; model calls may incur charges.

Pocket Pet walkthrough·Recorded demos·Small code-repair example·Models, search, and MCP examples

## Bunny coordinator (Preview)

Version0.8.5open-sourcesBunny, MiniMax Code's long-horizon coordinator agent ("AI Chief") insidepackages/local-runtime-v2/src/service/bunnyandpackages/tui/src/tui/features/bunny. Rather than scattering context across isolated chat threads, Bunny maintains one continuous main conversation backed by:

* Working-state ledger & segment compaction: Persists spaces, active objectives, and task state in a dedicated SQLite store (bunny-store) while compacting older conversation segments in place.
* Spaces & delegated Assignments: Organizes parallel workstreams into Spaces, dispatches long-running implementation tasks in the background, and verifies deliverables with read-only helper subagents (exploreandverifier).
* Dedicated TUI workflow: Switch or clear the active workline with/space [query | clear], browse delivered files and jump to the producing task session with/library, inspect running tasks via/tasks, and start a fresh conversation segment in place with/new-bunny [message].

Trying Bunny: In public production releases, Bunny is currently gated behind account rollout policy (prodbuilds default to off until enabled by policy, and the--bunnyCLI flag is reserved for internal distribution builds). When running a source build from this repository—or an environment wherebunny.enabled: trueis active inconfig.yaml—opt into Bunny's main conversation in the interactive TUI with:

MCODE_TUI_DEFAULT_AGENT=bunny pnpm mcode

## Architecture and source build

TUI / exec / ACP → CliService → Local Applications → Session / Turn / Bunny / Agent Services → Pi / Model Providers / Sandboxed Tools

Path

Role in this distribution

packages/tui

Interactive terminal UI, headless 
mcode exec
 / 
exec review
, and 
mcode acp
 server.

packages/local-runtime-v2

In-process session, queue, turn, compaction, memory, and Bunny coordinator services.

packages/harness
 & 
packages/agent-core

Agent execution loop, prompt assembly, token accounting, cache breakpoints, and stream recovery.

packages/agent-modules/*

Modular runtime capabilities: 
context-manager
, 
mcp
, 
permission
, 
plugin-hooks
, 
skills
, 
goal
, 
cron
, 
background-task
, 
runaway-guard
, 
system-reminder
, 
session-report
, 
conversation-contract
.

packages/agent-tools
 & 
packages/browser-core

File/search/bash tools, QuickJS PTC 
run_code
 sandbox host, and controlled-tab headless Chrome automation.

packages/local-runtime
, 
packages/oauth-core
, 
packages/mcode-tools-host

SQLite storage, permissions, channel bridges, MiniMax OAuth profiles, and short-lived tool token leases.

packages/code-sdk
, 
packages/code-sdk-python
, 
packages/code-acp

Official TypeScript SDK, Python SDK, and zero-dependency ACP 
npx
 bootstrapper.

third_party/pi-mono
 & 
third_party/sandbox-runtime

Vendored model/TUI foundation and cross-platform OS sandbox runtime with native integrity checks.

### Build from source

To develop MCode or run this checkout directly, install Git,Node.js 22.19+ (22.x), 24.2+ (24.x), 25, or 26, andpnpm 9.12.0. On Windows, keep the checkout on a local NTFS volume outside cloud-synced folders; the preflight script below checks the volume before pnpm creates workspace links.

git clone https://github.com/MiniMax-AI/minimax-code.git

cd
 minimax-code
node scripts/check-windows-source-location.mjs
pnpm install --frozen-lockfile
pnpm build
pnpm mcode

The first build requires internet access to fetch public npm dependencies and the integrity-checkedmcode-toolsbundle. See thesource installation guidefor pnpm setup, system dependencies, and updates. To run your built CLI inside another project:

node /absolute/path/to/minimax-code/dist/cli.js

This repository tracksMiniMax Code 0.8.5(package.jsonandpackages/tui/package.json). Installing the published npm package and building from source are separate paths; matching version strings do not prove identical build provenance. Seesource status and evidence baselineandarchitecture boundaries.

## Uninstall

Close running MCode sessions (including editor ACP integrations) before uninstalling. Locate the active binary first withcommand -v mcode(macOS / Linux / WSL) orGet-Command mcode -All(PowerShell), then expand the matching installation method below. The current official install scripts donotprovide an uninstall flag.

Remove an official script installation, npm global package, or optional user data

#### Installed with the official script

The commands below remove the default installation directory, including launchers, downloaded releases, and any installer-managed Node.js runtime. SubstituteMCODE_INSTALL_DIRif you used a custom path. Inspect the directory first: early source builds stored user data under~/.minimax-code, and a custom data directory can overlap the installation. Back up any configuration or sessions you want to keep before deleting it.

macOS / Linux / WSL

rm -rf -- 
"
$HOME
/.minimax-code
"

Remove the# MiniMax Code CLIcomment and the following PATH line (export PATH="/absolute/install/path/bin:$PATH", orfish_add_path -g "/absolute/install/path/bin"for fish) from the shell profile the installer updated (~/.zshrc,~/.bashrc/~/.bash_profile/~/.profile, or~/.config/fish/config.fish). Preserve unrelated PATH entries. The installer skips this edit whenMCODE_NO_MODIFY_PATHwas set or the path was already present.

Windows (PowerShell)

Remove-Item
 
-
LiteralPath 
"
$
env:
USERPROFILE
\.minimax-code
"
 
-
Recurse 
-
Force

OpenEdit environment variables for your account, edit the userPath, and remove only the installation directory entry (default%USERPROFILE%\.minimax-code, which may appear expanded). The Windows installer updates user Path rather than your PowerShell profile;MCODE_NO_MODIFY_PATHskips that persistent update.

#### Installed with npm or built from source

Use the same npm installation/prefix you used to install MCode:

npm uninstall -g @minimax-ai/code

For a source checkout, save your work and remove only the directory you cloned; seeUpdate or remove. Reopen your terminal (fully restart editors for integrated terminals) and re-runcommand -v mcodeorGet-Command mcode -Allto confirm removal.

#### Optional: delete local user data

Uninstalling the CLI leaves separately stored user data in place. Confirm your active data directory viaAccounts and dataand back up anything you need—other MCode installations may share it. For the default~/.minimaxdirectory only:

#
 macOS / Linux / WSL — permanently deletes default user data

rm -rf -- 
"
$HOME
/.minimax
"

#
 Windows — permanently deletes default user data

Remove-Item
 
-
LiteralPath 
"
$
env:
USERPROFILE
\.minimax
"
 
-
Recurse 
-
Force

Named profiles use~/.minimax-<profile>, andMINIMAX_DATA_DIR/MAVIS_DATA_DIRselect custom paths. Delete only specific directories you intend to discard (never use wildcards), and remove any MCode environment variables you added to shell profiles.

## Documentation and contributing

* Guides:Installation and updates·Examples·TUI changelog·TUI status line
* Extensibility:Authoring a Plugin·Plugin V1 package format·Hook messages
* SDKs & ACP:TypeScript SDK·Python SDK·ACP launcher
* Project & governance:Technical Report (arXiv)(PDF) ·All documentation·Architecture·Capabilities & privacy boundaries·Contributor guide·Security policy

English is the primary documentation language. TheSimplified Chinese READMEmirrors this page.

For now, code and documentation pull requests are accepted only from repository collaborators. If you are not a collaborator but have an idea or proposal, pleaseopen an issueso we can discuss it. Remove secrets, account details, and private project content from reports.

## Desktop app and support

Download for macOS or Windows·Report a problem or ask a question

This repository also hosts issue reporting for the MiniMax Code desktop app. The published source covers the terminal TUI, headless CLI, SDKs, ACP, and embedded local runtime; it does not include the desktop application's UI source. Select the affected product when filing an issue. For a desktop bug, include the app version, operating system, and a log upload ID if available fromSettings → General → Upload logs. For a CLI bug, includemcode --version, your entry surface, and a minimal reproduction. Remove credentials and private project content from reports.

## Feedback and contact

Channel

Use it for

GitHub Issues

Public bug reports, feature requests, and questions about the CLI, SDKs, ACP, or desktop app.

MiniMaxCode@minimax.io

General feedback and support inquiries.

security.mcode@minimax.io

Private vulnerability reports. Send reproduction details and redacted evidence here; see 
Security
.

Discord

Community discussion and feedback.

Feishu feedback group QR code

Chinese-language community feedback. Scan with Feishu, or find the QR code in the Chinese desktop app under the user menu → 
Contact us → Feishu
.

Follow@MiniMax_Code on Xfor updates. Keep vulnerability details, credentials, and private project content out of public issues and community chats.

## Citation

If you find MiniMax Code or our harness efficiency framework useful in your research or engineering work, please cite our technical report:

@misc
{
minimaxcode2026harness
,
 
title
=
{
MiniMax Code: Harness Engineering for Agent Efficiency
}
,
 
author
=
{
{MiniMax Code} and Bowen Mao and Canyu Cai and Chenhao Zhang and Chunfu Zhou and Dian Li and Dongyang Lian and Fanjing Luo and Guang Zheng and Hanyu Wang and Haotian Long and Hezijian Xiao and Honglin Wang and Hongyan Li and Jiachen Yu and Jiahao Zheng and Jue Dong and Junjie Yan and Kewei Li and Li Xiong and Lirui Wang and Minlong Zhou and Peng Yu and Qihua Han and Qiyue Sun and Shijie Xie and Shuangyuan Wang and Sijie Tong and Tao He and Wenhui Gu and Xiaojie Wu and Xiaoyu Que and Xihao Song and Yan Zhang and Yixuan Diao and Yonghong Duan and Yuan He and Yuan Li and Yuping Guo and Yuting Tao and Zhen Wang and Zhixuan Li and Zijie Han
}
,
 
year
=
{
2026
}
,
 
eprint
=
{
2612.13801
}
,
 
archivePrefix
=
{
arXiv
}
,
 
primaryClass
=
{
cs.SE
}
,
 
url
=
{
https://arxiv.org/abs/2612.13801
}

}

## License

First-party code defaults toMIT. Existing file-level and package-level licenses remain in place. Seethird-party noticesandlicense statusfor dependencies, assets, andmcode-tools.