---
title: 'AMD EPYC Zen 6 vs. Zen 1 Performance: 12.1x Geo Mean In Less Than 10 Years, Up To 133x In AI Review - Phoronix'
url: https://www.phoronix.com/review/amd-epyc-9006-7601
site_name: tldr
content_file: tldr-amd-epyc-zen-6-vs-zen-1-performance-121x-geo-mean
fetched_at: '2026-11-24T06:00:36.084984'
original_url: https://www.phoronix.com/review/amd-epyc-9006-7601
date: '2026-11-24'
description: 'AMD EPYC Zen 6 vs. Zen 1 Performance: 12.1x Geo Mean In Less Than 10 Years, Up To 133x In AI'
tags:
- tldr
---

# AMD EPYC Zen 6 vs. Zen 1 Performance: 12.1x Geo Mean In Less Than 10 Years, Up To 133x In AI

Written by 
Michael Larabel
 in 
Processors
 on 23 November 2026 at 11:35 AM EST. 
Page 1 of 12
. 
4 Comments
.

This month brought the availability of the newEPYC 9006"Venice" SP7 Zen 6 server processors. We have seen excellent generational gains with the likes of theEPYC 9686FandEPYC 9996over Zen 5 Turin CPUs as well assharply outperforming the competitionfrom Intel and NVIDIA. With the first-generation EPYC "Naples" processors having launched nearly ten years ago, I was curious to quantify AMD's server performance gains over the past decade. So up today is a look at how the EPYC 9996 and EPYC 9686F Zen 6 processors compare to the original EPYC Zen 1 flagship with the EPYC 7601 across real-world workloads for performance as well as power efficiency for some pretty epic gains.

The AMD EPYC 7601 launched back in June 2017 as the flagship of the EPYC Naples "Zen 1" processors. The EPYC 7601 was notable for its time with 32 x Zen 1 cores / 64 threads, 2.2GHz base frequency, 3.2GHz max boost frequency, and 64 MB of L3 cache. On the memory side was eight channel DDR4-2666 memory and for connectivity were up to 128 PCIe 3.0 lanes. The TDP of each EPYC 7601 processor is 180 Watts.

Now just shy of a decade later, the EPYC 9006 SP7 processors have begun shipping. With the AMD EPYC 9996 256-core flagship are 256 Zen 6C cores / 512 threads per socket, 2.55GHz base clock, 4.1GHz max boost frequency, and an incredible 1024MB of L3 cache. EPYC 9006 SP7 processors support DDR5 RDIMMs or up to MRDIMM-12800 memory at 16 channels. There is also 96 lanes of PCI Express 6.0. The EPYC 9996 has a 600W default power rating.

Or for the frequency-optimized flagship is the EPYC 9686F with 96 Zen 5 cores / 192 threads with a 4.05GHz base frequency and up to 5.3GHz maximum boost clock. The EPYC 9686F has a 384MB L3 cache size while also having a 600 Watt default power rating.

Over the past ten years of AMD EPYC there has been incredible architectural advancements too not reflected in the key specs alone such as AVX-512 with Zen 4 and further refined in Zen 5, security improvements to reduce the need for software-based security mitigations, and countless other architectural improvements each step of the way from Zen 1 to Zen 6.

For comparing EPYC Zen 1 to Zen 6, I dusted off the Dell PowerEdge R7425 server originally provided by AMD for EPYC Naples testing at Phoronix. Nearly ten years later, the Dell PowerEdge server with the dual AMD EPYC 7601 processors still fires up and runs reliably. The AMD EPYC 7601 2P was running with 16 x 32GB DDR4-2666 memory, Samsung SSD 860 SSD storage, and other stock components of this Naples review unit.

With the AMD EPYC 9686F 2P and EPYC 9996 2P testing was the Nigeria reference server with 32 x 64GB MRDIMM-12800 memory, and Micron MTFDMBQ7T6THM-1BP1JABDC PCIe Gen6 SSD.

The AMD EPYC Naples and EPYC Venice servers were tested on the same software stack with using Ubuntu 26.10 for a very up-to-date open-source software experience. Ubuntu 26.10 ships with the Linux 7.3 kernel and GCC 15.3 compiler by default.

In addition to the raw performance testing for EPYC Zen 1 vs. EPYC Zen 6, the CPU power consumption and performance-per-Watt were also compared using the exposed CPU PowerCap/RAPL sensors of 2P processor configuration.

4 Comments
   -   
Next Page

Tweet

 

Page 1 - Introduction
Page 2 - AI Benchmarks
Page 3 - HPC Benchmarks: libxsmm, NAMD, GROMACS, Incompact3D
Page 4 - HPC Benchmarks: OpenRadioss, QuantLib, BRL-CAD
Page 5 - HPC Benchmarks: OpenFOAM CFD, GPAW, HPCG, NPB
Page 6 - HPC Benchmarks: RELION, NWChem, WRF
Page 7 - OpenSSL, Regex, JSON, RocksDB
Page 8 - Blender, Creator Workloads
Page 9 - Code Compilation
Page 10 - Video Encoding
Page 11 - Stockfish, 7-Zip, ASTC, C-Ray, Sysbench
Page 12 - AMD EPYC Zen 1 vs. Zen 6 Benchmarks

Page: 
   1   
   2   
   3   
   4   
   5   
   6   
   7   
   8   
   9   
   10   
   11   
   12   
   Next Page