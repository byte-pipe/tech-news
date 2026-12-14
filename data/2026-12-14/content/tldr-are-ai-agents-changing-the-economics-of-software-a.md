---
title: Are AI agents changing the economics of software abstraction?
url: https://feed.thoughtbot.com/link/24077/17569604/are-ai-agents-changing-the-economics-of-software-abstraction
site_name: tldr
content_file: tldr-are-ai-agents-changing-the-economics-of-software-a
fetched_at: '2026-12-14T15:27:30.850779'
original_url: https://feed.thoughtbot.com/link/24077/17569604/are-ai-agents-changing-the-economics-of-software-abstraction
date: '2026-12-14'
published_date: '2026-12-14'
description: AI coding agents are changing the economics of software development, prompting teams to reconsider abstractions once justified by developer productivity. But as companies like Shopify move towards native implementations, are we eliminating complexity or simply shifting it to agents?
tags:
- tldr
---

Shopify recently announced that it was moving away from React Native, citing the competence of AI coding agents in native development as a significant incentive for the decision.

In Shopify’s view, agents have reduced the advantage of sharing implementations across platforms while retaining the benefits of building natively: direct access to platform capabilities, first-class tooling and fewer framework-specific constraints.

In a parallel vein,DHH’s controversial Rails World 2026 keynotecould partly be summarised as an argument for moving closer to the metal. In a world where agents can take on much of the implementation work, the productivity advantages of higher-level languages may no longer justify their runtime costs.

I do not think the ideas behind Shopify’s announcement or DHH’s keynote are new. They are longstanding debates in software engineering:

* Dynamically versus statically typed languages.
* Native versus hybrid solutions for mobile development.
* Developer productivity versus runtime performance.

What has changed is the economics of these decisions. If agents can reduce the cost of writing and maintaining software, should we reconsider the abstractions we adopted primarily to make software development easier for humans?

## Why did we consider higher levels of abstraction?

### Developer experience and productivity

The history of programming is one of increasing layers of ideas being piled upon existing ideas. These layers have not always served the same purpose. Some hide implementation complexity, others make software development accessible to a broader population, while others allow developers to reuse established solutions.

Consider TCP/IP.

The standardisation of networking protocols allowed developers to build applications without having to implement the underlying mechanisms of network communication themselves. A developer making an HTTP request today does not need to concern themselves with packet ordering, retransmission or congestion control.

The complexity still exists, but it is delegated to another layer.

JavaScript represents a slightly different development.

Created by Brendan Eich in 1995, JavaScript was designed to make web pages dynamic and to be approachable to people without extensive programming experience. Developers could introduce interactivity into web pages without needing to understand the lower-level programming involved in browser implementations.

With the arrival of Node.js in 2009, JavaScript developers could extend their work beyond the browser and into server-side development. What followed was the growth of full-stack JavaScript, where developers could build entire applications within a familiar language and ecosystem.

Unlike TCP/IP, the significance here was not primarily the abstraction of implementation details. It was the reduction of specialised knowledge required to participate in another area of software development. Both developments improved developer productivity, but through different mechanisms.

### Reusing successful architectures

Increasing levels of abstraction also provided a framework for reusing established software designs. Opinionated frameworks such as Ruby on Rails allowed developers to adopt architectural conventions, established patterns and integrated tooling without having to make every decision independently. Rather than repeatedly solving problems around routing, persistence, validation and application structure, teams could concentrate on the business problems they were trying to solve.

Cross-platform frameworks such as React Native offered a similar benefit through implementation reuse. By sharing application logic and user interface code between iOS and Android, teams could reduce duplicated engineering effort and the need for separate platform-specific implementations.

These frameworks did not simply hide complexity. They encoded decisions and implementations that individual teams would otherwise have had to reproduce.

There is a common economic argument behind these developments: they reduced the amount of specialised knowledge, implementation effort or repeated decision-making required to deliver software. Businesses could build applications with smaller teams, shorten development cycles and direct more engineering effort towards capturing business value.

But these benefits came with trade-offs.

## The trade-off

These abstractions and frameworks came at a cost. By knowing less about the internals, developers could also become less familiar with the peculiarities of the platforms on which their software operated. Platform capabilities were sometimes exposed through incomplete interfaces, performance characteristics became harder to reason about, and debugging could require navigating several layers of indirection. The guarantees offered by the underlying platforms did not necessarily carry over to every abstraction built on top of them.

In some cases, frameworks explicitly accepted additional runtime overhead in exchange for improved developer experience. We can see attempts to recover some of these costs in performance-oriented implementations and architectures such as PyPy, TruffleRuby, React Native’s New Architecture and Nitro Modules. These technologies take different approaches, but they share an underlying motivation: retaining the productivity benefits of an abstraction while reducing some of its performance penalties.

