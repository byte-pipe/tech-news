---
title: 3 things to protect when agents are writing disposable code—Martian Chronicles, Evil Martians’ team blog
url: https://evilmartians.com/chronicles/3-things-to-protect-when-agents-are-writing-disposable-code
site_name: tldr
content_file: tldr-3-things-to-protect-when-agents-are-writing-dispos
fetched_at: '2026-12-10T06:50:08.767535'
original_url: https://evilmartians.com/chronicles/3-things-to-protect-when-agents-are-writing-disposable-code
author: Varya Nekhina, Andrew Kozin and Travis Turner
date: '2026-12-10'
published_date: '2026-12-09'
description: 'What happens when writing code becomes cheaper than controlling its quality? We explore three dimensions of disposable code: space, state, and time.'
tags:
- tldr
---

# 3 things to protect when agents are writing disposable code

December 9, 2026
SKILL available
Blog post by Varya Nekhina, Andrew Kozin and Travis Turner

## Topics

* AI
* Rails
* AI-built apps
* Ruby on Rails
* Coding agent training
* Coding agent benchmarks
* Agentic development
* PostgreSQL
* Varya NekhinaAccount Manager
* Andrew KozinBackend Engineer
* Travis TurnerTech Editor

For years, we’ve been getting better at writing code that’s easy to maintain. Butwhat if maintaining code is no longer always worth the effort? When a startup approached us for help improving the quality of its agent-written code, we arrived at a counterintuitive recommendation: perhaps they should worry less about the quality of their code …and more about their ability to throw it away.

The founders of an early-stage startup we worked with had built an impressive system of coding agents. Almost all the code for their product (a platform for collectors) was written by these agents, and changes went to production without human review. And this was by design.

Thus, they came to us with a familiar request:help us improve the quality of our code.

The problem, a now familiar case in the industry, was that their agents were producing code faster than humans could meaningfully review it. In fact, introducing comprehensive code review would undo much of what they’d achieved with their agentic setup. Better prompts, tooling, and review agents could help, but none could guarantee that code quality would hold up as patches accumulated.

So, instead of figuring out how to keep the codebase in good shape indefinitely,we started exploring what it would take to live with code that gets messier over time.

For engineers who’d spent years helping teams avoid precisely this situation, this was an uncomfortable proposition.

## Never rewrite from scratch. Or should you?

For years, we’ve advised against rewriting working software from scratch, and for good reason: existing code embodies accumulated knowledge, business decisions, and hard-won fixes for edge cases. But there’s an economic assumption behind this advice. Writing code and reviewing it have comparable costs, so investing in quality early is cheaper than dealing with the consequences later.

With agents, this balance can shift dramatically.An implementation might take minutes to generate and hours to thoroughly review. Even accounting for the additional cost of fixing problems late, rewriting an implementation may cost less than continuously reviewing and maintaining it.

This doesn’t mean we should start rewriting entire production applications on a whim. Reproducing correct behavior is more involved than generating code. But what if we could replace individual components whenever their implementations became too painful to work with?

Deleting code is easy. Deleting its consequences is considerably harder. Other components start depending on it, it creates persistent data, and subsequent changes are built on top of it.

We found it useful to think about these consequences in three dimensions:

1. Space:Can we replace a component without rewriting the rest of the application?
2. State:Can we replace an implementation without compromising the data it has produced?
3. Time:Can we undo yesterday’s decision without undoing everything we’ve done since?

These are the three areas where we can concentrate our limited capacity for quality control.

## Not all technical debt is created equal

Once we accept that some implementations will eventually need replacing, we can distinguish between technical debt that disappears with the code and technical debt that survives its replacement:

* We can live with duplicated logic, awkward abstractions, unidiomatic Ruby, or a service object that’s difficult to extend. (These problems might disappear entirely in the next rewrite.)
* Cross-module coupling, leaky interfaces, unenforced data invariants, and changes that are difficult to reverse are a different story: they make the rewrite itself more expensive.
* Security, correctness, and acceptable performance aren’t negotiable. But keeping every implementation maintainable? That’s an investment we can reconsider.

To see how this works in practice, let’s use an illustrative feature for a collector platform: the ability to reserve an item.

## 1. Space: make your spaghetti removable

The application we worked on was already divided into Rails engines. Unfortunately, the separation was mostly formal; engines accessed each other’s models, dependencies went in both directions, and removing one engine would have affected several others. Imagine taking a pot of spaghetti and distributing it across several plates without cutting any of the strands. Technically, you’ve partitioned your spaghetti. (Good luck taking one of those plates away.)

