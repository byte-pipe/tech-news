---
title: 'GitHub - Vincentwei1021/video-shotcraft: AI video skill for Claude Code & Codex — cinematic, editable product promos with Remotion: 124 shot recipe cards, 150 motion previews, beat sync, sound design, Motion Workbench & JianYing (CapCut CN) export. · GitHub'
url: https://github.com/Vincentwei1021/video-shotcraft
site_name: github
content_file: github-github-vincentwei1021video-shotcraft-ai-video-skil
fetched_at: '2026-11-15T22:28:03.009821'
original_url: https://github.com/Vincentwei1021/video-shotcraft
author: Vincentwei1021
description: 'AI video skill for Claude Code & Codex — cinematic, editable product promos with Remotion: 124 shot recipe cards, 150 motion previews, beat sync, sound design, Motion Workbench & JianYing (CapCut CN) export. - Vincentwei1021/video-shotcraft'
---

main
Branches
Tags
Go to file
Code
Open more actions menu

## Latest commit

 

## History

117 Commits
117 Commits

## Folders and files

Name
Name
Last commit message
Last commit date
.claude-plugin
.claude-plugin
 
 
.github
.github
 
 
agents
agents
 
 
assets
assets
 
 
demos
demos
 
 
gallery
gallery
 
 
jianying-export
jianying-export
 
 
publish
publish
 
 
references
references
 
 
shot-polish
shot-polish
 
 
template
template
 
 
videos/
readme-workflow
videos/
readme-workflow
 
 
workbench
workbench
 
 
.gitignore
.gitignore
 
 
LICENSE
LICENSE
 
 
README.md
README.md
 
 
README_CN.md
README_CN.md
 
 
README_JA.md
README_JA.md
 
 
README_RU.md
README_RU.md
 
 
README_TW.md
README_TW.md
 
 
SKILL.md
SKILL.md
 
 
package-lock.json
package-lock.json
 
 
package.json
package.json
 
 
View all files

## Repository files navigation

# video-shotcraft

English|中文|繁體中文|日本語|Русский

▶ Browse all 150 shots in the Gallery·🎬 Watch the Showcase

## What it does

Tell Claude Code or Codex "make a promo for my product". The agent captures your real pages, picks shots
from a library of tuned motion recipes, storyboards the film, animates it withRemotion, cuts it to the beat, adds sound design, checks every frame and hands you
a finished MP4 you can keep editing.

It is not a video generator. Every frame is drawn by code from your own screenshots and copy, so the result is
sharp, on-brand and fully editable.

How it works

## What's new

Important

### 🎬 2026-10 · Shot library refresh

All 216 demos were polished and reviewed. The best versions now make up124 cards / 150 shots, with fresh Gallery previews and video-shotcraft branding.

* 2026-09 ·Motion Workbench.Keep editing the delivered film in a CapCut-style browser editor.
* 2026-08 ·video-talkcraft, the narration-video
sibling: script + voiceover in, every motion beat locked to the voice
(78 narration previews).
* 2026-08 · JianYing (CapCut CN) export.The final film becomes an editable JianYing draft: per-shot clips,
native caption tracks, separate SFX/BGM tracks. Verified on JianYing Pro 11.2 for macOS
(guide).

## ❤️ Sponsors

APIMart

Thanks to APIMart for sponsoring this project! APIMart is a low-cost API platform for AI image & video generation — GPT-Image-2 from $0.006/image, 160+ images per dollar. One async API covers both image and video: submit a task, get an ID, fetch results via polling or callback. Batch tens of thousands of images without timeouts, switch models without changing code. Pay-as-you-go with no monthly fee —sign up hereto get started.

AWS

Amazon Web Services (AWS) offers reliable, scalable cloud computing services, including compute, storage and AI.

Explore AWS →

## Install

Built and tuned for Claude Code and Codex. The simplest way is to hand your agent the link:

Install this skill for me: https://github.com/Vincentwei1021/video-shotcraft

Or with theskillsCLI:

npx skills add Vincentwei1021/video-shotcraft

