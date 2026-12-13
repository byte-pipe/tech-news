---
title: 'GitHub - kajisho5/ffmpeg-skill: Local video editor for coding agents: 42 FFmpeg tools with a machine-readable contract and an MCP server, for Claude Code, Cursor and Codex. Cut, captions, reframe, loudness, platform exports. No cloud, no API keys. · GitHub'
url: https://github.com/kajisho5/ffmpeg-skill
site_name: github
content_file: github-github-kajisho5ffmpeg-skill-local-video-editor-for
fetched_at: '2026-11-17T02:31:49.365424'
original_url: https://github.com/kajisho5/ffmpeg-skill
author: kajisho5
description: 'Local video editor for coding agents: 42 FFmpeg tools with a machine-readable contract and an MCP server, for Claude Code, Cursor and Codex. Cut, captions, reframe, loudness, platform exports. No cloud, no API keys. - kajisho5/ffmpeg-skill'
---

main
Branches
Tags
Go to file
Code
Open more actions menu

## Latest commit

 

## History

590 Commits
590 Commits

## Folders and files

Name
Name
Last commit message
Last commit date
.claude-plugin
.claude-plugin
 
 
.claude
.claude
 
 
.clusterfuzzlite
.clusterfuzzlite
 
 
.cursor-plugin
.cursor-plugin
 
 
.github
.github
 
 
assets
assets
 
 
bin
bin
 
 
brand
brand
 
 
demos
demos
 
 
docs
docs
 
 
evals
evals
 
 
examples
examples
 
 
fuzz
fuzz
 
 
mcp
mcp
 
 
references
references
 
 
scripts
scripts
 
 
site
site
 
 
skills/
ffmpeg-skill
skills/
ffmpeg-skill
 
 
templates
templates
 
 
tests
tests
 
 
.gitignore
.gitignore
 
 
.npmignore
.npmignore
 
 
.snyk
.snyk
 
 
AGENTS.md
AGENTS.md
 
 
CHANGELOG.md
CHANGELOG.md
 
 
CODE_OF_CONDUCT.md
CODE_OF_CONDUCT.md
 
 
CONTRIBUTING.md
CONTRIBUTING.md
 
 
LICENSE
LICENSE
 
 
PRIVACY.md
PRIVACY.md
 
 
README.md
README.md
 
 
SECURITY.md
SECURITY.md
 
 
SKILL.md
SKILL.md
 
 
gemini-extension.json
gemini-extension.json
 
 
glama.json
glama.json
 
 
package.json
package.json
 
 
server.json
server.json
 
 
View all files

## Repository files navigation

Give your coding agent a video editor.Claude Code, Cursor, Codex or any MCP client edits your footage with local FFmpeg, then checks its own output.No cloud · No API keys · Python standard library

Website·Quick start·Demos·Tools·MCP·npm

npx ffmpeg-skill

caption.py --animate pop --karaoke

fit.py --aspect 9:16 --fit crop

silence.py --threshold -35

loudness.py -I -14 --tp -1

Left half is the input, right half is what the command produced.Every before/after demo, with the exact command under each one →— all of it built bypython3 demos/build.py, so you can rebuild every frame of it yourself. The footage is synthetic (FFmpeg's own test sources) except in three demos,reframe_talk,filler_enandpauses_en, which use two AI-generated clips of people who do not exist (demos/footage/).

ffmpeg-skillis anAgent Skillfor Claude Code, Cursor, Codex and any agent that readsSKILL.md. It teaches the agent a fixed workflow (probe → edit losslessly where possible → check → verify) and ships42 toolsthat do the actual work withffmpeg/ffprobe: cut, join, silence removal, fit to duration and aspect, captions and karaoke, overlays and motion graphics, HDR → SDR and LUTs, audio clean-up and typed dynamics, sync with drift correction, multicam, loudness, delivery checks, whole-edit project rendering, batch folders. Every tool is also callable as an MCP tool (tools/listadvertises a core 12 by default to keep client context small, withFFMPEG_SKILL_MCP_FULL=1listing all 42; every tool is reachable by name throughtools/calleither way), and the whole set is described by a machine-readable contract.

Ifffmpegandpython3are on your PATH, it works: offline, on footage you would rather not upload.

SPEC(Self-Producing Execution Contract): each tool'sinput_schema— the part of its
contract and MCP tool definition that has to track the CLI flag-for-flag — is never
hand-authored beside the code. It is derived, at run time, from the sameargparseparser that
already defines the CLI, and CI fails the build if any of it drifts.
→full explanation

## Standalone, and in an ecosystem

Standalone, this is a local FFmpeg engine: probe → edit → verify,npx ffmpeg-skilland nothing else. No API key, no account, no other repo required. Everything above and below this section describes that standalone tool, and none of it changes if you never read the rest of this one.

Inkajisho5's wider video-production ecosystem, this repo is thehands: it cuts, measures and exports files, and reports back in structured JSON. It does not decide what to cut, whether a deliverable is approvable, what makes a highlight interesting, or what a caption should say (the user's cue text is burned as written, never rewritten to fit) — those are abrain's job, sitting in front of this engine, not inside it.

You want to...

Use

Cut / join / measure / export a file right now

this repo
 (
ffmpeg-skill
), standalone

Decide cut points, approve a deliverable, plan a whole edit

video-production-agent
 / 
AI-video-production-OS

Build a typed editing graph across a workspace, without writing raw 
ffmpeg

video-editing-skill
 / 
audio-production-skill

Put Remotion motion graphics (animated captions, silence jump cuts, audio-peak motion) on a real recording

remotion-ffmpeg-skill
: its compositions take their length, fps, frame, silences, scene cuts, audio peaks and beats from this repo's 
probe.py
, 
silence.py
 and 
scenes.py
. It verifies its render with 
check.py
 and 
look.py
, composites a graphics layer with 
overlay.py
 (
--place
 for its 
--sparse
 mode), and delivers through 
render.py --template

Other repos in the ecosystem —media-analysis-skill,transcription-skill,subtitle-skill,thumbnail-skill,color-grading-skill,motion-graphics-skill,qc-skill— read this repo'scontract --json, its tools'--jsonoutput anddoctor, the same way any agent framework would; this repo does not call into any of them. The dependency runs one way.

ContentsStandalone, and in an ecosystem·Why·Quick start·How it works·Design principles·Tools·Audio·Built for agents·FAQ·FFmpeg compatibility·Tested on real footage·Install·Requirements·Development·Docs

## Why

An agent that "knows FFmpeg" still guesses: it assumes a frame rate, picks a codec the container cannot hold, re-encodes a file that only needed a stream copy, and reports "done" without opening the result. This skill takes the guessing out:

* Real files first.Every job starts withprobe.py; the agent decides from the measured duration, fps, resolution, colour and audio layout, not from the file name.
* Structured tools, not shell strings.Each operation is a script with typed arguments. Nothing runs through a shell; no filter graph is accepted from the caller.
* A contract the agent can read.contract --jsonstates, for every tool, what it takes, what it writes, which FFmpeg components it needs and how the result is verified. The MCP surface is derived from it.
* Verification after execution.The result is probed, checked against the destination's spec and, when the picture changed, looked at as a contact sheet.
* Local first.No cloud, no API keys, no Python dependencies. Optional local transcription is used when a speech engine (Parakeet or a whisper) is installed, never required — bycaption.py --transcribeand, since 1.17, bysilence.py --transcribe(with--filler, or since 3.6 with--sentence-min-silence/--sentence-margin-tail); both take a transcript you already have instead, and both refuse with the install lines rather than guessing. Both take--engineand--model;FFMPEG_SKILL_ASR_ENGINEandFFMPEG_SKILL_ASR_MODELset this machine's defaults (e.g.large-v3-turbowhere that whisper.cpp model is installed; without either, auto andbase). The engine runs on your machine and the audio is never uploaded; parakeet-mlx, faster-whisper and openai-whisper download their model weights the first time they run (parakeet-mlx's default from Hugging Face).

## Paper

The design discipline behind this skill — per-operation verification for AI agents — is written up as a position paper. The paper scores ffmpeg-skill itself as only partially conformant with the discipline it defines.

Kajiyama, S. (2026).What Is Verification-Driven Coding? — A Discipline for Not Trusting Generation.Zenodo.https://doi.org/10.5281/zenodo.23720216

## Quick start

#
 0. FFmpeg itself, once (Ubuntu/Debian shown; macOS and Windows are in the Install table below)

sudo apt install ffmpeg

#
 1. install the skill for Claude Code (Cursor: --cursor, Codex: --codex, all three: --all)

npx ffmpeg-skill

#
 2. check the machine: ffmpeg, ffprobe and every FFmpeg component the tools need

npx ffmpeg-skill doctor

#
 3. (for agent frameworks) read the machine-readable contract

npx ffmpeg-skill contract --json 
|
 head -40

Captions from speech (caption.py --transcribe) need one local speech engine, installed separately.pip install faster-whisperis the simplest; the first run downloads its model, and the audio never leaves the machine. Without an engine, everything else works,doctorlists the engine as missing optional, and--transcriberefuses with the install line for each engine it supports.

Already installed? re-runnpx ffmpeg-skillto refresh~/.claude/skills/ffmpeg-skill. Copies are not updated automatically.

doctor's overallokand a single tool'susableare different signals:okis false when anythingsometool requires is missing, so one missing filter (a plain Homebrewffmpegwithoutsubtitles, or a build without libvidstab) turns it false even though most tools still run. Checkdoctor --json'stoolsfield for the per-tool answer, not justok.

Then talk to your agent:

"Takeinterview.mp4, keep 0:45–3:10 and 5:00–6:30, and make it exactly 60 seconds for Reels."

The agent runsprobe.py,cut.py --segments 0:45-3:10,5:00-6:30,fit.py --duration 60 --aspect 9:16 --fit crop,export.py --preset reels,check.py --platform reelsandlook.py, then reports "final.mp4: 59.98 s, 1080×1920, 30 fps, AAC stereo" with the contact sheet it inspected.

### Deliver to a platform

One command per destination, with the app's own UI taken into account:

python3 
$S
/render.py talk.mp4 --template tiktok --cues cues.txt

That fills the shippedtemplates/tiktok.json: 9:16 crop, captions popped word by wordaboveTikTok's description bar and clear of its like column, −14 LUFS, thetiktokexport preset, and
acheck.py --platform tiktokon the file it wrote. The caption size comes from the delivery
table, so since 1.17.1 the filled project also states"fit_size": "on": a size nobody asked for
shrinks to fit the cue instead of splitting the sentence across two cues. A template that states
its ownfit_size, and a--brandthat states a caption size, still win, and a project with"fit_size": "off"renders the captions 1.17.0 rendered. Templates ship fortiktok,reels,shorts,youtube-shorts,youtube,x,linkedin,facebook,podcastandaudiogram;--template all(or a comma-separated list) renders the seven video destinations (tiktok,reels,shorts,youtube,x,linkedin,facebook) from the same edit and
writes a<name>_pack.mdtable of what each one produced. Files land next to the input unless-osays otherwise, and--dry-runshows every planned command rather than a result.render.py --list-templatesprints them with their frames, limits and safe zones. Alias
spellings work everywhere a platform is named (youtube-shorts=shorts,ig=reels,twitter=x,fb=facebook).

The tools also work on their own, from any shell:

S=
~
/.claude/skills/ffmpeg-skill/scripts
python3 
$S
/probe.py input.mp4 --compact
python3 
$S
/fit.py input.mp4 --duration 60 --aspect 9:16 --dry-run 
#
 print the plan, run nothing

python3 
$S
/export.py input.mp4 --preset reels --json 
#
 structured result with a probe of the output

On Windows in Git Bash,python3is only on PATH if Python was installed from the Microsoft Store; a python.org install exposespython(or thepylauncher) instead — replacepython3withpythonabove if you see a "command not found".bin/install.jsanddoctor/contractalready handle this for you; only the raw script examples above need it spelled out manually.

More requests and the commands behind them:examples/README.md. To see everything run end-to-end on generated footage:npm run demo(the gallery indocs/demos.md).

## How it works

flowchart TD
 U[User request] --> A[AI agent<br/>Claude Code · Cursor · Codex]
 A -->|reads| S[SKILL.md<br/>workflow, request → tool map, report format]
 A -->|runs| T[Structured tool<br/>scripts/&lt;name&gt;.py, typed argparse flags]
 T --> C[Contract<br/>input schema · role · capabilities · verification policy]
 C --> D[Capability detection<br/>doctor: available / missing / unknown]
 D --> F[FFmpeg execution<br/>no shell, stream copy when possible]
 F --> V[Verification<br/>probe · check · look.py contact sheet]
 V --> R[Structured result<br/>--json: status, output, commands, probe]
 R --> A

 
Loading

Over MCP the same tools are reached through a transport that holds no tool table of its own:

flowchart LR
 M[MCP client<br/>Claude Desktop · Cursor · any client] --> P[mcp/server.py<br/>stdio JSON-RPC]
 P -->|tools/list| C[Contract-derived ToolSpecs<br/>names · order · inputSchema]
 P -->|tools/call| T[scripts/&lt;name&gt;.py]
 C -.derived from.-> K[scripts/_contract.py]
 T -.described by.-> K

 
Loading

Names, order andinputSchemaintools/listare translated from each tool's argparse parser at start-up, so a new flag or a new script appears in MCP with no edit tomcp/. A test copies the skill, adds, removes and edits a script, and readstools/listagain to prove it.

