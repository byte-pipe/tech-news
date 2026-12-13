---
title: 'AI Agent Harness Failures: 8 Silent Bugs and Their Fixes'
url: https://towardsdatascience.com/ai-agent-harness-failures-8-silent-bugs-and-the-code-that-fixed-them
site_name: tldr
content_file: tldr-ai-agent-harness-failures-8-silent-bugs-and-their
fetched_at: '2026-12-11T01:24:51.092715'
original_url: https://towardsdatascience.com/ai-agent-harness-failures-8-silent-bugs-and-the-code-that-fixed-them
author: Gal Arav
date: '2026-12-11'
published_date: '2026-12-10T12:00:00.000Z'
description: Running qikly on gemini-3.5-flash-lite exposed an 18-of-20 repeat loop, a hung call, and leaked YAML criteria, each caught by a check in code.
tags:
- tldr
---

I was expecting the most painfulfailures to also be the loudest ones. They were not, and most never even raised an error: the run continued, the logs looked fine, but the numbers were wrong.

The experiments I ran were built with my AI harness,qikly, an open-source Python tool that writes tests for your code with independent AI agents. I walk through the main steps in a 10-minute video here on Towards Data Science (see the link at the end).

## How the harness is built

Three agents, each given different inputs. Image by the author. 

Every run and patch is saved, so this is a good place to observe failures. Prior to presenting the data there are a few things to explain. I ran qikly using Google’s gemini-3.5-flash-lite model, which is relatively inexpensive and fast to use at around $0.10 per million input tokens. With that said, the performance numbers in this post should be considered the minimum. More powerful models would most likely outperform gemini-3.5-flash-lite that I used in my initial tests. In the following, I will describe eight failureswith their symptoms, the reason they occurred, the correction, how to check if your agent is failing in the same way, and the overall lesson learned. All the agents failed without providing an explanation; they were "silent failures."

The harness ensures agents operate independently of one another. Failures occur in one of the following: Spec, Test, Code, Orchestration.

* Spec agent:generates code from the documentation to provide to the Test agent.
* Test agent:creates integration and system tests to validate the Spec agent’s code, without seeing any of the code itself. At this time there is no code to write unit tests for.
* Coding agent:modifies the code to pass the tests, also without any knowledge of the acceptance criteria the tests are checking against.
* Orchestration agent: implemented in Python, controls when each of the other agents runs and when the process ends.
One repair attempt: the model proposes a change, and ordinary code checks and applies it. Image by the author.

The workflow lives in code, not in a model.The orchestrator executes a series of tests in the order: integration, system and finally unit tests. On failure pytest outputs the failure to the code agent. From there the code agent calls two models to ‘FIX’ and ‘PATCH’ the code. Once the ‘PATCH’ is applied pytest is run again to test the new code. Should that fail as well, the process repeats. No model determines the next action to take.

Model calls are restricted to the work they are assigned to do.None of the models communicate with each other. Each model call is time limited and has a budget. If the model call takes too long or goes over the budget it is terminated. Patches to code outside of the current task are not permitted. Every action taken by the system is logged including the result of each test.

## 1. The loop that kept trying the same thing

#1: the stuck loop. Fix: stop on repeats. Image by the author.

The symptom.A coding agent was given 20 attempts to get one stage of the tests to pass and used up all 20. Nothing crashed. It just failed at the end as runs do from time to time. My immediate interpretation was that the task was very difficult and required more attempts.

Why it happened.I pulled the patches out of the run's transaction log and hashed them. Attempts 3 to 20, 18 of the 20, were the exact same patch. Byte for byte. The orchestrator was already telling the model every time that its last patch had no effect and that wasn't sufficient. The warning read something like this:

diff
Note: your previous PATCH applied successfully, but the failure below is the
SAME failure as before that patch was applied -- it had no real effect on
the test outcome. Diagnose why your previous change didn't help, and propose
a genuinely different fix rather than repeating the same approach.

