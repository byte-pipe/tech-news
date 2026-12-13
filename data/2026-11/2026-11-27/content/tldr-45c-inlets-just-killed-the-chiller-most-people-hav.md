---
title: 45°C inlets just killed the chiller. Most people haven't noticed yet
url: https://www.theregister.com/hpc/2026/11/26/45c-inlets-just-killed-the-chiller-most-people-havent-noticed-yet/5311831
site_name: tldr
content_file: tldr-45c-inlets-just-killed-the-chiller-most-people-hav
fetched_at: '2026-11-27T10:36:28.996505'
original_url: https://www.theregister.com/hpc/2026/11/26/45c-inlets-just-killed-the-chiller-most-people-havent-noticed-yet/5311831
date: '2026-11-27'
published_date: '2026-11-26T10:15:00.000Z'
description: In my mind and in my car, we can't rewind, we've gone too far
tags:
- tldr
---

hpc

 

# 45°C inlets just killed the chiller. Most people haven't noticed yet

SC26

In my mind and in my car, we can't rewind, we've gone too far

Dan Olds

Dan

Olds

Published

thu 26 Nov 2026 // 10:15 UTC

Make us preferred on Google

### READ MORE

* #### The world's fastest computers have a problem: Keeping the work running1 day ago
* #### Come for the science, stay for the big iron: Supercomputer admin on why he loves the job4 days ago
* #### Nvidia’s journey to forge the one CPU SKU to rule them all6 days ago
* #### Qualcomm offers test drive of its rack-scale Nvidia AI challenger7 days ago
* #### To rank the world's biggest supercomputers, we're gonna need a bigger bench7 days ago

SC25 in St. Louis looked like a plumbing convention cross booked the supercomputing hall. Pipes, pumps, manifolds, quick-disconnects, and a lot of people who clearly spend more time thinking about pressure drop than floating-point. I kept expecting to see a booth selling industrial fire hoses. Chicago is a much bigger building – McCormick has roughly four times the exhibit space St. Louis had – so the pre-show question was whether SC26 will still look like that or whether the hall is large enough to dilute the effect.

If anything, cooling was even more dominant in Chicago. The heat problem didn't get smaller just because the building got bigger.

We also saw a lot of new companies displaying their cooling wares at SC26. I follow this stuff closely and see two broad trends. First: consolidation with big industrial suppliers buying up the liquid cooling pioneers. Second: anyone with an angle is heading into the market. Both trends were visible on the floor in Chicago, and everyone had something to say about higher inlet temperatures, whether they have a real story or not.

REG AD

### Game changing news

REG AD

The real news, though, is a number Nvidia dropped earlier this year: 45°C (113°F) liquid inlet temperature for their parts. That's not a small tweak. Most liquid-cooled systems have been living in the 30-35°C (86-95°F) world because that's what the chips would tolerate. Jump to 45°C (113°F) and a whole bunch of datacenters that currently need chillers suddenly don't.

If AMD, Intel, and the Arm folks can match it – and we’d be shocked if they aren't already working on exactly that – then free cooling stops being a cool climate thing and becomes the default for a lot of places.

Rooftop dry coolers can reject nearly any incoming fluid temperature and bring it below 45°C (113°F). There are few places in the world where ambient temperatures approach 113°F, and for the hours when outside temps spike,adiabatic assistis available. This is where water is trickled through a mesh surrounding the dry coolers, which drops the effective temperature another 10–20 percent.

So, in our new cooling world, there are two closed loops: one taking heat from the server gear and then passing it to a second, different loop that takes the hot water to the roof, cools it, then brings it back again.

What's missing here? It's the chillers. You won't need them anymore. These are essentially huge rooftop refrigerators that cool water even more after the dry cooling. They're expensive, need a lot of maintenance, gulp electricity and are thankfully unnecessary now for new datacenter builds.

The power and water savings are not trivial. Legacy designs that rely on chillers and open evaporative towers commonly put 20 percent to 40 percent of total facility energy into cooling. A large share of that is the chiller plant itself – compressors, pumps, and cooling-tower fans. Move to dry coolers running at 45°C (113°F) inlet and that slice collapses.

Published estimates and vendor modeling for high-temperature liquid loops put the reduction in cooling energy in the 50 percent to 70 percent range versus a conventional chiller-plus-tower plant, which translates into a 10 percent to 20 percent drop in total datacenter power  – depending on the starting PUE (Power Usage Effectiveness) and climate.

Water use falls even harder. Traditional evaporative towers can consume millions of gallons a year at a mid-size site. Dry coolers use essentially no outside water in normal operation; adiabatic assist only wets the mesh during the hottest hours, cutting annual water consumption by 80 percent to 95 percent in most climates. Those are the numbers that make the 45°C (113°F) inlet such a big deal.

REG AD

The same shift also changes the economics of the mechanical plant itself. A chiller plant is not just an operating cost; it is capital equipment that has to be sized, installed, maintained, and eventually replaced. Dry coolers are simpler, cheaper to install, and have far fewer moving parts. When the chips will accept 45°C (113°F) fluid, the business case for putting a mechanical refrigeration plant on the roof of a new build gets hard to defend in most climates. That is the part that has not yet fully registered outside the cooling specialists.

### Getting to 45°C isn't free

Designing systems around these higher inlet temperatures still takes real engineering work – sizing the loops, choosing the dry coolers, and making sure the facility can run at the new set points without surprises. Existing buildings add another layer. Many were built with pipes, pumps, and heat exchangers sized air cooling or lower temperature liquid. Raising liquid inlet temperature means checking flow rates, pressure drops, and making sure the existing set-up delivers.

