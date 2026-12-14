---
title: 'GitHub - antoniaci/blackbird: An OSINT tool to search for accounts by username and email in social networks. · GitHub'
url: https://github.com/antoniaci/blackbird
site_name: github
content_file: github-github-antoniaciblackbird-an-osint-tool-to-search
fetched_at: '2026-12-14T06:01:07.443050'
original_url: https://github.com/antoniaci/blackbird
author: antoniaci
description: An OSINT tool to search for accounts by username and email in social networks. - antoniaci/blackbird
---

main
Branches
Tags
Go to file
Code
Open more actions menu

## Latest commit

 

## History

655 Commits
655 Commits

## Folders and files

Name
Name
Last commit message
Last commit date
.github
.github
 
 
assets
assets
 
 
data
data
 
 
docs
docs
 
 
src
src
 
 
tests
tests
 
 
.env
.env
 
 
.gitignore
.gitignore
 
 
Dockerfile
Dockerfile
 
 
README.md
README.md
 
 
blackbird.py
blackbird.py
 
 
requirements.txt
requirements.txt
 
 
View all files

## Repository files navigation

# Blackbird

Blackbird is a powerful OSINT tool that combines fast username and email searches across more than 600 platforms with free AI-powered profiling. By leveraging community-driven projects like WhatsMyName, it ensures low false positive rates and high-quality results. Features include smart filters, polished PDF/CSV exports, and fully automated analysis — all from a single CLI.

### Setup

Clone the repository

git clone https://github.com/p1ngul1n0/blackbird

cd
 blackbird

Install requirements

pip install -r requirements.txt

### OTinstaller (Linux)

You can also install Blackbird withOTinstaller, a third-party installer. Report install problems onits issue tracker.

pipx install otinstaller
otinstaller init
otinstaller install blackbird
otinstaller run blackbird -- --username johndoe

With OTinstaller, useotinstaller run blackbird -- <options>in place ofpython blackbird.py <options>in the examples below.

### Usage

Search by username

python blackbird.py --username johndoe

Search by email

python blackbird.py --email johndoe@example.com 

Export results to PDF

python blackbird.py --email --pdf

## ✨ AI (Free)

Blackbird integrates an AI engine that analyzes the sites where a username or email is found and returns a behavioral and technical profile of the user — helping you understand more, with less effort.

* No sensitive data is shared — only site names are sent
* Usage is completely free, with a fair daily limit
* AI results are also included in PDF exports (--pdf)

#### Generate an API key:

python blackbird.py --setup-ai

#### Use it

python blackbird.py --username johndoe --ai

## More

For more details about the project, visit theDocs

### Project Developer

Lucas Antoniaci

### WhatsMyName

Blackbird is fully integrated withWhatsMyNameproject, witch has 600+ sites to perform accurate reverse username search.

### Sponsors

### Disclaimer

This or previous program is for Educational purpose ONLY. Do not use it without permission. 
The usual disclaimer applies, especially the fact that me (P1ngul1n0) is not liable for any 
damages caused by direct or indirect use of the information or functionality provided by these 
programs. The author or any Internet provider bears NO responsibility for content or misuse 
of these programs or any derivatives thereof. By using these programs you accept the fact 
that any damage (dataloss, system crash, system compromise, etc.) caused by the use of these 
programs is not P1ngul1n0's responsibility.