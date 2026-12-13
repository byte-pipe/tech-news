---
title: 'GitHub - jesdga95/basalt: Local inference engine optimized for NVIDIA Blackwell · GitHub'
url: https://github.com/jesdga95/basalt
site_name: github
content_file: github-github-jesdga95basalt-local-inference-engine-optim
fetched_at: '2026-12-11T01:24:36.727333'
original_url: https://github.com/jesdga95/basalt
author: jesdga95
description: Local inference engine optimized for NVIDIA Blackwell - jesdga95/basalt
---

main
Branches
Tags
Go to file
Code
Open more actions menu

## Latest commit

 

## History

6,012 Commits
6,012 Commits

## Folders and files

Name
Name
Last commit message
Last commit date
.github
.github
 
 
assets
assets
 
 
cmake
cmake
 
 
data
data
 
 
docs
docs
 
 
include/
basalt
include/
basalt
 
 
serve
serve
 
 
src
src
 
 
tests
tests
 
 
tools
tools
 
 
.dockerignore
.dockerignore
 
 
.gitattributes
.gitattributes
 
 
.gitignore
.gitignore
 
 
AGENTS.md
AGENTS.md
 
 
CMakeLists.txt
CMakeLists.txt
 
 
CONTRIBUTING.md
CONTRIBUTING.md
 
 
Dockerfile
Dockerfile
 
 
LICENSE
LICENSE
 
 
README.md
README.md
 
 
THIRD_PARTY_LICENSES
THIRD_PARTY_LICENSES
 
 
requirements-test.txt
requirements-test.txt
 
 
requirements.txt
requirements.txt
 
 
View all files

## Repository files navigation

Basalt is a local inference engine for large language models:Qwen3.8-Flash-Next,DeepSeek-V4.1-Flash,Qwen3.8-27B,Qwen4-35B-A3B,Qwen3.6-35B-A3B,Hy4-flash,Inkling 2 Mini,ERNIE-5.5-Flash,Gemma 4andGLM-5.3-Flash. It runs
on an NVIDIA Blackwell GPU (sm_120) on Linux and Windows x64, and on the integrated Blackwell of the DGX Spark and the RTX Spark
(Arm64, sm_121), with what does not fit in VRAM
(the experts of a mixture-of-experts model) in system RAM, and optionally on more GPUs. The server speaks the OpenAI and Anthropic APIs. Website:basalt.jgulfo.com.

Help wanted:spare Blackwell compute for testing? SeeContributing.

Questions, help or just hanging out: join theDiscord.

## Requirements

