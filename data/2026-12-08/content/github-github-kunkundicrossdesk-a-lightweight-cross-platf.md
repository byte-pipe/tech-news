---
title: 'GitHub - kunkundi/crossdesk: A lightweight, cross-platform remote desktop software with support for Web Client access | 一款支持 Web 客户端访问的轻量级跨平台远程桌面软件。 · GitHub'
url: https://github.com/kunkundi/crossdesk
site_name: github
content_file: github-github-kunkundicrossdesk-a-lightweight-cross-platf
fetched_at: '2026-12-08T07:07:05.406205'
original_url: https://github.com/kunkundi/crossdesk
author: kunkundi
description: A lightweight, cross-platform remote desktop software with support for Web Client access | 一款支持 Web 客户端访问的轻量级跨平台远程桌面软件。 - kunkundi/crossdesk
---

dev
Branches
Tags
Go to file
Code
Open more actions menu

## Latest commit

 

## History

2,100 Commits
2,100 Commits

## Folders and files

Name
Name
Last commit message
Last commit date
.github
.github
 
 
apps
apps
 
 
deps
deps
 
 
docker/
linux-build
docker/
linux-build
 
 
docs
docs
 
 
libs
libs
 
 
localization
localization
 
 
scripts
scripts
 
 
.dockerignore
.dockerignore
 
 
.gitattributes
.gitattributes
 
 
.gitignore
.gitignore
 
 
.gitmodules
.gitmodules
 
 
LICENSE
LICENSE
 
 
PRIVACY.md
PRIVACY.md
 
 
README.md
README.md
 
 
README_EN.md
README_EN.md
 
 
README_JA.md
README_JA.md
 
 
README_RU.md
README_RU.md
 
 
README_ZH.md
README_ZH.md
 
 
xmake.lua
xmake.lua
 
 
View all files

## Repository files navigation

A lightweight, cross-platform remote desktop for computers, browsers, mobile devices, and terminals, with DeskHub for viewing and controlling multiple desktops.

Website·Download·Build guide·Open Web Client·中文·Русский·日本語

## Special Sponsors

HuaLongAI 华龙算力

A stable, efficient API relay for Codex, zero-injection Kiro, and Claude models. HuaLongAI sources 100% of its models directly from official providers, with no substitutions. It offers high availability and reports an average SLA above 99.2%. Token-level billing lets you verify each charge. Enterprise contracts and invoices are available.

ZhenAPI.AI 真API

A transparent, reliable enterprise-grade LLM API relay supporting the full lineup of Claude, Codex, GPT, Gemini, DeepSeek, and more. 100% official full-power sources with zero substitutions; transparent pay-as-you-go billing with non-expiring credits, free signup trial credit, enterprise contracts, and invoices.

## Overview

CrossDesk connects your computers from desktop, browser, mobile, and terminal clients, with a desktop wall for viewing and controlling multiple devices together. It is built onMiniRTCand supports self-hosting.

Features·Download and platforms·Build guide·Quick start·Terminal CLI·Agent / MCP·Direct IP·Trusted devices·Preview·User guide·Self-hosting·Documentation and feedback·Sponsor

## Features

* Cross-platform access:control Windows, macOS, and Linux desktops from computers, browsers, or native iOS / Android clients. HarmonyOS PC and mobile clients are in development.
* Direct IP over LAN:connect to a desktop from Android, iOS, HarmonyOS, or another desktop using an IP address, port, and six-character password without a cloud signaling service. You can change the port, remember passwords, and view recent devices separately by mode.
* Terminal controller:view and control remote desktops by device ID, with ANSI / Kitty / Sixel rendering, zoom and pan, persistent local command mode, a Pi extension, and a build independent of the desktop GUI.
* DeskHub:live multi-device previews, groups, enlarged control, group input, and batch file distribution.
* Video and audio:The default desktop setting prefers H.265 when both peers support it and falls back to H.264. You can also select H.264 or AV1. Compatible Windows and CUDA-enabled Linux x86-64 systems can encode and decode AV1 in hardware. Supported Macs can decode it in hardware. Native mobile clients with hardware HEVC decoding can receive H.265. Web controllers can receive H.265 or AV1 when the browser supports the host’s selected codec, with H.264 as the fallback. Session controls include remote audio, quality, capture rates up to 144 FPS on supported hosts, and remote display resolution.
* Everyday controls:monitor switching, keyboard and mouse input, shortcuts, and text clipboard. A dual-pane file browser supports directory navigation, bidirectional file and folder transfers, drag and drop, and transfer management.
* Agent / MCP:authorize an Agent through a local MCP service to observe and operate remote computers, with live monitoring, manual takeover, multiple sessions, clipboard, and file tools. Install the package for your local platform.
* Trusted devices:optionally restrict desktop access to trusted device identities in addition to the connection password. Copy and paste pairing information to approve devices before they connect.
* Deployment:direct P2P connections, TURN relay, SRTP media encryption, self-hosting, Windows access before sign-in, and Linux headless operation.

