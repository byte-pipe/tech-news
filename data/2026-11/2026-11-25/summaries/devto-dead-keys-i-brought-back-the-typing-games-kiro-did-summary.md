---
title: Dead Keys: I Brought Back the Typing Games. Kiro Did the Heavy Lifting. - DEV Community
url: https://dev.to/earlgreyhot1701d/dead-keys-i-brought-back-the-typing-games-kiro-did-the-heavy-lifting-5gc2
date: 2026-11-21
site: devto
model: llama3.2:1b
summarized_at: 2026-11-25T06:11:50.163203
---

# Dead Keys: I Brought Back the Typing Games. Kiro Did the Heavy Lifting. - DEV Community

**Built via AI with 950 tests in 35 hours**

**The Keys You Miss Become the Lesson**

**TL;DR**: Dead Keys is a typing game developed for the Kiroween 2026 hackathon, which trains players to type correctly by highlighting missed keys on a heat map and creating drills based on them.

**What it does**

* Plays a simulated typing game on a web app (dead-keys.vercel.app) with two classic modes (words and falling words)
* Highlights missed keys on a heat map
* Creates drills based on missed keys, with options to build drills weighted towards red keys, practice lines for practice, and offline play
* Optional AI layer can be enabled to assist with practice lines

**How it works**

* The model has 950 passing tests in 35 hours
* Kiro built the core of the game from specs, including the engine, storage, gameplay, drills, and MCP server
* Claude wrote the specs and reviewed each block to ensure quality
* The AI layer can be enabled to assist with practice lines

**Features**

* Home row first, with accuracy as the primary goal
* Two drills per lesson, with options for different types of drills
* Daily drills with a ghost of the player's best run to race against
* Offline play once it's loaded
* Optional AI layer for assistance with practice lines
* Supports Amazon Nova Micro on Bedrock
* Supports offline play on the heat map

**Spec-driven development**

* Kiro built the game spec-first, using the engine, storage, first screens, gameplay, drills, and MCP server
* Claude reviewed each block to ensure quality and contributed to the game's later features
* The AI layer can be enabled to assist with practice lines.