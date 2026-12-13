---
title: 'GitHub - aws/aws-emulator: AWS Emulator is a local emulator of the AWS APIs. · GitHub'
url: https://github.com/aws/aws-emulator
site_name: hackernews_api
content_file: hackernews_api-github-awsaws-emulator-aws-emulator-is-a-local-emu
fetched_at: '2026-11-13T06:00:19.863970'
original_url: https://github.com/aws/aws-emulator
author: super_linear
date: '2026-11-12'
description: AWS Emulator is a local emulator of the AWS APIs. Contribute to aws/aws-emulator development by creating an account on GitHub.
tags:
- hackernews
- trending
---

main
Branches
Tags
Go to file
Code
Open more actions menu

## Latest commit

 

## History

30,627 Commits
30,627 Commits

## Folders and files

Name
Name
Last commit message
Last commit date
.emulator
.emulator
 
 
.github
.github
 
 
core
core
 
 
issues
issues
 
 
services
services
 
 
vendor
vendor
 
 
.gitattributes
.gitattributes
 
 
.gitignore
.gitignore
 
 
AGENTS.md
AGENTS.md
 
 
Cargo.lock
Cargo.lock
 
 
Cargo.toml
Cargo.toml
 
 
LICENSE
LICENSE
 
 
README.md
README.md
 
 
View all files

## Repository files navigation

# AWS Emulator README

AWS Emulator is a local emulator of the AWS APIs. You use it to test your software without calling AWS, on your own machine, on a development server, or in continuous integration (CI). You don’t need an AWS account. Your requests go to the emulator, not to AWS. So you work with emulated resources instead of AWS resources. AWS Emulator has no additional service fee. You pay only for AWS resources when you deploy on AWS.

The emulator is a local program that serves an AWS API endpoint. It has no graphical interface. After you start the emulator, you set environment variables to point the AWS CLI or an AWS SDK at its endpoint. Then you run your code as usual. In embedded mode, you pass the emulator’s HTTP client to your SDK instead.

AWS Emulator is for building and testing. Don’t use it for production workloads or to test security. SeeSecurity in AWS Emulator.

Documentation:AWS Emulator User Guide

## Quick start

### With an AI coding agent

Install theaws-emulatorskill, then ask your agent to set up the emulator. This needs the AWS CLI version 2.35.0 or later. SeeGetting started with an AI coding agent.

aws agent-toolkit add-skill --skill-name aws-emulator --region us-east-1

### Server mode (CLI and any SDK)

* Linux:install the RPM or Debian package and runaws-emulator. SeeGetting started on Linux.
* Windows / macOS:run the emulator in a container built from a short Dockerfile. SeeGetting started with Docker.

Point your SDK at a running emulator by setting environment variables. SeePointing your AWS SDK at AWS Emulator.

### Embedded mode (Rust tests)

Add the emulator as a dev-dependency and run it in-process, one isolated instance per test. There is no endpoint URL, certificate, or environment variable to set. Your test wires the emulator's HTTP client straight into the SDK client. SeeGetting started with embedded mode, andBuilding from sourcebelow for its build cost.

## Known issues

To see how closely each service matches AWS, check the fidelity scores published with each release on thereleases page. To check whether your own project is expected to work, seeChecking whether your project works with AWS Emulator.

Individual gaps are tracked in the repository'sissues/directory. APIs and behaviors that don't work yet are underissues/things-that-do-not-work/, and ones that have since been fixed move toissues/things-that-now-work/.

## Building from source

You need this if you are modifying the emulator, running it from a checkout, or using embedded mode. Embedded mode compiles the emulator into your test binary, so the prerequisites and build-cost guidance below apply to it too. Most other users install a prebuilt package instead (seeQuick start). Building from source is supported onLinux (x86_64 and aarch64); on Windows and macOS, use the Docker path above.

### Prerequisites

* A Rust toolchain with Cargo (install viarustup).
* A C compiler, such as GCC or clang. Some dependencies build C code.
* At least 100 GB of free disk fortarget/. The workspace has one crate per AWS service, so a debug build of everything is large, and it grows as services are added.
* A multi-core machine. A cold full build compiles every service crate, so the first build takes a while; fewer cores take proportionally longer. After that, rebuilding after a change to one service is much faster.

