---
title: 'GitHub - NVIDIA/SkillEvaluator: Multi-tier framework for evaluating AI agent skills with quality gates, semantic overlap detection, synthetic evaluation dataset generation, and live agent evaluation that measures how skills affect agent behavior. · GitHub'
url: https://github.com/NVIDIA/SkillEvaluator
site_name: github
content_file: github-github-nvidiaskillevaluator-multi-tier-framework-f
fetched_at: '2026-11-16T06:00:11.880970'
original_url: https://github.com/NVIDIA/SkillEvaluator
author: NVIDIA
description: Multi-tier framework for evaluating AI agent skills with quality gates, semantic overlap detection, synthetic evaluation dataset generation, and live agent evaluation that measures how skills affect agent behavior. - NVIDIA/SkillEvaluator
---

main
Branches
Tags
Go to file
Code
Open more actions menu

## Latest commit

 

## History

541 Commits
541 Commits

## Folders and files

Name
Name
Last commit message
Last commit date
.github
.github
 
 
ci
ci
 
 
config
config
 
 
docs
docs
 
 
examples
examples
 
 
fern
fern
 
 
scripts
scripts
 
 
skills/
skillevaluator
skills/
skillevaluator
 
 
src/
skillevaluator
src/
skillevaluator
 
 
tests
tests
 
 
.dockerignore
.dockerignore
 
 
.gitattributes
.gitattributes
 
 
.gitignore
.gitignore
 
 
.gitleaks.toml
.gitleaks.toml
 
 
.gitleaksignore
.gitleaksignore
 
 
CHANGELOG.md
CHANGELOG.md
 
 
CITATION.cff
CITATION.cff
 
 
CODE_OF_CONDUCT.md
CODE_OF_CONDUCT.md
 
 
CONTRIBUTING.md
CONTRIBUTING.md
 
 
Dockerfile
Dockerfile
 
 
GOVERNANCE.md
GOVERNANCE.md
 
 
LICENSE
LICENSE
 
 
Makefile
Makefile
 
 
NOTICE
NOTICE
 
 
README.md
README.md
 
 
RELEASING.md
RELEASING.md
 
 
SECURITY.md
SECURITY.md
 
 
SUPPORT.md
SUPPORT.md
 
 
THIRD_PARTY_NOTICES.md
THIRD_PARTY_NOTICES.md
 
 
pyproject.toml
pyproject.toml
 
 
sonar-project.properties
sonar-project.properties
 
 
uv.lock
uv.lock
 
 
View all files

## Repository files navigation

# SkillEvaluator

📺Livestream:Ask the Experts: Evaluating Agent Skills

SkillEvaluator checks AI agent skills and measures their effect on task results:
start with quality checks, then compare runs with and without a skill.

Agent skills are folders of instructions and supporting files defined by theAgent Skills specification. SkillEvaluator is part of
theNVIDIA Verified Skills pipeline.

## Get started

Three ways in, one CLI, same results.

1. Run the CLI directly

2. Add it to your repo via CI

3. Wire it to your agent

Install (oruv tool install):

pip install skillevaluator

Run all Tier 1 checks, no API key:

skillevaluator validate \
 ./my-skill --tiers 1

Or run from a clone:Quickstart.

Check changed skills on every pull request. On GitHub, run:

skillevaluator ci init

It opens a setup PR. On GitLab, copy theCI template.

Add theSkillEvaluator skillto Claude Code, Codex or any skill-aware agent:

npx skills add \
 NVIDIA/SkillEvaluator

Then ask:"Is my skill any good?"No Node.js?Copy the folder.

Guides:installation,CI setup(GitHub,GitLab,report examples) andagent skill.

## Quickstart

Both paths use bundledtext-analyzer.

Start here

Requires

First result

Run without an LLM

Git and uv

A deterministic quality score and findings

Use NVIDIA Build

Git, uv, and a Build API key

Model-backed rubric scores and feedback

Installuvand Git,
then get the example:

git clone --depth 1 https://github.com/NVIDIA/SkillEvaluator.git

cd
 SkillEvaluator

uv provisions Python 3.13 and dependencies. For standalone installation, seeInstallation.

### Run without an LLM

uv run --python 3.13 skillevaluator quality-check \
 src/skillevaluator/tier3/reference_skills/text-analyzer \
 -r cli -r json -o reports/first-quality

No API key, scanner, GPU or Docker is needed. The example scores86.2/100 (B),
exits0and savesreports/first-quality/skillevaluator-quality.json. The
passing threshold defaults to 70.

This checks static quality; publication evidence staysINCOMPLETE. Security
needs scanners; agent impact needs live evaluation. Replace the example path
with your skill directory. See thekeyless walkthrough.

### Use NVIDIA Build

