---
title: 'GitHub - rancher/rancher: Complete container management platform · GitHub'
url: https://github.com/rancher/rancher
site_name: github
content_file: github-github-rancherrancher-complete-container-managemen
fetched_at: '2026-12-09T06:00:16.040807'
original_url: https://github.com/rancher/rancher
author: rancher
description: Complete container management platform. Contribute to rancher/rancher development by creating an account on GitHub.
---

main
Branches
Tags
Go to file
Code
Open more actions menu

## Latest commit

 

## History

15,482 Commits
15,482 Commits

## Folders and files

Name
Name
Last commit message
Last commit date
.github
.github
 
 
chart
chart
 
 
cleanup
cleanup
 
 
cmd/
agent
cmd/
agent
 
 
dev-scripts
dev-scripts
 
 
docs
docs
 
 
gotools
gotools
 
 
hack/
airgap
hack/
airgap
 
 
internal/
http
internal/
http
 
 
package
package
 
 
pkg
pkg
 
 
scripts
scripts
 
 
tests
tests
 
 
updatecli
updatecli
 
 
.dockerignore
.dockerignore
 
 
.gitattributes
.gitattributes
 
 
.gitignore
.gitignore
 
 
.golangci.json
.golangci.json
 
 
CONTRIBUTING.md
CONTRIBUTING.md
 
 
Dockerfile.runtime
Dockerfile.runtime
 
 
LICENSE
LICENSE
 
 
Makefile
Makefile
 
 
README.md
README.md
 
 
available-in-marketplace_white_bg.webp
available-in-marketplace_white_bg.webp
 
 
build.yaml
build.yaml
 
 
channels.yaml
channels.yaml
 
 
code-of-conduct.md
code-of-conduct.md
 
 
docker-bake.hcl
docker-bake.hcl
 
 
generate.go
generate.go
 
 
go.mod
go.mod
 
 
go.sum
go.sum
 
 
keybase.md
keybase.md
 
 
main.go
main.go
 
 
main_test.go
main_test.go
 
 
rancher-rpm-pkgs.key
rancher-rpm-pkgs.key
 
 
View all files

## Repository files navigation

# Rancher

Rancher is an open source container management platform built for organizations that deploy containers in production. Rancher makes it easy to run Kubernetes everywhere, meet IT requirements, and empower DevOps teams.

## Stable Release

* v2.16.0 -rancher/rancher:v2.16.0/rancher/rancher:stable- Read the full releasenotes.

To get automated notifications of our latest release, you can watch the announcements category in ourforums, or subscribe to the RSS feedhttps://forums.suse.com/c/announcements/12.rss.

## Quick Start

sudo docker run -d --restart=unless-stopped -p 80:80 -p 443:443 --privileged rancher/rancher

Open your browser tohttps://localhost

## Installation

See Installing/Upgrading Rancher for all installation options.

### Minimum Requirements

* Operating SystemsPlease seeSupport Matrixfor specific OS versions for each Rancher version. Note that the link will default to the support matrix for the latest version of Rancher. Use the left navigation menu to select a different Rancher version.
* Please seeSupport Matrixfor specific OS versions for each Rancher version. Note that the link will default to the support matrix for the latest version of Rancher. Use the left navigation menu to select a different Rancher version.
* Hardware & SoftwarePlease seeInstallation Requirementsfor hardware and software requirements.
* Please seeInstallation Requirementsfor hardware and software requirements.

### Using Rancher

To learn more about using Rancher, please refer to ourRancher Documentation.

## Source Code

This repo is a meta-repo used for packaging and contains the majority of Rancher codebase. For other Rancher projects and modules,see go.modfor the full list.

Rancher also includes other open source libraries and projects,see go.modfor the full list.

## Build configuration

Refer to thebuild docson how to customize the building and packaging of Rancher.

## Support, Discussion, and Community

If you need any help with Rancher, please join us at either ourRancher forumsorSlackwhere most of our team hangs out at.

Please submit any Rancher bugs, issues, and feature requests torancher/rancher.

For security issues, please first check oursecurity policyand emailsecurity-rancher@suse.cominstead of posting a public issue in GitHub. You may (but are not required to) use the GPG key located onKeybase.

# License

Copyright (c) 2014-2026SUSE

Licensed under the Apache License, Version 2.0 (the "License");
you may not use this file except in compliance with the License.
You may obtain a copy of the License at

http://www.apache.org/licenses/LICENSE-2.0

Unless required by applicable law or agreed to in writing, software
distributed under the License is distributed on an "AS IS" BASIS,
WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
See the License for the specific language governing permissions and
limitations under the License.