## Download and platform support

Get a package matching your OS and CPU architecture from thewebsiteorGitHub Releases, or open theWeb Clientdirectly.

Platform

Support and installation

Windows

Control + host
. Windows 10+, x64 and x86. Installer and portable packages for both architectures. 
Build instructions
.

macOS

Control + host
. macOS 14.0+; x64 / arm64 
.pkg
 for Intel / Apple Silicon

Linux

Control + host
. Ubuntu 20.04+, glibc 2.31 baseline; amd64 / arm64 
.deb

iOS / iPadOS

Control only
. Install from the 
App Store
; check the listing for its OS requirements. Current source targets iOS 16.0+ and can also be built and signed locally

Android

Control only
. Android 8.0+, arm64; install the signed APK or build from source

HarmonyOS PC (development)

Control + host
. API 26, arm64; build and sign a HAP with DevEco; physical-device validation is ongoing

HarmonyOS phones / tablets (development)

Control only
. API 20+, arm64; build and sign a HAP with DevEco; physical-device validation is ongoing

Web

Control only
. A WebRTC-capable browser; no client installation on the controlling device

Terminal CLI (development)

Control only
. Distribution targets: macOS / Linux (x64, arm64) and Windows (x64). 
Install from npm
 or build from source; see the 
CLI guide
 (Chinese) for system requirements and compatibility

MCP (development)

Control only
. Operate and watch a remote computer in Codex or DSH. DSH needs one plugin package; Codex also needs Node.js 22+. See 
installation and usage
 (Chinese)

Choose the package for your operating system and processor. Some development features may not be available in released packages; check the release notes for your download.

* Linux:usecrossdesk-linux-…debfor an existing desktop, orcrossdesk-virtual-desktop-xfce-…debfor a server needing a separate Xfce desktop. Choose one. Seeinstallation detailsandheadless operation.
* macOS:grant Screen Recording and Accessibility when prompted on first launch. These enable desktop capture and remote keyboard/mouse input. Seepermissions.
* iOS:install from theApp Store. Unsigned GitHub artifacts still require signing; see theiOS build guide. HarmonyOS requires a signed DevEco build; see theHarmonyOS guide(Chinese).

## Build guide

The desktop client uses Xmake. Install Git, Xmake 3.1.1 or newer, and the toolchain and dependencies for your platform, then clone the source and submodules:

git clone --recurse-submodules https://github.com/kunkundi/crossdesk.git

cd
 crossdesk

* Desktop:follow theWindows,macOS, orLinuxsteps to configure, build, and run. See thefull build guidefor packaging, signing, and CI configuration.
* Mobile and HarmonyOS:iOS / iPadOS,Android,HarmonyOS phones / tablets, andHarmonyOS PC(Chinese).
* Terminal and integrations:CLI build and usageandMCP build and integration(Chinese).

## Quick start

### Connect by device ID

1. Prepare the host.Install and run CrossDesk on the computer to control, select ID mode, and wait for the server-connected status, then find its ID and password underLocal Desktop.
2. Connect.On another computer, enter the host's 9-digit ID and clickConnect. Native mobile clients and theWeb Clientcan also connect.
3. Verify the password.Enter the host's current connection password and wait for the desktop to appear. On desktop, selectRemember passwordto reconnect later fromRecent Connections.

For self-hosting, connect both ends to the same service and update the server before upgrading clients. See theuser guidefor connection steps and theFAQfor connection, video, and input problems.

