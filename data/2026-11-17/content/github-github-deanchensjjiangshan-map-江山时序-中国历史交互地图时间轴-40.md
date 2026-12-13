---
title: 'GitHub - DeanChensj/jiangshan-map: 江山时序 · 中国历史交互地图时间轴 (403 BCE – Present) | Interactive Historical Atlas of China across 18 dynasties, 198 territory snapshots, ancient-to-modern place genealogy & classical poetry routes · GitHub'
url: https://github.com/DeanChensj/jiangshan-map
site_name: github
content_file: github-github-deanchensjjiangshan-map-江山时序-中国历史交互地图时间轴-40
fetched_at: '2026-11-17T02:31:48.249752'
original_url: https://github.com/DeanChensj/jiangshan-map
author: DeanChensj
description: 江山时序 · 中国历史交互地图时间轴 (403 BCE – Present) | Interactive Historical Atlas of China across 18 dynasties, 198 territory snapshots, ancient-to-modern place genealogy & classical poetry routes - DeanChensj/jiangshan-map
---

main
Branches
Tags
Go to file
Code
Open more actions menu

## Latest commit

 

## History

422 Commits
422 Commits

## Folders and files

Name
Name
Last commit message
Last commit date
.github
.github
 
 
assets
assets
 
 
css
css
 
 
data
data
 
 
docs
docs
 
 
geojson
geojson
 
 
js
js
 
 
scripts
scripts
 
 
skills/
jiangshan-atlas
skills/
jiangshan-atlas
 
 
topics
topics
 
 
workers/
stats
workers/
stats
 
 
.dockerignore
.dockerignore
 
 
.gitattributes
.gitattributes
 
 
.gitignore
.gitignore
 
 
CONTRIBUTING.md
CONTRIBUTING.md
 
 
CONTRIBUTING_ZH.md
CONTRIBUTING_ZH.md
 
 
Dockerfile
Dockerfile
 
 
LICENSE
LICENSE
 
 
README.md
README.md
 
 
README_JA.md
README_JA.md
 
 
README_ZH.md
README_ZH.md
 
 
README_ZH_HANT.md
README_ZH_HANT.md
 
 
docker-compose.yml
docker-compose.yml
 
 
index.html
index.html
 
 
llms.txt
llms.txt
 
 
manifest.webmanifest
manifest.webmanifest
 
 
robots.txt
robots.txt
 
 
sitemap.xml
sitemap.xml
 
 
View all files

## Repository files navigation

# Chronicles of the Realm · 江山时序

English·简体中文 (Chinese)·繁體中文 (Traditional Chinese)·日本語 (Japanese)

An Interactive Historical Atlas of China from the Warring States (403 BCE) to the Present — Scrub Through Time, Trace Ancient Cities, and Walk in the Footsteps of History

Play Live Demo (English UI) → https://deanchen.me/jiangshan-map/?lang=en

The story behind it (in Chinese):From textbook maps to 1k GitHub stars

## Why It's Fun to Explore

Have you ever wondered while reading Chinese history or classical poetry:

* "Where exactly on today's map are Jiankang (the Six Dynasties capital), Huangzhou (where Su Dongpo composed the Red Cliffs Rhapsody in exile), Languan Pass in the Qinling Mountains (where Han Yu halted his horse in the snow), or Zhuxianzhen (Yue Fei's northern campaign frontier)?"
* "How many names did Chang'an hold across two millennia, and what pivotal events unfolded on that soil?"
* "How did the realm evolve step by step—from the Partition of Jin and the Seven Warring States at the opening of Sima Guang's Zizhi Tongjian (403 BCE), Qin's unification campaigns, Emperor Wu of Han opening the Hexi Corridor, High Tang's Four Garrisons of Anxi, and Yuan's Xuanzhengyuan jurisdiction over Tibet, to Zeng Jize's recovery of Ili (1881 CE) and the 20th-century shift from the 'Begonia Leaf' (秋海棠) map to the 'Rooster' (雄鸡) map?"