### Build and run

cargo build -p aws-emulator-router
cargo run -p aws-emulator-router

The emulator serves HTTPS on127.0.0.1:9297(self-signed certificate).

### Embedded mode build cost

Embedded mode compiles the emulator into your test binary, so your project's firstcargo testbuilds the emulator's service crates alongside your own code. Budget a first build andtarget/on the same order as building from source above, then fast incremental builds. Recommendation: reuse oneCARGO_TARGET_DIRacross projects, cachetarget/(or use sccache) in CI, and pin the emulator to a release commit so it isn't rebuilt on every change.

## Repository layout

.
├── Cargo.toml # workspace: one member per service, plus the core crates
├── services/
│ └── service-<name>/ # ONE CRATE PER SERVICE
│ ├── smithy-model/ # <name>.json — the Smithy model that drives the wire protocol
│ ├── build.rs # generates the service declaration from the model
│ ├── src/
│ │ ├── service.rs # request routing and refusal overrides
│ │ ├── state.rs # this service's in-memory state
│ │ └── ops/ # one file per operation
│ └── tests/
├── core/
│ ├── router/ # the emulator binary: mounts every service on one endpoint
│ └── embedded/ # the in-process (embedded mode) facade
├── vendor/ # framework crates — do not edit (replaced on update)
└── issues/ # tracked fidelity issues

## Telemetry

AWS Emulator is configured to collect and report usage data to AWS, to gain insight into how AWS Emulator is used. Telemetry is on by default. AWS Emulator collects telemetry data with strict data minimization in mind, preventing identification or attribution to specific users, accounts, or organizations. Its records never include what’s in your requests or responses, your code, your credentials, or personal data. We don’t share telemetry with third parties.

For details on what is collected and how the data is handled, seeTelemetry in AWS Emulator. To turn telemetry off, use one of the following options.

### Use a command-line option

Start the emulator with the--telemetryoption (short form-t) set tooff. This setting applies only to that emulator process.

aws-emulator --telemetry off

In a container, add--telemetry offafter the image name in thedocker runcommand.

### Use an environment variable

SetEMULATOR_TELEMETRYtooffbefore you start the emulator. This setting applies to every emulator that you start from that shell.

EMULATOR_TELEMETRYacceptson,true, or1to turn telemetry on, andoff,false, or0to turn it off. Values aren’t case sensitive. Any other value turns telemetry off, and the startup notice shows a warning.

export
 EMULATOR_TELEMETRY=off
aws-emulator

### Use a configuration file

To turn telemetry off for every run on a machine, add these lines to the emulator settings file,config.toml. The file is~/.aws/emulator/config.tomlon Linux and macOS, and%USERPROFILE%\.aws\emulator\config.tomlon Windows. To use a different file, set theEMULATOR_CONFIGenvironment variable to its path.

[
telemetry
]

enabled
 = 
false

### Use the embedded configuration API

In embedded mode, turn off telemetry in the options that you pass when you create the emulator.

use
 aws_emulator_embedded
::
{
AwsEmulatorEmbedded
,
 
EmbeddedOptions
,
 
Telemetry
}
;

fn
 
main
(
)
 
{

 
let
 emulator = 
AwsEmulatorEmbedded
::
new
(
EmbeddedOptions
::
default
(
)
.
telemetry
(
Telemetry
::
Off
)
)
;

 
let
 _http_client = emulator
.
http_client
(
)
;

}

You might build a tool that includes the emulator, such as a test framework that other people run. If you do, tell your users about telemetry and give them a way to turn it off. You can also ship your tool with telemetry off.

## Reporting issues and contributing

Report bugs and fidelity gaps inGitHub Issues. The most useful report names the service, the operation, your SDK and version, the request you sent, and how the response differed from real AWS. This repository does not take PRs.

## License

This software is licensed under the CC0 1.0 Universal (CC0-1.0) License, except the code in thevendor/directory, which is under the Apache License 2.0. SeeLICENSEfor details, andvendor/README.mdfor the license of the code invendor/.

Generated from
 
amazon-archives/__template_Custom