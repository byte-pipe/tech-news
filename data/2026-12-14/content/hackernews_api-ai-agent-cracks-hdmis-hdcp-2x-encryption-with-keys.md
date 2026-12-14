---
title: AI agent cracks HDMI's HDCP 2.x encryption with keys from 303 monitors | MLQ.ai
url: https://mlq.ai/news/ai-agent-cracks-hdcp-2x-hdmi-encryption-using-private-keys-from-303-monitor-models/
site_name: hackernews_api
content_file: hackernews_api-ai-agent-cracks-hdmis-hdcp-2x-encryption-with-keys
fetched_at: '2026-12-14T15:27:15.003438'
original_url: https://mlq.ai/news/ai-agent-cracks-hdcp-2x-hdmi-encryption-using-private-keys-from-303-monitor-models/
author: xnx
date: '2026-12-13'
published_date: '2026-12-12T12:49:00.494665-05:00'
description: Security researcher Xusheng Li of Vector 35 used an AI agent to scan 814 public monitor firmware images across 303 models, extracting 12 HDCP 2.x private keys …
tags:
- hackernews
- trending
---

Back to News

TECH

AI AGENTS

BINARY NINJA

CYBERSECURITY

DRM

HDCP

HDMI

# AI agent cracks HDMI's HDCP 2.x encryption with keys from 303 monitors

Dec 12, 2026

·

12:49 PM

·

By 
MLQ.ai Newsroom
 · Edited by 
Peter Foy

·

2 min read

Key points

* Vector 35 researcher Xusheng Li used an AI agent to analyze 814 monitor firmware files covering 303 models from Samsung, LG, Asus, Gigabyte, and others, recovering 12 HDCP 2.x private keys.
* The AI agent rooted a used OnePlus 7 Pro in about 5.5 hours to recover the shared 16-byte LC128 secret (later also found in 627 firmware files) and spent over 24 hours writing an HDCP 2.x receiver onto an AMD/Xilinx ZCU104 FPGA board.
* All 12 keys passed verification and decrypted protected 4K HDMI streams including Netflix in Safari, leaving licensing body DCP with a dilemma because revoking the keys could break 4K playback on up to 303 retail monitor models.

A security researcher used an AI agent to crack HDCP 2.x HDMI video copy protection by pulling 12 private keys from public monitor firmware covering up to 303 models from Samsung, LG, Asus, and other major brands, according to research published on the Binary Ninja blog[1][2].

Xusheng Li of Vector 35 initially used ChatGPT to check whether desktop monitors phone home about on-screen content like smart TVs, before stumbling onto an exposed HDCP receiver key[2]. His AI agent went on to scan 814 public firmware images across 303 monitor models, uncovering 12 private keys and later spotting the shared 16-byte LC128 global secret inside 627 firmware files[1][2].

## AI-built FPGA decryptor passes 4K Netflix check

Before finding LC128 in monitor firmware, Li's AI agent rooted a used OnePlus 7 Pro in roughly 5.5 hours using a known bug to brute-force the 16-byte secret one byte at a time[2]. The agent then spent more than 24 hours writing an HDCP 2.x receiver from scratch onto an AMD/Xilinx ZCU104 FPGA development board[2].

All 12 extracted keys passed authentication, allowing the board to decrypt protected HDMI video, including Blender's Sintel in Chrome and 4K Netflix streams in Safari[2]. Live handshake tests with a MacBook confirmed that retail units of the Samsung U32J590 and Pixio PX278 Wave actively use the exposed firmware keys; Pixio confirmed the issue and pulled its firmware downloads[2].

## Revocation dilemma for up to 303 monitor models

Li reported the leak to affected display makers and to Digital Content Protection (DCP), which licenses HDCP and can assess up to $1 million in damages against licensees that leak keys[2]. While DCP can blocklist compromised receiver IDs, its published HDCP 2.x revocation list currently contains zero entries because revoking shared keys could cut off legitimate owners of up to 303 monitor models from legal 4K playback[2]. Li withheld the raw keys from publication[1][2].

MLQ Audited Model · AMD

AMD fundamental model (Q3 2026)

11 yrs quarterly segments, KPIs & forecast · 115 SEC filings linked per cell

Open model →

MLQ Audited Model · NFLX

Netflix fundamental model (Q3 2026)

11 yrs quarterly segments, KPIs & forecast · 89 SEC filings linked per cell

Open model →

## Companies mentioned

Advanced Micro Devices

AMD

Netflix

NFLX

Samsung Electronics

Private

Pull 
AMD
 SEC statements, segments & 13F data programmatically

Try AMD in MLQ API & MCP →

## Further sources

[1]

Binary Ninja Blog (Xusheng Li): Breaking HDCP 2.x -- Part 1: Keys in the Firmwa…

↗

[2]

Tom's Hardware: AI agent cracks HDMI video encryption with private keys pulled …

↗

This article was produced by MLQ.ai's AI newsroom and checked against primary sources such as company filings, official releases and court documents. Reports from a single outlet are attributed. Editor:Peter Foy.How we work· Spotted an error?Tell us.

## More like this

GE drops its first 777X engine seal fix after it fails durability tests

GE
·
Dec 14

Dropbear SSH timing flaw lets attackers extract ECDSA private keys

Dec 14

IndiGo cancels over 230 flights as Azure outage hits Indian banks

MSFT
·
Dec 14

Microsoft says it has stopped the trigger of its global Azure outage

MSFT
·
Dec 13

Origin Energy's 1Bill unit takes systems offline after a cyber breach

Dec 13

MLQ Newsletter

At the intersection of AI, tech, and markets.

The stories that matter, in one email. Free, unsubscribe anytime.

Subscribe

You're subscribed!