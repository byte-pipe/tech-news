---
title: minipg: PostgreSQL as a single executable
url: https://progrium.github.io/minipg/
date: 2026-11-26
site: hnrss
model: llama3.2:1b
summarized_at: 2026-11-27T10:49:15.584671
---

# minipg: PostgreSQL as a single executable

# minipg: PostgreSQL as a single executable

## About

minipg is a PostgreSQL database server in a single executable, providing a convenient and portable way to run PostgreSQL. It embeds the official PostgreSQL image from Docker Hub, uses a custom-built Linux build, and leverages the Plan 9 kernel.

## Demo

The demo download size is approximately 35 MB. It requires JavaScript Promise Integration, which is supported by most modern browsers. The demo can be opened directly in the browser without requiring any additional setup.

## Using It

minipg can be used to create a PostgreSQL database by executing the command `minipg app.pgdb # psql shell (creates app.pgdb if missing)`. It also supports running PostgreSQL as an explicit foreground server with the command `minipg serve app.pgdb # an explicit foreground server`. Additionally, minipg can be used to start an app with a PostgreSQL database by running the command `minipg run app.pgdb -- npm start`. The `DATABASE_URL` environment variable can be set to connect to the PostgreSQL database.

## How It Works

minipg runs a single PostgreSQL server process that holds the Postgres cluster on disk. It uses a lock to enforce the server process, which is responsible for initializing the cluster and running Postgres commands. The `h9` process is the underlying Linux kernel that manages the server process and provides a custom-built Unix socket for Postgres to connect to.

## Source Code

The source code for minipg is available on GitHub under the MIT license. It requires the following dependencies:

* Zig 0.16
* curl
* jq
* tar
* xz

The build process requires the following tools:

* Git clone

### Key Points

* minipg is a PostgreSQL database server in a single executable.
* It uses a custom-built Linux build and leverages the Plan 9 kernel.
* minipg requires JavaScript Promise Integration, which is supported by most modern browsers.
* The demo download size is approximately 35 MB.
* minipg supports running PostgreSQL as an explicit foreground server or starting an app with a PostgreSQL database.
* The `h9` process is the underlying Linux kernel that manages the server process.