---
title: 'Asic ambition: The rise of custom silicon in the data center - DCD'
url: https://www.datacenterdynamics.com/en/analysis/asic-custom-silicon-amazon-arm-meta
site_name: tldr
content_file: tldr-asic-ambition-the-rise-of-custom-silicon-in-the-da
fetched_at: '2026-11-14T06:00:33.550325'
original_url: https://www.datacenterdynamics.com/en/analysis/asic-custom-silicon-amazon-arm-meta
date: '2026-11-14'
description: Startups and hyperscalers alike are making the case for custom silicon
tags:
- tldr
---

* Home
* Long Reads
* The Compute, Storage & Networking Channel

# ASIC ambition

Startups and hyperscalers alike are making the case for custom silicon

November 13, 2026

By

Charlotte Trueman

 
 Have your say
 
 

– Amazon

In October 2025, when asked to ponder what might happen next in ‘processor land,’ Google executive Amin Vahdat declared that specialization was the future.

Referencing his company’s own successful silicon efforts, Vahdat, VP and GM of AI and infrastructure at the hyperscaler, said that there were certain computations that, when run on Google’s Tensor Processing Units (TPUs), are “somewhere between 10 and 100 times more efficient per watt than a CPU.”

Speaking on a panel at Andreessen Horowitz's (a16z) Runtime event in Utah, he continued: “And yet, we know that there are other computations that if you built even more specialized systems for … for example, maybe serving agentic workloads, that would benefit from an even more specialized architecture.”

Less than 12 months later, Vahdat’s predictions certainly appear to have merit. In 2026, between June and August alone, OpenAI unveiled its 'Jalapeño' Intelligence Processor, developed in partnership with Broadcom; Anthropic confirmed it was putting together an in-house team to design its own chips; reports emerged that Google is working on a new AI chip that would allow it to run its Gemini AI model more efficiently; and chip startups Etched and Olix raised $700m and $300m in funding to support the development of their custom silicon, valuing the companies at $21bn and $3.3bn, respectively.

# DCD Magazine #62 - The coming wave

Will compute at sea sink or swim?

14 Sep 2026

For Ryan Shrout, president and general manager of Signal65 – an analyst firm focused on silicon testing and validation that operates as part of the Futurum Group – this flurry of activity isn’t surprising.

He says that the chip startup landscape has always been strong, but historically, the capital required to design and develop a chip has been sizable. While those costs remain high, Shrout says “there’s just too much money involved now for [custom chips] to be something that isn’t chased by basically everyone that has a good idea.”

Custom silicon is a rather broad term for hardware that has been designed in-house by a company that can then be deployed in place of generic, third-party chips. Under the ‘custom silicon’ umbrella, sit application-specific integrated circuits (ASICs), chips hardwired for one distinct application or task – differentiating them from off-the-shelf, general-purpose processors (like standard GPUs and CPUs) which can run any application.

While all ASICs are custom silicon, it should be noted that not all custom chips are strictly ASICs.

Ever since OpenAI thrust generative AI into the human consciousness back in 2022, the demand for hardware to run such workloads on has risen exponentially. As workloads have begun to pivot from training, when an AI model learns how to respond correctly to users' queries, to inference, when a trained AI model responds to users' queries, a growing number of organizations have dedicated significant money and effort to developing silicon that specifically supports inference workloads.

Not every company in the custom chip game is a new startup. While Nvidia, AMD, Intel, and Arm are undoubtedly the biggest players in the space, all the major hyperscalers have also muscled in – some for the best part of a decade, and with significant success.

In July 2026, Amazon reported that its custom chip business had surpassed $25 billion in annual revenue run rate. Born out of the company’s 2015 acquisition of chip design firm Annapurna Labs, Amazon’s product portfolio now comprises Trainium for AI training and inference and Graviton for general cloud computing and agentic AI, with both chips based on the Nitro System for security and networking.

In April 2026, Amazon CEO Andy Jassy said two of Amazon Web Services' (AWS) biggest customers had asked if they could purchase every single Graviton instance capacity available so far this year.

“The primary reason that we got into [the chip business] ... is we're designing specifically to solve customer problems,” says Mark Carroll, director of engineering at Amazon. “In the early days as we developed Nitro and some of the offload silicon, it was to reduce latency because our customers had the pain of specific latencies on the compute side of things.”

Beyond that, Carroll says the other reasons for the company operating in the custom chip space are “quite obvious.” From a cost perspective, Amazon can develop hardware that meets specific needs without having a “whole bunch of extra features and hardware,” resulting in the company’s chips having a “40 percent better cost-performance” across multiple generations.

“With some of our performance elements and designing specifically for what we need, just cycle over cycle from our last generation, we're putting out five times more tokens per watt now.”

Amazon is also seeing benefits from its custom silicon when it comes to power consumption. Carroll says the hyperscaler is very aware of what workloads its customers are running on particular hardware in certain areas that draw more or less power. “We’re able to even design towards that, based on how [customers] are using them to actually come out with an equation that reduces power generation over generation.”

The time to market is also quicker than if Amazon were wholly reliant on generic GPUs, Carroll says, adding that being in the custom game also provides the company with greater flexibility, meaning it can optimize for customers in areas including memory interfaces, memory usage, and interconnects between accelerators.

“We not only do our own silicon, but we do the silicon, we do the boards, we do the chassis, we do the systems, we do the firmware interim drivers, and we do the software on top. We do the full stack,” Carroll says. “The big benefit of that is we get the feedback at every level. Not only all the way down to the chip, which we can then change based on the performance of the system itself, but we can also change any of those stacks at any time as well.”

## The custom challenge

While the benefits Carroll outlines make the case for custom silicon clear, it’s also a space that’s not without its challenges.

