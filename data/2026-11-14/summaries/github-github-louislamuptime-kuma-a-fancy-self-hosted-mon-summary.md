---
title: GitHub - louislam/uptime-kuma: A fancy self-hosted monitoring tool · GitHub
url: https://github.com/louislam/uptime-kuma
date: 
site: github
model: llama3.2:1b
summarized_at: 2026-11-14T06:12:51.034713
---

# GitHub - louislam/uptime-kuma: A fancy self-hosted monitoring tool · GitHub

* **Overview**: Uptime Kuma is a self-hosted monitoring tool that provides real-time monitoring and alerts for various services, including HTTP, TCP, WebSocket, and DNS records.
* **Key Features**: 
  - Monitoring of uptime for HTTP(s) / TCP / HTTP(s) Keyword / HTTP(s) Json Query / Websocket / Ping / DNS Record / Push / Steam Game Server / Docker Containers
  - Reactive and fast UI/UX
  - Notifications via Telegram, Discord, Gotify, Slack, Pushover, Email (SMTP), and 90+ notification services
  - 20-second intervals
  - Multi Languages
  - Multiple status pages
  - Map status pages to specific domains
  - Ping chart
  - Certificate info
  - Proxy support
  - 2FA support
* **How to Install**: 
  - Install Docker Compose and Docker
  - Create a new directory and run `docker compose up -d` command
  - Run `docker run -d --restart=always -p 3001:3001 -v uptime-kuma:/app/data --name uptime-kuma louislam/uptime-kuma:2` command to start Uptime Kuma in detached mode
  - If you want to limit exposure to localhost only, use `docker run ... -p 127.0.0.1:3001:3001 ...` command
* **Sponsors**: Uptime Kuma is sponsored by a third-party entity.