---
title: 'GitHub - martin-olivier/airgorah: A WiFi security auditing software · GitHub'
url: https://github.com/martin-olivier/airgorah
site_name: github
content_file: github-github-martin-olivierairgorah-a-wifi-security-audi
fetched_at: '2026-11-15T22:28:04.342586'
original_url: https://github.com/martin-olivier/airgorah
author: martin-olivier
description: A WiFi security auditing software. Contribute to martin-olivier/airgorah development by creating an account on GitHub.
---

main
Branches
Tags
Go to file
Code
Open more actions menu

## Latest commit

 

## History

104 Commits
104 Commits

## Folders and files

Name
Name
Last commit message
Last commit date
.github
.github
 
 
crates
crates
 
 
package
package
 
 
.fpm
.fpm
 
 
.gitignore
.gitignore
 
 
Cargo.lock
Cargo.lock
 
 
Cargo.toml
Cargo.toml
 
 
Dockerfile
Dockerfile
 
 
LICENSE
LICENSE
 
 
README.md
README.md
 
 
View all files

## Repository files navigation

# Airgorah

A WiFi security auditing software

Installation|Usage|Credits

Airgorahis a WiFi security auditing software that can capture nearby WiFi traffic, discover clients connected to access points, perform deauthentication attacks, capture handshakes and PMKIDs, and crack the password of access points.

It is written in Rust and usesGTK4for the graphical part.

⭐ Don't forget to put a star if you like the project!

## Legal

⚠️Airgorah is designed to be used in testing and discovering flaws in networks you are owner of. Performing attacks on WiFi networks you are not owner of is illegal in almost all countries. I am not responsible for whatever damage you may cause by using this software.

## Requirements

This software only works onlinux. The graphical interface runs as a normal
user (so it works under bothX11andWayland). When a privileged operation is
needed, it launches a small privileged agent (airgorah-agent) viapolkit,
which will prompt for authentication once.

You will also need a wireless network card that supportsmonitor modeandpacket injection.

## Installation

The installation instructions are availablehere.

## Usage

The documentation about the usage of the application is availablehere.

## License

This project is released underMITlicense.

## Contributing

If you have any question about the usage of the application, do not hesitate to open adiscussion

If you want to report a bug or provide a feature, do not hesitate to open anissueor submit apull request