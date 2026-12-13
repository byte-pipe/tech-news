---
title: A security warning about the BN254 curve | Ethereum Foundation Blog
url: https://blog.ethereum.org/2026/12/06/bn254-security-warning
site_name: tldr
content_file: tldr-a-security-warning-about-the-bn254-curve-ethereum
fetched_at: '2026-12-08T07:07:24.176062'
original_url: https://blog.ethereum.org/2026/12/06/bn254-security-warning
date: '2026-12-08'
description: This is a security warning about BN254, a curve relied upon by Tornado Cash and other SNARK-based systems across Ethereum and other networks. BN254 should now...
tags:
- tldr
---

# A security warning about the BN254 curve

## Posted by Justin Drake, Antonio Sanso on December 6, 2026

Security

This is a security warning about BN254, a curve relied upon by Tornado Cash and other SNARK-based systems across Ethereum and other networks. BN254 should now be treated as insecure, including against classical, non-quantum attackers.

Ethereum L1 is not at risk. ETH and tokens held in ordinary wallets are not affected and need no action.

Tornado Cash users are recommended to calmly withdraw their funds in the coming weeks. Do not panic and do not rush: withdrawal is one transaction per deposit. To move safely:

* Withdraw to a wallet you control.
* For better privacy, use a fresh address for each withdrawal.
* Never share your note. It is the key to your deposit and no one legitimate should ask for it.
* Expect fake sites and fake recovery services. Only enter your note into a Tornado Cash interface you trust.

Other privacy solutions, such as RAILGUN and Privacy Pools, also depend on BN254. Users should look to those applications for guidance.

Rollups, bridges and applications using BN254 proofs, on any chain, should re-examine their defence in depth. Most Ethereum applications remain unaffected.

Previous post

Next post