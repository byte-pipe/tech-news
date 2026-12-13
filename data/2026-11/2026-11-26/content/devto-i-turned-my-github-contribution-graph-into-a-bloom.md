---
title: I turned my GitHub contribution graph into a Bloomberg-style trading terminal - DEV Community
url: https://dev.to/necoz/i-turned-my-github-contribution-graph-into-a-bloomberg-style-trading-terminal-31eh
site_name: devto
content_file: devto-i-turned-my-github-contribution-graph-into-a-bloom
fetched_at: '2026-11-26T06:00:29.396734'
original_url: https://dev.to/necoz/i-turned-my-github-contribution-graph-into-a-bloomberg-style-trading-terminal-31eh
author: Hanzla Baig
date: '2026-11-22'
description: 'TL;DR: Your green contribution squares are a heatmap. I wanted a chart. So I built... Tagged with discuss, github, webdev, programming.'
tags: '#discuss, #github, #webdev, #programming'
---

Zero-dependency SVG generates live stats

TL;DR:Your green contribution squares are aheatmap. I wanted achart.So I builtgh-trading-terminal: a GitHub Action that renders your real contribution calendar as a TradingView / Bloomberg-style terminal, asone self-contained SVGyou drop into your profile README.

🔗Repo:hanzlabaig-dev/gh-trading-terminal(MIT, Node 18.3+,0 dependencies)

The preview uses synthetic sample data. Yours uses your real contribution calendar.

## 🧭 What's inside the terminal

Every panel is plain SVG, and you choose which ones to show:

Panel

What it draws

show
 name

🕯️ 
Candlesticks

One daily candle per day, with a pulsing candle for the current UTC day

(always on)

🔊 
Volume

Raw contributions per day under the chart

volume

📊 
Analytics

10 stats: total, avg/day, active days, current and longest streak, best day, volatility (σ), Sharpe, max drawdown, best weekday

stats

🟩 
Heatmap

Last 26 weeks, weekday × week

heatmap

📈 
Weekly volume

Last 12 weeks, with week-over-week change

weekly

🗓️ 
Monthly close

Last 6 months, with month-over-month change

monthly

🧾 
Ticker tape

A scrolling strip of your key numbers

tape

〰️ 
SMA

A 20-period moving average line

sma

🌫️ 
Bands

A ±2σ band around the same 20-period window

bands

Everything is on by defaultexceptbands(useshow: allto turn it on).

💡 The header also shows yourDeveloper Index, a fictional 0 to 1000 score, with a sparkline and a pulsingLIVEdot.

## ⚡ Setup in 3 steps (no server, no hosting)

### Step 1: Add a workflow

In your profile repo (USERNAME/USERNAME), create.github/workflows/terminal.yml:

name
:
 
Update trading terminal

on
:

 
schedule
:
 
[
{
 
cron:
 
'17 */6 * * *'
 
}
]

 
workflow_dispatch
:

permissions
:

 
contents
:
 
write

jobs
:

 
terminal
:

 
runs-on
:
 
ubuntu-latest

 
steps
:

 
-
 
uses
:
 
actions/checkout@v4

 
-
 
uses
:
 
hanzlabaig-dev/gh-trading-terminal@v1

 
with
:

 
days
:
 
90

 
theme
:
 
tradingview

 
token
:
 
${{ secrets.GH_PAT || secrets.GITHUB_TOKEN }}

Enter fullscreen mode

Exit fullscreen mode

### Step 2: Run it once

Go to theActionstab →Update trading terminal→Run workflow.It renders and commits two files:

* assets/terminal-dark.svg
* assets/terminal-light.svg

### Step 3: Embed it in your profileREADME.md

This<picture>block follows the viewer's light/dark theme:

<picture>

 
<source
 
media
=
"(prefers-color-scheme: light)"
 
srcset
=
"assets/terminal-light.svg"
>

 
<img
 
src
=
"assets/terminal-dark.svg"
 
width
=
"100%"
 
alt
=
"GitHub contribution trading terminal"
>

</picture>

Enter fullscreen mode

Exit fullscreen mode

🔒 Want your private contributions included?Create a token with theread:userscope.Save it as the repo secretGH_PAT.Enable"Private contributions"in your GitHub profile settings.If the default token is rejected, useGH_PAT. That's why the workflow readssecrets.GH_PAT || secrets.GITHUB_TOKEN.

## 🎛️ Action inputs

input

default

notes

username

repo owner

any GitHub login

days

90

14 to 730

theme
 / 
light-theme

tradingview
 / 
light

tradingview
, 
bloomberg
, 
midnight
, 
light

output-dir

assets

where the SVGs are written

show

all but 
bands

stats,heatmap,weekly,monthly,volume,tape,sma,bands
 or 
all

extra-args

(empty)

any CLI flag, e.g. 
--colorblind true --hide tape --up #00ff88

commit

true

set 
false
 to handle commits yourself

🎨 The four themesThemeLooktradingviewthe default dark theme (navy background, teal/red candles)bloombergamber text on pure black, green/red candlesmidnightGitHub-dark style palettelightthe default forterminal-light.svg

