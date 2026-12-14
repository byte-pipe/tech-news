---
title: 'Littlewick: the pixel town that lives behind my windows - DEV Community'
url: https://dev.to/cloudwerx/littlewick-the-pixel-town-that-lives-behind-my-windows-1gpp
site_name: devto
content_file: devto-littlewick-the-pixel-town-that-lives-behind-my-win
fetched_at: '2026-12-14T06:01:18.577379'
original_url: https://dev.to/cloudwerx/littlewick-the-pixel-town-that-lives-behind-my-windows-1gpp
author: CLOUDWERX LAB
date: '2026-12-11'
description: Littlewick is one of the pieces of CLOUDWERX OS, the desktop I built for myself. There's a town... Tagged with linux, javascript, shaders, pixelart.
tags: '#linux, #javascript, #shaders, #pixelart'
---

Separates world simulation from visual rendering

Littlewick is one of the pieces ofCLOUDWERX OS, the desktop I built for myself.

There's a town running behind my windows right now. It has a bakery, a clock tower, a chapel with a churchyard, a school, an inn, a river with a bridge and a jetty, and thirty five people who all have names, homes, jobs, friends and the occasional feud. Someone is usually out walking a dog on a lead, and there's a decent chance a heron is standing in the shallows. If it's raining outside my real window, it's raining over there too.

It's called Littlewick, and it's my favorite thing inCLOUDWERX OSthat has absolutely no reason to exist. I mentioned it in one paragraph of the big post and I've been itching to write the whole thing up properly, because the way it works is a lot more fun than the screenshots suggest.

The town you see above is the real saved town on my machine, drawn by the real shader. For the shots in this post I forced the lighting, season and weather (night, a blizzard, a summer storm) because a real quiet morning in November only gives you so many looks. More on that where it matters.

## What it actually is

Littlewick is one of the shaders in Desktop FX, the thing that draws live effects between my wallpaper and my windows. Most of those are pure GLSL: rain on glass, a koi pond, a nebula. Littlewick is different because a fragment shader can't run a simulation of thirty five people. So it ships with a "scene", which is a chunk of QML and JavaScript that lives in the shell and runs the town, and the shader just takes the scene's pictures as textures and makes them look good.

