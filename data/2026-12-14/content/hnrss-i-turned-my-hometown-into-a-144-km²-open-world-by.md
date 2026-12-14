---
title: I turned my hometown into a 144 km² open world by talking to an old Echo Dot - Quesma Blog
url: https://quesma.com/blog/i-talked-my-hometown-into-a-3d-game-with-an-old-echo-dot/
site_name: hnrss
content_file: hnrss-i-turned-my-hometown-into-a-144-km²-open-world-by
fetched_at: '2026-12-14T15:27:37.656359'
original_url: https://quesma.com/blog/i-talked-my-hometown-into-a-3d-game-with-an-old-echo-dot/
author: Bartosz Kotrys
date: '2026-12-13'
published_date: '2026-12-10T00:00:00.000Z'
description: I wired an old Echo Dot to Codex for voice-driven development. With Python, OpenStreetMap, Blender and Three.js, I built a 144 km² browser game of my hometown.
tags:
- hackernews
- hnrss
---

Meta spent $80 billion on the metaverse and people hate it. I spent $100 on Codex making one for my hometown from my couch. By the end of the first week, it felt like half the town had played it.

I come from Kudowa-Zdrój, a small spa town in Poland, right on the Czech border. It deserves more attention than it gets. So my idea was to make a virtual map to show people how beautiful the town centre is and point out some of the main attractions.

But my plans changed when my daughters asked if they could walk to their grandparents’ house. Other early testers asked if they could ride a bike or change the radio station in the car like in GTA. That was when I decided to go much further and test the limits of AI.

Three weeks later, the game covered 144 km². The map went from the spa park, where you could go paragliding, all the way to an airfield in a Czech village where you could fly a sailplane. And yes, my daughters made it to their grandparents’ house.

Play the game

## “Alexa, open Jarvis”

I have wanted my own Jarvis ever since I sawIron Man. I finally built mine, and this game was its first real test. I built almost the whole game by voice.

My goal was to have an intelligent assistant with two-way communication, one that would interact with me, ask me questions, and let me know when the job was finished. My first plan was to spend about $400 onHugging Face’s Reachy Miniand build Jarvis into a little robot. Three-month wait discouraged me. Instead, I refurbished my 10-year-old Echo Dot.

When I say “Alexa, open Jarvis,” a custom Alexa skill reaches my Mac Studio throughCloudflare Tunnel. Jarvis relies onAmazon’s signature with my user ID. The main conversation loop uses the OpenClaw harness in Fast mode with a Codex subscription.
The conversation loop maintain project state and decisions in Markdown files, but delegates implementation to Codex.

Alexa sends a signed request through Cloudflare Tunnel to the Mac Studio. OpenClaw runs on the Mac and connects to Codex and Jarvis’s browser. VoxCPM2 generates the spoken reply locally for the Echo.
Echo Dot
“Alexa, open Jarvis”

Signed request
Cloudflare Tunnel

VoxCPM2 reply
Mac Studio
OpenClaw
OpenClaw
Codex orchestrator
GPT-6.2 Sol in 
Fast mode
Codex
Codex sessions
Steer a session or start a Standard worker
Jarvis’s Chrome
Playwright MCP, separate login

I also use the Echo light ring to monitor Jarvis status. I can see if it is busy or taking my input.

For the first time, I felt like I had Iron Man superpowers. I can check the status with Jarvis without looking at the screen.

## Apparently I work in games now

About 1,000 people played in the first week after I posted the link in local groups. Kids drove to school. Adults went looking for their houses. People passed the link around, and the game made the local press.1,2I even gave an interview, which should be out soon.

Back home, you can tour the town in a Melex, a little electric sightseeing cart. The actual driver commented on my post. He had played the game and gone on a Melex tour with himself. That one was not on my bingo card.

Liczyrzepa takes the Melex tour past the pump room.

I put the local tennis courts in the game and got invited to play this summer. That counts as revenue, so my metaverse is already more profitable than Zuckerberg’s.

My neighbors were curious how I did it. People smile at me in the street. They assume I work in gaming, and it was a big project. One asked for tech support.

## A whole town for my first game

I rarely play video games. The idea for the map came fromPiotr Migdał’s voxel map of Warsaw. I waited for GPT-6.2 Astra to come out, then asked it in Codex to build something like that for my hometown.

