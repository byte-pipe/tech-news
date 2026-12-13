---
title: Roc version 0.1.0, eight years in the making
url: https://rtfeldman.com/roc-0.1.0
site_name: hnrss
content_file: hnrss-roc-version-010-eight-years-in-the-making
fetched_at: '2026-12-01T09:00:00.611764'
original_url: https://rtfeldman.com/roc-0.1.0
date: '2026-11-30'
description: Roc version 0.1.0, eight years in the making
tags:
- hackernews
- hnrss
---

# Roc version 0.1.0, eight years in the making

November 30, 2026

After eight years of development, theRoc programming languagehas its first numbered release:version 0.1.0!

There are too many contributors to thank for all their incredible work on the road to this milestone, but I at least want to mention (in alphabetical order)Agus Zubiaga,Anthony Bullard,Anton-4,Aurélien Geron,Ayaz Hafiz,Brendan Hansknecht,Brian Carroll,Folkert de Vries,Hannes,Jack Scully,Jared Ramirez,Jasper Woudenberg,Jelle Teeuwissen,Josh Warner,JRI98,Luke Boswell,MagicMan,Niclas Åhdén,Sam Mohr,Stephan, andSteve Howell.

Thank you all so much!

## What is Roc?

Roc is a programming language with the taglinefast, friendly, functional.

It's designed tobuild faster than Goand output programs thatrun nearly as fast as Rust, withuser-friendly toolingand afriendly community, plussecurity and reliability guaranteesyou can't find in any mainstream language today. Roc hasn't achieved all of its goals yet (version 0.1 is not 1.0!) but as you'll see, 0.1.0 has a lot.

Roc 0.1.0 compiles to standalone binaries (with hot reloading out-the-box) or to WebAssembly, it combinesHindley-Milner type inferencewithpurity inferenceandstatic dispatch, and uses a novel system ofplatforms and applicationsto let you build on lower-level languages without aFFIcompromising guarantees.

I started designing the language in 2018 with a goal of making anElm-inspired experience for "the long tail of use cases." Back then, Elm was focused only on user interfaces, although now withAcadiaits scope has expanded—check it outif you haven't already! Roc has evolved its own character over time, so although the languages still have much in common, there are some obvious differences too.

I made the first compiler commit in 2019, andtalked about the project publicly in 2020. More contributors got involved then, leading to promising early results that I spoke aboutat Strange Loop 2021. We incorporated research from theKokaandMorphiclanguages, but hit a major architectural problem along the way,which I talked about in detail with Ayaz Hafiz in 2024. This led to a 2025 scratch-rewrite of the compiler, whichwe completed earlier in 2026.

Many details in the language's design changed over those years, yet the types in thestandard librarystill look about how they did in my 2018 sketches. (One of the reasons for holding off on making a numbered release was to set a clear expectation not to expect stability. Things are much more stable these days!)

There'smore detail about language specifics below, as well as ashowcase of projectscommunity members have built. But first, some numbers!

## Fast Programs

One of Roc's goals is to approach the performance of speed-focused languages like Rust and C++, without quite matching it (since Roc does automatic memory management and is stricter about memory safety than Rust, and both of those design choices have runtime performance costs). So how close can Roc get?

Here are some performance benchmarks across four community projects. Each includes a comparison to Rust or C, and all were built with the highest levels of optimization in their respective compilers.

### roc-deflate

InHow close can pure FP get to C?, I comparedNiclas Åhdén'sroc-deflatewith C's libdeflate across 144 compression benchmarks. You can read more about these measurements in that article, but the quick summary is that roc-deflate had a median slowdown (compared to libdeflate) of 2.6% on an M1 MacBook Pro and 8.9% on a Ryzen 3900X. Here's the main chart from that article:

#### Compression on Silesia corpus

M1 MacBook Pro

Ryzen 3900X Ubuntu

MB/s

700

600

500

400

300

200

100

0

file that ran fastest

file that ran slowest

L1

L2

L3

L4

L5

L6

L7

L8

L9

L10

L11

L12

* libdeflate
* roc-deflate

libdeflate at L1 compression

230.57 MB/s compressing dickens

(median across 15 runs)

libdeflate at L1 compression

248.31 MB/s compressing mozilla

(median across 15 runs)

libdeflate at L1 compression

312.26 MB/s compressing mr

(median across 15 runs)

libdeflate at L1 compression

601.03 MB/s compressing nci

(median across 15 runs)

libdeflate at L1 compression

169.98 MB/s compressing ooffice

(median across 15 runs)

libdeflate at L1 compression

284.01 MB/s compressing osdb

(median across 15 runs)

libdeflate at L1 compression

281.14 MB/s compressing reymont

(median across 15 runs)

libdeflate at L1 compression

344.00 MB/s compressing samba

(median across 15 runs)

libdeflate at L1 compression

160.21 MB/s compressing sao

(median across 15 runs)

libdeflate at L1 compression

268.58 MB/s compressing webster

(median across 15 runs)

libdeflate at L1 compression

145.93 MB/s compressing x-ray

(median across 15 runs)

libdeflate at L1 compression

476.83 MB/s compressing xml

(median across 15 runs)

roc-deflate at L1 compression

202.92 MB/s compressing dickens

(median across 15 runs)

roc-deflate at L1 compression

225.79 MB/s compressing mozilla

(median across 15 runs)

roc-deflate at L1 compression

277.57 MB/s compressing mr

(median across 15 runs)

roc-deflate at L1 compression

529.49 MB/s compressing nci

(median across 15 runs)

roc-deflate at L1 compression

153.99 MB/s compressing ooffice

(median across 15 runs)

roc-deflate at L1 compression

257.14 MB/s compressing osdb

(median across 15 runs)

roc-deflate at L1 compression

245.80 MB/s compressing reymont

(median across 15 runs)

roc-deflate at L1 compression

309.79 MB/s compressing samba

(median across 15 runs)

roc-deflate at L1 compression

145.28 MB/s compressing sao

(median across 15 runs)

roc-deflate at L1 compression

239.18 MB/s compressing webster

(median across 15 runs)

roc-deflate at L1 compression

134.66 MB/s compressing x-ray

(median across 15 runs)

roc-deflate at L1 compression

419.07 MB/s compressing xml

(median across 15 runs)

libdeflate at L2 compression

161.68 MB/s compressing dickens

(median across 15 runs)

libdeflate at L2 compression

184.55 MB/s compressing mozilla

(median across 15 runs)

libdeflate at L2 compression

204.86 MB/s compressing mr

(median across 15 runs)

libdeflate at L2 compression

453.14 MB/s compressing nci

(median across 15 runs)

libdeflate at L2 compression

128.05 MB/s compressing ooffice

(median across 15 runs)

libdeflate at L2 compression

203.10 MB/s compressing osdb

(median across 15 runs)

libdeflate at L2 compression

207.66 MB/s compressing reymont

(median across 15 runs)

libdeflate at L2 compression

249.57 MB/s compressing samba

(median across 15 runs)

libdeflate at L2 compression

112.78 MB/s compressing sao

(median across 15 runs)

libdeflate at L2 compression

198.86 MB/s compressing webster

(median across 15 runs)

libdeflate at L2 compression

117.18 MB/s compressing x-ray

(median across 15 runs)

libdeflate at L2 compression

352.59 MB/s compressing xml

(median across 15 runs)

roc-deflate at L2 compression

143.60 MB/s compressing dickens

(median across 15 runs)

roc-deflate at L2 compression

168.37 MB/s compressing mozilla

(median across 15 runs)

roc-deflate at L2 compression

182.07 MB/s compressing mr

(median across 15 runs)

roc-deflate at L2 compression

409.82 MB/s compressing nci

(median across 15 runs)

roc-deflate at L2 compression

118.08 MB/s compressing ooffice

(median across 15 runs)

roc-deflate at L2 compression

185.41 MB/s compressing osdb

(median across 15 runs)

roc-deflate at L2 compression

183.69 MB/s compressing reymont

(median across 15 runs)

roc-deflate at L2 compression

228.02 MB/s compressing samba

(median across 15 runs)

roc-deflate at L2 compression

105.68 MB/s compressing sao

(median across 15 runs)

roc-deflate at L2 compression

181.07 MB/s compressing webster

(median across 15 runs)

roc-deflate at L2 compression

107.00 MB/s compressing x-ray

(median across 15 runs)

roc-deflate at L2 compression

323.17 MB/s compressing xml

(median across 15 runs)

libdeflate at L3 compression

130.85 MB/s compressing dickens

(median across 15 runs)

libdeflate at L3 compression

169.26 MB/s compressing mozilla

(median across 15 runs)

libdeflate at L3 compression

171.11 MB/s compressing mr

(median across 15 runs)

libdeflate at L3 compression

415.29 MB/s compressing nci

(median across 15 runs)

libdeflate at L3 compression

118.92 MB/s compressing ooffice

(median across 15 runs)

libdeflate at L3 compression

183.10 MB/s compressing osdb

(median across 15 runs)

libdeflate at L3 compression

169.42 MB/s compressing reymont

(median across 15 runs)

libdeflate at L3 compression

223.27 MB/s compressing samba

(median across 15 runs)

libdeflate at L3 compression

100.60 MB/s compressing sao

(median across 15 runs)

libdeflate at L3 compression

173.36 MB/s compressing webster

(median across 15 runs)

libdeflate at L3 compression

116.62 MB/s compressing x-ray

(median across 15 runs)

libdeflate at L3 compression

324.65 MB/s compressing xml

(median across 15 runs)

roc-deflate at L3 compression

122.04 MB/s compressing dickens

(median across 15 runs)

roc-deflate at L3 compression

158.29 MB/s compressing mozilla

(median across 15 runs)

roc-deflate at L3 compression

159.07 MB/s compressing mr

(median across 15 runs)

roc-deflate at L3 compression

382.21 MB/s compressing nci

(median across 15 runs)

roc-deflate at L3 compression

111.14 MB/s compressing ooffice

(median across 15 runs)

roc-deflate at L3 compression

171.27 MB/s compressing osdb

(median across 15 runs)

roc-deflate at L3 compression

157.19 MB/s compressing reymont

(median across 15 runs)

roc-deflate at L3 compression

209.86 MB/s compressing samba

(median across 15 runs)

roc-deflate at L3 compression

95.51 MB/s compressing sao

(median across 15 runs)

roc-deflate at L3 compression

162.75 MB/s compressing webster

(median across 15 runs)

roc-deflate at L3 compression

105.93 MB/s compressing x-ray

(median across 15 runs)

roc-deflate at L3 compression

300.31 MB/s compressing xml

(median across 15 runs)

libdeflate at L4 compression

119.94 MB/s compressing dickens

(median across 15 runs)

libdeflate at L4 compression

158.07 MB/s compressing mozilla

(median across 15 runs)

libdeflate at L4 compression

156.88 MB/s compressing mr

(median across 15 runs)

libdeflate at L4 compression

376.70 MB/s compressing nci

(median across 15 runs)

libdeflate at L4 compression

113.68 MB/s compressing ooffice

(median across 15 runs)

libdeflate at L4 compression

164.59 MB/s compressing osdb

(median across 15 runs)

libdeflate at L4 compression

152.16 MB/s compressing reymont

(median across 15 runs)

libdeflate at L4 compression

207.97 MB/s compressing samba

(median across 15 runs)

libdeflate at L4 compression

94.48 MB/s compressing sao

(median across 15 runs)

libdeflate at L4 compression

158.64 MB/s compressing webster

(median across 15 runs)

libdeflate at L4 compression

116.63 MB/s compressing x-ray

(median across 15 runs)

libdeflate at L4 compression

294.31 MB/s compressing xml

(median across 15 runs)

roc-deflate at L4 compression

113.71 MB/s compressing dickens

(median across 15 runs)

roc-deflate at L4 compression

148.77 MB/s compressing mozilla

(median across 15 runs)

roc-deflate at L4 compression

149.00 MB/s compressing mr

(median across 15 runs)

roc-deflate at L4 compression

356.47 MB/s compressing nci

(median across 15 runs)

roc-deflate at L4 compression

107.59 MB/s compressing ooffice

(median across 15 runs)

roc-deflate at L4 compression

156.41 MB/s compressing osdb

(median across 15 runs)

roc-deflate at L4 compression

142.45 MB/s compressing reymont

(median across 15 runs)

roc-deflate at L4 compression

197.17 MB/s compressing samba

(median across 15 runs)

