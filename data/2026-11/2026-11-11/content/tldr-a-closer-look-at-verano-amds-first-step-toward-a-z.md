---
title: A closer look at Verano, AMD's first step toward a Zen-based superchip to rival Nvidia's Vera Rubin
url: https://www.theregister.com/systems/2026/11/10/a-closer-look-at-verano-amds-first-step-toward-a-zen-based-superchip-to-rival-nvidias-vera-rubin/5308523
site_name: tldr
content_file: tldr-a-closer-look-at-verano-amds-first-step-toward-a-z
fetched_at: '2026-11-11T06:01:58.871378'
original_url: https://www.theregister.com/systems/2026/11/10/a-closer-look-at-verano-amds-first-step-toward-a-zen-based-superchip-to-rival-nvidias-vera-rubin/5308523
date: '2026-11-11'
published_date: '2026-11-10T17:00:00.000Z'
description: 'AMD Verano: A closer look'
tags:
- tldr
---

systems

 

# A closer look at Verano, AMD's first step toward a Zen-based superchip to rival Nvidia's Vera Rubin

Cores, clocks, memory, and interconnects all perfectly balanced for a singular mission: keeping instinct fed.

Tobias Mann

Tobias

Mann

SYSTEMS EDITOR

Published

tue 10 Nov 2026 // 17:00 UTC

Make us preferred on Google

### READ MORE

* #### AMD winds up Zen 6 cores for faster clock speeds1 hour ago
* #### AMD's Epyc X-chips are back after a three-year hiatus1 hour ago
* #### Fireworks AI gets burned twice as customer data exposure widens3 hours ago
* #### Microsoft's Azure Linux gets 470-plus security fixes in one almighty patching session1 day ago
* #### The AI bubble can wait, but your exit plan can't1 day ago

AMD's upcoming Verano processors aren't like any Epyc CPUs we've seen before. Rather than general-purpose workloads, Verano is designed specifically to power AMD's next generation of GPU servers.

In an interview withThe Registerduring a press event in Las Vegas last week, Madhu Rangarajan, CVP of AMD's compute and enterprise AI products business, described Verano as being the first step towards building something that more closely resembles Nvidia's Vera Rubin superchips.

"Verano is really designed for an integrated CPU+GPU rack scale solution," he said. "From that perspective, I wouldn't say the CPU is a competitor to Vera. In a head note, I'd say the Verano+GPU solution is a competitor to Vera+Rubin."

REG AD

For reference,Vera Rubinand the GB200 and GB300 that came before it aren't your typical server platforms. Instead they're more like an enormous single-board computer combining CPUs and GPUs into a tightly-integrated package. Each of Nvidia's superchips joins a single 88-core Vera CPU and 1.5 TB of LPDDR5X memory to a pair of Rubin GPUs via Nvidia's speedy NVLink-C2C interconnect.

REG AD

Rangarajan tells us Verano will be the host CPU for a similar class of product using AMD GPUs, and much like Nvidia's superchips, the CPU will also use notebook memory rather than conventional RDIMMS.

