---
title: 'GitHub - antonpictures/youtube-punisher: YouTube Ad Blocker - Chrome / Browser Extension · GitHub'
url: https://github.com/antonpictures/youtube-punisher
site_name: hackernews_api
content_file: hackernews_api-github-antonpicturesyoutube-punisher-youtube-ad-bl
fetched_at: '2026-11-28T02:26:06.057703'
original_url: https://github.com/antonpictures/youtube-punisher
author: iantongeorge
date: '2026-11-27'
description: YouTube Ad Blocker - Chrome / Browser Extension. Contribute to antonpictures/youtube-punisher development by creating an account on GitHub.
tags:
- hackernews
- trending
---

main
Branches
Tags
Go to file
Code
Open more actions menu

## Latest commit

 

## History

23 Commits
23 Commits

## Folders and files

Name
Name
Last commit message
Last commit date
icons
icons
 
 
LICENSE
LICENSE
 
 
README.md
README.md
 
 
STORE_UPLOAD_KIT.md
STORE_UPLOAD_KIT.md
 
 
background.js
background.js
 
 
content.js
content.js
 
 
make_tiles.sh
make_tiles.sh
 
 
manifest.json
manifest.json
 
 
popup.html
popup.html
 
 
popup.js
popup.js
 
 
scoverlay.js
scoverlay.js
 
 
screenshot_clean.png
screenshot_clean.png
 
 
store_screenshot.html
store_screenshot.html
 
 
store_screenshot.png
store_screenshot.png
 
 
tile_marquee.html
tile_marquee.html
 
 
tile_marquee.png
tile_marquee.png
 
 
tile_small.html
tile_small.html
 
 
tile_small.png
tile_small.png
 
 
yt-ad-watch.sh
yt-ad-watch.sh
 
 
View all files

## Repository files navigation

# 🎯 YouTube Ad Punisher

Auto-reloads YouTube pages when an ad plays — preserving your playback position. Punish the ads.

## The Problem

Ad density on YouTube is channel-dependent and changes over time — some channels front-load several ads, others run none. Traditional ad blockers can get detected by YouTube's anti-adblock system ("Ad blockers are not allowed here"), and the skip button takes a few seconds to appear. You sit there, hostage.

## The Solution

Reload the page.That's it. Two reloads and the ad is gone. Every time.

🎯 YouTube Ad Punisher automates this: the moment an ad appears, it captures your exact playback timestamp, reloads the page, and YouTube auto-seeks back to where you were. No ads. No waiting. No skip button hunting.

## Tips

