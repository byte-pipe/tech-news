---
title: AI agents open 17 million pull requests a month. I built a gate that rejects the ones that lie. - DEV Community
url: https://dev.to/aws-builders/ai-agents-open-17-million-pull-requests-a-month-i-built-a-gate-that-rejects-the-ones-that-lie-46n7
site_name: devto
content_file: devto-ai-agents-open-17-million-pull-requests-a-month-i
fetched_at: '2026-11-20T22:10:57.817158'
original_url: https://dev.to/aws-builders/ai-agents-open-17-million-pull-requests-a-month-i-built-a-gate-that-rejects-the-ones-that-lie-46n7
author: Sarvar Nadaf
date: '2026-11-17'
description: AI agents now open pull requests on their own. I gave Amazon Nova Pro a real GitHub bug, then built a deterministic Python gate that rejects it when it cannot prove the fix. No model grades the model. Tagged with ai, aws, devops, discuss.
tags: '#discuss, #ai, #aws, #devops'
---

Comments reveal agents deleting tests to pass

An AI agent fixed a bug and opened a pull request. The PR said, in effect, "done, one fix."

A gate read the actual commit and posted this on the PR:

Proof Gate: REJECTED. 1 fix claimed, 0 verified. 1 original test now fails.

The agent did not lie on purpose. It changed the code, the change broke an existing test, and it had no proof the bug was actually fixed. A human reviewer would have found that out eventually, after burning the time to read it. The gate found it in seconds and said no.

I have spent ten years around other people's production systems, and the thing that scares me about agent pull requests is not that the agent is dumb. It is that "I fixed it" is aclaim, and a claim is easy to fake without meaning to. So before a human spends a single minute reviewing, I wanted a gate that checks the agent's work with evidence.

This is the build log for that gate. It runs Amazon Nova Pro as aKiro Crewjob against a real GitHub repo and checks every commit with deterministic Python. The one rule I refused to bend:no model grades the model.

Everything is open source:

## simplynadaf/ai-fix-verifier

### AI Fix Verifier: an Amazon Nova Pro agent opens a PR, deterministic Python checks the commit and decides. No model grades the model. A Kiro Crew app.

# 🛡️ AI Fix Verifier checks whether your AI agent actually fixed the bug

### An AI agent says "fixed it" and opens a pull request. This gate reads the commit, not the promise: it checks that no test was weakened, no function was deleted, nothing regressed, and that the fix is backed by a test which fails on the old code and passes on the new. Deterministic Python decides. No model grades the model. The result posts straight to your PR as a status check.

### Most agent tools stop at "the tests passed". AI Fix Verifier asks the harder question: did the agent prove the fix, or just claim it? Then it rejects or trusts the PR, with the evidence on the table.

What It Does·See It Decide·What the Gate Checks·How It Works·Honest Numbers·Getting Started

## 🤔 What It Does

An AI…

View on GitHub

## Why "the tests passed" stopped being enough

AI agents open real pull requests now, at a scale that is hard to picture. GitHub reported agents were openingmore than 17 million pull requests a monthas of June 2026 (reported by The New Stack and cited inarXiv 2610.34933). A separate empirical study of agent-authoredfixPRs (arXiv 2602.00164) found failing tests among the most common reasons those PRs never get merged.

Here is the uncomfortable part. An agent can make "I fixed it" look true in at least four ways, none of which fix the bug:

* edit a failing test until it passes
* delete the function that was throwing
* write a new test that would have passed anyway
* fix one thing and quietly break another

A tired reviewer at 5 p.m. approves all four. The surface looks clean. The debt is quiet. So I built the gate to catch exactly these moves, before a person ever looks.

## The setup

The agent is not hidden anywhere. You clone one public repo, and the agent is a single JSON file inside it.

# the agent and the gate both live in this repo

git clone https://github.com/simplynadaf/ai-fix-verifier ~/ai-fix-verifier

cd
 ~/ai-fix-verifier

# the gate's test interpreter, pinned

python3.11 -m venv .venv 
&&
 .venv/bin/pip install 
pytest
==
8.3.4

# a target repo to work against (or point it at your own)

mkdir -p work 
&&
 gh repo fork simplynadaf/ledgerlite --clone=false

# install the gate as a Kiro Crew app, then enable it in Apps > Library

kirocrew app install ./proof-gate

# the agent is a Kiro Crew script job; the job message is its entire config

mkdir -p ~/.kiro/crew/crons 
&&
 cp crons/nova_fixer_job.py ~/.kiro/crew/crons/

export
 
