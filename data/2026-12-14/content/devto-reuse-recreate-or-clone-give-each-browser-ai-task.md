---
title: Reuse, Recreate, or Clone? Give Each Browser AI Task the Right Session - DEV Community
url: https://dev.to/gde/reuse-recreate-or-clone-give-each-browser-ai-task-the-right-session-5a5k
site_name: devto
content_file: devto-reuse-recreate-or-clone-give-each-browser-ai-task
fetched_at: '2026-12-14T06:01:18.993927'
original_url: https://dev.to/gde/reuse-recreate-or-clone-give-each-browser-ai-task-the-right-session-5a5k
author: Raju Dandigam
date: '2026-12-07'
description: Two event briefs pass through the same browser AI feature. The first mentions a venue and date. The... Tagged with ai, webdev, typescript, performance.
tags: '#ai, #webdev, #typescript, #performance'
---

Token bloat and race conditions add hidden costs

Two event briefs pass through the same browser AI feature. The first mentions a venue and date. The second omits both. If the model fills those gaps using the previous conversation, the problem may begin with session ownership rather than the extraction prompt.

Chrome's Prompt API sessions hold conversational context. Reusing one is therefore a product decision, not merely a performance optimization.

The companion package compares three strategies: create a session per task, reuse one conversational session, or clone a pristine base for independent tasks. It includes an ownership test suite and a browser measurement harness, while leaving actual model timings and output-quality results for a real device run.

## Match the lifetime to the task

A continuing chat benefits from retained conversation history. Two unrelated event imports usually do not. Before measuring milliseconds, decide whether information from one task is allowed to influence another.

Strategy

Context relationship

Useful starting point

Recreate

New session for each task

Independent tasks with simple ownership

Reuse

Earlier turns remain in the session

An intentionally continuing conversation

Clone a pristine base

Shared initial instructions, separate task histories

Repeated independent tasks with common setup

This table describes ownership. It does not claim a universal latency ranking. Session preparation, model readiness, prompt length, and device conditions can affect measured timings.

ThePrompt API documentationand Chrome'ssession guidancedescribe cloning and retained context. The important word in this example is “pristine.”

## A clone inherits the source's history

Cloning an already-used session does not remove previous user turns. It forks the context the source currently contains. If the source has processed event A, its clone can carry that history into event B.

The example creates a base containing only stable system instructions and capability options. It never prompts that base with task data. Each task receives a clone, uses it once, and destroys it afterward.

const
 
base
 
=
 
await
 
manager
.
start
(
)
;

const
 
task
 
=
 
await
 
base
.
clone
(
)
;

try
 
{

 
signal
.
throwIfAborted
(
)
;

 
return
 
await
 
task
.
prompt
(
brief
,
 
{
 
signal
 
}
)
;

}
 
finally
 
{

 
task
.
destroy
(
)
;

}

Enter fullscreen mode

Exit fullscreen mode

This is the core ownership pattern, abbreviated fromTaskSessions. A clean base is an application invariant. The API cannot know whether the history you chose to clone belongs to another user's task.

## Share initialization without sharing task history

Two clicks can arrive while the base session is still being created. Without a shared initialization promise, the application may create multiple bases and lose track of which one it should destroy.

The manager caches the in-flight creation promise. Concurrent tasks await the same base, then create distinct clones. If initialization fails, the cached promise is cleared so a later attempt can retry rather than inheriting a permanently rejected initialization.

Closing the manager is another race. If the page closes while creation is pending, a late-created base must be destroyed instead of becoming an orphaned resource. The manager checks its closed state when creation resolves.

The browser integration separately aborts the active task on page exit, invalidates its generation identifier, and closes the base manager. Session lifetime and UI result ownership are coordinated, but they remain explicit responsibilities.

## Check availability with the same requested options

The browser fixture asks for English text input and output and supplies its initial instruction when creating the base. It uses the same capability options when checkingLanguageModel.availability().

An unavailable API, an unsupported device, and a model that still needs preparation are different situations. The action begins from a user gesture, and the interface should report preparation or failure rather than treating every delay as inference time.

The example uses the built-in model and requires no cloud provider key. Running the native comparison still requires a compatible Chrome environment and model availability. The package includes the exact manual steps and leaves device-specific measurements empty until that run happens.

## Test ownership with a deliberately simple double

The deterministic tests use a session double that records creation, cloning, prompts, and destruction. They do not attempt to imitate model intelligence.

The tests verify that independent tasks get separate clones, that the base is created once and never prompted, that cancelled tasks do not begin a prompt, that closing during initialization destroys the late result, and that a failed prompt still releases its clone.

The companion also checks the comparison harness's expected history difference: reuse can carry earlier task context, while recreation and pristine-base cloning keep task histories separate in the controlled double.

These tests establish the program's ownership rules. They cannot establish that a real model will never infer an unsupported fact, nor can they measure native clone performance.

## Measure quality and time as separate outcomes

The browser harness records setup time and prompt time for each task and strategy. It charges shared base creation to the first task in that strategy, so the initialization cost does not disappear from the comparison.

Use the same synthetic briefs across strategies. Include a second brief that deliberately omits information present in the first. Review whether the output imports unsupported facts, not just whether the returned text looks fluent.

Run more than one strategy order. A fixed recreate–reuse–clone sequence can give later strategies a warmer environment. Record browser version, device, model readiness, strategy order, repetitions, and whether preparation occurred before timing. Report distributions or individual observations instead of one convenient fastest number.

The package contains no native latency or quality result because those runs were not performed during authoring. The measurement harness is ready to produce them on an eligible device.

## Choose the simpler ownership model that fits

For an ongoing conversation, reuse can express exactly the relationship the user expects. For independent imports, recreation is straightforward and pristine-base cloning provides another explicit isolation model to measure.

Neither choice removes the need to validate output and preserve uncertainty. Session ownership controls which history is available; it does not turn generated text into verified application data.

Start with that distinction, then benchmark. A small timing improvement is not useful if it quietly changes which event's facts the model is allowed to remember.

Submit

Preview

Dismiss

 View full discussion (38 comments)