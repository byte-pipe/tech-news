---
title: 'GitHub - XiaoYouChR/Ghost-Downloader-3: The only downloader you need. 下载器的集大成者。 · GitHub'
url: https://github.com/XiaoYouChR/Ghost-Downloader-3
site_name: github
content_file: github-github-xiaoyouchrghost-downloader-3-the-only-downl
fetched_at: '2026-11-20T22:10:47.716049'
original_url: https://github.com/XiaoYouChR/Ghost-Downloader-3
author: XiaoYouChR
description: The only downloader you need. 下载器的集大成者。. Contribute to XiaoYouChR/Ghost-Downloader-3 development by creating an account on GitHub.
---

main
Branches
Tags
Go to file
Code
Open more actions menu

## Latest commit

 

## History

1,768 Commits
1,768 Commits

## Folders and files

Name
Name
Last commit message
Last commit date
.github
.github
 
 
app
app
 
 
browser_extension
browser_extension
 
 
dist/
packs
dist/
packs
 
 
docs/
adr
docs/
adr
 
 
features
features
 
 
scripts
scripts
 
 
tests
tests
 
 
tools
tools
 
 
.gitattributes
.gitattributes
 
 
.gitignore
.gitignore
 
 
.gitmodules
.gitmodules
 
 
.python-version
.python-version
 
 
AGENTS.md
AGENTS.md
 
 
CLAUDE.md
CLAUDE.md
 
 
CONTRIBUTING.md
CONTRIBUTING.md
 
 
GLOSSARY-MAP.md
GLOSSARY-MAP.md
 
 
GLOSSARY.md
GLOSSARY.md
 
 
GROK.md
GROK.md
 
 
Ghost-Downloader-3.py
Ghost-Downloader-3.py
 
 
LICENSE
LICENSE
 
 
README.md
README.md
 
 
README_zh.md
README_zh.md
 
 
crowdin.yml
crowdin.yml
 
 
pyproject.toml
pyproject.toml
 
 
uv.lock
uv.lock
 
 
versions.json
versions.json
 
 
View all files

## Repository files navigation

#### 简体中文| English

Note

Swiftproxy– Premium Global Residential Proxy Network
Swiftproxy provides 90M+ real residential IPs across 220+ locations worldwide, helping users access global content and manage location-specific network connections. With rotating and static residential proxies, flexible geo-targeting, and HTTP(S)/SOCKS5 support, Swiftproxy is ideal for cross-region downloads, network testing, and browser automation. Free testing available, with 10% off using codePROXY90.

## The only downloader you need

##### Documentation·Watch Video·Report Bug·Request Feature

## Features

* Fast where it matters.Every downloader is fast on a good connection. The real test is a bad one. Smart chunking without file merging. Auto-detects bandwidth. Real-browser TLS fingerprints, invisible to anti-bot checks.
* One app instead of five.Everything in one place, nothing watered down.HTTP,Magnet/BT,FTP,M3U8,MPEG-DASH,eD2k.YouTubeandBilibiliwith clip selection, any quality and subtitles, playlists and multi-part episodes.GitHubandHuggingFacewith mirror acceleration.
* See it. Sniff it. Download it.A download button follows the video, any quality you want. The extension popup lists every medium on the page. Click it there, or just download as you normally would, the desktop app takes over seamlessly. No copying links, and authentication state carries over.
* Native on every platform.It shows in the details. One app, four systems, native experience everywhere. On Android, it records live M3U8 streams and keeps downloading in the background.
* Always in controlEffortlessly.aria2-compatible RPC API for third-party tools. Change the URL, headers, or proxy mid-download. Progress is never lost.

## About The Project

Started as a passion project to help a Bilibili creator manage resources. Now it ships on four platforms, handles virtually every download protocol, and has a growing Feature Packs plugin ecosystem.

Platform

Required Version

Architectures

 
Windows

10+

x86_64
 / 
arm64

 
macOS

13.0+

x86_64
 / 
arm64

 
Linux

glibc 2.35+

x86_64
 / 
arm64

 
Android

9.0+

arm64-v8a

Warning

Qt6.6+no longer supports CPUs without theAVXinstruction set.

Tip

