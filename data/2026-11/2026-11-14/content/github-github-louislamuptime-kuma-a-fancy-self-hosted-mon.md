---
title: 'GitHub - louislam/uptime-kuma: A fancy self-hosted monitoring tool · GitHub'
url: https://github.com/louislam/uptime-kuma
site_name: github
content_file: github-github-louislamuptime-kuma-a-fancy-self-hosted-mon
fetched_at: '2026-11-14T06:00:13.820718'
original_url: https://github.com/louislam/uptime-kuma
author: louislam
description: A fancy self-hosted monitoring tool. Contribute to louislam/uptime-kuma development by creating an account on GitHub.
---

master
Branches
Tags
Go to file
Code
Open more actions menu

## Latest commit

 

## History

7,486 Commits
7,486 Commits

## Folders and files

Name
Name
Last commit message
Last commit date
.github
.github
 
 
db
db
 
 
docker
docker
 
 
extra
extra
 
 
public
public
 
 
server
server
 
 
src
src
 
 
test
test
 
 
.dockerignore
.dockerignore
 
 
.editorconfig
.editorconfig
 
 
.eslintrc.js
.eslintrc.js
 
 
.gitignore
.gitignore
 
 
.npmrc
.npmrc
 
 
.prettierignore
.prettierignore
 
 
.prettierrc.js
.prettierrc.js
 
 
.stylelintrc
.stylelintrc
 
 
.ws-context
.ws-context
 
 
AGENTS.md
AGENTS.md
 
 
CLAUDE.md
CLAUDE.md
 
 
CODE_OF_CONDUCT.md
CODE_OF_CONDUCT.md
 
 
CONTRIBUTING.md
CONTRIBUTING.md
 
 
LICENSE
LICENSE
 
 
README.md
README.md
 
 
SECURITY.md
SECURITY.md
 
 
compose.yaml
compose.yaml
 
 
ecosystem.config.js
ecosystem.config.js
 
 
index.html
index.html
 
 
package-lock.json
package-lock.json
 
 
package.json
package.json
 
 
playwright.config.js
playwright.config.js
 
 
tsconfig.json
tsconfig.json
 
 
vite.config.mjs
vite.config.mjs
 
 
View all files

## Repository files navigation

# Uptime Kuma

Uptime Kuma is an easy-to-use self-hosted monitoring tool.

 
 
 
 

## 🥔 Live Demo

Try it!

Demo Server (Location: Frankfurt - Germany):https://demo.kuma.pet/start-demo

It is a temporary live demo, all data will be deleted after 10 minutes. Sponsored byUptime Kuma Sponsors.

Warning

Be careful - the top result in Google, uptimekuma.co, is not our official website, we don't control the website. I recommend following the installation guide in this GitHub repo.

## ⭐ Features

* Monitoring uptime for HTTP(s) / TCP / HTTP(s) Keyword / HTTP(s) Json Query / Websocket / Ping / DNS Record / Push / Steam Game Server / Docker Containers
* Fancy, Reactive, Fast UI/UX
* Notifications via Telegram, Discord, Gotify, Slack, Pushover, Email (SMTP), and90+ notification services, click here for the full list
* 20-second intervals
* Multi Languages
* Multiple status pages
* Map status pages to specific domains
* Ping chart
* Certificate info
* Proxy support
* 2FA support

## 🔧 How to Install

### 🐳 Docker Compose

mkdir uptime-kuma

cd
 uptime-kuma
curl -o compose.yaml https://raw.githubusercontent.com/louislam/uptime-kuma/master/compose.yaml
docker compose up -d

