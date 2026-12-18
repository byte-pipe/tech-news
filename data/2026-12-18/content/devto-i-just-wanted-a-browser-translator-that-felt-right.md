---
title: I Just Wanted a Browser Translator That Felt Right ☕ - DEV Community
url: https://dev.to/thethirdcup/i-just-wanted-a-browser-translator-that-felt-right-4dki
site_name: devto
content_file: devto-i-just-wanted-a-browser-translator-that-felt-right
fetched_at: '2026-12-18T11:37:06.252927'
original_url: https://dev.to/thethirdcup/i-just-wanted-a-browser-translator-that-felt-right-4dki
author: xulingfeng
date: '2026-12-14'
description: An AI did most of the coding. I brought the ideas, tried each version, and kept asking for one more... Tagged with discuss, ai, programming, testing.
tags: '#discuss, #ai, #programming, #testing'
---

Built using AI alongside Discord experiments

An AI did most of the coding. I brought the ideas, tried each version, and kept asking for one more tweak.

Recently, with Workbuddy doing most of the coding, I put together a browser translation extension calledLocal Translator.

It's now at v1.5.0, with full-page translation, bilingual display, Chinese-only mode, text selection, right-click translation, keyboard shortcuts, and a hybrid engine that combines on-device translation with cloud-based LLMs.

Quite a few things for a little personal project, right?

But honestly, I didn't plan any of this.

I didn't sit down with a detailed requirements document or a big product idea. I just had a sudden thought: wouldn't it be nice to have a browser translator that worked the way I wanted?

So I started tinkering with Workbuddy.

## ☕ It Actually Started with Discord Translation

Before working on the browser extension, I'd already spent some time messing around with Discord translation.

I tried Vencord and BabelChat, played with local models through Ollama, and switched between different models and API proxies.

It wasn't always smooth.

Chinese internet slang didn't always come out naturally. At one point, I even caught the model translating "you" as "I". That took some prompt adjustments and a model change to sort out.

Discord updates brought another headache. Sometimes they broke the plugin injection, and I'd have to set things up all over again. 😅

After all that experimenting, I had a better idea of what I wanted from a translation tool. Good translations were only part of it. I also cared about how easy it was to configure, how requests were handled, and whether the tool itself got in the way.

Eventually, I started thinking about translating webpages.

## 📖 I Just Wanted Reading DEV to Be a Little Easier

I spend quite a bit of time on DEV, reading posts, going through comments, and joining discussions.

The browser's built-in translation does the job, but I sometimes find the wording a little mechanical. And the way translated content appears on a page isn't always what I'd prefer.

I looked at a few existing extensions too, including ones that let you connect your own API key. They had plenty of useful features, but I still had some ideas about how I'd like my own translator to work.

So why not make one?

The first version was pretty simple: enter an API endpoint, an API key, and a model, then translate the webpage.

I asked Workbuddy to help with the coding. To be clear, I wasn't sitting there writing JavaScript myself. Workbuddy did most of the implementation.

My part was to describe what I wanted, try each new version in the browser, notice what felt wrong, and ask for changes.

There was no complete PRD. I didn't even know what the finished version was supposed to look like.

I'd use it, notice something annoying, and tell Workbuddy to fix it. The next day, I'd use it again, probably find something else, and ask for another change.

Sometimes the feedback was quite specific. Sometimes it was simply, "This still doesn't feel right."

That's how the feature list started growing.

One of the first things I noticed was that translating a webpage could mess with the original layout.

Here's a DEV page before translation.

The original English page before translation.

And here's the same page after using Local Translator.

The same page translated into Chinese, with the original layout preserved as much as possible.

## 🔍 The Little Things Started to Matter

The more I used the extension, the more little problems I noticed.

Take numbers, for example.

DEV has plenty of statistics cards showing values like5,822. There's no reason to send those numbers to a translation model, but doing so can sometimes change the displayed value or mess up the card layout.

Why translate something that doesn't need translating?

Links caused trouble too. A piece of text might contain a link in the middle. After translation, I still wanted that link to work exactly as before. I didn't want an entire sentence accidentally turning into one big clickable link.

Then there were search boxes, input fields, button groups, and dynamic page elements.

None of these issues sounds particularly dramatic on its own. But when you're reading a page and something suddenly moves, disappears, or stops working, it gets annoying pretty quickly.

I wanted the translator to stay out of the way.

After a few rounds of trying different approaches, I asked Workbuddy to change how the extension handled webpages. Instead of rebuilding page elements to display translated content, it switched to processing individual text nodes and updating their existingnodeValue, without rebuilding the DOM elements themselves.

That helped preserve the original layout and behavior of cards, buttons, images, and links.

It wasn't a perfect solution, though.

A single text node doesn't always have as much context as a full paragraph, so some translations may sound less natural. I knew that was a trade-off, and decided it was worth making.

For my reading habits, keeping the page intact was more important than squeezing every last bit of context into each translation request.

## ⚙️ Not Everything Needs an LLM

As I kept working on the extension, another question came up.

Did I really need to send every piece of text on a webpage to an LLM?

Probably not.

Short UI text like navigation labels, buttons, and footer items usually doesn't need much context. The browser's built-in on-device translation can handle quite a bit of that.

Article content and comments are different. They need more context, and I generally want better wording there.

So I asked Workbuddy to add a hybrid translation engine.

Short UI text goes through the browser's on-device translation model, while longer content is sent to the cloud-based LLM configured by the user. When the on-device model isn't available, the extension can fall back to cloud translation.

