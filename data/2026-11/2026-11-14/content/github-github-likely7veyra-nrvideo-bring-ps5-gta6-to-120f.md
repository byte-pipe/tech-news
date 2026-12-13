---
title: 'GitHub - Likely7/Veyra-NRVideo: Bring PS5 GTA6 to 120FPS with DLSS 5. An advanced Windows video player and capture enhancement tool featuring real-time preview for videos, images, and capture card sources. Combine AI-powered Super Resolution, DLSS5 image enhancement, and Frame Generation to deliver a next-generation visual experience. · GitHub'
url: https://github.com/Likely7/Veyra-NRVideo
site_name: github
content_file: github-github-likely7veyra-nrvideo-bring-ps5-gta6-to-120f
fetched_at: '2026-11-14T06:00:17.080548'
original_url: https://github.com/Likely7/Veyra-NRVideo
author: Likely7
description: Bring PS5 GTA6 to 120FPS with DLSS 5. An advanced Windows video player and capture enhancement tool featuring real-time preview for videos, images, and capture card sources. Combine AI-powered Super Resolution, DLSS5 image enhancement, and Frame Generation to deliver a next-generation visual experience. - Likely7/Veyra-NRVideo
---

main
Branches
Tags
Go to file
Code
Open more actions menu

## Latest commit

 

## History

1,336 Commits
1,336 Commits

## Folders and files

Name
Name
Last commit message
Last commit date
.github/
workflows
.github/
workflows
 
 
apps
apps
 
 
assets
assets
 
 
cmake
cmake
 
 
config
config
 
 
docs
docs
 
 
i18n
i18n
 
 
include/
veyra
include/
veyra
 
 
licenses
licenses
 
 
loop
loop
 
 
prototypes/
ui-redesign-2026-09-25
prototypes/
ui-redesign-2026-09-25
 
 
qml/
Veyra
qml/
Veyra
 
 
scripts
scripts
 
 
services/
remoteplay-probe
services/
remoteplay-probe
 
 
shaders
shaders
 
 
src
src
 
 
tests
tests
 
 
third_party
third_party
 
 
tools
tools
 
 
.gitattributes
.gitattributes
 
 
.gitignore
.gitignore
 
 
AGENTS.md
AGENTS.md
 
 
CMakeLists.txt
CMakeLists.txt
 
 
CMakePresets.json
CMakePresets.json
 
 
LICENSE
LICENSE
 
 
README.md
README.md
 
 
README_CN.md
README_CN.md
 
 
README_EN.md
README_EN.md
 
 
REAMDE MP4.mp4
REAMDE MP4.mp4
 
 
THIRD_PARTY_NOTICES.md
THIRD_PARTY_NOTICES.md
 
 
VEYRA_AGENT_EXECUTION_PLAYBOOK_V1.md
VEYRA_AGENT_EXECUTION_PLAYBOOK_V1.md
 
 
VEYRA_PRODUCT_SPEC_V1.md
VEYRA_PRODUCT_SPEC_V1.md
 
 
Veyra.cmd
Veyra.cmd
 
 
run-test.cmd
run-test.cmd
 
 
vcpkg.json
vcpkg.json
 
 
View all files

## Repository files navigation

# Veyra

### Real-time GPU Video Enhancement for Windows

Super Resolution · Denoising · HDR · Frame Generation · Capture · PS5 / Xbox / PC Streaming

Turn local video, capture cards and game streaming into one real-time GPU enhancement pipeline.

79K+ cumulative Veyra portable-package downloads(79,332 as of 2026-11-08) ·103K+ downloads across all GitHub Release assets(103,337 including source archives, checksums and images).GitHub Releases· Counts are download events, not unique users.

⬇ Download Latest Release·📖 User Guide / Wiki·🇨🇳 简体中文·🐛 Report an Issue

One engine. Any source. Real-time enhancement.

## ⭐ Star History

Open source · GPL-3.0 · Windows 11 · C++ · DirectX 12 · NVIDIA & AMD

2.1.2 update:dual SR, SR-then-downsample, NVIDIA Low Latency, experimental RX 7000 NR and capture/FG/audio/volume fixes.Full update and migration.

