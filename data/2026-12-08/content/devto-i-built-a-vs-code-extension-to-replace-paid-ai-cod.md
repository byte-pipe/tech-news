---
title: I built a VS Code extension to replace paid AI coding agents by exploiting free chatbots 😈 - DEV Community
url: https://dev.to/necoz/i-built-a-vs-code-extension-to-replace-paid-ai-coding-agents-by-exploiting-free-chatbots-366d
site_name: devto
content_file: devto-i-built-a-vs-code-extension-to-replace-paid-ai-cod
fetched_at: '2026-12-08T07:07:19.735348'
original_url: https://dev.to/necoz/i-built-a-vs-code-extension-to-replace-paid-ai-coding-agents-by-exploiting-free-chatbots-366d
author: EffessDev
date: '2026-12-04'
description: 'Here''s a simplified look at what happens behind the scenes when an AI agent works: You type a... Tagged with ai, opensource, productivity, agents.'
tags: '#ai, #opensource, #productivity, #agents'
---

Clipboard-driven agent loop avoids API costs

Here's a simplified look at what happens behind the scenes when an AI agent works:

1. You type a prompt and hit Send.
2. The harness adds additional context such as project details, tools, and instructions to your prompt.
3. The LLM processes everything and generates structured output.
4. The harness executes that output, collects the results, and sends them back to the LLM.
5. The cycle repeats until the task is complete.

Traditionally, getting this kind of workflow meant paying for API access or a subscription to an AI agent platform.

But here's the interesting part: any free AI chatbot you could find online can generate structured output, too. What if we built a tool that generates the context and instructions that chatbot needs, and then executes the structured output it returns?

We'd have something fairly close to an AI agent, except that we have to manually paste the outputs back and forth. That's not as inconvenient as it sounds, if you use your clipboard as the transport medium.

So I decided to try it out. The result is a VS Code extension calledReptClip.

### How it works

Once installed, ReptClip adds a tab to the bottom panel in VS Code.

1. Click theContextbutton to copy the initial context to your clipboard. Paste it into your chatbot, enter your prompt, and hit Send.
2. The chatbot generates the required structured output in a single code block.
3. Copy that code block and clickExecute.

There are two main types of output:

1. Edit Block(header:block-type: edit): This can edit, move, rename, delete, and create files.
2. Read Block(header:block-type: read): This can read files (either fully or partially) and perform searches.

ClickingExecutecopies the results to your clipboard, so you can paste them back into the chatbot and continue the conversation.

The chatbot is also instructed to guide you through this process when necessary, so it can tell you when to copy a code block and click Execute.

### How we made it safe to trust

Since this tool can modify files in your workspace, we wanted to make sure there were some safeguards in place.

The main design decision is:

ReptClip only touches tracked files.Anything covered by.gitignorecannot be seen or modified by the chatbot through ReptClip.

Edit Blocks also support Undo and Redo.

There are many other checks, too. For example, ReptClip validates search operations before applying changes, applies edits atomically, and aborts if a file changes unexpectedly before the final write.

You can find the implementation details in theREADME.

### Other features

A few other things we have implemented:

* Toggleable context sections and rough token estimates.
* Per-project saved UI state and customizable defaults for new projects.
* Adaptive UI (works in sidebar, panel, under the explorer, etc.).
* Live autocomplete dropdowns and green/yellow syntax highlighting.
* Zero runtime dependencies (no Git, a.gitfolder,grep, whatever).

There's more, but those are the main things worth mentioning.

### Acknowledgements

A special thanks to@mansiofor his significant contributions to ReptClip. He helped identify and address numerous edge cases and contributed several features that wouldn't have been possible without his contributions!

### Trying it out

You can findReptClipby searching for it in VS Code (or any VS Code-compatible editor) and clicking Install.

I'm particularly curious about what people think of this approach. Would you trust a workflow like this with your codebase? Are there any obvious problems or missing safeguards? Or is manually copying and pasting between the chatbot and the extension too inconvenient to be practical?

Personally, I've been genuinely surprised by how well this works. I even stopped using GitHub Copilot even though it has a free tier, because it felt slower than using a faster Chatbot with ReptClip. In fact, now I build even ReptClip entirely with ReptClip!

I'd love to hear what you think, especially if you spot something we haven't considered!

### Links

* ReptClip on GitHub
* ReptClip on the VS Code Marketplace
* ReptClip on the Open VSX Registry

Thanks for reading! 😊

Submit

Preview

Dismiss

 View full discussion (133 comments)
 

Some comments may only be visible to logged-in visitors.Sign into view all comments.