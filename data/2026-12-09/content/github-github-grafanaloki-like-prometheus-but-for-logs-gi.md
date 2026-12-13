---
title: 'GitHub - grafana/loki: Like Prometheus, but for logs. · GitHub'
url: https://github.com/grafana/loki
site_name: github
content_file: github-github-grafanaloki-like-prometheus-but-for-logs-gi
fetched_at: '2026-12-09T06:00:15.213104'
original_url: https://github.com/grafana/loki
author: grafana
description: Like Prometheus, but for logs. Contribute to grafana/loki development by creating an account on GitHub.
---

main
Branches
Tags
Go to file
Code
Open more actions menu

## Latest commit

 

## History

14,485 Commits
14,485 Commits

## Folders and files

Name
Name
Last commit message
Last commit date
.claude
.claude
 
 
.cursor/
skills/
go
.cursor/
skills/
go
 
 
.devcontainer
.devcontainer
 
 
.github
.github
 
 
.vscode
.vscode
 
 
clients
clients
 
 
cmd
cmd
 
 
debug
debug
 
 
docs
docs
 
 
examples
examples
 
 
integration
integration
 
 
loki-build-image
loki-build-image
 
 
nix
nix
 
 
pkg
pkg
 
 
production
production
 
 
tools
tools
 
 
vendor
vendor
 
 
.dockerignore
.dockerignore
 
 
.gitattributes
.gitattributes
 
 
.gitignore
.gitignore
 
 
.golangci.yml
.golangci.yml
 
 
.lychee.toml
.lychee.toml
 
 
.release-please-manifest.json
.release-please-manifest.json
 
 
ADOPTERS.md
ADOPTERS.md
 
 
AGENTS.md
AGENTS.md
 
 
CHANGELOG.md
CHANGELOG.md
 
 
CODEOWNERS
CODEOWNERS
 
 
CODE_OF_CONDUCT.md
CODE_OF_CONDUCT.md
 
 
CODING_STANDARDS.md
CODING_STANDARDS.md
 
 
CONTRIBUTING.md
CONTRIBUTING.md
 
 
LICENSE
LICENSE
 
 
LICENSING.md
LICENSING.md
 
 
MAINTAINERS.md
MAINTAINERS.md
 
 
Makefile
Makefile
 
 
README.md
README.md
 
 
codecov.yml
codecov.yml
 
 
crosscompile.mk
crosscompile.mk
 
 
flake.lock
flake.lock
 
 
flake.nix
flake.nix
 
 
go.mod
go.mod
 
 
go.sum
go.sum
 
 
mkdocs.yml
mkdocs.yml
 
 
relyance.yaml
relyance.yaml
 
 
View all files

## Repository files navigation

# Loki: like Prometheus, but for logs.

Loki is a horizontally-scalable, highly-available, multi-tenant log aggregation system inspired byPrometheus.
It is designed to be very cost effective and easy to operate.
It does not index the contents of the logs, but rather a set of labels for each log stream.

Compared to other log aggregation systems, Loki:

* does not do full text indexing on logs. By storing compressed, unstructured logs and only indexing metadata, Loki is simpler to operate and cheaper to run.
* indexes and groups log streams using the same labels you’re already using with Prometheus, enabling you to seamlessly switch between metrics and logs using the same labels that you’re already using with Prometheus.
* is an especially good fit for storingKubernetesPod logs. Metadata such as Pod labels is automatically scraped and indexed.
* has native support in Grafana (needs Grafana v6.0).

A Loki-based logging stack consists of 3 components:

* Alloyis agent, responsible for gathering logs and sending them to Loki.
* Lokiis the main service, responsible for storing logs and processing queries.
* Grafanafor querying and displaying the logs.

Note that Alloy replaced Promtail in the stack, because Promtail is considered to be feature complete, and future development for logs collection will be inGrafana Alloy.

Loki is like Prometheus, but for logs: we prefer a multidimensional label-based approach to indexing, and want a single-binary, easy to operate system with no dependencies.
Loki differs from Prometheus by focusing on logs instead of metrics, and delivering logs via push, instead of pull.

## Getting started

* Installing Loki
* Installing Alloy
* Getting Started

### ⚠️Helm Chart Migration

Effective March 16, 2026, the Grafana Loki Helm chart will be forked to a new repositorygrafana-community/helm-charts. The chart in the Loki repository will continue to be maintained for GEL users only. See#20705for details.

## Upgrading

* Upgrading Loki

## Documentation

* Latest release
* Upcoming release, at the tip of the main branch

Commonly used sections:

* API documentationfor getting logs into Loki.
* Labels
* Operations
* Docker Driver Clientis a Docker plugin to send logs directly to Loki from Docker containers.
* LogCLIprovides a command-line interface for querying logs.
* Loki Canarymonitors your Loki installation for missing logs.
* Troubleshootingpresents help dealing with error messages.
* Loki in Grafanadescribes how to set up a Loki datasource in Grafana.

## Getting Help

If you have any questions or feedback regarding Loki:

* Search existing thread in the Grafana Labs community forum for Loki:https://community.grafana.com
* Ask a question on the Loki Slack channel. To invite yourself to the Grafana Slack, visithttps://slack.grafana.com/and join the #loki channel.
* File an issuefor bugs, issues and feature suggestions.
* Send an email tolokiproject@googlegroups.com, or use theweb interface.
* UI issues should be filed directly inGrafana.

Your feedback is always welcome.

## Further Reading

* The originaldesign docfor Loki is a good source for discussion of the motivation and design decisions.
* Callum Styan's March 2019 DevOpsDays Vancouver talk "Grafana Loki: Log Aggregation for Incident Investigations".
* Grafana Labs blog post "How We Designed Loki to Work Easily Both as Microservices and as Monoliths".
* Tom Wilkie's early-2019 CNCF Paris/FOSDEM talk "Grafana Loki: like Prometheus, but for logs" (slides,video).
* David Kaltschmidt's KubeCon 2018 talk "On the OSS Path to Full Observability with Grafana" (slides,video) on how Loki fits into a cloud-native environment.
* Goutham Veeramachaneni's blog post "Loki: Prometheus-inspired, open source logging for cloud natives" on details of the Loki architecture.
* David Kaltschmidt's blog post "Closer look at Grafana's user interface for Loki" on the ideas that went into the logging user interface.

## Contributing

Refer toCONTRIBUTING.md

### Building from source

Loki can be run in a single host, no-dependencies mode using the following commands.

You need an up-to-date version ofGo, we recommend using the version found in ourMakefile

#
 Checkout source code

$ git clone https://github.com/grafana/loki
$ 
cd
 loki

#
 Build binary

$ go build ./cmd/loki

#
 Run executable

$ ./loki -config.file=./cmd/loki/loki-local-config.yaml

Alternatively, on Unix systems you can usemaketo build the binary, which adds additional arguments to thego buildcommand.

#
 Build binary

$ make loki

#
 Run executable

$ ./cmd/loki/loki -config.file=./cmd/loki/loki-local-config.yaml

To run multiple Loki tenants locally, ensure that auth_enabled is set to true and provide a runtime config with any tenant specific overrides.

#
 Build binary

$ make loki

#
 Run executable

./loki -config.file=./cmd/loki/loki-local-multi-tenant-config.yaml -runtime-config.file=./cmd/loki/loki-overrides.yaml

## Adopters

Please seeADOPTERS.mdfor some of the organizations using Loki today.
If you would like to add your organization to the list, please open a PR to add it to the list.

## License

Grafana Loki is distributed underAGPL-3.0-only. For Apache-2.0 exceptions, seeLICENSING.md.