2.1.1 historical release, 2026-10-27:processed-picture recording with audio,90° playback rotation, per-layer NR percentage controls and export sizing, event-driven refresh/VRR/HDR queries, AMD HDR+NR handling, AA ordering, capture timestamp handling, NR shutdown, popup layout, screenshots and fullscreen fixes.All changes since2.1.0.

New-effect cost examples:RTX5070 standard4K anti-aliasing fixtures: FXAA0.15ms, SMAA/MLAA0.30ms. Final single-face mesh beauty:1080p0.93ms,4K1.42ms. Costs vary with content/hardware; no local AMD speedup percentage was measured.Conditions and limits.

📖English User Guide / GitHub Wiki— installation, software setup, capture card compatibility, troubleshooting, and community-tested solutions.中文知识库（飞书）.

2.1.5:Smoother frame pacing after capture deduplication and preview correction for invalid capture timestamps.Full changes.

2.1.4:Optional VB-CABLE capture audio, DLSS/FSR/RTX dual super resolution, NVIDIA DLAA, HDR wide-gamut restoration, NR inference reuse, 1% low FPS, and recording and compatibility fixes.Full changes and settings migration.

2.1.3:Three RTX Video SR families and independent second-pass models, medium defaults, inline NR web/list editing, RTX30 VFG compatibility, RX7000 multi-GPU and seeking/menu fixes.Full changes, comparison and migration.

## Highlights

2.0.4 NR controls:each NR layer'sEnhancement delta → Total strengthnow reaches 5.Picture controldefaults off; enable it and select Automatic or Manual. Automatic values now adapt separately to styles 0/1/2, with an amount slider (0 retains raw strength, 1 applies full correction). The nine manual controls cover hue, chroma, neutral tint, source color retention, lightness retention, shadows, highlights, local compression and temporal stability.Use this style’s automatic valuesprovides a manual starting point. Switching modes keeps manual values; turning control off preserves the original residual algorithm. Five extrapolates one inference's residual, and protection reduces the corresponding changes; it cannot promise full gain five with no artifacts on every video. Presets, List/Node sessions, PNGs and video exports share the settings.Local validation and known limits.

* Rebuilt interface:Home, Cinema, Professional List, Nodes, Colour, Export and Settings; Simplified/Traditional Chinese, English and Japanese.
* Node editing and layered NR:executable connections, independent NR/colour parameters, separate List/Node configurations, sessions and presets.
* PC / Xbox streaming:Moonlight/Sunshine-compatible PC streaming and unofficial experimental Xbox support, alongside PS5, capture cards and screen capture.
* New export workflow:editable ordered queue, trimming, MP4/MKV, multiple audio/embedded subtitle tracks, cancellation/retry and completion sound.
* Enhancement and compatibility:SF310.9.16 performance/legacy models, NVIDIA original for RTX50 and AMD lmxxf, DLSS/XeSS/FSR options, capture improvements and a persistent OBS Game Capture switch with restart confirmation. Full details are in the Release.

Current version:2.1.5·Full bilingual update.

## New in 2.1.2

* SR:true dual RTX Video SR with separate second-pass controls, plus SR-then-downsample; ordinary 8K retained, new graphs check VRAM budget.
* GPU options:NVIDIA Low Latency Off / On / On + Boost; experimental RX 7000 RedDuke NR, Small/Original and per-layer scale; separate RX 9000 path retained.
* FG:sparse-noise-tolerant full-frame dedup, remove coarse generated-frame discard, smoothed anchors, optional VFG regulation, adaptive VSync capacity wait capped at 3 ms.
* Capture/audio:WGC high-refresh cadence, ready-immediate no-FG capture, first-copy 60→30, Dolby/DTS carriers on generic PCM pins.
* Controls:F7 screenshot / F8 recording in game mode too; Cinema volume dragging, endpoints, Enter/click-away confirmation and focus.

All changes since 2.1.1, measurements and migration·Build and corresponding source.

## New in 2.1.1

