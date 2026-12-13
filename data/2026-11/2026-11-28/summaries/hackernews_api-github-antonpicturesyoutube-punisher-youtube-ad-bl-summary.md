---
title: GitHub - antonpictures/youtube-punisher: YouTube Ad Blocker - Chrome / Browser Extension · GitHub
url: https://github.com/antonpictures/youtube-punisher
date: 2026-11-27
site: hackernews_api
model: llama3.2:1b
summarized_at: 2026-11-28T02:38:05.990403
---

# GitHub - antonpictures/youtube-punisher: YouTube Ad Blocker - Chrome / Browser Extension · GitHub

**GitHub - antonpictures/youtube-punisher: YouTube Ad Blocker - Chrome / Browser Extension**

**Overview**

A YouTube ad blocker extension that reloads the page after an ad plays, preserving the playback position and auto-seeks to the exact timestamp.

**Key Features**

* Auto-reloads YouTube pages when an ad plays
* Preserves playback position
* Auto-seeks to the exact timestamp
* No ads, no waiting, no skip button hunting

**How it Works**

1. Ad detection: The extension captures the timestamp of an ad play.
2. Reload: The extension reloads the page.
3. Auto-seek: The extension auto-seeks to the exact timestamp.
4. Resume: The extension resumes playback.

**Strategies**

1. Reload(primary): Reloads the page 1-3 times to clear ad serving.
2. yout-ube.com redirect(fallback): Redirects to a clean YouTube mirror (ad-free) if reloads don't clear the ad.

**Technical Details**

* Uses MutationObserver to detect ad overlays
* Captures video.currentTime using sessionStorage
* Reloads the page with location.replace() with t=XsURL param and JS seek
* Preserves playback position using sessionStorage

**Tips and Tricks**

* Auto escape: after 3 reloads, the extension automatically switches to a helper tab for 4 seconds.
* Ads keep coming after reload? Switch to another tab for a few seconds, then switch back.
* Incognito: see the Incognito section above.