---
title: Cryptopocalypse - by Ben Recht - arg min
url: https://www.argmin.net/p/cryptopocalypse
site_name: hnrss
content_file: hnrss-cryptopocalypse-by-ben-recht-arg-min
fetched_at: '2026-12-02T08:50:25.278621'
original_url: https://www.argmin.net/p/cryptopocalypse
author: Ben Recht
date: '2026-12-01'
description: The irresponsible rumor mongering about AI companies cracking encryption.
tags:
- hackernews
- hnrss
---

# Cryptopocalypse

### The irresponsible rumor mongering about AI companies cracking encryption.

Ben Recht
Dec 01, 2026
72
18
17
Share

Hi there, argmin readers. Today’s post is about quantum computing, cryptography, and AI fearmongering. Someone page Neal Stephenson.

32 years ago, Peter Shor presented a world-changing breakthrough in the theory of computing, showing that the problems of integer factorization and discrete logarithm could be solved efficiently on aquantum computer. Now, quantum computers did not exist, but the concept had been floating around in interdisciplinary engineering circles. Inspired by the laws of quantum mechanics, quantum computer scientists modeled bits as Schroedinger cats. They envisioned logical operations, like AND and OR, as physical interactions between the cats. These quantum gates could be combined to build a complex web of states where the cats are combinatorially dead and alive. With this imaginary computing tool, Shor showed you could solve these tricky edge-case problems in NP intersect coNP. His paper meant that RSA, a method from 1977 used to encrypt data on the internet by assuming factoring integers was very hard, could be easily broken if we ever built a quantum computer.

32 years later, we’re still using RSA.

That’s because quantum computers don’t exist. Yes, a bunch of startups offer quantum snake oil to you from cloud providers, but those computers don’t do anything usefulat all. Quantum computer engineers have never factored a number larger than 15 with a quantum computer.1There are many reasons we don’t yet have a quantum computer, and plenty of people think we’ll never have one.2I’m not against people trying to build one to prove the skeptics wrong. In trying to do the impossible, we learn a lot of important things along the way. In trying to build quantum computers, we have already learned a lot about engineering quantum systems and about the interplay between quantum mechanics and thermodynamics. Research is good! But I’m also not frightened by the prospect of a quantum computer destroying encryption systems.

Now, I could bore you with more complexity theory today and tell you about the class BQP, which is the set of goofy number theory problems solvable with a hypothetical quantum computer. But I’d rather discuss the irresponsible actions of AI companies, cryptocurrency peddlers, and theoretical computer scientists this last week.

On Thanksgiving (November 26), quantum computing blogger turned AI doomsday preacher Scott Aaronson released apost with the title

HOLY SHIT HOLY SHIT HOLY SHIT HOLY SHIT

He described a dinner party where he and his friends read abstracts of new theory papers by OpenAI that resolved a bunch of problems in theoretical computer science. In the middle of this hyperventilation, he wrote a sentence about cryptography: “I’m virtually certain, from multiple reliable sources, that the AI labs are now sitting on one or more bombshells in that area.”3

This started a whisper campaign on the internet. On Friday, someone tweeted that rumors said one of the AI companies had cracked 2048-bit RSA. On Saturday, I posted what I thought was a funny tweet about complexity classes, and paranoid androids started pleading with Grok to tell them they’d be safe. That same day, the Guardian parroted Aaronson’s claims, writing that AI companies were “sitting on ‘bombshell’ revelations that could cause global chaos, experts believe.” On Sunday, Elon Musk endorsed the RSA rumor. If this were true, we’d face a period of incredible computational turmoil, forcing us to rapidly switch to some post-public-key encryption world.

Finally, on Monday, Anthropic released the actual result. The bombshell was a pure theory result that shouldn’t even be a big deal in theoretical cryptography. It was a galactic quasipolynomial-time quantum algorithm for a very particular proposed post-quantum encryption scheme.Galacticmeans it would require a computer that uses more bits than atoms in the universe. Quasipolynomial means it runs slower than polynomial time for all polynomials.4Quantum means it has to run on a quantum computer. Quantum computers don’t exist.

This is a total nothing result. It was “surprising” because the encryption scheme it broke was supposed to be impervious to quantum computers. Technically, the scheme is still impervious to quantum computers because the algorithm requires a quantum computer larger than the universe, and quantum computers don’t exist.

To reiterate, Peter Shor published a non-galactic quadratic-time quantum algorithm to break RSA 32 years ago. The world didn’t end. Just because Anthropic has started working on cryptography doesn’t mean the world will end now.Moronic AI toadieswill take to Twitter to inform us how this is the worst AI will ever be at cryptography. That’s fine. But also, quantum computers don’t exist.

The breathless rumormill started after arrogant Anthropic employees presented their “bombshell” to a group of cryptography experts and cryptocurrency swindlers at a conference at MIT on November 16. Knowing what we know now, there was absolutely no need to embargo these results. They could have posted this paper to arXiv or GitHub and bragged on Twitter, and nothing would have happened. Instead, Anthropic and their cryptographer friends let the rumors run amok, causing unnecessary panic. This company loves to tell us that they care deeply about safety and has deep connections to the rationalist community that constantly warns about infohazards. They clearly know better. And they also clearly haven’t figured out how to assemble a competent communications team.

What a ridiculous world we live in. Anthropic ran a scare campaign around four useless crypto theory papers while their madman employee Levent Alpoge just casually dropped a proof of the Riemann Hypothesis on Twitter. The company consistently displays shady, arrogant, dangerous behavior. And its stock is going through the moon. This childish behavior is rewarded, and it’s what we should by now expect from these AI companies. Anthropicthe AI companyis the true AI safety threat. And our society is in a very bad position with said company having as much power as it does.

Subscribe
1

In 2026, a group claimed to have factored 21, but they did so only by cooking the circuit in advance, knowing that 21=3x7.

2

I’m one of them, but even though I wrote my master’s thesis on quantum computing, I don’t care enough to have internet fights about this.

3

Can we please stop calling these companies “labs?” They are trillion-dollar corporations filled with bad actors.

4

Technically speaking, quasipolynomial means the running time scales like

To get a handle on what that means, use my friend Dimitris Papailiopoulos’s rule of thumb: if n^(log n) is quasi-polynomial, then 2^(log2n) is quasi-constant. Any polynomial, no matter the degree, is quasi-constant!

72
18
17
Share
Previous