Or by hand:

git clone https://github.com/Vincentwei1021/video-shotcraft.git

cd
 video-shotcraft
ln -s 
"
$(
pwd
)
"
 
~
/.claude/skills/video-shotcraft 
#
 Claude Code

ln -s 
"
$(
pwd
)
"
 
~
/.codex/skills/video-shotcraft 
#
 Codex

In mainland China, clone from the AtomGit mirror if GitHub is slow:git clone https://atomgit.com/VincentWei/video-shotcraft.git.

## Use

Just describe the film. No command needed.

Say

What happens

Use video-shotcraft to make a promo for my product.

The agent introduces the Ink Press template and asks whether to use it, then captures your pages and builds the film

Make a launch film for this repo with the Ink Press template.

The fastest path: your screenshots, copy and logo dropped into a validated template

Use the deck-deal-flyin and row-embed shot cards to present this feature.

You pick the shots by name (copy names straight from the Gallery)

Design a product close-up inspired by spotlight-hero-card.

One shot, adapted to your product

## Shot library

124 recipe cards in 10 categories, 150 shots in total. Search, filter and copy card names in theGallery.

Opening & Brand
 · 11 shots
text-as-mask: the product shows through the title

Camera
 · 13 shots
exploded-view: the page tilts and comes apart

Transitions
 · 19 shots
card-flock-tumble: a flock of cards becomes the headline

Typography
 · 25 shots
flying-words: a word tunnel resolves into the motto

UI Entrance
 · 22 shots
card-stack: a fan of cards deals into place

Interaction
 · 13 shots
palette-theme-ripple: a new theme ripples across the UI

Data
 · 9 shots
axis-rescale-shock: the spike breaks the axis

Light & Emphasis
 · 23 shots
spotlight-sweep: a stage light finds the title

Rhythm
 · 8 shots
paparazzi-flash: three flashes, three crops, one number

Outro
 · 7 shots
input-morph-assemble: the chat box builds the logo

Each card lives inreferences/shots/<category>/<card>.md, with its Remotion implementation indemos/<category>/<card>/(seedemos/README.mdfor how to wire one into your project).

## Motion Workbench

After delivery the skill opens a CapCut-style editor in your browser
(node workbench/scripts/open.mjs <project>). The film is split into shot, transition, caption and SFX tracks
exactly as authored. Select any shot to edit its copy, font sizes and colours, move, trim or speed-ramp clips,
drag in any of the 150 library shots, then export with Remotion. Preview and render are frame-identical.

Workbench guide, every panel with screenshots(Chinese) ·Integration contract

## What you get

Output

Details

Final film

MP4
, 1920×1080, 30 fps, h264, with music and sound design

Remotion project

The full source of your film: every shot is a React component you or the agent can change

Motion Workbench

Opens after delivery: tracks, inspector, retime, swap shots, export (
details
)

JianYing draft

Optional: an editable JianYing (CapCut CN) project with per-shot clips, captions and audio tracks

Social publishing

Optional, when you ask: publish the finished film via Upload-Post to TikTok, Instagram, YouTube, LinkedIn, X and more. Confirm caption and platforms, then dry-run before posting (
guide
)

Also in the box: reusable Remotion components (2.5D page camera, captions, flash cuts, digit rolls), Freesound SFX search/download tools and
5 BGM tracks, page-capture scripts, and the production method itself (capture, visual direction, storyboarding,
sound design, beat sync, final QA) inreferences/.

## Showcase

Share your film.Made something with video-shotcraft?Submit itwith the
Showcase issue form. After review it appears on theShowcase page.

## Requirements

Needs

For

Node.js and npm

Remotion rendering, the template and the workbench

ffmpeg / ffprobe

Frame checks and final QA

uv

Only for BGM beat analysis (runs a one-off Python script)

puppeteer

Only for page capture; the capture script installs it on demand

Remotion downloads its own headless Chrome on first render. Tested on macOS; Linux works with the notes below.

Headless Linux / CI notes

Rendering on a headless Linux box (tested: 2 cores, Node 22) hits three walls:

