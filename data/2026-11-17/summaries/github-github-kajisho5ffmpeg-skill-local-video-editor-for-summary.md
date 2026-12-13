---
title: GitHub - kajisho5/ffmpeg-skill: Local video editor for coding agents: 42 FFmpeg tools with a machine-readable contract and an MCP server, for Claude C...
url: https://github.com/kajisho5/ffmpeg-skill
date: 
site: github
model: llama3.2:1b
summarized_at: 2026-11-17T02:42:02.173589
---

# GitHub - kajisho5/ffmpeg-skill: Local video editor for coding agents: 42 FFmpeg tools with a machine-readable contract and an MCP server, for Claude C...

# GitHub - kajisho5/ffmpeg-skill: Local video editor for coding agents

## Overview

The ffmpeg-skill is a local video editor for coding agents that uses 42 FFmpeg tools to perform various tasks.

## Main Features

* Uses 42 FFmpeg tools to perform tasks such as cutting, joining, silence removal, and more
* Includes tools for captions, karaoke, overlays, motion graphics, and more
* Includes tools for HDR, SDR, and LUTs, as well as audio clean-up and dynamics
* Includes MCP (Machine-readable Contract) that describes the workflow and tools
* Includes a machine-readable contract that describes the input schema and tool definitions
* Works offline on local footage

## Usage

To use ffmpeg-skill, you can run the following command:

npx ffmpeg-skill

This will open a text editor with the following options:

* caption.py: edit captions
* fit.py: fit images
* silence.py: remove silence
* loudness.py: adjust loudness
* Left half is the input, right half is what the command produced: this will display the output of the command with the input and output side by side

## Setup

To use ffmpeg-skill, you need to have ffmpeg and python3 installed on your system. You can install ffmpeg and python3 using npm:

npx npm install ffmpeg

This will also install the ffmpeg-skill tool and its dependencies.

## Example Use Cases

* Reframe: use fit.py to fit an image to a specific aspect ratio
* Silence: use silence.py to remove silence from an audio file
* Loudness: use loudness.py to adjust the loudness of an audio file

## License

The ffmpeg-skill is licensed under the MIT license.

## Contributing

Contributions are welcome. Please submit a pull request with your changes.