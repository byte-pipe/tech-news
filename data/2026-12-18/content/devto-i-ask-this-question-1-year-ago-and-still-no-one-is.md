---
title: 'I ask this question 1 year ago and still no one is able to answer it: "We Automated Writing Code. But WHO Is Going to Understand the System?" - DEV Community'
url: https://dev.to/marcosomma/i-ask-this-question-1-year-ago-and-still-no-one-is-able-to-answer-it-we-automated-writing-code-4cgb
site_name: devto
content_file: devto-i-ask-this-question-1-year-ago-and-still-no-one-is
fetched_at: '2026-12-18T11:37:06.715816'
original_url: https://dev.to/marcosomma/i-ask-this-question-1-year-ago-and-still-no-one-is-able-to-answer-it-we-automated-writing-code-4cgb
author: marcosomma
date: '2026-12-15'
description: Some considerations after spending a few months keeping my mouth shut and observing the evolution of... Tagged with ai, architecture, discuss, softwareengineering.
tags: '#discuss, #ai, #architecture, #softwareengineering'
---

Explores hidden traps in AI-generated code bases

Some considerations after spending a few monthskeeping my mouth shut and observing the evolution of AI.

Lately, I decided to stay quiet for a while and observe what was happening in the AI ecosystem without feeling the irresistible need to throw my two cents into every discussion. Apparently, I have reached my limit.

What I have been observing is an enormous commercial effort to normalize the adoption of AI agents, an impressive proliferation of IT products whose usefulness I genuinely struggle to understand, and a growing tendency to treat every new foundation model release as a mandatory technological upgrade.

Meanwhile, developers are producing more software than ever, companies are reconsidering the size of their engineering departments, and everyone seems extremely excited about how little technical knowledge is now required to build something.

Which is probably the part that concerns me the most.Before someone categorizes me as another old-fashioned developer desperately defending his profession, let me share something.In the last six months, I have probably personally written around 10% of the code I delivered. So yes, I am very much part of the problem.

## The business of technological insecurity

One of the most successful commercial achievements of the AI industry has been establishing a relationship in people's minds between model capability and product quality.

A new model is released. It performs better on several benchmarks, demonstrates impressive reasoning capabilities, solves complicated mathematical problems and probably knows how to organize my children's birthday party better than I do.

Should I migrate my production systems to it? I have absolutely no idea. And neither do you, until you have tested it against your specific use cases.

I have already written about how switching an LLM is fundamentally different from upgrading a conventional software library. Yet I keep seeing model migrations being approached with approximately the same enthusiasm as runningnpm update.

Which, to be fair, has also destroyed a considerable number of perfectly functional applications.

One of the problems comes from how we perceive a cognitive task.

What we commonly describe as a single task is often a cluster of cognitive operations. A relatively simple prompt might require information extraction, contextual filtering, classification, logical reasoning, instruction adherence and structured output generation.

All of them competing for the attention of the same model within the same inference.

Now imagine migrating to a more capable model that performs significantly better at reasoning and information extraction but slightly worse at contextual filtering and instruction adherence.

Your overall evaluation score might even improve while the reliability of a business-critical operation deteriorates.

The more cognitive responsibilities you concentrate within a single inference, the harder it becomes to isolate these regressions and understand their consequences across the entire execution pipeline.

A model generates predictions. Changing the model changes the statistical behavior of a component of your system, potentially across multiple dimensions simultaneously.

This requires a considerably more sophisticated regression strategy than checking whether the new model successfully answers the same twenty questions you used during development.

There is, however, an enormous commercial advantage in convincing businesses that adopting the latest model is necessary to remain competitive.

The fear of being technologically obsolete is a fantastic subscription-based business model.

## The industrialization of unnecessary software

A while ago, I was approached by someone selling an API to identify and anonymize potentially sensitive information leaking into application logs.

My first reaction was quite simple.

Why the hell would I send you my potentially sensitive logs?

Of course, there are legitimate implementations of these services, including solutions that operate entirely within your infrastructure. And sensitive data detection can become a genuinely complicated engineering problem.

But I am increasingly encountering products that assume I have very little understanding of the problem they are trying to solve for me.

As a developer, I should have a reasonably clear understanding of what information my application processes, where it travels, what can end up in my logs and which combinations of otherwise harmless information might become sensitive within my business context.

A generic anonymization service might correctly identify an email address while completely ignoring an internal reference that allows someone to reconstruct a customer's financial history.

