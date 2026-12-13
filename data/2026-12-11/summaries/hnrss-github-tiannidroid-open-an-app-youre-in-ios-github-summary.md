---
title: "GitHub - tiann/iDroid: Open an app. You're in iOS. · GitHub"
url: https://github.com/tiann/iDroid
date: 2026-12-10
site: hnrss
model: llama3.2:1b
summarized_at: 2026-12-11T01:38:51.519299
---

# GitHub - tiann/iDroid: Open an app. You're in iOS. · GitHub

**iDroid Overview**

iDroid is a tool that runs an unmodified iOS system on top of an Android app on a device, allowing for seamless integration of iOS and Android features.

**Key Features**

* Runs iOS on Android devices using the arm64 architecture
* Native speed, without instruction translation or CPU emulation
* Hardware-accelerated graphics up to 120 FPS
* Supports full-screen touch, gestures, and audio playback
* Internet access and installs iOS apps through a custom app store

**How it Works**

* Android phones and iPhones share the arm64 architecture, allowing iDroid to replace only the kernel
* iDroid intercepts system calls made by iOS and translates them to Linux processes, allowing for seamless interaction between iOS and Android
* Each iOS process runs as a Linux process inside the app's sandbox, sharing kernel state and allowing for efficient communication

**Demo and Availability**

* iDroid is currently in beta, with a working demo available online
* The demo showcases iOS 27.2 running on Android in an ordinary app, with interactive preview of the iDroid app

**Use Cases**

* iDroid can be used to run iOS apps on Android devices, without the need for flashing or root
* It can also be used to install iOS apps from the App Store onto the device

**Limitations**

* iDroid currently contains no Apple software, and downloads firmware from Apple's servers directly onto the device
* It is a work in progress, with rough edges and missing features