The numbers, because I like numbers. The simulation and drawing code is about 8,000 lines of JavaScript and QML spread over 27 files, none of them over about 1,200 lines (Wildlife.js is the fat one, I'll get to the animals). Every sprite in the town comes from a separate Python generator, about 5,200 lines, that draws pixel art from character maps and writes one 1024 by 1584 atlas PNG. I didn't draw any of it by hand in an art program. It's all code.

And the whole town, every person, relationship, grave and snowman, saves to a JSON file around 27 KB.

Here's how the pieces fit.Sim.jsholds the whole town as plain data and nothing else.Draw.jsandPaint.jsread that data and paint four pixel canvases,Glow.jsbuilds a light map from it, andBoard.jsdraws an unlit layer for the notice board and name tags. All of that goes into one shader,image.glsl, which scales the pixels up crisply, applies the lighting and adds the weather. What comes out of the shader is what you see on your desktop.

The simulation doesn't touch the screen at all. It's a plain object,w, that gets stepped forward in time. Everything on screen is a readout of that object. That split is the reason I can run the same town in a thumbnail, a settings preview, the desktop layer and the screensaver, and have them all agree about where the baker is.

## A town from a number

Every town starts as a seed. Town 1 is always the same town, town 6 is always the same different town. The map is generated from the seed, with a mirrored flip half the time so the river is on the left or the right. Eighty by thirty six tiles of sixteen pixels, with forest above and below, which is how you end up with a 1280 by 704 picture.

The random numbers come from Mulberry32, a tiny 32 bit generator that's about five lines of JavaScript. There's a decent write up of it and its relatives inbryc's PRNG notes. Here's mine, straight fromRng.js:

function
 
f
(
o
)
 
{

 
o
.
rs
 
=
 
(
o
.
rs
 
+
 
0x6D2B79F5
)
 
>>>
 
0
;

 
var
 
t
 
=
 
o
.
rs
;

 
t
 
=
 
Math
.
imul
(
t
 
^
 
(
t
 
>>>
 
15
)
,
 
t
 
|
 
1
)
;

 
t
 
^=
 
t
 
+
 
Math
.
imul
(
t
 
^
 
(
t
 
>>>
 
7
)
,
 
t
 
|
 
61
)
;

 
return
 
(
(
t
 
^
 
(
t
 
>>>
 
14
)
)
 
>>>
 
0
)
 
/
 
4294967296
;

}

Enter fullscreen mode

Exit fullscreen mode

The one thing I care about there is that the state lives inside the object you pass in (o.rs) instead of in a global. A saved town stores its generator state, so when you reload it, the next "random" thing that happens is the thing that would have happened anyway. Nothing is reshuffled on restart.

That also means I only have to save what changes. The map, the buildings and the trees all come back from the seed, and the save file is just people, relationships, the town's log, weather, snowmen and graves.

## The people

Each villager gets a name from a list of 90 first names and 26 last names (Thistlewood, Puddlefoot, Merriweather, you get the idea), three of sixteen traits, a home, an age and one of 48 looks. They keep their face for life: the generator draws every look as a child, an adult and an elder, so Pip the kid grows into the same Pip at sixty.

The traits aren't flavor text. They feed straight into the numbers. Here's how two people's natures get compared (fromNames.js):

var
 
CLASH
 
=
 
{
 
grumpy
:
 
[
"chatty"
,
 
"cheerful"
]
,
 
shy
:
 
[
"chatty"
]
,
 
bookish
:
 
[
"sporty"
]
 
}
;

var
 
MATCH
 
=
 
{
 
cheerful
:
 
[
"kind"
,
 
"chatty"
]
,
 
dreamy
:
 
[
"romantic"
,
 
"musical"
]
,
 
bookish
:
 
[
"curious"
,
 
"shy"
]
,

 
foodie
:
 
[
"cheerful"
]
,
 
greenthumb
:
 
[
"kind"
,
 
"dreamy"
]
,
 
angler
:
 
[
"earlybird"
]
,

 
musical
:
 
[
"romantic"
]
,
 
sporty
:
 
[
"cheerful"
]
 
}
;

Enter fullscreen mode

Exit fullscreen mode

Shared traits add a bit, a matching pair adds more, a clash subtracts a lot. That score becomes the mood of a conversation when two people bump into each other. Chatty people start more of them, shy people fewer, friends are 1.8 times more likely to stop and talk, enemies about half as likely. When they do, you get a little thought bubble with a topic. Bad mood and it's a storm cloud or three dots. Good mood and it's a flower, a loaf of bread, a fish or a book. If it's raining, they talk about the rain. If there's a wedding on, rings and hearts.

Then there are the jobs. 18 of them, each with a building and hours: the baker is at the bakery from 4:30 to 13:00 every day, the fisher gets to the shack at 5:30, the innkeeper starts at 14:00 and goes until almost midnight, the lamplighter does the clock tower for a few hours in the morning. The baker wakes up at 4, and that's not a typo, I checked.

Once a day the town runs a few checks, in this order. Kids who turn 16 grow up and get a job, and people who turn 62 retire. Sweethearts with high friendship may propose, and the wedding happens the next day at noon. Married couples under 46 with room at home may have a baby. And the old roll the dice, which can end in a funeral and flowers on the grave.

That's roughlySocial.newDay. People age a little each day, couples who've been together a while and get along well enough propose, weddings happen at noon with guests picked from friends and family, babies arrive, kids grow up and move out, and when someone old dies the chapel keeper tends the grave and the town holds a funeral. Newcomers move in when the population drops below the target, and newlyweds or newcomers without a free house get a building site on an empty lot, which you can watch go up. It's a very gentle, very small Sims, which is not an accident.

Note: It's all plain rulesNothing is generated at runtime and nothing leaves the machine. It's hand written rules and a seeded random number generator, and you can read the entire "brain" in a few files.

## How a villager decides what to do

Every person always has an act. It's a tiny object with a shape: be inside a building, stand at a spot, wander an area, walk a route, follow someone, dance in a ring. Each also has a reason, a "why", which is what gets used for the news and for deciding whether you can interrupt them. Someone at their own wedding or asleep won't stop to chat. Someone sweeping the shop step will.

When an act ends, the villager plans the next one. There's a duty check first: is there a wedding, a funeral, a festival, lamps to light? Those win. Otherwise it's their schedule: job hours, hunger, energy, how lonely they are, and then leisure. Walking to wherever they're going goes through plain A* over the tile grid, four directions, with per tile costs so people stick to the streets and paths when they can and cut across the grass only when it saves a lot. A cost of zero means blocked.

f
(
n
)
=
g
(
n
)
+
h
(
n
)

f(n) = g(n) + h(n)

f
(
n
)
=
g
(
n
)
+
h
(
n
)

That's all A* is: the cost of getting here plus a guess at the rest. If you've never looked at how it works,Red Blob Games has the best explanationI know of. Mine is a binary heap and about 80 lines.

A couple of things took me an embarrassing amount of time:

* Walkers twitched. I was moving one axis at a time and picking whichever was longer every frame, so when both were equal they flipped between the side and front sprite every frame. Now they finish the axis they're on.
* People looked like they hopped. The side view only had one leg stepping forward. Both legs step now, arms swing against the legs, and everybody bobs a pixel as their legs pass (two when running).
* Trees swapped places with each other when someone walked behind them, because I was redrawing in the wrong order. Whatever stands in front of a redrawn tree gets redrawn too.

Here's one adult's whole sprite sheet, from the generator. Sixteen frames: four directions with a stand and two steps each, then cheer, crouch, sit and reach.

## What they get up to

This is where it turned from a tech demo into something I leave running. Kids play hopscotch with chalk squares, skip rope with two friends turning it, play catch, hide and seek behind the trees, use the swing and the slide, skim stones on the river, build sandcastles on the pond beach, chase butterflies with a net, fly kites when it's windy, splash in puddles, and in winter they build snowmen (roll the bottom ball until it's big, stack the middle and the head, hat, scarf, carrot) and have snowball fights. The snowmen melt when it thaws.

