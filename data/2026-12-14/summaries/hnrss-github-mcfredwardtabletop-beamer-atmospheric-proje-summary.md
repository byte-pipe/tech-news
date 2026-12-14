---
title: GitHub - McFredward/TableTop-Beamer: Atmospheric projection mapping for tabletop board games. · GitHub
url: https://github.com/McFredward/TableTop-Beamer
date: 2026-12-12
site: hnrss
model: gemma3:12b
summarized_at: 2026-12-14T15:40:51.854564
---

# GitHub - McFredward/TableTop-Beamer: Atmospheric projection mapping for tabletop board games. · GitHub

## TableTop Beamer: Atmospheric Projection Mapping for Tabletop Board Games - Summary

This GitHub repository hosts TableTop Beamer, a project that transforms a ceiling-mounted short-throw projector into an interactive atmosphere layer for tabletop board games. Here's a breakdown of its features and functionality:

**What it is:**

*   **Interactive Atmosphere:** TableTop Beamer allows users to project animations (alarms, lights, intruders, etc.) onto a board game, triggered from a phone or tablet.
*   **Dual Browser Interface:**
    *   **Control Dashboard:**  For triggering effects, managing animations, and adjusting settings.
    *   **Output View:** A fullscreen display on a Raspberry Pi connected to the projector, showing the warped animations.
*   **Server Synchronization:** Changes made on one controller are instantly reflected on all connected devices.

**Key Features:**

*   **Automatic Projection Calibration:** Uses a board camera to align the projection to the board, saving profiles for different boards.
*   **Pre-Built Boards:** Includes pre-configured boards and animation libraries for Nemesis, Nemesis: Lockdown, and Frostpunk.
*   **In-Browser Projection Mapping:** Allows users to drag, rotate, and scale a mesh-warp grid to perfectly align the projection.
*   **Mobile-First Control UI:** Designed for easy, one-handed operation during gameplay.
*   **Animation Editor:**  Features coded effects, GIF/MP4/audio uploads, and drag-and-drop reordering.
*   **Rich Coded Effects:** Resolution-independent effects like snow, city workers, heat, scanners, and alarms.
*   **Live Editing:** Allows real-time tweaking of animation settings while the game is in progress.
*   **Playback Modes:** Offers various playback options for animations (loop, play-once, freeze, boomerang).
*   **Room Grouping:** Enables grouping of rooms for simultaneous effect triggering.
*   **Sound & Ambience:** Includes per-animation sounds, dynamic ambience, and configurable Nemesis announcements.
*   **Movable Projection Objects:** Allows dragging objects like the Lockdown Elevator on the dashboard or tracking them with the board camera.
*   **Self-Contained Board Packages:** Enables exporting and importing entire board setups.
*   **Raspberry Pi Management:** Provides tools for launching and managing the Raspberry Pi.

**Board Camera & AI Xeno Player:**

*   **Board Camera:**  A USB camera on the Raspberry Pi is used for calibration and object detection. It can recognize miniatures, tokens, and track readings.
*   **AI Xeno Player (Optional):** An optional AI module simulates the Xeno Player variant from Nemesis, requiring a connected board camera. It projects card choices and highlights Intruder moves directly onto the board.



**Note:** This is a hobby project, and while it offers impressive features, it's not a polished product and may contain bugs. Contributions and pull requests are welcome.