At SC26 I had meetings with a couple of companies that do this work and buttonholed more in their booths. My top-of-mind questions were: Are the 45°C (113°F) inlet temps for real? Yes, they are, and are being used as a design basis to an extent – they need to leave headroom, of course.

Any news on whether the other chipmakers are going to hit the Nvidia number on inlet temperature? Attendees were closed-lipped on this one. Nothing public from the other vendors (AMD/Intel/Arm). But on the cooling vendor side, they are happy to see the increase and will comply.

My instincts are telling me that the other chipsters may have been caught flatfooted by Nvidia's 45°C stake in the ground, but those same instincts also tell me that handfuls of Peanut M&Ms healthy snacks. I’ll nose around more.

There's real money at stake here from a TCO standpoint. One cooling vendor reports that their initial testing shows 3 percent to 4 percent cooling energy cost decrease for every additional 1°C inlet temperature increase. That's a significant number at scale.

We're approaching a point where industry advances are answering many of the objections (the real ones, not the hysterical ones) raised by the anti-data center movement.

REG AD

Much lower energy use, water consumption down by 85 percent to 90 percent, higher efficiency and lower costs. Not a bad deal, right? ®

liquid cooling

hpc

sc26

supercomputing month 2026

Make us preferred on Google

REG AD

## Tech's outage problem needs maintenance, not conspiracy theories

Forrester warns that shiny new services rest on brittle systems as organizations skimp on resilience

## UK privacy watchdog faces probe into its workplace culture

Independent review will examine leadership, accountability, and how staff concerns were handled before former commissioner John Edwards resigned

## The future of datacenters depends on behind-the-meter energy generation

PARTNER CONTENT: PARTNER CONTENT: Hyperscalers and colos have distinct power strategies, but for both, securing flexible, fast power relies on self-generated solutions

## 'Significant number of customer records' pwned in Flight Centre Travel Group breach

The latest attack in spate of similar incidents targeting booking systems globally

## AWS got hit by an outage too. Here's why you didn't hear about it

If a service falls in the forest and nobody hears it...

## Rackspace pulls plug on Spot cloud service after security breach

Customers face frantic scramble to migrate workloads and rotate compromised credentials

### TOP STORIES

* #### Microsoft's official Python agent framework hijacked to distribute malware
* #### Bluetooth brakes are broken as researchers find anyone can control them
* #### Government may apply TV license fee to streaming services to fund the BBC
* #### Airbus may be leaving Microsoft Office, but for its 36,000 defense staff, Office isn't leaving them
* #### AWS got hit by an outage too. Here's why you didn't hear about it
* ON CALL#### Support tech fixed malware by charging client less for their services

### AI

* #### Huawei and crew tout homegrown EDA tools to overcome China’s fab deficitChip design software leans heavily into 3D packaging and multi-node assemblies1 day ago
* #### Dell and HPE both say they’ve become ‘different companies’Still slinging hardware – now with added AI and attendant risks or opportunities1 day ago
* #### AI godfather Yann LeCun torches Anthropic CEO over AI gatekeeping‘It’s like the Ottoman Empire banning the printing press for Arabic so they would keep in control of the dogma,’ he says1 day ago
* #### US blacklists Megaspeed hours after Jensen Huang returns to NvidiaChip boss gets his old job back, but Washington isn't done investigating one of his former flame's businesses2 days ago
* #### UK gov invests in defense startup making virtual training ground for AIBritain wants sovereign capability to test whether military AI will work before it gets deployed for real2 days ago

### Infosec

* #### Microsoft: Hackers in China, N Korea using ARTEX AI tool to break into global tech systemsAgentic offensive framework automates familiar attack techniques, with weak defenses potentially breached in minutesnow
* #### UK privacy watchdog faces probe into its workplace cultureIndependent review will examine leadership, accountability, and how staff concerns were handled before former commissioner John Edwards resigned2 hours ago
* #### 'Significant number of customer records' pwned in Flight Centre Travel Group breachThe latest attack in spate of similar incidents targeting booking systems globally3 hours ago
* #### Wyoming uranium operation shuts down after cyberattackPeninsula Energy says plant and wellfield control systems were affected, with no restart date yet5 hours ago
* PWNED#### Company was religious about backups but sinned by leaving them exposedNever put the backup server in the same Windows domain as production5 hours ago

### FOSS

* #### Indie web browser Ladybird enters alpha testingUpstart engine gets downloadable macOS and Linux builds, but no security guarantees49 minutes ago
* #### 9/UX brings a classic Mac feel to 9frontA spatial classic Finder in the style of A/UX2 days ago
* #### Ubuntu Core Desktop targets 28.04 debut, with default status in its sightsCanonical's stretch goal is to make the immutable OS standard in 30.04 – without retiring the traditional distro6 days ago
* #### Inspiring FOSS project Crosspoint Reader has lessons about tech, communities, and LLMsCheap tiny e-readers and the perils of LLM-generated drive-by pull requests – plus much more9 days ago
* #### Omaxian takes the Omarchy look down a different Linux backstreetDevuan-based distro swaps Wayland for XLibre and i3, with Xfce waiting if the tiling gets tiresome10 days ago
* #### Microsoft’s Azure Linux dons Fedora to dress itself up for mainstream workloadsVersion 4.0 of Redmond’s cloudy OS is free to use in its cloud. Repeat. Free to use10 days ago