### Connect directly over LAN

On a phone or tablet, paste the address shown by the host intoDevice ID, IP or hostnameon the home screen and enter the host’sDirect IP password. For a desktop controller, follow these steps.

1. Switch modes.Open the desktop client on both computers. Click the top-left mode button to selectDirect IP mode. If the button is hidden, selectID and direct IPunderSettings → General → Networkand save.
2. Enter the address.On the controller, enter the host's displayedIP:port, for example192.168.1.20:52888or[2001:db8::20]:52888, and clickConnect. Omitting the port uses52888; use the actual port shown on the host.
3. Enter the password.Use the host'ssix-character ASCII letter/digit passwordshown in Direct IP mode. You can selectRemember password. Switching modes also switches the recent device list.

The controller and host must be mutually reachable over a LAN or VPN. Internet access may be available or absent; direct sessions do not depend on a cloud signaling service. The main window lets you select the local IP, edit its port, and change the password.Listen on all IP interfacesis enabled by default for IPv4, IPv6, VPN, and other local interfaces on a shared port; change it underSettings → General → Network. ChoosingID connections onlystops listeners, disconnects direct IP sessions, and hides the mode button. See thedirect IP guide.

### Allow only trusted devices (optional)

The desktop trusted-device restriction isoff by defaultand applies to both ID and direct IP connections. When enabled, the controller must pass the existing password verification and prove possession of a pairing private key recognized by the host. Knowing the ID and password alone does not satisfy this restriction.

1. Copy pairing information on the controller.OpenSettings → General → Privacy → Manage trusted devices. UnderThis device’s pairing info, clickCopy pairing info.
2. Add the controller on the host.Open the same management dialog, paste the information intoAdd a trusted device, and clickAdd. It is saved immediately, with no second confirmation or prior remote connection required.
3. Enable the restriction on the host.Return to settings, selectOnly allow trusted devices, and save. Connect by ID or IP and verify the password as usual.

Pairing information contains only the public key, device name, and ID, with no private key or password. Exchange it through a trusted channel. After adding a device, useView fingerprintto compare it with the controller. You can also add the local device; the same public key is not added twice. Trust is one-way: to control each other, add the other device on both computers.

Adding or removing a device takes effect immediately. With the restriction enabled,Remove trustdisconnects that device’s sessions, and an empty list rejects all controllers. The dialog also lets you add connected controllers that have completed identity verification.

Compatibility:Use a recent desktop, iOS, Android, or HarmonyOS mobile client with pairing support. On a phone or tablet, copy the pairing information underSettings → This device’s pairing infoand add it on the host computer. Older clients, the current terminal CLI and MCP cannot connect to a host with this restriction enabled.

Before reinstalling, clearing application data, or moving to another computer, seeidentity backup and migration(Chinese). An ID and password alone cannot restore a bound desktop identity; a changed identity must be paired again.

## Preview

### Desktop client

Local credentials, remote connections, and recent devices share the main window. The top-left controls switch connection modes and open DeskHub.

### Direct IP mode

Select the local IP, edit its port and password, and connect using the other desktop's address. Recent LAN devices have their own list below.

### DeskHub

ChooseAdd → Add by device IDorAdd → Add by IPto build a wall of devices. For a LAN host, enter its address and direct IP password. View devices by group, click a preview to enlarge it, and take control when needed. Batch actions include connecting, muting, and sending files.

Group control sends input to all connected devices; closing DeskHub disconnects all remote connections. See theDeskHub user guidefor exact scopes and controls.

### Dual-pane file transfers

Open file transfer from the session toolbar to browse local and remote directories side by side. Send selected files or folders, or drag them between panes; the task list shows progress and lets you cancel unfinished transfers. Remote directory browsing requires a compatible host.

## Session controls and settings

Remote sessions support monitor switching, video quality and frame-rate controls, audio, text clipboard synchronization, and bidirectional file transfers. The toolbar also provides network statistics and privacy screen controls. Desktop settings configure direct IP availability, trusted-device restrictions, codecs, relay, self-hosting, video pausing when minimized, and the DeskHub video budget.

