---
title: 'GitHub - lemomo-ai/lemo-opuscar: A toolbox of film styles made in code for Claude Code: 99 ready to use, and your own. Each style is a style prompt plus a demo film made entirely in code by Claude Opus 5.5, with no video model. By Lemomo. · 一套用代码做片的风格工具箱：99 种现成风格，也能做出你自己的 · GitHub'
url: https://github.com/lemomo-ai/lemo-opuscar
site_name: github
content_file: github-github-lemomo-ailemo-opuscar-a-toolbox-of-film-sty
fetched_at: '2026-12-11T01:24:34.926675'
original_url: https://github.com/lemomo-ai/lemo-opuscar
author: lemomo-ai
description: 'A toolbox of film styles made in code for Claude Code: 99 ready to use, and your own. Each style is a style prompt plus a demo film made entirely in code by Claude Opus 5.5, with no video model. By Lemomo. · 一套用代码做片的风格工具箱：99 种现成风格，也能做出你自己的 - lemomo-ai/lemo-opuscar'
---

main
Branches
Tags
Go to file
Code
Open more actions menu

## Latest commit

 

## History

151 Commits
151 Commits

## Folders and files

Name
Name
Last commit message
Last commit date
.claude-plugin
.claude-plugin
 
 
.github
.github
 
 
LICENSES
LICENSES
 
 
core
core
 
 
docs
docs
 
 
plugin
plugin
 
 
styleboard
styleboard
 
 
styles
styles
 
 
tools
tools
 
 
.gitattributes
.gitattributes
 
 
.gitignore
.gitignore
 
 
AGENTS.md
AGENTS.md
 
 
CLAUDE.md
CLAUDE.md
 
 
DIRECTOR.md
DIRECTOR.md
 
 
LICENSE
LICENSE
 
 
MAINTAINING.md
MAINTAINING.md
 
 
MY-STYLES.md
MY-STYLES.md
 
 
README.md
README.md
 
 
README.zh-CN.md
README.zh-CN.md
 
 
REUSE.toml
REUSE.toml
 
 
TECHNIQUE.md
TECHNIQUE.md
 
 
package-lock.json
package-lock.json
 
 
package.json
package.json
 
 
requirements-dev.txt
requirements-dev.txt
 
 
requirements-music.txt
requirements-music.txt
 
 
requirements-voice.txt
requirements-voice.txt
 
 
requirements.txt
requirements.txt
 
 
View all files

## Repository files navigation

# Lemo-Opuscar

99 film styles for your coding agent. Pick one, bring your story, and the agent makes the film, entirely in code.

99 种影片风格，每种都配一支完全用代码做出来的短片 · 🇨🇳 中文用户请看简体中文说明

▶ Open the gallery·中文画廊

Official repo:github.com/lemomo-ai/lemo-opuscar· by Lemomo (@lemomo_ai)

Important

This release was audited and improved with Claude Fable 5.2.

Built for Claude.Claude Fable, Opus and Sonnet all work; set effort tohigh(in Claude Code, type/effort high). Other models may not reproduce the styles well, so use them with care.

## 🆕 New

* 2026-11-26·20,000 stars, thank you!A new thank-you film,Twenty Thousand Dominoes: one domino for every star, built in Blender from Python.Watch it ↓
* 2026-11-12·33 new styles: 99 now, in 15 categories sorted by what the picture looks like, and the gallery inEnglishandChinese, with a page for every style. Some demo films remade, bugs fixed, style prompts improved.See the styles ↓
* 2026-10-22· Make a style your own: change a style or start blank, and keep it.See how ↓

## How it works

1. Pick a style.Browse thegalleryby what the picture looks like, or search for what you are making: explainers, launches, news, music videos.
2. Watch its demo.Every style has a short film made in code, and a page with stills, what it suits and theSTYLE.mdyour agent follows.
3. Ask your agent.Install the skillonce, then say it in one sentence:

Make a film in the Neon Tubes style about the coffee farm my family runs.

Name the style in English or Chinese, or by its folder; thestyle indexlists them all. Add a length, a narrator, your own photos or music if you like:

Make a 45-second film in thewatercolorstyle about the coffee farm my family runs. Warm female narrator.

