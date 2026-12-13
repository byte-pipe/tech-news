---
title: '8392044: AVX-512 Base64 decoder overwrites output buffer on short padded tail by albertnetymk · Pull Request #32781 · openjdk/jdk · GitHub'
url: https://github.com/openjdk/jdk/pull/32781
site_name: hnrss
content_file: hnrss-8392044-avx-512-base64-decoder-overwrites-output-b
fetched_at: '2026-11-20T22:11:10.312001'
original_url: https://github.com/openjdk/jdk/pull/32781
date: '2026-11-19'
description: 'JDK main-line development https://openjdk.org/projects/jdk - 8392044: AVX-512 Base64 decoder overwrites output buffer on short padded tail by albertnetymk · Pull Request #32781 · openjdk/jdk'
tags:
- hackernews
- hnrss
---

## Conversation

### albertnetymkcommentedSep 9, 2026•edited by openjdkBot

 

Member

InStubGenerator::generate_base64_decodeBlock()(x86_64 AVX-512 VBMI path),L_finalBithandles 1-63 leftover bytes with a masked vector sequence that computesoutput_size = (len/4)*3. Valid inputs always have a length multiple of 4, so this bug triggers only on invalid inputs: withlength < 4(e.g."A".repeat(64)+"="leaves 1 byte afterL_process64Loop),output_sizestarts at 0 and the padding path decrements it below zero, producing a wrongoutput_mask. The stub stores past the logical output length before returning to Java, corrupting the heap.

The suggested fix is to early-return to Java iflength < 4.

* I confirm that I make this contribution in accordance with theOpenJDK Interim AI Policy.

### Progress

* Change must not contain extraneous whitespace
* Commit message must refer to an issue
* Change must be properly reviewed (2 reviews required, with at least 1Reviewer, 1Author)

### Integration blocker

⚠️Failed to retrieve information on issue8392044. Please make sure it exists and is accessible.

### Issue

* ⚠️Failed to retrieve information on issue8392044.

### Reviewing

Using 
git

Checkout this PR locally:$ git fetch https://git.openjdk.org/jdk.git pull/32781/head:pull/32781$ git checkout pull/32781

Update a local copy of the PR:$ git checkout pull/32781$ git pull https://git.openjdk.org/jdk.git pull/32781/head

Using Skara CLI tools

Checkout this PR locally:$ git pr checkout 32781

View PR using the GUI difftool:$ git pr show -t 32781

Using diff file

Download this PR as a diff file:https://git.openjdk.org/jdk/pull/32781.diff

Sorry, something went wrong.

### Uh oh!

There was an error while loading.Please reload this page.

 

 

 
😄

5

 
martin-juul, soatok, KaulSe, clemlesne, and dominic-r reacted with laugh emoji

 
❤️

2

 
danielmotaleite and carbonrider reacted with heart emoji

 
🚀

9

 
isaksky, DamianFekete, jkramarz, dimatematik, hoyhoy, sureshg, KaulSe, ZenRadLad, and rriski reacted with rocket emoji

 
👀

33

 
BotoX, Marsman1996, nilsherzig, madnight, jagotu, Sijisu, Skeen, scarlson, zarathos364, SimonLeclere, and 23 more reacted with eyes emoji

 

All reactions

 

 

fix

d2f942c

 

### bridgekeeperBotcommentedSep 9, 2026

 

👋 Welcome back ayang! A progress list of the required criteria for merging this PR intomasterwill be added to the body of your pull request. There are additionalpull request commandsavailable for use with this pull request.

 

All reactions

Sorry, something went wrong.

### Uh oh!

There was an error while loading.Please reload this page.

 

 

 

albertnetymk

 mentioned this pull request
 

Sep 9, 2026

 JVM Crash on parallel GC oopDesc* PSPromotionManager::copy_unmarked_to_survivor_space<false>(oopDesc*, markWord)+0x60d
 
adoptium/adoptium-support#1480

 

 Open

1 task done

### openjdkBotcommentedSep 9, 2026

 

❗ This change is not yet ready to be integrated.See theProgresschecklist in the description for automated requirements.

 

All reactions