Another dimension to the trade-offs was the silver bullet fallacy. Because frameworks lowered the barrier to entry, it became easier for technical nuance to be lost in the eagerness to capture business value.The famous Airbnb article on sunsetting React Nativecomes to mind. Airbnb did not conclude that React Native was fundamentally a bad framework. Its engineers found that the technical and organisational costs of maintaining React Native alongside their existing native applications outweighed the benefits they had expected.

This is an important distinction.

React Native remains a capable cross-platform framework. There are simply applications and engineering organisations for which adopting it may not be the most pragmatic long-term choice. Applications that depend heavily on platform-specific APIs, SDKs, native UI behaviour or low-level integrations may eventually require substantial amounts of platform-specific code.

In the extreme, a team might find itself maintaining two native implementations alongside a relatively small collection of shared React components. At that point, the abstraction has not necessarily eliminated the cost of native development. It may have introduced another layer of complexity that the team must maintain.

The question becomes whether the benefits of sharing code are still greater than the cost of maintaining the abstraction.

## An agent-driven world

If frameworks and increasing abstractions were partly a way to improve the experience of humans working with complex software systems, what use are they in an agent-driven development world?

For some teams, the answer seems to be considerably less than before. We are seeing examples of:

* Cross-platform applications being rewritten in Kotlin and Swift.
* Development tools and backend components being rewritten in Rust.
* Renewed interest in the performance differences between programming languages and runtimes.

Agents have reduced the human effort required to explore some of these alternatives. Previously, rewriting a substantial application in another programming language could require months or years of engineering effort, with uncertain returns.

Today, teams can use agents to explore implementations, build prototypes, migrate components and test architectural assumptions considerably faster. I find this development exciting. I admire software teams who have taken bets on agents. Agents appear to have compressed many of the intermediate stages involved in rewriting software. There are potentially significant benefits to doing this.

However, it remains to be seen whether some of these decisions will prove prudent in the long term. I think a few assumptions underpin the more aggressive approaches to agent-driven development:

* Agents will continue improving and become ubiquitous in software development.
* Agents will assume an increasing share of the implementation work previously performed by humans.
* The quality of agent-generated implementations, supported by appropriate verification, will eventually outweigh the advantages of human-friendly abstractions.

These assumptions are plausible, but they are not inevitable.

### Changing the consumer of abstraction

There is another dimension to Shopify’s decision that I find particularly interesting. Shopify may not be abandoning abstraction as much as changing its intended consumer. React Native provides an abstraction that allows human developers to share implementations across platforms.By moving towards native development supported by agents, Shopify is effectively betting that the cost of maintaining separate implementations with agents will be lower than the cost of maintaining a shared implementation through React Native.

This is especially interesting considering thatShopify has developed tooling such as Helix, an internal system designed to help agents rebuild its applications in Swift and Kotlin through small checkpoints and strict quality gates. Rather than eliminating complexity, Shopify is building infrastructure to make that complexity manageable by agents.

But this is also a bet on the future economics of agents.

It assumes that agents will continue to be capable, accessible and sufficiently inexpensive to justify the additional implementation and maintenance work that native development introduces. The cost of generating two implementations may be falling rapidly, but the cost of owning two implementations does not necessarily fall at the same rate. There are still platform differences to manage, regressions to investigate, architectural decisions to reconcile and changes that must remain consistent across implementations.

Agents may eventually become competent enough to manage much of this work. But if the cost of using them increases, their capabilities plateau, or maintaining their output requires substantial human intervention, the economics of the decision could look very different. Even falling inference costs would not necessarily settle the argument. The effort involved in verification, review, coordination and operating the infrastructure around agents also contributes to the total cost.

In that sense, Shopify is exchanging one form of dependency for another. Rather than depending on a cross-platform framework to minimise duplicated work, it is increasingly depending on agents and the infrastructure around them to make that duplication economically acceptable. That may prove to be a worthwhile trade-off. Native implementations might deliver sufficiently better performance, reliability or platform integration to justify the additional development costs.

But I think it is too early to regard this as an inevitable direction for software engineering.

There is also an interesting contrast with DHH’s argument. His enthusiasm for lower-level implementations does not necessarily translate into abandoning the conventions of Rails. Those conventions may become even more valuable when agents are responsible for producing much of the code.

Perhaps the next generation of abstractions will be less concerned with making implementation details accessible to humans and more concerned with making software systems predictable and verifiable for agents. In that world, the abstraction has not disappeared. Its intended consumer has changed.

## My educated guess

Agents have gained capabilities over such a short period that it almost seems foolhardy to predict against their continued advancement. A world in which agents perform the majority of software implementation is becoming increasingly plausible.

There is already evidence of an increase in software development activity, with more repositories, contributions and agent-assisted pull requests appearing on GitHub. GitHub’s 2026 Octoverse report found that by September 2026, more than 40% of pull requests began with an agent-generated first draft.

However, I am not convinced we have sufficient evidence of a corresponding improvement in software quality, stability or commercial success. There are several ways to measure the impact of agents on software development, and I think it is important not to conflate them.

