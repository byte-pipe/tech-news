---
title: GitHub - aws/aws-emulator: AWS Emulator is a local emulator of the AWS APIs. · GitHub
url: https://github.com/aws/aws-emulator
date: 2026-11-12
site: hackernews_api
model: llama3.2:1b
summarized_at: 2026-11-13T06:11:50.467149
---

# GitHub - aws/aws-emulator: AWS Emulator is a local emulator of the AWS APIs. · GitHub

**AWS Emulator Overview**

* The AWS Emulator is a local emulator of the AWS APIs, allowing developers to test their software without calling AWS.
* It provides a way to test software on a local machine, without the need for an AWS account.
* The emulator does not require additional service fees when deployed on AWS.

**Key Features**

* Local emulator of AWS APIs
* Does not require AWS account
* No additional service fee for deployment on AWS
* Can be used for building and testing
* Does not support production workloads or security testing

**Setup and Use**

* Set environment variables to point to the AWS CLI or SDK
* Run the code as usual
* In embedded mode, use the emulator's HTTP client directly with the SDK
* Point the SDK at a running emulator by setting environment variables

**Getting Started**

* With an AI coding agent: install the aws-emulatorskill, then ask the agent to set up the emulator
* Server mode (CLI and SDK): install the RPM or Debian package, run aws-emulator, and set environment variables
* Embedded mode (Rust tests): add the emulator as a dev-dependency, run in-process, and use the emulator's HTTP client directly with the SDK

**Known Issues**

* Check the fidelity scores published with each release on the releases page
* Check whether your project is expected to work by seeing the issues directory
* Individual gaps are tracked in the repository's issues directory