Arch Linux AUR support: Community-maintained packagesghost-downloader-binandghost-downloader-gitare now available (Maintainer:@zxp19821005)

## Screenshots

Ghost.Downloader.mp4

## Translation

We translate Ghost Downloader onCrowdin. Do not send pull requests that change translation files.

* Your language is not on Crowdin? Request it inDiscussions.
* The source text is Simplified Chinese.@i0ntempestreviews the English translation by hand. To see it, open theOther Languagespanel in the Crowdin editor.
* A new language goes into the app when 60% of the desktop text is translated. Text that is not translated shows in English.

## Command Line

InstallghdfromSettings -> Command Line Tool.

Command

Description

ghd probe <url>

Preview a URL without adding a task

ghd add <url>...

Add and start tasks

ghd tasks

List tasks

ghd task <taskId>

Show task details

ghd pause <taskId>...

Pause tasks

ghd start <taskId>...

Resume tasks

ghd remove <taskId>...

Remove tasks and delete unfinished files

ghd wait <taskId>...

Wait for tasks to finish

#
 see which files the torrent contains

ghd probe 
"
https://example.com/a.torrent
"

#
 download only files 0 and 3 into ./downloads

ghd add 
"
https://example.com/a.torrent
"
 --select 0,3 -o ./downloads

#
 wait until the download finishes

ghd 
wait
 tsk_0123

## Roadmap

* Make the plugin API public (Feature Packs system is operational, API stabilizing)
* Enhanced task editing, such as binding multiple Sessions to one task

VisitOpen issuesto see all requested features (and known issues).

## Sponsor

Logo

Description

Free code signing provided by 
SignPath.io
, with certificates by 
SignPath Foundation

Free code signing provided by 
i0ntempest.com

## Contributing

Contributions make the open source community an amazing place to learn, inspire, and create. Any contributions you make aregreatly appreciated.

If you have a suggestion, fork the repo and create a pull request. You can also simply open an issue with the "Enhancement" tag. Don't forget to give the project a star! Thanks again!

1. Fork the Project
2. Create your Feature Branch (git checkout -b feature/AmazingFeature)
3. Commit your Changes (git commit -m 'Add some AmazingFeature')
4. Push to the Branch (git push origin feature/AmazingFeature)
5. Open a Pull Request

Thanks to all contributors who have participated in this project!

## Translation Contributors

XiaoYouChR

323770 words

Daniel Neves

(Havokdan)

4443 words

i0ntempest

2155 words

ReM2812

1010 words

Kay Xue學昀楷

(s0990)

602 words

R. KETFI

(mediaket)

245 words

Ryuu

(ryuuDre)

179 words

Dima88888

115 words

## License

Distributed under the GPL v3.0 License. OpenLICENSEfor more details.

Copyright © 2023-2026 XiaoYouChR.

## Contact

Important

Welcome to join the Ghost Downloader user group:756042420

* E-mail-XiaoYouChR@qq.com

## References

* aioftpFtp client/server for asyncio
* cat-catchBrowser Resource Sniffing Extension
* desktop-notifierPython library for cross-platform desktop notifications
* FFmpegA complete, cross-platform solution to record, convert and stream audio and video
* KelpieThe eD2k download engine behind Ghost Downloader's eD2k support
* libtorrentAn efficient feature complete C++ bittorrent implementation
* loguruA library which aims to bring enjoyable logging in Python
* m3u8Python m3u8 parser
* mpegdashMPEG-DASH MPD parser
* N_m3u8DL-RECross-platform DASH/HLS/MSS download tool powering Ghost Downloader's M3U8 support
* NuitkaThe Python compiler
* PyQt-Fluent-WidgetsPowerful, extensible, and elegant Fluent Design-style widget library
* PySide6The official Python module
* QuickJS-NGA small and embeddable JavaScript engine
* uvloopUltra fast asyncio event loop
* winloopAn alternative to uvloop for Windows
* wreqAn ergonomic Python HTTP client with TLS fingerprint emulation
* yt-dlpA feature-rich command-line audio/video downloader

## Acknowledgments

* @zhiyiYois amazing and provided a lot of help for this project.
* @空糖_SuGardesigned the project banner (the current version is a 3D remake based on the original design).

## Star History