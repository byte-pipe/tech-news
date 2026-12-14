---
title: Support for M4 Class Macs with Vulkan 1.4; Significant M5 Progress; Release/Progress Update — Gravity Linux
url: https://gravitylinux.org/blog/m4-release/
date: 2026-12-14
site: hackernews_api
model: gemma3:12b
summarized_at: 2026-12-14T15:38:37.361576
---

# Support for M4 Class Macs with Vulkan 1.4; Significant M5 Progress; Release/Progress Update — Gravity Linux

# Gravity Linux Progress Update - December 2026

This document summarizes the significant progress made on Gravity Linux, focusing on M4, M5, and future Apple Silicon support.

## Key Achievements

*   **M4 Class Mac Support (Alpha Release):** A new Alpha release is available for M4 Macs and MacBook Neo, offering KDE, GNOME, and Sway desktop environments. Installation is via a simple `curl` command.
*   **Vulkan 1.4 & AAA Gaming:**  Significant improvements to the GPU driver now support Vulkan 1.4 and D3D12, enabling playable frame rates (e.g., 40-45fps for Elden Ring on an M4 Mac mini at 1080p).
*   **USB-C External Monitor Support:**  Added support for external monitors connected via USB-C.
*   **Audio Stack Overhaul:** A completely new audio stack, "beatdropd," has been implemented, promising exceptional audio quality.
*   **New GUI Installer:** A rewritten Swift-based installer with improved error handling and both GUI and TUI options.
*   **M5 RE Complete:** Reverse engineering for M5 devices is complete, with Alpha support for the 13in M5 MacBook Air expected soon after macOS 27.3 releases.

## M4 Alpha Release - Known Limitations

*   **Fingerprint Reader:** Not functional (work in progress).
*   **MacBook Neo Wi-Fi:** 6GHz band can be unreliable. Webcam has noise issues.
*   **Thunderbolt 4:** Some features (USB and PCIe tunneling) limited to base M4 models.
*   **HDR:** Currently unreliable, with a driver refactor underway.
*   **Power Consumption:** Slightly higher than macOS.
*   **Limited Hardware Testing:**  Support is based on extrapolation; only certain devices have been tested by the core team (16in M4 Max, 13in M4 Air, M4 Mac Mini, MacBook Neo).  Untested devices are behind a Developer Mode flag.

## Technical Details: AAA Gaming

*   **Translation Layers:**  Running Windows games on Gravity Linux requires translation using Wine (OS/ABI), DXVK and vkd3d-proton (Graphics API), FEX (CPU architecture), and P3S (Page size).
*   **Performance Optimization:**  Significant effort has been invested in profiling drivers and optimizing power/performance, including a rewritten GPU kernel driver that has doubled performance.

## Future Plans

*   **M5/M6 Support:**  Seeking hardware to enable full M5 support (estimated 1-2 weeks with access).  M6 reverse engineering is estimated to take 1-2 weeks.
*   **Beta Release:**  Focus on higher testing standards and long-term stability.
*   **Upstreaming:**  Continued effort to contribute code back to the Linux kernel.
*   **Funding:** Seeking $10,000 to expand hardware testing and accelerate development.
*   **Community:** Encouraging community involvement through Discord.