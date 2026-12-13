---
title: A `fork(2)` in the road: Regimented stability versus relentless progress — brandur.org
url: https://brandur.org/fragments/fork-in-the-road
date: 2026-11-30
site: tldr
model: llama3.2:1b
summarized_at: 2026-11-30T06:09:06.680667
---

# A `fork(2)` in the road: Regimented stability versus relentless progress — brandur.org

**A `fork(2)` in the Road: Regimented Stability versus Relentless Progress**

* The current state of databases, particularly Postgres and SQLite, has significant structural problems that hinder their ability to adapt to the evolving landscape of large language models (LLMs).
* Postgres' once-per-year release cycle and reliance on consensus-driven decision-making make it challenging to respond quickly to changing user needs.
* In contrast, SQLite has a small development team and adheres to a rigorous testing suite, but its development is not observably faster than the previous year.
* MySQL continues to exist under Oracle's stewardship, but its existence is marked by stagnation and difficulty in attracting a user base from post-2010 onwards.
* There is potential for a new database to emerge that can adapt to the needs of large language models, but it must prioritize core team size, support for rare platforms (arm64 and amd64), and rapid release cycles.
* The new database should focus on thoroughly testing its features and resolving major issues before adoption, rather than relying on manual QA testing and manual testing.
* The main advantages of a new database would include:
    * A core team of 1-2 people with the ability to take decisive action
    * Rolling releases with features appearing in weeks, not years
    * Thoroughly tested and regression-protected code
    * A focus on resolving major issues and bugs
    * Built-in support for high availability (HA) and multi-master capabilities
* In contrast, Postgres and SQLite have significant limitations that make them less suitable for large language models:
    * Inertia and stability can hinder their ability to adapt to changing user needs
    * Decision-making is often done by consensus, leading to slow and difficult-to-implement changes
    * The lack of a large development team and outside contributors makes it challenging to innovate and improve