roc-deflate at L4 compression

89.37 MB/s compressing sao

(median across 15 runs)

roc-deflate at L4 compression

151.15 MB/s compressing webster

(median across 15 runs)

roc-deflate at L4 compression

106.32 MB/s compressing x-ray

(median across 15 runs)

roc-deflate at L4 compression

278.53 MB/s compressing xml

(median across 15 runs)

libdeflate at L5 compression

95.14 MB/s compressing dickens

(median across 15 runs)

libdeflate at L5 compression

133.06 MB/s compressing mozilla

(median across 15 runs)

libdeflate at L5 compression

129.45 MB/s compressing mr

(median across 15 runs)

libdeflate at L5 compression

287.09 MB/s compressing nci

(median across 15 runs)

libdeflate at L5 compression

95.87 MB/s compressing ooffice

(median across 15 runs)

libdeflate at L5 compression

140.08 MB/s compressing osdb

(median across 15 runs)

libdeflate at L5 compression

120.63 MB/s compressing reymont

(median across 15 runs)

libdeflate at L5 compression

170.75 MB/s compressing samba

(median across 15 runs)

libdeflate at L5 compression

83.22 MB/s compressing sao

(median across 15 runs)

libdeflate at L5 compression

125.60 MB/s compressing webster

(median across 15 runs)

libdeflate at L5 compression

102.48 MB/s compressing x-ray

(median across 15 runs)

libdeflate at L5 compression

229.70 MB/s compressing xml

(median across 15 runs)

roc-deflate at L5 compression

90.27 MB/s compressing dickens

(median across 15 runs)

roc-deflate at L5 compression

125.87 MB/s compressing mozilla

(median across 15 runs)

roc-deflate at L5 compression

122.34 MB/s compressing mr

(median across 15 runs)

roc-deflate at L5 compression

311.35 MB/s compressing nci

(median across 15 runs)

roc-deflate at L5 compression

89.73 MB/s compressing ooffice

(median across 15 runs)

roc-deflate at L5 compression

133.37 MB/s compressing osdb

(median across 15 runs)

roc-deflate at L5 compression

115.52 MB/s compressing reymont

(median across 15 runs)

roc-deflate at L5 compression

167.01 MB/s compressing samba

(median across 15 runs)

roc-deflate at L5 compression

76.99 MB/s compressing sao

(median across 15 runs)

roc-deflate at L5 compression

123.12 MB/s compressing webster

(median across 15 runs)

roc-deflate at L5 compression

90.40 MB/s compressing x-ray

(median across 15 runs)

roc-deflate at L5 compression

237.29 MB/s compressing xml

(median across 15 runs)

libdeflate at L6 compression

70.60 MB/s compressing dickens

(median across 15 runs)

libdeflate at L6 compression

107.04 MB/s compressing mozilla

(median across 15 runs)

libdeflate at L6 compression

96.85 MB/s compressing mr

(median across 15 runs)

libdeflate at L6 compression

221.32 MB/s compressing nci

(median across 15 runs)

libdeflate at L6 compression

82.91 MB/s compressing ooffice

(median across 15 runs)

libdeflate at L6 compression

122.89 MB/s compressing osdb

(median across 15 runs)

libdeflate at L6 compression

79.91 MB/s compressing reymont

(median across 15 runs)

libdeflate at L6 compression

129.19 MB/s compressing samba

(median across 15 runs)

libdeflate at L6 compression

67.48 MB/s compressing sao

(median across 15 runs)

libdeflate at L6 compression

96.76 MB/s compressing webster

(median across 15 runs)

libdeflate at L6 compression

102.50 MB/s compressing x-ray

(median across 15 runs)

libdeflate at L6 compression

178.60 MB/s compressing xml

(median across 15 runs)

roc-deflate at L6 compression

72.83 MB/s compressing dickens

(median across 15 runs)

roc-deflate at L6 compression

107.54 MB/s compressing mozilla

(median across 15 runs)

roc-deflate at L6 compression

98.92 MB/s compressing mr

(median across 15 runs)

roc-deflate at L6 compression

246.59 MB/s compressing nci

(median across 15 runs)

roc-deflate at L6 compression

81.43 MB/s compressing ooffice

(median across 15 runs)

roc-deflate at L6 compression

122.02 MB/s compressing osdb

(median across 15 runs)

roc-deflate at L6 compression

84.85 MB/s compressing reymont

(median across 15 runs)

roc-deflate at L6 compression

134.11 MB/s compressing samba

(median across 15 runs)

roc-deflate at L6 compression

66.36 MB/s compressing sao

(median across 15 runs)

roc-deflate at L6 compression

101.16 MB/s compressing webster

(median across 15 runs)

roc-deflate at L6 compression

90.67 MB/s compressing x-ray

(median across 15 runs)

roc-deflate at L6 compression

194.35 MB/s compressing xml

(median across 15 runs)

libdeflate at L7 compression

54.23 MB/s compressing dickens

(median across 15 runs)

libdeflate at L7 compression

75.96 MB/s compressing mozilla

(median across 15 runs)

libdeflate at L7 compression

66.46 MB/s compressing mr

(median across 15 runs)

libdeflate at L7 compression

157.22 MB/s compressing nci

(median across 15 runs)

libdeflate at L7 compression

70.52 MB/s compressing ooffice

(median across 15 runs)

libdeflate at L7 compression

117.53 MB/s compressing osdb

(median across 15 runs)

libdeflate at L7 compression

46.77 MB/s compressing reymont

(median across 15 runs)

libdeflate at L7 compression

91.00 MB/s compressing samba

(median across 15 runs)

libdeflate at L7 compression

59.49 MB/s compressing sao

(median across 15 runs)

libdeflate at L7 compression

71.34 MB/s compressing webster

(median across 15 runs)

libdeflate at L7 compression

102.43 MB/s compressing x-ray

(median across 15 runs)

libdeflate at L7 compression

128.20 MB/s compressing xml

(median across 15 runs)

roc-deflate at L7 compression

56.93 MB/s compressing dickens

(median across 15 runs)

roc-deflate at L7 compression

79.18 MB/s compressing mozilla

(median across 15 runs)

roc-deflate at L7 compression

70.19 MB/s compressing mr

(median across 15 runs)

roc-deflate at L7 compression

174.91 MB/s compressing nci

(median across 15 runs)

roc-deflate at L7 compression

70.27 MB/s compressing ooffice

(median across 15 runs)

roc-deflate at L7 compression

115.95 MB/s compressing osdb

(median across 15 runs)

roc-deflate at L7 compression

51.20 MB/s compressing reymont

(median across 15 runs)

roc-deflate at L7 compression

96.46 MB/s compressing samba

(median across 15 runs)

roc-deflate at L7 compression

59.40 MB/s compressing sao

(median across 15 runs)

roc-deflate at L7 compression

75.99 MB/s compressing webster

(median across 15 runs)

roc-deflate at L7 compression

90.26 MB/s compressing x-ray

(median across 15 runs)

roc-deflate at L7 compression

141.60 MB/s compressing xml

(median across 15 runs)

libdeflate at L8 compression

37.50 MB/s compressing dickens

(median across 15 runs)

libdeflate at L8 compression

39.17 MB/s compressing mozilla

(median across 15 runs)

libdeflate at L8 compression

43.21 MB/s compressing mr

(median across 15 runs)

libdeflate at L8 compression

83.68 MB/s compressing nci

(median across 15 runs)

libdeflate at L8 compression

52.45 MB/s compressing ooffice

(median across 15 runs)

libdeflate at L8 compression

106.76 MB/s compressing osdb

(median across 15 runs)

libdeflate at L8 compression

24.87 MB/s compressing reymont

(median across 15 runs)

libdeflate at L8 compression

55.69 MB/s compressing samba

(median across 15 runs)

libdeflate at L8 compression

51.86 MB/s compressing sao

(median across 15 runs)

libdeflate at L8 compression

45.55 MB/s compressing webster

(median across 15 runs)

libdeflate at L8 compression

91.30 MB/s compressing x-ray

(median across 15 runs)

libdeflate at L8 compression

80.95 MB/s compressing xml

(median across 15 runs)

roc-deflate at L8 compression

39.56 MB/s compressing dickens

(median across 15 runs)

roc-deflate at L8 compression

43.00 MB/s compressing mozilla

(median across 15 runs)

roc-deflate at L8 compression

45.70 MB/s compressing mr

(median across 15 runs)

roc-deflate at L8 compression

91.28 MB/s compressing nci

(median across 15 runs)

roc-deflate at L8 compression

52.69 MB/s compressing ooffice

(median across 15 runs)

roc-deflate at L8 compression

101.66 MB/s compressing osdb

(median across 15 runs)

roc-deflate at L8 compression

27.81 MB/s compressing reymont

(median across 15 runs)

roc-deflate at L8 compression

60.04 MB/s compressing samba

(median across 15 runs)

roc-deflate at L8 compression

51.65 MB/s compressing sao

(median across 15 runs)

roc-deflate at L8 compression

48.78 MB/s compressing webster

(median across 15 runs)

roc-deflate at L8 compression

81.01 MB/s compressing x-ray

(median across 15 runs)

roc-deflate at L8 compression

86.27 MB/s compressing xml

(median across 15 runs)

libdeflate at L9 compression

34.82 MB/s compressing dickens

(median across 15 runs)

libdeflate at L9 compression

27.51 MB/s compressing mozilla

(median across 15 runs)

libdeflate at L9 compression

38.60 MB/s compressing mr

(median across 15 runs)

libdeflate at L9 compression

58.64 MB/s compressing nci

(median across 15 runs)

libdeflate at L9 compression

47.26 MB/s compressing ooffice

(median across 15 runs)

libdeflate at L9 compression

106.10 MB/s compressing osdb

(median across 15 runs)

libdeflate at L9 compression

20.65 MB/s compressing reymont

(median across 15 runs)

libdeflate at L9 compression

43.95 MB/s compressing samba

(median across 15 runs)

libdeflate at L9 compression

51.18 MB/s compressing sao

(median across 15 runs)

libdeflate at L9 compression

40.57 MB/s compressing webster

(median across 15 runs)

libdeflate at L9 compression

91.69 MB/s compressing x-ray

(median across 15 runs)

libdeflate at L9 compression

68.13 MB/s compressing xml

(median across 15 runs)

roc-deflate at L9 compression

36.73 MB/s compressing dickens

(median across 15 runs)

roc-deflate at L9 compression

30.48 MB/s compressing mozilla

(median across 15 runs)

roc-deflate at L9 compression

40.95 MB/s compressing mr

(median across 15 runs)

roc-deflate at L9 compression

64.32 MB/s compressing nci

(median across 15 runs)

roc-deflate at L9 compression

48.05 MB/s compressing ooffice

(median across 15 runs)

roc-deflate at L9 compression

101.46 MB/s compressing osdb

(median across 15 runs)

roc-deflate at L9 compression

22.85 MB/s compressing reymont

(median across 15 runs)

roc-deflate at L9 compression

47.64 MB/s compressing samba

(median across 15 runs)

roc-deflate at L9 compression

50.68 MB/s compressing sao

(median across 15 runs)

roc-deflate at L9 compression

43.36 MB/s compressing webster

(median across 15 runs)

roc-deflate at L9 compression

80.68 MB/s compressing x-ray

(median across 15 runs)

roc-deflate at L9 compression

73.29 MB/s compressing xml

(median across 15 runs)

libdeflate at L10 compression

12.07 MB/s compressing dickens

(median across 15 runs)

libdeflate at L10 compression

14.87 MB/s compressing mozilla

(median across 15 runs)

libdeflate at L10 compression

16.07 MB/s compressing mr

(median across 15 runs)

libdeflate at L10 compression

7.51 MB/s compressing nci

(median across 15 runs)

libdeflate at L10 compression

18.09 MB/s compressing ooffice

(median across 15 runs)

libdeflate at L10 compression

16.97 MB/s compressing osdb

(median across 15 runs)

libdeflate at L10 compression

8.64 MB/s compressing reymont

(median across 15 runs)

libdeflate at L10 compression

14.74 MB/s compressing samba

(median across 15 runs)

libdeflate at L10 compression

24.08 MB/s compressing sao

(median across 15 runs)

libdeflate at L10 compression

10.10 MB/s compressing webster

(median across 15 runs)

libdeflate at L10 compression

34.15 MB/s compressing x-ray

(median across 15 runs)

libdeflate at L10 compression

11.46 MB/s compressing xml

