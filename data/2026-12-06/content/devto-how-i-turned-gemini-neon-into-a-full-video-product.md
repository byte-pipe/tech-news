---
title: How I Turned Gemini Neon Into a Full Video Production Pipeline - DEV Community
url: https://dev.to/googleai/how-i-turned-gemini-neon-into-a-full-video-production-pipeline-2k85
site_name: devto
content_file: devto-how-i-turned-gemini-neon-into-a-full-video-product
fetched_at: '2026-12-06T00:08:07.749744'
original_url: https://dev.to/googleai/how-i-turned-gemini-neon-into-a-full-video-production-pipeline-2k85
author: Patrick Kelly
date: '2026-12-03'
description: 'Part of my job as a staff engineer at Google Cloud is creating content: videos, blogs, and... Tagged with ai, googlecloud, gemini, agents.'
tags: '#ai, #googlecloud, #gemini, #agents'
---

Part of my job as a staff engineer at Google Cloud is creating content: videos, blogs, and demos. Over the last few weeks, I built an AI video pipeline that takes a rough shoot all the way from planning and cutting to a fully produced video.

To show how it works in practice, I filmed a video about how I film videos, then ran that raw footage straight through the pipeline itself.

There is zero Premiere, zero DaVinci Resolve, and zero manual timeline editing anywhere in this workflow. Talking to the camera is the manual part. Everything after that happens through conversations with my agent in Antigravity, usingGemini Neonas the brain of the pipeline.

## Stage 1: Raw capture (and what "one take" really means)

Stage one is just me sitting down with a tripod camera and a separate desk microphone for better audio.

Whenever I can, I try to record the whole video in "one take." By one take, I don't mean one continuous, perfect performance. If I fumble a word mid-sentence, I don't stop recording or stress about it. I just pause, mumble "okay, let's try that again," and restart the line.

Once I'm done filming, I run one command to upload the camera footage and separate mic recording so my agent has access to them.

## Stage 2: Gemini Neon sync, cutting, and animations

From there, the pipeline hands the raw shoot to Gemini Neon.

First, it automatically lines up the higher-quality microphone audio with the camera footage. Once audio and video are synced, it analyzes the transcript and starts cutting the recording into clean clips.

At this point, I let the model use its judgment to strip out fumbles and false starts. Usually it's pretty obvious where I tripped up or said "let's try that again."

People talk a lot about using AI to replace human work. Used thoughtfully, I think it does something much more useful: it clears away the busywork of producing content so you can put more of your energy into the actual quality of your ideas. That's the same shift happening in software engineering, where you spend more of your time on the conceptual and strategy side.

While assembling that first draft, the pipeline also looks for moments where a visual helps explain what I'm saying and builds custom animations synced directly to my speech.

## Stage 3: Timestamped feedback in a review dashboard

Where this gets really useful is the review loop.

Instead of opening a timeline editor to nudge clips around by hand, I built a small web dashboard where I can watch the draft, scrub through it, pause at any moment, and leave a comment anchored to that exact timestamp.

I can drop a quick note like "this cut feels a bit weird" or "I didn't like that take, let's try the earlier one," and my agent picks up those comments and renders an updated cut.

## Stage 4: Audio-only pickups behind animation screens

Sometimes after reviewing a cut, I realize my camera clips didn't quite complete a thought, or my agent flags a spot that needs a cleaner bridge.

Usually by that point I've already packed away my camera, though my microphone stays set up on my desk. Instead of setting up the camera and lighting all over again, I just record a quick audio-only pickup.

The pipeline slots that short overdub cleanly behind one of the animation screens. That one trick takes a ton of pressure off filming, because you don't have to nail every single transition perfectly on camera.

## Zero manual editing, multi-format outputs

Once the edit feels right, I stay in Antigravity and have the agent finish packaging the release.

From the same project, it generates thumbnails, exports the 16:9 landscape video for YouTube, and cuts a vertical 9:16 portrait version for Reels and Shorts across other social channels.

I'm still experimenting with this pipeline every week to see how relaxed and fast I can make the workflow while keeping the focus on the content itself. If you're interested in how to build an agentic video pipeline like this for your own work, drop a comment on the video or send me a message.

Submit

Preview

Dismiss