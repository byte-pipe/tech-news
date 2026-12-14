---
title: Littlewick: the pixel town that lives behind my windows - DEV Community
url: https://dev.to/cloudwerx/littlewick-the-pixel-town-that-lives-behind-my-windows-1gpp
date: 2026-12-11
site: devto
model: gemma3:12b
summarized_at: 2026-12-14T15:28:55.357212
---

# Littlewick: the pixel town that lives behind my windows - DEV Community

## Summary of "Littlewick: the pixel town that lives behind my windows - DEV Community"

This article details the creation of "Littlewick," a simulated pixel town running behind the author's desktop, built as part of their custom operating system, CLOUDWERX OS. The author explains the technical details and design philosophy behind this unique project.

**Key Highlights:**

*   **Unique Desktop Experience:** Littlewick is a simulated town with 35 residents, each with names, homes, jobs, relationships, and occasional conflicts, displayed as a live, dynamic wallpaper.
*   **Separation of Concerns:** The simulation (town logic) is entirely separate from the visual rendering (pixel art and shader effects). This allows the same town simulation to be used in various contexts like thumbnails, previews, and screensavers.
*   **Technical Details:**
    *   **Simulation:** Approximately 8,000 lines of JavaScript and QML code manage the town's simulation.
    *   **Art Generation:** Pixel art sprites are generated using a 5,200-line Python script, creating a 1024x1584 atlas PNG. No manual pixel art creation was involved.
    *   **Save File Size:** The entire town state, including residents, relationships, and events, is saved in a 27 KB JSON file.
    *   **Shader:** A GLSL shader processes the simulation data and renders the pixel art.
*   **Procedural Generation:** The town's layout is procedurally generated from a seed number, ensuring that each seed creates a unique town layout. A simple Mulberry32 random number generator is used.
*   **Villager Behavior:**
    *   Each villager has traits that influence their interactions and mood.
    *   Jobs and schedules dictate villager activities, such as the baker's hours or the lamplighter's duties.
    *   Daily events include aging, marriage proposals, births, and funerals.
*   **Deterministic Simulation:** The simulation is rule-based and deterministic, meaning that the same seed will always produce the same town state. This allows for saving and reloading the town's progress.
*   **Simple Rules:** The entire "brain" of the simulation is composed of hand-written rules and a seeded random number generator, making it relatively easy to understand and modify.
*   **Villager Actions:** Each villager has an "act" (e.g., standing at a spot, wandering an area) and a "reason" for that action, influencing their interactions with others.