(median across 15 runs)

roc-deflate at L10 compression

12.97 MB/s compressing dickens

(median across 15 runs)

roc-deflate at L10 compression

14.67 MB/s compressing mozilla

(median across 15 runs)

roc-deflate at L10 compression

15.47 MB/s compressing mr

(median across 15 runs)

roc-deflate at L10 compression

7.19 MB/s compressing nci

(median across 15 runs)

roc-deflate at L10 compression

18.02 MB/s compressing ooffice

(median across 15 runs)

roc-deflate at L10 compression

17.23 MB/s compressing osdb

(median across 15 runs)

roc-deflate at L10 compression

9.63 MB/s compressing reymont

(median across 15 runs)

roc-deflate at L10 compression

14.59 MB/s compressing samba

(median across 15 runs)

roc-deflate at L10 compression

22.93 MB/s compressing sao

(median across 15 runs)

roc-deflate at L10 compression

11.18 MB/s compressing webster

(median across 15 runs)

roc-deflate at L10 compression

32.15 MB/s compressing x-ray

(median across 15 runs)

roc-deflate at L10 compression

10.73 MB/s compressing xml

(median across 15 runs)

libdeflate at L11 compression

8.85 MB/s compressing dickens

(median across 15 runs)

libdeflate at L11 compression

10.27 MB/s compressing mozilla

(median across 15 runs)

libdeflate at L11 compression

8.76 MB/s compressing mr

(median across 15 runs)

libdeflate at L11 compression

4.82 MB/s compressing nci

(median across 15 runs)

libdeflate at L11 compression

13.56 MB/s compressing ooffice

(median across 15 runs)

libdeflate at L11 compression

12.91 MB/s compressing osdb

(median across 15 runs)

libdeflate at L11 compression

6.49 MB/s compressing reymont

(median across 15 runs)

libdeflate at L11 compression

8.46 MB/s compressing samba

(median across 15 runs)

libdeflate at L11 compression

19.43 MB/s compressing sao

(median across 15 runs)

libdeflate at L11 compression

6.77 MB/s compressing webster

(median across 15 runs)

libdeflate at L11 compression

26.05 MB/s compressing x-ray

(median across 15 runs)

libdeflate at L11 compression

6.60 MB/s compressing xml

(median across 15 runs)

roc-deflate at L11 compression

10.10 MB/s compressing dickens

(median across 15 runs)

roc-deflate at L11 compression

10.53 MB/s compressing mozilla

(median across 15 runs)

roc-deflate at L11 compression

8.19 MB/s compressing mr

(median across 15 runs)

roc-deflate at L11 compression

4.74 MB/s compressing nci

(median across 15 runs)

roc-deflate at L11 compression

14.03 MB/s compressing ooffice

(median across 15 runs)

roc-deflate at L11 compression

13.62 MB/s compressing osdb

(median across 15 runs)

roc-deflate at L11 compression

7.71 MB/s compressing reymont

(median across 15 runs)

roc-deflate at L11 compression

8.68 MB/s compressing samba

(median across 15 runs)

roc-deflate at L11 compression

18.87 MB/s compressing sao

(median across 15 runs)

roc-deflate at L11 compression

8.07 MB/s compressing webster

(median across 15 runs)

roc-deflate at L11 compression

24.93 MB/s compressing x-ray

(median across 15 runs)

roc-deflate at L11 compression

6.51 MB/s compressing xml

(median across 15 runs)

libdeflate at L12 compression

7.35 MB/s compressing dickens

(median across 15 runs)

libdeflate at L12 compression

7.97 MB/s compressing mozilla

(median across 15 runs)

libdeflate at L12 compression

4.26 MB/s compressing mr

(median across 15 runs)

libdeflate at L12 compression

3.51 MB/s compressing nci

(median across 15 runs)

libdeflate at L12 compression

11.45 MB/s compressing ooffice

(median across 15 runs)

libdeflate at L12 compression

11.40 MB/s compressing osdb

(median across 15 runs)

libdeflate at L12 compression

5.59 MB/s compressing reymont

(median across 15 runs)

libdeflate at L12 compression

5.92 MB/s compressing samba

(median across 15 runs)

libdeflate at L12 compression

18.10 MB/s compressing sao

(median across 15 runs)

libdeflate at L12 compression

5.82 MB/s compressing webster

(median across 15 runs)

libdeflate at L12 compression

23.50 MB/s compressing x-ray

(median across 15 runs)

libdeflate at L12 compression

4.19 MB/s compressing xml

(median across 15 runs)

roc-deflate at L12 compression

8.59 MB/s compressing dickens

(median across 15 runs)

roc-deflate at L12 compression

8.22 MB/s compressing mozilla

(median across 15 runs)

roc-deflate at L12 compression

3.83 MB/s compressing mr

(median across 15 runs)

roc-deflate at L12 compression

3.48 MB/s compressing nci

(median across 15 runs)

roc-deflate at L12 compression

11.99 MB/s compressing ooffice

(median across 15 runs)

roc-deflate at L12 compression

12.21 MB/s compressing osdb

(median across 15 runs)

roc-deflate at L12 compression

6.87 MB/s compressing reymont

(median across 15 runs)

roc-deflate at L12 compression

6.03 MB/s compressing samba

(median across 15 runs)

roc-deflate at L12 compression

17.74 MB/s compressing sao

(median across 15 runs)

roc-deflate at L12 compression

7.11 MB/s compressing webster

(median across 15 runs)

roc-deflate at L12 compression

22.60 MB/s compressing x-ray

(median across 15 runs)

roc-deflate at L12 compression

4.18 MB/s compressing xml

(median across 15 runs)

Compression Level

MB/s

700

600

500

400

300

200

100

0

file that ran fastest

file that ran slowest

L1

L2

L3

L4

L5

L6

L7

L8

L9

L10

L11

L12

* libdeflate
* roc-deflate

libdeflate at L1 compression

191.10 MB/s compressing dickens

(median across 7 runs)

libdeflate at L1 compression

235.50 MB/s compressing mozilla

(median across 7 runs)

libdeflate at L1 compression

261.70 MB/s compressing mr

(median across 7 runs)

libdeflate at L1 compression

387.30 MB/s compressing nci

(median across 7 runs)

libdeflate at L1 compression

167.90 MB/s compressing ooffice

(median across 7 runs)

libdeflate at L1 compression

254.70 MB/s compressing osdb

(median across 7 runs)

libdeflate at L1 compression

229.60 MB/s compressing reymont

(median across 7 runs)

libdeflate at L1 compression

291.00 MB/s compressing samba

(median across 7 runs)

libdeflate at L1 compression

157.40 MB/s compressing sao

(median across 7 runs)

libdeflate at L1 compression

207.00 MB/s compressing webster

(median across 7 runs)

libdeflate at L1 compression

142.20 MB/s compressing x-ray

(median across 7 runs)

libdeflate at L1 compression

411.30 MB/s compressing xml

(median across 7 runs)

roc-deflate at L1 compression

182.30 MB/s compressing dickens

(median across 7 runs)

roc-deflate at L1 compression

204.50 MB/s compressing mozilla

(median across 7 runs)

roc-deflate at L1 compression

228.90 MB/s compressing mr

(median across 7 runs)

roc-deflate at L1 compression

428.60 MB/s compressing nci

(median across 7 runs)

roc-deflate at L1 compression

144.60 MB/s compressing ooffice

(median across 7 runs)

roc-deflate at L1 compression

222.30 MB/s compressing osdb

(median across 7 runs)

roc-deflate at L1 compression

217.30 MB/s compressing reymont

(median across 7 runs)

roc-deflate at L1 compression

270.30 MB/s compressing samba

(median across 7 runs)

roc-deflate at L1 compression

138.50 MB/s compressing sao

(median across 7 runs)

roc-deflate at L1 compression

213.90 MB/s compressing webster

(median across 7 runs)

roc-deflate at L1 compression

130.80 MB/s compressing x-ray

(median across 7 runs)

roc-deflate at L1 compression

353.80 MB/s compressing xml

(median across 7 runs)

libdeflate at L2 compression

138.50 MB/s compressing dickens

(median across 7 runs)

libdeflate at L2 compression

162.80 MB/s compressing mozilla

(median across 7 runs)

libdeflate at L2 compression

153.40 MB/s compressing mr

(median across 7 runs)

libdeflate at L2 compression

286.50 MB/s compressing nci

(median across 7 runs)

libdeflate at L2 compression

120.40 MB/s compressing ooffice

(median across 7 runs)

libdeflate at L2 compression

175.30 MB/s compressing osdb

(median across 7 runs)

libdeflate at L2 compression

156.80 MB/s compressing reymont

(median across 7 runs)

libdeflate at L2 compression

210.50 MB/s compressing samba

(median across 7 runs)

libdeflate at L2 compression

104.20 MB/s compressing sao

(median across 7 runs)

libdeflate at L2 compression

163.50 MB/s compressing webster

(median across 7 runs)

libdeflate at L2 compression

111.60 MB/s compressing x-ray

(median across 7 runs)

libdeflate at L2 compression

258.40 MB/s compressing xml

(median across 7 runs)

roc-deflate at L2 compression

121.20 MB/s compressing dickens

(median across 7 runs)

roc-deflate at L2 compression

144.50 MB/s compressing mozilla

(median across 7 runs)

roc-deflate at L2 compression

145.30 MB/s compressing mr

(median across 7 runs)

roc-deflate at L2 compression

326.40 MB/s compressing nci

(median across 7 runs)

roc-deflate at L2 compression

105.10 MB/s compressing ooffice

(median across 7 runs)

roc-deflate at L2 compression

155.00 MB/s compressing osdb

(median across 7 runs)

roc-deflate at L2 compression

146.00 MB/s compressing reymont

(median across 7 runs)

roc-deflate at L2 compression

188.40 MB/s compressing samba

(median across 7 runs)

roc-deflate at L2 compression

94.10 MB/s compressing sao

(median across 7 runs)

roc-deflate at L2 compression

151.60 MB/s compressing webster

(median across 7 runs)

roc-deflate at L2 compression

95.50 MB/s compressing x-ray

(median across 7 runs)

roc-deflate at L2 compression

248.60 MB/s compressing xml

(median across 7 runs)

libdeflate at L3 compression

112.90 MB/s compressing dickens

(median across 7 runs)

libdeflate at L3 compression

152.80 MB/s compressing mozilla

(median across 7 runs)

libdeflate at L3 compression

132.10 MB/s compressing mr

(median across 7 runs)

libdeflate at L3 compression

304.30 MB/s compressing nci

(median across 7 runs)

libdeflate at L3 compression

113.00 MB/s compressing ooffice

(median across 7 runs)

libdeflate at L3 compression

164.00 MB/s compressing osdb

(median across 7 runs)

libdeflate at L3 compression

128.00 MB/s compressing reymont

(median across 7 runs)

libdeflate at L3 compression

191.40 MB/s compressing samba

(median across 7 runs)

libdeflate at L3 compression

94.50 MB/s compressing sao

(median across 7 runs)

libdeflate at L3 compression

143.70 MB/s compressing webster

(median across 7 runs)

libdeflate at L3 compression

112.20 MB/s compressing x-ray

(median across 7 runs)

libdeflate at L3 compression

209.90 MB/s compressing xml

(median across 7 runs)

roc-deflate at L3 compression

100.80 MB/s compressing dickens

(median across 7 runs)

roc-deflate at L3 compression

132.50 MB/s compressing mozilla

(median across 7 runs)

roc-deflate at L3 compression

125.30 MB/s compressing mr

(median across 7 runs)

roc-deflate at L3 compression

301.90 MB/s compressing nci

(median across 7 runs)

roc-deflate at L3 compression

97.90 MB/s compressing ooffice

(median across 7 runs)

roc-deflate at L3 compression

148.80 MB/s compressing osdb

(median across 7 runs)

roc-deflate at L3 compression

120.80 MB/s compressing reymont

(median across 7 runs)

roc-deflate at L3 compression

169.40 MB/s compressing samba

(median across 7 runs)

roc-deflate at L3 compression

84.80 MB/s compressing sao

(median across 7 runs)

roc-deflate at L3 compression

133.90 MB/s compressing webster

(median across 7 runs)

roc-deflate at L3 compression

95.10 MB/s compressing x-ray

(median across 7 runs)

roc-deflate at L3 compression

231.70 MB/s compressing xml

(median across 7 runs)

libdeflate at L4 compression

