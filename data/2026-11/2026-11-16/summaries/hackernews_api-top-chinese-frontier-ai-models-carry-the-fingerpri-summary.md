---
title: Top Chinese Frontier AI Models Carry the Fingerprint of Export-Controlled NVIDIA Blackwell GPUs · Unemployment Labs
url: https://unemploymentlabs.com/checkpoint-forensics
date: 2026-11-13
site: hackernews_api
model: llama3.2:1b
summarized_at: 2026-11-16T06:10:33.713984
---

# Top Chinese Frontier AI Models Carry the Fingerprint of Export-Controlled NVIDIA Blackwell GPUs · Unemployment Labs

# Top Chinese Frontier AI Models Carry the Fingerprint of Export-Controlled NVIDIA Blackwell GPUs

**Executive Summary**

A forensic analysis of publicly released AI models has identified that several Chinese AI companies, including DeepSeek, Moonshot AI, MiniMax, and Ant Group, have accessed NVIDIA's Blackwell GPUs despite export controls. The findings suggest that these companies are using Blackwell hardware to create their AI models, with several models released since April 2026 containing numerical patterns matching Blackwell hardware. This research provides technical evidence of access to advanced computing hardware, but does not establish the location or details of the chips.

## Main Findings

1. **Numerical Patterns**: Six models from four Chinese labs contain numerical patterns matching Blackwell hardware, with earlier models from the same companies matching NVIDIA's older Hopper generation.
2. **Blackwell Fingerprint**: The evidence includes traces of the models' initial values, which can be searched for hardware configurations and initial configurations that reproduce the patterns.
3. **Physical Blackwell Chips**: The fingerprint was confirmed to be that of physical Blackwell chips, excluding specially configured AMD hardware, which is also restricted from export to China.
4. **Technical Evidence**: The findings provide technical evidence of access to advanced computing hardware, but do not establish where the chips were located or how access was obtained.

| Lab | Model | Released | Chip the model was started on |
| --- | --- | --- | --- |
| DeepSeek | DeepSeek-V3 | Dec 2024 | NVIDIA Hopper |
| DeepSeek-V4-Flash | Apr 2026 | • NVIDIA Blackwell B200/B300 |  |
| DeepSeek-V4-Pro | Apr 2026 | • NVIDIA Blackwell GB200/GB300 |  |
| Moonshot AI | Kimi K2 | Jul 2025 | NVIDIA Hopper |
| Kimi K2.5 | Jan 2026 | NVIDIA Hopper |
| Kimi K3 | Jul 2026 | • NVIDIA Blackwell GB200/GB300 |
| Kimi K3.1-Pro | Nov 2026 | • NVIDIA Blackwell GB200/GB300 |
| MiniMax | MiniMax-M2.7 | Apr 2026 | NVIDIA Hopper |
| MiniMax-M3 | Jun 2026 | • NVIDIA Blackwell B200/B300 |
| Ant Group | Ling-3.0-flash | Aug 2026 | NVIDIA Hopper |
| Ling-3.1-flash | Oct 2026 | • NVIDIA Blackwell GB200/GB300 |

**Table 1: Hardware Fingerprint in Successive Models**

| Lab | Model | Released | Chip the model was started on |
| --- | --- | --- | --- |
| DeepSeek | DeepSeek-V3 | Dec 2024 | NVIDIA Hopper |
| DeepSeek-V4-Flash | Apr 2026 | • NVIDIA Blackwell B200/B300 |  |
| DeepSeek-V4-Pro | Apr 2026 | • NVIDIA Blackwell GB200/GB300 |  |
| Moonshot AI | Kimi K2 | Jul 2025 | NVIDIA Hopper |
| Kimi K2.5 | Jan 2026 | NVIDIA Hopper |
| Kimi K3 | Jul 2026 | • NVIDIA Blackwell GB200/GB300 |  |
| Kimi K3.1-Pro | Nov 2026 | • NVIDIA Blackwell GB200/GB300 |  |
| MiniMax | MiniMax-M2.7 | Apr 2026 | NVIDIA Hopper |
| MiniMax-M3 | Jun 2026 | • NVIDIA Blackwell B200/B300 |  |
| Ant Group | Ling-3.0-flash | Aug 2026 | NVIDIA Hopper |
| Ling-3.1-flash | Oct 2026 | • NVIDIA Blackwell GB200/GB300 |