Sorry, something went wrong.

### Uh oh!

There was an error while loading.Please reload this page.

 

 

 

openjdk

Bot

 changed the title

8392044

8392044: AVX-512 Base64 decoder overwrites output buffer on short padded tail

Sep 9, 2026

openjdk

Bot

 added
 the 

 hotspot-compiler

hotspot-compiler-dev@openjdk.org

 label

 
Sep 9, 2026

### openjdkBotcommentedSep 9, 2026

 

@albertnetymkThe following label will be automatically applied to this pull request:

* hotspot-compiler

When this pull request is ready to be reviewed, an "RFR" email will be sent to the corresponding mailing list. If you would like to change these labels, use the/labelpull request command.

 

All reactions

Sorry, something went wrong.

### Uh oh!

There was an error while loading.Please reload this page.

 

 

 

### openjdkBotcommentedSep 9, 2026

 

The total number of required reviews for this PR has been set to 2 based on the presence of this label:hotspot-compiler. This can be overridden with the/reviewerscommand.

 

All reactions

Sorry, something went wrong.

### Uh oh!

There was an error while loading.Please reload this page.

 

 

 

 This was referenced 
Sep 11, 2026

 JVM Crash on JVM_ArrayCopy+0xa5
 
adoptium/adoptium-support#1524

 

 Closed

 JVM Crash on compiler thread
 
adoptium/adoptium-support#1513

 

 Closed

### bridgekeeperBotcommentedNov 4, 2026

 

@albertnetymkThis pull request has been inactive for more than 8 weeks and will be automatically closed if another 8 weeks passes without any activity. To avoid this, simply issue a/touchor/keepalivecommand to the pull request. Feel free to ask for assistance if you need help with progressing this pull request towards integration!

 
👎

12

 
sofianlak, Aquilabot, MaxKellermann, KaulSe, nickspring, esimkowitz, alexBaizeau, neon-sunset, Swyter, ryan-the-alien, and 2 more reacted with thumbs down emoji

 

All reactions

Sorry, something went wrong.

### Uh oh!

There was an error while loading.Please reload this page.

 

 

 

albertnetymk

 closed this

 
Nov 4, 2026

EPG-PieterJanSavat

 mentioned this pull request
 

Nov 19, 2026

 November 2026 Release Status per Platform, Version & Binary Type
 
adoptium/temurin#326

 

 Open

### hmilkovicommentedNov 19, 2026•edited by bridgekeeperBot

 

@albertnetymkjust curious, why was this closed?

 
👍

47

 
khaledtb, PJEilers, sansnom, mtford90, nobeh, victorvianaom, Rezy-Dev, pescheck-bram, nicesort, zaporter-work, and 37 more reacted with thumbs up emoji

 
😄

7

 
skycocker, athulantony95, alexBaizeau, CathalMullan, Comodore125, thanatos, and soupdiver reacted with laugh emoji

 
😕

3

 
cbluth, alexBaizeau, and Comodore125 reacted with confused emoji

 

All reactions

Sorry, something went wrong.

### Uh oh!

There was an error while loading.Please reload this page.

 

 

 

### paul-civitascommentedNov 19, 2026•edited by bridgekeeperBot

 

Hi@paul-civitas, thanks for making a comment in an OpenJDK project!

All comments and discussions in the OpenJDK Community must be made available under the OpenJDKTerms of Use. If you already are an OpenJDKAuthor,CommitterorReviewer, please clickhereto open a new issue so that we can record that fact. Please Use "Add GitHub user paul-civitas" for the summary.

If you are not an OpenJDK Author, Committer or Reviewer, simply check the box below to accept the OpenJDK Terms of Use for your comments.

* I agree to theOpenJDK Terms of Usefor all comments I make in a project in theOpenJDK GitHub organization.

Your comment will be automatically restored once you have accepted the OpenJDKTerms of Use.

 
👎

22

 
ikorb, andrew-morris, naikrovek, powtac, diegoasua, danielmotaleite, pravindahal, tambry, esimkowitz, alexBaizeau, and 12 more reacted with thumbs down emoji

 
😄

