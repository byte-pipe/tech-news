---
title: I built a VS Code extension to replace paid AI coding agents by exploiting free chatbots 😈 - DEV Community
url: https://dev.to/necoz/i-built-a-vs-code-extension-to-replace-paid-ai-coding-agents-by-exploiting-free-chatbots-366d
date: 2026-12-04
site: devto
model: llama3.2:1b
summarized_at: 2026-12-08T07:23:53.989773
---

# I built a VS Code extension to replace paid AI coding agents by exploiting free chatbots 😈 - DEV Community

**ReptClip: A VS Code Extension for AI Chatbots**

ReptClip is a VS Code extension that enables users to create and manage AI chatbots by generating context and instructions, and then executing the output. This tool allows users to bypass API costs and manually paste the outputs back and forth, creating a more convenient workflow.

**Key Features:**

* **Context Generation:** ReptClip adds context to the initial prompt by copying it to the clipboard, allowing the chatbot to generate structured output.
* **Execution:** The chatbot generates the required structured output in a single code block, which is copied to the clipboard for execution.
* **Safeguards:** The tool includes safeguards to prevent accidental modifications to tracked files, and only touches tracked files.
* **Additional Features:**

* **Edit Blocks:** Supports Edit Blocks for editing, moving, renaming, deleting, and creating files.
* **Read Blocks:** Supports Read Blocks for reading files (fully or partially) and performing searches.
* **Undo and Redo:** Implement Undo and Redo functionality for Edit Blocks.
* **Search Validation:** Validates search operations before applying changes and applies edits atomically.
* **Customizable Defaults:** Allows users to customize defaults for new projects and toggleable context sections.

**How it Works:**

1. Users type a prompt and click the Context button in VS Code to copy the initial context to the clipboard.
2. The chatbot generates the required structured output in a single code block, which is copied to the clipboard.
3. The chatbot is instructed to execute the code block, and the results are copied to the clipboard.
4. The user can paste the results back into the chatbot and continue the conversation.

**Implementation Details:**

* ReptClip uses Git and a `.gitignore` file to track files and prevent modifications.
* The tool validates search operations before applying changes and applies edits atomically.
* The implementation details are documented in the README file.

Overall, ReptClip provides a more convenient workflow for creating and managing AI chatbots, while maintaining the safety and control of the user.