Ordinarily, we’d want to untangle the spaghetti itself. But given the rate at which the agents were generating code, we couldn’t reasonably expect to keep doing that. What wecould dodo was concentrate on the connections between the plates. There’s a useful property of well-encapsulated components:their public surface is much smaller than their implementation.We might not have enough human attention to control the entire volume of code, but we stand a better chance of controlling its interfaces.

### Reduce the API surface

Say we’re introducing a Reservations engine into an application that already has a Catalog engine. An agent implementing the feature might write something like this:

item = 
Catalog
::
Item
.
find
(item_id)

raise
 ItemNotReservable
 unless
 item.
reservable?

Reservation
.
create!
(
item_id:
 item.
id
, 
user_id:
)

It works, it’s reasonably idiomatic Ruby. And it exposes another engine’s internals.

An Active Record model is a particularly generous public API, whether we intended it to be one or not. Other engines can start depending on its attributes, associations, scopes, and methods—all things we’ll have to account for when rewriting Catalog. Instead, let’s reduce the API surface:

raise
 ItemNotReservable
 unless
 Catalog
.
reservable?
(
item_id:
)

Reservation
.
create!
(
item_id:
, 
user_id:
)

Reservations no longer needs to know how Catalog represents its items internally. We’re free to reorganize or replace that implementation, provided that its public contract and relevant data dependencies continue to hold.

This is familiar modular design with a slightly different motivation: we’re introducing an interface not to make maintaining an implementation easier, but to make maintaining it optional.

On our project, we concentrated on four rules:

* Don’t share models across engines.Keep Active Record models behind public interfaces.
* Don’t leak persistence details.Exchange identifiers, values, and explicitly defined results instead of internal records.
* Give third-party integrations a single owner.Keep the knowledge of an external service in one place.
* Avoid circular dependencies.Make it possible to replace components independently.

Notice that the spaghetti inside each plate hasn’t become any less tangled. And that’s fine.

### Boundaries aren’t just about modules

The same principle applies to the layers within an application. Imagine an agent implementing a background job that sends a reservation reminder:

ReservationReminderJob
.
perform_later
(request.
params
)

Convenient! But now a background job depends on the structure of an HTTP request. Changing the controller’s parameters could break a job running hours later. Instead, once the controller has identified and authorized access to the reservation:

ReservationReminderJob
.
perform_later
(reservation.
id
)

The job can define its own contract without knowing anything about the HTTP interface.

Controlling the direction of dependencies between layers is one of the principles described by our fellow Martian Vladimir Dementyev inLayered Design for Ruby on Rails Applications. We’ve also packaged this knowledge into an agent skill,layered-rails, which helps agents apply these principles when writing and reviewing code.

But instructing agents to respect architectural boundaries doesn’t guarantee that they’ll do so. Where possible, turn architectural requirements into executable rules.

ArchSpeclets us describe components, layers, and dependency restrictions and check them in CI.Packwerkis another useful tool for enforcing boundaries between Ruby packages.

These tools won’t tell us whether an implementation is good. They can help us preserve the properties that make a bad implementation replaceable.

### Establish your levels of slop tolerance

If we can’t review all the code, which code should we review? Rather than applying a uniform review policy to the entire repository, we can establish different levels of slop tolerance:

* Free rein.Experimental functionality where agents can work autonomously, subject to automated checks.
* Trust, but verify.Established product functionality where automated checks, agent reviews, and selective human reviews are appropriate.
* Human territory.Public interfaces and database migrations that require human approval.
* Handle with care.Authentication, authorization, and other high-risk functionality that warrants strict human review and comprehensive automated verification.

We can even have different policies within a single engine: let agents freely rewrite its internals, but require a human to approve changes to its public interface. GitHub’sCODEOWNERS, combined with required code owner reviews and appropriate repository protection settings, offers one way to implement this:

# Public contracts

/engines/reservations/app/public/ @architecture-team

# Critical functionality

/engines/authentication/ @core-team

# Persistent state

/db/migrate/ @database-team

/db/structure.sql @database-team

# Architectural rules

/Archspec.rb @architecture-team

/.github/ @core-team

The exact configuration will depend on your repository and GitHub plan. The principle, however, is independent of the tooling:not every line of code deserves the same review budget.

## 2. State: your data didn’t sign up to be disposable

We isolate our Reservations engine. A few weeks pass, patches accumulate, and we’d rather generate a new implementation than continue working with the old one. So, the old code goes poof. But the reservations our users have already made don’t.

Consider this business rule: an item can have only one active reservation at a time. A conventional Rails implementation might express that using a model validation:

class
 Reservation
 < 
ApplicationRecord

 validates 
:item_id
,

 uniqueness:
 {

 conditions:
 ->
 { 
where
(
released_at:
 nil
) }

 },

 if:
 ->
 { released_at.
nil?
 }

end