♿ Colorblind mode and custom colorsColorblind mode swaps the candle colors toblue (up) and orange (down):-uses:hanzlabaig-dev/gh-trading-terminal@v1with:extra-args:"--colorblind true --hide tape --up #00ff88"Enter fullscreen modeExit fullscreen mode⚠️Quote theextra-argsvalue.In YAML, an unquoted#starts a comment, so--up #00ff88would silently get cut off.Color flags:--up,--down,--bg. The smoothing factor is--alpha(default0.5, clamped to 0.1 to 0.9).

## 🧮 How the numbers work

GitHub only exposesdailycontribution totals, so real intraday OHLC data does not exist.Instead, candles are adeterministic mapping of your real counts. Nothing is fabricated.

The "price" is an exponential moving average (EMA) of your daily activity:

level(t) = level(t-1) + alpha * (count(t) - level(t-1))

Enter fullscreen mode

Exit fullscreen mode

From that level, each candle is built like this:

open = level(t-1)
close = level(t)
high = max(open, close, count(t), count(t-1))
low = min(open, close, count(t), count(t-1))

Enter fullscreen mode

Exit fullscreen mode

* 🟢greenwhenclose >= open(the day beat the running level)
* 🔴redotherwise

A few details I like:

* Volumeis the raw count per day. Huge spikes areclippedto a sensible axis limit andmarked with a small triangle, so one monster day can't flatten the whole chart.
* Anempty in-progress day does not break your current streakyet. The day isn't over.
* The current UTC day is drawn as apulsing, translucent candle, because that session is still open.

### The Developer Index (0 to 1000)

A rolling28-dayblend of four components. It's fictional, but fully reproducible:

Component

Weight

How it's computed

Active-day ratio

35%

share of days in the window with at least 1 contribution

Intensity

25%

log(1 + mean) / log(1 + 10)
, capped at 1

Streak

20%

current streak ÷ 14 days, capped at 1

Stability

20%

1 - min(1, stdDev / mean / 3)

Two more stats complete the picture:

* Sharpe= mean ÷ standard deviation of your daily counts
* Max drawdown= the worst peak-to-trough fall of the Developer Index

⚠️ It's a joke index with real math behind it.Not financial advice, and not a performance review either.

## 🧱 The constraint that shaped everything

GitHub serves README images through an image proxy thatblocks scripts, CSS and web fonts. So the SVG is built to survive that:

* ✅ plain SVG attributes only (no<style>, no scripts, no external references)
* ✅ a system monospace font stack
* ✅SMILfor all animation: the pulsing candle, theLIVEdot and the scrolling tape
* ✅ works in any<img>tag
* ✅ self-contained: about38 KBat 90 days, and still under about100 KBat the 730-day maximum

The test suite even enforces it: every theme is rendered and asserted to contain no<script>,<style>,<foreignObject>or external URLs.

Other things worth knowing:

* GraphQL allows under a year per query, so longer ranges arechunked automatically(360-day chunks, de-duplicated by date).
* GitHub caches images, so changes can take a few minutes to show. The SVG prints its ownUPDATEDtime.
* Commits made by the Action botdon't count as your contributions. (No infinite-green-squares exploit, sorry.)

## 🛠️ Other ways to run it

CLI(Node 18.3+, zero dependencies):

git clone https://github.com/hanzlabaig-dev/gh-trading-terminal 
&&
 
cd
 gh-trading-terminal
npm 
test

npm run demo 
# synthetic data, no token needed

GITHUB_TOKEN
=
xxx node src/cli.js --user YOU --from 2026-01-01 --to 2026-11-22 --theme bloomberg --out terminal.svg

Enter fullscreen mode

Exit fullscreen mode

🚩 All CLI flags--user --days --from --to --theme --show --hide
--animate false --colorblind true
--up --down --bg --alpha --demo --outEnter fullscreen modeExit fullscreen mode

Live URL (optional):deploy to Vercel, setGITHUB_TOKEN, and use this as the image URL (served byapi/terminal.js, cached for 1 hour):

https://YOUR-APP.vercel.app/api/terminal?user=YOU&theme=bloomberg&days=120

Enter fullscreen mode

Exit fullscreen mode

## ✅ Tested

npm testruns 6 tests with Node's built-in test runner. They cover candle invariants, streak logic, rendering every theme safely, display toggles and input validation, the chunked GraphQL fetch, and the Action's entrypoint script. CI runs them onNode 18, 20 and 22.

## 🤝 Contributing

PRs are welcome, and the layout is easy to navigate:

You want to add...

Look in

a new theme

src/themes.js

layout changes

src/render.js

new metrics

src/analytics.js

Runnpm testbefore opening a PR.

## 🎬 Try it

1. ⭐ Star the repo:hanzlabaig-dev/gh-trading-terminal
2. Drop the workflow into your profile repo
3. Tell me in the comments:what's your Developer Index?📈

Which panel or metric should I add next? Let me know below. 👇

Submit

Preview

Dismiss

 View full discussion (30 comments)