100.80 MB/s compressing dickens

(median across 7 runs)

libdeflate at L4 compression

144.50 MB/s compressing mozilla

(median across 7 runs)

libdeflate at L4 compression

123.40 MB/s compressing mr

(median across 7 runs)

libdeflate at L4 compression

254.00 MB/s compressing nci

(median across 7 runs)

libdeflate at L4 compression

109.70 MB/s compressing ooffice

(median across 7 runs)

libdeflate at L4 compression

151.90 MB/s compressing osdb

(median across 7 runs)

libdeflate at L4 compression

118.90 MB/s compressing reymont

(median across 7 runs)

libdeflate at L4 compression

178.70 MB/s compressing samba

(median across 7 runs)

libdeflate at L4 compression

89.10 MB/s compressing sao

(median across 7 runs)

libdeflate at L4 compression

129.70 MB/s compressing webster

(median across 7 runs)

libdeflate at L4 compression

111.30 MB/s compressing x-ray

(median across 7 runs)

libdeflate at L4 compression

201.50 MB/s compressing xml

(median across 7 runs)

roc-deflate at L4 compression

91.90 MB/s compressing dickens

(median across 7 runs)

roc-deflate at L4 compression

126.60 MB/s compressing mozilla

(median across 7 runs)

roc-deflate at L4 compression

117.60 MB/s compressing mr

(median across 7 runs)

roc-deflate at L4 compression

282.80 MB/s compressing nci

(median across 7 runs)

roc-deflate at L4 compression

95.50 MB/s compressing ooffice

(median across 7 runs)

roc-deflate at L4 compression

138.00 MB/s compressing osdb

(median across 7 runs)

roc-deflate at L4 compression

106.80 MB/s compressing reymont

(median across 7 runs)

roc-deflate at L4 compression

159.20 MB/s compressing samba

(median across 7 runs)

roc-deflate at L4 compression

81.50 MB/s compressing sao

(median across 7 runs)

roc-deflate at L4 compression

125.00 MB/s compressing webster

(median across 7 runs)

roc-deflate at L4 compression

95.60 MB/s compressing x-ray

(median across 7 runs)

roc-deflate at L4 compression

215.50 MB/s compressing xml

(median across 7 runs)

libdeflate at L5 compression

82.40 MB/s compressing dickens

(median across 7 runs)

libdeflate at L5 compression

120.00 MB/s compressing mozilla

(median across 7 runs)

libdeflate at L5 compression

103.10 MB/s compressing mr

(median across 7 runs)

libdeflate at L5 compression

250.40 MB/s compressing nci

(median across 7 runs)

libdeflate at L5 compression

89.30 MB/s compressing ooffice

(median across 7 runs)

libdeflate at L5 compression

128.80 MB/s compressing osdb

(median across 7 runs)

libdeflate at L5 compression

94.60 MB/s compressing reymont

(median across 7 runs)

libdeflate at L5 compression

152.10 MB/s compressing samba

(median across 7 runs)

libdeflate at L5 compression

74.80 MB/s compressing sao

(median across 7 runs)

libdeflate at L5 compression

112.20 MB/s compressing webster

(median across 7 runs)

libdeflate at L5 compression

93.70 MB/s compressing x-ray

(median across 7 runs)

libdeflate at L5 compression

198.40 MB/s compressing xml

(median across 7 runs)

roc-deflate at L5 compression

73.50 MB/s compressing dickens

(median across 7 runs)

roc-deflate at L5 compression

105.70 MB/s compressing mozilla

(median across 7 runs)

roc-deflate at L5 compression

96.60 MB/s compressing mr

(median across 7 runs)

roc-deflate at L5 compression

247.90 MB/s compressing nci

(median across 7 runs)

roc-deflate at L5 compression

77.50 MB/s compressing ooffice

(median across 7 runs)

roc-deflate at L5 compression

116.60 MB/s compressing osdb

(median across 7 runs)

roc-deflate at L5 compression

86.20 MB/s compressing reymont

(median across 7 runs)

roc-deflate at L5 compression

133.00 MB/s compressing samba

(median across 7 runs)

roc-deflate at L5 compression

68.10 MB/s compressing sao

(median across 7 runs)

roc-deflate at L5 compression

100.10 MB/s compressing webster

(median across 7 runs)

roc-deflate at L5 compression

82.10 MB/s compressing x-ray

(median across 7 runs)

roc-deflate at L5 compression

182.10 MB/s compressing xml

(median across 7 runs)

libdeflate at L6 compression

65.40 MB/s compressing dickens

(median across 7 runs)

libdeflate at L6 compression

102.90 MB/s compressing mozilla

(median across 7 runs)

libdeflate at L6 compression

81.60 MB/s compressing mr

(median across 7 runs)

libdeflate at L6 compression

203.10 MB/s compressing nci

(median across 7 runs)

libdeflate at L6 compression

78.50 MB/s compressing ooffice

(median across 7 runs)

libdeflate at L6 compression

118.80 MB/s compressing osdb

(median across 7 runs)

libdeflate at L6 compression

71.00 MB/s compressing reymont

(median across 7 runs)

libdeflate at L6 compression

120.10 MB/s compressing samba

(median across 7 runs)

libdeflate at L6 compression

64.40 MB/s compressing sao

(median across 7 runs)

libdeflate at L6 compression

91.80 MB/s compressing webster

(median across 7 runs)

libdeflate at L6 compression

94.80 MB/s compressing x-ray

(median across 7 runs)

libdeflate at L6 compression

168.30 MB/s compressing xml

(median across 7 runs)

roc-deflate at L6 compression

57.80 MB/s compressing dickens

(median across 7 runs)

roc-deflate at L6 compression

89.40 MB/s compressing mozilla

(median across 7 runs)

roc-deflate at L6 compression

74.10 MB/s compressing mr

(median across 7 runs)

roc-deflate at L6 compression

188.20 MB/s compressing nci

(median across 7 runs)

roc-deflate at L6 compression

70.60 MB/s compressing ooffice

(median across 7 runs)

roc-deflate at L6 compression

107.80 MB/s compressing osdb

(median across 7 runs)

roc-deflate at L6 compression

60.90 MB/s compressing reymont

(median across 7 runs)

roc-deflate at L6 compression

105.40 MB/s compressing samba

(median across 7 runs)

roc-deflate at L6 compression

59.20 MB/s compressing sao

(median across 7 runs)

roc-deflate at L6 compression

81.30 MB/s compressing webster

(median across 7 runs)

roc-deflate at L6 compression

83.20 MB/s compressing x-ray

(median across 7 runs)

roc-deflate at L6 compression

149.50 MB/s compressing xml

(median across 7 runs)

libdeflate at L7 compression

49.60 MB/s compressing dickens

(median across 7 runs)

libdeflate at L7 compression

76.10 MB/s compressing mozilla

(median across 7 runs)

libdeflate at L7 compression

56.30 MB/s compressing mr

(median across 7 runs)

libdeflate at L7 compression

150.20 MB/s compressing nci

(median across 7 runs)

libdeflate at L7 compression

69.10 MB/s compressing ooffice

(median across 7 runs)

libdeflate at L7 compression

113.80 MB/s compressing osdb

(median across 7 runs)

libdeflate at L7 compression

39.90 MB/s compressing reymont

(median across 7 runs)

libdeflate at L7 compression

85.90 MB/s compressing samba

(median across 7 runs)

libdeflate at L7 compression

53.10 MB/s compressing sao

(median across 7 runs)

libdeflate at L7 compression

66.10 MB/s compressing webster

(median across 7 runs)

libdeflate at L7 compression

94.20 MB/s compressing x-ray

(median across 7 runs)

libdeflate at L7 compression

119.90 MB/s compressing xml

(median across 7 runs)

roc-deflate at L7 compression

45.20 MB/s compressing dickens

(median across 7 runs)

roc-deflate at L7 compression

67.20 MB/s compressing mozilla

(median across 7 runs)

roc-deflate at L7 compression

52.40 MB/s compressing mr

(median across 7 runs)

roc-deflate at L7 compression

141.70 MB/s compressing nci

(median across 7 runs)

roc-deflate at L7 compression

61.10 MB/s compressing ooffice

(median across 7 runs)

roc-deflate at L7 compression

106.10 MB/s compressing osdb

(median across 7 runs)

roc-deflate at L7 compression

36.20 MB/s compressing reymont

(median across 7 runs)

roc-deflate at L7 compression

76.50 MB/s compressing samba

(median across 7 runs)

roc-deflate at L7 compression

52.80 MB/s compressing sao

(median across 7 runs)

roc-deflate at L7 compression

59.40 MB/s compressing webster

(median across 7 runs)

roc-deflate at L7 compression

81.60 MB/s compressing x-ray

(median across 7 runs)

roc-deflate at L7 compression

108.40 MB/s compressing xml

(median across 7 runs)

libdeflate at L8 compression

32.10 MB/s compressing dickens

(median across 7 runs)

libdeflate at L8 compression

41.40 MB/s compressing mozilla

(median across 7 runs)

libdeflate at L8 compression

35.80 MB/s compressing mr

(median across 7 runs)

libdeflate at L8 compression

80.70 MB/s compressing nci

(median across 7 runs)

libdeflate at L8 compression

50.40 MB/s compressing ooffice

(median across 7 runs)

libdeflate at L8 compression

97.80 MB/s compressing osdb

(median across 7 runs)

libdeflate at L8 compression

20.60 MB/s compressing reymont

(median across 7 runs)

libdeflate at L8 compression

53.40 MB/s compressing samba

(median across 7 runs)

libdeflate at L8 compression

46.60 MB/s compressing sao

(median across 7 runs)

libdeflate at L8 compression

40.00 MB/s compressing webster

(median across 7 runs)

libdeflate at L8 compression

78.30 MB/s compressing x-ray

(median across 7 runs)

libdeflate at L8 compression

72.60 MB/s compressing xml

(median across 7 runs)

roc-deflate at L8 compression

30.00 MB/s compressing dickens

(median across 7 runs)

roc-deflate at L8 compression

36.80 MB/s compressing mozilla

(median across 7 runs)

roc-deflate at L8 compression

33.90 MB/s compressing mr

(median across 7 runs)

roc-deflate at L8 compression

75.50 MB/s compressing nci

(median across 7 runs)

roc-deflate at L8 compression

45.60 MB/s compressing ooffice

(median across 7 runs)

roc-deflate at L8 compression

90.20 MB/s compressing osdb

(median across 7 runs)

roc-deflate at L8 compression

19.50 MB/s compressing reymont

(median across 7 runs)

roc-deflate at L8 compression

49.00 MB/s compressing samba

(median across 7 runs)

roc-deflate at L8 compression

44.50 MB/s compressing sao

(median across 7 runs)

roc-deflate at L8 compression

37.10 MB/s compressing webster

(median across 7 runs)

roc-deflate at L8 compression

72.10 MB/s compressing x-ray

(median across 7 runs)

roc-deflate at L8 compression

66.40 MB/s compressing xml

(median across 7 runs)

libdeflate at L9 compression

29.00 MB/s compressing dickens

(median across 7 runs)

libdeflate at L9 compression

29.10 MB/s compressing mozilla

(median across 7 runs)

libdeflate at L9 compression

32.50 MB/s compressing mr

(median across 7 runs)

libdeflate at L9 compression

58.50 MB/s compressing nci

(median across 7 runs)

libdeflate at L9 compression

45.00 MB/s compressing ooffice

(median across 7 runs)

libdeflate at L9 compression

95.30 MB/s compressing osdb

(median across 7 runs)

libdeflate at L9 compression

16.90 MB/s compressing reymont

(median across 7 runs)

libdeflate at L9 compression

41.60 MB/s compressing samba

(median across 7 runs)

libdeflate at L9 compression

45.60 MB/s compressing sao

(median across 7 runs)

libdeflate at L9 compression

33.90 MB/s compressing webster

(median across 7 runs)

libdeflate at L9 compression

78.60 MB/s compressing x-ray

(median across 7 runs)

libdeflate at L9 compression

57.90 MB/s compressing xml

(median across 7 runs)

roc-deflate at L9 compression

27.10 MB/s compressing dickens

(median across 7 runs)

roc-deflate at L9 compression

26.30 MB/s compressing mozilla

(median across 7 runs)

roc-deflate at L9 compression

30.60 MB/s compressing mr

(median across 7 runs)

roc-deflate at L9 compression

54.40 MB/s compressing nci

