---
title: "Google Will Make AI Agents Use Its Workspace MCP Servers. The Gmail One Can't Send Email | Tech Stackups"
url: https://techstackups.com/articles/google-workspace-ai-agents-mcp/
date: 2026-11-26
site: hnrss
model: llama3.2:1b
summarized_at: 2026-11-28T02:38:33.732365
---

# Google Will Make AI Agents Use Its Workspace MCP Servers. The Gmail One Can't Send Email | Tech Stackups

## Key Points

* Google has introduced a new clause in its API terms that requires any tool using its Workspace MCP servers (MCP stands for Managed Cloud Provider) to be an AI Agent or AI Harness.
* The new rule affects tools that need to interact with Gmail, Drive, Calendar, and other Workspace services through the MCP servers.
* The MCP servers have the following capabilities:
+ Search and read threads in Gmail
+ Create and list drafts in Gmail
+ Read threads in Drive
+ Create files and folders in Drive
+ Read and download files in Drive
+ Create and edit drafts in Drive (with partner access)
+ Create files and folders in Drive (with partner access)
+ Copy and upload a new revision in Drive
+ Move, rename, and share files and folders in Drive

## What the MCP Servers Can Do Compared to REST APIs

* Gmail: search and read threads, create and list drafts, read threads, send, reply, forward, edit drafts, filters, settings, attachment download, push notifications, draft with attachments
* Drive: search, read and download files, create files and folders, copy, upload a new revision, move, rename, share, trash, comment

## What the MCP Servers Can't Do

* Gmail: send, reply, forward, and change a draft
* Drive: move, rename, and share files and folders (without partner access)

## What the MCP Servers Are Affected By

* REST APIs have been held to Standard-tier quotas from February 1, 2027
* Any tool that uses the MCP servers must comply with the new rule, which is set to be in effect from February 1, 2027

## What the MCP Servers Are Not Affected By

* Apps that don't involve AI are not affected by the change
* Nightly backup jobs, CRM syncs, and deterministic scripts on their own OAuth clients are not affected by the change