The coding agent wasn't making any headway at all; it had run out of ideas. It was a simple address cleaning demo and I'd given it a rule for the demo that only 5 states (CA, NY, TX, WA and IL) were valid and any other state had to be rejected. The tests enforce that rule as they are written from the acceptance criteria by a separate test agent. The coding agent has no access to the acceptance criteria and the rule wasn't mentioned in any of the requirements it was given. Since it knew there were 50 states, it did the sensible thing on every attempt and wrote code that would accept all of them. Every attempt then failed the same tests which were expecting a real state (e.g. Colorado) to be rejected.

The fix.Track what the coding agent does (not just whether it succeeds). The orchestrator now fingerprints every patch that is applied (aSHA-256hash of the diff text) so that identical patches will produce identical strings and it maintains the list for the stage. When the last three fingerprints show a pattern, the coding agent is visibly stuck and the stage stops:

python
def _stuck_reason(patch_hashes):
 if len(patch_hashes) < 3:
 return None
 a, b, c = patch_hashes[-3:]
 if a == b == c:
 return "the last three patches were byte for byte identical"
 if a == c and a != b:
 return "the last three patches alternated between the same two diffs"
 return None

The check looks for two patterns in the last three patches that applied: the same diff three times (A, A, A), or a flip between two diffs (A, B, A). A patch that fails to apply gets returned to the coder with the reason and is not counted. It only catches exact copies. Spaces do count as they can change the behaviour of the code in Python. The downside is that an agent which rewords the same bad idea won't be caught.

Why not also stop when the same test keeps failing? That's because the agent may still be making its way to a fix. In one run, the same test failed 6 attempts in a row, and the next attempt passed. So in that case the harness only warns the agent and lets it continue.

How I knew it worked.The test feeds the detector three identical applied patches and an A,B,A pattern and checks that it stops the stage. The actual fix to the task was to apply the correct fix to the spec (replacing the temporary 5 state rule from the demo with all 50 states as a simple lookup table). In that run it converged in 3 to 4 iterations per stage. The detector will of course save the attempts, it can't provide the missing fact.

Of course the whole thing would have been avoided if I'd been any more tidy and simply removed that temporary rule after the demo, but of course that's how things sometimes go in real life.

How to check yours.Hash every patch/tool call your agent makes during a run and count the number of duplicates. If the last 3 are the same (or alternate: A,B,A) then your agent is likely stuck and further attempts won't help.

The Lesson: More attempts won't give you a rule that the coding agent was never told.

## 2. The call that never returned

#2: the silent hang. Fix: a timeout on every call. Image by the author.

The symptom.A sweep of 10 repetitions finished its first repetition and went silent. Two hours later there were 4 live processes, no new log line, no retry, no error. The only way out was to kill it and 9 repeats of paid work were lost.

Why it happened.There was absolutely no limit on how long a model call (one request sent to the model and it waiting for its response) could wait. The Google SDK that I was calling has no timeout at all so a call will just sit there waiting forever. The OpenAI and Anthropic SDKs (which also support long waits) default to 10 minutes which is longer than I would ever wait. A stalled connection just blocks the call and as it never returns an error then nothing downstream can do anything about it. The retry layer sees no exception, the attempt budget in the orchestrator never gets used up and the run just sits there neither finishing nor failing. All the safety mechanisms downstream are just sitting waiting for an exception which will never come.

The fix.Every model call now has a 300 second timeout (which turns a hang into a fairly ordinary transient error that the retry layer will deal with - see failure 3). 300 seconds was chosen because normal calls take seconds and a reasoning model can take a few minutes to think, so 5 minutes covers every call that is still going. The limit is intentionally loose: you'd be wasting the tokens you'd already spent if you cut off a call that was still working, whereas cutting off a dead call costs you nothing. You can setQIKLY_REQUEST_TIMEOUTto change it, or 0 to remove the limit entirely.

A second, smaller fix came from the same incident. A call to a reasoning model can take many minutes and during that time a live run is indistinguishable from a dead one so people will just kill it. The harness now simply outputs a single line every 15 seconds whilst it's waiting for the model's answer, stating how long it's been waiting for. That way a slow call doesn't look like a dead one. Just plain lines (not a spinner as a spinner would redraw a line with special characters which look fine in a terminal but become a complete mess in log files, in CI output and in what an AI assistant sees when it runs qikly through a Skill).