Uptime Kuma is now running on all network interfaces (e.g.http://localhost:3001orhttp://your-ip:3001).

Warning

File Systems likeNFS(Network File System) areNOTsupported. Please map to a local directory or volume.

### 🐳 Docker Command

docker run -d --restart=always -p 3001:3001 -v uptime-kuma:/app/data --name uptime-kuma louislam/uptime-kuma:2

Uptime Kuma is now running on all network interfaces (e.g.http://localhost:3001orhttp://your-ip:3001).

If you want to limit exposure to localhost only:

docker run ... -p 127.0.0.1:3001:3001 ...

### 💪🏻 Non-Docker

Requirements:

* Platform✅ Major Linux distros such as Debian, Ubuntu, Fedora and ArchLinux etc.✅ Windows 10 (x64), Windows Server 2012 R2 (x64) or higher❌ FreeBSD / OpenBSD / NetBSD❌ Replit / Heroku
* ✅ Major Linux distros such as Debian, Ubuntu, Fedora and ArchLinux etc.
* ✅ Windows 10 (x64), Windows Server 2012 R2 (x64) or higher
* ❌ FreeBSD / OpenBSD / NetBSD
* ❌ Replit / Heroku
* Node.js>= 20.4
* Git
* pm2- For running Uptime Kuma in the background

git clone https://github.com/louislam/uptime-kuma.git

cd
 uptime-kuma
npm run setup

#
 Option 1. Try it

node server/server.js

#
 (Recommended) Option 2. Run in the background using PM2

#
 Install PM2 if you don't have it:

npm install pm2 -g 
&&
 pm2 install pm2-logrotate

#
 Start Server

pm2 start server/server.js --name uptime-kuma

Uptime Kuma is now running on all network interfaces (e.g.http://localhost:3001orhttp://your-ip:3001).

More useful PM2 Commands

#
 If you want to see the current console output

pm2 monit

#
 If you want to add it to startup

pm2 startup 
&&
 pm2 save

### Advanced Installation

If you need more options or need to browse via a reverse proxy, please read:

https://github.com/louislam/uptime-kuma/wiki/%F0%9F%94%A7-How-to-Install

## 🆙 How to Update

Please read:

https://github.com/louislam/uptime-kuma/wiki/%F0%9F%86%99-How-to-Update

## 🆕 What's Next?

I will assign requests/issues to the next milestone.

https://github.com/louislam/uptime-kuma/milestones

## ❤️ Sponsors

Thank you so much for supporting this project!

### Special Sponsors

Atlas Cloud (https://www.atlascloud.ai) is sponsoring this project USD 400 per month for using their AI models.

### Open Collective and GitHub Sponsors

(The list will be cached by GitHub, it may take up 24 hours to be updated)

## 🖼 More Screenshots

Light Mode:

Status Page:

Settings Page:

Telegram Notification Sample:

## Motivation

* I was looking for a self-hosted monitoring tool like "Uptime Robot", but it is hard to find a suitable one. One of the closest ones is statping. Unfortunately, it is not stable and no longer maintained.
* Wanted to build a fancy UI.
* Learn Vue 3 and vite.js.
* Show the power of Bootstrap 5.
* Try to use WebSocket with SPA instead of a REST API.
* Deploy my first Docker image to Docker Hub.

If you love this project, please consider giving it a ⭐.

## 🗣️ Discussion / Ask for Help

⚠️For any general or technical questions, please don't send me an email, as I am unable to provide support in that manner. I will not respond if you ask questions there.

I recommend using Google, GitHub Issues, or Uptime Kuma's subreddit for finding answers to your question. If you cannot find the information you need, feel free to ask:

* GitHub Issues
* Subreddit (r/UptimeKuma)

My Reddit account:u/louislamlamYou can mention me if you ask a question on the subreddit.

## Contributions

### Create Pull Requests

Pull requests are awesome.
To keep reviews fast and effective, please make sure you’veread our pull request guidelines.

### Test Pull Requests

There are a lot of pull requests right now, but I don't have time to test them all.

If you want to help, you can check this:https://github.com/louislam/uptime-kuma/wiki/Test-Pull-Requests

### Test Beta Version

Check out the latest beta release here:https://github.com/louislam/uptime-kuma/releases

### Bug Reports / Feature Requests

If you want to report a bug or request a new feature, feel free to open anew issue.

### Translations

If you want to translate Uptime Kuma into your language, please visitWeblate Readme.

### Spelling & Grammar

Feel free to correct the grammar in the documentation or code.
My mother language is not English and my grammar is not that great.