For Windows, macOS, and Linux X11 hosts,Video settings → Resolutionselects a mode supported by the current remote display without reconnecting. Desktop and native mobile controllers remember confirmed choices and reapply them on reconnection when still supported. When the last controller disconnects, the host restores the display mode used before the first change in that connection period. Linux requires X11 capture and RandR; Wayland / XWayland resolution changes are not currently supported.

* Session controls: toolbar, text clipboard, received files, and privacy screens.
* Client settings and updates: general options, DeskHub video settings, and version checks.
* DeskHub guide(Chinese): organize devices, use group control, distribute files, and reduce bandwidth use.

## Terminal client CLI

crossdesk-cliconnects to a host by its 9-digit device ID and starts in read-only, silent mode. Standard terminals use ANSI character rendering; terminals supporting the Kitty or Sixel graphics protocol can display pixel graphics. The CLI supports monitor selection, quality settings, detail zoom, panning, and optional keyboard/mouse control. It builds independently of the desktop GUI. The host still needs CrossDesk and a capturable graphical session, and the signaling service must support temporarycliidentities.

### Display preview

ANSI character rendering

Kitty pixel graphics

Colored characters show the desktop in standard terminals; use 
+/-
 or the wheel to zoom at the mouse position.

Pixel graphics display the desktop in terminals supporting the Kitty graphics protocol, such as Ghostty.

ANSI displays characters; Kitty displays pixels. Appearance depends on terminal support, font, and window size.

### Install from npm and connect

InstallNode.js 22 or laterand npm, then get@chunkdash/crossdesk-cli. npm selects the native executable for your OS and CPU architecture; Xmake and a C++ toolchain are not required.

npm install -g @chunkdash/crossdesk-cli@latest
crossdesk-cli doctor --json
crossdesk-cli 123456789

Replace123456789with the host's 9-digit device ID and enter its password at the hidden prompt. Connections start in read-only, silent mode;doctorchecks the local environment without connecting. To update, runnpm install -g @chunkdash/crossdesk-cli@latestagain.

You can also usenpxwithout a global installation. The first run downloads the matching platform package:

npx @chunkdash/crossdesk-cli@latest doctor --json
npx @chunkdash/crossdesk-cli@latest 123456789

Install the main@chunkdash/crossdesk-clipackage with npm optional dependencies enabled; do not add--omit=optional. Installing a platform package alone does not register thecrossdesk-clicommand. See thenpm distribution guide(Chinese) for platform requirements, migration from older packages, and troubleshooting.

### Everyday controls

Connections start read-only and silent. Presscin read-only mode to enable keyboard and mouse input,+/-or the wheel to zoom, andfto restore the full desktop.To quit while controlling the host, pressCtrl+], thenq; ordinary keys otherwise go to the remote computer.

#
 Character graphics in a standard terminal

crossdesk-cli 123456789 --renderer ansi

#
 Pixel graphics in a terminal supporting the Kitty graphics protocol

crossdesk-cli 123456789 --renderer kitty

The CLI connects by device ID. Direct IP, audio playback, file transfer, clipboard synchronization, and hosts with trusted-device restrictions are not currently supported. The host needs CrossDesk and an available desktop session. Self-hosted servers must support CLI connections.

Complete CLI guide·Options, Pi extension, and source builds·Installation troubleshooting(Chinese)

## Agents and MCP

CrossDesk MCPlets you request remote tasks in a Codex or DeepSeek Harness chat and watch the remote screen on the right. Run CrossDesk on the remote computer, follow the installation guide for your local app below, then choose and authorize the device in the panel.

Host

Installation and configuration

Remote video

Codex desktop

Codex setup
 (Chinese): register the MCP server; no extra plugin

The Agent opens the built-in browser on the right

DeepSeek Harness desktop (DSH)

DSH setup
 (Chinese): install one platform plugin package; MCP registration is automatic

The plugin opens the current chat's browser sidebar automatically

1. Download the platform package for your local computer, then follow the guide for your app above.
2. Ask the Agent to open CrossDesk. Choose a device and enter its password in the local monitoring panel, then grant view-only or control access. Saving a password and allowing future automatic connections are separate choices.
3. The Agent uses screenshots, keyboard and mouse actions, and structured desktop tools. You can watch live, pause the Agent, take over manually, or disconnect.