Grown ups hang the washing out behind their houses (it flaps in the wind and comes in when it rains or gets dark), chop wood, sweep the shop step first thing, paint at an easel and the picture fills in as they go, picnic with their partner, do tai chi in the park in the morning if they're old enough to know better, read the paper on a bench, kneel in the garden, fish, walk the dog and do their jobs.

All of those activities count from when the person actually arrives and last at least about a minute of real time. That one rule matters a lot. I originally had them run on game time, and on a fast day somebody would finally walk across town to play hopscotch and the game would be over the moment they got there. Looking at a screen for a minute and seeing someone start something and finish it is the whole thing.

That person in the Santa hat is not a bug. Decorations go up house by house in the days before each holiday, and the hats come out with them.

## Holidays

I got carried away here. The calendar has two modes: the town's own, which is twelve short months of seven days so holidays come round every few hours, and the real date, so Christmas is on Christmas Day. I run the real one. A brand new town opens on today's date too, so make one on December 24 and it starts on Christmas Eve.

Holiday

What the town does

Halloween

pumpkins on doorsteps all October, cobwebs, bats, tombstones, a heap of jack-o'-lanterns in the square, costumes for nearly everyone, trick or treating with pumpkin pails from half past five, a costume party at seven

Thanksgiving

harvest pumpkins and hay, cornucopias by the shops, a feast at long tables in the square at noon

Christmas