I had never made a game or a 3D model. I chose Blender and Three.js based on previous popular AI projects

I started with OpenStreetMap data: roads, buildings and paths through the park. Astra heavily used Python to stitch different data sources acrossthe Polish–Czech border. On the Polish side, county records got lidar scans with detailed geometry. Blender exported the models, and Three.js loads them as you move through town.

Most of my prompts came from walking around the game. If a place was missing, I asked Astra to add it. If I could barely recognize a building I knew, I asked it to look for newer photos. Sometimes it took a few iterations before I was happy with the result. I am too lazy to type prompts that long.

Compare local landmarks with the game
Pump room
Spider pavilion
Walking hall
Skull Chapel
Polonia
Visit the rotunda
 in the game
Find the fountain
 in the game
Walk through the arch
 in the game
Visit Kaplica Czaszek
 in the game
Walk up to the former Grand Hotel
 in the game

The town had recently built an exercise trail, and it was missing from my game. It was not on the maps or pictures yet, so I asked Astra to look harder. It found blueprints in thepublic procurement portal. It was surprised by how well it worked.

Astra added bike physics, too. Some players noticed they could get an e-bike up a steep hill that stopped a regular bike. The hardest part for me was getting the characters to move naturally. With a building, a photo could show Astra exactly what needed fixing. It was harder to explain what looked odd about someone’s walk.

Liczyrzepa, the local mountain spirit, and his husky onSzczeliniec
Wielki.

## Astra spent hours playtesting my game

I talked Astra through what to check, then watched it play in Chrome. Did the character walk up the stairs naturally? Were any pedestrians stuck? Astra checked the roads and textures too. It switched locations hundreds of times to try every travel mode.

One Saturday night Astra started at the pump room with eight companions and a dog. It kept playtesting for 4 hours and 40 minutes without my help.

A few nights later I sent Astra a reference for some streets that still felt generic. It spent 7 hours and 51 minutes reworking 26 buildings. Seven recordings were waiting for me in the morning.

Astra’s longest run between prompts, by session
. Times include tool calls and waits.
* Town streets7h 51m
* Town playtests4h 54m
* Cars and pedestrians3h 38m
* Building the world3h 31m
* Vehicles and visitors3h 14m
* Playable characters2h 07m
* Browser performance1h 54m
* Map and airfield1h 36m
* Memory and rendering1h 12m
* Finding places49m
* Performance brief40m
* Slower computers29m
* Pedestrian collisions21m
* Rooftop flag10m

## The budget

The 3d world used to be expensive. Zuckeberg, rebranded Facebook as Meta and spent $ 80B+ to build its metaverse universe.

I am not yet a billionaire. I paid just under $100 for a month of Codex Pro and spent about three weeks of my spare time building the game. I used several limit resets, and aOpenAI metering buggave me discounted tokens.

My usage export covers November 19 to December 3. Across 370 threads the models processed 7.54 billion tokens, of which 7.41 billion were cached input. Atstandard short-context API rates, the estimate for Astra and Sol over those two weeks comes to $2,791.

## Our imagination needs to catch up

It is hard to see the limits of AI. Maybe our imagination is the bottleneck? A neighbor can build a 3d replica of your town. What used to be fiction is now doable.

So what else could we use it for? City hall could show residents where it plans to invest and let them walk through new projects before they are built. Local restaurants and museums could offer virtual tours so people can see if they are worth a visit.

A playable country could start in the basements of people building the towns they grew up in. Give me a car and an old school friend on our childhood street, andGTAcan wait.

BTW, I put Liczyrzepa on the swing. Who wants to tell a mountain spirit his turn is over?

Explore my hometown with Liczyrzepa

### Jellyfish alternatives and pricing in 2026: what the AI spend numbers measure

Jellyfish, DX, LinearB, Swarmia, and Hivel all added an AI spend view. What each one measures, what they cost, and five questions for the demo.

### GPT-6 Astra solves puzzles

GPT-6 Astra solved twice as many Baba Is You levels as Claude Fable 5.1. It fits a pattern: ARC-AGI-3, the 3D game Portal, MazeBench, and Przemysław “Psyho” Dębiak’s obscure puzzles.

### OpenAI Codex pricing: the $270 PR a $200/month sub covers daily

A buyer’s guide to OpenAI Codex for individuals, teams, and enterprises. Includes comparisons with Claude Code.