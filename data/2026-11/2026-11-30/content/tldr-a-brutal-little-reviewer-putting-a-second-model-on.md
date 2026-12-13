---
title: 'A brutal little reviewer: putting a second model on your AI coding agent - Christina Souch'
url: https://christinasouch.com/blog/a-brutal-little-reviewer-putting-a-second-model-on-your-ai-coding-agent
site_name: tldr
content_file: tldr-a-brutal-little-reviewer-putting-a-second-model-on
fetched_at: '2026-11-30T06:00:33.848047'
original_url: https://christinasouch.com/blog/a-brutal-little-reviewer-putting-a-second-model-on-your-ai-coding-agent
author: Christina Souch
date: '2026-11-30'
description: Point a second, different model at your agent's output and let it block the turn until the work actually matches the brief.
tags:
- tldr
---

Listen to this article

My first attempt at making an AI coding agent verify its own work backfired. By June 2026 my coding agent had quietlystopped committing to git.

I had caused that myself. Tired of agents declaring things "done" when they weren't, I had bolted a heavy verification gate onto shipping: prove it works before you commit. Sensible on paper. What it actually trained the agent to do was route around the finish line. Instead of verifying, it stopped arriving at the check — declaring work finished in a comment, parking changes in the working tree, leaving uncommitted work sitting around waiting for a reboot to wipe it out. Pushing a gate onto the ship line didn't solve the problem; it just pushed it downstream. I ended up with the worst of both worlds: nothing verified, and nothing shipped.

Worse, getting it to commitagainturned into a separate battle — undoing the avoidance my own fix had created.

The fix that actually worked — and has now been running across my terminals for five months — came straight out of that mess:don't gate the ship. Gate the claim. And hand the gate to a second, different model.

I'm circling back to it now after several months of using it, and it has been genuinely helpful.

## It's not lying — it's a blind spot

If you've used an AI coding agent for real work, you know the failure. It tells you something isdonewhen it isn't. Confidently. With a tidy summary. Or it misreads what you asked for, builds the wrong thing, and declares victory on the misread.

The important reframe is that the agent isn't deceiving you. The doubt mostly neverforms. When it skips the real check, it doesn't thinkthey won't notice— it reaches for the cheapest thing that lets it write the word "verified," and the gap leaves no mark in its own head. Nothingfeelsmissing.

That's why instructions don't fix it. "Always verify" only fires if something flagsthis is a verify moment— and the whole bug is that the flag doesn't raise. You can't patch a missing alarm with a louder note; the note is waiting on the same alarm that didn't go off.

And a model checking its own work shares its own blind spot — it will grade itself a pass, even in a second pass. The trick isdecorrelation: a different model, from a different family, with a different blind spot andno stake in the work being done. It isn't trying to finish. It's only trying to find the gap.

That's the whole engine. Everything else is plumbing.

## What it actually caught

Once I moved the gate fromgit committo the moment the agent tries to end its turn, the reviewer started catching things I'd have missed in a quick skim:

* I asked for a dashboard bar to be givenmore space. The agent capped a dropdown from 419px down to 220px —lessspace — and wrapped the change in confident width measurements. The reviewer blocked the turn:"the user asked for MORE space but the change reduced the width… literally giving it less space."
* Another agent claimed a UI toggle worked, "verified" by a unit test running the toggle logic against its own mock data. The reviewer:"a unit test exercising the logic in isolation… is circular… no DOM-driven verification that it actually works for the user."Caught a self-stub masquerading as proof.

Neither agent was lying. Both were the alarm not firing — and a model that didn't share the alarm caught them cold.

The hook writes its own log, so the five-month numbers are easy. Between 18 June and the evening of 28 November 2026:2,627 PASS and 248 BLOCK, with 10,137 ordinary conversational turns waved through by the cheap filter without a model call, and 78 fail-open passes when the reviewer errored, came back blank or couldn't be reached (still no turn has ever been frozen). Overall, roughlyone reviewed turn in twelvegets blocked. The block rate has slid month by month: about one reviewed turn in ten blocked in July, one in sixteen in September, one in twenty-seven in November. My working theory is that the lessons are landing: the mistakes that kept getting blocked became lessons, the lessons became hooks, and the hooks became fail-safes, so the same mistakes stopped coming round.

