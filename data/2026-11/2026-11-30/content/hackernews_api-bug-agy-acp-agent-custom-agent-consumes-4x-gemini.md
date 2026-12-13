---
title: '[Bug]: agy acp --agent <custom-agent> consumes 4x Gemini quota per token in 1.5.17 vs 1.5.16 · Issue #1890 · google-antigravity/antigravity-cli · GitHub'
url: https://github.com/google-antigravity/antigravity-cli/issues/1890
site_name: hackernews_api
content_file: hackernews_api-bug-agy-acp-agent-custom-agent-consumes-4x-gemini
fetched_at: '2026-11-30T06:00:24.518652'
original_url: https://github.com/google-antigravity/antigravity-cli/issues/1890
author: bloopernova
date: '2026-11-29'
description: 'Antigravity CLI Version 1.5.17 (regressed vs 1.5.16) Environment Context OS: Linux x86_64 (Fedora 45) Shell: bash Terminal Emulator: not applicable (reproduced via headless agy acp stdio client) Runtime Version: Antigravity CLI 1.5.16 vs...'
tags:
- hackernews
- trending
---

# [Bug]: agy acp --agent <custom-agent> consumes 4x Gemini quota per token in 1.5.17 vs 1.5.16#1890

Done
Done
[Bug]: agy acp --agent <custom-agent> consumes 4x Gemini quota per token in 1.5.17 vs 1.5.16
#1890
Labels
1.5.17
ACP
bug
Something isn't working
comp:agent capabilities
Background Tasks & Subagents, Permissions, Sandbox
comp:billing/quota
Live quota, credit reporting, SMS eligibility checks
comp:customizations
Plugins & Skills, MCP, Status Line, Window Title
regression issue
To spot regression issues from previous updates
subtype:ubuntu/Linux
Ubuntu/Linux build, execution, or keybinding issues

## Description

mascarenhas
opened 
on Nov 26, 2026
Issue body actions

### Antigravity CLI Version

1.5.17 (regressed vs 1.5.16)

### Environment Context

* OS:Linux x86_64 (Fedora 45)
* Shell:bash
* Terminal Emulator:not applicable (reproduced via headlessagy acpstdio client)
* Runtime Version:Antigravity CLI 1.5.16 vs 1.5.17 (consumer OAuth plan, Gemini Models)
* Hardware Details:x86_64 desktop, single isolated process per run (no concurrent sessions)

### Steps to Reproduce

Summary

Starting inagy1.5.17, runningagy acp --agent <custom-agent>consumesexactly 4.00× Gemini weekly and 5-hour quota per tokencompared to1.5.16on the exact same custom agent, model, and prompt. On the default agent (agy acpwithout--agent), 1.5.16 and 1.5.17 consume the exact same quota per token. Nothing in the 1.5.17 release notes mentions a 4× multiplier for custom agents.

Minimal reproduction

1. Create an empty directory with a.git/folder and a minimal custom agent (no tools, minimal 1-line prompt) at.agents/agents/notools-custom.md:---name:notools-customdescription:Minimal custom agent with no toolsmainAgent:truesubagent:falsetools:[]inheritCustomizations:falseexcludeDefaultComponents:true---You are a terse assistant. Answer directly.
2. Check baseline quota until two consecutive reads agree:AGY_CLI_DISABLE_AUTO_UPDATE=1 agy -p"/usage"--output-format jsonRecordremaining_fractionforgemini-weeklyandgemini-5hunderGemini Models.
3. Run one turn againstagy acp --agent notools-customwithGemini 4 Neon (XHigh)using a minimal stdio ACP client (initialize→authenticate→session/newwithmcpServers: []and no_meta→session/set_model→session/prompt, then exit):importjson,os,subprocess,sys,threadingbinary,work,prompt=sys.argv[1],sys.argv[2],sys.argv[3]extra=sys.argv[4:]# e.g. ["--agent", "notools-custom"]proc=subprocess.Popen(
 [binary,"acp",*extra],cwd=work,env={**os.environ,"AGY_CLI_DISABLE_AUTO_UPDATE":"1"},stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,text=True,bufsize=1,
)results,lock,nid={},threading.Condition(), [0]defsend(obj):proc.stdin.write(json.dumps(obj)+"\n")proc.stdin.flush()defreq(method,params):nid[0]+=1rid=nid[0]send({"jsonrpc":"2.0","id":rid,"method":method,"params":params})withlock:whileridnotinresults:lock.wait(timeout=300)returnresults.pop(rid)defreader():forlineinproc.stdout:msg=json.loads(line)if"method"inmsgand"id"inmsg:send({"jsonrpc":"2.0","id":msg["id"],"error": {"code":-32601,"message":"unsupported"}})elif"id"inmsg:withlock:results[msg["id"]]=msglock.notify_all()threading.Thread(target=reader,daemon=True).start()try:init=req("initialize", {"protocolVersion":1,"clientCapabilities": {"fs": {"readTextFile":False,"writeTextFile":False},"terminal":False}})methods=(init.get("result")or{}).get("authMethods")or[]ifmethods:req("authenticate", {"methodId":methods[0]["id"]})res=req("session/new", {"cwd":work,"mcpServers": []})["result"]sid=res["sessionId"]pick=next(m["modelId"]forminres["models"]["availableModels"]if"Neon (XHigh)"inm["name"])req("session/set_model", {"sessionId":sid,"modelId":pick})req("session/prompt", {"sessionId":sid,"prompt": [{"type":"text","text":prompt}]})print("session:",sid)finally:proc.terminate()proc.wait(timeout=10)Prompt used (with a fresh UUID nonce per run to avoid caching):Nonce <uuid>. List the first 25 prime numbers, give their sum, and state in one sentence why 1 is not prime. Then stop.
4. Re-readAGY_CLI_DISABLE_AUTO_UPDATE=1 agy -p "/usage" --output-format jsonuntil two consecutive reads agree, and compare the quota delta against the token usage recorded in~/.gemini/antigravity-cli/conversations/<session>.db(gen_metadata).
5. Repeat step 2–4 withagy1.5.16vs1.5.17, and as a control without--agent(default agent).

