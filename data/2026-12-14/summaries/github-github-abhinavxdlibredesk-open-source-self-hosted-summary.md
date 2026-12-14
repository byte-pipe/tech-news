---
title: GitHub - abhinavxd/libredesk: Open-source, self-hosted customer support desk in a single binary. A lightweight alternative to Intercom, Zendesk, Chatw...
url: https://github.com/abhinavxd/libredesk
date: 
site: github
model: gemma3:12b
summarized_at: 2026-12-14T15:31:30.780932
---

# GitHub - abhinavxd/libredesk: Open-source, self-hosted customer support desk in a single binary. A lightweight alternative to Intercom, Zendesk, Chatw...

# LibreDesk: Open-Source Customer Support Desk

This document summarizes the GitHub repository for LibreDesk, an open-source, self-hosted customer support desk.

## Overview

LibreDesk is a lightweight alternative to popular customer support platforms like Intercom, Zendesk, and Chatwoot. It's distributed as a single binary and offers a range of features for managing customer interactions. You can find more information at libredesk.io and try a live demo.

## Key Features

LibreDesk provides a comprehensive suite of features for customer support, including:

*   **Inbox and Channels:**
    *   Shared inbox for email, live chat, and WhatsApp.
    *   Live chat widget for websites.
    *   WhatsApp integration via the Meta Cloud API.
    *   Inbox organization with teams, tags, custom statuses, attributes, snoozing, and search.
*   **Help Center and AI:**
    *   Searchable, multilingual knowledge base.
    *   AI assistant to answer live chat questions and escalate to agents.
    *   Agent copilot for drafting replies, summarizing conversations, and finding answers.
*   **Workflow and Reporting:**
    *   Automations for tagging, assigning, and routing conversations.
    *   Macros for sending saved replies and applying actions.
    *   Auto assignment based on agent capacity or custom criteria.
    *   SLA management with response target notifications.
    *   Customer satisfaction (CSAT) and analytics for tracking response times, resolution rates, and agent activity.
*   **Administration and Integrations:**
    *   Permissions and Single Sign-On (SSO) via Google, Microsoft, or OIDC.
    *   Activity logs for reviewing agent and admin actions.
    *   API and webhooks for connecting to other systems.

## Installation Methods

LibreDesk offers several installation options:

*   **Railway (1-click deploy):** The simplest method, provisioning the app, Postgres, and Redis.
*   **Docker:**
    *   Download `docker-compose.yml` and `config.sample.toml`.
    *   Copy `config.sample.toml` to `config.toml` and configure.
    *   Run `docker compose up -d`.
    *   Set the System user password with `docker exec -it libredesk_app ./libredesk --set-system-user-password`.
    *   Access the application at `http://localhost:9000` using the System user and the set password.
*   **Binary:**
    *   Download the latest release and extract the binary.
    *   Edit `config.toml`.
    *   Run `./libredesk --install` to set up the Postgres DB.
    *   Run `./libredesk --set-system-user-password` to set the System user password.
    *   Run `./libredesk` and access the application at `http://localhost:9000` using the System user and the set password.

## Development and Contribution

*   Review `CONTRIBUTING.md` before contributing.
*   Refer to the developer setup for local development.
*   See `ROADMAP.md` for planned features and project direction.
*   The backend is written in Go, and the frontend uses Vue.js 3 with Shadcn UI.

## Translation

Contributions to translate LibreDesk into other languages are welcome via Crowdin.