Chronicles of the Realm (jiangshan-map)brings together2,400+ yearsof Chinese history across18 historical periodsinto a single interactive parchment atlas—featuringmulti-stage territorial and prefecture snapshots,ancient cities,strategic mountain passes,poetic and battlefield landmarks,chronological milestones, andreigning monarchs & imperial eras. No heavy print atlases required—just drag the timeline and click any city to travel through space and time.

### Feature 1: Scrub the Timeline to Watch Realms Rise & Fall, Track Monarchs, and Compare Ancient & Modern Borders

* Multi-Polity Confrontations on a Single Canvas: From the Seven Warring States (Qin, Chu, Qi, Yan, Zhao, Wei, Han) alongside Zhou, Yue, Ba-Shu, Zhongshan, and Yiqu, to the Three Kingdoms warlords (Yuan Shao, Cao Cao, Liu Bei, Sun Quan, Gongsun's Liaodong), Northern & Southern Dynasties, Five Dynasties & Ten Kingdoms, and Song, Liao, Western Xia, Dali, Jin, and the Mongols—all rendered side-by-side in high-contrast traditional parchment hues. Hover over any polity in the bottom-left legend to highlight its territory, or click to open that polity's profile (lifespan, capitals and a short history) and zoom to its territory.
* Multi-Stage Territorial Evolution & Dashed "Ghost Boundary Diffs": At every major territorial milestone—such as Qin's conquest of Ba-Shu (316 BCE), Yan General Qin Kai's expansion into Liaodong (300 BCE), Ma Yuan's bronze pillars in Jiaozhi (43 CE), Sima Yi's campaign in Liaodong (238 CE), Li Jing's conquest of Tuyuhun (635 CE), the Four Garrisons of Anxi & Wang Xuance's campaign in Central India (648 CE), Yuan's Xuanzhengyuan rule over Tibet (1288 CE), Ming's Jiaozhi Province in Annam (1407 CE), the 1881 Treaty of Saint Petersburg recovering Ili, the 1898 foreign leased territories, the 1945 retrocession of Taiwan, and the 1946 transition from the"Begonia Leaf" (秋海棠)map to the"Rooster" (雄鸡)map—click any milestone or phase dot to switch maps and reveal the previous phase's dashed vermilionGhost Boundary Diffso territorial gains and losses are immediately visible.
* Reigning Monarch on the Timeline: The bubble above the timeline names the monarch on the throne in the current year (e.g.100 BCE · Western Han · Emp. Wu,630 CE · Tang · Emp. Taizong,1700 CE · Qing · Kangxi Emp. (Shengzu)); the Chinese interface also shows the regnal era year (唐太宗·贞观四年).
* Ancient Prefecture Hover Inspection & Modern Province Overlay: First-level administrative divisions (Commanderies, Circuits, Routes, and Provinces) are rendered with deduplicatedParchment Casingborders. Zoom in and hover over any prefecture (e.g., MingYingtian Prefectureor Three KingdomsJingzhou) to inspect its jurisdiction and modern provincial equivalents. In the top-rightLayersmenu,Provinces(on by default) draws today's provincial boundaries over the historical map, andProv. Namesadds their names.
* Dynamic River Courses, Ancient Lakes & Grand Engineering Works: As you scrub through time, historical shifts of the Yellow River, expanding and shrinking ancient lakes (Yunmeng Marsh,Lop Nur / Puchanghai), Warring States/Qin/Han/Ming Great Walls, Sui-Tang & Grand Canals, the Silk Road, and Zheng He's maritime routes evolve in lockstep with each era; ancient coastlines around the Bohai Gulf, northern Jiangsu, the Yangtze estuary, and the Pearl River Delta also advance and retreat by era.
* Zoomable Timeline: Drag the handles at either end of the timeline inward to zoom into one stretch of history (handy for short eras such as Qin, the Three Kingdoms, or the Five Dynasties); double-click the timeline to return to the full overview.
* Voice Narration: Turn on the narration toggle next to the play button and autoplay reads out each year and its events in the browser's built-in voice; it also follows a person's chronicle on autoplay (requires a browser with speech synthesis).

Try It Live: Ming Dynasty Yongle 13 (1415 CE) · Two Capitals, Thirteen Provinces & "Yingtian Prefecture" Inspection →

### Feature 2: Click Any Ancient City or Strategic Pass to Uncover 2,400 Years of History (Trace Place)

Click any ancient city or mountain passon the map (or double-click anywhere on the canvas) to open itsTrace Placegenealogy card:

* Bilingual City Lore Banner & 2,400-Year Administrative Genealogy: At the top of the card, read a curatedpoetic epigraph and historical biographyfor the city; below, trace how its name and administrative jurisdiction evolved across all 18 historical eras—from Warring States and Qin commanderies, Han regional inspectorates, Tang circuits, and Song routes to Yuan/Ming/Qing provinces and modern municipalities—complete withCapitalbadges and dynastic seat remarks.
* Site-Specific Landmark Events: Beneath each dynasty row, inspect major historical events that took place right on that spot (e.g.,Shang Yang's ReformsandQin's Unificationat Xianyang,Guan Yu Flooding the Seven Armiesat Fancheng, theXuanwu Gate Incidentat Chang'an, orYue Fei's Martyrdomat Lin'an). Click theChroniclespill in the top-right of the card to filter for dynasties with major events, and click any event to time-travel straight to that year!
* Strategic Mountain Passes & Poetic / Battlefield Landmarks: Explore famous mountain passes—includingHangu Pass,Tongguan,Jianmen Pass,Yanmen Pass,Yumen Pass,Yangguan, andShanhai Pass—rendered with traditionalHanquegatehouse icons and strategic terrain notes, alongside famous battlefields and literary landmarks such asRed Cliffs (Chibi),Gaixia,Wuzhang Plains,Orchid Pavilion (Lanting),Yueyang Tower,Pavilion of Prince Teng,Languan Pass,Loulan,Lop Nur, andIssyk-Kul.

Try It Live: High Tang Kaiyuan 29 (741 CE) · Open Chang'an's 2,400-Year Genealogy Card →

### Feature 3: Person Chronicles — Trace Any Historical Figure Across Time & Space

Click the top-leftUniversal Search Box(with a rotatablee.g.figure preview and quick-search chips, or type any monarch, general, statesman, monk, or poet such asCao Cao,Huo Qubing,Sima Qian,Yue Fei, orZheng He) to openPerson Chronicle (点人溯事), marking every milestone of their life with numbered pins across changing dynastic borders:

* Qin Shi Huang's Unification Campaigns (238–221 BCE): From suppressing the rebellion at Xianyang and Wang Jian's attack on Ye, to the fall of Han, Zhao, Yan, Wei, Chu, and Dai, culminating in the surrender of Qi at Linzi—as you advance stop by stop, watch the six rival kingdoms merge into the Qin Empire right on the map!
* Zhang Qian's Mission to the Western Regions (138–126 BCE): Depart Chang'an, endure over a decade of Xiongnu captivity without surrendering the Han imperial staff, and blaze the trail to Dayuan (Fergana), Kangju, and the Greater Yuezhi.
* Zhuge Liang's Emergence & Northern Expeditions (207–234 CE): From the Three Visits at Longzhong and the alliance at Chaisang before Red Cliffs, to entering Shu, the White Emperor City entrustment, the Southern Campaign across the Lu River, Hanzhong'sMemorial on Deploying the Troops, Mount Qi, and the autumn winds of Wuzhang Plains.
* Xuanzang's Pilgrimage to India (627–645 CE): Slip past Yumen Pass alone across the Moheyan Desert, scale the icy Bedel Pass, cross the Indus, study at Nalanda Monastery, and debate at Kanyakubja (Kanauj) before returning to Chang'an.
* Li Bai's Grand Travels Across Tang China (701–762 CE): From Suyab and boyhood in Shu, sailing out through the Three Gorges at twenty-four, scattering gold in Yangzhou, serving in the Hanlin Academy at Chang'an, meeting Du Fu in Luoyang, receiving amnesty at White Emperor City, to his final years at Dangtu.
* Su Shi's Literary Exile Across Song China (1056–1101 CE): From leaving Meishan for the capital Kaifeng and gazing at the moon in Mizhou, to composing theRed Cliffs Rhapsodyin Huangzhou exile, Huizhou, and crossing the sea to Danzhou on Hainan Island.
* Wang Yangming's Unity of Knowledge & Action (1472–1529 CE): From birth in Yuyao and imprisonment in Beijing, to his enlightenment at Longchang in Guizhou, pacifying bandits in Southern Ganzhou, capturing the rebel Prince of Ning in 35 days, teaching at the Tianquan Bridge in Shaoxing, and his final words"This mind is bright and clear; what more is there to say?"at Nan'an.
* Multi-Person Chronicles: Type two or three names into the search box (e.g.Li Bai, Du Fu, Gao ShiorCao Cao, Liu Bei, Sun Quan) to merge their journeys onto one timeline. Places where they met in the same year are marked as shared encounters, and theShared Npill narrows the list to just those stops.
* Event Storylines: Major events unfold stop by stop, just like a person's life. The Chu–Han Contention (207–202 BCE), the An Lushan Rebellion (755–763 CE) and the Jingkang Catastrophe (1125–1142 CE) are each laid out in ten stops across three acts, with the two sides drawn in different colors so each side's advances are easy to follow.

Each time you step to the next event (‹ / ›,← / →, orSpaceto auto-play),the timeline year, reigning monarch, imperial era, and dynastic territories evolve in sync with their footsteps, highlighting the active transition arc alongside bilingual primary-source excerpts and poems written at that exact site.

Try It Live: Su Dongpo's Life & Exile Across Song China (1037–1101 CE) →

### Feature 4: Easter Egg · Map Pinpoint Challenge — What Imperial Court Rank Would You Earn?

Think you know Chinese historical geography? ClickQuiz ›in the corner of theUniversal Search Boxguide bar (or typequizforMap Pinpoint · Ancient Place Quiz):

* Dynastic Historical Clues + Blind Map Pinpointing: City labels are hidden while the prompt asks you to locate an ancient city across a 10-round progressive difficulty deck—accompanied bydynastic historical clues(without spoiling the modern city name). Drop your pin to preview and adjust, click theConfirm ↵chip next to the pin to lock in your answer with concentric distance score rings, and earn points based on great-circle distance to the true coordinates!
* Complete 10 rounds to receive a traditional imperial cartographic title such asGrand Historian & Master Cartographer (太史令 · 舆图大家),Director of the Bureau of Operations (职方郎中), orPrefectural Retainer (州郡从事).

Try It Live: Western Han Emperor Wu, Yuanshou 2 (121 BCE) · Start the Map Pinpoint Challenge →

## Keyboard Shortcuts & Shareable Deep Links

### Keyboard Shortcuts

Key / Action

Effect

/
 or 
Cmd/Ctrl + K

Focus the 
Universal Search Box
: search 
historical figures
 (
Qin Shi Huang
/
Zhang Qian
/
Su Shi
), 
ancient & modern cities
 (
Xianyang
/
Chang'an
/
Luoyang
/
Kaifeng
), 
reigning monarchs
 (
Emperor Wu of Han
/
Taizong of Tang
/
Liu Che
/
Li Shimin
), 
imperial eras
 (
Zhenguan
/
Yongle
/
Kangxi
), 
poetic & battlefield landmarks
 (
Red Cliffs
/
Wuzhang Plains
/
Languan
/
Lanting
), 
mountain passes
 (
Hangu Pass
/
Jianmen Pass
/
Yumen Pass
), 
historical events
, or the 
Ancient Place Quiz

←
 / 
→
 or bottom 
‹ / ›

Jump to the previous / next historical phase, milestone event, or person event stop (hold 
Shift + ← / →
 to step by 
10
 years)

Space

Auto-play / pause timeline evolution (or auto-advance stops in Person Chronicle mode)

Esc

Close active popups/cards, clear search highlights, or exit custom multi-stop routes

Single-click city
 / 
Double-click map

Open the 18-era 
Trace Place & Key Events
 genealogy card for that location

Hover / Click legend swatch

Hover to isolate & highlight that polity's territory; click to open its profile and zoom to its territory

### Shareable Deep Links

Append query parameters to share any historical moment, battle, city genealogy, or multi-stop route:

* Jump to a specific year or territorial shift:?year=-403&lang=en(403 BCE · Partition of Jin) /?year=-121&lang=en(121 BCE · Huo Qubing opens the Hexi Corridor) /?year=648&lang=en(648 CE · Four Garrisons of Anxi & Wang Xuance in India) /?year=1288&lang=en(1288 CE · Yuan Xuanzhengyuan over Tibet) /?year=1881&lang=en(1881 CE · Zeng Jize recovers Ili) /?year=1945&lang=en(1945 CE · Retrocession of Taiwan)
* Pinpoint a famous battle:?year=-260&place=长平&lang=en(Battle of Changping) /?year=208&place=赤壁&lang=en(Battle of Red Cliffs) /?year=383&place=淝水&lang=en(Battle of Fei River)
* Inspect a city's 2,400-year genealogy:?year=741&place=长安&lang=en(Chang'an / Xi'an) /?year=1415&place=应天府&lang=en(Jiankang / Yingtian / Nanjing) /?year=819&place=蓝关&lang=en(Han Yu at Languan Pass)
* Plot a custom poetic or campaign route:?year=763&place=剑外,巴峡,巫峡,襄阳,洛阳&lang=en(Du Fu's 763 CE homeward route) /?year=1079,1080,1094,1097&place=湖州,黄州,惠州,儋州&lang=en(Su Shi's multi-year exile route across Huzhou, Huangzhou, Huizhou, and Danzhou)
* Open a person's spatio-temporal chronicle:?person=qinshihuang&lang=en(Qin Shi Huang) /?person=zhangqian&lang=en(Zhang Qian) /?person=zhugeliang&lang=en(Zhuge Liang) /?person=xuanzang&lang=en(Xuanzang) /?person=libai&lang=en(Li Bai) /?person=sushi&lang=en(Su Shi) /?person=wangyangming&lang=en(Wang Yangming)
* Compare several people or follow an event:?person=libai,dufu&lang=en(Li Bai & Du Fu) /?person=caocao,liubei,sunquan&lang=en(Cao Cao, Liu Bei & Sun Quan) /?event=qintongyi&lang=en(Qin's Conquest of the Six States) /?event=chuhan&lang=en(Chu–Han Contention) /?event=anshi&lang=en(An Lushan Rebellion) /?event=jingkang&lang=en(Jingkang Catastrophe)
* Start a quiz round:?year=-121&quiz=locate&lang=en(Map Pinpoint Challenge)
* Switch UI language:?lang=en(English) /?lang=zh-tw(Traditional Chinese) //(Simplified Chinese)

### Embed in Your Page

Put any view of the atlas into a blog post, Notion page, or course site:

1. Open the atlas and set up the view you want (a year, a regime profile, a place card, or a person's trajectory). The address bar always mirrors what you see.
2. Copy the URL and add&embed=1.
3. Paste it into an<iframe>:

<
iframe

 
src
="
https://deanchen.me/jiangshan-map/?embed=1&year=1104&trace=101.778,36.617&from=1072&to=1126&lang=en
"
 
width
="
100%
" 
height
="
480
" 
loading
="
lazy
" 
style
="
border:0
"
 
title
="
Chronicles of the Realm · 1104 CE, Northern Song
"
>
</
iframe
>

The embedded map hides the site chrome and keeps only the map, a compact timeline, a title chip, an "Open in Jiangshan Atlas ↗" link, and a note that historical borders are approximate. Readers click once to start panning and zooming, so scrolling your page never gets stuck on the map.

Parameter

Effect

embed=1

Turn on embed mode (required)

year
, 
polity
, 
person
, 
stop
, 
trace
, 
lang

Same as the share links above

from=1072&to=1126

Limit the timeline to this range; the timeline zooms to show only it

lock=1

Freeze the map at 
year
 and hide the timeline

autoplay=1

Play a person's trajectory stop by stop (with 
person
), or play the timeline

WeChat Official Accounts, Zhihu, and Xiaohongshu do not allow iframes; share the plain link there instead.

## AI Agent, MCP & LLM Integration

Chronicles of the Realmworks out of the box as ahistorical-geography visualization engine for LLMs, MCP Clients, and AI Agents. Modelsnever need to guess latitude/longitude coordinates—simply extract two semantic parameters from a poem or historical text,yearandplace, and the atlas automatically resolves ancient/modern place names, centers the camera, renders dynastic borders and multi-stop trajectories, and opens theTrace Placegenealogy card:

* Machine-Readable Specification:llms.txt
* Zero-Dependency Local MCP Server (stdio):scripts/mcp_server.js— add to Claude Desktop, Cursor, Windsurf, or Gemini CLImcpServers:{"mcpServers": {"jiangshan-atlas": {"command":"node","args": ["/absolute/path/to/jiangshan-map/scripts/mcp_server.js"]
 }
 }
}Exposes 3 native MCP tools (<5msoffline response, zero npm dependencies):inspect_place({ year, place, lang? }): Returns reigning monarch/era, controlling regime (polity), macro-region (dao/lu/province), prefecture (jun/zhou/fu), modern province/city, 2,400-yearlore, and shareable deep-link URL.inspect_person({ person, stop?, lang? }): Returns a historical figure or monarch's biography, chronological geocoded stops across dynasties, and shareable deep-link URL.search_atlas({ query, limit?, lang? }): Searches across all ancient cities, poetic & battlefield landmarks, mountain passes, historical figures, imperial eras, and chronological milestones.
* inspect_place({ year, place, lang? }): Returns reigning monarch/era, controlling regime (polity), macro-region (dao/lu/province), prefecture (jun/zhou/fu), modern province/city, 2,400-yearlore, and shareable deep-link URL.
* inspect_person({ person, stop?, lang? }): Returns a historical figure or monarch's biography, chronological geocoded stops across dynasties, and shareable deep-link URL.
* search_atlas({ query, limit?, lang? }): Searches across all ancient cities, poetic & battlefield landmarks, mountain passes, historical figures, imperial eras, and chronological milestones.
* Ready-to-Use Agent Skill:skills/jiangshan-atlas/SKILL.md(includes the zero-dependency CLI rendererskills/jiangshan-atlas/scripts/jiangshan.py)#Install into Claude Code / Gemini / Jetski global skills directory:mkdir -p~/.claude/skills~/.gemini/config/skills&&cp -r skills/jiangshan-atlas~/.claude/skills/&&cp -r skills/jiangshan-atlas~/.gemini/config/skills/

### 1. Zero-Coordinate Dual-Parameter URL Protocol (0D Pinpoint / 1D Same-Year Route / 4D Multi-Year Route)

Mode

Example URL

Automatic Rendering Behavior

Single-Point Pinpoint (0D)

?year=819&place=蓝关&lang=en
(Han Yu's 819 CE exile poem at Languan Pass)

Jumps to Tang Yuanhe 14 (819 CE), drops a pin on Languan Pass in the Qinling Mountains, and opens its 2,400-year administrative genealogy card

Same-Year Multi-Stop Route (1D)

?year=763&place=剑外,巴峡,巫峡,襄阳,洛阳&lang=en
(Du Fu's 763 CE poem on recapturing Henan & Hebei)

Plots numbered vermilion arcs 
1
 → 
5
 across the 763 CE Tang map and auto-fits the viewport; click any stop to inspect its genealogy

Multi-Year Space-Time Route (4D)

?year=1079,1080,1094,1097&place=湖州,黄州,惠州,儋州&lang=en
(Su Shi's career across Huzhou, Huangzhou, Huizhou & Danzhou)

Pairs 
year[i]
 with 
place[i]
, labeling stops with their historical years and switching the underlying dynastic map whenever you click a stop

### 2. CLI One-Command Screenshot & JSON Lookup (for Agent Tool Calls)

#
 Single-point poetic landmark screenshot

python3 skills/jiangshan-atlas/scripts/jiangshan.py --year 819 --place 蓝关 --out /tmp/languan_819.png

#
 Same-year multi-stop trajectory screenshot

python3 skills/jiangshan-atlas/scripts/jiangshan.py --year 763 --place 剑外,巴峡,巫峡,襄阳,洛阳 --out /tmp/dufu_763.png

#
 Multi-year space-time trajectory screenshot

python3 skills/jiangshan-atlas/scripts/jiangshan.py --year 1079,1080,1094,1097 --place 湖州,黄州,惠州,儋州 --out /tmp/sushi_exile.png

### 3. Browser JavaScript API (window.atlasAPI) & In-Browser WebMCP (navigator.modelContext)

In browser automation environments (Playwright) or WebMCP-enabled AI browsers (navigator.modelContext), the page automatically registersjiangshan_locate,jiangshan_inspect, andjiangshan_open_person, and exposeswindow.atlasAPI:

* window.atlasAPI.locate({ year, place, zoom? }): Drives the map to a single location or multi-stop trajectory and returns structured historical-geographic metadata.
* window.atlasAPI.inspect({ year, place, person?, stop? }): Read-only query returning the controlling polity, ancient prefecture, modern province/city, leg distances, person events, and canonical shareable URL.
* window.atlasAPI.resolvePlace(place, year?): Resolves ancient and modern names for cities, strategic passes, poetic landmarks, and battlefields.
* window.atlasAPI.openPerson(person, stop?)&window.atlasAPI.search(query): Opens a person chronicle on the map or searches across the entire atlas.

## Run Locally

No dependencies or build steps required. Clone and serve with any static HTTP server:

git clone https://github.com/DeanChensj/jiangshan-map.git

cd
 jiangshan-map
python3 -m http.server 8000

Then openhttp://localhost:8000in your browser.

## Run with Docker

No local dependency needed. Build and start with Docker Compose:

docker compose up -d --build

Then openhttp://localhost:8008(the port mapping8008:80is set indocker-compose.yml).

The image is a plainnginx:alpinethat serves this repository as static files:Dockerfilecopies the working tree into/usr/share/nginx/html, and.dockerignorekeeps the build context small by excluding.git,.github,data/,docs/,scripts/,skills/,workers/, Markdown files,geojson/demo.htmland the README demo images (assets/hero_demo_*.webp,assets/preview_*.webp) — the site does not need any of them at runtime.

To use another port, change theportsmapping indocker-compose.yml(e.g."9000:80") and rundocker compose up -dagain.

After pulling upstream changes, rebuild withdocker compose up -d --build. Without Compose:docker build -t jiangshan-map:latest .thendocker run -d -p 8008:80 --name jiangshan-map jiangshan-map:latest.

Note: the image is built locally; it is not published to any registry.

## GeoJSON Export (for Leaflet / MapLibre / QGIS)

The app ships its geometry as compact topology-deduplicated VLQ bundles. To use the vector layers in other projects, generate standard RFC 7946 GeoJSON (EPSG:4326, lon/lat) locally; the output goes togeojson/and is not committed. The export covers 403 BCE to 1948; later years and the modern province layer are not included. The prefecture layer (郡 / 州 / 府) is left out by default because it derives from CHGIS, whose terms forbid redistribution; add--with-prefecturesto include it for local academic, non-commercial use, and do not publish the result.

node scripts/export_geojson.js 
#
 or: node scripts/export_geojson.js <outDir>

node scripts/export_geojson.js --with-prefectures 
#
 adds the CHGIS-derived prefecture layer (local academic use only)

* snapshots/<id>.geojson— one file per territorial phase; each feature has abboxandlayer(polity/region, plusprefecturewith--with-prefectures),title,title_en,category,tint,anchor.
* index.json— every dynasty's phases withfrom/toyears (negative = BCE, no year 0) and the matching snapshot file.
* corridors.geojson(walls, canals, roads, sea routes),settlements.geojson,milestones.geojson,neighbors.geojson, andmodern/(rivers, lakes, hydro labels;appear/vanishgive the years historical river courses and lakes are shown).

To look up a point without loading every phase, usegeojson/jiangshan-locate.js: it loadsindex.jsonplus only the snapshot covering the year, then runs a bbox-filtered point-in-polygon test.

const
 
atlas
 
=
 
JiangshanLocate
.
create
(
)
;
 
// or create({ base: '<url of geojson/>' })

const
 
hit
 
=
 
await
 
atlas
.
locate
(
118.78
,
 
32.06
,
 
1415
)
;
 
// lon, lat, year

hit
.
polity
.
properties
.
title
;
 
// 明

hit
.
region
.
properties
.
title
;
 
// 南直隶

hit
.
prefecture
;
 
// null unless exported with --with-prefectures (then 应天府)

After exporting, serve the repository (python3 -m http.server 8000) and openhttp://localhost:8000/geojson/demo.htmlfor a Leaflet example: drag the year slider, click the map, or opendemo.html?year=1415&lon=118.78&lat=32.06to load, highlight and zoom automatically. Historical borders are schematic approximations, not surveyed boundaries. The data is GPL-3.0 except the prefecture-level boundaries; seeData Sources & License.

## Data Sources & License

Code and the data created by this project are released underGPL-3.0. One layer is not: the prefecture-level boundaries derived from CHGIS, which stay under CHGIS's own terms.

Layer

Source

License

Code (app, scripts, CLI, MCP server)

This project

GPL-3.0

Polity outlines (
polity
)

Started from 
aourednik/historical-basemaps
 (GPL-3.0), then redrawn by hand against historical texts

GPL-3.0

First-level divisions (
region
: 刺史部 / 道 / 路 / 省 …)

Drawn by hand from historical texts; the source of early versions was not recorded

GPL-3.0

Prefecture-level boundaries
 (
prefecture
: 郡 / 州 / 府, incl. Warring States and Qin commanderies)

Derived from 
CHGIS V6
 and the 
Robert M. Hartwell China Historical GIS
, simplified to 0.01° and edited by hand

Not GPL-3.0.
 Academic, non-commercial use only; do not redistribute. See below

Settlements, milestones, journeys, person chronicles, place lore

Compiled by this project from historical texts

GPL-3.0

Modern provinces

DataV GeoAtlas (Alibaba Cloud)

Subject to DataV GeoAtlas terms

Rivers, lakes, neighbouring countries

Public-domain data

Public domain

Terrain hillshade

Rendered by 
scripts/build_terrain_tiles.py
 from 
AWS Terrain Tiles
 (public-domain 
SRTM
, 
GMTED2010
, 
ETOPO1
); only shaded images at no finer than about 1 km per pixel are published

GPL-3.0 (images)

Guqin audio

Wikimedia Commons (
Liu Shui
, 
Pingsha Luoyan
, 
Yangguan Sandie
, 
Zuiyu Changwan
, 
Jiu Kuang
)

Public domain

Scholarly references (not data sources).Boundaries are checked against historical texts and Tan Qixiang'sThe Historical Atlas of China(谭其骧主编《中国历史地图集》). No map images or data from that atlas are included in this repository.

Prefecture-level boundaries (CHGIS).This layer is not covered by GPL-3.0 and is shown here for non-commercial, educational use. Do not republish it from this repository; if you need prefecture boundaries, download CHGIS from its official distribution (Harvard Dataverse) under its terms.scripts/export_geojson.jsleaves this layer out unless run with--with-prefectures. Cite it as:CHGIS, Version: 6. © Fairbank Center for Chinese Studies of Harvard University and the Center for Historical Geographical Studies at Fudan University, 2016.Provenance details:data/atlas/README.md.

Approximate boundaries.Historical territories and administrative boundaries are schematic approximations of broad jurisdictions, not surveyed borders. Do not cite them as precise or authoritative.

Reusing this project.For the GPL-3.0 layers, credit江山时序 Jiangshan Atlaswith a link tohttps://github.com/DeanChensj/jiangshan-mapand cite the upstream sources above. Screenshots that show the prefecture layer carry the CHGIS terms as well.

Rights holders.If you hold rights in any material here and believe it is used improperly, pleaseopen an issue; we will respond and remove it if needed.

Contributing: seeCONTRIBUTING.md(中文贡献指南) for repository structure, data conventions, and validation checks.

Report a data error: found a wrong year, place or description?Open a data correction issueand cite a source if you can.

Copyright © 2026 DeanChensj. Licensed under GPL-3.0 (seeLICENSE), except as noted above.