Eligible NVIDIA Developer Program members can use NVIDIA-hosted endpoints forfree prototyping, subject toaccess terms and rate limits.

1. Sign in atbuild.nvidia.comand complete enrollment.
2. Open a model page, selectGet API Key, and generate your key.
3. Set the provider and key in the same terminal, then run the rubric check:

export
 SKILL_EVAL_LLM_PROVIDER=nv_build

export
 NVIDIA_API_KEY=
'
nvapi-...
'

uv run --python 3.13 --extra llm skillevaluator rubric-eval \
 src/skillevaluator/tier3/reference_skills/text-analyzer \
 -r cli -r json -o reports/first-build

The command sends skill documentation to the model and saves feedback inreports/first-build/skillevaluator-rubric.json. No agent runtime or Docker is
needed. Completed evaluations can still fail rubric thresholds.

The same key supports Tier 2 embeddings and supported Tier 3 agents. See theBuild walkthroughorprovider configuration.

## Three-tier overview

Each tier is independent. Add its extra to your command:

Tier

Question

Example after setup

Additional setup

Tier 1: Validation

Is the skill safe, well-formed and 
harness-compatible
?

uv run skillevaluator tier1 ./my-skill --no-llm

External scanners for full static coverage; a provider and model clients enable LLM checks

Tier 2: Deduplication

Does guidance repeat or overlap?

uv run --extra tier2 skillevaluator tier2 ./my-skill

Embeddings and chat; add 
--catalog ./skill-catalog.json
 for inter-skill comparison

Tier 3: Live Evaluation

Does the skill help the agent?

uv run --extra tier3 skillevaluator tier3 ./my-skill

Provider access, a supported agent, and a running sandbox (Docker by default)

Tier 1 fetches pinned, verified SkillSpector and Gitleaks releases when they
are missing; Semgrep is optional. Seescanners.--no-llmdoes not remove scanner requirements; a scanner that cannot run isINCOMPLETEand exits nonzero.SkillSpectorprovides specialized skill
security scanning;Harbor, the
open-source agent evaluation framework, powers sandboxed agent runs.

Tier 2 reports when inter-skill comparison did not run. Tier 3 autopilot reuses
sources or creates one skill-grounded case with limited coverage. Seetier guides.

## Run the combined pipeline

After setting up the provider, scanners, and agent sandbox, run all three tiers:

uv run --python 3.13 --extra all skillevaluator doctor --env-mode docker
uv run --python 3.13 --extra all skillevaluator validate ./my-skill

doctorchecks readiness, not inference success.validateruns all tiers with
autopilot for skills. Use--tiers 1,2to skip live evaluation or--tiers 1for
static checks.--no-autopilotrequires an existing source. Other artifact types
retain their applicable stages.

Tier 1 gatesvalidate. Tier 2 gates unless--no-block-on-dedupis set;
Tier 3 gates only with--block-on-agent-eval. Model and managed-sandbox usage
can incur charges; seeruntime and cost.

Standalone generation needs substantiveevals/EVAL.mdguidance, a--promptfile with task requests and outcomes, or matching retained traces.--forcebelow replaces the autopilot starter;--refinerefines it. Explicit--grounding skillpermits skill-only starters. Review cases; templates omit
unauthored negatives.

uv run --python 3.13 --extra tier3 skillevaluator tier3 create-eval-dataset ./my-skill --full --prompt eval-guidance.md --force

## Run from a source checkout

Useuv run --python 3.13with the relevant extra. SeeInstallationfor extras and standalone upgrades.

## Research and citation

Resources:paper,PDF,DOI,BibTeX, and theNVIDIA Developer blog.
Cite the paper and record the SkillEvaluator release or commit; seeCITATION.cff.

## Documentation

Seethe documentationfor
setup, tier guides, reports, CI integration, CLI reference, andperformance dashboard.

## Installation and third-party software

Follow theinstallation guideto choose the full installation or a smaller per-tier setup.

This project will download and install additional third-party open source
software projects. Review the license terms of these open source projects before
use.

## Contributing

ReadCONTRIBUTING.mdand run:

make lint 
&&
 make 
test
 
&&
 make build

Seeproject governanceand theCode of Conduct.

## Support

Support level:Experimental. Community-supported, best-effort, with no SLA
or NVIDIA enterprise support entitlement. Report bugs and feature requests throughGitHub Issues; seeSUPPORT.md.

## Security

Report suspected vulnerabilities using the private process inSECURITY.md. Do not disclose security issues in a public GitHub
issue.

## Releases

Release changes are recorded inCHANGELOG.mdandGitHub Releases.

## License

Apache License 2.0 — seeLICENSE,NOTICE, andTHIRD_PARTY_NOTICES.md.

Copyright (c) 2026 NVIDIA CORPORATION & AFFILIATES. All rights reserved.