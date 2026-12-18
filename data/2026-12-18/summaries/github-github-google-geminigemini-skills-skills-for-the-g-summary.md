---
title: GitHub - google-gemini/gemini-skills: Skills for the Gemini API, SDK and model/agent interactions · GitHub
url: https://github.com/google-gemini/gemini-skills
date: 
site: github
model: gemma3:12b
summarized_at: 2026-12-18T11:40:45.432120
---

# GitHub - google-gemini/gemini-skills: Skills for the Gemini API, SDK and model/agent interactions · GitHub

# Gemini API Skills Repository Summary

This document summarizes the 'google-gemini/gemini-skills' GitHub repository, which provides a library of skills for interacting with the Gemini API, SDK, and model/agent interactions.

## Key Highlights

*   **Purpose:** The repository addresses a knowledge gap for Large Language Models (LLMs) by providing skills—lightweight context additions—to improve their performance in building apps powered by the Gemini API.
*   **Performance Improvement:**  Adding these skills significantly improves agent performance, achieving 87% accuracy with Gemini 3 Flash and 96% with Gemini 3.1 Pro in generating correct API code.
*   **Skill Migration:** The `vertex-ai-api-dev` skill has been moved to `skills/cloud/gemini-api`.

## Available Skills

The repository contains a variety of skills, including:

*   **gemini-api-dev:**  Covers a broad range of Gemini API functionalities, including text generation, chat, streaming, function calling, image/music generation, transcription, and SDK support.
*   **gemini-api-cli:** Enables Gemini API interaction from the command line, supporting text/media generation, file analysis, transcription, and more.
*   **gemini-embeddings-rag:** Facilitates Retrieval Augmented Generation (RAG) using Gemini embeddings and File Search.
*   **gemini-live-api-dev:**  Focuses on building real-time audio/video streaming applications using Gemini Live APIs.
*   **gemini-omni-flash-api:** A specialized skill for generative AI video creation using Gemini Omni 1.2 Flash.
*   **genie-4-live-world:** Enables the creation of interactive 3D/video world generation and simulation apps with Genie 4.

## Installation Methods

The skills can be installed using various tools and platforms:

*   **Vercel skills CLI:** `npx skills add google-gemini/gemini-skills --list` (browse) or `npx skills add google-gemini/gemini-skills --skill <skill_name>` (install).
*   **Context7 skills CLI:** `npx ctx7 skills install /google-gemini/gemini-skills` (browse) or `npx ctx7 skills install /google-gemini/gemini-skills <skill_name>` (install).
*   **Antigravity:** Through the Antigravity plugin directory or CLI: `agy plugin install https://github.com/google-gemini/gemini-skills`.
*   **Claude Code:** `/plugin marketplace add google-gemini/gemini-skills` and `/plugin install gemini-skills@gemini-skills`.
*   **Cursor:** `/add-plugin google-gemini/gemini-skills`.
*   **OpenAI Codex:** `codex plugin marketplace add https://github.com/google-gemini/gemini-skills` and `codex plugin add gemini-skills@gemini-skills`.

## Important Notes

*   This project is not an officially supported Google product.
*   It is not eligible for the Google Open Source Software Vulnerability Rewards Program.
*   Further information and setup instructions can be found in the project's documentation.