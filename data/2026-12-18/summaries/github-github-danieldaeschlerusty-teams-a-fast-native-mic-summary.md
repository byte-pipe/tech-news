---
title: GitHub - danieldaeschle/rusty-teams: A fast, native Microsoft Teams chat client. · GitHub
url: https://github.com/danieldaeschle/rusty-teams
date: 
site: github
model: gemma3:12b
summarized_at: 2026-12-18T11:39:40.532019
---

# GitHub - danieldaeschle/rusty-teams: A fast, native Microsoft Teams chat client. · GitHub

# Rusty Teams: A Native Microsoft Teams Client

This document details Rusty Teams, a native Microsoft Teams client written in Rust, designed for Windows, Linux, and macOS. It leverages Microsoft's web APIs and offers a range of features while being unofficial and unsupported by Microsoft.

## Key Features and Installation

*   **Overview:** Rusty Teams provides a native Teams experience, utilizing the same web APIs as the Teams web app.
*   **Installation:**
    *   **Linux & macOS:** Installation via a shell script (`curl -fsSL https://rusty-teams.app/install.sh | sh`).
    *   **macOS (Homebrew):** `brew tap danieldaeschle/rusty-teams` followed by `brew install --cask danieldaeschle/rusty-teams/rusty-teams`.
    *   **Windows:** Download and run the installer from the [Releases](https://github.com/danieldaeschle/rusty-teams/releases) page.
*   **Features:**
    *   **Chats & Channels:** Pin order, chat folders, hidden teams, channel tabs, read receipts, typing indicators, offline search, and a Ctrl+K switcher.
    *   **Messages & Composer:** Rich text editing, Markdown shortcuts, emoji picker, scheduled sending, and Teams keyboard shortcuts.
    *   **Calls & Meetings:** (Unstable) 1:1 and group calls, screen sharing, live captions, and organizer controls.
    *   **Calendar:** Outlook calendar integration with optional Google Calendar merging.
    *   **Agents (MCP):** Local MCP server for AI-powered reply suggestions (Claude Code, Codex CLI, Copilot CLI, VS Code, Cursor).
    *   **App:** Automatic updates (Windows), guest org support, and a single instance tray icon.

## Platforms and Sign-in

*   **Supported Platforms:** Windows, Linux, macOS.
*   **Sign-in:** Uses an embedded WebView2 (Windows), a headless browser (Linux & macOS), and relies on the browser's Teams session for authentication.  A separate browser profile is used to avoid impacting the user's primary browser.
*   **Linux Details:** Offers installation to `~/.local/share/rusty-teams/teams` and supports various tray icon implementations.
*   **Google Calendar Integration:** Connects via OAuth, allowing users to manage their calendars.

## How it Works

Rusty Teams operates by signing in through a hidden Teams web page and borrowing its tokens for API calls. It does not store passwords directly, enhancing security. The application architecture involves:

*   **Rusty Teams (Rust):** The main application window, managing the user interface and core functionality.
*   **Hidden Browser Page:** A Teams web page running in a separate profile, responsible for authentication and token management.
*   **Microsoft Graph & Chat Service:**  The backend services accessed using the obtained tokens.



## Repository Structure

The GitHub repository contains the following:

*   **Source Code:** Located in the `crates` directory.
*   **Documentation:** Found in the `docs` directory.
*   **Packaging Scripts:** In the `packaging` directory.
*   **Configuration Files:** Including `Cargo.lock`, `Cargo.toml`, `flake.lock`, and `flake.nix`.
*   **Miscellaneous Files:** Such as `README.md`, `LICENSE`, `ROADMAP.md`, and `SECURITY.md`.