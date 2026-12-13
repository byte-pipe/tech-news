---
title: I turned my GitHub contribution graph into a Bloomberg-style trading terminal - DEV Community
url: https://dev.to/necoz/i-turned-my-github-contribution-graph-into-a-bloomberg-style-trading-terminal-31eh
date: 2026-11-22
site: devto
model: llama3.2:1b
summarized_at: 2026-11-26T06:11:28.706078
---

# I turned my GitHub contribution graph into a Bloomberg-style trading terminal - DEV Community

Zero-dependency SVG generates live stats

The article describes a GitHub Action that generates a live trading terminal based on the user's contribution calendar. The terminal is a heatmap that displays various statistics, such as daily candlesticks, volume, and analytics. The terminal is customizable by selecting which panels to show and adjusting the visualization settings.

The terminal is rendered as a standalone SVG file that can be embedded directly into the user's profile README.md file. The file is generated when the workflow is triggered, and it includes two separate SVG files: one for light and dark themes.

To use the terminal, the user needs to create a token with the `read:userscope` permission in their GitHub profile settings. This allows the workflow to access the user's contributions and render the terminal accordingly.

The article provides three steps to set up the workflow:

1. Create a new workflow in the GitHub repository.
2. Add a single file `terminal.yml` to the workflow that specifies the settings and commands to be executed.
3. Run the workflow to generate the terminal and commit the generated files to the repository.

The article also mentions the following features:

* A 20-period moving average line (SMA) is used to display the user's daily contributions.
* A ±2σ band around the same 20-period window is used to display the user's volatility.
* The header of the terminal also displays the Developer Index, a fictional 0 to 1000 score, with a sparkline and a pulsing line.

Overall, the article showcases a clever solution for displaying real-time contribution data in a visually appealing format.