Make a 40-secondLiDAR Surveyfilm about the old quarry in the hills behind our town, from public laser-scan data.

### Install

The skill (recommended).In your terminal:

claude plugin marketplace add lemomo-ai/lemo-opuscar
claude plugin install lemo-opuscar@lemolab

Then use it from any folder. On first use it downloads the guides, tools and style prompts to~/lemo-opuscar, shared by all your films; each film's project, from source to finished video, goes in the folder you started from. For other agents, copyplugin/skills/lemo-opuscar/into their skills folder.

Or clone the repo.Films go intofilms/<name>/inside it.

git clone https://github.com/lemomo-ai/lemo-opuscar.git

cd
 lemo-opuscar
claude

### Update or uninstall

Update, then restart Claude Code (the library in~/lemo-opuscarupdates itself on the next film):

claude plugin marketplace update lemolab 
&&
 claude plugin update lemo-opuscar@lemolab

To have it update by itself: in Claude Code, type/plugin, openMarketplaces, picklemolaband chooseEnable auto-update(third-party marketplaces such as lemolab don't update automatically until you turn this on).

From a clone:git pull, then runsh plugin/skills/lemo-opuscar/scripts/setup.sh depsonce (it updates only the core packages that changed; if you installed the voice or music packages, run… deps voice musicinstead).

After an update, ask for a film as usual; to make a style your own, seebelow.

Uninstall, then delete~/lemo-opuscar:

claude plugin uninstall lemo-opuscar@lemolab

Your own styles in~/lemo-my-styles/stay through updates and uninstalls; delete that folder yourself if you don't want them. If a step stays stuck,open an issue.

### What happens next

Not sure yet? With the skill installed, type/lemo-opuscar:lemo-opuscarand nothing else. It asks which language to use, then what you'd like to do: a film in a library style,make a style your own, or a film in a style you've saved.

It asks you once, up front: anything it can't decide about your topic; whether you have your ownvoice, music or other material; whether you want to see astoryboardfirst (say yes and it stops once to show you the key shots in the real style; otherwise it goes straight to the finished film).

Then the agent reads three guides and works like a small studio:

File

What it gives the agent

DIRECTOR.md

how to direct: story, sound, rhythm, camera, performance, self-checks

TECHNIQUE.md

how to build: frame-by-frame rendering, voice, music, mixing

styles/<style>/STYLE.md

what the style looks and sounds like; the story is yours

Every film is directed, drawn, scored and mixed by the agent writing code: 🎨 canvas and WebGL pages rendered frame by frame, 🎵 original scores from free sample libraries, 🎙️ text-to-speech narration. No video generation, no stock footage.

### Before you start

* A film takes an agent about 30–60 minutes and a fair amount of tokens.
* You need Node 20+, ffmpeg 7+ and Python 3.11+ (oruv); the agent installs the rest. Ubuntu 24.04 ships ffmpeg 6.1, which is too old: use astatic build.
* Three styles draw their characters with an image generator you bring (Manga Panels, Text Flash Cuts, Comic History Cartoon; marked ✦ inthe style list): theCodex CLIsigned in to an account that can generate images, or another image tool you have. Without one, those three can't start; every other style works without it.
* Default output 1920×1080 at 24 fps (some styles set their own frame rate, such as 30 fps); other sizes on request.

## Make a style your own

Your own brand colours, logo, characters, the tone of your channel: change a library style into one that's only yours, or make one from a blank page that the library doesn't have. It's the same process I use to add a new style to the library.

A library style
 · Swiss Motion Graphics
A flat grid, one signal colour, every move on the beat.

My style
 · Material Grid · ▶ 31 s demo film
The Swiss grid, beat and type kept, the shapes made of clay, plastic, felt, glass and chrome: from above it reads as a poster, one tilt and it's a table of objects.

Pick it after starting the skill, or say it in one line:

I want to change theUkiyo-estyle into my own version.

Start from a blank page: a chalk-on-blackboard style, warm and slow.

To change a library style, it lists every style with the gallery link and you type the one to change. From a blank page, describe the look in your own words, or share a picture or a film you like; Claude picks the closest library style as the technique base, tells you why, and you agree or pick another. Then five steps:

1. Plan it one question at a time.What it's for (kinds of film; the platform, as vertical feeds want 1080×1920 or 1080×1440; brand colours, logo, fonts or recurring characters), what to change and which way, and last, a name. A library style is first sorted intosafe to change(palette, type, pace, sound, signature moves),changes its character(materials and rendering, the colour logic, camera grammar) andcan't change(the style's essence: change that and it's a different style). Each question has a few options, the recommended one first with the reason. Vague is fine: "more premium" or "livelier" becomes concrete changes to pick from. Choose "free conversation" to just talk it through, or say "you decide" at any point. At most five changes a round when changing a library style; everything is drawn in code, no image generation.
2. Review the summary: each part before, after and what it costs. Nothing is written until you agree.
3. See one style frame first, drawn with the real code; when you changed a library style, the original is rendered too, side by side: original left, yours right. If it still isn't right after two rounds, it says so and suggests a closer base.
4. A 15–30 second demo film, every change on screen, with music and sound effects. It checks the film and fixes it once before handing it over.
5. Keep it when you're happy: keep it as my style, another round, or not now. Until you say yes, everything stays in that project's folder.

A kept style lives in~/lemo-my-styles/<name>/, shaped like a library style (the style prompt, what changed, the demo film and its source), so later films can reuse the techniques. Name it like any other style:"Make a 30-second film in myNight Ukiyo-estyle about…"; when you pick a style, your own are listed first. Library updates and reinstalling never touch them; when the base style is updated later, Claude mentions it once and asks whether to bring the useful fixes into your copy. The steps Claude follows are inMY-STYLES.md.

## The styles

99 styles in 15 categories, sorted by what the picture looks like. A station opens it on the site's workbench; a card or a name opens the style's page, with its film, stills and the sentence to copy.

01Edit & Documentary·02Painting & Illustration·03Sketch & Board·04Traditional Crafts·05Print & Printmaking·06Graphic & Type·07Line Diagrams·08Cartoons·09Games·10Film & Tape·11Screens & Interfaces·12Light & Lines·133D & Miniature·14Instruments & Evidence·15Data & Maps

###### 01 · Edit & Documentary

Cut from real footage, documents and data: captions, newsreels, montage, broadcast graphics.

Caption News·1920s Newsreel·Live Countdown Split-screen·City Symphony·Visual Investigation·Constructivist Montage·Sports Telestrator·Broadcast News Package

###### 02 · Painting & Illustration

Pictures painted stroke by stroke: crayon, watercolour, oil, pen and wash, coloured pencil.

Crayon Picture Book·Watercolor Brush·Impasto Oil Painting·Urban Sketch · Pen & Wash·Colored-Pencil Science Illustration

###### 03 · Sketch & Board

Drawn while it is explained: whiteboard, chalk, marker, sketch notes and stick figures.

One-line Drawing·Whiteboard Explainer·Chalkboard·Sketchnote·Stick-figure Explainer·Tablet Sketch Explainer·Marker on Paper

###### 04 · Traditional Crafts

Old crafts, their look and their pace: ink wash, shadow puppets, woodblocks, paper-cuts, stained glass, gold leaf.

Chinese Ink Wash·Shadow Puppetry·Ukiyo-e·Red Paper-cut·Paper-cut Lightbox·Stained Glass·Gilded Illumination

###### 05 · Print & Printmaking

Ink pressed into paper: risograph, halftone, woodcut, engraving, screen print, collage.

Risograph Print·Halftone Dossier·Woodcut Print·Copperplate Engraving·Silkscreen Travel Poster·Scratchboard Long Take·Pop Art·Vintage Engraving Collage

###### 06 · Graphic & Type

Flat shapes and type take the lead: Swiss grids, title sequences, pictograms, silhouettes.

Swiss Motion Graphics·60s Spy Title Sequence·Art Deco·Pictogram Motion·Bauhaus Shapes·Scale Zoom Explainer·Text Flash Cuts·Silhouette Rhythm

###### 07 · Line Diagrams

Clean line drawings that show how things work: blueprints, cutaways, manuals, exploded views.

Blueprint·Isometric Infographic·Exploded Teardown·Line-Art Cutaway·Color-Coded Mechanism·Instruction Manual Art·Pen Plotter·Assembly-Line Diagram

###### 08 · Cartoons

Characters in classic cartoon looks: 1930s rubber hose, 80s cel anime, sitcom toons, manga panels.

1930s Rubber Hose Cartoon·80s Cel Anime·Sci-Fi Sitcom Toon·Mid-century Cartoon·Comic History Cartoon·Manga Panels

###### 09 · Games

The look and rhythm of games: pixel RPGs, 2.5D pixel art, microgames, game shows.

16-bit Pixel RPG·2.5D Pixel Art·Microgame Frenzy·Rhythm Game Show

###### 10 · Film & Tape

The texture of a medium: silent film, VHS found footage, CRT terminals, scratched film, double exposure.

CRT ASCII Terminal·1920s Silent Film·Liminal Found Footage·Scratch Film·Double Exposure

###### 11 · Screens & Interfaces

Told on screens: keynotes, live apps, HUDs, spreadsheets, app cards on a tabletop.

Dark Tech Keynote·Mascot Screencast·Sci-fi Hologram HUD·Tabletop App Flythrough·Spreadsheet Film·1-bit Dither

###### 12 · Light & Lines

Pictures drawn in light: neon tubes, circuit traces, fireflies, flow lines, an oscilloscope beam.

Circuit Board·Firefly Pointillism·Flow-field Wind Lines·Oscilloscope Math·Neon Tubes

###### 13 · 3D & Miniature

Real 3D scenes and small worlds: bricks, pop-up books, tilt-shift towns, glass, dioramas.

Brick Toy·Paper Pop-up Book·Tilt-Shift Miniature·Low-poly Isometric Island·Glass Product Render·Memphis Diorama(by@EianLu) ·Isometric People Scene·Crayon World 3D(by@2nd1st)

###### 14 · Instruments & Evidence

Seen through instruments: satellite, LiDAR, microscope, X-ray, thermal camera; every number sourced.

Satellite Briefing·Engineering Briefing Board·LiDAR Survey·Under the Microscope·Archive Light Table·Security X-ray·Radar Sweep Documentary·Thermal Camera

###### 15 · Data & Maps

Numbers and places made visible: charts, maps, physical data, models, simulations.

Data Storytelling·Projection-Mapped Model·Data Physicalization·Transit Map·3D Map Explainer·Blob Simulation

## More films

### 🎬 Feature presentation: OPUSCAR 98

▶ The film· 1927 – 2025 · 6:31One Clawd walks through all 98 Best Picture winners, each one redrawn in a style that fits the film.

All 98 styles, open· 77 in 2D · 4 in 2.5D · 17 in 3DEach film's style, a frame and a style prompt to reuse on your own topic.

Every frame, every note and every cut was written in code by Claude Opus 5.5.▶ Watch·All 98 styles·Download 1080p

### Thank you for every star

A thank-you film at each milestone, made in code like everything here. Click a poster to watch on thethank-you page.

## About

I'mLemomo(@lemomo-ai). More about me on my profile.

Not an awesome list.Every film here was made by me, with Claude Opus 5.5, apart from two styles contributed from outside: Memphis Diorama by@EianLuand Crayon World 3D by@2nd1st. The styles were tuned with Opus 5.5 and work with Claude Fable, Opus and Sonnet; other models may not reproduce them.

## Licence

Made byLemoLab × Claude Opus 5.5.

LICENSEsays which licence applies to which file; the full texts are inLICENSES/, andREUSE.tomlgives the same rules file by file. In short:

* Code:MIT. The code incore/,tools/,styleboard/, the scripts inplugin/and each demo's code, with the data, configuration andCREDITSthat go with it (Clawd and the Claude app interface that Mascot Screencast's code draws are not covered: seeLICENSE).
* Docs:CC BY-NC 4.0. Every Markdown file (each style'sSTYLE.mdandDEMO.md, the guidesAGENTS.md,DIRECTOR.md,TECHNIQUE.md,MY-STYLES.md…) and the image-generation prompts. You may share and adapt them for non-commercial purposes; creditLemo-Opuscar by Lemomo (LemoLab)with a link to this repository and to the licence, and say if you changed them. On top of that licence, we give you and the people working with you on a film (staff, contractors, the client) a worldwide, royalty-free, non-exclusive, irrevocable permission to read, follow, copy and adapt them to make your own films, commercial and client films included, and to include them, or versions you adapted, in the project files you deliver for that film; a style you change and keep as your own counts (Make a style your own). That extra permission doesn't cover sharing them or adapted versions with anyone beyond those people and those project files, or selling them. Any other commercial use (for example selling them, or putting them, whole, in part or adapted, into a product or service run for commercial advantage, paid or not) needs a commercial licence: emaillemomo.studio@gmail.com.
* Demo films, their posters, stills and subtitles, and the pictures made from them(instyles/,docs/, the gallery and the Releases):CC BY 4.0. Our licensable contributions may be shared, adapted and used commercially under that licence. CreditLemo-Opuscar by Lemomo (LemoLab)with a link to this repository and to the licence, and say if you changed them. Third-party footage, photographs, satellite imagery, music and maps in them keep their own licences (see the film'sCREDITS); Clawd, Anthropic's character in OPUSCAR 98, the thank-you films and Mascot Screencast, is not covered, nor are third-party product interfaces, names and logos, such as Anthropic's Claude app interface in Mascot Screencast (seeLICENSE).
* The two contributed styles: the same terms, with their authors' written permission, which also covers the commercial licence. Credit their authors too:Memphis Diorama by EianLu, in Lemo-Opuscar by Lemomo (LemoLab)andCrayon World 3D by 2nd1st, in Lemo-Opuscar by Lemomo (LemoLab).
* Films you make with the library: yours, commercial films included, no credit needed (a "Made with Lemo-Opuscar" is always welcome); third-party material you use in them (for example samples under CC BY) keeps its own terms.
* Third-party assets: they keep their own licences: the fonts incore/fonts/(OFL), the Poly Haven models and textures incore/assets/polyhaven/(CC0), the sample libraries the toolkit downloads (core/audio/INSTRUMENTS.md), and the footage, photographs, data, maps and music in each demo (itsCREDITS).REUSE.tomlrecords file-level licensing metadata. Check the original source for the permissions your use requires.
* Six voice tracks are not CC BY 4.0: the narration in Chalkboard, Circuit Board, Tabletop App Flythrough, Isometric People Scene and Scratchboard Long Take (Microsoft Edge TTS, an online service) and in Broadcast News Package (Doubao TTS, under Volcengine's terms). They are excluded from the licence above: don't extract them or reuse them in other work. Reuse of the narration, including as part of a complete film, is subject to the applicable service terms or separate permission. In your own films use Kokoro (the default) or a voice you have the right to use.

Commercial licencescover the version of the library named in the written agreement and later versions, to the extent of the rights we hold or are authorised to license. Third-party material, the models and software the tools download or call, the six narration tracks, Clawd, third-party interfaces, names and logos, third-party works re-created in the films (such as scenes in OPUSCAR 98), real people's likeness, names and voices, quoted third-party text, and all trademarks are excluded; the agreement lists them.

Note

What changed in 2.0.0.In 2.0.0 we updated the whole style library with Claude Fable 5.2, and the updated docs (the style prompts and the guides) are under CC BY-NC 4.0: share and adapt them for non-commercial purposes, and use them to make your own films, commercial films included; any other commercial use needs a commercial licence. The code stays MIT, and films you make with the library are yours, commercial films included. Versions published before 2.0.0, and the forks made from them, keep the licence they were published under.

Why: the style library has been repackaged and sold inside paid products. The new licence keeps it free for everyone: use it, change any style into your own, or build your own project on it, as long as it isn't commercial and you credit it. The code, earlier versions and the films you make are not affected.

You are responsible for the materials you use in your films.

## More from LemoLab

* 📸lemo-wake: one picture in, a seamless loop of about five seconds out.
* 🍋lemo-mod: re-skin Claude Code with 21 styles, in the terminal and the desktop app.
* 🟥Stampy: a tiny Mac menu bar stamp that marks your copies "For XX use only".

Watch → Custom → Releasesto hear about new versions · Follow@lemomo_aion 𝕏 · Business enquiries:lemomo.studio@gmail.com