Apart from the familiar concurrency problems with application-level uniqueness validations, there’s another issue, because the rule lives in the implementation we’re planning to throw away. The next agent might reproduce it correctly …or it might forget about it. Rather than repeatedly verifying that every implementation respects the invariant, let’s enforce it in PostgreSQL using a partial unique index:

CREATE
 UNIQUE INDEX
 one_active_reservation_per_item

ON
 reservations (item_id)

WHERE
 released_at 
IS
 NULL
;

With a non-nullableitem_id, PostgreSQL will reject conflicting active reservations regardless of which implementation is writing them. We can retain the application-level validation for better user feedback, but it no longer carries sole responsibility for data integrity. All the engines in the application we worked on shared a PostgreSQL database. Relying on shared models and validators to keep that data consistent would have reintroduced the dependencies we were trying to eliminate.

So, we proposed making greater use of the database’s own capabilities:

* Proper types and non-null constraints.
* Check constraints and unique indexes.
* Composite foreign keys.
* Triggers and stored functions where declarative constraints aren’t sufficient.
* Views for controlled read access.

Think of database constraints as a contract between generations of your application. A new implementation can inherit the guarantees of the previous one without inheriting its code.

### What if the schema itself needs throwing away?

An agent can produce a terrible database schema just as easily as it can produce a terrible Rails model. There’s no reason to preserve either indefinitely. Suppose we discover that reservations shouldn’t belong to individual items but to groups of interchangeable items. In this case, we should absolutely revisit the schema.

However, generating a new implementation won’t tell us what to do with existing reservations. We still need to decide how to transform the data, which invariants apply, and how to transition between application versions. The point here is not that schemas are sacred. Rather, it’s this: changing persistent state involves work that we can’t eliminate simply by making code generation cheaper. This is where we’d rather spend our review budget.

## 3. Time: undo a feature, not an entire week

Relinquishing comprehensive quality control also means accepting that defects will reach production, and that we might not discover them immediately. For instance, an inefficient query might only become a problem once a table reaches a certain size. Or, a concurrency bug might remain invisible until enough users start performing the same operation simultaneously.

And meanwhile, the agents keep writing code.

Imagine this:

1. On Monday, we introduce item reservations (change A).
2. On Tuesday, we improve catalog search (B).
3. On Wednesday, we redesign the item pages (C).
4. On Friday, we discover a critical problem with reservations.

Rolling back to Sunday’s release means losing three changes instead of one.Can we get rid of A while keeping B and C?Space is about dependencies between components. Time is about dependencies between changes. Both determine how much unrelated work we’ll have to throw away when something goes wrong.

### Give changes an escape hatch

For our Reservations feature, we’d want to be able to:

* Disable it independently.Use a feature flag to stop accepting new reservations without taking the rest of the application offline.
* Remove it independently.Don’t bundle its implementation with unrelated refactorings and features.
* Keep the database compatible.Use backward-compatible migrations where possible, so we don’t have to reverse a schema change just to revert application code.
* Detect problems early.Add feature-specific metrics and roll out changes gradually.

The work we’ve done in the previous two dimensions pays off here. An isolated component with independently enforced data invariants is a much better candidate for selective removal.

### Practice reverting an older change

Try this exercise in a staging environment: deploy change A, deploy change B, and then revert A.

git
 revert
 SHA_OF_A

Run your tests and deploy the resulting revision. Now ask:

* Does B still work?
* Can the application operate with the current database schema?
* What happens to the data A has already produced?
* What happens to its pending background jobs and external side effects?

A successful Git revert doesn’t necessarily mean we’ve successfully reverted a feature. Existing reservations might require follow-up, scheduled reminders might need to be canceled, and some external effects might require compensation.

In any case, if we can no longer afford to prevent every defect before release, we need to invest in our ability to recover from defects after release.

## Making peace with bad code

Many of us have spentyearsexplaining why teams should invest in quality early, avoid accumulating technical debt, and resist the temptation to rewrite things from scratch. Those lessons didn’t suddenly become obsolete. But the economics behind them are changing, and if we insist on retaining the same level of control over implementation quality, we risk becoming the bottleneck that agentic development was supposed to remove.

Admittedly, this might be a temporary phenomenon. To that end, if the cost of running capable coding agents increases substantially, or automated verification becomes much more effective, the balance could shift again. But for now, in contexts where generating an implementation is considerably cheaper than thoroughly reviewing it, we can concentrate our engineering effort on a smaller set of things: the boundaries that contain the code, the invariants that protect its data, and the mechanisms that let us undo its effects.

The code itself may still get worse, and some of it will eventually need to be thrown away. Perhaps that’s something we should learn to be okay with. To put it another way: we used to spend a great deal of engineering effort making sure we wouldn’t have to rewrite our code. Now, it might make more sense to spend some of that effort making sure wecan.