* Linux x86-64 with AVX2, or Windows 10 1903+ x64, with an NVIDIA Blackwell GPU (compute capability 12.0) (platforms).
* Or a DGX Spark or another GB10 machine: Linux Arm64 with its integrated Blackwell GPU (12.1) (Arm64).
* Or an RTX Spark laptop: Windows on Arm with the N1X's integrated Blackwell GPU (12.1) and CUDA 13.4+ (Arm64).
* CUDA 13.
* CMake 3.24+ and Ninja, GCC 13+ (Linux), Python 3.12+, and enough system RAM for the experts that do not fit in VRAM.
* The prebuilt Linux archives need glibc 2.38 and a libstdc++ withGLIBCXX_3.4.32(GCC 13's), so they do not run on Ubuntu 22.04 (glibc 2.35). Build from source or use the container image there (platforms).

## Quick start

Prebuilt Linux and Windows archives for x64 and Arm64 are attached to eachrelease(what they need); otherwise build from source:

git clone https://github.com/jesdga95/basalt 
&&
 
cd
 basalt
cmake -S 
.
 -B build -G Ninja -DCMAKE_BUILD_TYPE=Release -DBASALT_MODELS=all
cmake --build build 
#
 bin/basalt, bin/basalt-bench, bin/basalt-probe, bin/basalt-vision

 
#
 Windows: from an x64 VS 2022 prompt, an Arm64 machine from an Arm64 one

 
#
 ([platforms](docs/platforms.md#building-on-windows))

 
#
 Ninja runs one compile a CPU thread; another generator: [building](docs/building.md#the-generator)

 
#
 -DBASALT_MODELS is required: all, or the ids of the models you want, such as -DBASALT_MODELS=qwen4exp ([building](docs/building.md#building-only-some-models))

pip install -r requirements.txt
hf download jesdga/Qwen3.8-Flash-Next-Basalt Qwen3.8-FN-NVFP4-DQ6_K.basalt --local-dir models

Put the settings inbasalt_config.json:

{
 
"version"
: 
2
,
 
"models"
: [{ 
"model"
: 
"
models/Qwen3.8-FN-NVFP4-DQ6_K.basalt
"
, 
"gpu"
: 
"
0,1
"
, 
"gpu-mode"
: 
"
peer
"
, 
"kv"
: 
"
int8
"
 }],
 
"engine"
: { 
"resident-experts"
: 
true
 },
 
"server"
: { 
"port"
: 
8080
 }
}

bin/basalt serve --config basalt_config.json

The server listens on 127.0.0.1. Every setting:configuration. More examples:example configurations.

## Models

Model

Context

Drafter

Images

Pack

Precision

Qwen3.8-Flash-Next

262K, longer with YaRN

MTP

yes

Hugging Face

precision

DeepSeek-V4.1-Flash

1M

DSpark

yes

Hugging Face
 (
STQ
)

precision

Qwen3.8-27B

262K

DFlash 2

yes

Hugging Face

precision

Qwen4-35B-A3B

1M

DFlash 2, MTP

yes

Hugging Face

precision

Qwen3.6-35B-A3B

262K

MTP

yes

Hugging Face

precision

Hy4-flash

1M

DFly2

yes

Hugging Face
 (
hybrids
)

precision

Inkling 2 Mini

1M

DSpark

yes

Hugging Face

precision

ERNIE-5.5-Flash

1M

DSpark

no

Hugging Face

precision

Gemma 4

262K

assistant drafter

26B A4B and 31B

Hugging Face

precision

GLM-5.3-Flash

the pack's own

next-n, off by default

no

convert from Unsloth's GGUFs

precision

Every model reads documents (PDF, text), and its drafter is on by default unless the table says otherwise.

STQ-Trellis (v8) packs use mixed-bitrate per-expert trellis quantization (1.50 to 4.00 bpw) for smaller RAM footprints and lower KLD at matched size; currently supported for DeepSeek-V4.1-Flash (single GPU and two-GPU--gpu-mode split), with--gpu-mode peerand further models to follow.

All models compared, with each one's context limit, flags and cards:models.

## Video

Qwen4-35B-A3B, Qwen3.8-Flash-Next and Qwen3.8-27B read video; DeepSeek, Hy4-flash, Inkling 2 Mini, ERNIE-5.5-Flash, Gemma 4 and GLM-5.3-Flash do not. A video is named like an image in a chat message, and needs--visionand FFmpeg on the machine. Flash-Next decodes frames on the GPU with NVDEC; the 27B decodes them on the CPU.
How a request names a video, and the limits:video.

## Documentation

* Run:running,configuration,models and the router,sampling,image sources,documents,diagnostics,basalt-probe,platforms.
* Models:models,Flash-Next,DeepSeek,Qwen3.8-27B,Qwen4-35B-A3B,Qwen3.6-35B-A3B,Hy4-flash,Inkling 2 Mini,ERNIE-5.5-Flash,Gemma 4,the.basaltfile,file format changes.
* Quality:precision,method.
* Build and develop:building,adding a model,community runs,changelog,contributing.

## Credits

* Code:Strata, the project Basalt forks (MIT);Infernix(Ian Ranson and contributors, Apache-2.0), whose kernels are adapted;ggml and llama.cpp(MIT); andNInfer(Neroued and contributors, Apache-2.0), whose FP8, int8 and expert
kernels are adapted. Licences:THIRD_PARTY_LICENSES.
* Models:Qwen,DeepSeek,Tencent(Hy4-flash), Thinking Machines Lab (Inkling 2 Mini),Baidu(ERNIE-5.5-Flash) andGoogle(Gemma 4), under the licences on their cards;Unsloth's GGUFs;NVIDIA's NVFP4 checkpoints;QUASAR-QAT's NVFP4 27B (Apache-2.0);z-lab's DFlash 2 drafter.

Thank you to everyone who hascontributedorsponsoredthe project.

## License

MIT, seeLICENSE.