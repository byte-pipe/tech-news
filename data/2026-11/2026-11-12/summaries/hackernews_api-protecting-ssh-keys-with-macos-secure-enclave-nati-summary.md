---
title: Protecting SSH Keys with macOS Secure Enclave (Native Approach) | Serge Gatezh
url: https://gatezh.com/posts/macos-secure-enclave-ssh-keys/
date: 2026-11-11
site: hackernews_api
model: llama3.2:1b
summarized_at: 2026-11-12T06:15:44.393352
---

# Protecting SSH Keys with macOS Secure Enclave (Native Approach) | Serge Gatezh

**Protecting SSH Keys with macOS Secure Enclave (Native Approach)**

I've switched to Secretive, a third-party app that stores SSH keys in the Secure Enclave, which provides a much better experience than the native approach.

**Why Switched to Secretive**

My SSH keys are currently stored in the~/.ssh/ directory, which is protected by file permissions. This makes it easy for malicious scripts to access my files and potentially copy my keys. Additionally, there have been many online stories about fake interview assignments that ask to clone a repository and run it on the local machine, highlighting the importance of securing SSH keys.

**Setting Up Secretive**

To set up Secretive, follow these steps:

*   Enable Touch ID on your Mac to approve signing operations.
*   Configure Secretive to use the Secure Enclave as the SSH key storage location.
*   Import your SSH keys into Secretive using the `sc_authcommand` command.

**Key Points**

*   Secretive uses the Secure Enclave to store SSH keys, providing a more secure experience than the native approach.
*   The Secure Enclave is a security subsystem on the Mac's chip that is isolated from the main processor.
*   The actual private key is never left in memory or on disk, making it difficult to extract.
*   The workflow is similar to regular SSH keys, but with added security features.