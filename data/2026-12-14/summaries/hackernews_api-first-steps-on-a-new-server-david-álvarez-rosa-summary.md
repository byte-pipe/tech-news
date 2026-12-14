---
title: First Steps on a New Server | David Álvarez Rosa
url: https://david.alvarezrosa.com/posts/first-steps-on-a-new-server/
date: 2026-12-14
site: hackernews_api
model: gemma3:12b
summarized_at: 2026-12-14T15:36:01.946533
---

# First Steps on a New Server | David Álvarez Rosa

# First Steps on a New Server: Summary

This document outlines the steps the author has refined over a decade for quickly setting up and configuring new servers. It's intended as a personal reference but is also shared for the benefit of others.

## Hardware, Distribution, and DNS

*   **Hardware:** Any hardware will do, whether it's a VPS, Raspberry Pi, or dedicated server.
*   **Distribution:** A clean Linux install with a single large root partition and swap is recommended for ease of management. Debian is preferred over Arch for server stability and long-term support.
*   **DNS:** Point your domain to the server's IPv4 and IPv6 addresses using A and AAAA records respectively, then verify the changes.

## Initial Login and User Creation

*   **Initial Login:** Log in as root, change the password, and immediately update the system.
*   **User Creation:** Create a non-root user with sudo privileges for secure access.
*   **Switch User:** Log out and reconnect as the new user, and use `sudo` when elevated privileges are required.

## Dotfiles Configuration

*   **Dotfiles:** Initialize a Git repository in the home directory to manage dotfiles effectively.
*   **Shell:** Switch to Zsh and install Starship for a faster and more customizable prompt.

## SSH Key Setup

*   **Key Copy:** Copy your public SSH key to the server to enable passwordless login.
*   **Root Access:** If needed, install your public key for root access.
*   **Disable Password Auth:** Disable password authentication for root to enhance security.

## Timezone, Locale, and Hostname

*   **Timezone:** Set the correct timezone using `timedatectl`.
*   **Locale:** Enable the `en_US.UTF-8` locale and set it as the default.
*   **Hostname:** Set a sensible hostname and ensure the `/etc/hosts` file is updated accordingly.

## Firewall Configuration

*   **Firewall:** Install and enable UFW (Uncomplicated Firewall).
*   **Default Deny:** Deny all inbound traffic by default.
*   **Allow SSH:** Allow SSH traffic (port 22) before enabling the firewall to avoid being locked out.
*   **Service Ports:** Only open ports for services as they are exposed.

## Automatic Security Updates

*   **Unattended Upgrades:** Install and configure `unattended-upgrades` to automatically apply security patches.

## Intrusion Prevention

*   **Fail2ban:** Install and enable Fail2ban to monitor authentication logs and block brute-force attempts.

## Web Server Installation

*   **Web Server:** Install a web server (Nginx is recommended for efficiency) to verify basic functionality.
*   **HTTPS:** Enable HTTPS with Let's Encrypt and Certbot for secure connections.

## Further Steps & Resources

*   The article concludes with a baseline setup and encourages the user to build upon it.
*   "Read Next" section suggests further explorations into self-hosting, mathematics, and privacy.
*   A subscription form for a mailing list is provided.