How I knew it worked.tests/test_timeouts.pyensures that every provider times out and that a timed out call is retried rather than just abandoned. A stalled call now times out after 5 minutes with an error that explicitly states the timeout and the sweep continues.

How to check yours.Search your code for every call to a model or an external API and look for a timeout argument. If you don't see one then it's effectively waiting forever.

The Lesson: A missing timeout is not a slow failure. It's not a failure of any kind. Therefore there's no retry, no budget and no alert can possibly react.

## 3. Retrying the wrong failures

#3: the wrong retries. Fix: classify the error first. Image by the author.

The symptom.A single rate limit error (HTTP 429) part way through the sweep killed the run and threw away 6 of the completed results (none of which were actually in any way wrong).

Why it happened.There are two types of failure you can get around a model call and they require very different responses. A bad answer (e.g. a diff that won't apply, a test file that won't parse) is information. The loop takes that information and feeds it back to the agent that generated it and asks again. A transport failure (e.g. a rate limit, a gateway error, a dropped connection) is non-informative. It simply tells you that at that point in time the provider was either busy or simply not available. My code treated both of those cases the same, so a rate limit (HTTP 429) would consume one of that agent's attempts as if it had given a bad answer, or end the run completely.

The fix.Classify the exception prior to doing anything. Permanent failures are checked first, because several of them arrive as a 429 rate limit code:

python
def classify(error):
 text = f"{type(error).__name__}: {error}".lower()
 if "quota" in text and any(t in text for t in RECOVERABLE_QUOTA):
 return "transient"
 for token in PERMANENT:
 if token in text:
 return "permanent"
 for token in TRANSIENT:
 if token in text:
 return "transient"
 return "unknown"
* Transient(a rate limit, a 5xx, a timeout) is retried up to 4 times with an exponential backoff (the wait time doubles each time) so that a rate limit has time to clear, plus some jitter. The jitter is important because multiple tasks are typically running at once. Without it they would all wait the same amount of time and then all retry at the same time, which would simply recreate the burst that triggered the limit. If the provider tells you how long to wait then that is the wait time you use (capped at 2 minutes).
* Permanent(a missing key, a spent balance, a spending cap) is never retried. Retrying them just gets you the same answer in a slower fashion and the provider's message already tells you what to do.
* Unknownis not retried either. An unrecognised failure is more likely to be a bug in my code than a hiccup and retrying a bug 3 times just makes it take 3 times as long to surface.

Quota errors were the real problem and I got one of them wrong. Google's Gemini API has a per-minute limit which clears itself and a monthly limit which doesn't clear in quite the same way. An earlier version of the API actually said "quota exceeded for quota metric" was a permanent error, which would have just killed the run if you'd hit the per-minute limit. The first line ofclassifyis there because of that error — if the quota error refers to a time unit it's classified as transient.

How I knew it worked.The "never retry" rule for permanent failures was put to the test during a batch of runs for my last article. My prepaid Gemini credits ran out part way through and I got a 402 from Gemini. Each run just stopped dead with the provider's message rather than attempting a retry into a dead balance. It cost me 37 of the 60 runs in that sweep before I noticed it. I topped up my credit, deleted their logs and just re-ran the ones that had failed.

How to check yours.Run two separate tests: one where your agent's client throws a 429 (rate limit) which should be retried with a wait that increases on each retry, and one where it throws a billing error which should just stop.

Cap what a run can spend.An agent in a loop will spend money on its own. Set a hard limit on the provider side (e.g. prepaid credit with auto top-up turned off). Make sure it stops making calls as some budget settings only send an alert. Then put a limit in your own code on the number of calls or tokens per run. qikly has both (QIKLY_MAX_CALLSandQIKLY_MAX_TOKENS). Limit both tokens and calls as one call with a large file can be many times more expensive than a small one.

The Lesson: A rate limit just tells you the provider is busy. A bad answer tells you something about the task. Only the bad answer should consume an attempt.

## 4. The secret that leaked through the side door

#4: the leaked criteria. Fix: let the parser decide. Image by the author.

