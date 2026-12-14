---
title: oss-security - MediaTek mt_wifi AP driver: WPA2/WPA3 authentication bypass, SAE key recovery, pre-auth DoS, and more
url: https://www.openwall.com/lists/oss-security/2026/12/12/5
date: 2026-12-13
site: hackernews_api
model: gemma3:12b
summarized_at: 2026-12-14T15:37:53.893573
---

# oss-security - MediaTek mt_wifi AP driver: WPA2/WPA3 authentication bypass, SAE key recovery, pre-auth DoS, and more

# Summary of MediaTek mt_wifi Driver Vulnerabilities

This summary details vulnerabilities discovered in the MediaTek mt_wifi access point driver, which is used in routers from various vendors (GL.iNet, ASUS, Xiaomi, TP-Link, Cudy, etc.). The driver is proprietary and does not use hostapd. The issues were tested over-the-air against a GL.iNet GL-MT6000 router.  A potential mitigation is to switch to OpenWrt and the open source mt76 driver.

*   **Authentication Bypass (WPA3 and WPA2):** A vulnerability allows bypassing authentication on networks with a visible SSID (excluding WEP/TKIP-only networks). This is achieved by sending an association request with a WPS vendor element, which is accepted without proper RSN element validation. WPS does not need to be enabled.
*   **SAE Key Recovery:**  The driver is susceptible to SAE key recovery.
*   **Pre-Authentication Denial of Service (DoS):** The driver exhibits a pre-authentication DoS vulnerability.
*   **Driver Details:** The mt_wifi driver runs authentication, the 4-way handshake, SAE, and WPS directly within the kernel.
*   **Affected Firmware:** The vulnerabilities were identified on firmware version 4.11.4 (mt_wifi 7.6.7.1).



The author posted this information without prior coordination and encourages users to consider alternative open-source drivers for mitigation.