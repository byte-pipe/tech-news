---
title: First Steps on a New Server | David Álvarez Rosa
url: https://david.alvarezrosa.com/posts/first-steps-on-a-new-server/
site_name: hackernews_api
content_file: hackernews_api-first-steps-on-a-new-server-david-álvarez-rosa
fetched_at: '2026-12-14T15:27:15.570647'
original_url: https://david.alvarezrosa.com/posts/first-steps-on-a-new-server/
author: dalvrosa
date: '2026-12-14'
published_date: '2026-05-17T17:26:00+01:00'
description: Over the last decade I’ve been playing with dozens of servers from multiple providers. These are the steps I’ve been perfecting to get up to speed fast and feel …
tags:
- hackernews
- trending
---

Over the last decade I’ve been playing with dozens of servers from
multiple providers. These are the steps I’ve been perfecting to get up
to speed fast and feel right at home on a new machine. Wrote it down
here mostly as a personal reference, but hopefully useful to someone
else too.

## Hardware, distro, andDNS§

Clean Linux install with one large root partition plus big
swap.11Predicting future partitioning needs is easy for a desktop,
but can be difficult for a server. One large root filesystem is easier
to manage.While I run Arch on my laptop, Debian tends to be a better
fit for servers because of its stability and long support window.

Point your domain22This post uses my domain alvarezrosa.com as an
example.to your server’sIPat yourDNSprovider: an A record forIPv4
and anAAAArecord forIPv6. Wait a few minutes, then verify both.

$ dig alvarezrosa.com A +short

213.32.19.229

$ dig alvarezrosa.com AAAA +short

2001:41d0:305:2100::febc

Hardware doesn’t matter: aVPS, a Raspberry Pi, or a dedicated box will
do.

## First login§

Log in as root, change the password, and update.

$ ssh root@alvarezrosa.com

$ passwd

$ apt update 
&&
 apt full-upgrade

Create a non-root user with sudo privileges.

$ useradd --create-home --groups sudo david

$ passwd david

Log out, then reconnect as the new user.

$ ssh david@alvarezrosa.com

From here on, stay on this account and use sudo when you need it.

## Dotfiles§

I like to set up dotfiles early. Debugging on an unfamiliar shell is
its own kind of miserable.33These commands treat the home directory
as a Git repository, which lets you track dotfiles without symlink
gymnastics. GitHub access can be configured shortly after this.

$ git init

$ git remote add origin https://github.com/david-alvarez-rosa/dotfiles.git

$ git fetch origin

$ git checkout -t origin/main

$ git submodule update --init --recursive

$ git config status.showUntrackedFiles no

Switch to zsh and install starship.44Oh My Zsh is a common shell
add-on, but it isn’t required for the server itself. starship is a fast
cross-shell prompt.

$ sudo apt install zsh starship

$ chsh --shell 
$(
which zsh
)

Log out and back in to confirm the shell loads correctly.

## SSHkeys§

Copy your public key to the server from your local machine.55If you
don’t have a key on your local machine yet, generate one first withssh-keygen.

$ ssh-copy-id david@alvarezrosa.com

Confirm you can get in without a password.

$ ssh david@alvarezrosa.com

If you need root access overSSH, install the key there too.

$ sudo install -d -m 
700
 /root/.ssh

$ sudo install -m 
600
 ~/.ssh/authorized_keys /root/.ssh/authorized_keys

Once that’s working, disable password auth at least for
root.66Debian’s default is alreadyPermitRootLogin prohibit-password, which only allows key-based root logins.

## Timezone, locale, and hostname§

Set the timezone and verify withdate.

$ timedatectl list-timezones

$ sudo timedatectl set-timezone Europe/Madrid

$ date

Then enableen_US.UTF-8locale and make it the default.

$ sudo vim /etc/locale.gen 
# Uncomment en_US.UTF-8

$ sudo locale-gen

$ sudo update-locale 
LANG
=
en_US.UTF-8

Set a sensible hostname and make sure/etc/hostsmatches.

$ sudo hostnamectl set-hostname homelab

$ cat /etc/hosts

127.0.0.1 localhost

::1 localhost ip6-localhost ip6-loopback

127.0.1.1 homelab

## Firewall§

Deny all inbound traffic and allow only the ports you need.77Make
sureSSHis allowed before enabling the firewall, or you will lock
yourself out of the machine.

$ sudo apt install ufw

$ sudo ufw default deny incoming

$ sudo ufw allow 22/tcp

$ sudo ufw 
enable

Add more rules only as services are exposed.

## Automatic security updates§

Security patches shouldn’t depend on remembering to log in every few
days.88Logs for unattended updates live in/var/log/unattended-upgrades/.

$ sudo apt install unattended-upgrades apt-listchanges

$ sudo dpkg-reconfigure --priority
=
low unattended-upgrades

After that, security updates mostly take care of themselves.

## Intrusion prevention§

fail2banwatches authentication logs and temporarily blocksIPs that
look like they’re brute-forcing your services.

$ sudo apt install fail2ban

$ sudo systemctl 
enable
 --now fail2ban

## Web server§

Install a web server to verify everything works end to end.99I’ve
been using Apache for quite a few years, but nginx is more lightweight
and handles concurrent connections more efficiently.

$ sudo apt install nginx

$ sudo systemctl 
enable
 --now nginx

$ sudo ufw allow 80/tcp

Open your domain in a browser. You should see the default nginx page. Then
enableHTTPSwith Let’s Encrypt.1010Certbot obtains freeTLScertificates, updates the nginx configuration for you, and sets up
automatic renewal.

$ sudo ufw allow 443/tcp

$ sudo apt install certbot python3-certbot-nginx

$ sudo certbot

Follow the prompts; Certbot rewrites the nginx config and sets up
renewal automatically. Confirm your domain loads overHTTPS.

That’s the baseline. From here, the machine is yours—go build on it.

## Read Next§

September 21, 2026self-hostingSelf-Hosting Behind CGNATLibre software, libre hardware, and my mother's basement.

June 1, 2026self-hostingSelf-Hosting on the Dark WebBringing this site to Tor as a hidden service.

November 23, 2026mathematicsDeriving Black-ScholesOption price from the no-arbitrage hypothesis.

## Subscribe§

My mailing list is free, occasional, and covers a variety of topics.
I will never sell or share your email address.

Subscribe

Subscribing needs JavaScript. Without it, email me and I will add you.

Have feedback? Email me atdavid@alvarezrosa.com.