(median across 7 runs)

roc-deflate at L9 compression

41.20 MB/s compressing ooffice

(median across 7 runs)

roc-deflate at L9 compression

90.80 MB/s compressing osdb

(median across 7 runs)

roc-deflate at L9 compression

15.90 MB/s compressing reymont

(median across 7 runs)

roc-deflate at L9 compression

38.70 MB/s compressing samba

(median across 7 runs)

roc-deflate at L9 compression

43.30 MB/s compressing sao

(median across 7 runs)

roc-deflate at L9 compression

31.70 MB/s compressing webster

(median across 7 runs)

roc-deflate at L9 compression

72.70 MB/s compressing x-ray

(median across 7 runs)

roc-deflate at L9 compression

54.80 MB/s compressing xml

(median across 7 runs)

libdeflate at L10 compression

12.10 MB/s compressing dickens

(median across 7 runs)

libdeflate at L10 compression

14.80 MB/s compressing mozilla

(median across 7 runs)

libdeflate at L10 compression

16.20 MB/s compressing mr

(median across 7 runs)

libdeflate at L10 compression

7.30 MB/s compressing nci

(median across 7 runs)

libdeflate at L10 compression

18.20 MB/s compressing ooffice

(median across 7 runs)

libdeflate at L10 compression

16.10 MB/s compressing osdb

(median across 7 runs)

libdeflate at L10 compression

8.70 MB/s compressing reymont

(median across 7 runs)

libdeflate at L10 compression

14.40 MB/s compressing samba

(median across 7 runs)

libdeflate at L10 compression

23.30 MB/s compressing sao

(median across 7 runs)

libdeflate at L10 compression

10.00 MB/s compressing webster

(median across 7 runs)

libdeflate at L10 compression

34.70 MB/s compressing x-ray

(median across 7 runs)

libdeflate at L10 compression

10.80 MB/s compressing xml

(median across 7 runs)

roc-deflate at L10 compression

12.30 MB/s compressing dickens

(median across 7 runs)

roc-deflate at L10 compression

13.70 MB/s compressing mozilla

(median across 7 runs)

roc-deflate at L10 compression

14.70 MB/s compressing mr

(median across 7 runs)

roc-deflate at L10 compression

6.80 MB/s compressing nci

(median across 7 runs)

roc-deflate at L10 compression

16.80 MB/s compressing ooffice

(median across 7 runs)

roc-deflate at L10 compression

15.50 MB/s compressing osdb

(median across 7 runs)

roc-deflate at L10 compression

9.00 MB/s compressing reymont

(median across 7 runs)

roc-deflate at L10 compression

13.60 MB/s compressing samba

(median across 7 runs)

roc-deflate at L10 compression

20.60 MB/s compressing sao

(median across 7 runs)

roc-deflate at L10 compression

10.20 MB/s compressing webster

(median across 7 runs)

roc-deflate at L10 compression

29.40 MB/s compressing x-ray

(median across 7 runs)

roc-deflate at L10 compression

9.80 MB/s compressing xml

(median across 7 runs)

libdeflate at L11 compression

8.80 MB/s compressing dickens

(median across 7 runs)

libdeflate at L11 compression

10.30 MB/s compressing mozilla

(median across 7 runs)

libdeflate at L11 compression

9.30 MB/s compressing mr

(median across 7 runs)

libdeflate at L11 compression

4.70 MB/s compressing nci

(median across 7 runs)

libdeflate at L11 compression

13.70 MB/s compressing ooffice

(median across 7 runs)

libdeflate at L11 compression

12.30 MB/s compressing osdb

(median across 7 runs)

libdeflate at L11 compression

6.50 MB/s compressing reymont

(median across 7 runs)

libdeflate at L11 compression

8.40 MB/s compressing samba

(median across 7 runs)

libdeflate at L11 compression

18.90 MB/s compressing sao

(median across 7 runs)

libdeflate at L11 compression

6.70 MB/s compressing webster

(median across 7 runs)

libdeflate at L11 compression

26.80 MB/s compressing x-ray

(median across 7 runs)

libdeflate at L11 compression

6.20 MB/s compressing xml

(median across 7 runs)

roc-deflate at L11 compression

9.50 MB/s compressing dickens

(median across 7 runs)

roc-deflate at L11 compression

9.90 MB/s compressing mozilla

(median across 7 runs)

roc-deflate at L11 compression

8.30 MB/s compressing mr

(median across 7 runs)

roc-deflate at L11 compression

4.50 MB/s compressing nci

(median across 7 runs)

roc-deflate at L11 compression

13.00 MB/s compressing ooffice

(median across 7 runs)

roc-deflate at L11 compression

12.30 MB/s compressing osdb

(median across 7 runs)

roc-deflate at L11 compression

7.10 MB/s compressing reymont

(median across 7 runs)

roc-deflate at L11 compression

8.30 MB/s compressing samba

(median across 7 runs)

roc-deflate at L11 compression

17.00 MB/s compressing sao

(median across 7 runs)

roc-deflate at L11 compression

7.30 MB/s compressing webster

(median across 7 runs)

roc-deflate at L11 compression

23.00 MB/s compressing x-ray

(median across 7 runs)

roc-deflate at L11 compression

6.00 MB/s compressing xml

(median across 7 runs)

libdeflate at L12 compression

7.40 MB/s compressing dickens

(median across 7 runs)

libdeflate at L12 compression

8.00 MB/s compressing mozilla

(median across 7 runs)

libdeflate at L12 compression

4.70 MB/s compressing mr

(median across 7 runs)

libdeflate at L12 compression

3.40 MB/s compressing nci

(median across 7 runs)

libdeflate at L12 compression

11.50 MB/s compressing ooffice

(median across 7 runs)

libdeflate at L12 compression

10.90 MB/s compressing osdb

(median across 7 runs)

libdeflate at L12 compression

5.60 MB/s compressing reymont

(median across 7 runs)

libdeflate at L12 compression

5.90 MB/s compressing samba

(median across 7 runs)

libdeflate at L12 compression

17.70 MB/s compressing sao

(median across 7 runs)

libdeflate at L12 compression

5.80 MB/s compressing webster

(median across 7 runs)

libdeflate at L12 compression

24.60 MB/s compressing x-ray

(median across 7 runs)

libdeflate at L12 compression

4.00 MB/s compressing xml

(median across 7 runs)

roc-deflate at L12 compression

8.10 MB/s compressing dickens

(median across 7 runs)

roc-deflate at L12 compression

7.80 MB/s compressing mozilla

(median across 7 runs)

roc-deflate at L12 compression

4.10 MB/s compressing mr

(median across 7 runs)

roc-deflate at L12 compression

3.30 MB/s compressing nci

(median across 7 runs)

roc-deflate at L12 compression

11.20 MB/s compressing ooffice

(median across 7 runs)

roc-deflate at L12 compression

11.10 MB/s compressing osdb

(median across 7 runs)

roc-deflate at L12 compression

6.30 MB/s compressing reymont

(median across 7 runs)

roc-deflate at L12 compression

5.80 MB/s compressing samba

(median across 7 runs)

roc-deflate at L12 compression

15.80 MB/s compressing sao

(median across 7 runs)

roc-deflate at L12 compression

6.40 MB/s compressing webster

(median across 7 runs)

roc-deflate at L12 compression

21.00 MB/s compressing x-ray

(median across 7 runs)

roc-deflate at L12 compression

3.90 MB/s compressing xml

(median across 7 runs)

Compression Level

### roc-redis

Jared Ramirezincluded benchmarksin the README of his roc-redis package. I plotted them here with Rust'sredis-rsas the dashed red baseline, and the other libraries' numbers converted to percentages of redis-rs. (Higher is better.)

#### Redis client throughput

* roc-redis
* go-redis
* redis-py
* redis-rs

Throughput vs. redis-rs

0%

10%

20%

30%

40%

50%

60%

70%

80%

90%

100%

ping_sequential

set_get_sequential

incr_sequential

ping_pipeline

mset_mget_sequential

hash_roundtrip_sequential

set_get_pipeline

Throughput as a percentage of redis-rs

Experiment

roc-redis

redis-rs

go-redis

redis-py

ping_sequential

91.8%

100.0%

76.0%

29.7%

set_get_sequential

93.5%

100.0%

79.2%

29.8%

incr_sequential

92.6%

100.0%

78.7%

32.1%

ping_pipeline

96.3%

100.0%

91.8%

10.0%

mset_mget_sequential

92.7%

100.0%

81.4%

29.8%

hash_roundtrip_sequential

94.4%

100.0%

80.5%

29.7%

set_get_pipeline

91.2%

100.0%

95.8%

11.3%

roc-redis on ping_sequential

91.8% of redis-rs throughput

go-redis on ping_sequential

76.0% of redis-rs throughput

redis-py on ping_sequential

29.7% of redis-rs throughput

roc-redis on set_get_sequential

93.5% of redis-rs throughput

go-redis on set_get_sequential

79.2% of redis-rs throughput

redis-py on set_get_sequential

29.8% of redis-rs throughput

roc-redis on incr_sequential

92.6% of redis-rs throughput

go-redis on incr_sequential

78.7% of redis-rs throughput

redis-py on incr_sequential

32.1% of redis-rs throughput

roc-redis on ping_pipeline

96.3% of redis-rs throughput

go-redis on ping_pipeline

91.8% of redis-rs throughput

redis-py on ping_pipeline

10.0% of redis-rs throughput

roc-redis on mset_mget_sequential

92.7% of redis-rs throughput

go-redis on mset_mget_sequential

81.4% of redis-rs throughput

redis-py on mset_mget_sequential

29.8% of redis-rs throughput

roc-redis on hash_roundtrip_sequential

94.4% of redis-rs throughput

go-redis on hash_roundtrip_sequential

80.5% of redis-rs throughput

redis-py on hash_roundtrip_sequential

29.7% of redis-rs throughput

roc-redis on set_get_pipeline

91.2% of redis-rs throughput

go-redis on set_get_pipeline

95.8% of redis-rs throughput

redis-py on set_get_pipeline

11.3% of redis-rs throughput

### roc-regex

Karl'sroc-regextechnically benchmarks faster than the popularregexRust crate, but it's not an apples-to-apples comparison. Karl used a matching algorithm based onRE#, which differs from howregexis implemented in ways that favor the RE# algorithm on these particular inputs. Still, both packages get identical answers across all inputs inthis benchmark. (Lower is better.)

#### Regular expression matching

* roc-regex
* regexcrate

Matching time vs. 
regex
 crate
0%
20%
40%
60%
80%
100%
120%
96%
Holmes
98%
Moriarty
97%
8-name alternation
47%
[A-Za-z]+
55%
[0-9]{2,4}
93%
\bthe\b
71%
\w+\s+\w+
91%
(\w+)@(\w+)
61%
\p{L}+
37%
.*Holmes
roc-regex matching Holmes

26.54 μs (96% of regex)

(minimum across five runs)

roc-regex matching Moriarty

9.69 μs (98% of regex)

(minimum across five runs)

roc-regex matching 8-name alternation

411.99 μs (97% of regex)

(minimum across five runs)

roc-regex matching [A-Za-z]+

1,041.30 μs (47% of regex)

(minimum across five runs)

roc-regex matching [0-9]{2,4}

58.83 μs (55% of regex)

(minimum across five runs)

roc-regex matching \bthe\b

175.63 μs (93% of regex)

(minimum across five runs)

roc-regex matching \w+\s+\w+

1,093.57 μs (71% of regex)

(minimum across five runs)

roc-regex matching (\w+)@(\w+)

62.63 μs (91% of regex)

(minimum across five runs)

roc-regex matching \p{L}+

1,260.14 μs (61% of regex)

(minimum across five runs)

roc-regex matching .*Holmes

238.12 μs (37% of regex)

(minimum across five runs)

### roux webserver

Zak Kohlerbuiltrouxon top of his Zig webserver,fourneau. He benchmarked it against Rust's popularaxumcrateas well as a vanilla Go webserver. This chart uses hisNovember 28 benchmarks, and hisDrag Race Pageupdates nightly with fresh measurements using the latest roux and fourneau. (Higher is better.)

#### HTTP server throughput

* roux
* fourneau-zig
* go
* axum

Throughput vs. 
axum

0%
25%
50%
75%
100%
125%
150%
175%
Echo 4 KiB
Connection churn
SSE (
Datastar
)
Plaintext
Plaintext (h2c)
Templates

