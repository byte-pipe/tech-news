---
title: Initial Assessment of Anthropic’s Findings on Lattice Cryptography — CIRG
url: https://cirg.org/statements/1/
date: 2026-12-01
site: hackernews_api
model: llama3.2:1b
summarized_at: 2026-12-02T09:02:42.922046
---

# Initial Assessment of Anthropic’s Findings on Lattice Cryptography — CIRG

**Anthropic's Lattice Cryptography Findings**

Anthropic shared a collection of mathematical results on lattice cryptography, a leading category of post-quantum cryptography, on November 16th. The findings relate to two flavors of lattices: structured and unstructured.

**Structured Lattices**

Anthropic's research focuses on module lattices, a family of structured lattices used in several NIST PQC standards. Their most notable claim is an algorithm for attacking certain module-lattice problems, including some versions of Ring- and Module-LWE, which is discussed below.

**Unstructured Lattices**

Anthropic found no improvement in classical attacks on unstructured lattices or in quantum attacks on unstructured lattices. Moreover, their findings strengthen the theoretical foundation for cryptography based on unstructured lattices.

**Implications for NIST Standards**

Anthropic's attack algorithm requires vastly more computation than the best previously known attacks, requiring large-scale quantum computation. This scale of the attack is expected to increase the quantum security of NIST standards but is still far from practical reach.

**Recommendations**

Anthropic's findings suggest continuing the transition to post-quantum cryptography. The reported attack falls short of compromising current NIST standards, but delaying the transition would prolong reliance on existing systems that can be broken with far fewer quantum resources.

**Next Steps**

Researchers should continue to assess whether lattice cryptography techniques can threaten the standards' intended security, and those adopting the current NIST standards should choose the highest security level each application can support, and consider hybrids that combine schemes.