* Interface and SR defaults:software UI drawing by default, an optional GPU renderer with restart confirmation, and RTX Video SR high as the new SR model selection; saved model choices are retained.
* Record and rotate:record the processed picture with player audio; rotate playback90° in Cinema/Professional with matching preview and window layout.
* NR sizing:per-layer25–100% scale controls, saved presets/sessions and fixed/percentage video-export inference sizes with independent output resolution.
* Display and frame generation:background event-driven refresh/VRR/HDR queries, shared signal-panel refresh and HDR-cache recovery.
* Enhancement:correct AMD FSR-off state, native-HDR NR proxy/reconstruction and List-mode AA placement after NR.
* Interaction and lifecycle:popup first-open layout, real screenshot paths/formats, fullscreen/maximized restoration, playlist key ownership, capture preparation timestamps and NR/NVAPI teardown.

Full2.1.1 update·Build and corresponding source.

## New in 2.1.0

* AMD NR0.44:RX9000 Small/Original models via the per-layer performance switch(default on), saved in presets/sessions/export; explicit asset errors, no new RX6000/7000 support.
* Anti-aliasing:independent FXAA/SMAA/MLAA, List/Nodes, quality/strength controls, HDR and List export; experimental temporal SMAA defaults off.
* Beauty and original-face restoration:separate switches, up to six layers,468-point contours, eye/brow/lip exclusion, per-frame detection and smoothing; restoration mixes the pre-effect source back into faces.
* Capture modes:native enumeration fallback, driver ranges/steps/custom-size checks, searchable legacy list, exact rate/pixel-format matching, explicit substitution rejection, saved/resumed capture settings.
* Network and AVerMedia audio:shared buffering/reconnect, slow-server buffering status, HLS/interlaced damage handling, throttled subtitle scanning; vendor multichannel audio, non-PCM confirmation, complete-payload decode and bounded recovery.
* Other fixes:game-mode handoff/hotkeys/scaling/static resize, fullscreen transport/cursor, disabled-node order and export protocol consistency, home/sponsor page, corrected Bilibili profile and complete new translations.

Complete2.0.9→2.1.0 update, instructions and validation limits. The exact user-tested packages are promoted without rebuilding/repacking; internal2.1.0-test labels/manifests remain, PE2.1.0.0.

## Install and upgrade

DownloadVeyra-2.1.5-NVIDIA-win64-portable.ziporVeyra-2.1.5-AMD-win64-portable.zipfor Veyra's active GPU. Extract with Windows or 7-Zip into a new writable folder and runveyra_qml_ui.exe. You need one GPU package to run the application; source assets are only for rebuilding. Windows 11 x64 and DirectX 12 are required; Qt and approved runtimes are included, while GPU/capture drivers are installed separately. Backend hardware requirements vary; most local tests used an RTX 5070.

Start with effects off, check picture/sound, then enable effects individually. High resolution, layered NR and frame generation increase GPU/VRAM requirements.

The 1.4.4 UI guide is obsolete.Version 2.0 uses separate settings. Retain the old version for rollback; do not overwrite the new package with oldveyra.ini, an entireruntime_localfolder or mixed DLLs.

Upgrade 2.1.1→2.1.2:prefer extracting into a new folder; copy onlyruntime_local/user-data-2.0.0and customruntime_local/lutsafter closing Veyra. Use Settings→About for custom paths. Same-flavour in-place overlay is possible after exit but leaves stale components.Steps.

Historical 2.1.0→2.1.1 migration:close Veyra and back up user data first. Overlay the matching GPU package contents into the existing executable directory to retain its data folder. For a new installation directory on the same PC, open Settings→About→User data in the old version, then close it and copy itsuser-data-2.0.0folder into the new package’sruntime_localdirectory. Copy only the data folder to keep the new runtime files; custom data-directory launches use the location shown in the app.

## Using 2.0

### Sources and pages

Home offers files, capture card, PS5, PC, Xbox and screen capture. Files/images can also be dropped into the window. Move to the bottom edge to reveal navigation between Home, Cinema, Professional, Colour, Export and Settings.

* Cinema prioritises the picture with a floating source/transport/audio/fullscreen bar, optionally hidden in settings.
* Professional List has Picture, Frame generation, Colour, Sound and Display tabs. The order strip locates effects; bottom panels report source/output, GPU stage time and load.
* Click a file's picture to pause/resume; left/right arrows seek five seconds. Double-click or use the fullscreen button. The fullscreen top-edge bar switches Cinema/Professional;Homeopens quick controls in fullscreen List mode,Ctrl+Llocks controls. Shortcuts are configurable.
* Use Screenshot and the preset menu to save pictures and personal settings. No imposed built-in quality presets.