It just seemed like a sensible way to split the work.

There's no point spending API credits translating a simple button label when the browser can handle it locally. I'd rather save the LLM for the content where it actually makes a difference.

I also asked for caching, configurable concurrency, viewport-first translation, and a stop button.

The cache avoids sending the same text for translation over and over. On a long page, translation starts with what's currently visible instead of making me wait for the whole page. And when I click stop, the extension keeps what it has already translated rather than throwing everything away.

These weren't features from some original plan. I just kept running into situations where I thought, "It would be nice if it could do this too."

And then I'd ask Workbuddy to add it.

## 🧪 The Tester in Me Kept Coming Up with Edge Cases

I've spent many years working in software testing, so I suppose this part shouldn't come as a surprise.

When I look at a feature, my mind tends to wander toward all the things that could go wrong.

That habit followed me into this project.

A request might fail. A page might navigate somewhere else halfway through translation. The API might return a 429. Someone might stop the process. The on-device model might not be available. The cache might behave unexpectedly.

One thing leads to another, and suddenly I'm asking about backup translation models, multiple API endpoints, and automatic failover between services.

There was always something else I could ask Workbuddy to add.

At some point, I had to stop and ask myself:

Am I making this more complicated than it needs to be?🤔

It's a personal tool. I'm not running a translation service for thousands of users.

Backup models and multiple API endpoints aren't bad ideas. They might be useful one day. But do I actually need them right now?

If my current setup works well enough for everyday reading, why spend time building a whole failover system before I've even run into a problem that needs one?

I ended up dropping some features I'd previously considered adding.

Not because they were bad ideas, but because they weren't solving problems I was actually having.

I guess this is something I've had to remind myself:

Just because I can think of a possible problem doesn't mean I need to solve it today.

Testing has trained me to look for what might go wrong. This little project also reminded me that knowing when not to add something is just as useful.

Sometimes, enough really is enough.

## ☕ I Just Want to Enjoy Using It

Local Translator has grown quite a bit from that first version.

I can switch between bilingual and Chinese-only modes, translate selected text, use the right-click menu or keyboard shortcut, and control how the translation runs. There's caching, configurable concurrency, and the hybrid engine. I can also change the API endpoint, model, languages, and prompts.

The API key and settings are stored in the browser's local storage. There's no backend operated by me. Translation requests go directly to the API endpoint configured by the user.

So this isn't a translation service where you sign up and get an account. You'll need your own OpenAI-compatible API endpoint, API key, and model for cloud translation.

And just to be clear about how this project came together: Workbuddy wrote most of the code. I didn't personally write or review every line. I mainly kept coming up with ideas, trying what it built, and telling it what I wanted changed.

That's been the fun part for me. I can focus on what I want the tool to do without having to write every bit of code myself.

I'm not trying to turn it into a commercial product. No subscription plans, no growth targets, no grand business idea.

I just wanted something that made reading English webpages easier.

If I find something annoying, I'll probably ask Workbuddy to fix it. If I come up with a useful idea, I might ask it to add that too. And if I catch myself building something I don't really need, I'll try to resist the temptation.

Here's what the configuration panel looks like at the moment.

The configuration panel for API settings, translation engines, concurrency, caching, and language preferences.

## 🚀 So, I Decided to Open Source It

Since I've built it with Workbuddy and use it regularly, I thought I'd share it.

Maybe someone else has similar reading habits. Maybe you're interested in node-level translation or the idea of combining on-device and cloud-based models. Or perhaps you'd just like to tinker with the code.

Either way, it's there if you'd like to take a look.

Local Translator on GitHub

## TheThirdCup/local-translator

# Local Translator / 本地翻译扩展

Privacy-first webpage translation for Edge & Chrome — your API key never leaves your browser.

一个纯本地、隐私优先的 Edge / Chrome 网页翻译扩展 —— API Key 只存本机，绝不外传。

v1.5.3· MIT License · Manifest V3 · Edge / Chrome

English·中文·Changelog/更新日志

## English

A local-only browser extension that translates webpages throughany OpenAI-compatible API endpoint you configure. Requests go straight from your browser to that endpoint — no intermediate server, no key leakage, no telemetry. The UI itself supports English / 中文.

### Features

* Private by design: your API key is stored only inchrome.storage.local— never uploaded, never synced, never sent anywhere except the endpoint you set.
* Zero layout damage (node-level translation): translates individual text nodes and writes the result back into the same node.No DOM elements are removed or rebuilt— number cards, search boxes, buttons, images and links keep their…

View on GitHub

The current version is v1.5.0. It's released under the MIT License, uses Manifest V3, and supports Chrome and Edge.

To try it, download or clone the repository, open your browser's extensions page, enable Developer Mode, click "Load unpacked", and select the project folder.

You'll need to configure your own OpenAI-compatible API endpoint, API key, and model for cloud translation. On-device translation depends on whether your browser supports its built-in Translator API.

There's still room for improvement, of course. I'm not going to claim it works perfectly on every website. I'll keep asking for changes as I run into things during everyday use.

And if you spot a problem or want to suggest something, feel free to open an Issue or send a Pull Request.

I didn't set out to build the perfect translator. I just wanted one that wouldn't get in the way when I was trying to read.

That's pretty much it.

A small idea, a bit of tinkering, and more feature requests from myself than I originally expected.

Now it's open source. Maybe someone else will find it useful too.

See you at the Third Cup. ☕

Submit

Preview

Dismiss

 View full discussion (75 comments)