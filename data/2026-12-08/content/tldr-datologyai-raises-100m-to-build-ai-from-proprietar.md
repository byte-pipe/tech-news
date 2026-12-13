---
title: DatologyAI Raises $100M to Build AI from Proprietary Data
url: https://www.datologyai.com/blog/announcing-our-series-b-to-enable-every-enterprise-to-build-frontier-level-ai-from-its-own-data
site_name: tldr
content_file: tldr-datologyai-raises-100m-to-build-ai-from-proprietar
fetched_at: '2026-12-08T07:07:26.791479'
original_url: https://www.datologyai.com/blog/announcing-our-series-b-to-enable-every-enterprise-to-build-frontier-level-ai-from-its-own-data
date: '2026-12-08'
description: DatologyAI raises a $100M Series B at a $1B valuation to help companies turn proprietary data into specialized AI models they own.
tags:
- tldr
---

Company Updates
6 min read
December 2026

# Announcing our Series B to enable every enterprise to build frontier-level AI from its own data

Written by Ari Morcos

Today, I'm excited to announce our $100 million Series B at a $1 billion valuation, co-led by Bain Capital Ventures and New Enterprise Associates. Battery Ventures and HRT Ventures joined as new investors, alongside returning investors Amplify Partners, Felicis, and Radical Ventures.

We founded DatologyAI to help organizations turn their proprietary data and expertise into highly capable models they can own. With this funding, we're scaling our research, technology, and team to make that possible, so more organizations can build AI around what makes them unique, rather than depend on intelligence built by someone else.

## Companies are renting intelligence they can't own

Frontier models have made powerful AI accessible to almost any team. But access through an API isn't ownership. Companies that rely on hosted models remain dependent on someone else's pricing, product roadmap, and model availability. Some providers are also expanding into enterprise applications that compete directly with their customers.

Open models offer a different path. Companies have access to the weights, can run models on their own infrastructure, and can adapt them to their needs without depending on an API provider's pricing, capacity, or product decisions. They can continue adapting and improving those models as their needs evolve, rather than being locked into a provider's release cycle.

But having access to a model and the data to train it is only the starting point. Many companies use retrieval-augmented generation (RAG) to give models access to proprietary information at inference time, but this doesn't embed that knowledge in the model itself. Fine-tuning can go further, but what a model learns depends heavily on the quality and composition of its training data. Understanding how to curate that data is what makes it possible to turn proprietary knowledge and expertise into capabilities that are part of the model itself.

## Why ownership has been out of reach

For years, the prevailing narrative in AI has been that building truly capable models requires hundreds of millions of dollars, specialized infrastructure, and research teams that only the largest labs can assemble. The implication is that everyone else has little choice but to rent intelligence from those who can afford to build it.

We started DatologyAI with a different hypothesis. While the industry focused on scaling compute, we saw a much deeper opportunity in understanding how data shapes what models learn. The composition of a training dataset has an enormous influence on the capabilities a model develops, yet it's been relatively underexplored. The same compute can produce vastly different results depending on what a model learns from. Understanding this relationship makes it possible to build significantly more capable models with far less compute.

## Better data as a compute multiplier

That hypothesis led us to build a research and engineering organization focused on one question: how do you extract the maximum possible intelligence from every training example and every unit of compute?

This takes more than filtering low-quality examples or removing duplicates. It means understanding which data teaches a model the capabilities it needs, calibrating the right mix, generating synthetic data to fill gaps, and bringing it together into a training dataset that drives better performance.

This research builds on work I began before founding DatologyAI. In 2022, I coauthoredBeyond Neural Scaling Laws, which explored how the data used to train models shapes their performance and challenged conventional assumptions about scaling. Since then, we've expanded this research across language and vision-language models, including our recent work on20/20 Vision Language Models, demonstrating how better data alone can substantially improve model capabilities while reducing compute requirements. We've translated these discoveries into hundreds of thousands of experiments and built the infrastructure to study and process data at petabyte scale, includingDataSmith, our autonomous data research system.

In our latest publicbenchmark, models trained on Datology-curated data matched the performance of our strongest open-data baseline with6x less pretraining compute. The baseline was deliberately strong: a hand-built mixture of 39 leading publicly curated datasets. We used the same data sources and training setup; the difference was our curation. Separately, our fully post-trained 30B-A3B model scored 46.8% across 25 benchmarks, compared with 37.7% for the baseline.

This is what makes Datology different. While much of the industry focuses on sourcing or selling more data, we're focused on the underlying science of how training data shapes model capability. We want to understand how to get the most out of every training example and every unit of compute, and translate those discoveries into fundamentally better models.

## Bringing the science of data into model building

We builtDatology Curation Studioto bring this research into the workflows of model-building teams.

Curation Studio is our data refinery: a configurable platform that applies our research to public, proprietary, and licensed data through four stages:Clean, Calibrate, Create, and Compose. The result is optimized training data tailored to a model's objectives, including synthetic data grounded in high-quality source material.

It runs entirely within each customer's private environment, with automated pipelines configured by their team. Their data stays in their environment, and they retain full ownership of the models they build.

## Turning proprietary data into competitive advantage

Today, we're working with some of the world's largest technology companies, including global platforms that serve billions of users, leading financial institutions, and ambitious AI builders such as Thomson Reuters, Hudson River Trading, Unconventional AI, and Deepgram. While their businesses and goals differ, they share a common ambition: turning their proprietary data and expertise into intelligence they can own.

Thomson Reutersis one example of what's possible. The company set out to turn decades of legal and news content and expertise into a model it could own and develop for professional workflows. We partnered with their AI research team to curate the training data for Thomson-1, the company's first fully owned frontier language model.

In blind expert evaluations on complex legal tasks, Thomson-1 was preferred over GPT-5.6 Sol by57% to 33%. On legal agentic tasks, it delivered comparable performance at roughly100x lower cost per task. The final training run cost approximately$450,000in GPU compute and was completed by a team of fewer than three dozen people.

The result is a highly capable model grounded in Thomson Reuters' own expertise, with control over how it's developed and deployed.

## What comes next

This funding allows us to accelerate the research and engineering behind the platform. We'll invest in increasing the scale and pace of our experiments, extend our work into new modalities, and connect data curation more directly to model training and evaluation.

We're also growing our research, engineering, product, and go-to-market teams. We're looking for people who want to work on one of the hardest and most consequential problems in AI: understanding how data shapes model capability. If that sounds exciting,come build with us →.

To our team, customers, partners, and investors: thank you for being part of this journey. In just three years, we've gone from exploring a largely overlooked area of AI research to building technology that is changing how leading teams train models. I'm proud of how far we've come and look forward to working with more teams to put this research to work.

Building a model your company can own?

Talk to our team →

Share this post

## Learn more

Read all Posts
 
Research Updates
18 Aug, 2025

### BeyondWeb: Lessons from Scaling Synthetic Data for Trillion-scale Pretraining

Customer Case Studies
09 Apr, 2026

### Thomson Reuters Partners with DatologyAI to Break Through the Post-training Ceiling

Labs
18 Mar, 2026

### The Finetuner's Fallacy: When to Pretrain with Your Finetuning Data

Read all Posts
 

## Ready for better data?

Let’s make models better through better data, automatically.

Book a Call