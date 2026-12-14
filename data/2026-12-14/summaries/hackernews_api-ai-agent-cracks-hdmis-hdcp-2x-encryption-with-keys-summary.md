---
title: "AI agent cracks HDMI's HDCP 2.x encryption with keys from 303 monitors | MLQ.ai"
url: https://mlq.ai/news/ai-agent-cracks-hdcp-2x-hdmi-encryption-using-private-keys-from-303-monitor-models/
date: 2026-12-13
site: hackernews_api
model: gemma3:12b
summarized_at: 2026-12-14T15:34:04.340421
---

# AI agent cracks HDMI's HDCP 2.x encryption with keys from 303 monitors | MLQ.ai

# AI Agent Cracks HDMI's HDCP 2.x Encryption

This article details how a researcher used an AI agent to compromise HDCP 2.x encryption, a copy protection system for HDMI video. Here's a summary of the key findings:

*   **Key Discovery:** Xusheng Li, a researcher from Vector 35, employed an AI agent to analyze firmware from 814 monitor files across 303 models (Samsung, LG, Asus, Gigabyte, etc.). This process recovered 12 HDCP 2.x private keys and a shared 16-byte LC128 secret found in 627 firmware files.
*   **AI-Powered Decryption:** The AI agent rooted a OnePlus 7 Pro to recover the LC128 secret and then wrote an HDCP 2.x receiver onto an AMD/Xilinx ZCU104 FPGA board, a process taking over 24 hours.
*   **Successful Decryption:** The extracted keys successfully decrypted protected 4K HDMI streams, including Netflix in Safari, confirming the keys' active use in monitors like the Samsung U32J590 and Pixio PX278 Wave. Pixio subsequently removed its firmware downloads.
*   **Dilemma for Licensing Body:** The Digital Content Protection (DCP) licensing body faces a challenge. Revoking the compromised keys could disrupt 4K playback for up to 303 monitor models, and the current revocation list contains zero entries.
*   **Researcher's Actions:** Li reported the vulnerability to affected manufacturers and DCP but withheld the raw keys to prevent widespread misuse.
*   **Methodology:** The researcher initially used ChatGPT to investigate potential data transmission from monitors before discovering the exposed HDCP receiver key.



**Companies Involved:**

*   Advanced Micro Devices (AMD)
*   Netflix (NFLX)
*   Samsung Electronics
*   Pixio