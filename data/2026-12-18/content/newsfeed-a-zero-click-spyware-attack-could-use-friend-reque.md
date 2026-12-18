---
title: A Zero-Click Spyware Attack Could Use Friend Requests to Hack Your WeChat | WIRED
url: https://www.wired.com/story/a-malicious-friend-request-could-hack-wechat-accounts-with-zero-clicks/
site_name: newsfeed
content_file: newsfeed-a-zero-click-spyware-attack-could-use-friend-reque
fetched_at: '2026-12-18T11:37:26.146212'
original_url: https://www.wired.com/story/a-malicious-friend-request-could-hack-wechat-accounts-with-zero-clicks/
author: Lily Hay Newman
date: '2026-12-17'
published_date: '2026-12-17T12:00:00.000Z'
description: Now-patched vulnerabilities potentially exposed WeChat’s Android users to a remote attack that new research ties to the spyware firm Candiru.
tags:
- wired
- security
- security / cyberattacks and hacks
- malware
---

Save Story
Save this story
Save Story
Save this story

Hundreds of millions of users of the ubiquitous Chinese communication appWeChatand its counterpart in mainland China, Weixin, were vulnerable to targeting by weaponized friend requests that hackers could deploy to remotely access the Android apps, according tonew findingstoday by researchers from The Citizen Lab at University of Toronto. Given that, according to developer Tencent, WeChat and Weixin have a combined1.4 billion-plusmonthly active users overall, the scale of the potential Android app exploitation was significant.

Earlier this year, when Citizen Lab researchers uncovered the “nightmare scenario” of spyware from Israeli developer Candiru being deployed via targeted advertising networks, they also stumbled upon a publicly exposed server that they linked to the company. This server included an interface, which the researchers say appeared to have been vibe coded using AI tools, that allowed its operators to compromise targets’ Android WeChat apps by exploiting a chain of vulnerabilities for a so-called zero-click attack—one that requires no interaction from the target. The bugs have all been patched.

The researchers say that the server appears to have been used by Candiru itself for testing the exploits or perhaps demonstrating them to potential customers. Mercenary spyware firms have long described their business as simply selling products to customers who then run their own deployments and decide how to use the tools. According to the researchers, the logs on the exposed server indicated that the instance had been used to target a very small number of devices with phone numbers in Israel, Finland, China, and Yemen.

“We have high confidence that the server and IP address are linked to Candiru. It was linked to the infection servers in ourAdfectionreport when we were mapping out the servers that Candiru was using,” says Bill Marczak, a senior researcher at Citizen Lab who led the investigation.

Integrity Partners isbelieved to own Candiru’s assetsfollowing2021sanctions by the US government. WIRED contacted Integrity Partners about the findings, but it did not respond to requests for comment.

Tencent tells WIRED in a statement: “We are aware of the Citizen Lab report. The impact was limited, and a full fix has been implemented. Users do not need to take any action and can continue using WeChat as normal.”

The Citizen Lab researchers say that after corresponding with Tencent at the beginning of October, the company rolled out a server-side fix within a week to protect users from exploitation and then released full patches for its Android apps.

The hacking tool exploited a series of seemingly minor flaws in WeChat—common errors known as semantic and logic bugs that can cause software to behave in unintended ways. Exploiting the chain allows an attacker to essentially move through the layers of a victim app to remotely execute malicious code simply by manipulating the URL of the attacker’s public account avatar, sending a friend request to the victim, and then gaining access to bore deeper when the victim opens or “foregrounds” WeChat. The victim does not need to accept the friend request or interact in any way for the hack to proceed other than opening WeChat at some point.

The researchers cannot definitively say that developers used AI tools to build the hacking interface, uncover the vulnerability chain, or figure out how to exploit it, but they saw signs of AI’s role in how the interface was built as well as in the slow burn of the vulnerability chain.

“One of the things that struck me as a researcher is the fact that attackers were able to build this chain purely from semantic bugs or logic bugs,” Citizen Lab’s Marczak says. “WeChat and Weixin have more than a billion monthly active users. But more broadly, if WeChat is any indication, there’s no shortage of these semantic and logic bugs to exploit in other widely used third-party apps.”

AsAI vulnerability discovery explodes, defenders have emphasized that software developers need to focus on building software using protections that stamp out entire classes of vulnerabilities, such asmemory safety bugs. But logic and semantic bugs are a diverse set of errors that can’t necessarily be resolved in one fell swoop.

More broadly, The Citizen Lab’s finding points to potential future evolution—and possible fragmentation—in the mercenary spyware industry. AI capabilities could make it easier for customers to develop hacking tools themselves or build their own implants and only purchase exploits themselves.

“It speaks to the fact that there’s probably a window of time where mercenary spyware companies are experimenting with AI tools and haven’t entirely figured out how to use them yet, just like everybody else,” says Citizen Lab senior researcher John Scott-Railton.

This gives defenders an opportunity, the researchers say, to focus on using AI-aided vulnerability hunting to find and fix bugs that could be exploited for spyware before attackers do. But the WeChat findings show that as spyware vendors and attackers broadly are more able to find and weaponize flaws in third-party software—not just a core set of apps like iMessage and WhatsApp where they have expertise—it could become harder to detect spyware activity.

“It’s going to be more challenging for us as researchers to find some of this stuff. A lot of what we have benefited from are notifications like those from Apple that they started in 2021,” Scott-Railton says. “If this activity is passing across random apps that don’t have that degree of vigilance and monitoring going on but are still widely used, we will have less visibility.”

Update: 12/17/2026, 10:28 am EDT: WIRED updated the article to correct an errant mention of WhatsApp.

## Comments

Back to top
Join the discussion

## Comments

Back to top
Triangle

## You Might Also Like

* In your inbox:For life-tested picks, sign up for our Gear newsletters
* A new breed of chipminimizes the energy AI models consume
* Big Story:AI has so many problems—local AImight solve them all
* Tech giants sound the alarm onnew threats to encryption
* Want better search results?Make WIREDa preferred source in Google
Lily Hay Newman
 is a senior writer at WIRED focused on information security, digital privacy, and hacking. She previously worked as a technology reporter at Slate, and was the staff writer for Future Tense, a publication and partnership between Slate, the New America Foundation, and Arizona State University. Her work ... 
Read More
Senior Writer
* X
Matt Burgess
 is a senior writer at WIRED focused on information security, privacy, and data regulation in Europe. He graduated from the University of Sheffield with a degree in journalism and now lives in London. Send tips to Matt_Burgess@wired.com. ... 
Read More
Senior writer
* X
Topics
malware
Android
wechat
security
cybersecurity
espionage
hacking