axum · Echo 4 KiB

77,950 req/s (100%)

(best of three runs)

fourneau-zig · Echo 4 KiB

74,510 req/s (96% of axum)

(best of three runs)

go · Echo 4 KiB

45,396 req/s (58% of axum)

(best of three runs)

roux · Echo 4 KiB

77,576 req/s (100% of axum)

(best of three runs)

axum · Connection churn

14,730 req/s (100%)

(best of three runs)

fourneau-zig · Connection churn

14,550 req/s (99% of axum)

(best of three runs)

go · Connection churn

7,458 req/s (51% of axum)

(best of three runs)

roux · Connection churn

14,621 req/s (99% of axum)

(best of three runs)

axum · SSE (Datastar)

99,010 req/s (100%)

(best of three runs)

fourneau-zig · SSE (Datastar)

136,931 req/s (138% of axum)

(best of three runs)

go · SSE (Datastar)

19,736 req/s (20% of axum)

(best of three runs)

roux · SSE (Datastar)

139,933 req/s (141% of axum)

(best of three runs)

axum · Plaintext

236,522 req/s (100%)

(best of three runs)

fourneau-zig · Plaintext

354,305 req/s (150% of axum)

(best of three runs)

go · Plaintext

69,886 req/s (30% of axum)

(best of three runs)

roux · Plaintext

361,682 req/s (153% of axum)

(best of three runs)

axum · Plaintext (h2c)

244,087 req/s (100%)

(best of three runs)

fourneau-zig · Plaintext (h2c)

383,439 req/s (157% of axum)

(best of three runs)

go · Plaintext (h2c)

74,426 req/s (30% of axum)

(best of three runs)

roux · Plaintext (h2c)

391,028 req/s (160% of axum)

(best of three runs)

axum · Templates

38,710 req/s (100%)

(best of three runs)

fourneau-zig · Templates

63,443 req/s (164% of axum)

(best of three runs)

go · Templates

1,875 req/s (5% of axum)

(best of three runs)

roux · Templates

49,569 req/s (128% of axum)

(best of three runs)

## Fast Feedback Loops

Roc is designed not only to run fast, but also to provide fast feedback loops.