How would I evaluate that product if I didn't already understand those risks?

The same consideration applies to the current obsession with collecting and selling datasets.

Everyone seems to be collecting data. Apparently, we are preparing for a very long winter.

I see considerably less enthusiasm around understanding data variations, sampling biases, semantic consistency, historical changes, normalization across different sources and the consequences of transforming that information throughout its lifecycle.

Two datasets can contain a field calledcustomer_status, use exactly the same data type and even share the same possible values while representing two completely different business concepts.

Good luck discovering that after your AI system has started making decisions based on both.

I have absolutely no intention of building every component of my infrastructure internally. I enjoy sleeping occasionally.

But when I evaluate a third-party product, I want to understand my requirements well enough to stress it, expose its limitations, reproduce edge cases and determine whether its behavior is compatible with my business.

And when data represents a fundamental asset of my product, I want to retain control over its ingestion, migrations, transformations, projections and validation, regardless of who provides the underlying infrastructure.

What I find particularly amusing is the possibility that vibe coding is creating an entirely new economy.

We use AI to build applications we don't fully understand, then purchase AI-powered services to solve problems introduced by applications we don't fully understand.

Somewhere in the middle, another startup raises ten million dollars.

## Please, let agents make decisions

There is a considerable effort across the industry to make creating an AI agent as accessible as writing a few paragraphs in natural language.

I think accessibility is a good thing. I also think agent autonomy is one of the most interesting concepts we are currently exploring in software engineering.

Where I disagree with much of the current narrative is where we should establish the boundaries of that autonomy.

Personally, I am perfectly comfortable allowing an agent to make decisions.

I am considerably less comfortable allowing it to decide whether its own decisions are acceptable and immediately execute them.

Imagine a relatively simple architecture in which Agent A analyzes a situation and emits a decision signal. Agent B independently evaluates that decision against available evidence, business constraints and validation rules. Agent C is responsible for executing the approved operation within a restricted set of permissions.

Each component has its own responsibilities, evaluation criteria, operational boundaries and failure conditions.

And before someone enthusiastically starts implementing three different LLM calls, Agent B might be a deterministic validation engine and Agent C might be thirty lines of Python.

They will survive without a personality, a backstory and a motivational prompt.

The important architectural consideration is that decision-making, validation and execution become independently governable operations.

If an agent decides that a customer should receive a refund, I can allow it considerable freedom in understanding the circumstances, interpreting the customer's communication and evaluating the available options.

Checking whether the refund exceeds the original transaction amount, whether it has already been processed, whether the account is eligible and whether the operation is authorized can happen through conventional software.

I would rather avoid spending tokens asking a language model whether 150 is greater than 100.

We solved that particular problem quite some time ago.

Agents become considerably more interesting to me when they are deeply embedded within execution pipelines that provide observable intermediate states, deterministic constraints, explicit failure handling and independently verifiable outcomes.

A prompt describing how an agent should behave expresses an intention. An execution boundary determines what the agent can actually do.

There is a rather important engineering difference between the two.

## We compressed the teams. What happened to the complexity?

Software engineering has always been complicated.

This is one of the reasons we organize engineering departments into teams and squads, distribute responsibilities across bounded domains and establish interfaces between components.

A team responsible for payments develops a detailed understanding of payment processing. Another team handles identity management. Another maintains the data infrastructure. They operate with a certain degree of autonomy while contributing to a larger system.

This organizational structure also distributes the cognitive effort required to understand and maintain that system.

Today, a single developer equipped with AI can potentially deliver functionality that previously required contributions from three or four different squads.

Fantastic.

Where did the complexity go?

Some of it has genuinely been reduced through better tooling, automation and abstraction. A considerable portion, however, has simply been transferred to the person responsible for coordinating all that generated software.

The database still has consistency requirements. Distributed operations still fail halfway through execution. Authentication still interacts with authorization. Business rules still change. Historical data still needs migrations. An apparently innocent modification to an event payload can still ruin someone's Friday afternoon.

The fact that I can generate all these components within a few hours has very little influence on the number of relationships between them.

We are increasing our capacity to produce software at a speed that I seriously doubt we are matching with our capacity to understand it.

And this is where I see one of the biggest differences between a developer using AI and a vibe coder.

Both might generate exactly the same amount of code.