7

 
claui, kellengreen, adrianpanicek, alexBaizeau, drakmail, bruhmomen69, and bradfitz reacted with laugh emoji

 

All reactions

Sorry, something went wrong.

### Uh oh!

There was an error while loading.Please reload this page.

 

 

 

blka

 mentioned this pull request
 

Nov 19, 2026

 Daily Hacker News 19/11/2026
 
blka/daily-hackernews#627

 

 Open

### PuppyPicommentedNov 19, 2026•edited by bridgekeeperBot

 

This is the RCE isn't it? And it was found in September?!https://calif.io/java4shell

Why is there a Base64 decoder intrinsic in the first place instead of at least an internal vector BMI intrinsic with bounds checking and the problematic logic written in a Java wrapper around it?

 

All reactions

Sorry, something went wrong.

### Uh oh!

There was an error while loading.Please reload this page.

 

 

 

 

albertnetymk

 
 deleted the
 

 base64-fix

 

 branch

 
November 20, 2026 00:07

### albertnetymkcommentedNov 20, 2026

 

Member

Author

just curious, why was this closed?

It's taken over by others. This issue is gone on master.

 
👍

3

 
PuppyPi, daeon, and hmilkovi reacted with thumbs up emoji

 

All reactions

Sorry, something went wrong.

### Uh oh!

There was an error while loading.Please reload this page.

 

 

 

headllines

Bot

 mentioned this pull request
 

Nov 20, 2026

 Hacker News Daily Top 10 @2026-11-20
 
headllines/hackernews-daily#2326

 

 Open

hacknews-bot

Bot

 mentioned this pull request
 

Nov 20, 2026

 Hacker News Daily Top 10 2026-11-20
 
luoyunchong/actions#915

 

 Open

jacky1234

 mentioned this pull request
 

Nov 20, 2026

 HackerNews Top 10 @2026-11-20
 
jacky1234/blogPages#1200

 

 Open

github-actions

Bot

 mentioned this pull request
 

Nov 20, 2026

 [2026-11-19] Gemini 4 Neon
 
jiacai2050/mofish#1645

 

 Open

Foxhunt

 mentioned this pull request
 

Nov 20, 2026

 Daily Hacker News 20-11-2026
 
Foxhunt/daily-hackernews#864

 

 Open

github-actions

Bot

 mentioned this pull request
 

Nov 20, 2026

 📈 每日趨勢 2026-11-20
 
FunnymeowwooV0/star-observatory#140

 

 Open

### hmilkovicommentedNov 20, 2026

 

@albertnetymkMany thanks for info. Please don't take it as attack, I was just curious also great job for spotting the bug.

 
👍

1

 
albertnetymk reacted with thumbs up emoji

 

All reactions

Sorry, something went wrong.

### Uh oh!

There was an error while loading.Please reload this page.

 

 

 

osgmirantis

 mentioned this pull request
 

Nov 20, 2026

 Add MOSK advisory 0023 for Java4Shell (CVE-2026-114938)
 
Mirantis/security#26

 

 Open

3 tasks

github-actions

Bot

 mentioned this pull request
 

Nov 20, 2026

 AI Skill 日报 · 2026-11-20
 
7sevenn777/skill-digest#77

 

 Open

 

Sign up for free

to join this conversation on GitHub
.
 Already have an account?
 
Sign in to comment

### Uh oh!

There was an error while loading.Please reload this page.

 

 

Add this suggestion to a batch that can be applied as a single commit.
This suggestion is invalid because no changes were made to the code.
Suggestions cannot be applied while the pull request is closed.
Suggestions cannot be applied while viewing a subset of changes.
Only one suggestion per line can be applied in a batch.
Add this suggestion to a batch that can be applied as a single commit.
Applying suggestions on deleted lines is not supported.
You must change the existing code in this line in order to create a valid suggestion.
Outdated suggestions cannot be applied.
This suggestion has been applied or marked resolved.
Suggestions cannot be applied from pending reviews.
Suggestions cannot be applied on multi-line comments.
Suggestions cannot be applied while the pull request is queued to merge.
Suggestion cannot be applied right now. Please check back later.