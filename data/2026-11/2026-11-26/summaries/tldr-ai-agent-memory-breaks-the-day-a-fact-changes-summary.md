---
title: AI Agent Memory Breaks the Day a Fact Changes
url: https://thetshaped.dev/p/7-decisions-that-make-ai-agent-memory
date: 2026-11-26
site: tldr
model: llama3.2:1b
summarized_at: 2026-11-26T06:11:32.992209
---

# AI Agent Memory Breaks the Day a Fact Changes

# AI Agent Memory Breaks the Day a Fact Changes

## Key Points

* AI agents retain memories of previous interactions and can make decisions based on those memories.
* To improve agent memory, engineers can implement strategies such as storing facts as durable data, filtering search results, and reranking retrieved results.
* These strategies are essential for maintaining the integrity and relevance of an agent's memory.

## The Traveler's Experience

* A traveler initially prefers window seats on long flights, but later switches to aisle seats.
* The agent books her a window seat in October, but the traveler wants an aisle seat.
* The agent's memory remains unchanged, even though the traveler's preference has changed.

## Seven Decisions to Improve Agent Memory

1. **Store facts, not transcripts**: Keep the two memories separate and do not search for the same fact at the same time.
2. **Scope every search before you rank**: Filter search results before ranking to ensure relevance.
3. **Search two ways, then rerank**: Run both search methods and rerank the top results for more accurate answers.

## Implementing These Strategies

* Store facts in a database as durable data.
* Implement filters to exclude similar searches and irrelevant results.
* Use ranking algorithms to prioritize relevant results.
* Implement reranking to improve the accuracy of retrieved results.

## Challenges and Limitations

* Vector and embedding weaknesses in indexing systems can be exploited by attackers.
* Reciprocal rank fusion (RRF) can be slower than reranking.
* Measuring the effectiveness of these strategies on real-world data requires careful experimentation and evaluation.