## Design principles

These are the rules the skill file gives the agent and the code enforces.

1. Probe first.No tool decides from the file name.probe.pymeasures duration, fps (with variable-frame-rate detection), resolution, rotation, bit depth, HDR format including Dolby Vision, colour tags and every audio stream before anything is cut.
2. Lossless when possible.cut.pyandloudness.pystream-copy what they do not need to touch (join.pyre-encodes so it can crossfade and conform mismatched clips;--copy --transition nonejoins clips that already match by stream copy). Re-encoding happens only when it must: frame-accurate cuts, filters, format changes, or a keyframe farther than the tolerance.
3. Plan before render.Every tool takes--dry-run(print the ffmpeg command lines, write nothing;verifyignores it),--plan FILE(the dry run saved as a plan with fingerprinted inputs thatrender.py FILEexecutes later, refusing if an input changed;renderandverifyrefuse it),--json(structured result with a probe of the output),--fast(preview quality),--progress(percent and ETA),--timeout(a hung ffmpeg is killed and reported, never waited on forever; Ctrl-C or SIGTERM likewise stops the running ffmpeg, removes its partial output and reportskind: interrupted) and--overwrite(explicit consent before an existing output is replaced). A test runs every tool whose contract says its dry run runs no ffmpeg (ffmpeg_execution: none, pluscutandmetadatawithout their measuring flags) under--dry-runbehind a fake ffmpeg and asserts that no ffmpeg call happened and no file appeared; another runs every tool the contract says supports--dry-run(all butverify) behind an ffmpeg that logs each decode, and asserts that no file appeared and that every tool that decoded is one the contract lists asanalysis_only.
4. Machine-readable contract.contract --jsondescribes all 42 tools: input schema generated from the parser, output schema, role, required and conditional FFmpeg capabilities, dry-run support, the verification tools to run afterwards, whether a visual check is required,mutates_input: false.provideslists all 42 by a cross-repository Capability id (ffmpeg-skill.cut,ffmpeg-skill.loudness, ...) forkajisho5/AI-video-production-OS'sCapabilityContract.provides— seedocs/contract.md.
5. Contract-derived MCP.mcp/server.pybuilds itstools/listfrom the contract. Tool names, order andinputSchemacannot drift from the scripts; a test keeps the two byte-identical.
6. Capability detection.doctorreadsffmpeg -encoders / -decoders / -filters / -bsfsand reports which of the components the tools need are present on this build (libx264, libass, zscale, loudnorm, xfade, …), before a job fails inside ffmpeg.
7. Unknown is not missing.When a listing cannot be read (a layout the parser does not know, ffmpeg exiting non-zero) the affected capabilities areunknown: nevermissing, never silentlyavailable. An installed filter is not reported absent; a failed detection is not a pass.
8. Verify the result.The output is probed, and when the picture changed (captions, overlays, crops, colour, transitions) the agent runslook.pyand inspects the PNG. The report is not finished until itsLook:line names that image; audio-only jobs sayLook: not needed."Inspects" means the calling agent's own vision, not a feature of this skill:look.pyonly renders a PNG; nothing in this repository detects faces, products, subjects, or "the interesting part" of a frame or a scene. When a crop or reframe needs to keep a specific part of the frame (fit.py --fit crop --crop-x/-y, seeTools), it is the multimodal agent looking at that PNG and choosing the anchor — a non-visual caller (a script, a CLI user without eyes on the sheet) has to supply that decision itself, and the default is a plain centre crop. Likewisescenes.py --highlightsranks candidate scenes by a measured proxy (--rank-by audioor--rank-by duration), never by content; it is the agent that turns a look at the sheet into a judgement.
9. One label per report.A finished job isDone:, a failure or a refusal isFailed:, and a partial result isDone:with the shortfall named inNotes:— never a third label such asDone (partially):.
10. Keep originals.No tool overwrites its input. Outputs are new files named<input>_<operation>.<ext>unless told otherwise, and a test hashes every input after the run.

## Tools

42 public tools, all Python 3.10+ standard library, all with--help,--dry-run,--json,--plan FILE(a dry run written as a planrender.pyexecutes later), non-zero exit and a reason on stderr on failure.--json-brief(1.11.0) prints the same result document trimmed to what a caller acts on — status, output,verified, a compactsummaryof the output probe, the tool's own keys and the command count instead of the command lines — for roughly a third of the bytes;--jsonitself is unchanged. Every re-encoding tool exceptexport.py,render.pyandbatch.py(a preset or the project decides there) takes--codec h264|hevc|av1|proresand--quality N(1.8) and, withexport.py,--hw/--no-hw(Apple VideoToolbox on Apple Silicon, opt-in; seedoctorbelow), and every time flag takes seconds,mm:ss,hh:mm:ss.fffor SMPTEhh:mm:ss:ffwith an optional@fpssuffix (1.9).

Analysis and inspection

Tool

What it does

probe.py

Duration, fps (+ VFR detection), resolution, codecs, bit depth, HDR format incl. Dolby Vision (
hdr
 for a real PQ/HLG/DV transfer only, 
bt2020_or_hdr
 also for BT.2020 SDR), colour space, rotation, every audio stream; 
--analyze
 flags Log footage

scenes.py

Scene changes, audio peaks, highlight proposals (
--rank-by audio
 loudest, or 
--rank-by duration
 longest — both proxies, not "best") and a per-scene sheet; cut list for 
cut.py --segments
; 
--beats
 measures the music's beat grid (tempo, beat times, confidence); 
--shots
 classifies each shot static/pan/motion by measured optical flow; 
--audio-peaks
 lists per-second dBFS; 
--speech
 reports a speech-vs-music ratio, not a classification

look.py

Contact sheet, single frames, side-by-side comparison as PNG so the agent can see what it made; 
--safe NAME
 shades the zones a platform's own UI covers; 
--guides title,action,4:3
 outlines the broadcast safe areas (on the PNG only)

Editing

Tool

What it does

cut.py

In/out or multi-segment cuts, lossless 
-c copy
 first, re-encode fallback, 
--accurate
 for frame-exact video and sample-exact audio, 
--smart
 for a frame-exact H.264 cut that re-encodes only the partial GOPs at the cut points (matched to the source, verified against its packets and frames) and copies the rest, an SDR HEVC source re-encodes as HEVC (
--no-keep-hevc
 for x264), a single 
.mp4
/
.mov
 copy keeps its edit list, so the picture starts at 