### List mode

The NR version selector offers RTX20–50 · SF310.9.16, RTX50 · NVIDIA original and RX 7000 / 9000 · AMD NR (experimental; routed to RedDuke/lmxxf by GPU) in both List and Node mode. SF defaults to performance modelB; disable Use performance model for legacyA. The control is disabled for NVIDIA original; AMD0.44 selects Small when enabled(default) and Original when disabled. Model selection is saved per layer. Lecram/oldSF-v2 settings migrate to SF. Unsupported versions remain visible but gray; switching supported versions updates the entire NR chain. AMD NR requires driver HIP 7. Video export uses at most internal 1080p inference and composites to the original output size; this is not native 4K NR and image exports retain the native model pixel budget. Version2.1.1 processes AMD native-HDR NR through an SDR-linear proxy and reconstructs the result over the HDR base (2.1.1 details). Seecurrent runtime identities.

Select List at the top of Professional. Enable SR, NR or RTX Video HDR as needed. Up to four NR layers have independent internal resolution, strength and parameters. The master switch disables all layers and restores their previous enabled states.

List mode's global NR protection region excludes every NR layer inside it while retaining non-NR effects, useful for HUDs/subtitles. Colour controls include basic adjustments, curves, mixer, wheels, LUTs and colour presets.

Choose a supported FG backend/multiplier and check cadence, display sync, low-queue mode and output cap. Original/enhanced comparison temporarily pauses FG; leaving it resumes FG. Submitted FPS is not physical display FPS or end-to-end latency.

### Node mode — build a processing chain

Select Nodes at the top of Professional. This is an executable chain editor:

1. Keep a valid connected path from input to output. Right-click blank canvas or choose Add node.
2. Drag an output port to an input port, or click the two ports in order. Drop a node on a wire to insert; drag it away or release withAltheld to disconnect.
3. Edit parameters inside nodes. NR/colour nodes have independent settings and supported positions before/after SR. Right-click to delete, duplicate or reset. A duplicate is an independentdisconnected copyuntil connected.
4. Middle-drag to pan, wheel to zoom.Fit/auto-layout organise the graph. “Draft not running” means invalid/disconnected edits, not that every visible node executes.
5. Optical flow is shared after input; SR is a single instance. RTX Video HDR stays before final FG; select one DLSS/XeSS/FSR backend. This is not an arbitrary branching/mixing graph.
6. List and Node settings, presets and sessions are separate. Returning to List restores its settings and retains the node graph. Switching rebuilds processing and may briefly pause the picture.

2.0.8 Node mode does not support offline export or List mode's global NR protection region.Switch to List and verify its effects before exporting; graphs are not silently converted.

### Capture and streaming

Source

Setup

Capture card

Select device, resolution, rate, then a supported pixel format and audio input. Close competing apps. Match PQ/HLG/709 and Limited/Full to the signal. Magewell Pro Capture has a dedicated low-latency option.

PS5

Enable Remote Play, discover/enter IP, use PSN Account ID and the console's eight-digit pairing code; reconnect saved hosts.

PC

Install/configure Sunshine yourself; discover/add the host, PIN-pair, select app/desktop and connect. Sunshine is not bundled.

Xbox

Follow device-code sign-in and select a console with remote features enabled. Unofficial/experimental; account, service and console restrictions apply.

Screen

Select a window/display; avoid recursively capturing Veyra itself.

ForScreen Capture → Game mode, choose a borderless game window or monitor.Homeopens adjustments, Home/Esc closes them,Ctrl+Alt+Homeexits passthrough. ForCapture card → PS5 controller control, pair the console first; third-party streaming software can relay this PC's enhanced picture and forward remote input. Enable background controller forwarding and audio monitoring as needed. See the2.0.8 update for setup and hardware limits. Hotkeys are now customizable in Settings → Shortcuts; defaults stay Home/Ctrl+Alt+Home. Windowed game pictures follow the original visible bounds; use borderless fullscreen to fill the display.