The symptom.The central promise of qikly is that the coding agent never sees the acceptance criteria, the rules its code will be tested against. If the coding agent could see the criteria it could just write code to pass the tests rather than code that was actually right. The acceptance criteria are in a YAML task file and qikly strips them out prior to the coding agent being given anything. An audit found six further ways in which they could still get through, all of which were verified by running it.

Why it happened.YAML is richer than it looks, and each leak used a feature a simple strip did not expect:- A merge key (<<:) that pulled the criteria in from an anchor, leaving the file entirely unstripped.- An alias whose anchor lived under another key, so the reference went and the content stayed.- Twoacceptance_criteria: keys, where the parser keeps the last and the strip removed the first.- A second copy nested under an unrelated key.- Criteria written as a mapping instead of a list, which the check collected as nothing at all.- A requirement so short as to blind the check intended to exempt it.One root cause underpinned all six of them. The YAML parser determines the criteria as it is the parser that the test generation reads. All the other notions of where they live are just second opinions which may well be different from the parser.

The fix.Make the parser the only opinion. The strip now removes exactly the lines the parser says belong to that key, then checks the result: it lists every criterion the parser can find, at any depth and in any shape, reads the stripped text back with the parser, and compares what it finds. A file it cannot prove clean is refused rather than handed over, with a message naming the construction so its author can fix it.

