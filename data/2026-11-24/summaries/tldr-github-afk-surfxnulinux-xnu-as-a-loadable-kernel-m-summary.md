---
title: GitHub - AFK-surf/xnulinux: XNU as a loadable kernel module inside Linux (macOS personality for arm64 Linux) · GitHub
url: https://github.com/AFK-surf/xnulinux
date: 2026-11-24
site: tldr
model: llama3.2:1b
summarized_at: 2026-11-24T06:13:07.226538
---

# GitHub - AFK-surf/xnulinux: XNU as a loadable kernel module inside Linux (macOS personality for arm64 Linux) · GitHub

Here is a concise and informative summary of the article:

**Overview**
XNU (XNU-ko) is a macOS kernel loaded into an arm64 Linux kernel, allowing macOS processes to run natively next to Linux processes on the same CPUs.

**How it works**

1. macOS processes are run directly on the Linux system, without a hypervisor.
2. The Linux kernel (stock distro kernel) serves as the host kernel, and XNU is loaded into it.
3. XNU's kernel collection is run on the hosted CPU, while its interface module (fki.ko) handles communication with the Linux kernel.
4. Linux kernel threads are pinned to specific CPUs, allowing XNU to run on them.
5. XNU uses a small interface module (fki.ko) to interact with the Linux kernel, which provides access to macOS-specific services.

**Benefits and Examples**

* XNU enables macOS processes to run alongside Linux processes on the same CPUs.
* Examples include running macOS applications on Linux, such as Safari and Chrome, and using the Linux kernel's memory, timers, and files.
* XNU also supports GPU bridging, allowing Linux processes to use the GPU.

**Technical Details**

* XNU is built from Apple's published sources and runs on an arm64 Linux kernel.
* The foreign kernel interface (fki.ko) handles communication between the macOS kernel and the Linux kernel.
* Linux kernel threads are pinned to specific CPUs, allowing XNU to run on them.