Pausing capture/streaming freezes the preview while keeping the session, not the host game. Physical hardware, networks, HDR and controllers need individual validation.

### Export

UseList mode, confirm effects, then open Export. Add/reorder files, edit individual jobs, trim, select MP4/MKV and encoding quality, and keep all or selected audio/subtitle tracks.

Keep all skips unsupported tracks with a notice; explicitly choosing an incompatible track is an error. Pause/cancel/retry and completion sound are available. Defaults are VBR 8 Mbps and closing playback on export to free GPU resources, both adjustable. Live FG does not imply every backend supports offline FG; follow accepted export settings.

### OBS and settings

For OBS Game Capture, enableSettings → General & appearance → OBS Game Capture compatibility. Saved immediately: Yes restarts now; No applies next launch. Finish exports before restarting. Software UI rendering simplifies some shadows/blur; video enhancement stays on GPU. Game Capture targetsvideo; use Windows 10 (1903+) Window Capture for the whole UI.

Settings → General & appearance → Resume last source at startupis opt-in. It restores the movie position or saved capture device, format, rate and audio selection. Startup page is configurable. Use the playback-speed button in Cinema or Professional for 1× / 1.5× / 2× / 3×; this does not speed up live capture/streams or offline exports.

Monitoring compatibilitydefaults to Auto: when RTSS (MSI Afterburner OSD) is running at launch, the interface uses software rendering and its OSD appears on the video only. If RTSS starts later, restart Veyra when prompted. Using RTSS with OBS Game Capture requires RTSS’s “Use Microsoft Detours API hooking” option for Veyra, or use OBS Window Capture.

2.0.8 settings:select a compute GPU, optionally enable RTX50 DLSS performance mode or variable refresh, and check update status. Startup checks show a temporary banner only for a newer release. Douyin Live Companion detection uses a software interface at launch and temporarily caps requested realtime GPU priority at High while it is running, restoring the requested value afterwards.

Settings include language/scale, shortcuts, monitoring GPU, audio devices and component info. Report GPU/driver, media, effects, time andlogs/veyra-qml.log; include a crash.dmpif available. Review private data before sharing.

## Limitations

RTSS compatibility was verified locally with RTSS 7.3.7 on an RTX 5070; GamePP and other overlay/hardware combinations remain unverified. Real-console Xbox long runs and console/VRR capture still need field retesting. RTX 30/40 community NR/FG, FSR 4 ML hardware, some NR TDR/VRAM-growth reports and cross-device streaming retain unresolved/unverified cases. See the Release. Community runtimes are not vendor certification or a complete official DLSS 5 integration.

## Architecture

flowchart TD
 UI[Qt Quick / QML pages] --> Bridge[Shared Bridge / settings / sessions / presets]
 Sources[Files / capture / PS5 / PC / Xbox / screen] --> Source[FrameSource: frames, timestamps, colour]
 Bridge --> Graph[Shared EnhanceGraph: valid chain]
 Source --> Graph
 Graph --> Effects[Multiple NR / single SR / colour / Video HDR]
 Effects --> Live[Live preview: optional final FG]
 Live --> Present[Native D3D12 video window]
 Effects --> Export[List offline export / screenshots]
 Export --> Sink[Encoding and muxing / image files]
 Bridge --> Queue[Export queue: per-job settings snapshot]
 Queue --> Export

 
Loading

QML renders UI; native D3D12 renders video. List/Nodes share the engine, disconnected drafts do not execute, and export does not record the preview window.

## Source and build

Developer entry:current documentation,build and validation,UI code responsibilities. Historical task notes are indexed separately.

Original code: GPL-3.0. The combined Chiaki streaming application is also subject to AGPL-3.0 and its OpenSSL exception (licenses/remoteplay).Third-party notices,2.1.2 build/source. Source Git excludes proprietary runtimes/models. Release manifests audit publisher files, not hash-lock user DLL replacements.

## Support

   
 

   
 

Patreon 主页查看作者动态；☕ 咖啡按钮直达 US$5 赞助页面。Visit the creator page for updates, or open the US$5 coffee support page.

     
 

Left: optional donation, no feature restrictions. Right: community group 10; QR validbefore 2026-11-18as shown. Check repository updates after expiry.