Instead of sharing laboratory benchmarks on build times, I decided toask the communitywhat projects of theirs I could share in this post. Some posted their own build times, and others I measured on my own machine. (A few of the projects were commercial and proprietary, so I don't have access to the code.)

Terminology note:a "cold" build has no on-disk cache yet, a "warm" build has been built once before (and so benefits from the cache), "root changed" means a rebuild after only the root module changed (meaning every other module can be loaded from cache; this is almost the best-case scenario for caching), and "import changed" means a rebuild after a heavily-imported module changed, which would invalidate a bunch of cached modules and bring the overall build time closer to the cold build time.

roc checkdoes type-checking andcompile-time evaluationand reports errors,roc build --opt=devdoes everythingroc checkdoes, and then also outputs a binary (a development build without optimizations, because of--opt=dev), androc testruns tests as well.

Here are the results:

### roc checkon real-world code bases

* Cold
* Warm
* Root changed
* Import changed
roc check
 wall time
0
200 ms
400 ms
600 ms
800 ms
1 s
0
10k
20k
30k
40k
50k
60k
70k

Lines of code including dependencies

lukewilliamboswell/roc-graph-layout · cold

874 ms · 66,168 lines

(median across five runs)

roxum/ddd · cold

560 ms · 11,896 lines

(median across three runs)

roxum/middleware · cold

530 ms · 10,501 lines

(median across three runs)

grayrest/roc-regex · cold

509 ms · 17,408 lines

(median across five runs)

lukewilliamboswell/roc-font · cold

489 ms · 29,118 lines

(median across five runs)

roxum/hello · cold

470 ms · 10,159 lines

(median across three runs)

lukewilliamboswell/weaver · cold

399 ms · 15,470 lines

(median across five runs)

lukewilliamboswell/roc-ray · cold

398 ms · 18,856 lines

(median across five runs)

showell/roc-apps · cold

344 ms · 4,371 lines

(median across five runs)

showell/roc-markdown · cold

329 ms · 6,241 lines

(median across five runs)

lukewilliamboswell/plume · cold

319 ms · 12,951 lines

(median across five runs)

lukewilliamboswell/roc-automation · cold

294 ms · 9,239 lines

(median across five runs)

lukewilliamboswell/roc-time · cold

249 ms · 13,822 lines

(median across five runs)

grayrest/roc-regex · import changed

218 ms · 17,408 lines

(median across five runs)

grayrest/roc-regex · root changed

201 ms · 17,408 lines

(median across five runs)

lukewilliamboswell/roc-font · import changed

185 ms · 29,118 lines

(median across five runs)

lukewilliamboswell/roc-time · import changed

88.1 ms · 13,822 lines

(median across five runs)

showell/roc-markdown · import changed

83.7 ms · 6,241 lines

(median across five runs)

showell/roc-apps · import changed

81.6 ms · 4,371 lines

(median across five runs)

lukewilliamboswell/roc-graph-layout · import changed

79.3 ms · 66,168 lines

(median across five runs)

lukewilliamboswell/roc-graph-layout · root changed

62.3 ms · 66,168 lines

(median across five runs)

lukewilliamboswell/plume · import changed

61 ms · 12,951 lines

(median across five runs)

lukewilliamboswell/weaver · import changed

59.7 ms · 15,470 lines

(median across five runs)

showell/roc-apps · root changed

52.5 ms · 4,371 lines

(median across five runs)

lukewilliamboswell/roc-font · root changed

48.5 ms · 29,118 lines

(median across five runs)

rocco/widgets · cold

46 ms · 3,740 lines

(median across three runs)

rocco/pong · cold

41 ms · 3,583 lines

(median across three runs)

lukewilliamboswell/weaver · root changed

30.6 ms · 15,470 lines

(median across five runs)

rocco/primitives · cold

30 ms · 2,134 lines

(median across three runs)

lukewilliamboswell/roc-ray · root changed

28.6 ms · 18,856 lines

(median across five runs)

lukewilliamboswell/roc-automation · root changed

26.9 ms · 9,239 lines

(median across five runs)

lukewilliamboswell/roc-time · root changed

23.8 ms · 13,822 lines

(median across five runs)

lukewilliamboswell/roc-graph-layout · warm

20.8 ms · 66,168 lines

(median across five runs)

lukewilliamboswell/plume · root changed

18.9 ms · 12,951 lines

(median across five runs)

lukewilliamboswell/roc-font · warm

12.2 ms · 29,118 lines

(median across five runs)

ageron/roclet · cold

10.8 ms · 29 lines

(median across five runs)

lukewilliamboswell/plume · warm

10.2 ms · 12,951 lines

(median across five runs)

lukewilliamboswell/weaver · warm

9.9 ms · 15,470 lines

(median across five runs)

lukewilliamboswell/roc-ray · warm

9.9 ms · 18,856 lines

(median across five runs)

ageron/roclet · root changed

9.7 ms · 29 lines

(median across five runs)

lukewilliamboswell/roc-time · warm

9.7 ms · 13,822 lines

(median across five runs)

grayrest/roc-regex · warm

9.5 ms · 17,408 lines

(median across five runs)

showell/roc-markdown · root changed

8.6 ms · 6,241 lines

(median across five runs)

lukewilliamboswell/roc-automation · warm

8.3 ms · 9,239 lines

(median across five runs)

lukewilliamboswell/roc-platform-template-zig · cold

7.6 ms · 106 lines

(median across five runs)

showell/roc-markdown · warm

6.5 ms · 6,241 lines

(median across five runs)

showell/roc-apps · warm

6.3 ms · 4,371 lines

(median across five runs)

lukewilliamboswell/roc-platform-template-zig · root changed

5.7 ms · 106 lines

(median across five runs)

ageron/roclet · warm

4.4 ms · 29 lines

(median across five runs)

lukewilliamboswell/roc-platform-template-zig · warm

4.4 ms · 106 lines

(median across five runs)

### roc build --opt=devon real-world code bases

* Cold
* Warm
* Root changed
* Import changed
roc build --opt=dev
 wall time
0
200 ms
400 ms
600 ms
800 ms
1 s
0
10k
20k
30k
40k
50k
60k
70k

Lines of code including dependencies

lukewilliamboswell/roc-graph-layout · cold

985 ms · 66,168 lines

(median across five runs)

roxum/ddd · cold

640 ms · 11,896 lines

(median across three runs)

roxum/middleware · cold

590 ms · 10,501 lines

(median across three runs)

lukewilliamboswell/roc-font · cold

559 ms · 29,118 lines

(median across five runs)

roxum/hello · cold

530 ms · 10,159 lines

(median across three runs)

grayrest/roc-regex · cold

527 ms · 17,408 lines

(median across five runs)

lukewilliamboswell/weaver · cold

441 ms · 15,470 lines

(median across five runs)

lukewilliamboswell/roc-automation · cold

334 ms · 9,239 lines

(median across five runs)

lukewilliamboswell/plume · cold

332 ms · 12,951 lines

(median across five runs)

lukewilliamboswell/roc-time · cold

271 ms · 13,822 lines

(median across five runs)

grayrest/roc-regex · import changed

226 ms · 17,408 lines

(median across five runs)

grayrest/roc-regex · root changed

207 ms · 17,408 lines

(median across five runs)

lukewilliamboswell/roc-font · import changed

204 ms · 29,118 lines

(median across five runs)

lukewilliamboswell/roc-graph-layout · import changed

115 ms · 66,168 lines

(median across five runs)

lukewilliamboswell/roc-graph-layout · root changed

98.6 ms · 66,168 lines

(median across five runs)

lukewilliamboswell/roc-time · import changed

94.8 ms · 13,822 lines

(median across five runs)

lukewilliamboswell/roc-automation · root changed

86.2 ms · 9,239 lines

(median across five runs)

rocco/widgets · cold

86 ms · 3,740 lines

(median across three runs)

lukewilliamboswell/weaver · import changed

84.6 ms · 15,470 lines

(median across five runs)

lukewilliamboswell/roc-font · root changed

81.4 ms · 29,118 lines

(median across five runs)

lukewilliamboswell/roc-graph-layout · warm

80.1 ms · 66,168 lines

(median across five runs)

rocco/pong · cold

73 ms · 3,583 lines

(median across three runs)

lukewilliamboswell/weaver · root changed

63.4 ms · 15,470 lines

(median across five runs)

lukewilliamboswell/plume · import changed

58.1 ms · 12,951 lines

(median across five runs)

rocco/primitives · cold

56 ms · 2,134 lines

(median across three runs)

lukewilliamboswell/roc-font · warm

55.7 ms · 29,118 lines

(median across five runs)

lukewilliamboswell/plume · root changed

38.3 ms · 12,951 lines

(median across five runs)

lukewilliamboswell/roc-time · root changed

26.9 ms · 13,822 lines

(median across five runs)

lukewilliamboswell/weaver · warm

21.5 ms · 15,470 lines

(median across five runs)

lukewilliamboswell/roc-time · warm

18 ms · 13,822 lines

(median across five runs)

grayrest/roc-regex · warm

17.8 ms · 17,408 lines

(median across five runs)

lukewilliamboswell/plume · warm

16.9 ms · 12,951 lines

(median across five runs)

lukewilliamboswell/roc-automation · warm

16.3 ms · 9,239 lines

(median across five runs)

ageron/roclet · cold

14.2 ms · 29 lines

(median across five runs)

ageron/roclet · root changed

13.4 ms · 29 lines

(median across five runs)

ageron/roclet · warm

8.5 ms · 29 lines

(median across five runs)

### roc teston real-world code bases

* Cold
* Warm
* Root changed
* Import changed
roc test
 wall time
0
500 ms
1 s
1.5 s
2 s
2.5 s
0
10k
20k
30k
40k
50k
60k

Lines of code including dependencies

lukewilliamboswell/roc-blueprint · cold

2.242 s · 14,460 lines

(median across five runs)

lukewilliamboswell/roc-graph-layout · cold

1.8 s · 57,088 lines

(median across five runs)

lukewilliamboswell/roc-blueprint · import changed

1.744 s · 14,460 lines

(median across five runs)

grayrest/roc-markdown · cold

1.621 s · 8,649 lines

(median across five runs)

lukewilliamboswell/roc-font · cold

1.621 s · 19,995 lines

(median across five runs)

grayrest/roc-markdown · import changed

1.608 s · 8,649 lines

(median across five runs)

grayrest/roc-markdown · root changed

1.567 s · 8,649 lines

(median across five runs)

lukewilliamboswell/roc-graph-layout · import changed

700 ms · 57,088 lines

(median across five runs)

roxum/ddd · cold

700 ms · 11,896 lines

(median across three runs)

roxum/middleware · cold

650 ms · 10,501 lines

(median across three runs)

roxum/hello · cold

620 ms · 10,159 lines

(median across three runs)

lukewilliamboswell/roc-time · cold

580 ms · 19,374 lines

(median across five runs)

lukewilliamboswell/weaver · cold

457 ms · 7,190 lines

(median across five runs)

lukewilliamboswell/roc-ray · cold

432 ms · 18,856 lines

(median across five runs)

showell/roc-markdown · cold

366 ms · 6,241 lines

(median across five runs)

grayrest/roc-regex · cold

261 ms · 9,076 lines

(median across five runs)

lukewilliamboswell/roc-font · import changed

198 ms · 19,995 lines

(median across five runs)

grayrest/roc-regex · import changed

147 ms · 9,076 lines

(median across five runs)

lukewilliamboswell/plume · cold

132 ms · 3,838 lines

(median across five runs)

showell/roc-apps · cold

115 ms · 2,869 lines

(median across five runs)

lukewilliamboswell/roc-time · import changed

110 ms · 19,374 lines

(median across five runs)

showell/roc-markdown · import changed

83.7 ms · 6,241 lines

(median across five runs)

lukewilliamboswell/weaver · import changed

65.6 ms · 7,190 lines

(median across five runs)

rocco/widgets · cold

65 ms · 3,740 lines

(median across three runs)

lukewilliamboswell/plume · import changed

56 ms · 3,838 lines

(median across five runs)

rocco/pong · cold

56 ms · 3,583 lines

(median across three runs)

showell/roc-apps · import changed

51.7 ms · 2,869 lines

(median across five runs)

rocco/primitives · cold

42 ms · 2,134 lines

(median across three runs)

lukewilliamboswell/roc-ray · root changed

41.2 ms · 18,856 lines

(median across five runs)

lyceum-quest/study · cold

27.6 ms · 348 lines

(median across five runs)

showell/roc-apps · root changed

26 ms · 2,869 lines

(median across five runs)

lukewilliamboswell/roc-graph-layout · root changed

22.6 ms · 57,088 lines

(median across five runs)

lukewilliamboswell/roc-graph-layout · warm

19.3 ms · 57,088 lines

(median across five runs)

lukewilliamboswell/roc-platform-template-zig · cold

14.9 ms · 139 lines

(median across five runs)

ageron/roclet-display · import changed

14.4 ms · 101 lines

(median across five runs)

ageron/roclet-display · cold

14.3 ms · 101 lines

(median across five runs)

lukewilliamboswell/roc-time · root changed

13.7 ms · 19,374 lines

(median across five runs)

lukewilliamboswell/roc-time · warm

13 ms · 19,374 lines

(median across five runs)

lukewilliamboswell/roc-font · root changed

12.9 ms · 19,995 lines

(median across five runs)

lukewilliamboswell/roc-platform-template-zig · root changed

12.2 ms · 139 lines

(median across five runs)

lukewilliamboswell/roc-font · warm

11.1 ms · 19,995 lines

(median across five runs)

lukewilliamboswell/roc-ray · warm

10.9 ms · 18,856 lines

(median across five runs)

ageron/roclet · root changed

10 ms · 29 lines

(median across five runs)

ageron/roclet · cold

9.3 ms · 29 lines

(median across five runs)

lukewilliamboswell/roc-blueprint · root changed

9.1 ms · 14,460 lines

(median across five runs)

showell/roc-markdown · root changed

8 ms · 6,241 lines

(median across five runs)

lukewilliamboswell/roc-blueprint · warm

7.8 ms · 14,460 lines

(median across five runs)

showell/roc-markdown · warm

7 ms · 6,241 lines

(median across five runs)

lukewilliamboswell/weaver · root changed

7 ms · 7,190 lines

(median across five runs)

grayrest/roc-regex · root changed

6.9 ms · 9,076 lines

(median across five runs)

lukewilliamboswell/plume · root changed

6.8 ms · 3,838 lines

(median across five runs)

showell/roc-apps · warm

6.5 ms · 2,869 lines

(median across five runs)

lukewilliamboswell/weaver · warm

6.2 ms · 7,190 lines

(median across five runs)

grayrest/roc-regex · warm

6.2 ms · 9,076 lines

(median across five runs)

grayrest/roc-markdown · warm

6 ms · 8,649 lines

(median across five runs)

lukewilliamboswell/plume · warm

5.7 ms · 3,838 lines

(median across five runs)

ageron/roclet-display · root changed

4.8 ms · 101 lines

(median across five runs)

lyceum-quest/study · root changed

4.8 ms · 348 lines

(median across five runs)

lukewilliamboswell/roc-platform-template-zig · warm

4.4 ms · 139 lines

(median across five runs)

ageron/roclet-display · warm

4.1 ms · 101 lines

(median across five runs)

ageron/roclet · warm

3.9 ms · 29 lines

(median across five runs)

lyceum-quest/study · warm

3.9 ms · 348 lines

(median across five runs)

I left one outlier out of these charts because it made the y-axes hard to read:Rocco's village example. Its cold-run median build times on an M5 MacBook Pro were 1s forroc check, 3.5s forroc build --opt=dev, and 7.5s forroc test. The example wasn't significantly bigger than the other code bases, but it contained a huge literal which revealed a pathological edge case in the compiler. A fix for that edge case should be in the next release after 0.1.0.

## Friendly Compiler, Friendly Community

Roc is designed to have user-friendly syntax, APIs, and compiler error messages.

### Syntax Example

Here's what Roc code looks like, adapted from asparkline rendering exampleinKite, a Roc GUI platform whose author runs it on an e-ink tablet. (You can read more about Kitein its community showcase entrybelow.)

spark_cell
 
=
 
|
ctx
|
 
{

	
prices
 
=
 
ctx
.
row
.
timeline

	
	
up
 
=
 
match
 
(
prices
.
first
(
)
,
 
prices
.
last
(
)
)
 
{

		
(
Ok
(
first
)
,
 
Ok
(
last
)
)
 
=>
 
first
 
<
 
last

		
(
_
,
 _
)
 
=>
 
True

	
}

	
	
color
 
=
 
if
 
up
 
{
 
Colors
.
good
 
}
 
else
 
{
 
Colors
.
bad
 
}

	
	
Sparkline
.
bars
(
prices
,
 
100.0
,
 
28.0
,
 
color
)

		
|>
 
View
.
style
(
St
.
width
(
Grow
)
.
height
(
Fixed
(
28
)
)
)

}

### Error Messages

Here's the error message you get if you changeTrueto1in this example:

✗ type mismatch
main.roc
:11:13

This number is being used where a non-number type is needed.

(_, _) => 1
 
^

Other code expects this to have the type:

 Bool

Roc is directly descended fromElm, whose compiler is legendary forits friendly error messages, and Roc's goal is to follow in its footsteps.

### Purity Inference

A concise example of Roc's user-friendliness is this snippet:

if
 
File
.
exists!
(
path
)

Just by looking at this code, I can tell you thatFile.exists!is not a pure function; it performs side effects. That's because Roc's type system gives different types topure functionsandeffectful functions, and the compiler enforces the naming convention that effectful functions' names must end in!.

I can also tell that this conditional is inside an effectful function. That's because effectful functions may only be called from other effectful functions (pure functions can be called anywhere), which the compiler infers and enforces. This simple system reliably tells you which parts of your code base are pure (usually most, in real-world Roc code bases), and exactly where the effects are, while keeping function calls as straightforward as they are in mainstream languages.

### Compile-Time Evaluation

Pure functions are also evaluated at compile time when possible (that is, when they depend on no runtime inputs), and this happens before exhaustiveness checking. That means thisroc-regexsnippet will executeRegex.compilewhen you are compiling your Roc program:

Ok
(
my_regex
)
 
=
 
Regex
.
compile
(
"
.*Holmes.*&.*Watson.*
"
)

If your regex string contains a syntax error,Regex.compilewill return anErrduring compile-time evaluation, making theOkpattern-match fail before your program even runs. Evenroc checkwill report an error for this! These functions are safe to evaluate at compile time because the compiler knows they're pure.

### Friendly People

The Roc community is also full of friendly people who hang out inRoc Zulip. Comesay hi in the #introductions channel!

## Community Showcase

When I asked for community projects to share in the 0.1.0 announcement post,I got way too many responses to put here, so I left some out and limited these to one project per author. Below each featured project, you can find links to other projects that community member has made.

Roc is designed to be useful in a variety of use cases, and these projects demonstrate a wide range of them:a full-stack Web framework,native macOS and Windows app frameworks based on reactive signals,a 3D game engine,a reactive notebook,a neural-network library,a native GUI platform running apps on an e-ink tablet,a chat client,a Game Boy Advance emulator,commercial screenwriting software,an immediate-mode UI library,a Web framework for hypermedia apps,a bindings generator for Godot and related game engines,a CLI for reproducible development environments and machines,a Redis client,an HTTP API and backend server platform, anda serialization format.

An open-source framework for building full-stack web applications in Roc, with an Elm-style architecture and a WebAssembly frontend. Niclas has beenusing Joy in paid production work for 2 years.

Niclas has also publishednumerous other open-source Roc packages, most of which he uses in production.

Platforms for building native macOS and Windows applications in Roc, using pure functions for rendering and reactive signals for state updates without side effects.

Luke uses Roc for internal tooling at work, and has open-sourcedmany different packages and platforms.

An experimental 3D game engine for native desktop or WebAssembly games, with game logic written in Roc and engine internals written inOdin. It hasa stylish interactive tourthat you can try in your browser.

Download the Rocco demo video.

Reactive Roc notebooks that run in a browser (including offline!) with support for exporting notebooks and running the server locally.

Download the Roclet introduction.

Aurélien's introduction to Roclet. 
Shared on Zulip
.

Aurélien has also written lots ofRoc's official documentationandtutorial, and also created theRoc Exercism Track. He's alsopublished a variety of other Roc packages.

A small neural network package for exploring machine learning, inspired bymicrogradandtinygrad. You cantry it in your browserviaRoclet.

A neuron's computation graph after backpropagation in 
Rocrograd on Roclet
.

A native GUI platform usingThe Elm Architecture,Tailwind-inspired styles, animation, and rich text. Karl runs it on an e-ink tablet:

Karl has open-sourcedother Roc packagesas well.

A privately-deployed chat application featuring topics, direct messages, and Markdown for styling. roc-chat uses Roc for its application logic and a customplatformunder the hood written inZig.

Steve has also builtgames, learning materials, and packagesin Roc.

A work-in-progress Game Boy Advance emulator written in Roc. It uses Luke Boswell'sroc-rayfor graphics, and has not implemented sound yet.

Commercial screenwriting software that uses Roc for screenplay layout, pagination, and other application logic, with a custom Rustplatformunder the hood for managing I/O and collaborative document state.

An immediate-mode GUI library for Roc native applications and games, with aClay-inspired layout system, a Model-View-Update architecture, androc-rayrendering. You can see itsinteractive tutorialin action here:

Download the Terrocotta demo.

A web platform with typed HTML templates,SQLitequeries that are verified at compile time,server-sent events, and live reload.Its tutorialis a Roux app, and there arenightly benchmarksvs. Go, axum, and others.

Generates Roc bindings forGodot,Redot, and other game engines usingGDExtension, so you can write game logic in Roc for any of these engines.

Scott has also builtother platforms and developer toolsin Roc.

Asthe READMEexplains: "Kai wraps Nix in a friendly frontend"—with an optionalguix pluginas well.

Brandon has also builtAncient Greek learning toolsin Roc.

A binary-safe Redis client that can be used from different Roc platforms. Jared isn't aware of anyone using it in the wild yet.

#### Redis client throughput (higher is better)

* roc-redis
* go-redis
* redis-py
* redis-rs

Throughput vs. redis-rs

0%

10%

20%

30%

40%

50%

60%

70%

80%

90%

100%

ping_sequential

set_get_sequential

incr_sequential

ping_pipeline

mset_mget_sequential

hash_roundtrip_sequential

set_get_pipeline

Throughput as a percentage of redis-rs

Experiment

roc-redis

redis-rs

go-redis

redis-py

ping_sequential

91.8%

100.0%

76.0%

29.7%

set_get_sequential

93.5%

100.0%

79.2%

29.8%

incr_sequential

92.6%

100.0%

78.7%

32.1%

ping_pipeline

96.3%

100.0%

91.8%

10.0%

mset_mget_sequential

92.7%

100.0%

81.4%

29.8%

hash_roundtrip_sequential

94.4%

100.0%

80.5%

29.7%

set_get_pipeline

91.2%

100.0%

95.8%

11.3%

roc-redis on ping_sequential

91.8% of redis-rs throughput

go-redis on ping_sequential

76.0% of redis-rs throughput

redis-py on ping_sequential

29.7% of redis-rs throughput

roc-redis on set_get_sequential

93.5% of redis-rs throughput

go-redis on set_get_sequential

79.2% of redis-rs throughput

redis-py on set_get_sequential

29.8% of redis-rs throughput

roc-redis on incr_sequential

92.6% of redis-rs throughput

go-redis on incr_sequential

78.7% of redis-rs throughput

redis-py on incr_sequential

32.1% of redis-rs throughput

roc-redis on ping_pipeline

96.3% of redis-rs throughput

go-redis on ping_pipeline

91.8% of redis-rs throughput

redis-py on ping_pipeline

10.0% of redis-rs throughput

roc-redis on mset_mget_sequential

92.7% of redis-rs throughput

go-redis on mset_mget_sequential

81.4% of redis-rs throughput

redis-py on mset_mget_sequential

29.8% of redis-rs throughput

roc-redis on hash_roundtrip_sequential

94.4% of redis-rs throughput

go-redis on hash_roundtrip_sequential

80.5% of redis-rs throughput

redis-py on hash_roundtrip_sequential

29.7% of redis-rs throughput

roc-redis on set_get_pipeline

91.2% of redis-rs throughput

go-redis on set_get_pipeline

95.8% of redis-rs throughput

redis-py on set_get_pipeline

11.3% of redis-rs throughput

A webserver platform with typed handlers, tags, and staged middleware. Here's howRoxum benchmarksagainst Rust'saxumcrate:

#### HTTP throughput with Roxum

* roxum
* axum

Throughput vs. axum
0%
20%
40%
60%
80%
100%
120%
82%
Plaintext
83%
Pre-encoded JSON
73%
Routing (100 routes)
96%
Keep-alive-heavy
76%
1,000 connections
Roxum on plaintext

216,198 req/s (82% of axum)

(median across four runs)

Roxum on pre-encoded json

218,086 req/s (83% of axum)

(median across four runs)

Roxum on routing (100 routes)

187,479 req/s (73% of axum)

(median across four runs)

Roxum on keep-alive-heavy

172,320 req/s (96% of axum)

(median across four runs)

Roxum on 1,000 connections

200,752 req/s (76% of axum)

(median across four runs)

Pronounced "raven," short for Roc Value Notation. Asthe READMEsays:

Raven is to Roc as JSON is to JavaScript. Any Roc value that does not contain functions is valid Raven.

{

	
language:
 
"
Roc
"
,

	
tags:
 
[
Fast
,
 
Friendly
,
 
Functional
]
,

	
color:
 
0x7c38f5
,
 
# Hex numbers and comments, too!

}

Jasper also createdGregorian, "a small and safe date/time package."

### Other Packages

You can find many more Roc projects atroc-awesome, or right here in this list:

More packages from community members

#### Niclas Åhdén

* joy-htmlprovides HTML building blocks for Joy applications.
* roc-pgis a PostgreSQL client with compile-time checking of SQL queries.
* roc-deflateimplements DEFLATE compression in pure Roc.
* roc-xlsxgenerates Excel spreadsheets.
* roc-zipcreates and extracts ZIP archives.
* roc-playwrightlets Roc programs automate browsers using Playwright.
* roc-specruns tests in parallel with isolated test environments.
* roc-vcrrecords and replays HTTP interactions for tests.
* roc-openapivalidates HTTP request bodies against OpenAPI specifications.
* roc-sendgridsends email through SendGrid.
* roc-urlparses and constructs URLs.
* roc-database-urlparses database connection URLs.
* roc-base64encodes and decodes Base64.
* roc-crc32calculates CRC32 checksums.
* roc-hmacimplements HMAC authentication codes in pure Roc.
* roc-md5implements MD5 hashing in pure Roc.
* roc-scramimplements SCRAM authentication in pure Roc.
* roc-prngprovides pseudorandom number generation.
* roc-xmlgenerates XML.
* roc-human-readable-file-sizeformats file sizes for people to read.
* roc-maybeprovides a type for optional values.
* roc-non-zeroprovides a number type that excludes zero.

#### Luke Boswell

* roc-rayis a platform for games and graphics built on raylib, with support for tasks, networking, files, and databases.
* roc-guiis an experimental platform for native GUI applications using GPUI.
* roc-signalsis a signals-based framework for web user interfaces.
* plumeprovides a typed Roc API for interactive Plotly.js charts.
* roc-docxreads and writes Word documents compatible with Word, LibreOffice, and Google Docs.
* roc-fontreads OpenType and TrueType fonts and shapes text into positioned glyphs.
* roc-graph-layoutprovides graph layout algorithms and parses and renders Mermaid diagrams.
* roc-parsercombines parser combinators with ready-made parsers for formats including JSON, YAML, XML, Markdown, AsciiDoc, HTTP, and Roc source.
* roc-pdfgenerates PDF 2.0 and PDF/A-4 documents in Roc.
* roc-timehandles dates, times, and durations.
* weaverparses command-line arguments with an API inspired by Rust's clap.
* basic-ssggenerates static sites from Markdown and AsciiDoc.
* roc-fuzzprovides fuzzing and property-based testing using libFuzzer, along with tools for observing performance.
* Zig platform templateis a starting point for hosting Roc applications in Zig.
* Rust platform templateis a starting point for hosting Roc applications in Rust.
* Go platform templateis a starting point for hosting Roc applications in Go.
* embed-roc-in-dotnetdemonstrates embedding Roc in a .NET application.
* roc-blueprintdescribes development environments, builds, tasks, and workflows in Roc, with Nix integration.
* roc-automationsupplies shared automation and a manual for maintaining Roc packages and platforms.
* roc-awesomecollects maintained Roc packages, platforms, tools, and applications from across the community.

#### Karl

* Trantorassembles Roc platforms from reusable Rust components.
* roc-regexis a regular expression engine written in Roc.
* roc-markdownis Karl's CommonMark and GitHub Flavored Markdown parser, a separate project from Steve's library of the same name.

#### Steve Howell

* Safari Walkis a 3D journey through a savanna at sunset, built with Roc and Rocco and running in browsers with WebGPU support.
* A little Roc bookteaches Roc by walking through the code behind the original 2D Safari Ride.
* roc-markdownis Steve's Markdown library, used in his book-building tools and chat application.
* BASIC interpreteris a browser playground for running BASIC programs with an interpreter written in Roc.
* Fast Trackis a browser implementation of the marble-racing board game, with card-driven moves and computer opponents.
* Welcome to Rocis an animated welcome made for the Roc release.

#### blu

* Lyceum Studyis a spaced-repetition tool for learning Ancient Greek, being ported to Roc.
* Apouses language models to generate glosses and prose translations as part of the Lyceum Ancient Greek toolkit.

#### Aurélien Geron

* roclet-displayadds rich notebook output such as tables, images, charts, and interactive controls.
* Exercism's Roc trackprovides coding exercises, tests, and example solutions for learning and practicing Roc.

#### Jasper Woudenberg

* Gregorianprovides tools for working with dates and times.

#### Scott Campbell

* goose-rocexperiments with hosting Roc applications in Goose, including a console example and a work-in-progress mini-Doom port.
* roc-buildruns build tasks in parallel according to their dependency graph, using a Zig host.
* roc-platform-patcherinjects middleware into already-distributed platforms, enabling instrumentation, effect interception, and testing even when a platform's source is unavailable.

## More about the language

Beyond the basicsdiscussed earlier, here are some more details about Roc as a language. This won't be as comprehensive asthe language referenceor as helpful an introduction to the language asthe tutorialorExercism learning track, but it will give you an overview of what you can find in it.

### Common Features

These are some features Roc has that can be found in several other languages.

* Cross-compiling to static binaries out-the-box just like Go, including to Linux with no libc dependency (e.g. for Alpine Linux).
* Sum typeswithpattern matchingandexhaustiveness checks.You don't have to declare them up front; they can beanonymous and structural. Same withrecords.
* You don't have to declare them up front; they can beanonymous and structural. Same withrecords.
* Simple,soundtype system.Nonullorany(or equivalent of either).Type annotations are optional. Roc's type inference is principal and decidable, meaning it always correctly infers the most flexible correct type.
* Nonullorany(or equivalent of either).
* Type annotations are optional. Roc's type inference is principal and decidable, meaning it always correctly infers the most flexible correct type.
* All expressions that can be evaluated at compile time are evaluated then.This is true even if heap allocations are involved.
* This is true even if heap allocations are involved.
* Testing, building, package management, and formatting, are all out-the-box.
* Tests are automatically cached to avoid re-running tests whose outcomes couldn't possibly have changed given that the relevant source code didn't.

### Uncommon Features

These are features that are much less common.

* All values are semantically immutable, but Roc's optimizer doesopportunistic mutationbehind the scenes to speed up common situations where mutating would not be observable.
* Zero-allocation lambdas (heap allocation, that is)
* Binary algebraic effects (pure functionsvs.effectful functions)Related:Supply-chain attack resilience for packages
* Related:Supply-chain attack resilience for packages
* Platforms and applications
* Shared build and test cache out-the-box
* Inferredparsers and encoders

## Getting Started

If Roc sounds interesting to you, theofficial tutorialis an easy place to start, and thelanguage referencecan answer questions you encounter in more detail.

In addition to writing much of the official documentation, Aurélien Geron createdExercism's Roc trackand has built out 139 different exercises in conjunction with other maintainers.

Finally,Roc Zuliphas always been a welcoming place for beginners, and there are plenty of friendly people there who are happy to help you get into the language. Comesay hi in the #introductions channel!

## Shout-Outs

Before wrapping up, I want to give some final shout-outs to all the people and projects who got Roc to this milestone, including:

* The amazing Roc community! This post would have practically no content without the people who created the wonderful projects above.
* All the contributors, past and present, who helped bring the language to this milestone. Thank you, thank you, thank you!
* TheElm Programming Language, which directly inspired Roc (fun fact: the logo is origamias an homage to Elm's tangram logo).
* TheKokaandMorphicresearch languages, without which Roc would not be competitive with fast imperative languages on performance.
* TheRust Programming Language, which is the language Roc's original compiler was written in. It served us well for years, and I'm still happy to use it dailyat work.
* TheZig Programming Language, which is the languageRoc's compiler is now written in. It has continued to be great for us since the rewrite, and I'm still a happy recurring donor to the nonprofitZig Software Foundation.
* Zed, the editor I used for the entirety of the current code base, at least until I switched to...
* Delta, which has become my main tool for building software. It's what I use daily to collaborate withmy coworkers, as well as some Roc contributors.
* And finally, all the people and companies who havedonatedto thenonprofit Roc Programming Language Foundation. Your donations, whether throughevery.org,Liberapay,GitHub Sponsors, orBenevity, have let us pay contributors to improve the language, and we'd love to do more of that! Corporate sponsors are also welcome;DM me on Zulipif you'd like to chat about corporate sponsorship.

## What's Next?

The next release after 0.1.0 will most likely be 0.1.1, with bugfixes and performance improvements based on issues people have already reported on 0.1.0. (It will not take eight years to ship. Most likely sometime in December 2026.) In the meantime, there are automatically-publishednightly releasesif you want to try the latest compiler built from the previous day'smain.

After that, here are some things we're exploring for 2027 and beyond:

* Concurrency primitives in the standard library
* Improved test output, as well as support for simulating effects (and testing real effects) and property-based testing out-the-box
* A built-in debugger (in addition to the DWARF debug info we already emit for third-party debuggers to use)
* Features inspired by theorem provers for additional ways to verify Roc programs
* Improving build times for cold builds and optimized builds. (Minimizing development rebuild times was the priority for 0.1.0, since that's the most common feedback loop.)

It's taken a long time to get this foundation in place, but 0.1.0 is just the beginning for Roc!