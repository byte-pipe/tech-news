---
title: Universal XSS in uBlock Origin from website-driven element picker
url: https://iter.ca/post/ubo-uxss/
date: 2026-11-16
site: hackernews_api
model: llama3.2:1b
summarized_at: 2026-11-17T02:42:17.106978
---

# Universal XSS in uBlock Origin from website-driven element picker

Here is a concise and informative summary of the article:

**Universal Cross-Site Scripting (XSS) in uBlock Origin**

* uBlock Origin (uBO) has a one-click universal XSS issue, allowing a malicious website to add arbitrary trusted filters, injecting JavaScript code into pages.
* The issue is fixed, and a GitHub advisory provides more details.
* The problem lies in uBO's element picker, which can be used to create a filter rule to block an element on the page without leaving the page.

**The Vulnerability**

* The element picker is implemented by injecting an iframe to a URL that can talk to the extension background script.
* The attacker can exploit this by creating an invisible iframe that embeds the element picker.
* By positioning the invisible iframe, the attacker can trick the user into pressing the "Create" button, which will trigger the filter.

**Figuring Out the Element Picker URL**

* The only information needed to figure out the element picker URL is the extension internal UUID, which is random per-installation.
* The attacker can exploit this by hooking the XHR request made from inside the fetch hook.

**Fixing the Issue**

* The issue is fixed, and the uBO team verified the solution.
* The GitHub advisory provides more details on how the vulnerability was discovered and fixed.