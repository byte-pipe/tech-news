---
title: I Wanted to Build Something Using AI... So I Made a Ninja Game That Learns From You - DEV Community
url: https://dev.to/necoz/i-wanted-to-build-something-using-ai-so-i-made-a-ninja-game-that-learns-from-you-2dpn
site_name: devto
content_file: devto-i-wanted-to-build-something-using-ai-so-i-made-a-n
fetched_at: '2026-12-08T07:07:19.181091'
original_url: https://dev.to/necoz/i-wanted-to-build-something-using-ai-so-i-made-a-ninja-game-that-learns-from-you-2dpn
author: Puneet Kumar Mishra
date: '2026-12-05'
description: Yo Developers!! So, a few days ago, I was thinking about building something using AI. I didn't want... Tagged with ai, buildinpublic, opensource, javascript.
tags: '#ai, #buildinpublic, #opensource, #javascript'
---

Includes a live AI mind view showing decisions

Yo Developers!!

So, a few days ago, I was thinking about building something using AI.

I didn't want to make another chatbot or just integrate an API into a website. I wanted to build something where AI actually does something.

But I had a problem.

I didn't have any GPU, ML resources, or much knowledge about training AI models.

I wasn't even sure where to start.

So I did what most of us probably do when we have a random idea...

I asked ChatGPT. 😂

I started asking it about different AI models, how their backend works, how they learn, and whether I could build something interesting without needing expensive resources.

That's when I came acrossQ-learning.

And somehow, this random exploration turned into a game.

MeetNinjaDuel!

🎮 Play it here:https://developerpuneet.github.io/NinjaDuel/Github:https://github.com/DeveloperPuneet/NinjaDuel

## Okay, how did I actually build it?

I didn't build the whole thing in one go. It was more like experimenting with different things and seeing what worked.

Here's how it happened.

### 1. Started with a basic game

First, I decided to make a simple ninja fighting game.

I started with the basics:

* Player movement.
* Basic attacks and fighting mechanics.
* A simple background.
* Keyboard controls using JavaScript.
* Basic collision and movement logic.

Nothing fancy at this point.

I just wanted two characters to fight each other and have something playable and i made them... simple...

### 2. Then I gave it to DeepSeek...

Once I had the basic game working, I wanted to improve how it looked.

So I gave the project to DeepSeek and asked it to improve the UI.

AND BRO... 😭

It came up with a pretty insane-looking UI.

I genuinely liked what it created, so I kept that direction and continued improving the game.

This was the point where it started looking like an actual game instead of a random JavaScript experiment.

### 3. Discovered Q-learning through YouTube

Now came the interesting part.

I didn't want the opponent to just perform random attacks or follow a fixed pattern.

I wanted an opponent that could learn.

I started watching YouTube videos about reinforcement learning and Q-learning.

After watching a few tutorials, I understood the basic concept:

An AI agent observes a situation, takes an action, receives a reward, and updates what it has learned.

I decided to try implementing a basic structure of Q-learning myself.

I started thinking about:

* What information should the AI observe?
* What actions should it be allowed to take?
* How should it receive rewards?
* How should it remember what it learned?

I created a basic structure for this and then used Claude to help improve and refine the implementation.

Obviously, I had to experiment with it and connect the learning logic to the actual game mechanics.

And that's how the Q-learning-based opponent started taking shape.

## Wait, how does the AI actually learn?

Let me explain the basic idea.

Q-learning is a reinforcement learning algorithm.

Imagine you're playing a game for the first time. You don't know which moves are good.

You try different actions.

Some work well, some don't.

You learn from those experiences.

Q-learning follows a similar idea.

There are four important things:

* State:What is happening in the game right now?
* Action:What can the AI do?
* Reward:How useful was the result?
* Q-value:How valuable is an action in a particular state?

The AI maintains a Q-table containing values for different state-action combinations.

After taking an action and receiving feedback, it updates those values.

The general Q-learning update equation is:

Q(s,a) = Q(s,a) + α[r + γ max Q(s',a') - Q(s,a)]

Don't worry if that looks complicated. The basic idea is that the AI updates its estimate of how good an action is based on the reward and what it expects to happen next.

## How Q-learning is used in NinjaDuel

In NinjaDuel, the AI observes the combat situation, including things like:

* Distance between the player and opponent.
* Current combat situation.
* Available actions.

Based on the current state, it chooses an action.

It can move, attack, block, jump, and perform other actions.

Afterward, it receives feedback and updates its Q-values.

With more matches, it can use its stored experience to make different decisions.

I also added two different AI modes:

1. Q-learning AI

Starts with an empty Q-table and learns through matches.

2. Pretrained Q-learning AI

Starts with existing practice values and continues learning while playing.

The learning data is saved using browser localStorage, so the AI can retain its learned values between visits.

## How to play?

You can choose your opponent and jump straight into the fight.

Here are the controls:

Action

Key

Move

A / D or Arrow Keys

Jump

W / Space / Up

Block / Parry

S / Down

Quick Slash

J / F

Heavy Slash

K

Kick

L

Shuriken

U

Dash Strike

I

Quick Attack

Left Mouse Button

Pause / Resume

P / Esc

### Some extra controls

Key

Function

Tab

Toggle AI Mind View

0

Reset AI learning memory

M

Open opponent selection

1 / 2 / 3

Change difficulty

R

Rematch after knockout

One feature I particularly like isAI Mind View.

PressTabduring the game to see information about the AI's decision-making.

I wanted to make the AI learning process more visible rather than just having a mysterious opponent fighting in front of you.

## What did I use?

The project is built using:

* HTML
* CSS
* JavaScript
* Canvas API
* Q-learning-inspired reinforcement learning

I also added sound effects, particles, different attacks, difficulty levels, offline support, and PWA support.

And the interesting thing is that everything runs directly in the browser.

No external AI API, no GPU, and no model hosting required.

## It's open source!

I have published the project on GitHub under the MIT License.

You can explore the code, try it, or contribute if you find something interesting.

🎮Live Demo:https://developerpuneet.github.io/NinjaDuel/

💻GitHub Repository:https://github.com/DeveloperPuneet/NinjaDuel

## What's next?

Honestly, this project started with a random question to ChatGPT.

Then I wrote some JavaScript, experimented with DeepSeek, learned Q-learning through YouTube tutorials, and used Claude to improve my implementation.

I didn't expect to end up with an entire playable game.

I'm still learning about reinforcement learning, so I'd genuinely love to hear suggestions from people who have worked with it.

What would you improve in the AI?

And what other interesting things can we build using Q-learning?

Also, try the game and tell me if you managed to defeat the AI. 😂 also the learning data is stored in your device as cache

Thanks for reading!!

Submit

Preview

Dismiss

 View full discussion (92 comments)