1. Concurrency cap.remotion still/renderfails with "Maximum for --concurrency is 2" on low-core
machines. Pass--concurrency=1.
2. Old headless removal.Recent Chrome/Chromium dropped the old headless mode, so pointing Remotion at
system Chromium fails to launch. Use a chrome-headless-shell binary instead of full Chrome.
3. Blocked CDN.If remotion.media is unreachable (common in mainland China), the automatic headless-shell
download fails. Pass--browser-executable=<path-to-local chrome-headless-shell>.

With these three flags, frame renders from the bundled template work.

Repository structure

video-shotcraft/
├── SKILL.md # Agent entry point and core production rules
├── references/
│ ├── pipeline.md # End-to-end production workflow
│ ├── shots/ # 124 shot recipe cards in 10 functional categories
│ ├── sequences/ # Reusable full-video structures and sequence patterns
│ ├── aesthetic-rules.md # Visual QA criteria
│ ├── music-beat-sync.md # BGM analysis and beat-sync methodology
│ ├── sound-design.md # Sound-design guidance and examples
│ ├── sfx-sourcing.md # Freesound search, download, analysis and credits
│ ├── jianying-export.md # JianYing (CapCut CN) project-export guide
│ ├── publish-upload-post.md # Optional social publishing (Upload-Post API)
│ └── workbench.md # Motion workbench: manifest contract + editability rules
├── demos/ # Remotion reference implementations (same categories)
├── gallery/ # Static motion-preview Gallery
├── template/ # Runnable complete video template
├── jianying-export/ # JianYing draft installers (mac tested / win untested)
├── publish/ # Optional social publisher (stdlib-only Python) + offline tests
├── workbench/ # Post-delivery motion workbench (Vite + Remotion Player)
└── assets/
 ├── lib/ # Reusable Remotion components
 ├── scripts/ # Page capture + Freesound CLI and offline tests
 └── audio/
 └── bgm/ # 5 BGM options; SFX downloaded per project

For the full workflow seeSKILL.md, theproduction pipelineand thevisual QA criteria.

## Audio and assets

SFX come directly fromFreesound, downloaded into each video's project.
The shared SFX library has been removed. Thesourcing guidecovers search,
CC0 / CC BY filtering, MP3 preview downloads, measurements and source/credit manifests. The Python CLI
uses the standard library; downloading and analysis require FFmpeg. No API key is needed.Sound designcovers timing and mixing. The template retains its fixed
historical audio for playback and regression checks; new product videos source their SFX from Freesound.
BGM options remain inassets/audio/bgm/.

Product screenshots bundled with the template are demonstration assets. Replace them with screenshots of your
product before publishing, and check whether any product, customer or personal data needs to be anonymized.

## License

* Code and docs:Apache-2.0.
* Freesound audio: each file under its recorded license; retain the project manifest and publish required CC BY credits.
* BGM: seeATTRIBUTION.md. Historical template audio: seetemplate credits.
* Remotionhas its ownlicense: free for individuals and small
teams, companies may need a paid license.

## Acknowledgements

Many recipes were distilled by studying the motion language of outstanding official product films, including
promos fromClickUp, Perplexity, Slack, Notion, Figma, Framer, Bear, Raycast, Pitch, Miro, Superhuman and
Loom. The cards document techniques (timing, easing, choreography) re-implemented from scratch; no footage,
artwork or brand assets from these films are included. All trademarks belong to their owners, and none of these
companies are affiliated with or endorse this project.

The Freesound sourcing workflow was inspired byvibe-motion/sound.
Thanks to its authors for sharing the approach of selecting sounds by source descriptions, duration,
download counts, rating counts and licenses. Video Shotcraft's search/download CLI is independently implemented.

Thanks also toRemotion, which powers every demo and template here;Freesoundand its contributors for project SFX;Mixkitfor BGM and historical template audio; the game-feel
and animation communities whose published principles inform several cards; andClaude Code, with which this
library was built, iterated and QA'd using the same workflow the skill teaches.

## Follow me

## Star history