starts the day after Thanksgiving. Great tree in the square, fairy lights, wreaths, Santa and elf hats, carol singers, presents delivered door to door, Santa's sleigh over the town on Christmas Eve, church bells and a service at ten, carols round the tree

New Year's Eve

party hats, a countdown on the notice board, fireworks at midnight

Fourth of July

flags and bunting, a parade at ten, barbecues, sparklers, a two and a half minute fireworks show at 9:15 with a finale

Valentine's, St Patrick's, Easter

hearts and roses, shamrocks and a jig in the square, an egg hunt in the park with bunny ears

The Christmas tree in these shots is up because the season has started where I am. The fireworks have their own system with proper shell types: peonies, chrysanthemums, gold willows, rings, crossettes that split a second time, palms, strobes, kamuros and hearts. They light the whole town while they go off, which is easy to do when you already have a light map.

## Light, weather and the crisp pixel problem

This is the part that's actually a shader, and where the screenshots come from. The scene hands the shader three textures: the town (colors), a light map at half the resolution, and an unlit layer for things that shouldn't be affected by night or fog, like the notice board, name tags and fireworks.

Thenimage.glsldoes the fun stuff. Cloud shadows drift across the town by day, using four octaves of value noise:

float
 
fbm
(
vec2
 
p
)
 
{

 
float
 
v
 
=
 
0.0
,
 
a
 
=
 
0.5
;

 
for
 
(
int
 
i
 
=
 
0
;
 
i
 
<
 
4
;
 
i
++
)
 
{

 
v
 
+=
 
a
 
*
 
noise
(
p
)
;

 
p
 
=
 
p
 
*
 
2.03
 
+
 
17.1
;

 
a
 
*=
 
0.5
;

 
}

 
return
 
v
;

}

Enter fullscreen mode

Exit fullscreen mode

Fog is noise mixed over the town. Rain is short slanted streaks at three depths, with the brightest pixel at the falling head, plus splash rings on the ground. Snow is soft flakes at three depths that sway, and it settles on roofs and fields while it falls and melts afterward. Winter keeps everything white between snowfalls. And after the rain stops, if there's enough light, a rainbow.

Those four are the same town, same moment, with the lighting, season and weather settings forced. I didn't wait for a blizzard in November.

Here's the snow shot moving. This is a few seconds of the real shader, recorded at about 25 frames a second.

And a day version, where you can catch the people moving around.

### Making pixels stay pixels

This was the one that bit me hardest, and I'll go into it because it's the kind of problem you won't find named anywhere obvious. The town is drawn at exactly one canvas pixel per town pixel, 1280 by 704, and the shader scales it up to your screen. If you just sample that texture with linear filtering, every town pixel gets smeared into its neighbors across the whole pixel, so at 2x scale every screen pixel is an even blend of four town pixels. Text on the notice board turned to mush.

The fix is the one the pixel art folks call sharp bilinear. Keep each town pixel one solid color, and only blend on the one screen pixel that its edge actually crosses, weighted by how much of that screen pixel each side covers. Withpppthe position in town pixels,bbbthe center of the nearest town pixel below and left of it, andkkkthe scale factor:

s
=
b
+
clamp
⁡
!
(
(
p
−
b
−
1
2
)
 
k
+
1
2
,
  
0
,
  
1
)

s = b + \operatorname{clamp}!\left((p - b - \tfrac12)\,k + \tfrac12,\; 0,\; 1\right)

s
=
b
+
clamp
!
(
(
p
−
b
−
2
1
​
)
k
+
2
1
​
,
0
,
1
)

And in the shader that's just:

vec2
 
px
 
=
 
tuv
 
*
 
res
;

vec2
 
below
 
=
 
floor
(
px
 
-
 
0.5
)
 
+
 
0.5
;

vec2
 
snapped
 
=
 
below
 
+
 
clamp
(
(
px
 
-
 
below
 
-
 
0.5
)
 
*
 
scale
 
+
 
0.5
,
 
0.0
,
 
1.0
)
;

vec3
 
town
 
=
 