The service supports up to 8 concurrent device sessions, multi-display observation, remote text clipboard, file browsing and transfers, audio, system locking, and unlocking with a password entered locally. Window and accessibility actions depend on the remote platform and permissions; some tools require an updated host. Browser, terminal, and MCP Apps panels have different host requirements. See theMCP guide(Chinese) for configuration and compatibility.

## Mobile and HarmonyOS

On iOS, Android and HarmonyOS phones and tablets, open the floating session menu to useNative touchwith a compatible host. Pinching then zooms inside a remote app that supports the gesture.Game modeprovides a configurable stick and action buttons. Seemobile input modes and host requirements.

### iOS / iPadOS

Install the native controller from theApp Store. It supports touch and a virtual mouse, multiple monitors, remote audio, file transfers, and text clipboard. TapClipboardin the floating menu to send local text, up to 128 KiB per transfer. Video settings can change supported remote display resolutions and remember confirmed choices. iPhone and iPad cannot currently act as remote hosts; in-app update checks point to the App Store.

User guide·Build and signing

### Android

The native controller supports touch, external keyboards and mice, monitor switching, file transfers, text clipboard, and video settings. Switching apps uses Picture in Picture when available, with a background notification as a fallback. Use the floating menu to toggle the computer’s privacy screen. Android phones and tablets cannot currently act as hosts.

User guide·Build from source(Chinese)

### HarmonyOS (development)

The PC client acts as both controller and host, sharing the desktop UI and DeskHub. Phones and tablets use a native ArkUI controller with touch, external input devices, monitors, text clipboard, and file transfers. PC screen capture and input control require system authorization. Physical-device and long-session validation are ongoing.

Usage and limits·Build and signing·PC guide·Mobile features(platform guides in Chinese)

## Unattended and headless access

* Windows:CrossDesk Service supports lock screens, sign-in, and secure desktops. EnablingAuto Startin an installed Release build uses the same device ID and password before and after sign-in. After sign-in, the client starts in the system tray, and the existing remote connection continues. Portable and Debug builds do not offer this switch. Without a monitor, the host attempts to prepare a virtual display and restore a previously recorded resolution. See theWindows unattended guidefor capabilities, limits, and commands.
* OnmacOS, CrossDesk can automatically create a virtual display on a signed-in Mac with no monitor attached. This feature is built into CrossDesk and uses code adapted fromSnug 2.8.0.
* Linux:reuse an existing desktop or create an independent Xvfb / Xfce session. SeeLinux headless operation.

## Self-hosting

Host your own signaling and TURN services, then enable them underSettings → General → Self-Hosted Config. Both the controller and host must use the same service.

Deployment guide·Client setup·Server source·Web client deployment

## Documentation and feedback

* Documentation index(Chinese): find help by task.
* User guide: installation, connections, session controls, settings, and unattended access.
* FAQ: connection failures, blank video, permissions, and received files.
* Connections and trusted devices(Chinese): connection modes, pairing, and identity migration.
* Client updates(Chinese): check, install, and recover from update failures.
* Build from source: dependencies, compilation, packaging, and signing.
* Architecture and integration(Chinese): GUI and connection architecture, CLI / MCP interfaces, and platform support.
* Versions and releases(Chinese): component version synchronization, release numbering, and update manifests.

OpenFeedback & suggestionsfrom the desktop main menu to export diagnostic logs andreport an issue. Include both operating systems, client versions, connection mode, error message, and reproduction steps. Review logs and screenshots for private information before sharing. Seefeedback and diagnostic logs.

## Sponsors and support

### Backers

### Become a sponsor

If CrossDesk is useful to you, consider sponsoring its continued development, cross-platform testing, and maintenance through one of the platforms below. Thank you for your support!

## Acknowledgements and license

Thanks toHelloGitHub,Ruanyf Weekly, and theLinuxDocommunity for featuring CrossDesk and contributing feedback.

Copyright (c) 2026 JUNKUN DI.

CrossDesk is licensed underGPL-3.0-only. See thePrivacy Policy.

### Code signing policy

CrossDesk uses SignPath.io to sign official Windows releases built from this repository.

Free code signing provided bySignPath.io, certificate bySignPath Foundation.

* Committers and reviewers:kunkundi
* Approvers:kunkundi