One has a mental representation of the system, understands the responsibilities of its components, anticipates their interactions and has an idea of what could go wrong before asking AI to implement anything.

The other progressively discovers what application they are building by looking at what the AI has produced.

Admittedly, the second approach sounds considerably more adventurous.

## I am currently spending twenty years of experience

Going back to my initial confession, I personally wrote approximately 10% of the code I delivered over the last six months.

Despite that, I have a fairly detailed mental representation of how the systems I work on operate, how their components interact and where their architectural weaknesses are likely to emerge.

I can delegate implementation because I spent roughly twenty years implementing things myself.

I have designed terrible architectures. I have introduced unnecessary abstractions. I have optimized things that didn't need optimization. I have spent entire days debugging problems that eventually turned out to be caused by a decision I made six months earlier while feeling particularly intelligent.

All these experiences contributed to developing my engineering judgment.

Today, when an AI assistant proposes an implementation, I can often recognize a problematic architectural decision before running the code because I have already experienced some variation of its consequences.

My concern is how someone entering this profession today will acquire that capability.

When a junior developer spends two days investigating a concurrency issue, the company might perceive those two days as an inefficient use of resources. From a learning perspective, those two days might permanently change how that developer designs asynchronous systems.

If AI resolves the issue in thirty seconds, we have achieved an impressive productivity improvement.

What happened to the learning opportunity?

Of course, AI can also be an extraordinary educational tool. A curious developer now has access to explanations, alternative implementations, architectural discussions and experimentation opportunities that would have been unimaginable when I started.

But acquiring engineering judgment still requires actively engaging with complexity, making predictions, testing assumptions and understanding the consequences of being wrong.

And I am increasingly concerned that the commercial pressure to deliver faster is progressively removing the space in which developers can acquire those capabilities.

We might be consuming accumulated engineering experience at a considerably higher rate than we are producing it.

## Knowing when AI is completely unnecessary

Another fascinating consequence of the current trend is our growing enthusiasm for using probabilistic systems to solve deterministic problems.

I have seen proposed AI architectures involving multiple agents, recursive reasoning loops and extensive context management to accomplish operations that could comfortably be handled by a SQL query and a couple of conditional statements.

Somewhere, a database administrator is crying.

One of the most interesting responsibilities of a modern software engineer is deciding which computational mechanism should handle each part of a problem.

A language model might be particularly effective at interpreting unstructured information. A specialized predictive model might perform better at estimating a particular outcome. A symbolic solver might handle logical constraints. A conventional algorithm might perform a mathematical operation with predictable accuracy, negligible cost and considerably lower latency.

And sometimes anifstatement is still a remarkable piece of technology.

This is also one of the fundamental ideas behind my work on OrKa and, more generally, my interest in cognitive architectures.

I have spent considerable time exploring the possibility that increasingly capable intelligent systems might emerge from the dynamic organization of specialized cognitive components, each operating within its own area of competence.

From that perspective, using the most powerful available general-purpose model for every operation is a rather unimaginative approach to artificial intelligence.

Understanding how to decompose a problem, distribute cognitive responsibilities, select appropriate computational mechanisms and evaluate their collective behavior is where a considerable part of engineering value will reside.

## So, what is left of software engineering?

Probably more than we think.

My professional activity is progressively moving towards planning, system design, establishing standards, defining contracts, building evaluation strategies, understanding data and validating the interactions between components.

Writing code occupies a considerably smaller percentage of my working day.

Thinking about the consequences of that code occupies a considerably larger one.

And honestly, I quite like this evolution of my profession.

What I struggle with is the narrative that reducing the effort required to implement software automatically reduces the expertise required to engineer it.

If anything, the ability to generate enormous amounts of interconnected software in a relatively short period makes system thinking, architectural judgment and independent validation even more valuable.

I expect the ability to imagine a system before building it, understand its complexity while building it and predict the consequences of modifying it to become one of the most important differentiating skills in our profession.

Possibly also one of the most difficult to acquire in an environment increasingly optimized to avoid the experiences through which we traditionally developed it.

I can afford to delegate most of my implementation because I spent twenty years learning what I am delegating.

I am genuinely curious about how we intend to give the next generation of developers the same opportunity.

We are getting remarkably good at generating software.

I am still waiting to see how we plan to generate software engineers.

Submit

Preview

Dismiss

 View full discussion (25 comments)
 

Some comments may only be visible to logged-in visitors.Sign into view all comments.