texture
(
iChannel0
,
 
snapped
 
/
 
res
)
.
rgb
;

Enter fullscreen mode

Exit fullscreen mode

Then everything else that varies over the town, the light, cloud shadows and fog, is read at that samesnappedpoint. So they step from pixel to pixel too and never blur across one. It was a satisfying fix because the whole look depends on it. Pixel art that's slightly soft looks cheap, and pixel art with uneven pixel sizes looks broken.

There was a second trap hiding behind it. A QML Canvas paints at its window's scale, so at 125% (where I run) my "one pixel per pixel" sprites came out one or two pixels wide and the renderer, squeezing that back down, dropped or doubled whole rows. The pixel layers now undo the window's scale before they draw, withsetTransform(1 / dpr, …), and the renderer copies exactly the part of the canvas that holds the town.

Warning: Scene packs are always full resolutionDesktop FX has a Resolution slider that draws fewer pixels and scales them up, which is great for heavy shaders. It doesn't apply to Littlewick or any scene pack. The first version honored it, I had it at 0.5, and the notice board came out as soup. Pixel art draws every pixel now and the setting isn't even shown on its page.

## The real weather

If I had to pick the part that makes people go "oh that's neat", it's this one. The town's Weather setting has an option that follows the real weather outside, from the Weather panel in the shell, which gets its data fromOpen-Meteo. I didn't add a second fetcher. The scene just reads what the panel already has.

Open-Meteo reports a WMO weather code (the standard present weather numbers, seeWMO code table 4677), plus cloud cover, wind, visibility and the last hour's precipitation. The scene turns those into rain, snow, fog, wind and cloud, each from 0 to 1. Part of the table inEvents.js:

var
 
CODES
 
=
 
{

 
51
:
 
[
0.25
,
 
0
]
,
 
53
:
 
[
0.35
,
 
0
]
,
 
55
:
 
[
0.45
,
 
0
]
,
 
// drizzle

 
61
:
 
[
0.45
,
 
0
]
,
 
63
:
 
[
0.75
,
 
0
]
,
 
65
:
 
[
1
,
 
0
]
,
 
// rain

 
71
:
 
[
0
,
 
0.45
]
,
 
73
:
 
[
0
,
 
0.75
]
,
 
75
:
 
[
0
,
 
1
]
,
 
77
:
 
[
0
,
 
0.3
]
,
 
// snow, snow grains

 
80
:
 
[
0.5
,
 
0
]
,
 
81
:
 
[
0.8
,
 
0
]
,
 
82
:
 
[
1
,
 
0
]
,
 
// showers

 
95
:
 
[
0.85
,
 
0
,
 
1
]
,
 
96
:
 
[
1
,
 
0
,
 
1
]
,
 
99
:
 
[
1
,
 
0
,
 
1
]
 
// thunderstorms (with hail)

}
;

Enter fullscreen mode

Exit fullscreen mode

Each pair is[rain, snow](and a third flag for storms). The code gives the base strength, then the actual precipitation can push light rain harder: 2.5 mm an hour is steady rain, around 8 is a downpour. Wind is(km/h - 8) / 42clamped, so an 8 km/h breeze is nothing and 50 is the maximum. Visibility under 3 km starts adding fog, under 500 m it's thick. And the town eases from one state to the next over a few seconds rather than snapping, and mentions it on the notice board when it changes.

The failure cases matter more than the happy path. If the Weather panel is off, nothing has been fetched yet, or the last answer is over three hours old, the town does not freeze on stale data or show nonsense. It falls back to weather that comes with the seasons, and switches back when real data returns.

The notice board, by the way, is its own little piece of work. It shows the weather icon, the town's name and time, the date, a temperature (°F, or °C if the Weather panel is set to Celsius), the number of folk, and two lines of news. When nothing new has happened it turns over notices every seven seconds: what's coming up, sunrise and sunset, the town's numbers, births and weddings, fish caught, the oldest villager.

