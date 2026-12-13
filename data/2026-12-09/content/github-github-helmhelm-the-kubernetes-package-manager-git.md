---
title: 'GitHub - helm/helm: The Kubernetes Package Manager · GitHub'
url: https://github.com/helm/helm
site_name: github
content_file: github-github-helmhelm-the-kubernetes-package-manager-git
fetched_at: '2026-12-09T06:00:14.381789'
original_url: https://github.com/helm/helm
author: helm
description: The Kubernetes Package Manager. Contribute to helm/helm development by creating an account on GitHub.
---

main
Branches
Tags
Go to file
Code
Open more actions menu

## Latest commit

 

## History

10,068 Commits
10,068 Commits

## Folders and files

Name
Name
Last commit message
Last commit date
.github
.github
 
 
cmd/
helm
cmd/
helm
 
 
internal
internal
 
 
pkg
pkg
 
 
scripts
scripts
 
 
test/
e2e
test/
e2e
 
 
testdata
testdata
 
 
.gitignore
.gitignore
 
 
.golangci.yml
.golangci.yml
 
 
.goreleaser.yaml
.goreleaser.yaml
 
 
ADOPTERS.md
ADOPTERS.md
 
 
AGENTS.md
AGENTS.md
 
 
CONTRIBUTING.md
CONTRIBUTING.md
 
 
KEYS
KEYS
 
 
LICENSE
LICENSE
 
 
Makefile
Makefile
 
 
OWNERS
OWNERS
 
 
README.md
README.md
 
 
SECURITY.md
SECURITY.md
 
 
code-of-conduct.md
code-of-conduct.md
 
 
go.mod
go.mod
 
 
go.sum
go.sum
 
 
View all files

## Repository files navigation

# Helm

Helm is a tool for managing Charts. Charts are packages of pre-configured Kubernetes resources.

Use Helm to:

* Find and usepopular software packaged as Helm Chartsto run in Kubernetes
* Share your own applications as Helm Charts
* Create reproducible builds of your Kubernetes applications
* Intelligently manage your Kubernetes manifest files
* Manage releases of Helm packages

## Helm in a Handbasket

Helm is a tool that streamlines installing and managing Kubernetes applications.
Think of it like apt/yum/homebrew for Kubernetes.

* Helm renders your templates and communicates with the Kubernetes API
* Helm runs on your laptop, CI/CD, or wherever you want it to run.
* Charts are Helm packages that contain at least two things:A description of the package (Chart.yaml)One or more templates, which contain Kubernetes manifest files
* A description of the package (Chart.yaml)
* One or more templates, which contain Kubernetes manifest files
* Charts can be stored on disk, or fetched from remote chart repositories
(like Debian or RedHat packages)

## Helm Development and Stable Versions

Helm v4 is the current stable release, developed on themainbranch.
Helm v3 is in support mode on thedev-v3branch: bug fixes until July 8th 2026, security fixes until November 11th 2026.

## Install

Binary downloads of the Helm client can be found onthe Releases page.

Unpack thehelmbinary and add it to your PATH and you are good to go!

If you want to use a package manager:

* Homebrewusers can usebrew install helm.
* Chocolateyusers can usechoco install kubernetes-helm.
* Wingetusers can usewinget install Helm.Helm.
* Scoopusers can usescoop install helm.
* Snapcraftusers can usesnap install helm --classic.
* Floxusers can useflox install kubernetes-helm.
* Mise-en-placeusers can usemise use -g helm@latest

To rapidly get Helm up and running, start with theQuick Start Guide.

See theinstallation guidefor more options,
including installing pre-releases.

## Docs

Get started with theQuick Start guideor plunge into thecomplete documentation.

## Roadmap

TheHelm roadmap uses GitHub milestonesto track the progress of the project.

Helm v4 development happens on themainbranch. Helm v3 is in support mode on thedev-v3branch and receives only bug and security fixes.

## Community, discussion, contribution, and support

You can reach the Helm community and developers via the following channels:

* Kubernetes Slack:#helm-users#helm-dev#charts
* #helm-users
* #helm-dev
* #charts
* Mailing List:Helm Mailing List
* Helm Mailing List
* Developer Call: Thursdays at 9:30-10:00 Pacific (meeting details)

### Contribution

If you're interested in contributing, please refer to theContributing Guidebefore submitting a pull request.

### Code of conduct

Participation in the Helm community is governed by theCode of Conduct.