### Expected Behavior

A custom agent with no tools and a minimal prompt should draw Gemini quota at the same per-token rate in 1.5.17 as in 1.5.16 and as the default agent (~$6.00 API-equivalent per weekly percentage point on Gemini 4 Neon).

### Actual Behavior / Error Screenshots

In 1.5.17,--agent notools-customdrawsexactly 4.00×the Gemini weekly and 5-hour quota per token compared to 1.5.16 and compared to the default agent in 1.5.17.

Normalizing each run by native Neon token usage at API rates ($3/M uncached input, $15/M output; 0 cached tokens on fresh sessions):

Run

agy
 version

agentScript

streamGenerateContent
 calls

Native Neon tokens (in / out)

API equiv. ($)

Weekly Δ (pp)

5h Δ (pp)

$/weekly pp

Relative burn

agy acp --agent notools-custom

1.5.16

true

2

740 / 2,441 (2,307 thinking + 134 resp.)

$0.038835

0.006470 pp

0.025886 pp

$6.0022

1.00×

agy acp --agent notools-custom

1.5.17

true

2

737 / 3,066 (2,924 thinking + 142 resp.)

$0.048201

0.032133 pp

0.128532 pp

$1.5001

4.001×

agy acp
 (default agent, run 1)

1.5.16

false

2

12,007 / 2,868

$0.079041

0.013173 pp

0.052696 pp

$6.0004

1.00×

agy acp
 (default agent, run 2)

1.5.16

false

2

12,009 / 2,741

$0.077142

0.012857 pp

0.051421 pp

$6.0001

1.00×

agy acp
 (default agent, run 1)

1.5.17

false

2

12,001 / 3,317

$0.085758

0.014293 pp

0.057173 pp

$5.9999

1.00×

agy acp
 (default agent, run 2)

1.5.17

false

2

12,003 / 3,014

$0.081219

0.013536 pp

0.054145 pp

$6.0001

1.00×

Notes:

* This is unrelated to[Bug]: agy CLI: when the background safety pre-check hits HTTP 429, every tool call is re-reviewed by a larger model and silently drains the plan's 5-hour and weekly quota (about 2.6x normal burn rate)#1886(safety monitor 429 escalation) and[Bug]: agy acp 1.5.17 resumes another live process's conversation at startup, and a new session can get that conversation's MCP server#1872/[Bug]: 1.5.17 print-mode / concurrent CLI startup auto-resumes live conversations (server.go:5311), causing exponential fork-bomb and runaway spend#1884(startup conversation resume): every run used zero tools, made zero safety-monitor calls, logged zero 429s and zero conversation resumes, and made exactly 2streamGenerateContentcalls (title generation + main turn).
* Is this 4× quota weighting for custom agents an unintended regression in 1.5.17, or an intentional (currently undocumented) change?

### Logs & Configurations

Relevant lines from~/.gemini/antigravity-cli/log/acp-server-*.logfor the two--agent notools-customruns:

1.5.16:

Language server version: 1.5.16
Creating new cascade trajectory (agentScript=true)
# Exactly 2 streamGenerateContent calls in the log; 0 monitor calls; 0 resumes.

1.5.17:

Language server version: 1.5.17
Creating new cascade trajectory (agentScript=true)
# Exactly 2 streamGenerateContent calls in the log; 0 monitor calls; 0 resumes.

Agent file (.agents/agents/notools-custom.md):

---

name
: 
notools-custom

description
: 
Minimal custom agent with no tools

mainAgent
: 
true

subagent
: 
false

tools
: 
[]

inheritCustomizations
: 
false

excludeDefaultComponents
: 
true

---

You are a terse assistant. Answer directly.
👍
React with 👍
29
Reacted by 
Brian Grablin, Frank Vitale, sywd1118, sssysy, Lasse Räty, mary, Ievgen Pyrogov, Matias Iseas, Stanisław Pitucha, Erol Ozcan and 19 more
👀
React with 👀
4
Reacted by 
Frank Denis, Abraham Ingersoll, Ibrahim Al-Alali and el-schneider

## Metadata

## Metadata