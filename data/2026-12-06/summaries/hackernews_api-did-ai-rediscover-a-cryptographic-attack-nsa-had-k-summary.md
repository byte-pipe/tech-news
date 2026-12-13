---
title: Did AI rediscover a cryptographic attack NSA had known since 2015?
url: https://an.dywa.ng/ecc.html
date: 2026-12-05
site: hackernews_api
model: llama3.2:1b
summarized_at: 2026-12-06T00:22:33.208717
---

# Did AI rediscover a cryptographic attack NSA had known since 2015?

# Did AI Rediscover a Cryptographic Attack NSA Had Known Since 2015?

## Background

* The NSA announced recent discoveries that impact the security of some cryptographic systems currently in use.
* The discovery is separate from a galactic quantum attack on modular lattice post-quantum cryptography (PQC) on Monday.
* The NSA had known of a weakness in elliptic curve cryptography (ECC) since 2015, which allowed for expensive but feasible attacks on 256-bit curves.

## Recent Discovery and Impact

* The weakness is known as a "Recent Discovery".
* This weakness can no longer be kept secret due to the use of Large Language Models (LLMs) to reproduce the attack.
* The risk of continued public use of 256-bit curves outweighs their surveillance benefits to the agencies.
* This weakness is specifically mentioned as the Curve25519 in particular.

## What hasn't been affected

* The NSA advisory advises users to:
	+ Enable PQC settings where available.
	+ Configure to the strongest approved classical options.
	+ See the Appendix for CNSA 1.0-approved algorithms.

## Impact on CNSA 1.0-approved Algorithms

* The cryptographic bombshell didn't hurt these algorithms, they are still fine in the interim.
* The NSA advisory provides information on the asymmetric algorithms in CNSA 1.0:

### Algorithms

* Elliptic Curve DSA (192 bits, P-384)
* Elliptic Curve DH (192 bits, P-384)
* Modular exponentiation DH (128 bits, 3072-bit modulus)
* RSA (128 bits, 3072-bit modulus)

## Comparison to other algorithms

* Modular exponentiation DH relies on the hardness of discrete logarithm.
* RSA relies on the hardness of discrete logarithm as well, with 128 bits being the current standard.

## Conclusion

* The Recent Discovery is not a surprise to the NSA, and they are confident it won't be optimized to break 384-bit or bigger curves.
* The use of 256-bit curves is no longer secure, and Chrome's decision to drop P-256 certificates may be due to the NSA's knowledge of the weakness.