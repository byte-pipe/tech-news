---
title: A deterministic polynomial-time algorithm for discrete logarithms in binary fields · Hexagon
url: https://hexagonmath.org/2612.02048v1
site_name: tldr
content_file: tldr-a-deterministic-polynomial-time-algorithm-for-disc
fetched_at: '2026-12-15T11:39:07.606755'
original_url: https://hexagonmath.org/2612.02048v1
date: '2026-12-15'
published_date: '2026-12-14 18:45:55'
description: We present a deterministic polynomial-time algorithm for solving the discrete logarithm problem $g^x=h$ in $\mathbb{F}_{2^n}^{\times}$ on a classical computer. Including all preprocessing, the algorithm runs in $\widetilde{O}(n^{14})$ time and uses $\widetilde{O}(n^9)$ space. It needs no supplied generator, order, advice, or factorization. We prove correctness and polynomial running time in Lean 4 and derive the stated bit bounds separately. After removing the small prime powers from $2^n-1$, we work modulo the remaining cofactor. We use a cyclic isogeny of elliptic curves and plane sections of an elliptic quartic to construct a linear system. A weighted incidence argument shows that this system determines the logarithms of selected ratios of linear factors up to a common unit. Two rounds of polynomial interpolation recover the logarithms of $g$ and $h$ up to the same unit, which cancels in a linear congruence for $x$.
tags:
- tldr
---

## Abstract

We present a deterministic polynomial-time algorithm for solving the discrete logarithm problem 
g
x
=
h
g^x=h
g
x
=
h
 in 
F
2
n
×
\mathbb{F}_{2^n}^{\times}
F
2
n
×
​
 on a classical computer. Including all preprocessing, the algorithm runs in 
O
~
(
n
14
)
\widetilde{O}(n^{14})
O
(
n
14
)
 time and uses 
O
~
(
n
9
)
\widetilde{O}(n^9)
O
(
n
9
)
 space. It needs no supplied generator, order, advice, or factorization.

We prove correctness and polynomial running time in Lean 4 and derive the stated bit bounds separately. After removing the small prime powers from 
2
n
−
1
2^n-1
2
n
−
1
, we work modulo the remaining cofactor. We use a cyclic isogeny of elliptic curves and plane sections of an elliptic quartic to construct a linear system. A weighted incidence argument shows that this system determines the logarithms of selected ratios of linear factors up to a common unit. Two rounds of polynomial interpolation recover the logarithms of 
g
g
g
 and 
h
h
h
 up to the same unit, which cancels in a linear congruence for 
x
x
x
.

## Provenance statement

Kaiyi Zhang set the research objective. OpenAI Codex contributed substantially to the algorithm design, mathematical derivations, Lean formalization, test programs, verification and drafting. The text is primarily AI-generated. No part of this work has been both checked and understood by a human at the time of this version. Lean 4 verifies correctness and polynomial running time. The explicit bit bounds are derived separately. Section 29 describes the scope and limitations of the checks.

## Tools used

OpenAI
Codex
Lean FRO
Lean 4
Version 
4.33.1

## References