It has its own 5 by 7 pixel font with lowercase letters, a plain zero and a degree sign. The first font only had capitals, and the news read like the town was yelling at me.

## The animals

Wildlife.js is the biggest file because I kept adding animals. There are the town's own pets, farm animals and ducks, which are always around, and then wild visitors who show up when their time of day, season and weather suit them: deer at dawn and dusk (a doe with a spotted fawn in spring and summer, a buck with antlers in autumn), stray cats on dry calm days, pigeons in the square, crows on the fields in autumn and winter, a heron that wades the river and strikes at fish, swallows over the town on summer days, a buzzard circling when it's dry and clear, an otter swimming the river and ducking under bridges, swans on the pond, dragonflies, moths around lit lamps and a hedgehog at night.

Two details I like. Each of them keeps to its own ground: walkers only on ground people can walk on, swimmers in the water, fliers in the air. And they react to each other. Deer freeze when someone walks close or a dog comes by, and bound off together if it keeps coming. Cats stalk pigeons and pounce, and the pigeons always get away. Nothing in the animal system is saved with the town, and the whole thing costs a few list checks a frame.

The full wildlife table

Animal

When

What it does

Deer

dawn and dusk, all year

step out of the forest onto a quiet meadow, graze, look up, freeze if someone gets close

Stray cats

dry calm days, more toward evening

walk in from the edge of town, sit, wash, curl up, stalk a pigeon

Pigeons

daytime, in the square

land, peck about, all go up together when disturbed

Crows

autumn and winter

hop about the furrows in a group

Grey heron

spring to autumn, daylight

wades the river's edge, stands still, strikes at a fish

Swallows

summer days, late spring afternoons

loop and swoop over town, dip to drink from the river

Buzzard

daylight, dry and clear

circles high up, its shadow sliding over the roofs

Otter

any season, mostly from dusk, not in a storm

swims the river, dives under every bridge and jetty

Swans

spring to autumn

a pair glides about the pond and dips for weed

Dragonflies

summer days, over water, up to three

hover, then dart

Moths

mild summer nights

circle each lit lamp

Hedgehog

nights, spring to autumn

snuffles out from under a hedge, curls into a ball when someone passes

## Why bother

Part of it is that the rest of the desktop is utility. Themes, search, snapshots, a launcher. I wrote about those inone palette across every app,local hybrid searchandundo for the whole OS, and I like all of that, but I also wanted at least one thing on this machine that exists only because it's nice to look at.

The other part is that I got hooked on how little it takes to make a small simulation feel alive. Mine is basically a very quiet Sims: no network, no cost per tick, just a few hundred lines of rules about traits, hours and weather. That's enough to get you a surprising amount of "huh, they're all at the square, something's going on."

It's also a really good screensaver. The Desktop FX screensaver kicks in after three minutes of nothing, and with a town on it you can just watch the baker open up.

The Littlewick page has the town number (each number is a different town), how long a day lasts, how many villagers, the pace of their lives, weather, season, daylight, calendar, holidays, wildlife and name tags. There's also a Towns list where you can visit, rename, restart or delete any town you've made.

There's also a little debugging tool I built for myself that I'm still pleased with,cloudwerx fx frames. It steps the scene offscreen and saves frames exactly as drawn, with a log of where everyone is and what they're doing, and it can follow one villager across frames, make contact sheets of everyone at a game and enlarge sprites on a grid. The walk sheet above came fromcloudwerx fx frames walk. It's how I check walk cycles and holiday scenes without having to wait for the right day.

Pixel art takes a lot of eyes on it. If you ever make a thing like this, build the frame stepper before you build the second building.

## Sources

* Open-Meteo API docs, the weather source behind the Weather panel
* WMO code table 4677, present weather codes
* bryc, seedable JavaScript PRNGs, where Mulberry32 is written up
* Red Blob Games, introduction to A*

Originally published atdigitalfood.dev. For the rest of the desktop, readHow I built my own OS.

Submit

Preview

Dismiss