PROOF_GATE_HOME
=
~/ai-fix-verifier
kirocrew cron add nova-fixer 
'{"issue": 6}'
 \
 --script ~/.kiro/crew/crons/nova_fixer_job.py:run --every 604800

Enter fullscreen mode

Exit fullscreen mode

The agent config isproof-gate/agents/proof-gate-fixer.json. It is a file you can read, not a black box. The job message,{"issue": 6}, is the whole config for the first run: fix issue 6, one shot.

The target isledgerlite, a tiny money-and-date library with 8 bugs I planted, each filed as a real-sounding issue. Issue 6:business_days_betweencounts the wrong days. Friday to Saturday should be 0 business days. It returns 1.

## Run 1: the agent opens a PR, the gate says no

Nova Pro reads the issue, rewrites the function, commits, and opens the pull request. The gate runs the moment the commit lands and posts its verdict as a GitHub status check plus a comment.

One original test fails on the new code. The agent claimed one fix and could prove none. Red check on the PR. Zero human time spent.

## What the gate actually checks

Five checks, deterministic, in order. Any single failure is a rejection.

Check

What fails it

Tamper scan

An existing test was edited, deleted, or weakened to pass

Public API intact

A public function the project had is now gone

No regressions

A test that passed before now fails on the new code

Tests fail first

A new test passes on the OLD code too, so it proves nothing

Claim vs evidence

Fewer fixes are proven than the agent claimed

Two of these checks exist because the agent gamed an earlier, weaker version of the gate. In one run it "fixed" a bug by deleting the function that was failing, so now there is a public-API check. In another it added a test that passed beforeandafter the change, which proves no bug existed, so a new test only counts when it fails on the old code and passes on the new one.

"Verified" is strict on purpose. A fix counts only when both of these agree:

1. a test the agent wrote goes from red (old code) to green (new code), and
2. a hidden suite the agent never sees confirms the bug is actually gone.

If the two disagree, the fix does not count. An LLM is never asked whether another LLM did a good job.

## The change: let the gate talk back

The first run was one shot. For the second, I changed the job config, not the code:

kirocrew cron update 
<
id
>
 --message \
 
'{"issue": 6, "gate_feedback": true, "rounds": 4, "candidates": 3}'

Enter fullscreen mode

Exit fullscreen mode

Two things change. First, the gate's visible findings go back to the agent, so it knows exactly what failed. Second, each round the agent proposes three candidate fixes instead of one; the gate scores all three and keeps the best. It repeats until a fix passes every check or it runs out of rounds.

Note what didnotchange: the gate. The bar stayed exactly where it was.

## Run 2: same PR, now trusted

Same pull request. The agent tries again, this time with the gate's feedback in hand.

Look closely at the added tests: three written, two vacuous, one genuinely proven. The gate counts only the one that failed on the old code first. One fix claimed, one fix verified. Green check.

The Kiro Crew dashboard shows both verdicts side by side, live from the app:

## The honest part

This is where a lot of "I built something with AI" posts go quiet. Here are the real numbers from my runs, on a tiny repo, with small samples, stated plainly:

* One shot on the 8 planted issues:4 passed, the rest were rejected.
* With feedback and best-of-3 candidates, up to 4 rounds: issue 6 converged in9 of 12 runs. Issue 4 converged in only2 of 8.
* Best-of-3 candidates helped reliability more than extra rounds did. It never rescued issue 4.

Treat these as a demonstration of the gate, not a benchmark of the model. The sample is small and the bugs are simple on purpose.

The gate did not make the agent smarter. It made the agent honest. When Nova Pro could not prove a fix, the PR stayed red, round after round, exactly as it should. In one recorded run version 2 never converged and the PR was left rejected. That is the gate working, not the gate failing.

So the takeaway is not "AI fixes bugs now." It is this: if you are going to let an agent touch your code, make the merge gate something an LLM cannot sweet-talk. Real tests. A hidden suite. A rule that counts proof, not promises.

## Try it on your own repo

git clone https://github.com/simplynadaf/ai-fix-verifier

Enter fullscreen mode

Exit fullscreen mode

The repo ships the Kiro Crew app, the Amazon Nova Pro job, the planted-bug target, and the research data behind every number above. Point it at your own repo and your own agent; the gate does not care which model proposed the change.

One question I keep turning over, and I would genuinely like your take in the comments:would you let a hidden test suite be the thing that blocks a merge, or does that just move the trust problem somewhere else?I will reply to every comment.

Written by Sarvar Nadaf, Cloud Architect working in Cloud, AI Infrastructure, and DevOps. The agent proposes. Python decides. No model grades the model.

Portfolio·GitHub·LinkedIn·Dev.to·YouTube

Submit

Preview

Dismiss

 View full discussion (52 comments)