The first isimplementation productivity: how quickly can a team produce functioning software? Agents appear to have made substantial progress here. Tasks that previously required considerable human effort can now be completed in a fraction of the time.

The second isengineering quality: how reliably does that software behave, how easily can it be maintained, and how well does it accommodate changes to its requirements?

This is harder to measure.

A successful implementation is not necessarily a good implementation. Code that passes its initial tests may introduce architectural inconsistencies, security vulnerabilities, operational complexity or maintenance costs that only become apparent over time.

These concerns are not unique to agent-generated code. Human developers introduce the same problems. But if agents substantially increase the volume of code being produced, the capacity to review, test and maintain that code must keep pace.

There is also a difference between evaluating individual changes and evaluating the cumulative effect of those changes on a software system. An agent might consistently produce changes that satisfy well-defined requirements while gradually introducing duplication, unnecessary dependencies or inconsistencies with the broader architecture. Metrics such as escaped defects, change failure rates, incident frequency and the time required to implement subsequent changes would tell us more about these effects than the volume of generated code alone.

The third dimension iseconomic value.

Are we producing software that is more useful, more reliable or cheaper to operate and maintain? Or are we simply producing more of it?

I suspect these distinctions will become increasingly important as agents take on a larger share of software development. If the cost of implementation continues to fall while the cost of verification, coordination and maintenance does not fall at a similar rate, we may discover that the bottleneck in software development has merely moved elsewhere.

This is particularly relevant to the argument for abandoning higher-level abstractions.

A framework such as Rails does more than save developers the effort of writing code. Its conventions also constrain the number of architectural decisions a team needs to make and provide a shared vocabulary for understanding the application.

Likewise, sharing implementations through React Native may introduce certain technical costs, but it also reduces the number of independent implementations whose behaviour must remain consistent. These are not guarantees of better software quality. They are trade-offs that need to be evaluated alongside the costs they introduce.

Agents can make it cheaper to produce separate implementations. Whether they can make those implementations equally cheap to verify, maintain and evolve is a different question.

### What does the available evidence tell us?

GitHub’s Octoversereport does not demonstrate a widespread migration towards lower-level or native programming languages. TypeScript, Python and JavaScript remain the leading languages by monthly contributors, with particularly strong absolute growth.

Other established languages, including C#, Java, Shell, PHP, Go, HCL and C++, continue to account for significant developer activity. Rust is an interesting exception. It recorded the fastest percentage growth among the languages tracked, at 162%, while approximately 40.4% of its merged pull requests showed detected AI involvement.

However, high agent involvement was not exclusive to Rust. TypeScript and Python recorded similarly high levels. This complicates the narrative that agents will necessarily encourage developers to abandon higher-level languages. At least for now, agents seem to be contributing to the growth of existing ecosystems rather than producing an obvious migration towards lower-level implementations.

Of course, GitHub language statistics are an imperfect measure of architectural decisions.

Growth in contributors does not tell us whether teams are replacing frameworks within existing applications, and the share of pull requests involving AI does not establish whether agents caused the adoption of a particular language.

We should also be careful about drawing conclusions from the most visible examples of successful rewrites. Teams that abandon migrations, or find that the costs outweigh the benefits, may be less inclined to publish detailed accounts of their experiences.

There are several hypotheses we could draw from the available evidence:

* Perhaps many developers have not yet recognised how agents could enable them to revisit abstractions they previously considered necessary.
* Perhaps agents are amplifying the existing popularity of programming languages, making established ecosystems even more attractive.
* Perhaps the enthusiasm for removing abstraction is premature, and the advantages of doing so become less compelling in mature codebases where maintainability, organisational knowledge and business continuity matter.

I suspect there is some truth in all three.

My inclination is that agents will make it easier to question architectural decisions that were previously too expensive to revisit. But I am less convinced that the natural consequence will be a wholesale retreat from higher-level abstractions.

Some abstractions exist because humans struggle with complexity. Others exist because they encode useful constraints, standardise behaviour or capture knowledge about a particular domain.

The former may lose some of their economic advantage as agents become more capable. The latter may become even more valuable.

And the economics of agents themselves remain an uncertainty. Today’s decisions to remove abstractions may create dependencies on agent capabilities and costs that will need to remain favourable over the lifetime of the software.

Perhaps the more interesting question is not whether agents will eliminate software abstractions, but which abstractions remain useful when the cost of implementation is no longer the dominant constraint.

We may be approaching a period where many of our long-held engineering trade-offs need to be reconsidered. I am not yet convinced we have enough evidence to know which ones will survive.

## Sign up to receive a weekly recap from thoughtbot

Your email address

 Subscribe
 

Looking for even more ways to stay connected?

RSS feed

Check out our feeds

## About thoughtbot

We've been helping engineering teams deliver exceptional products for over 20 years. Our designers, developers, and product managers work closely with teams to solve your toughest software challenges through collaborative design and development.Learn more about us.

 thoughtbot.com · © 2026 thoughtbot, inc.