1. J. Alman and V. Vassilevska Williams. A refined laser method and faster matrix multiplication (https://theoretics.episciences.org/14213/pdf). TheoretiCS 3 (2024), Article 21, 1--32. See also p. 9 on tensor rank and the base field.link
2. A. Amanov, M. van den Berg and J. Zuiddam. Multiplying matrices via polynomials. Exposition and barriers (https://arxiv.org/pdf/2610.30054#page=2). Preprint, 2026, Theorems 1.1 and 1.2.link
3. E. R. Berlekamp. Factoring polynomials over finite fields (https://doi.org/10.1002/j.1538-7305.1967.tb03174.x). Bell Syst. Tech. J. 46 (1967), 1853--1859.DOI
4. S. J. Berkowitz. On computing the determinant in small parallel time using a small number of processors (https://doi.org/10.1016/0020-0190(84)90018-8). Inform. Process. Lett. 18 (1984), 147--150.DOI
5. S. Birmpilis, G. Labahn and A. Storjohann. A fast algorithm for computing the Smith normal form with multipliers for a nonsingular integer matrix (https://arxiv.org/abs/2111.09949). Preprint, Sections 3.2--3.3, on double-plus-one lifting.link
6. D. G. Cantor and E. Kaltofen. On fast multiplication of polynomials over arbitrary algebras (https://kaltofen.math.ncsu.edu/bibliography/91/CaKa91.pdf). Acta Inform. 28 (1991), 693--701.link
7. Cogentic. Discrete logarithms in finite fields of fixed characteristic in sub-quasi-polynomial time (https://github.com/google-research/google-research/blob/4a7bc8ab0bc770e71a259b7966c500496b99010a/cogentic_research_papers/discrete_logarithm/paper.pdf). Preprint, 2026, Theorem 1.2. Google Research repository, revision 4a7bc8a .link
8. H. Darmon, M. Harris, V. Rotger and A. Venkatesh. The derived Hecke algebra for dihedral weight one forms (https://arxiv.org/abs/2207.01304). arXiv:2207.01304, 2022.arXiv
9. M. A. Forbes and V. Guruswami. Dimension expanders via rank condensers (https://arxiv.org/pdf/1411.7455#page=7). arXiv:1411.7455, Construction 2.7 and Section 6.arXiv
10. M. A. Forbes and A. Shpilka. On identity testing of tensors, low-rank recovery and compressed sensing (https://arxiv.org/abs/1111.0663). arXiv:1111.0663.arXiv
Show all 
31
 references
Show fewer references
1. D. Harvey and J. van der Hoeven. https://annals.math.princeton.edu/2021/193-2/p04 Integer multiplication in timeO(nlog⁡n)O(n\log n)O(nlogn). Ann. of Math. 193 (2021), 563--617.link
2. W. Hesse, E. Allender and D. A. Mix Barrington. Uniform constant-depth threshold circuits for division and iterated multiplication (https://doi.org/10.1016/S0022-0000(02)00025-9). J. Comput. System Sci. 65 (2002), 695--716.DOI
3. M.-D. Huang and A. K. Narayanan. Finding primitive elements in finite fields of small characteristic (https://arxiv.org/abs/1304.1206v4). arXiv:1304.1206v4, 2013.arXiv
4. C.-P. Jeannerod, V. Neiger and G. Villard. Fast computation of approximant bases in canonical form (https://arxiv.org/abs/1801.04553). arXiv:1801.04553v2, 2019, Section 3.arXiv
5. S. Khichane and V. Neiger. Matrices with displacement structure: a deterministic approach for linear systems and nullspace bases (https://arxiv.org/abs/2603.02425v2). arXiv:2603.02425v2, 2026.arXiv
6. T. Kleinjung and B. Wesolowski. Discrete logarithms in quasi-polynomial time in finite fields of fixed characteristic (https://arxiv.org/abs/1906.10668). J. Amer. Math. Soc. 35 (2022), 581--624.link
7. The Lean developers. External kernels (https://lean-lang.org/doc/reference/latest/External-Kernels/). The Lean Language Reference , Chapter 28. See also lean4export (https://github.com/leanprover/lean4export).link
8. G. Lido. A provably quasi-polynomial algorithm for the discrete logarithm problem in finite fields of small characteristic (https://arxiv.org/abs/2206.10327v2). arXiv:2206.10327v2, 2025.arXiv
9. U. Maurer and D. Raub. Black-box extension fields and the inexistence of field-homomorphic one-way permutations (https://crypto.ethz.ch/publications/MauRau07.html). ASIACRYPT 2007 , LNCS 4833 , 427--443.link
10. D. Mireles and S. Galbraith. Discrete logs and Fourier coefficients (https://page.math.tu-berlin.de/~kant/ants/Poster/Mireles_Abstract.pdf). ANTS poster abstract.link
11. S. C. Pohlig and M. E. Hellman. https://doi.org/10.1109/TIT.1978.1055817 An improved algorithm for computing logarithms over GF(ppp) and its cryptographic significance . IEEE Trans. Inform. Theory 24 (1978), 106--110.DOI
12. The Stacks Project Authors. Duality for curves (https://stacks.math.columbia.edu/tag/0E31) and Riemann--Roch (https://stacks.math.columbia.edu/tag/0BS6). The Stacks Project , Tags 0E31 and 0BS6.link
13. The Stacks Project Authors. Quotients by free actions of finite locally free group schemes (https://stacks.math.columbia.edu/tag/07S7). The Stacks Project , Tag 07S7.link
14. The Stacks Project Authors. Valuation rings (https://stacks.math.columbia.edu/tag/00I8). The Stacks Project , Tag 00I8, Lemma 10.50.2.link
15. A. V. Sutherland. https://math.mit.edu/classes/18.783/2013/LectureNotes17.pdf Complex tori, elliptic curves over the complex numbers, and latticejjj-invariants . MIT 18.783, Spring 2013, Lecture 17.link
16. A. V. Sutherland. Isogeny kernels and division polynomials (https://math.mit.edu/classes/18.783/2021/LectureNotes5.pdf#page=5). MIT 18.783, Spring 2021, Theorem 5.11.link
17. D. Sulmone, with Jarvis (AI research system). https://hexagonmath.org/2612.00587v1 Deterministic discrete logarithms in every finite field in time2O(b/log⁡b)2^{O(b/\sqrt{\log b})}2O(b/logb​)and polynomial space: Unconditional proof and end-to-end formal verification in Lean 4 . Hexagon 2612.00587v1, 2026.hexagon
18. T. Thomas. https://users.ox.ac.uk/~mert2060/webfiles/Topic.pdf Unramified Hecke theory for $\GL_2$ over a function field . Expository notes, Sections 1--4.link
19. J. F. Voloch. A note on elliptic curves over finite fields (https://www.numdam.org/item/10.24033/bsmf.2107.pdf#page=3). Bull. Soc. Math. France 116 (1988), 455--458.DOI
20. W. C. Waterhouse. Abelian varieties over finite fields (https://www.numdam.org/article/ASENS_1969_4_2_4_521_0.pdf#page=17). Ann. Sci. École Norm. Sup. (4) 2 (1969), 521--560.link
21. K. Zhang. Deterministic discrete logarithms in finite fields via lattice Gaussian sums (https://hexagonmath.org/2612.01628v1). Hexagon 2612.01628v1, 13 December 2026, Theorem 1.1 and Section 2.hexagon

## Version history

1. v1·117 pagesSubmitted byKaiyi Zhang117 pages. Theorem 1.1 states the deterministic polynomial-time result. Section 29 describes the scope of the Lean formalization and computational checks. Lean sources, proof exports and reproducible experiments are available at https://github.com/kzoacn/math/releases/tag/binary-dlog-v1.2.CurrentDec 14, 2026