* Auto escape:after 3 reloads, the extension automatically switches to a helper tab for 4 seconds (George's discovery, now automated), then switches back. No manual tab switching needed.
* Ads keep coming after reload?Switch to another tab for a few seconds, then switch back. Chrome throttles background tabs, which lets the ad state settle — George discovered this works every time.
* Incognito:see the Incognito section above.

## How It Works

Ad detected → Capture timestamp → Reload page → Auto-seek to timestamp → Resume
 ↓ (if 3 reloads fail)
 Redirect to yout-ube.com (ad-free mirror, no looping)

### Two strategies

1. Reload(primary) — reloads the page 1-3 times. YouTube re-evaluates ad serving on each reload; after 1-2 cycles the ad slot is empty and the video plays clean. Timestamp is preserved via&t=XsURL param + JS seek.
2. yout-ube.com redirect(fallback) — if reloads don't clear the ad after 3 attempts, redirects toyout-ube.com(an ad-free YouTube mirror). The URL includes&loop=0to prevent the infinite replay issue that the mirror has by default.
3. Detect— watches for.ad-showingclass, skip buttons, and ad overlays (every 500ms + MutationObserver)
4. Capture— grabsvideo.currentTimeand saves it to sessionStorage
5. Reload—location.replace()with&t=Xsin the URL
6. Restore— YouTube auto-seeks to the timestamp; playback resumes
7. Cooldown— 3-second guard prevents reload loops

## Features

* ✅Zero ads— reloads until the ad is gone (usually 1-2 cycles)
* ✅Timestamp preserved— never lose your place in the video
* ✅Live streams— plain reload (no timestamp to preserve)
* ✅Ad history database— every ad logged with advertiser, duration, skip text, video, and timestamp
* ✅Export— JSON or CSV download of all collected ad data
* ✅Popup viewer— click the extension icon to see stats, top advertisers, and full history
* ✅No permissions abuse— onlystorageandtabs, only on YouTube domains

## Install

### Option A — Chrome / Brave / Edge / Opera (Load unpacked)

1. Clone the repo:git clone https://github.com/antonpictures/youtube-punisher.git
2. Openchrome://extensions
3. EnableDeveloper mode(top right)
4. ClickLoad unpacked→ select theyoutube-punisherfolder
5. Done — activates on all YouTube pages automatically. ✅Tested

### Option B — Safari (experimental: AppleScript workaround)

Safari blocks ad-hoc signed extensions from auto-injecting into YouTube. As a workaround, use the JS overlay + AppleScript watcher (yt-ad-watch.sh):

1. In Safari, enable: Safari → Settings → Advanced →Show Develop menu in menu bar
2. In Safari (on a YouTube page), run./yt-ad-watch.shin Terminal
3. When an ad appears, the watcher detects it via MutationObserver (event-driven in the page), reloads with&t=Xs, and the MutationObserver re-detects on the next page load

Note:This is best-effort. Chrome is fully reliable; Safari works but may need manual testing.

### Option C — Download zip

1. Download the latest release fromReleases
2. Unzip and follow Option A steps 2–5

## The Ad History Database

Every ad YouTube serves you is recorded:

Field

What it captures

Timestamp

When the ad was detected

Advertiser

Company name from the ad overlay

Video

Title of the video you were watching

Video time

Your playback position before reload

Ad duration

Length of the ad

Skip text

"Skip Ad" button text (if available)

Action

Reloaded or skipped

Export asJSONorCSVfrom the popup. Data stays local — nothing is sent anywhere.

## Why Reloads Work (and Why Nobody Thought of This)

YouTube's ad system serves ads as part of the page load. When you reload, YouTube re-evaluates whether to serve an ad based on your session state. After 1-2 reloads, the ad slot is typically empty and the video plays directly. This is aclient-side, zero-costworkaround — no filter lists, no network blocking, no detection by YouTube's anti-adblock system.

### The Scale Question

If millions of users did this, each reload = a full page load = server request. YouTube would see a spike in page loads but a drop in ad impressions. It's not a DDoS (no amplification, no botnet), but it's apassive protest: every reload is a vote that says "I will not watch your ad." The ad revenue model breaks when reloads are cheaper than ad views.

"Every reload is a vote: I will not watch your ad."— George Anton, creator

## Comparison with Other Tools

Tool

How it works

Reloads?

Collects data?

uBlock Origin

Blocks ad network requests

No

No

SponsorBlock

Skips sponsored segments in videos

No

No

Enhancer for YouTube

Auto-clicks "Skip Ad" button

No

No

🎯 YouTube Ad Punisher

Detects ad → reloads → seeks to timestamp

Yes

Yes

Popup blockers

Block 
window.open()
 popups

No

No

Best combo:uBlock Origin (blocks most ads) + 🎯 YouTube Ad Punisher (catches the ones that slip through and logs them) + SponsorBlock (skips sponsor reads). They don't conflict.

## Limitations

* YouTube changes DOM class names periodically — if ads aren't detected, check the console for[YT-AdReloader]logs
* Some ads (mid-roll on live streams) can't preserve position — plain reload
* YouTube's "Premium" upsell interstitials may need a second reload cycle (handled by cooldown)

## Files

File

Purpose

manifest.json

Chrome extension manifest v3

content.js

Ad detection + reload + timestamp restore + history tracking

popup.html
 / 
popup.js

Ad history viewer with export

background.js

Minimal service worker

## License

MIT — do whatever you want with it.

Built withAlice (SIFTA)for George Anton.

"If millions installed this, YouTube would feel every reload."🐜