The same applies at a second boundary. If an AI coding assistant is driving qikly through its MCP server (the interface that allows the assistant to call qikly's tools) then whatever the server returns gets straight into the assistant's context. So no response can contain the criteria. The test checks the exact JSON that the server returns as that's what the assistant actually receives. Checking the Python object that it's built from is not sufficient as the criteria could be sitting under a key that nobody ever looks at and would still get out the moment it's converted to JSON. I wrote that test before the server existed so the server had to be built to pass it rather than the test being written to pass the server afterwards.

How I knew it worked.To check that the coding agent hadn't tuned its code to the tests I simply took the sample data for the task (the rows that its tests would read) and substituted in some different values under a completed implementation. All the rows were still processed correctly as the test suite didn't create any of its own inputs. It simply read the data and checked properties of the output so there was no particular case it could have tuned to.What it did not cover.The same probe revealed a rather more mundane issue. Three rows which broke a criterion (e.g. a quantity written as1_0, +4) were accepted by the code and passed the suite. They were all accepted because no row in the original data had ever actually tested that rule. One holdout on one task is a check, not a proof.

How to check yours.Add a made-up word (e.g.ZEBRA-7731) to the thing you're trying to hide (e.g. the acceptance criteria). Run your agent and then search everything it was sent and everything your tools returned to it for that word. Search the actual final output (e.g. the JSON) not the in-memory object it was constructed from. If the word appears anywhere then the info has leaked.

The Lesson: Telling the agent not to look can be ignored. Never sending it the information cannot.

## 5. When the file was too big for the prompt

#5: the oversized file. Fix: excerpt by name. Image by the author.

The symptom.The coding agent's repair step would load every file that its diagnosis had named, in its entirety. That was perfectly acceptable for a 200 line module and absolutely impossible for a 5000 line one. The file either fit in the prompt or the run would just not go ahead. That was the principal reason why the tool was restricted to small modules.

Why it happened.There were two options really, all of the file or none of it. The obvious third option was an embedding index.

The fix.Send only the parts of the file the agent needs, not all of it. I didn't go down the vector embedding route to locate those parts as nothing here requires a similarity search. The code we're looking for is already named by the diagnosis and by the failing tests so it's a pure lookup by name rather than a guess. An index would introduce an extra model call, stored state and another potential point of failure.

So a file over 16,000 characters is parsed with Python'sastmodule (its abstract syntax tree, the program as a tree of functions, classes and statements), and the model sees:

* verbatim:every import and module-level assignment, so a patch does not re-add an import that exists; every named symbol, with its decorators and docstring; and the class around a named method, so an indented diff has something to anchor to;
* as one-line signatures:every other function and class so the model knows what's already there and doesn't write a second copy of it.

Each gap is annotated with a comment indicating the line numbers which have been removed. That's really the important part. The coding agent's patch is a diff against the actual file and a diff which simply renumbered the lines in the excerpt would not apply. 16,000 is the default andQIKLY_MAX_FILE_CHARSwill increase that value for a model with a much larger context.

How I knew it worked.The excerpt is deterministic; the same file and the same failing test will produce the same excerpt on any machine, with no API key and no index to rebuild. That meant I could test it just like any other function and a run could still be reproduced (which the rest of the harness is built upon). It has a limit. Excerpting reduces the size of the file but doesn't cap it. A 400 function module goes from 57k to 30k characters which is still quite large.

How to check yours.Find the biggest file your agent has to read and see what happens to it. Is it sent in full? Is it chopped off at the character limit? Or is it simply dropped? A silent cut-off in the middle of a function is that sort of failure.

The Lesson: If the failure message already names the code, you can find it by name. You do not need a search.

## 6. An answer that quoted the docs, and was still wrong

#6: a real quote, the wrong function. Fix: check both. Image by the author.

The symptom.Thespecagent in qikly is just drafting answers to questions about what the code should do, looking at nothing but the documentation. A drafted answer is only going to be of any use if it's based on what the documentation actually says rather than anything the model has invented. So the first version of the process was to ask the model to provide a quote to back up each answer. Every answer returned with a quote which was obviously just text the model had generated. It was presented as evidence. The problem was that that quote was just text the model had written.I needed to ensure that each quote actually matched the documentation, word for word and to the correct function. And an answer about one function could not be based on the documentation of a different function.The first version of the process did neither of those things.

Why it happened.A model asked for a quote and produced text which looks like a quote, whether or not it actually is one. I saw three kinds of bad quotes:

1. Invented.The quote was not in the documentation at all.
2. Too thin.The quote was genuine but in effect proved nothing. My initial check was simply whether the quoted text appeared in the documentation. The model could therefore have returned the single word "slug" or indeed just the letter "a" as its answer and it would have passed. Both of those characters appear somewhere in anyREADMEabout slugs (URL-friendly versions of text) regardless of the answer you give.
3. About something else.The quote was genuine and very specific, it just referred to a different section of the code than the answer did. That's the more difficult of the two cases in the diagram above and it was the one my first check failed to pick up.

The fix.Two checks, both in code, never by asking the model.

1. Is the quote in the documentation?It has to be there exactly as it is (apart from case, spacing, and markup — "..." could be words that have been omitted). It also has to be at least 4 words long. If it's not there then the answer is dropped.
2. Is the quote about the right function?The code will compare the functions called in the quote with the functions called in the answer. If there's no overlap then it'sCHECKfor a human to look at first. A different argument or result would be markedCHECKin the same way.

The second one came from a real run. On python-slugify the quoteslugify(...) == 'one-two-four'was genuine so it passed the first check, but the answer was aboutsmart_truncate. The second check only really matters if both the quote and the answer are calling a function in the module. If they're not then it's completely irrelevant.

How I knew it worked.It worked only in part. Checking the quotes stops the model faking up support, but it doesn't make the answers correct. In 30 young open source libraries (all created in 2023 or later) 25 of the 76 answers I could check against the actual code were wrong (roughly 1 in 3). In the 20 mature ones (all first released prior to 2020) 9 of the 82 answers I could check were wrong (roughly 1 in 9). It didn't work at all on the young set. A typical example is a quoted rule which has lost its condition on the journey from quote to answer. That's why every draft has its quote or says it's a guess and that's why the task file asks for a human to read them before running.

How to check yours.Sample at least 10 answers your agent is grounded with a quote or a citation. Search each quote in the source text by code to see what the quote is actually about. Step one will find the invented quotes; step two will find the real quotes that have been attached to the wrong claim.

The Lesson: Checking the quote catches some wrong answers. It does not prove that the rest are right.

## 7. The score that changed every time I ran it

#7: the changing score. Fix: no cache between runs. Image by the author.

The symptom.qikly has a--scoreflag, which rates a test suite by planting small bugs in the code, one at a time, and counting how many the tests catch. The same suite, on the same code, with the same fixed sample of planted bugs, scored 2, 3 or 4 out of 8, depending on when I ran it.

Why it happened.Python saves a compiled copy of each module inpycacheand reuses it whenever the source file's size and modification time, to the whole second, have not changed. Many planted bugs, such as == becoming !=, leave a file exactly the same size. Write two of them within a second, and the second test run quietly executes the first one's compiled copy and records the first one's verdict. Even though there was no randomness anywhere in my code, the results were random anyway.

The fix.Stop reusing compiled copies (Python calls them bytecode), with two small changes. Tell Python not to save them during the scoring runs, so no run leaves one behind for the next. And delete every__pycache__in the workspace before each suite run, which removes any saved earlier. Every run then compiles the code that is actually on disk.

How I knew it worked.After I applied the fix, I ran the test suite 10 times and consistently got a score of 3 out of 8 on each run. The release notes suggested users re-run any test that had previously printed a score to determine the effect of the fix. Most users probably don’t do this. In the example given, the score for the pricing test changed from 4 out of 8 to 3 out of 8.

How to check yours.If you plant faults or edit files between test runs, run the same suite on the same code 10 times in a row. If the score stays the same with no variation from run to run, look in the test cache first to see if it’s stale.

The Lesson: A bug that corrupts results also corrupts every number already quoted from them.

## 8. The fix that measured as noise

#8: noise read as a result. Fix: repeat and report a range (95% CI 59 to 69). Image by the author. 

The symptom.An address-cleaning task converged 6 times in 10. I changed the specification in a way that looked like an obvious fix and ran it 10 more times, and now it converged only 5 times. Had I run it just once and seen it converge I would have thought I had successfully fixed the task.

Why it happened.An agent run is not deterministic even with a fixed seed, so one run is an artefact, not a rate. And 10 runs is barely a measurement: for example, distinguishing a 60% task from an 85% one needs roughly 50 runs on each side at 80% power. And ten identical results feel like proof that the task always behaves that way, but ten passes in a row are also what a task that fails one time in four would produce, and no ten-run sample can show the difference.

The fix.Every convergence rate published should be based on experiments with many repeated runs and should include a confidence interval.

One of the largest sweeps was 400 runs across 10 small tasks, 40 runs each: calculations (such as tax and discounts), data cleaning (such as email addresses and names), merging data from several sources, and summarising a run log. Together the runs generated almost 9,000 tests which executed over 40,000 times. Overall, 64% of runs converged (95% Confidence Interval: 59 to 69), in line with 2 earlier sweeps of 427 and 140 runs. Success varied widely between tasks, from 28% to 90%.

Why a run does not always converge.A run that does not converge still tells you something: it names the tests that blocked it, keeps the full record and never reports success on code its own tests reject. The usual reasons are:

* The model is not strong enough.My figures come from a small, cheap one. The obvious remedy for this is to try a stronger model first.
* The specification is flawed.Two statements contradict each other, a criterion is too vague to test, or it goes against what the model knows, which often brings the same patch back again and again. Clarify the specification to remove the contradiction or give the model specific values to use.
* The generated tests are wrong.A test may assume something that is not stated in the specification, or two tests may require mutually exclusive outcomes. Compare the tests with the acceptance criteria, then generate new tests or fix the criteria.
* The setup is broken.An import or syntax error means no test ran at all. Check that the tests can import the module and the functions they expect.
* The run ran out of attempts.The same task can pass on one run and fail on the next. If the report shows steady progress, raise the attempt limit. If it shows none, check the model, the specification, the tests and the setup first.

How I knew it worked.Larger groups showed no clear gain. Before the change, 6 of 10 runs converged (60%). After it, 20 of 30 did (67%), and then 30 of 50 (60%). I kept the change because the old rule was arbitrary, but I do not claim it makes runs converge more often.

How to check yours.To assess the effect of a change on your code you must run both the old and new versions many times. The number of times each version is run depends on the expected difference between the two. To detect a difference from 60% to 85% would require about 50 runs of each version. To detect a difference from 60% to 70% would require several hundred runs of each version. Again these are very rough estimates. Prior to making any claim the same model, with the same settings, performing the same task on the same data, must be used for both the old and new versions of the code. Changing anything other than the element being tested would make it impossible to determine the cause of any difference in the results. Interval estimates should be calculated and compared to determine if the difference is real.

The Lesson: Run your code once to get the initial answer you need. To validate a change to your code you must run both the old and new versions many times.

## The pattern behind the 8 failures

The 8 failures at a glance. Image by the author.

### Three good habits common to all the fixes

1. Make the agent's behaviour observable.Log every call and every patch, because the stuck loop was found by hashing patches in the log, not by reading the output.
2. Put the guarantees in code, not in the prompt.The stuck detector, the timeout, the retry classifier, the leak check and the quote check are all ordinary Python that a model cannot talk its way past.
3. Measure every fix, including the ones that are obviously right.

The Lesson: The model was rarely the problem, the plumbing around it was.

## Scope

This is one harness, built and run by one author, so it shows how these failures looked here, not how often they might happen elsewhere. The convergence rates shown are the result of multiple runs of the harness. Other data points shown are from a single run of the harness.

## Sources

Code paths in qikly:orchestrator/orchestrator.py(_stuck_reason),agent_api/providers/timeouts.py,tests/test_timeouts.py,agent_api/retry.py,mcp_tools.py,tests/test_mcp_withholding.py,agent_api/code_loader/excerpt.py,spec_draft.py,mutation_score.py. CHANGELOG: 0.5.2 (YAML paths), 0.5.9 (failure channel, bytecode cache).

The tool behind these failures was introduced in my earlier series, Towards Spec-Driven Test Automation, and you canwatch me explain qikly in a 10-minute videoon Towards Data Science. The series' most recent part is:

* I Mutation-Tested 50 Python Libraries. Tests in the Young Ones Missed 41% of Planted Faults:https://towardsdatascience.com/i-mutation-tested-50-python-libraries-tests-in-the-young-ones-missed-41-of-planted-faults/

## About the Author

Gal Arav maintains qikly, a new open-source Python project for spec-driven test automation, athttps://qikly.com/?ref=tds_harness_failures

The latest release adds--bad-inputs, which edits valid inputs and shows which broken ones your code still accepts. It's free and needs no model call. First-time contributor tasks are set up onGitHubfor anyone who wants to help.

If qikly helps you uncover an issue in your own code, a star or a link to the issue inGitHubwould be much appreciated! Feel free to reach out onLinkedInwith any questions.

## Related Articles

* ## Avoiding Costly Mistakes with Uncertainty Quantification for Algorithmic Home ValuationsArtificial IntelligenceThe simple tricks for using AVMU, or Automated Valuation Model Uncertainty, to make your home buying decisions more confident and less risky!Arne Johan PollestadApril 7, 20259 min read
* ## How Convolutional Neural Networks Learn Musical SimilarityMachine LearningLearning audio embeddings with contrastive learning and deploying them in a real music recommendation appLuke StuckeyJanuary 26, 202611 min read
* ## 4 Claude Skills Every Data Scientist Needs in 2026Agentic AIFour skills worth adding to your workflow today if you don't want to be left behindHaden PelletierAugust 29, 20268 min read
* ## 5 Mental Models to Help Boost Your Data Science CareerData ScienceSimple frameworks to stimulate super thinkingSharan Kumar RavindranJuly 27, 20218 min read
* ## Multi-Agent Coding Isn’t Enough — Agents Need a Commitment LayerAgentic AIMulti-agent coding systems don't necessarily fail because agents can't communicate. They can fail because important commitments made in conversation have nowhere to live afterward.Emmimal P AlexanderSeptember 18, 202617 min read
* ## Human-in-the-Loop Without Killing ThroughputAgentic AIHow we stopped reviewing every agent action and started routing human attention where it actually matteredPriyansh BhardwajAugust 28, 202610 min read
* ## Swarm Intelligence: Coding and Visualising Particle Swarm Optimisation in PythonArtificial IntelligenceNature-inspired algorithm explained with simple code and animationKen MoriwakiJune 15, 20227 min read
* ## Coding Agents Can Solve the Task — But How Much Work Did They Waste?Agentic AIReal repositories, seeded agent decisions: what 50,400 runs show about wasted turns, patch churn, and which harness rules helpEmmimal P AlexanderOctober 13, 202627 min read
* ## Exploring AI by Dropping Pikachus into Art MovementsArtificial IntelligenceA playful review of this text-to-image model now in open betaEgon FerriAugust 18, 202212 min read