However, unlike Vera, which is also being deployed as a standalone CPU in storage servers and agent sandboxes, Verano has a singular purpose: keeping its GPUs fed. (We assume they'll be MI500X GPUs.)

This design choice reflects AMD's philosophy of one SKU per workload. As such, Verano's core count, clock speeds, memory bandwidth, power, and I/O have been rebalanced to keep its GPUs fed and not much else.

### Under the hood

If we were to peel back Verano's heat spreader, the chip looks a lot like the Venice Epycs welooked atback in September. It features either six of AMD's core complex dies (CCDs) for a total of 72 high-frequency cores clocking to 5.3 GHz, or 192 density-optimized cores clocking to 4.1 GHz, depending on whether the customer's workloads prefer core density or faster clocks.

Here's a high level overview of AMD's Verano family of AI processors.

Image credit AMD

 

But that's about where the visual similarities end. Much of the chip has been reworked to eliminate data flow bottlenecks between the CPU and the GPUs it is responsible for feeding. The chip features an entirely custom pair of I/O dies through which four LPDDR5X memory controllers are attached.

Those memory controllers are currently being validated for use with 24 channels of memory at up to 8,533 MT/s. We're told that we may see that creep up a bit depending on how much headroom AMD has when the part starts shipping next year, but for now that's what AMD is validating against.

## An Epyc trip to Venice: Everything we do and don't know about AMD's 256-core monster chip

16 channels of DDR5, 5 GHz clock speeds, and support for CXL 3.1 memory god boxes? What's not to like?

That means the platform not only has fewer cores, but also slower memory. Peak theoretical memory bandwidth tops out at around 800 GB/s, which you might have noticed is half of what AMD's top-specced Venice parts can do and about 66 percent of Nvidia's Vera.

REG AD

What LPDDR seems to buy AMD is a 30 to 40 percent reduction in power consumption compared to RDIMMS, as well as a more compact footprint for liquid cooling. But it also comes with some downsides. In its first incarnation, Verano won't be socketed. Instead it'll use a ball-grid array (BGA) that's soldered to the board, which will make it harder to service.

"LPDDR tends to be quite finicky in terms of speeds. Every time you go through a connector, you tend to lose a pin or two, and you already have one connector with the SoCam itself. So to minimize any of those losses in speed, we went BGA on the CPU," Rangarajan told us.

Unlike with a lot of notebooks, the memory itself won't be soldered down and will use the same SOCAMM2 modules found in Nvidia's Vera-Rubin and Vera-Vera CPU Superchips.

Even so, Verano looks like a bit of a downgrade compared to Venice except when it comes to CPU-to-GPU connectivity.

### Fatter pipes

Historically, AMD's CPU-to-GPU communication has been done over PCIe. It works but has usually required PCIe switches to keep up with all the GPUs, NICs, and storage on board. Nvidia's superchip dispensed with this, replacing PCIe with its NVLink-C2C interconnect, which provides 900 GB/s of bidirectional bandwidth to each of the system's GPUs.

Venice and Verano do something similar. Unlike past Instinct accelerators, AMD's latest generation of GPUs aren't limited to PCIe for CPU-to-GPU communication. Instead, starting with Venice, AMD transitioned to using xGMI.

Global memory interconnect (GMI) is how AMD has moved data between chiplets on its CPUs, GPUs, and APUs for several generations now. xGMI extends this to GPU-to-GPU and CPU-to-GPU communications.

REG AD

With Venice, xGMI link bandwidth tops out at 64 Gbps per lane, which the keen-eyed among you have probably already figured out is the same as PCIe 6.0. Verano takes this to another level. As we mentioned earlier, Verano disaggregated the memory controllers, and AMD appears to have reclaimed that space for fatter Serializer/Deserializer (SerDes). Instead of 64 Gbps per lane, Verano's xGMI links top out at 112 Gbps, effectively giving it near PCIe 7.0 levels of bandwidth years before the spec ships in production CPUs.

Rangarajan explains this is driven by what AMD's GPUs need to run optimally.

AMD hasn't disclosed the ratio of CPUs to GPUs it's aiming for with Verano, so it's difficult to say how it compares to Nvidia. In a 2:1 ratio of GPUs to CPUs like we saw in Vera Rubin, Verano would deliver identical chip-to-chip bandwidth, while in a 1:4 ratio like we see in AMD's Helios racks, we'd be looking at about half the bandwidth at 448 GB/s. It's also not clear whether AMD has increased the number of xGMI links per I/O die for Verano or not, so bandwidth per GPU could be even higher. We expect more info closer to the MI500X's debut next year.

## Part of a broader ecosystem

AMD doesn't expect Verano to replace Venice in every AI rack: The chip is designed specifically for use with Instinct accelerators.  Moreover, AMD isn't waiting for Verano to roll out its Helios rackscale systems. As we discussed during Advancing AIearlier this year, those systems will feature 18 96-core Venice CPUs paired to 72 Instinct MI455X GPUs.

Moving forward, AMD expects its Venice to remain a popular host processor for AI head nodes not just for its own GPUs but for the growing number of homegrown accelerators built by the great model houses. ®

hpc

systems

amd

ai

cpu

epyc

supercomputing month 2026

datacenter

Make us preferred on Google

REG AD

## Barracuda’s email security gateways bitten by make-me-root vulns

Someone's fishing for exposed devices

## 14-year-old creates tool for AI agents to band together like a team

Autark can act without constant prompting, but leaves users to enforce their own security boundaries

## From expertise to intelligence: NISCO deploys world's first swarm-intelligence steel model at scale

PARTNER CONTENT: 300+ AI applications delivering surges in core metrics and annual cost reduction of over CNY100m

## Mozilla Thunderbird email service edges closer to launch with early access

Some waitlist members get a first look at Thundermail, a paid alternative to Gmail

OPINION

## AI echo chambers and sanity in tech leadership: Three case studies

Altman, Torvalds, Yen. One has got his head screwed on. The others could do with some grounding

## AMD winds up Zen 6 cores for faster clock speeds

Chips boast up to 256 cores, clocks up to 5.3 GHz, and IPC gains of 20-31 percent, just not all on the same SKU

### TOP STORIES

* #### Cops bust botnet of 1.3M infected Android TV boxes
* #### British fintech Revolut slashes AI coding costs 10x by cutting out Claude and going self-hosted
* #### Landline phones will switch off across Britland in 100 days, no extensions – Openreach
* #### North Korean fake job interview led to $6.3B Binance heist
* #### Microsoft teaches schools that free email was just a phase
* #### VMware returns to low-end server virtualization with 'vSphere Express'

### AI

* #### AMD winds up Zen 6 cores for faster clock speedsChips boast up to 256 cores, clocks up to 5.3 GHz, and IPC gains of 20-31 percent, just not all on the same SKU
* #### A closer look at Verano, AMD's first step toward a Zen-based superchip to rival Nvidia's Vera RubinCores, clocks, memory, and interconnects all perfectly balanced for a singular mission: keeping instinct fed.
* #### Fireworks AI gets burned twice as customer data exposure widensInference biz pins latest breach on cloud provider and LLMJacking miscreants
* #### Microsoft's Azure Linux gets 470-plus security fixes in one almighty patching sessionA mountain of CVEs, a certificate cleanup, and yet more work for Microsoft's patching teams
* #### PyTorch 2.15 tackles the 'one bad GPU' problemTechnical debt shoveled aside to make large-scale AI training more resilient

### Infosec

* Security#### Russians are posing as Signal support to launch phishing attacksPLUS: US takes down Iranian propaganda sites; Marketing company asks 'Why Do We Have Your Information?' And more!
* Security#### Microsoft patches failed to fix on-prem SharePoint, which is now under zero-day attackPLUS: China upgrades smartphone surveillance tools; Ring eases anti-snooping stance; and more
* Black Hat and DEF CON#### DEF CON Franklin project enlists hackers to harden critical infrastructureVoting village reports have been so successful, says Jeff Moss, that the whole of DEF CON will now be included
* Security#### EQT buys majority share in Swiss cybersecurity biz AcronisWent at equivalent of $3.5B+ valuation for entire firm, though portion sold not specified
* Malware Month#### Ten years since the first corp ransomware, Mikko Hyppönen sees no end in sightOn the plus side, infosec's a good bet for a long, stable career

### FOSS

* #### Crowd fave Linux Mint update approaches, fresh from autumn release of Cinnamon desktopMint 27 to land before Christmas, with stable Wayland display upgrades, as punters try out Cinnamon 6.8
* #### openSUSE Leap 16.1 gives Linux users the right to remain immutableOne installer now offers conventional and read-only systems as separate Micro distro bows out
* #### Achieving nirvana: Enlightenment 0.28 hits the desktopVery nearly 30something environment gets spruced up… and there's a new Trinity, too
* #### Architect creates open source replacement for VM migration tool VMware has hiddenOpenVDDK is reportedly already being used in production, at scale
* #### AlpineBSD announced – an AI-free FOSS OSCombining the NetBSD kernel with the Alpine Linux userland
* #### Ubuntu 27.04 may bring a preview of the long-awaited Core DesktopCanonical has a long way to catch up, but it knows who it's chasing