Money is the biggest one – while it’s hard to put an exact figure on it, a 2025 report from the UK government’s Council for Science and Technology stated that it costs approximately $50-100 million to design a leading-edge chip, about $100 million to manufacture the chip, and about $20 billion to build a semiconductor fabrication plant in which to manufacture it.

And if you are lucky enough to raise (or already have) millions of dollars to support your custom silicon dream, you then have to contend with sourcing the necessary talent, navigating increasingly volatile supply chain fluctuations, or securing manufacturing capacity – the overwhelming majority of chip companies are fabless, meaning they have to turn to third-party manufacturers to produce their hardware.

“Companies can develop a really good idea or make a really good product,” Shrout says. “But taking it to market is maybe even more work than they might think.”

To put things into perspective, Taiwan’s TSMC, which accounts for approximately 92 percent of advanced chip production capacity globally, is investing hundreds of billions of dollars in expanding its manufacturing footprint across the US, Germany, Japan, and Taiwan; however, the majority of the new capacity is unlikely to be available much before the end of the decade.

– Amazon

Meanwhile, an ongoing global shortage of memory chips has significantly driven prices up over the last 12 months, with memory suppliers such as SK Hynix and Samsung warning that this supply chain crunch is likely to persist into 2027 and beyond. The aforementioned chip startup Olix, however, says that its chips integrate SRAM architecture with photonics, allowing it to forgo HBM and therefore making its hardware better insulated from the supply chain constraints currently facing the industry.

Shrout explains that for startups wanting to demonstrate prototypes or proof of concepts, the capacity probably still exists for them to do so. Anything beyond that is where smaller companies are likely to run into difficulties.

“If you need to build 1,000 of something, you could go do that. It's going to be really expensive to get the fab space, clean room space, and engineering time, but I think it’s still possible,” he says. “The issue will be if a startup now needs to produce three million chips. There are no wafer starts (the raw, polished semiconductor discs) for three million chips sitting around, and Nvidia or AMD or anybody else is not going to give up their capacity.”

However, as more fabs do eventually get built, Carroll says those capacity constraints will eventually alleviate, but concedes it’s a bit of a guessing game at present as to how long that will be.

The pace of change the chip industry is currently experiencing can also prove challenging for those entering the custom silicon game. While Nvidia and AMD have committed to a yearly release cadence for their hardware offerings, smaller players are unlikely to be able to compete with such ambitious timelines.

Back in 2025, Google’s Vahdat pointed out that even for the best chip design teams in the world, getting specialized architecture from concept to live in production at the “speed of light” takes two and a half years, if you get everything right – which he cautioned that very few do.

“How do you predict the future two and a half years out? I think we have to shrink that cycle, and then, when things slow down a bit… I think we’re going to have to build more specialized architectures because the power savings, the cost savings, and the space savings are too dramatic to ignore.”

Although Carroll says that challenge is part of the excitement – “that’s why I’m here, it’s about as bleeding edge as you can get in the technical industry” – he does concede that developing chips 18 months to a couple of years out is “obviously stressful.”

He explains that in order to mitigate some of that pressure, Amazon talks with customers, “whether it’s Anthropic or others, about where they’re going, and therefore we can design specifically for that.”

## Figuring it out

For some, the need for specialized chips has never been greater, and while Shrout understands the reason why this particular part of the market has grown so much of late, he also believes that there’s still a lot the industry has left to figure out.

He says that right now, it’s a little bit of a “Wild West scenario” where nobody’s really quite sure what the inference or compute requirements for agentic AI and beyond will be, demonstrated in part by the resurgence of CPUs, something Shrout says no one would have predicted three years ago.

Despite this, Shrout says that he doesn’t think Nvidia will be looking on with too much worry. While custom silicon undoubtedly has a role to play in the wider AI landscape, general-purpose compute infrastructure is not about to disappear from data centers. This is the prevailing view amongst analysts at present, he explains, although he warns that anyone who claims they can clearly see how this is all going to play out “is probably fooling you.”

For Carroll, the innovation that he’s seeing in the market at the moment, “whether it’s a big guy or a startup, it’s very interesting to watch.”

“We deal with seven or eight different new workloads a month, based on the innovation our customers are utilizing or that we’re doing in-house, solving all kinds of industry problems that you wouldn’t normally be able to solve. The innovation in this space is just full-throttle, as we’re trying to keep up with the demands of our customers and design specifically for them.”

Echoing that point, Shrout says there’s always going to be an appetite to find ways to build newer, faster, and more efficient chips. However, the question for companies wanting to be part of that revolution is: at what point do the benefits of developing your own hardware outweigh the challenges? And it’s this threshold that he says remains largely unknown.

“If you look at the direction that even a company like Nvidia has gone on, with its Groq pseudo-acquisition, or AMD’s recent acquisition of Taalas, all these major companies that are building what I would consider to be more general-purpose compute acceleration have started to see the writing on the wall, that there is going to be some benefits to specialization of compute.

“But all of that requires workloads to be very well defined, which I think we're still in the pretty early days of, at least from an AI perspective. Ultimately, there's going to be a balance for some time of general-purpose AI compute of GPUs from Nvidia, AMD, Intel, and others, versus the very specific custom silicon options that we’re starting to see coming out.”

## More in IT Hardware & Semiconductors

* # Cadence chiplets solutions: Helping you realize your chiplet ambitions
* 09 Nov 2026# FAA to upgrade air traffic control by replacing floppy disks with new Enterprise Information Display System
* # The what, where, and why of high-temperature superconducting feeders in data centers

### Tags

* ASIC
* AWS
* Amazon
* Custom ASICs
* Custom silicon
* Graviton
* Mark Carroll
* Ryan Shrout
* Trainium
* semiconductor manufacturing