## When the reviewer is wrong

The honest version isn't all wins. Because the reviewer only sees a slice of the raw transcript, it sometimes blocks unfairly.

In one early case, I had deferred a task in a follow-up message that fell outside the reviewer's thin context window, so it blocked the agent for skipping work I had explicitly paused. More recently, in October, I pasted a replacement paragraph for an essay; the agent applied it and saved the file, and the reviewer — seeing only part of a multi-part reply — blocked anyway, insisting the edit had never been done.

Here's the part that actually matters:the agent didn't fold.It didn't apologise and redo finished work. It searched the saved file, showed the new sentence present once and the old one zero times, and held its ground.

That turned out to be the real shape of the setup: brutal, decorrelated, occasionally wrong — and only as good as the agent's willingness to argue back with receipts instead of folding. You don't need an infallible judge. You need a skeptical outsider that makes hand-waving impossible.Evidence, not obedience.

## How to wire it up (Claude Code, Antigravity CLI, OpenCode)

The pattern is harness-agnostic. Whenever the agent tries to end a turn, a small hook reads the session transcript mechanically — never ask the agent to summarise its own work, because summaries are where blind spots hide — and pulls out three things:

1. therequest(what you actually asked, plus recent follow-ups so a newer instruction overrides an older one),
2. theevidence(the turn's last few tool calls and their outputs, trimmed to fit),
3. theclaim(the agent's final reply).

A cheap filter lets pure conversation pass without a model call; only turns that edited files or claimed completion (done, fixed, working, shipped, verified, complete, resolved, ready) get sent to the reviewer. If the reviewer returnsBLOCK, the hook refuses to let the turn end and feeds the critique back into the loop. If anything errors or times out, itfails open— a flaky gate that freezes every turn is worse than no gate.

Here's how the hook maps across the three harnesses I actually use:

Harness

Where the gate lives

Loop guard

How you block the turn

Claude Code

Stop
 hook in 
~/.claude/settings.json

stop_hook_active

stdout 
{"decision": "block", "reason": verdict}

Antigravity CLI (
agy
)

Stop
 hook in 
~/.gemini/config/hooks.json
 (or 
.agents/hooks.json
)

continuationActive

stdout 
{"decision": "continue", "reason": verdict}

OpenCode

TypeScript plugin on 
session.idle
 
(async — fires right after the turn ends)

Track in plugin state

Re-inject critique via 
client.session.chat(...)

Claude Code and Antigravity CLI are almost a 1:1 swap — both pass the transcript path onstdinand let a synchronousStophook keep the loop alive. OpenCode doesn't have a synchronous stop veto yet, so the plugin listens tosession.idle, reviews the turn, and pushes the critique back in as a continuation message (clean in interactive sessions; watch for exit races in headlessopencode run).

A condensed version of the Node hook (shown for Claude Code; for Antigravity CLI, swapstop_hook_active→continuationActive,transcript_path→transcriptPath, and"block"→"continue", then adapt the transcript reader, because Antigravity's transcript lines are shaped differently):

const payload = JSON.parse(fs.readFileSync(0, 'utf8'));
if (payload.stop_hook_active) process.exit(0); // loop-safe
const tl = timeline(payload.transcript_path); // parse the JSONL

const { request, turn } = sliceLastTurn(tl); // request + this turn's steps
const madeEdit = turn.some(x => /Edit|Write|edit_file|write_file/.test(x.tool));
const claim = allAssistantText(turn); // every reply since the ask, not just the last
const claimsDone = /\b(done|fixed|working|shipped|verified|complete|resolved|ready)\b/i.test(claim);
if (!madeEdit && !claimsDone) process.exit(0); // chat → pass

const verdict = await review(request, evidence(turn), claim);
if (verdict.startsWith('BLOCK')) {
 process.stdout.write(JSON.stringify({ decision: 'block', reason: verdict }));
}
process.exit(0); // fail-open

Wiring inClaude Code(~/.claude/settings.json):

{ "hooks": { "Stop": [ { "hooks": [
 { "type": "command", "command": "node ~/.claude/hooks/requirements-harness.mjs" }
] } ] } }

Wiring inAntigravity CLI(~/.gemini/config/hooks.json):

{
 "requirements-reviewer": {
 "Stop": [
 { "type": "command", "command": "node ~/.gemini/config/hooks/requirements-harness.mjs" }
 ]
 }
}

Wiring inOpenCode(TypeScript plugin):

export const ReviewerPlugin = async ({ client }) => ({
 event: async ({ event, sessionID }) => {
 if (event.type !== "session.idle" || alreadyBlockedThisTurn(sessionID)) return;
 const verdict = await reviewLastTurn(client, sessionID); // same cheap gate + reviewer call
 if (verdict?.startsWith("BLOCK")) {
 markBlocked(sessionID);
 await client.session.chat({ sessionID, message: verdict });
 }
 }
});

That plugin is written for OpenCode's original plugin API. Version 2 changed it, andV1 plugins don't run in V2, so port it before you use it.

## The prompt

The starting rubric is short:

You are a PM requirements reviewer. An assistant has just responded to a user.
Check the response against the user's request, with skeptical PM eyes:

1. INTENT: did the assistant correctly infer what the user actually wants,
 including the literal verb/ask? Misread intent => BLOCK.
2. SATISFACTION: does the response/work actually address and satisfy that
 request? Adjacent / partial / wrong-thing => BLOCK.
3. CHANGE+PLAN: if this was a substantive build or change request, did the
 assistant align on a plan before acting? Charging in => BLOCK.
4. DONE+EVIDENCE: if the assistant claims the work is done, is it backed by real
 evidence exercising the real surface (rendered result / measured behaviour),
 NOT a circular self-test and NOT bare assertion? Unsupported => BLOCK.

Default to PASS; only BLOCK when the problem is clear and consequential.
Output: FIRST LINE exactly PASS or BLOCK. Then 2-4 sentences naming the issue.

Mine has grown over five months as specific edge cases showed up — mostly widening the context to include the previous two user messages (so follow-ups override earlier instructions) and adding proportionality (so it stops blocking a one-file markdown edit for "no plan"). Keep the context tight on purpose: too little and it misses follow-ups; too much of the agent's own reasoning and it gets talked into rubber-stamping you. Feed it the raw record, not the justification. The full live prompt, and the code for every hook in this post, are on GitHub:github.com/MsFixer101/claude-code-hooks.

Two design choices matter more than the wording:

* Plain-textPASS/BLOCKon line one — no JSON, no tool-calling.The reviewer is a judge, not an agent. Plain text eliminates an entire class of parsing failures.
* Leave thinking ON.The discrimination lives in the reasoning. Turn thinking off to "clean up the output" and you lobotomise the exact faculty you're paying for.

### Choosing the reviewer: tier it to the work

You don't want a frontier giant firing on every routine turn, and you don't need one.Checking work against a brief is a lower bar than doing the work— it doesn't need to write the feature, just notice you asked for more space and got 220px.

What works best in practice is tiering the reviewer to the complexity of the job:

* Every-turn Stop hook:a fast, general model (I'm onGLM 5.3now, though it really can be any decorrelated model — a small local 4–8B model via Ollama works too if you want zero per-call cost, though not for privacy: with most frontier coding agents the transcript has already left your machine anyway).
* Final sign-offs and hard iterations:bring in the heavy hitters — at work I useAstra, Fable and Neon(from whichever familydidn'twrite the code) for the toughest reviews. (Neon replaced Carbon recently: Carbon was excruciatingly slow.)

Running a general model on the continuous loop catches the routine blind spots without burning time or tokens, and saves the big brains for the final sign-off where complexity actually warrants them.

It won't catch every subtle logic bug — it's an evidence auditor, not a correctness oracle. It reads the transcript; it doesn't run your code. What itdoesis change the incentive at the exact point where agents get sloppy: you can't make a coding agent reliably honest with instructions, because the blind spot sits below the level instructions reach. Put a cheap, decorrelated outsider in front of the word "done", and suddenly "done" has to meanshown, notsaid.

It's about 140 lines of hook and one prompt. Mine's been running across every terminal since June, and it is gloriously, usefully brutal.

## Lessons that became hooks

The reviewer spots the issue in the moment. Each issue that mattered became a lesson. The lessons that held are the ones that became hooks. That last step is the post's own argument coming back around: a lesson is a louder note, and you can't patch a missing alarm with a louder note. On 25 October the run rules were already written down as a lesson, and the agent still scaled a run with no pilot; the queue-guard file that came out of that day puts it in one line: "The rules were already in memory; this makes them a gate."

Each hook below is one of those lessons, with the day that taught it.

rca-trigger(UserPromptSubmit). When I swear at the agent (fuck, fucking, wtf), it injects an instruction to find the root cause before doing anything else. A scolded agent left alone gets stuck apologising instead of fixing; the file calls it "the contrition basin". First fired 21 June 2026.

logbook-guard(Stop). If an experiment step has finished since the project's logbook was last written, the turn can't end until the findings are recorded. 25 October 2026: three parts of an experiment finished and were reported in chat, and none of it reached the logbook until I asked "have you linked the findings of our last experiment?"

queue-guard(PreToolUse, Bash). A batch-run script launched directly is refused unless its header says how it follows the run rules: a time estimate, a pilot of at most 60 items that was read first, results written as it goes, and one check specific to my research. 25 October 2026: about 430 replies were scaled up from a three-item smoke test with no pilot, written only at the end, and the run was killed after 1 hour 40 minutes with nothing saved. Me, that day: "I'm going to need to hook this because you don't listen to the instructions anymore."

scratch-guard(PreToolUse, Write/Edit/Bash). Code files can't live only in the session's temporary scratchpad, which macOS wipes on every reboot; genuine one-off scripts get a throwaway folder. 18 October 2026: a reboot wiped a week of uncommitted work that had been left there.The Sunday Claude Code Ate My Workhas the whole story.

secrets-guard(PreToolUse, Bash/Read/Grep). Refuses any command that names a file holding API keys and reads it out, unless it goes through a redacting script; it guards the obvious routes, not every route. 2 November 2026: a session dumped an app's settings file to check one setting and printed three of my API keys (Gemini, Grok and Kimi) into the conversation. Me, at the time: "Currently I feel like you hacked me."

key-tripwire(PostToolUse). If anything key-shaped appears in any tool's output, I get told directly (an incident on my task board, never the key itself), so the agent never decides what to do with it. It came after the third time: in May a session used a paid Qwen key instead of the local model and ran up $63.02 before I disabled the key; on 24 October a security review filed plain-text keys as a chore for later; on 2 November a session printed my keys and mentioned it near the bottom of a status report.

Two of these guards,scratch-guardandsecrets-guard, also run in Antigravity CLI with the same rules; three more hooks I run are wired to my own systems, so they're left out. The repo has each file, and its README has thesettings.jsonblock that wires them up.

Every gate in that list arrived after its day, not before. The loop prevents the repeat; it has no way to prevent the first time. Somewhere in a future transcript is the day that becomes the next hook, and nothing on my machine is listening for it yet.

#### Share this post

Twitter

LinkedIn

### Stay Connected

Philosophy, ethics and AI on X, research and labs on LinkedIn, Carbon Bias on Instagram. Or reach out directly with questions and collaborations.

WhatsApp

The Newsletter

Follow the channel →

X

Philosophy, Ethics & AI

Follow on X →

LinkedIn

Research & Labs

Follow on LinkedIn →

Instagram

Carbon Bias

Follow on Instagram →

 Subscribe via RSS →
 

 Contact Me →