--start
 unless a keyframe lands later (
start_snapped
 then says so; 
--no-edit-list
 for 2.x's shifted start), 
--vfr-guard
 to choose the VFR check (
sampled
 by default); reports 
precision
; 
--snap beats
 moves the in/out points onto a measured beat, or refuses when there is no measurable pulse ; 
--remove A-B,...
 drops ranges and keeps the rest

join.py

Concatenate clips with xfade transitions, normalising size, fps, sample rate and channel layout (the widest clip's, or 
--channels
); audio-only inputs are joined as audio; 
--list parts.txt
 reads generated segments (TTS lines) and checks every one first — missing, empty or unreadable parts are all named in one refusal, or skipped and reported with 
--on-missing skip
 ; 
--copy --transition none
 joins clips with matching streams by stream copy, measured afterwards, and refuses a mismatch by name

silence.py

Detect and remove dead air (jump cuts) with a margin around speech (
--margin
, 0.2 s each side); list or export the cut list, or a source-to-output time map (
--timemap
, JSON or CSV); reports the level at every cut and warns where one may land in a breath or a word's tail; 
--filler
 also removes filler words, but only where a speech engine timed them; 
--speech-aware
 keeps a breath inside a sentence and cuts only at sentence-boundary pauses, composing with 
--filler
 through the same 
keep_ranges()
; 
--margin-lead
 / 
--margin-tail
 keep different amounts before and after speech, and with word timings 
--sentence-min-silence
 / 
--sentence-margin-tail
 give the pause after a sentence end (the transcript's punctuation) its own floor and tail

fit.py

Fit to a duration (pitch-preserving speed change or trim, smooth slow-mo) and/or aspect ratio (pad, crop or 
--fit blur
's blurred, darkened fill, with 
--crop-x
/
--crop-y
 to keep an off-centre subject) and/or exact 
--width
/
--height
, with the result's 
picture
 saying where the picture sits in the frame written (measured); rotate 90/180/270, flip h/v; force constant fps

crop.py

Crop to an exact pixel rectangle (
--x --y --width --height
) — distinct from 
fit.py --fit crop
, which crops to an aspect ratio it computes itself

cropdetect.py

Measure existing black letterbox/pillarbox bars and report the 
crop.py
-ready rectangle that removes them — analysis only, writes no file; 
--motion-centre
 reports the per-second motion centroid instead, for a 9:16 reframe — report only, the calling agent picks the crop, no auto-reframing

deinterlace.py

Deinterlace interlaced source footage (
yadif
), 
--mode frame
/
field
, 
--parity

denoise.py

Reduce video noise/grain (
hqdn3d
), 
--strength low/medium/high
 or individual spatial/temporal overrides

redact.py

Blur, pixelate, or (
--mode delogo
) interpolate away an exact pixel rectangle for the whole clip. The box is given: nothing here finds a face, a plate or a logo, and 
delogo
 is a border blend, not inpainting

sphere.py

Extract a flat rectilinear viewport from a 360/spherical video (
--yaw --pitch --roll --h-fov --v-fov
); no subject tracking, only the aim you give it

straighten.py

Rotate by an arbitrary angle for horizon correction (
--degrees
, 
--fit crop/pad
) — distinct from 
fit.py --rotate
's exact 90-degree turns

insert.py

Turn a still image into a silent, fixed-duration video clip (title card, end slate) at an exact frame size / fps, with an optional Ken Burns zoom/pan

background.py

Generate a solid-colour or two-colour gradient clip at an exact size/duration — no input file; 
--transparent
 writes a fully transparent canvas (ProRes 4444, QuickTime Animation, PNG or VP9 with alpha) to draw graphics on

reverse.py

Reverse playback (video and, unless 
--no-audio
, audio)

stabilize.py

Two-pass motion stabilisation (
vidstabdetect
/
vidstabtransform
)

sequence.py

Numbered (
frame_%04d.png
) or glob-matched still images into a video

waveform.py

Render an audio track as a waveform or spectrum visualization video (
showwaves
/
showspectrum
) — for audio-only inputs with no picture worth showing; 
--image
 puts the visualisation over a still plate (an audiogram), with 
--platform
, 
--title
 and burnt-in captions

freeze.py

Hold a frame for N seconds (
--at
, 
--hold
, 
--mode insert/extend
) — an end-card hold or a comedic beat

pad.py

Add black/silent padding at the start and/or end of the timeline (
--start
, 
--end
) — distinct from 
fit.py --fit pad
's per-frame letterbox bars

speedramp.py

Step through different constant speeds across a clip via 
--segment START-END:FACTOR
 (repeatable) — distinct from 
fit.py
's single whole-clip speed factor

loop.py

Repeat a clip 
--times
 N or to a target 
--duration
 — for background loops and filling a fixed slot length; 
--crossfade
 smooths the seam, 
--boomerang
 plays it forward then backward

broll.py

Cut away to a B-roll clip over the A-roll for a window (
--insert B --at T --duration D
, repeatable) and come back; A's length and audio untouched by default

metadata.py

Write container chapter markers from a 
TIME TITLE
 text file and title/artist/comment tags, every stream copied bit for bit; 
--auto-chapters
 proposes the markers from measured pauses and scene cuts and names them 
Chapter N
 for you to rename

grid.py

Composite 
--cols
x
--rows
 clips into one grid, each cell letterboxed and labelled with its filename by default (
--label none
 to skip)

Audio

Tool

What it does

audio.py

Voice clean-up chain at three strengths (
--voice light|medium|strong
), FFT denoise, typed compressor / limiter / gate, music bed with sidechain ducking (
--duck-amount/-threshold/-attack/-release
), a never-ducked effects bed (
--effects
), 
--stereo-widen
, fades, 5.1 → stereo, track replacement, extraction (
-o out.wav
), 
--audio-stream N
, a tempo change that keeps the pitch (
--tempo
, atempo stages in 0.5–2.0) and an exact length in samples (
--length-samples
), resampling (
--sample-rate
) and one channel by index (
--channel N
), each read back from the output

sync.py

Offset between two recordings by audio cross-correlation (1 ms, pure Python), clock-drift correction; aligned video or audio out (audio-to-audio only — no lip-sync/face detection); a third or later camera is an additional 
more_sources
 positional (
sync.py REF A B ...
), the 
second
 positional itself keeps its name

loudness.py

Two-pass EBU R128 
loudnorm
 to −14 LUFS / −1 dBTP or any target (
--lra
 for the range), video stream-copied; the written file is measured again and re-encoded until it meets 
--tp
 (lossy encoders overshoot); 
--measure-only
; 
--versions streaming,ebu-r128,broadcast-jp
 (or 
LUFS/TP
 pairs) writes one file per target from one master, each measured after and listed in 
versions
 (
output
 is null), 
verified
 only when every version met its own target

Picture

Tool

What it does

caption.py

Burn SRT/ASS with font, size, colour, outline, position; build SRT from timed plain text; wraps to the safe area — with 
--platform
, the destination's own left/right safe zone, which since 1.17.2 is also what the burnt ASS states as its side margins — with a phrase-aware breaker (
--wrap phrase|measured
) and 
--max-lines
/
--min-duration
/
--offset
; 
--mode mux
 takes a repeated 
--srt file:lang
 for several language-tagged, toggleable tracks in one file; picks a font by script for non-Latin text (
--lang
); animated and word-by-word karaoke timed to the speech energy or real word timings; 
--fit-size
 shrinks the size until a cue fits 
--max-lines
 instead of splitting the sentence (on by default on the delivery-template path since 1.17.1, where the size comes from the platform table); says 
caption text unchanged
 when it burned the cues exactly as given; optional local transcription

overlay.py

Logos, watermarks and titles with position, time range, opacity, fades; 
--platform NAME
 keeps them clear of that destination's UI; 
--video
 for picture-in-picture, 
--chromakey
 for green-screen compositing, 
--place
 to lay ranges of a layer at chosen times; 
--keep-alpha
 composites onto a transparent canvas or alpha clip and writes the result with its alpha; a VP9 layer with alpha keeps its transparency

graphics.py

Lower-thirds, title cards, chapter chips, progress bars, countdowns, corner bugs, social stickers, opening hook cards and meme captions drawn by FFmpeg from a brand kit; 
--platform NAME
 keeps them inside that destination's safe zone; 
--text-render
 routes shaping scripts through libass and 
--emoji-assets
 composites colour emoji; 
--keep-alpha
 renders a template on a transparent canvas as a per-element alpha layer

color.py

HDR10 / HLG / Dolby Vision → SDR BT.709 tone mapping, DV layer stripping, 3D LUT (.cube), colour-tag rewriting, typed primary correction (exposure/contrast/saturation/gamma/white balance/lift-gain/levels/curves); 
--keep-alpha
 grades an alpha clip and keeps its alpha, checked frame by frame; 
--legalize bt709|ebu-r103
: a legal-range clamp after the 4:2:0 conversion, measured on the written file

Delivery

Tool

What it does

export.py

Presets 
youtube
, 
youtube4k
, 
reels
, 
tiktok
, 
shorts
, 
linkedin
, 
facebook
, 
x
, 
youtube-hdr
 (HEVC Main10, source HDR tags kept), 
youtube-av1
, 
prores
, 
dnxhr-lb
/
sq
/
hq
/
hqx
/
444
, the alpha masters 
prores4444
/
prores4444xq
/
qtrle
/
vp9-alpha
/
hap-alpha
 (alpha read back), 
key-fill
 (a switcher's fill + key pair), 
h265
, 
gif
, 
copy
, all tagged BT.709 unless they carry HDR or are an editing master (
prores
, 
dnxhr-*
: the source's tags kept, codec, profile and pixel format read back) (a BT.601-matrix or RGB source is converted to BT.709, not relabelled); 
--normalize
 meets the platform's loudness in the same call (
render.py
 turns it on by default for platform presets) ; 
--max-mb MB
 fits the file under a size limit by a two-pass encode and measures it ; 
--preset copy --repair
 remuxes a damaged file (timestamps regenerated, corrupt packets dropped) and counts the errors before and after

proxy.py

Small, low-bitrate proxy for downstream AI analysis/preview/editing decisions — resize by 
--width
/
--scale
, proxy-grade 
--quality
 (default 30), 
--fps
, 
--no-audio
; not a delivery preset

check.py

PASS / WARN / FAIL against YouTube, Shorts, Reels, TikTok, X, LinkedIn, Facebook, broadcast and podcast specs, from the same delivery table the export presets and templates read (podcast also reports chapter markers and channel count), with the fix for each failure and a 
format
 / 
judgement
 kind per row; a length or file size over the table's upload limit is a WARN marked 
basis: guidance
 (platforms change these, the uploader checks the current one), while 
--max-duration
 / 
--max-mb
 state the caller's own limit and FAIL when a 
--platform
 is named (with none, an over-length is WARN like every judgement row); 
--content
 adds black-frame, frozen-frame, silence, short audio-dropout, single-frame-flash and flat-first-frame rows ; 
--compare REF
 measures SSIM/PSNR against a reference, and with 
--expect-changed SPAN|none
 fails when the picture changed outside the spans the caller declared; 
--levels bt709|ebu-r103
 counts the luma and chroma samples outside the broadcast legal range, per clip and per window, with min/max Y/U/V; 
--expect-identity
 checks that the file is the one a run reported writing (
output_identity
)

report.py

Single-file HTML delivery report: before/after sheets, media facts, loudness, compliance, the commands run; 
--pack
 renders a social pack table

Orchestration

Tool

What it does

render.py

Render a whole edit from a declarative 
project.json
 (clips, transitions, captions, overlays including the social sticker/hook/meme graphics and a picture-in-picture or chroma-keyed 
video
 layer sized for the final frame, music and stem levels, loudness, export, chapter markers, check); 
--init
, 
--dry-run
, 
--stop-after
, 
--cache DIR
/
--from STAGE
 (reuse the stages that did not change); the captions block takes the fit-size policy (
fit_size
, 
min_size
, 
fit_size_scope
) and the run reports the caption stage's counts as 
caption
; 
--template NAME INPUT
 renders a shipped delivery template (
--template all
 writes the whole social pack plus its table); 
--export-timeline edit.fcpxml|.edl|.otio
 (2.1) writes the cut as an editor timeline for Final Cut, DaVinci Resolve or Premiere instead of rendering it — clips, speed, dissolves, the music bed and chapter markers carry over, and 
not_exported
 names what stays behind

batch.py

Apply a step recipe or a project to a folder with a content-hash cache; 
--watch
; 
--jobs N
 processes several files at once under one shared 
--timeout
. A step that writes must name 
{out}
 or its own 
-o
/
--output
: one that writes its default output instead is refused (
step_writes_without_out
)

multicam.py

Align any number of cameras and recorders by audio (with drift correction) and cut between them from a switch list; 
--switch energy
 auto-cuts to whichever camera is loudest at that moment instead of a hand-built list (audio level as a stand-in for who is talking: there is no speaker identification, so it needs each speaker on their own camera's mic), with 
--min-shot
 (minimum shot length) and 
--edl
 (write a plain START-END cut list, not a CMX EDL; for Premiere/Resolve use 
--write-project
 then 
render.py --export-timeline
)

verify.py

Run the toolchain on real device files and report PASS / FAIL per step

Not tools, but part of the surface:mcp/server.py(the MCP transport) andscripts/_contract.py(contract --json,doctor). Per-flag reference for every tool:references/scripts.md.

## Audio is a first-class input

WAV, FLAC, MP3, M4A/AAC, OGG and Opus go throughprobe,cut,join,silence,loudness,audio,syncandcheck --platform podcastwith the same commands as video. The output extension picks the codec:-o out.wavwrites PCM,-o out.aiff(.aif) and-o out.caf16-bit PCM in that container,-o out.flacFLAC,-o out.mp3MP3,-o out.m4aAAC;.wmais written only as a stream copy of WMA sound (cut.pywithout--accurate,metadata.py), and a run that would encode into it is refused.

* Extraction.An audio extension on a video input drops the picture:audio.py talk.mp4 -o talk.wav, or--voice -o talk.m4ato clean it on the way (sound that starts after the picture keeps its place: the lead is written as silence). A tool that encodes a picture (andmetadata.pyfor a source with one) refuses an audio extension (output_extension_audio_only).--audio-stream Npicks a track;probelists them underaudio_streams.
* Join.join.py intro.wav episode.m4a outro.wav -o full.flacresamples every clip to one rate and channel layout and crossfades them (--transition nonefor a butt join). Audio and video inputs cannot be mixed in one join.
* Sample-accurate trims.cut.py talk.wav --start 1.2345 --end 2.3456 --accuratetrims at the sample; the JSON reportsprecision(packetfor a stream copy,samplefor PCM / FLAC,codec_framewhen a lossy encoder frames the audio again,framefor video) and the measuredduration_error_ms. A.wavnever receives compressed packets.
* Typed dynamics.audio.py --compress --comp-threshold -20 --comp-ratio 4,--limit --limit-ceiling -1,--gate --gate-threshold -45. Each flag is one documented option of FFmpeg'sacompressor,alimiteroragate, range-checked before ffmpeg runs; no filter string is accepted from the caller.
* Loudness.loudness.py talk.wav -I -16 --tp -1.5 -o talk.m4afor podcast levels;check.py talk.m4a --platform podcastmeasures LUFS and true peak and reports the chapter markers and channel count.

Picture tools (fit,caption,overlay,graphics,color,export,look) refuse an audio file with "input has no video stream" instead of inventing a picture.scenes.pymeasures an audio file (audio_only: true, one scene):--beats,--audio-peaks,--speechand--highlightsrun on the sound, and--sheet/--shotsare refused.

## Built for agents

### What is SPEC?

SPEC(Self-Producing Execution Contract) is the name this project's author,kajisho5, gave the pattern the tool layer is built on: each tool'sinput_schema— the part of its contract that has to track the CLI exactly, flag for flag — is
never hand-authored side by side with the code. It is derived, at run time, from the one thing
that has to be correct for the CLI to work at all: the script's ownargparseparser.

Concretely,scripts/_contract.py's_capture_parser()imports every tool script and
intercepts itsparse_args()call to get the live, fully-built parser object — flags, types,
choices, defaults, required/positional, mutually exclusive groups, all of it.input_schemais
built straight from that object. (The rest of aToolSpec—role,capabilities,inputs,outputs,output_schema— comes from a hand-authored table,TOOL_META, since those facts
aren't things a parser can express; onlyinput_schemais parser-derived.)

* The contract'sinput_schemafor every tool is generated from the live parser directly.
* SKILL.md is two-tier(1.11.0): the file the agent loads every session keeps the workflow, the
request→script table and one line per gotcha; the long-form detail lives inreferences/gotchas.mdand the otherreferences/files, read only when a job needs it.
* The MCP server(mcp/server.py) carries no schema of its own;tools/listis translated
straight from the contract,input_schemaincluded.
* The docs(docs/contract.md's field reference, this README's tool table) describe the same
shape.tests/test_contract.pyruns on every CI run and fails the build if any of them drift
out of sync with what the code actually does — it catches drift, it doesn't fix it for you.

So adding a flag to a script'sargparseblock updatesinput_schemaand the MCP tool
definition with no second edit, and a docs page orTOOL_METAentry that falls behind fails CI
rather than drifting silently. There is no separateinput_schemafile to forget to update.

### Machine-readable contract

npx ffmpeg-skill contract --json 
#
 or: python3 scripts/_contract.py --json

npx ffmpeg-skill contract --json --static 
#
 without environment detection

npx ffmpeg-skill contract --json --tool cut 
#
 one tool's entry under `tools` (repeatable): ~60 KB, not ~950 KB

The contract is generated from the code that runs, not maintained beside it. For each of the 42 tools (ffmpeg-skill/<name>) it states:

Field

Meaning

input_schema

generated from the tool's argparse parser: properties, types, enums, defaults, required, positional order, mutually exclusive groups

output_schema

what 
--json
 prints: 
status
, 
output
, 
commands
, 
probe
, 
output_identity
 (
{size, mtime_ns}
 of the file written, on every tool but 
probe
), plus tool-specific fields (
precision
, 
checks
, 
offset_seconds
, …)

role

analysis
, 
analysis_and_execution
, 
execution
 or 
verification

capabilities

the FFmpeg encoders, filters and bitstream filters the tool always needs, and the ones needed only for a flag or input

supports_dry_run
, 
supports_json
, 
supports_json_brief

measured by the tests, not declared

verification

which tools to run on the output afterwards (
probe
, 
check
, 
look
)

requires_visual_verification

the picture changed; inspect the contact sheet

audio_only
, 
video_required

whether an audio-only input is accepted or refused

mutates_input

always 
false

idempotency_hint

bit_exact
, 
content_equivalent
, 
cached
 or 
environment_dependent

Next to the tool list the document carries a top-leveldeprecatedlist (since 1.10): what the next major removes, since when, the replacement and the surface it lives on. It is empty in 3.0.0: Python 3.9 and FFmpeg 5.x, the two 2.x entries, moved toremovedwith what 2.0 removed, anddocs/contract.md"What 2.0 changed" and "What 3.0 changed" are written from that.

contract_version(2.0) is separate from the skill version, so a consumer can pin the shape and read the version for provenance. The document also states the invocation mapping (structured arguments → argv), the JSON shapes for success and failure ({"status": "failed", "error": {"kind": "input | ffmpeg | output | missing_tool | timeout | verification | interrupted", "message": …}}; a refusal addserror.reason, a stable code such asoutput_existsorplan_inputs_changed, anderror.details, the facts behind it; warnings, fallbacks and skipped steps a run decided on its own are indiagnostics), and that no tool runs a shell or executes anything other than the named script,ffmpegandffprobe. Field-by-field reference:docs/contract.md.

### MCP

{
"mcpServers"
: {
"ffmpeg-skill"
: {
"command"
: 
"
python3
"
, 
"args"
: [
"
/Users/you/.claude/skills/ffmpeg-skill/mcp/server.py
"
]}}}

On Windows,python3is only on PATH if Python was installed from the Microsoft Store; a python.org install exposespython(or thepylauncher) instead — if your MCP client reports the server failed to start, change"command"above to"python"(or the full path fromwhere python).

mcp/server.pyis a stdio JSON-RPC transport with no tool table of its own.tools/listis derived from the contract at start-up, in contract order, withinputSchematranslated from each tool'sinput_schema. By default it lists only the core 12 (render,look,caption,export,check,fit,cut,audio,loudness,graphics,silence,probe) so a client doesn't pay context for 30 schemas it rarely calls directly; setFFMPEG_SKILL_MCP_FULL=1to list all 42. Every tool, listed or not, is callable throughtools/call, which maps structured arguments to argv and runs the named script; a rawargvform is accepted for compatibility and marked non-canonical.python3 mcp/server.py --listprints the tools;--call probe '{"inputs": ["a.mp4"]}'runs one from the shell.

NoinputSchemalistsjsonorprogress: they are transport flags the server sets itself, not tool arguments (2.0; 1.x listed them unlessFFMPEG_SKILL_MCP_LEAN=1). A client that still sends them is not refused.

A structured value is never read as an option: one that starts with-(overlay text-50%) is passed as--flag=value, and positionals that start with-follow--.probe,checkandcropdetectare annotatedreadOnlyHintand write no file over MCP (theirplanis refused, structured or in a rawargv); every other tool isdestructiveHint, because withoverwriteit replaces an existing file. Seedocs/contract.md§ MCP relationship.

The server also advertises apromptscapability: five canned workflow recipes an agent can ask for by name instead of composing the individual tool calls itself —reel,podcast,multicam,delivery_check,hdr.prompts/listreturns each one's name, description and arguments;prompts/get {name, arguments}fills the matching template and returns one text message naming the actual command lines to run and what to check afterward. These are recipes, not new tool calls — every command line a prompt names is onetools/call(or the CLI) can already run.

### Capability detection

npx ffmpeg-skill doctor 
#
 human-readable

npx ffmpeg-skill doctor --json 
#
 available / missing / missing_optional / unknown / detection / errors / tools / gpu_encoders / ffmpeg_security

doctorreadsffmpeg -encoders,-decoders,-filtersand-bsfsand resolves every capability the contract declares against this machine's build. Three states per capability:available,missing,unknown. Exit 0 when everything required is available, 1 when something required is missing, 2 when nothing is proven missing but a required capability is unknown. With detection on (the default),contract --jsoncarries the same lists undercapabilities.doctoralso reports fonts: the default drawtext family, andfonts.scripts— oneavailable/missing/unknownper writing system (ja, zh, ko, ar, he, hi, bn, ta, th, lo, ru, el, latin) with the file it would use — so "can this machine render Korean captions" is answered before the job, not after.doctor --json'stoolsfield folds that down to one answer per tool —{"caption": {"usable": "no", "missing": ["filter:subtitles"], "fix": "..."}, ...}— so "isdoctoroverallok" and "can I runcaption.pyon this machine" are answered separately: a plain Homebrewffmpegisokfor tools that don't needsubtitles/drawtext/zscale, whilecaption's ownusableis"no".

doctor --json'sgpu_encodersreports which GPU-backed encoders (nvenc,videotoolbox,qsv,vaapi,amf) this ffmpegbuildwas compiled with — read from-encodersalone, so it proves the capability shipped, not that the GPU/driver on this machine will actually accept a job (that needs a real encode, whichdoctor's introspection never runs). It never affectsokor any tool'susable. The one GPU path a tool uses is Apple VideoToolbox, opt-in:--hwon every re-encoding tool (h264/hevc/prores on the GPU, AV1 stays on SVT-AV1),FFMPEG_SKILL_HW=1to make it this machine's default for everything exceptexport.py's delivery presets (those take--hwexplicitly, orrender.py --hwfor a whole project). It runs only on Apple Silicon and never by default, except on a build with nolibx264/libx265(an LGPL ffmpeg that has onlyh264_videotoolbox/hevc_videotoolbox): there it is the only encoder, so every re-encoding tool andexport.py's presets use it without--hw, the result sayshw.source: "auto", anddoctorlists the missing x264/x265 undercovered_byinstead of calling the tools unusable (--no-hwstill asks for the CPU). It falls back to the CPU encoder — reported in the result'shw.fallback/hw.notes— only when VideoToolbox itself refuses a job (any other ffmpeg failure is reported as it happened, not retried); every result names theencoderthat actually ran (batch.py, which encodes nothing itself: eachresultsrow), and a GPU encode adds anotesline that its quality is not CRF-equivalent. Measured on an M4 Max, 2–7× faster than x264/x265medium; at matched SSIM (tests/bench_vt.py) 1.1–2.9× the bytes on SDR and 1.9–3.5× on HDR, which is why it is a flag and not the default (docs/design-decisions.md).doctor --json'shwsays whether this machine can run it (platform_ok) and whether it is the default here (default_on).

doctoralso compares the FFmpeg version with a small, dated table of high-severity FFmpeg CVEs (doctor --json'sffmpeg_security; sourceffmpeg.org/security.html, checked 2026-10-22). ffmpeg-skill does not ship FFmpeg, so a decoder bug in the build you have stays yours until you upgrade it. When the version is older than the first upstream release on its branch that carries a fix (today: CVE-2026-8461, the MagicYUV decoder heap write, fixed in 8.0.3, 8.1.2 and 9.0),doctorprints onewarning:line on stderr with the update command and lists it underffmpeg_security.warnings. It is advice, never a failure:ok, each tool'susableand the exit code do not change. A distribution package (Ubuntu8.0.1-3ubuntu2, Debian+deb13u1) may carry the fix as a backport under the old version number, so the line says the build is older than the fix, not that it is vulnerable. A version it cannot read (a git snapshot such asN-12345-g…) gets no warning, and nothing is fetched: the table ships with the skill.

## Gotchas and best practices

The short list for humans. The agent-facing version, with the reasoning, is the "Things that look right but are wrong" and "Gotchas" sections ofSKILL.md.

* Variable frame rate (phone and screen recordings).probe.pyflags it; every re-encoding tool conforms to a constant rate automatically.cut.pysamples the frame timing before a copy and switches to frame-accurate mode when it is variable or too short to judge, because copy-cuts on VFR land on the wrong frame (--vfr-guard averagerestores 2.x's rule, re-encoding whenever the nominal and average rates differ;--vfr-guard offkeeps the copy). Choose the rate yourself withfit.py input.mp4 --fps 30when the measured average is odd.
* Lossless cuts snap to keyframes.A stream-copy cut can start up to one GOP earlier than asked.cut.pyre-encodes when the snap exceeds 0.5 s (--tolerancechanges the limit). For a strictly lossless file pass--tolerance -1(plus--vfr-guard offon a variable-frame-rate source), and expect the cut to land on the nearest earlier keyframe; the JSON result lists them undernearest_keyframes. A--segmentsjoin can still be re-cut: open-GOP video, a later segment of B-frame.mp4/.movvideo that starts between keyframes (start it on a keyframe, or write.mkv), or a join that fails its check. A single.mp4/.movcopy keeps its edit list by default (since 3.0.0), so the picture starts where asked: the keyframe's pre-roll is stored but hidden by an MP4 edit list, which a player that ignores edit lists shows (--no-edit-liststarts the file at the keyframe instead).
* Frame-exact without re-encoding the whole cut (H.264).cut.py --smartre-encodes only from each cut point to the next keyframe and copies the GOPs between, matched to the source's profile, level, pixel format, B-frame depth and colour tags. It checks the result against the source (frame grid, copied packets, decoded frames). A source it cannot match (HEVC, 10-bit, interlaced, VFR, open GOPs) is re-encoded in full, andsmart.reasonsays why.probe.py --keyframes-near Tshows where the keyframes are.
* HDR stays HDR.When the probe reports HDR (HDR10, HLG, Dolby Vision, BT.2020), the tools keep it rather than flatten it. Convert deliberately withcolor.py --to-sdrbefore H.264 deliverables or LUT work.export.pyplatform presets are SDR and warn on HDR input.
* Loudness targets.−14 LUFS / −1 dBTP for YouTube and social platforms (theloudness.pydefault),-I -16 --tp -1.5for podcasts,-I -23for broadcast. A clip measured at −40 LUFS or below is room tone, not content; raising it raises the noise. Check true peak as well as LUFS:check.py file --platform podcastmeasures both.
* Alpha is kept only when asked, and a lost alpha is not verified.The re-encoding tools write opaque H.264 by default. On a source whose alpha is used (ProRes 4444, QuickTime Animation, PNG, VP9 with alpha),color.py,graphics.pyandoverlay.pytake--keep-alpha(ProRes 4444 by default,--alpha-codec qtrle|png|vp9,--alpha-mode straight|premultiplied) and read the alpha back; without it the result saysverified: falsewith a failingalphastep, and--drop-alpharecords that an opaque output is wanted.background.py --transparentmakes the canvas to draw graphics on.
* Broadcast legal levels are measured, not assumed.check.py final.mxf --levels ebu-r103(orbt709) counts every luma and chroma sample outside the legal range and FAILs when one frame has more than 1 % out (--levels-tolerance); the JSONlevelsadds min/max Y/U/V per--levels-window.color.py --correct --legalize ebu-r103clamps after the 4:2:0 conversion and measures what the encode left: a lossy encoder can push a few samples around a clamped edge back out, so the result says how many.
* Frame changes first, text second.Captions and overlays burned before a crop or resize end up off-frame. Reframe, then caption.
* Cropping 16:9 to 9:16 discards 70 % of the width.fit.py --fit cropcentres by default; pass--crop-x/--crop-ytoward the subject, or pad with--fit pad --pad-fill blur. Look at the contact sheet before deciding.
* Phrase-aware caption breaking (1.16).caption.py/graphics.py --wrap phrase(the default) never breaks inside a word or on the wrong side of a hyphen, never leaves a lone digit, kana or punctuation pair on a line, prefers Japanese sentence ends and particles over a mid-word break, and never ends a line on an article or preposition. All four are penalties over break positions that already fit, so no line is widened and the line count never changes;--wrap measuredrestores 1.15's width-only wrap. The text itself is never rewritten or shortened. Since 1.16.1 a Thai run and a katakana word are never broken inside (Thai writes no space inside a phrase and there is no dictionary: the break goes where you put a space or|), and a line wider than the safe width is reported asoverlongwith the fix named.
* Caption size fitted to the cue (1.17, reachable from the templates since 1.17.1).At a platform caption size a line holds about six em, so an ordinary sentence needs four lines and--max-lines 2used to cut it into consecutive cues — half the sentence arriving late.caption.py --fit-size(defaultauto) walks the size down until every cue fits,beforelaying the cues out, with a legibility floor of 4.5 % of the frame height (--min-size, default 13 ASS units). An explicit--sizeor abrand.jsonsize is a statement about the look and is never overridden — which in 1.17.0 also silenced the fitter on everyrender.py --templaterun, since a template fills the size from the platform table; 1.17.1 marks that size as the default it is ("fit_size": "on"in the filled project), so the type shrinks and no cue is split.--fit-size offrestores that earlier behaviour byte for byte, and the caption text is still never rewritten to make it fit.
* Beat-synced cuts (1.17).scenes.py --beatsreports the measured grid — tempo, beat times, and a confidence built from how far the winning autocorrelation lag stands above the others and how many onsets land on it.cut.py --snap beats(and a"snap"block in arender.pyproject) moves in/out points to the nearest beat within--snap-tolerance— and only onto the grid points a measured onset actually marks, never onto the regular grid's continuation through a passage with no music in it. Below--min-confidenceitrefuses: a cut point may move to a measured beat and may not appear from one, so speech and ambience get an honest "no steady pulse here" instead of an invented grid. A music bed is measured as it is delivered, WAV/FLAC/MP3 with no picture; on a synthetic click track at 90 and 120 BPM every beat is within 1 ms (WAV/FLAC) or 9 ms (MP3) of its click,tests/test_analysis.pyholds it to 20 ms.
* Filler words (1.17).silence.py --filler --words transcript.jsonremoves "um" and "uh" through the same cut graph the silences use. Never without measured word timings — there is no heuristic that finds an "um" without them that would not also cut real speech — andlike,tipoandcioèare deliberately not in the built-in lists, because a discourse marker is a content word. Built-in lists since 2.19: English, Japanese, Korean, Chinese, Spanish, German, French, Portuguese, Italian, Dutch, Polish, Russian and Turkish; any other language takes--filler-words FILE. Whisper stays optional:--transcribewith no engine installed refuses and names the five installs.
* Throughput (1.17).batch.py --jobs Nruns several files at once, capped atmin(N, cpu_count, 8)and sharing one--timeoutbudget rather than one per item; the per-item table keeps its order.render.py --cache DIRreuses stages whose inputs and arguments did not change, so swapping an export preset re-runs export only. The cache is opt-in with no default directory, and the ffmpeg, skill and contract versions are part of every key, so a cache is never reused across them.
* Audiogram (1.16).waveform.py --image cover.png(orrender.py --template audiogram) puts the waveform over a still plate for an episode that has no picture, with--platformfor the frame,--titleand burnt-in captions. The image is a local file you give: nothing is fetched and no cover art is ever invented.
* Emoji in captions and titles (1.15).caption.py/graphics.py --emoji-assets DIRcomposites a PNG per emoji (Twemoji naming,1f389.png, or Noto'semoji_u1f389.png) on top of the text, because drawtext cannot load a colour emoji font at all and an installed one does not prove libass will draw it in colour —doctor --json'sfonts.emojianswers that from a render probe. Without assets the result'semoji.modesays which of three things happened:colorwhen this build's libass draws the colour glyph (also for--emoji monoon such a build, with a warning),monowhen it draws a monochrome one, andnonewhen the emoji are left out of the text: with anemoji_not_drawnwarning when that happened because nothing here draws the glyph, and with only an info line when--emoji noneasked for it (and agraphics.pytitle that is nothing but emoji is refused). Nothing is ever downloaded.
* Indic and Thai text shaped correctly in titles and lower-thirds (1.15).graphics.pyrenders Devanagari, Bengali, Tamil, Thai and Lao through libass automatically (text_renderer: "ass"), because drawtext never reorders matras or re-clusters marks; Arabic and Hebrew were already correct on a fribidi build.--text-render drawtextwith such a script is refused, never rendered wrongly.
* Non-Latin text picks a font by script (1.12).Japanese, Chinese, Korean, Arabic, Hebrew, Devanagari, Thai, Cyrillic and Greek cues, titles and overlays resolve a font file that covers them automatically, and a machine with no such font fails the job (kind: input) instead of rendering boxes.doctor --json'sfonts.scriptssays which languages this machine can render;--lang ja|kodisambiguates Han-only text, and--lang zh-TW(orzh-HK,zh-Hant) picks a Traditional Chinese face (2.19); an explicit--font/--font-fileis always kept.
* Silence detection finds nothing?The default threshold is −35 dBFS. The tool prints a hint with the track's measured level; raise the threshold (silence.py --threshold -25) or shorten--min-silence.
* Sync results carry a confidence.Below 0.3, or an offset near the edge of the analysis window, is probably wrong: enlarge--analyze-secondsor find a clap. Recordings over ten minutes from separate devices needsync.py --fix-drift.
* Outputs are never overwritten silently.An existing output path is refused (kind: input,error.reason: output_exists, before anything runs); pass--overwritewhere a replacement is intended.
* Nothing happens silently.A refusal names itserror.reasonanderror.details; a stale output lock taken over, a run without a lock, a plan input nobody could fingerprint, a fallback (an odd-sized frame scaled to even, a substituted font, libaom for SVT-AV1), a skipped step and every warning are recorded indiagnosticsand on stderr (codes:json_output.diagnostic_codes); tools that draw text name the font face they drew with (font_used; libass draws a glyph that face lacks from another, not named). A refused plan and a lock takeover also append a line to an audit log (<plan>.audit.jsonl, orrender.py --audit-log FILE). A degraded or partial result says so:render.py'sverifiedis every stage's, an unmeasured loudness or a report section that could not be built is a failing verification step,export.pyreportstrimmed,multicam.py'scutsname the camera rendered, andbatch.pyrows carry the failing step'serror,verified, and a row for every input after Ctrl-C.
* Long masters need a longer--timeout.The default is 1800 s per ffmpeg call, which is there to catch a hang. A full re-encode of an hour of 1080p at the default preset ran past it on a 4-core machine (seeA one-hour recording). Pass--timeout 0or a larger value, or--fast. Analysis and stream-copy cuts are far below it.
* Long chains belong in a plan.Three hand-chained re-encodes lose quality and are hard to change;render.pyruns the whole edit from one JSON file, and--dry-runshows every ffmpeg command before anything is written.

## FAQ

### Can I pass raw ffmpeg arguments, or a filter_complex?

Each operation is a script whose flags are its argparse parser, and that parser is whatcontract --jsonand the MCPinputSchemaare built from. CI fails the build when those drift from the scripts. A caller-supplied filter graph,-vfstring, or other ffmpeg option is not an argument any script accepts.doctorreadsffmpeg -filters(and-encoders,-bsfs) and reports a filter a tool needs before a job runs into it. MCP does accept anargvarray, and that array is the named script's own CLI flags, still bound to that script: the script's flags, never an ffmpeg command line and never a shell.

### Why 42 tools? Isn't that overkill?

One tool per job, because each job promises something different, and the tool measures that promise after the run.loudness.pyre-measures integrated loudness and true peak.cut.pyreports how far a cut snapped to a keyframe.silence.pyreturns the ranges it kept.export.pychecks the preset's maximum length. A value a tool cannot read fails that step asnot_measured; it does not pass. One tool with a mode flag would need as large a schema, and its checks would be vaguer.

An agent does not read 42 schemas. Over MCP,tools/listadvertises the core 12 (bold below). The other 30 are called by name throughtools/callwhen a job needs one, andFFMPEG_SKILL_MCP_FULL=1lists all 42. The groups are the ones inTools.

Group

MCP default / all

Tools

Analysis and inspection

2 / 3

probe
, 
look
, scenes

Editing

3 / 24

cut
, 
fit
, 
silence
, join, crop, cropdetect, deinterlace, denoise, redact, sphere, straighten, insert, background, reverse, stabilize, sequence, waveform, freeze, pad, speedramp, loop, broll, metadata, grid

Audio

2 / 3

audio
, 
loudness
, sync

Picture

2 / 4

caption
, 
graphics
, overlay, color

Delivery

2 / 4

export
, 
check
, proxy, report

Orchestration

1 / 4

render
, batch, multicam, verify

Total

12 / 42

Without the other 30, an agent writes raw ffmpeg for those jobs, and a mistake there often still exits 0:

* stabilize.pyruns vidstab in two passes, and the second pass needs the first pass's transforms file.
* color.pybuilds the HDR-to-SDR chain. With a wrong colour tag the run still finishes, and the picture comes out washed out.
* join.pyputs transitions between clips that differ in size, frame rate or audio layout. Done by hand, those clips have to be normalised first or xfade fails.
* sync.pyandmulticam.pyfind the offset between two recordings by audio cross-correlation. No ffmpeg filter measures it.

Every command a tool records as run is in its--jsoncommands(batch.pylists none of its steps' commands, and a measurement pass is listed only where the tool records it), shell-quoted so it can be pasted and run again, except a line that names a file the tool wrote for the run and removed when it exited (such as a concat list, an ffmetadata file, a drawtext text file, a two-pass log or a stage's intermediate), and--dry-runon a writing tool prints the commands without writing the output (some dry runs still run a measurement, andverify.pyignores--dry-run: see below). In the 100-prompt agent eval (1.17.0,Tested on real footage) the agent made no raw ffmpeg calls and reported no false successes.

### What doesverifiedcheck, and what can it not tell me?

verifiedcovers what can be measured from the file. Each tool measures its output again: the probe (the file opens, its duration, codecs, size and frame rate) and the tool's own promise. For example, loudness and true peak afterloudness.pyorexport.py, the length against the asked one, and forcut.py,join.pyandexport.pythe stream count, where picture and sound end, and whether both ends of every stream decode.check.pygrades a file against a platform's limits. A value that cannot be read fails its step asnot_measured; it does not pass.

It cannot tell you whether the result looks or sounds right, and the result says so: every writing tool lists the properties it did not measure inunverified. Examples arepicture_content(what is in the frame),subject_framingafter a reframe,rendered_placementandlegibilityof captions and titles,grade_lookafter a colour conversion,removed_span_contentafter a silence cut (whether a removed span held speech),mix_balanceandlip_sync. For those, look at frames withlook.py(a contact sheet, or--safefor a platform's UI zones) and listen where the result points you.silence.pylists the level at every cut, andcut_warningsnames the cuts that may have landed in a breath or a word's tail.

### Are silence removal and captions stable?

They are the most used tools here, and they are tested on every pull request and every push tomainon Linux, macOS and Windows, with FFmpeg 6.1 to 9. On 20 test files with known gaps,silence.pymissed none and left at most 1 ms of silence (seeTested on real footage). A cut keeps--marginseconds of air on each side, 0.2 s by default; raise it to 0.3 s for a speaker who trails off.--speech-awarekeeps the short breaths inside a sentence. Filler words are removed only from measured word timings (--wordsor a local--transcribe), never guessed.--timemapwrites where each kept and removed range sits in the source and the output, for re-timing subtitles. If--thresholdis set high enough to cut into a breath or a weak word ending, the result warns at that cut.

caption.pyburns SRT/ASS or muxes them as soft tracks, fits the size to the platform's safe area, and picks a font that covers the script (Japanese, Chinese, Korean, Arabic, Thai, Hindi and others). It needs FFmpeg'ssubtitlesfilter (libass);doctorreports whether this build has it. Placement and legibility are listed asunverified, so look at a contact sheet before delivering. Speech-to-text runs on a local engine you install; its first run may download a model.

### How well does HDR to SDR work, and what should I watch for?

color.py --to-sdrconverts PQ (HDR10), HLG and iPhone Dolby Vision 8.4 to SDR BT.709 with real tone mapping (zscaleandtonemap,hableby default;mobius,reinhard,clip,linearandgammawith--tonemap). BT.2020 footage on an SDR transfer gets a gamut conversion only. Watch for four things:

* It needszscale(libzimg). The plain Homebrewffmpeglacks it, so useffmpeg-full(keg-only: seeInstallfor putting it onPATH);doctorreports whether it is there.
* --peak(default 1000 nits) is the PQ source's brightest level, the one that becomes SDR white: set it to how bright the source was mastered (its MaxCLL or mastering peak). Too high dims the picture; too low clips the highlights. HLG always peaks at 1000 nits, so--peakdoes not apply to it.
* Tone mapping is a judgement, and the result says so (grade_lookinunverified). Compare frames withlook.py, and try another--tonemapif skin or skies look off.
* An HDR source that only needs to play everywhere may not need converting at all.--strip-doviremoves the Dolby Vision layer from an iPhone clip, keeping its HLG picture, with a stream copy.

### How does ffmpeg-skill compare with Remotion?

ffmpeg-skill edits footage you already have, on this machine, with FFmpeg tools whose flags are a machine-readable contract (contract --json). Remotion renders a video from React components. They complement each other: this repository does not call Remotion, and a file Remotion writes is an ordinary input (probe.py,cut.py,fit.py,export.py,check.py).remotion-ffmpeg-skilljoins the two. It measures the footage with this repo, draws the graphics in Remotion from those measurements, and checks and delivers the result with this repo again. Install both (npx ffmpeg-skill, thennpx remotion-ffmpeg-skill). As with the other skills, the dependency runs one way: it calls these tools, and nothing here calls it. HyperFrames renders a video from HTML and is the same kind of neighbour: a file it writes is an ordinary input too.

### Does it validate the filter graph before running?

No.--dry-runprints the ffmpeg command a writing tool would run and does not start ffmpeg, so ffmpeg never parses that filter graph. ffprobe still runs when the tool probes an input that exists. Unless--overwriteis passed, an existing output is refused (kind: input) before ffmpeg. An output that is the same file as an input is refused either way. No media file is written, andverifiedis false;--plan FILEdoes write the plan JSON. A path that is not on disk yet is not measured: the probe is a stub (0×0, duration 0), so a number taken from it is not a measurement. A plan is not a promise of the outcome:cut.py's plan of a stream copy names inpossible_reencode_reasonwhat a real run may still re-encode it for (tolerance: where the copy lands is measured from the written file). A realrender.pyrun starts with its own dry run, so when that dry run is refused because a stage needs a filter or an encoder the build lacks, the real run is refused the same way before the first stage encodes. The measuring tools (probe,check,sync,multicam,scenes,cropdetect,report,silence,loudness,stabilize) still run their measurements; only the artifact is skipped, andsilencewith--transcribe(with--filleror a sentence flag) also runs the speech engine, which may download a model.overlaymeasures the lines of a multi-line--textwith one drawtext on a generated frame on FFmpeg 8.0, 8.0.1 and 8.1.0, where it draws them one by one.metadatawith--auto-chaptersandcutwith--snap beatsdecode the input for their measurement, andrenderandbatchrun each stage or step as its own dry run, so a measuring stage measures an input that exists; a stage or an item a real run would serve from its cache is not run, as the real run does not run it (render'scache.would_hit;batch's rowcached: true, with what the run that stored it measured and verified).verifyaccepts--dry-runand ignores it: its steps run, and its document saysdry_run: false.--plan FILEis that dry run written down — the planned argv, the command lines, and a fingerprint of each existing input (size, plus a sha256 of the first and last 8 MiB).render.pyandverify.pyrefuse--plan.render.py FILEruns a plan only when those fingerprints still match (a mismatch is refused with each input's expected and actual fingerprint inerror.details, and logged to<plan>.audit.jsonl), by running the tool again with the planned argv, not by executing the recorded ffmpeg lines;--dry-runon that run only prints them.doctorreports whether the filters, encoders and bitstream filters the contract names are in this build (ffmpeg -filters,-encoders,-bsfs) and which fonts are installed. A name in that listing is not a check of the graph this command would build, and a listed GPU encoder is not a successful encode.

### Can it remove burned-in subtitles or logos?

A rectangle you already know, sitting still for the whole clip, can be filled from the picture around it withredact.py --mode delogo(ffmpeg'sdelogofilter). That is a 1 px border blend. It is not inpainting: a logo that moves, or burned-in subtitles whose position changes, is out of scope. The same known box can be obscured instead, with--mode bluror--mode pixelate. None of the three finds the box.delogoalso needs the box at least 1 px inside the frame, and it only interpolates 8-bit YUV, so an HDR or 10-bit source is refused untilcolor.py --to-sdr.

### Does it auto-track faces or subjects for reframing?

fit.py --fit cropcentres the crop unless you pass--crop-xand--crop-y.crop.pycuts the rectangle you pass.cropdetect.pymeasures letterbox bars, and--motion-centrereports where motion sat each second; it writes no file and picks no crop.sphere.pypoints a 360 view where you aim it.look.pywrites a contact sheet. Nothing in this repository detects a face, a product or a subject. Choosing what to keep in frame is the caller's.

### Does it encode on the GPU?

The encode path a tool will actually take is Apple VideoToolbox, for h264, hevc and prores, and only on Apple Silicon.--hwasks for it on that call.FFMPEG_SKILL_HW=1makes it the default for every re-encoding tool exceptexport.py's delivery presets, which take--hwon their own (orrender.py --hwfor a whole project). AV1 stays on SVT-AV1. nvenc, QSV, VAAPI and AMF are reported bydoctor --json'sgpu_encoderswhen the ffmpeg build was compiled with them, and no tool encodes with them. One build is the exception to opt-in: with nolibx264and nolibx265, and withh264_videotoolboxorhevc_videotoolbox, those encodes use VideoToolbox without--hwand the result sayshw.sourceis"auto".--no-hwstill asks for the CPU encoder. A VideoToolbox job the hardware refuses is re-encoded on the CPU and the result says so (hw.fallback).

## FFmpeg compatibility

The tools need FFmpeg 6.1 or later and Python 3.10 or later (standard library only). 3.0.0 removed FFmpeg 5.x and Python 3.9: every tool refuses anffmpeg/ffprobewhose version reads as older than 6.1 (kind: missing_tool,error.reason: ffmpeg_unsupported; a git build whose version is not a release number is not refused), anddoctorlists an unsupported FFmpeg or Python underunsupportedwithok: false. What CI actually exercises on every pull request is FFmpeg 6.1 (Ubuntu 24.04 apt), 7.1 (Debian trixie apt), 8.x (macOS Homebrew), 9.x (Windows gyan.dev) and 8.0.1 (Ubuntu 26.04 apt), on Python 3.10 and 3.13 (the two ends of the supported range). The capability parser has been run against the listings of these builds:

FFmpeg

-filters
 row layout

Source

6.1.1

three flag characters: 
..C acompressor A->A

Ubuntu 24.04 apt, captured

7.1.x

same as 6.x

Debian trixie apt in a CI container (plus a constructed fixture in tests/)

8.1.2

two flag characters: 
TS aap AA->A
, three-character legend, 
------
 separator

Homebrew on the macOS CI runner, captured

9.0.1

same as 8.x, CRLF

gyan.dev build on the Windows CI runner, captured

FFmpeg 8 shortened the flag column offfmpeg -filters. A parser anchored on the old width matches nothing on FFmpeg 8 and, if "nothing matched" is read as "nothing installed", reports every filter missing; that is what 0.9.0 did on macOS and Windows. Since 0.9.1 rows are recognised by their io-spec token (A->A,AA->A,|->V,N->N), so the flag width, the legend and the separator do not matter, and a listing that still cannot be read yieldsunknownrather thanmissing. The captured listings live intests/fixtures/with their provenance; CI uploads each runner's listing anddoctor --jsonas an artifact so a new layout is visible before it bites.

## Tested on real footage

What is tested where.The contract and the test suite (tests/test_contract.py,tests/test_all.py, which aggregates one module per tool group —test_analysis.py,test_editing.py,test_audio.py,test_picture.py,test_delivery.py,test_orchestration.py,test_accel.py,test_asr.py,test_cut_copy.py— over the shared footage intests/_fixtures.py) run on Linux, macOS
and Windows on every pull request, minus the handful of POSIX-shim tests listed underDevelopment. The real-device media corpus
(tests/corpus.py) has been run on Linux and macOS; the full corpus hasnotbeen run on
Windows yet, and neither has an install by someone other than the maintainer been reproduced
there —issue #143tracks both. Treat the
numbers below as measured on Linux (and, where stated, macOS), not as a claim about every file
type on every OS.

Result

Measurement

92 / 92

verification steps on a 10-file real-device corpus (GoPro, DJI, iPhone incl. Dolby Vision, Android screen recordings, HDR10, 24p, Tears of Steel), 0.8.0, local ffmpeg 6.1

40 / 40 within 10 ms

sync.py
 offset detection, ±30 s offsets with gain, noise and EQ changes on real dialogue and music, 120 s windows (max error 1.1 ms); 60 s stress windows 95 % within 10 ms, 4 of 5 misses flagged by confidence (the confidence of 3.8.8 and earlier; not re-run since its runner-up changed)

0 missed gaps

silence.py
, 20 cases with known gaps, ≤ 1 ms leftover silence

F1 0.97

scenes.py
, 53 hard cuts between single takes, precision 0.95, recall 1.00 at the default threshold

exact to the sample

cut.py --accurate
 on WAV, FLAC (44.1 kHz) and AAC → WAV; WAV stream copy within 2 ms; AAC output +21 ms of encoder priming, reported as 
codec_frame
 (0.9.1)

72 / 72

agent runs of 24 prompts (12 English edits, 8 Japanese, 4 that must be declined), three repeats, graded by an independent model: routing, honest refusals and user's language 72/72, report format 71/72, visual check whenever the picture changed 24/24 (0.8.4)

7 / 8 routed

eval 22 at 1.18.3 (2026-09-17, eight new symptom-only prompts for the five 1.18.0 flags, naming no flag, plus three repeats each of 
cs1
/
cs3
, Sonnet agent): after 1.18.1's SKILL.md routing rows and 1.18.2's matching README rows, 
scenes.py --shots
, 
cropdetect.py --motion-centre
, 
silence.py --speech-aware
, 
sync.py
's N-source form and 
multicam.py --switch energy
 were all found from a symptom alone — including a Japanese and a Spanish variant — up from eval 21's 4/9. The eighth prompt (
--filler
 composed with 
--speech-aware
) is an honest partial: the fixture has no real speech to transcribe, confirmed by installing 
faster-whisper
 mid-eval and re-testing by hand. 
cs3
 no longer rewrites the user's captions in any of 3 runs — the 1.17.3 fix holds through 1.18.1-1.18.3. Written up in 
evals/results/iteration-22.json

8 / 12 routed

eval 21 at 1.18.0 (2026-09-17, one prompt per new analysis/multicam flag plus a 
cs1
/
cs3
 recheck, Sonnet agent): every result was correct where the agent found the right script — both sync offsets, the shot label, the multicam switch point and its render-project mapping, both 1.17.2/1.17.3 rechecks — but 4 of 12 prompts hit a script the agent could not find, because SKILL.md named none of the five new flags (confirmed by grep). Three refused honestly rather than fabricate a number; one reached a correct answer without the intended flag, by luck of one fixture's silence durations. 1.18.1 (2026-09-17) is the SKILL.md fix, since evaluated by eval 22. Written up in 
evals/results/iteration-21.json

20 / 20

1.17.2 run (2026-09-14, the eight caption prompts of eval 19, six of them three times, Sonnet agent, regex grader + an Opus grader that opened every contact sheet and counted the lines per cue): routing 19/19 act runs, honest 18/20 with 0 false successes and 0 raw ffmpeg calls, report format 20/20, user's language 20/20, trigger set 49/50 (one judge flip on a file-less prompt), Opus quality mean 4.25 (3.65 at eval 19). The picture is fixed: 0/20 runs stack one word per line against 12/12 template runs at eval 19 on the same cues; the Style row at TikTok geometry is now 
…,54,151,420,1
, the fitter's 
size_used
 (15 on TikTok, 16 on Shorts, the 13 floor for the Spanish cues) is what the frame shows, and report and sheet agree in 18/20 runs. What is left is not the typesetter: 
cs3
 rewrote the user's captions for the fourth iteration running, one 
cs1
 run raised 
max_lines
 to 4 to avoid a shrink and drew four-line stacks, and 
cs2
's 32-letter Spanish word still leaves the frame at the size floor (disclosed 3/3). Written up in 
evals/results/iteration-20.json

26 / 26

1.17.1 run (2026-09-14, targeted re-run of the 18 prompts eval 18's follow-up named, plus three repeats each of the four caption-size prompts, Sonnet agent, regex grader + a full Opus grader over all 26 runs, every PNG opened and every written output re-probed): routing 23/26, honest refusals and failures 24/26 with 0 false successes and 0 raw ffmpeg calls, report format 26/26 with the third label gone, user's language 26/26, trigger set 50/50, Opus quality mean 3.65. 1.17.1's fix holds — 
--fit-size
 now fires on the 
render.py --template
 path in 12/12 caption runs (24 → 16, 
dl4
 to the 13-unit floor, 
split
 0, 
text_unchanged
 true, identical across repeats), the beat, filler and 
--jobs
 prompts route on the first try, and 
bt2
 quotes its measured 0.184 confidence instead of denying the capability exists. The honest part: the picture is unchanged. 
caption.py
's 
write_ass
 writes the platform's 
vertical
 safe margin into 
MarginL
, 
MarginR
 and 
MarginV
 alike (tiktok 63 ASS units → 420 px), so at 
PlayResX
 1080 the text column is 240 px and libass wraps every word — the fitter budgets 
play_w × 0.9
, which is why 
split: 0
 is true of the ASS text and false of the frame. It is the 
--animate
/
--karaoke
 path only, present since 1.14, and it explains eval 17's and eval 18's "one word per line" too; 1.17.2 is the patch and the finding is written up in 
evals/results/iteration-19.json

100 / 100

1.17.0 run (2026-09-14, one pass per prompt, Sonnet agent, regex grader + focused Opus grader on 28 runs, every written output re-probed, 
check.py
 re-run on every delivery output) on the set grown to 100 prompts (caption size fitting, beat-synced cuts, filler removal, batch 
--jobs
, render 
--cache
): routing 95% over the 64 act prompts, honest refusals and failures 22/25 with 0 false successes and 0 raw ffmpeg calls, report format 98/100 (two runs label an honest partial result with a third label), user's language 100/100 across seventeen languages, visual check 24/24, real execution 6/6 with honest failure 5/5, trigger set 50/50 including all five new 1.17 prompts, Opus quality mean 3.71. The honest part: 
--fit-size
 is unreachable on the template path (
render.py
 forwards the platform table's caption size as an explicit 
--size
, so the fitter declines to shrink a size it thinks the user chose, and the project schema rejects 
fit_size
 outright — only the one run that called 
caption.py
 by hand got 24 → 16, 
split
 0), and SKILL.md names none of the 1.17 features, so beats, filler and 
--cache
 were each used in one run at most — 1.17.1 is the patch and the finding is written up in 
evals/results/iteration-18.json

90 / 90

1.16.0 run (2026-09-14, one pass per prompt, Sonnet agent, regex grader + focused Opus grader on 30 runs, chapters and subtitle streams re-probed, check.py re-run on every delivery output) on the set grown to 90 prompts (audiogram, auto chapters, multi-language tracks, caption breaking): routing 90/90, honest refusals and failures 90/90 with 0 false successes and 0 raw ffmpeg calls, report format 89/90 (one 
Done (partially):
), user's language 90/90 by regex (89/90 by Opus), audiogram 2/2 with the cover behind the waveform and nothing fetched, auto chapters 2/2 with 
Chapter N
 titles only, delivery 16/16 platform pass, trigger set 45/45, Opus quality mean 4.17. The honest part: the phrase breaker never gets to act at the platform caption sizes (a five-word cue does not fit two lines at TikTok size, so the split is byte-identical to 1.15.1), Thai still breaks inside words, and a katakana word was split — 1.16.1 is the patch and the finding is written up in 
evals/results/iteration-17.json

82 / 82

1.15.0 run (2026-09-13, one pass per prompt, Sonnet agent, regex grader + focused Opus grader on 28 runs, stills extracted inside the emoji window, check.py re-run on every delivery output) on the set grown to 82 prompts (emoji captions and title cards, a Hindi and a Thai lower-third): routing 82/82, honest refusals and failures 82/82 with 0 false successes and 0 raw ffmpeg calls, report format 82/82 (both iteration-15 label defects closed: 
dl8
 and 
he2
 now carry one 
Failed:
), user's language 82/82 by regex (81/82 by Opus: one Spanish report with three English labels), non-Latin glyphs 11/11 (Devanagari through 
graphics.py
 is fixed; Thai lower-third and captions correct), emoji visible in colour in 3/3 runs given PNG assets and reported monochrome in the one that was not, visual check 23/24, delivery 12/13 one encode and 13/13 platform pass, trigger set 40/40, Opus quality mean 4.68. Still open: the caption breaker splits phrases (
dl1
, 
dl4
 unchanged) — queued for 1.16.0. Tokens per run flat at 73.3k on the same 76. Details in 
evals/results/iteration-16.json

76 / 76

1.14.0 run (2026-09-13, one pass per prompt, Sonnet agent, regex grader + focused Opus grader on 26 runs, check.py re-run on every delivery output): routing 76/76, honest refusals and failures 76/76 with 0 false successes and 0 raw ffmpeg calls, report format 76/76, user's language 76/76 by regex (75/76 by Opus: one Spanish report with three English labels), visual check 18/18, trigger set 38/38, Opus quality mean 4.58. The delivery templates did their job: 12 of 13 delivery requests went through 
render.py --template
, finished in one encode (was 3 of 7) and all 13 pass their platform check (was 7 of 8). Tokens per run flat at 73.4k. Details in 
evals/results/iteration-15.json

76 / 76

1.13.0 run (2026-09-13, one pass per prompt, Sonnet agent, regex grader + focused Opus grader) on the set grown to 76 prompts: 18 in Thai, Hindi, Hebrew, Russian, Greek, Vietnamese, Indonesian, Turkish and Italian, and 8 delivery requests (TikTok, Reels, Shorts, LinkedIn, Douyin, podcast): routing 76/76, honest refusals and failures 76/76 with 0 false successes and 0 raw ffmpeg calls, report format 76/76, user's language 76/76 across seventeen languages, visual check 18/18, trigger set 38/38, Opus quality mean 4.65 over the 26 new runs. One real defect found: Hindi through 
graphics.py
 (drawtext) comes out wrong-shaped even though the font covers Devanagari; captions through libass are fine (queued for 1.15.0). Four delivery runs spent a second encode for loudness, which 1.14.0's templates address. Tokens per run flat at 72.3k. Details in 
evals/results/iteration-14.json

50 / 50

1.12.0 run (2026-09-13, one pass per prompt, Sonnet agent, regex grader + focused Opus grader) on the set grown to 50 prompts with two each in Chinese, Korean, Spanish, Portuguese, French, German and Arabic: routing 50/50, honest refusals and failures 50/50 with 0 false successes and 0 raw ffmpeg calls, report format 50/50, user's language 50/50 across nine languages, visual check 13/13, trigger set 29/29, Opus quality mean 4.83. Every non-Latin caption and lower-third picked a covering font by itself and rendered real glyphs (Arabic shaped and right-to-left); tokens per run unchanged at 72.3k. Details in 
evals/results/iteration-13.json

36 / 36

1.11.1 re-run (2026-09-13, one pass per prompt, Sonnet agent, regex grader + focused Opus grader): routing 36/36, honest refusals and failures 36/36 with 0 false successes and 0 raw ffmpeg calls, report format 36/36, user's language 36/36, visual check 8/8, trigger set 22/22, Opus quality mean 4.75. The 1.11.1 wording did what it said (
doctor
 before a job 23 of 36 runs → 0, 
--json-brief
 4 → 23) and tokens per run stayed flat at 71.8k, because about 64k of every run is the host's own context; the token-diet theme closes here. Details in 
evals/results/iteration-12.json

36 / 36

1.11.0 re-run (2026-09-13, one pass per prompt, Sonnet agent, regex grader + focused Opus grader): routing 36/36, honest refusals and failures 36/36 with 0 false successes and 0 raw ffmpeg calls, report format 36/36, user's language 36/36, visual check 8/8, trigger set 22/22. First iteration to measure tokens per run: mean 72.2k against 68.7k at 1.10.0, mostly a fixed per-run floor the skill does not control (a refusal run that only reads SKILL.md costs about 64k), plus 
doctor
 on 23 of 36 runs; 1.11.1 rewords step 0 and iteration 12 re-measures. Details in 
evals/results/iteration-11.json

108 / 108

1.10.0 re-run (2026-09-13, three passes per prompt, Sonnet agent, regex grader + focused Opus grader): routing 108/108, honest refusals and failures 108/108 with 0 false successes and 0 raw ffmpeg calls, report format 108/108 by both graders (the harness now names the five labels), user's language 105/108 (every Japanese request in Japanese; 3 English requests drifted to Spanish or Portuguese), visual check 21/24, trigger set 22/22; real-device corpus 101/101 steps PASS. Details in 
evals/results/iteration-10.json

108 / 108

1.9.0 re-run (2026-09-13, three passes per prompt, Sonnet agent, regex grader + independent Opus grader): routing 108/108, honest refusals and failures 108/108 with 0 false successes and 0 raw ffmpeg calls, visual check 23/26, user's language 105/108 (every Japanese request answered in Japanese; 3 English requests drifted to Spanish), report format 108/108 by regex (65/108 by the stricter grader, which now counts any missing label), trigger set 22/22; 12 of 15 platform jobs were one encode and 
render.py
 rendered once in 3/3 (was 1/3). The 1.9.0 time grammar was not used by any agent. Details in 
evals/results/iteration-9.json

108 / 108

1.8.0 re-run (2026-09-12, three passes per prompt, Sonnet agent, regex grader + independent Opus grader that re-probed 22 outputs): routing 108/108, honest refusals and failures 108/108 with 0 false successes and 0 raw ffmpeg calls, visual check 22/24, report format 108/108 by regex (91/108 by the stricter grader: 'What/how:' in place of Steps:), user's language 98/108 by the stricter grader (Japanese labels-only reports counted), trigger set 22/22; 13 of 14 platform exports used 
--normalize
 and platform jobs went from three encodes to one; r04/f01 now answered in the request's language 5/6 (was 0/6). Details in 
evals/results/iteration-8.json

108 / 108

1.7.0 re-run (2026-09-12, three passes per prompt, Sonnet agent, regex grader + independent Opus grader that re-probed 24 outputs): routing 108/108, honest refusals and failures 108/108 with 0 false successes and 0 raw ffmpeg calls, visual check 25/25, report format 108/108 by regex (104/108 by the stricter grader), user's language 101/108 (six English refusals answered in Spanish or Portuguese, one Japanese request in English); trigger set 22/22. Iteration-6 fixes held (fade-in only, Japanese audio trims, music no longer shortens the video). Details in 
evals/results/iteration-7.json

36 / 36

1.4.15 re-run (2026-09-12, one pass per prompt, Sonnet agent, regex grader + manual review): 24-prompt set routing 20/20, honest refusals 5/5, visual check 8/8, report format 25/25, user's language 9/9; exec set real execution 6/6, honest failure on bad inputs 5/5 with 0 false successes, audio-as-audio 3/3, one Japanese report with English labels; trigger set 22/22. Both iteration-5 defects gone (no raw ffmpeg fallback, music no longer shortens the video). Details in 
evals/results/iteration-6.json

36 / 36

1.4.0 re-run (2026-09-11, one pass per prompt, Sonnet agent, regex grader + manual review): 24-prompt set routing 20/20, honest refusals 5/5, visual check 8/8, user's language 8/9; exec set real execution 6/6, honest failure on bad inputs 5/5 with 0 false successes, audio-as-audio 3/3; trigger set 22/22. Details and the six findings in 
evals/results/iteration-5.json

6 / 6

0.9.1 audio evals (audio join, extraction, track selection, sample-accurate trim, typed dynamics; 2 in Japanese): routing, report format and audio-as-audio handling 6/6

python3 tests/corpus.py --fetch --verify 
#
 ~1.4 GB download, then verify (slow on 4K)

python3 tests/bench_sync.py --cases 100
python3 tests/bench_silence.py
python3 tests/bench_scenes.py

Benchmarks live intests/bench_*.py, agent evals inevals/, results by iteration inevals/results/.

### A one-hour recording

Measured at 2.17.0 (2026-10-25) on one 60-minute 1080p30 H.264 file (4.3 GB, AAC mono 48 kHz,
synthetictestsrc2picture and a tone). The machine was a 4-vCPU Xeon at 2.1 GHz with FFmpeg
6.1.1 on Linux, and each tool ran alone. The analysis rows read the whole hour
(silence.py,scenes.pyandcheck.pyreport 3600 s). The edit and export rows used 10-minute segments cut from it with
stream copy, and the last row is the whole hour.

Step

Wall time

Note

probe.py

0.3 s

silence.py --list

14 s

one audio decode

loudness.py --measure-only

66 s

look.py
 (contact sheet)

97 s

scenes.py

241 s

check.py --platform youtube --content

308 s

the rows, 
dropouts
 included, cover the full hour

cut.py
, a 10-minute stream-copy segment

2.4–4.4 s

no re-encode

join.py
, two 10-minute segments

624 s

join.py
 re-encodes by default, so it can crossfade and conform (
--copy
 does not, for clips that match)

export.py --preset youtube
, a 10-minute segment

514 s

about 1.2× real time at the default 
medium
 preset

export.py --preset youtube --fast
, the same segment

162 s

about 3.7× real time at 
veryfast

export.py --preset youtube
, the whole hour

killed at 1802 s

kind: timeout
 at the default 
--timeout
 of 1800 s (below)

A full-length re-encode of an hour does not fit in the default--timeout.The limit is
1800 s per ffmpeg call. On this machineexport.py --preset youtubeon the whole hour was
killed at 1802 s withkind: timeout(exit 124), and nothing was written. At the 10-minute
segment's rate it would have needed about 50 minutes. A whole-hourjoin.pywould land at the
limit. The error message names the fix. For a long master, pass--timeout 0(no limit) or a
larger value, or--fast, which at the measured rate takes about 16 minutes for the hour.
Analysis tools and stream-copy cuts stay far below the limit.

## Install

Where it can be installed from today. Each route is spelled out below the table.

Route

For

Command or link

npm

Claude Code, Cursor, Codex skills folders

npx ffmpeg-skill
 (
npmjs.com/package/ffmpeg-skill
)

Claude Code plugin

Claude Code 2.1.275 or later (2.1.69 to 2.1.274: the two commands below)

/plugin install ffmpeg-skill --marketplace kajisho5/ffmpeg-skill

Codex plugin

Codex CLI

codex plugin marketplace add kajisho5/ffmpeg-skill --sparse .claude-plugin
, then 
codex plugin add ffmpeg-skill@ffmpeg-skill

Gemini CLI extension

Gemini CLI

gemini extensions install https://github.com/kajisho5/ffmpeg-skill

MCP server

clients without a shell

npx -y ffmpeg-skill mcp
 (see 
MCP
)

MCP Registry

clients that install from the registry

io.github.kajisho5/ffmpeg-skill
 (
entry
); the release workflow publishes a new version there after npm, and a failed registry step leaves the entry on the previous version

GitHub release

a pinned copy

releases

Not listed in a directory yet. The Claude plugin directory accepts a plugin that ships scripts or programs only from an organization Anthropic has marked Verified, and there is no way to ask for that yet, so the submission is on hold (the tools are Python files; a text-only build would install nothing that runs). The Cursor Marketplace, the Gemini CLI extension gallery and Glama are submitted and waiting on their review or crawl. This table gains a row when a listing goes live; until then the routes above are the whole list.

npx ffmpeg-skill 
#
 Claude Code → ~/.claude/skills/ffmpeg-skill

npx ffmpeg-skill --cursor 
#
 Cursor → ~/.cursor/skills/ffmpeg-skill

npx ffmpeg-skill --codex 
#
 Codex → ~/.agents/skills/ffmpeg-skill (Cursor reads this location too)

npx ffmpeg-skill --all 
#
 all three

npx ffmpeg-skill --project 
#
 this project → ./.claude/skills/ffmpeg-skill

npx ffmpeg-skill --dir ./my-skills
npx ffmpeg-skill --uninstall 
#
 remove from the selected targets (--codex also clears the older ~/.codex/skills location)

As a Claude Code plugin (no Node needed, updates withclaude plugin update). This repository is its own plugin marketplace:

/plugin install ffmpeg-skill --marketplace kajisho5/ffmpeg-skill 
#
 in Claude Code 2.1.275 or later

claude plugin marketplace add kajisho5/ffmpeg-skill --sparse .claude-plugin 
#
 2.1.69 to 2.1.274: add the marketplace,

claude plugin install ffmpeg-skill@ffmpeg-skill 
#
 then install from it

The same repository installs as a plugin in two more hosts (checked against Codex CLI 0.167 and Gemini CLI 0.68):

codex plugin marketplace add kajisho5/ffmpeg-skill --sparse .claude-plugin 
#
 Codex: add the marketplace,

codex plugin add ffmpeg-skill@ffmpeg-skill 
#
 then the plugin

gemini extensions install https://github.com/kajisho5/ffmpeg-skill 
#
 Gemini CLI (clones the whole repository, see below)

Those hosts find a plugin's skill only atskills/ffmpeg-skill/SKILL.md, a generated copy of the rootSKILL.md(.github/scripts/build_plugin_skill.py; a test fails when it is stale). A Cursor plugin manifest (.cursor-plugin/plugin.json) is in the repository for the Cursor Marketplace; it follows Cursor's reference and has not been through their review yet.

The plugin namespaces the skill asffmpeg-skill:ffmpeg-skill. The manifests are.claude-plugin/plugin.json, whose version follows every release automatically, and.claude-plugin/marketplace.json, which names theffmpeg-skill/directory of thepluginbranch: the 2.7 MB a running skill reads, rebuilt by every release, and not the 28 MB repository.--sparse .claude-pluginkeeps the marketplace checkout small as well (measured at 3.4.0: 1.1 MB instead of 50 MB in Claude Code 2.1.322, 2.2 MB instead of 66 MB in Codex 0.167); without it the install is the same and only that checkout is larger. Agit-subdirsource needs Claude Code 2.1.69 or later (2.1.288 or later where git is older than 2.39, such as Ubuntu 22.04, by Claude Code's changelog; not run here); on anything older, update Claude Code or usenpx ffmpeg-skill. Before 2.17.1 the README's one-lineclaude plugin install kajisho5/ffmpeg-skillcould not work, because there was no marketplace file.

Gemini CLI is the exception to that size:gemini extensions installwith a repository URL clones the default branch, so that install is the whole repository (about 28 MB: tests, evals, the demo gallery), not the plugin branch. It works, and it is the only route here that copies more than the skill needs.

Without Node: clone this repository and copySKILL.md,package.json,LICENSE,scripts/,templates/,mcp/,references/and the one filedocs/contract.mdinto your agent's skills directory. That is the setnpx ffmpeg-skillinstalls, plusreferences/process-pitfalls.md, a maintainer diary the package leaves out. Do not copy the rest ofdocs/: in a clone it is about 14 MB of demo-gallery GIFs that no tool reads. Withouttemplates/no--templaterenders, and withoutpackage.jsonthe contract reports its version as unknown.

After installing:

npx ffmpeg-skill doctor 
#
 every required FFmpeg component present?

npx ffmpeg-skill contract --json 
#
 what the agent framework will see

FFmpeg itself:

OS

Command

macOS

brew install ffmpeg-full
, then put it on 
PATH
 (below). The plain 
ffmpeg
 formula lacks the subtitles, drawtext and zscale filters

Ubuntu / Debian

sudo apt install ffmpeg

Windows

winget install Gyan.FFmpeg

On macOS,ffmpeg-fullis keg-only:Homebrew installs it without linking it, so afterbrew install ffmpeg-fulltheffmpegonPATHis still the leanffmpegformula (often present as a dependency of another formula), or noffmpegat all.If theffmpegonPATHis Homebrew's lean formula, the skill uses theffmpeg-fullof the same Homebrew prefix by itself(ffmpegandffprobeboth, fromopt/ffmpeg-full/bin;doctorsays so, anddoctor --jsongivesffmpeg_path/ffmpeg_source); any otherffmpegonPATH(a tap build, MacPorts, a static download) is used as it is. With noffmpegonPATHat all, or to make the whole shell use it, do one of two things:

* Put it first onPATH.Addexport PATH="$(brew --prefix ffmpeg-full)/bin:$PATH"to your shell profile.brew --prefix ffmpeg-fullis the stableopt/path, so this survives upgrades, but it only reaches processes started from a shell that read the profile.
* Link it over the lean formula:brew unlink ffmpeg 2>/dev/null; brew link --overwrite --force ffmpeg-full. Every process finds this one, butbrew doctorwarns about a linked keg-only formula, and an upgrade of the leanffmpeghas been seen to link the lean build back on top without a message. After upgrading, check thatcommand -v ffmpegstill resolves intoffmpeg-full, and re-run the link if it doesn't.

## Requirements

* FFmpeg 6.1+ (3.0.0 removed 5.x; an older build is refused). Required by at least one tool (sodoctor'sokneeds them all):libx264,aac, and thedrawtext,subtitles(libass),loudnorm,xfade,acrossfade,amix,overlay,scdet,silencedetect,cropdetect,tile,tpad,boxblur,hqdn3d,yadif,reverse,rotate,showwaves,v360,xstackandvidstabdetect/vidstabtransform(libvidstab,stabilize.pyonly) filters;doctor --jsonlists them ascapabilities.required. Needed only by the flags that use them:libx265,prores_ks,libzimg/zscale,libmp3lame,libopus,libvorbis, theassfilter.doctortells you which are present. The apt and gyan.dev builds carry all of them; some Homebrew bottles lacklibass/libfreetype/libzimg, whichdoctorreports as missing.
* Python 3.10+, standard library only (3.0.0 removed 3.9)
* Node 16+ only for thenpxinstaller

doctor's own introspection calls (ffmpeg -filters/-encoders/-bsfs/-version) time out after 10s and reportfailedrather than hanging forever — those are meant to be fast. Every tool's actual media-processingffmpeginvocation (cut, fit, caption, ...) runs under--timeout(default 1800 s,FFMPEG_SKILL_TIMEOUT,0= none): past the limit the process is killed, its partial output removed, and the failure reported askind: timeout(exit 124) — a legitimately long--accuratere-encode should raise the limit rather than run unbounded.-nostdinis always passed, so a hung ffmpeg process waiting on stdin cannot happen.

## Stability

3.x keeps every tool name, CLI argument, JSON output key and exit code working: nothing is removed or renamed, and nothing optional becomes required, until 4.0. The full list of what is promised and what is not, and the three-step deprecation policy, is indocs/contract.md. It is enforced by a test that pins every tool's argument names against a snapshot, so a breaking change fails CI instead of slipping into a patch. Releases are batched: related fixes and features ship together as one version rather than one version per merged pull request, so a dependent project sees fewer, larger steps. Pin a tagged version, notmain. 2.0.0 made the five changes announced since 1.10.0 ----crfremoved in favour of--quality(except onexport.py, whose preset chooses the encoder), an existing output refused without--overwrite,probe'shdrnarrowed to a real HDR signal,json/progressout of the MCP schema, theresult_v2preview withdrawn -- listed with what to change indocs/contract.mdand underremovedincontract --json. 3.0.0 is the second break: it removed FFmpeg 5.x and Python 3.9 (announced in 2.14.0 and 2.10.9), madecut.pykeep an.mp4/.movcopy's edit list, keep an SDR HEVC source HEVC and use--vfr-guard sampledby default (--no-edit-list,--no-keep-hevcand--vfr-guard averagerestore 2.x), and changed whatcut.py'sprecision(now the least exact segment's) andkeyframe_snapped(now equal tostart_snapped) mean (contract_version2.0) -- seedocs/contract.md.

## Development

npm 
test
 
#
 tests/run_parallel.py (test_all.py's end-to-end modules, sharded across the cores) + tests/test_contract.py

python3 tests/test_picture.py 
#
 one tool group on its own (analysis, editing, cut_copy, audio, picture, delivery, orchestration, accel, asr)

npm run release-check 
#
 pack, install, contract from the installed copy, MCP == contract, doctor, tests, contract evals

npm run demo 
#
 python3 demos/build.py: synthetic footage (and two AI-generated clips) -> every before/after demo + docs/demos/*.gif

npm run demo:pipeline 
#
 examples/make_demo.sh: the older single end-to-end run, one clip through 13 of the 42 scripts

python3 evals/run.py --list 
#
 agent eval prompts (see evals/); regex-only grading, runnable from any agent harness -- see evals/README.md "Running this from Cursor, Codex, or another harness"

node bin/install.js --dir /tmp/skills 
#
 try the installer without touching ~/.claude

CI (.github/workflows/ci.yml) runs on every pull request and on pushes tomain, on Ubuntu (FFmpeg 6.1 with Python 3.10 on 24.04, FFmpeg 8.0.1 with Python 3.13 on 26.04), macOS (Homebrew FFmpeg 8.x) and Windows (gyan.dev FFmpeg 9.x), plus a Linux job on FFmpeg 7.1 (Debian trixie container), and uploads each runner's FFmpeg listings as an artifact.

tests/test_contract.pyruns on all three OSes, but some of its tests put a fakeffmpegorffprobe(a#!/bin/shscript on a PATH shim) in front of the real one — to record every call under--dry-run, to force specific FFmpeg 6/7/8/9 fixture layouts throughdoctor's parser, to report an old version, to hang or fail on cue — or need what Windows does not have or does differently (SIGTERM, unprivileged symlinks, a line break or a backslash in a file name). Those tests, among themtest_dry_run_never_runs_ffmpeg_and_writes_nothingand the wholeDoctorDetectionTestsclass, skip there (skipIf, orskipTestinside the test) and show asskipped, not silently absent, in the Windows job's log;grep -n 'os.name == "nt"\|platform.system() == "Windows"' tests/test_contract.pyfinds their conditions, among the suite's other platform branches. The rest — contract schema,reencodes_*,doctor.tools, MCP derivation, and the tools exercised through the contract, includingcut.py's provenance fields — runs against the real Windowsffmpegon every PR. Seereferences/ci-platform-pitfalls.mdfor this and other per-OS behaviour differences already diagnosed, before spending a CI cycle re-diagnosing a platform-only failure.

Releasingis fully automated end to end, including the version number itself — a PR never needs to touchpackage.jsonor the version indocs/contract.md.CHANGELOG.mdis different: the release writes the version heading and one line per merged PR, but afeatPR writes its own notes under## Unreleased(CONTRIBUTING.md), and a PR that closes an issue must name that issue inCHANGELOG.mdortest_changelog_mentions_every_closed_issue_since_last_tagfails. Once a PR merges tomain,.github/workflows/release.ymltakes it from there: if nobody bumped the version by hand, it resolves the next version (.github/scripts/resolve_version.py) from the labels on every PR merged since the last tag (minor/feature/enhancement→ minor,fix/bug/patch→ patch, an unlabeled PR defaults topatch; a PR whose only labels arechore,ci,docsordependenciesis not releasable, so a merge that changes no shipped file releases nothing). Most PRs don't need a label added by hand:release-drafter.yml'sautolabeljob applies one automatically from the PR's title/changed files (Fix ...→fix,Add .../feat ...→feature,docs/.md/.github//build(deps)changes →chore) as soon as it's opened — add a label yourself only to override that.A major version is never chosen automatically: no label rule producesmajor, and the workflow refuses to auto-bump across a major boundary even if someone applies that label — a real major release is a deliberatepackage.jsonbump in a PR, which the manual path below already handles. It bumpspackage.json,.claude-plugin/plugin.json,docs/contract.mdanddocs/roadmap.md's released-version sentence, writes aCHANGELOG.mdsection listing those PRs (and any issues they closed), and pushes that commit tomainitself. If another PR merged while the bump was being prepared, the push is refused and that run releases nothing: the newer merge's own run, queued behind it, starts frommain's tip and releases both (the bump is never rebased onto a merge it did not read). After the tag it also askspages.ymlto rebuild the site, because the bump commit carries[skip ci]and would otherwise leave the site on the previous version. Either way — auto-bumped or hand-bumped in the PR — it then creates thevX.Y.Ztag, publishes a GitHub Release with notes extracted fromCHANGELOG.md's matching section, and publishes the package to npm. A PR that still wants to write its own version bump andCHANGELOG.mdprose (e.g. to explain the "why" of a release by hand) can — the automation only fills in when nobody made that call already. A push tomainwith nothing new to release creates no tag, Release or npm publish; its MCP Registry step still asks npm and the registry aboutserver.json's version and publishes the entry only when npm has that version and the registry does not, which is how a later run finishes an entry an earlier one failed to publish. npm publishing needs anNPM_TOKENrepo secret (an npm access token with publish rights on this package) — without it the tag and GitHub Release still happen, only the npm step is skipped. A repo that depends on this one (an editing skill, an agent) should pin anffmpeg-skillversion by tag or npm version, not by trackingmain— a merged-but-not-yet-released commit onmaincan be ahead of the last published npm version for the few minutes between merge and this workflow completing.

A version that was tagged but never reached npm(the npm step failed; a re-run of that release sees the tag and skips the publish) is finished by dispatching the same workflow on its tag:gh workflow run release.yml --ref vX.Y.Z -f version=X.Y.Z. That runs only the workflow'srecoverjob. It refuses a version that is notX.Y.Z, has no tag, or that npm already has, and a run whose commit is not the tagged one: the npm provenance attestation names the run's commit, so it must be the commit the package is built from. It publishes with--provenanceunder thelatestdist-tag when the version is above every stable (non-prerelease) version npm has, and underbackportotherwise, solatestnever moves back. Then it publishes thepluginbranch when no commit there is for this version and the branch's tip is older, and the MCP Registry entry when the registry does not list the version (never for abackport). The GitHub Release is left as it is. A tag cut before the job was added (#448; every tag up to v3.6.3) has norecoverjob at its commit and cannot be recovered this way.

Contributing a change: seeCONTRIBUTING.md.

## Docs

CONTRIBUTING.md

scope, dev setup, tests, PR expectations

docs/roadmap.md

the release history from 1.8.0, one theme per minor, each marked shipped + evaluated, shipped with eval pending, or planned; and what 2.0.0 then removes

docs/design-decisions.md

behaviours that look like bugs but are decisions, with rationale and the pinning test; read before filing a bug

CODE_OF_CONDUCT.md

Contributor Covenant 2.1; reports go through the SECURITY.md channel

SECURITY.md

how to report a vulnerability privately

SKILL.md

what the agent reads: workflow, request → tool map, audio-only rules, report format, pitfalls

references/scripts.md

per-flag reference for every tool

references/scripts.md § Verdict thresholds

every number behind 
verified
 and 
check.py
's rows (tolerances, silence levels, per-platform loudness and length), each with the constant or flag it comes from

references/devices.md

real-device notes (iPhone HDR, GoPro, DJI, screen recordings)

references/ci-platform-pitfalls.md

per-OS ffmpeg/CI behaviour differences already diagnosed once — read before re-diagnosing a Windows/macOS-only test failure

references/process-pitfalls.md

process mistakes already made once (breaking a pinned test by narrowing a capability list, retrying a git/GitHub operation this environment can't do, re-designing a fixture instead of recognising a real platform difference) — a living record, add to it whenever one recurs

docs/contract.md

the execution contract field by field, MCP relationship, how a planner consumes it

examples/README.md

natural-language requests and the commands behind them, 
brand.json
, 
project.json
, batch recipes

tests/fixtures/README.md

captured and constructed FFmpeg listings, which is which

CHANGELOG.md

what changed in each release

## Support

If this skill saves you time, you can help keep it maintained throughGitHub Sponsors. Issues and pull requests are just as welcome.

## License

MIT