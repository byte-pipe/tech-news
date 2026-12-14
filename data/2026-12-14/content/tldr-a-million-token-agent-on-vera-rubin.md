---
title: A Million-Token Agent on Vera Rubin
url: https://people.eecs.berkeley.edu/~krishna/kernel/memory-networks-2.html
site_name: tldr
content_file: tldr-a-million-token-agent-on-vera-rubin
fetched_at: '2026-12-14T15:27:28.468819'
original_url: https://people.eecs.berkeley.edu/~krishna/kernel/memory-networks-2.html
author: Kumar Krishna Agrawal
date: '2026-12-14'
description: 'Memory and Networks at the Frontier – 2: serving a million-token agent across decode, tool pauses, and prefill on Blackwell B300 and Vera Rubin NVL72.'
tags:
- tldr
---

In August, a team of Claude agents finished what Anthropic calls the first complete computer-checked proof of Fermat’s Last Theorem: about 13 million lines of Lean, written in about eleven days [1,2]. Even at one token per line, that fills a million-token context window more than twelve times. Earlier runs fell apart once agents lost track of the project’s state. When the team switched to Prove2Me [3] and stored the proof as a dependency graph, each agent could prove one open statement against only the statements it used instead of carrying the whole history [1,2]. Google DeepMind ran into the same wall while verifying Signal’s protocol library down to machine code in about 6 million lines of Lean, noting that “the main difficulty in a large team is managing context”: each agent’s window is limited, and compacting it can drop state [4]. Keeping that state inside a million-token window turns long context into a memory and network problem. Once we see where a million-token turn bottlenecks on current GPUs, we can tell what next-generation systems, such as NVIDIA’s Vera Rubin rack, will actually speed up and what stays bottlenecked.

All three frontier labs now ship million-token windows for agents: OpenAI’s GPT-6.3 Astra (922,000 input tokens in the API; 872,000 in Codex) [5,6], every current Claude model (including Opus 5.5 in Claude Code, Haiku 5.5, and Fable 5.2) [7,8,9], and Google’s Gemini 4 Neon [10]. Open-weight models have followed [11,12,13], and reading a context that long keeps getting cheaper.

In each decode step, we generate one token per active request by loading the model weights and every active request’s KV cache from HBM, so HBM bandwidth limits decode speed and HBM capacity limits how many requests fit on a chip [14]. Model designers cutcache bytes per generated tokenin three ways: fewergloballayers attending over every cached token, smaller cache entries, or a cheapindexselecting only the entries attention loads. Adding an index makes a global layersparserather thandense. At 2²⁰ tokens, decoding Llama 4 Maverick loads an estimated 276 times as many cache bytes per generated token as DeepSeek-V4.1-Flash, released 17 months later (Figure 1).

Figure 1.
 Estimated HBM bandwidth cost of loading a 2²⁰-token KV cache (and any sparse index) per million output tokens, priced at Ironwood TPU peak bandwidth under a three-year commitment (5.40 USD per chip-hour for 7.37 TB/s [
15
, 
16
]), a floor below full serving cost. On the diamond, Inkling’s read is divided by 2.40 accepted tokens per step with its DSpark drafter [
17
], omitting drafter reads; top markers show confirmed Claude, GPT, and Gemini long-context output prices.

Cheaper KV reads make a million tokens look solved on paper. In practice, serving an agent turn runs into three bottlenecks beyond HBM bandwidth and capacity. Follow an agent as it writes a lemma or a patch, stops while Lean or a test suite checks it, and resumes with the same million tokens of history. While itgenerates, splitting the model across GPUs means every layer finishes attention and expert FFN with acollective, nearly always an all-reduce summing partial results before the next operation can start. While itpausesfor a tool, itspaused cachesits idle in HBM, occupying space another request could use unless we offload it to slower memory torestorelater, or drop it andrecomputeit by prefilling again [18]. And when a new promptprefillson those same GPUs, active decoding requests slow down, astall, while prefill temporarily consumes extra HBM.

We measure all three bottlenecks on Inkling 2 Small [13], a routed-expert model with eight global layers and forty sliding-window layers whose KV cache is 32.9 GB at a million tokens. We serve it with vLLM [18] across four GPUs on an HGX B300 server [19,20], splitting every layer four ways so each GPU holds one quarter of each cache, itsKV shard. vLLM useschunked prefill, splitting long prompts across steps and generating one decode token for every active request alongside each chunk. We timed decode throughput, collectives, prefill stalls, and bare memory-to-memory shard copies directly; restore times on a live server are estimates.

Those B300 measurements show where current servers actually bottleneck. From there, we look ahead to next-generation systems, using NVIDIA’s Vera Rubin NVL72 [21,22] as our worked example (every Rubin number below is an analytical estimate), to see where faster memory and networks change the bottleneck and where the same limits carry over.

## Inside the Vera Rubin rack

A Vera Rubin NVL72 rack contains 72 Rubin GPUs and 36 Vera CPUs across eighteen compute trays, connected all-to-all through nine NVLink 6 switch trays [23,24]. With four GPUs and two CPUs per compute tray, our four-GPU Inkling setup fits on a single tray (Figure 2).

Figure 2.
 Three hardware scales of a Vera Rubin pod (rack lineup with Groq 3 LPX, one compute tray, and one Rubin GPU package) alongside the three moments of an agent’s turn, where conduit thickness scales with one-way bandwidth per GPU [
23
, 
24
, 
25
, 
26
, 
27
, 
28
]. Throughout the post, Rubin rates are analytical estimates, halving bidirectional link rates and splitting shared tray links evenly per GPU [
21
, 
22
, 
29
].

Inside each Rubin GPU package are two compute dies and 288 GB of HBM4 [22,25], partitioned between model weights and theKV poolreserved for active caches. Within the dies, streaming multiprocessors (SMs) have separate pipelines for the two halves of prefill attention: tensor cores for matrix products, andspecial function units(SFUs) for softmax exponentials [21,30]. Each Vera CPU is wired over NVLink-C2C to two GPUs, placing up to 1.5 TB of LPDDR5X in a shared address space with HBM where paused caches can sit during tool calls [21,27].

Across the rack, NVLink 6 switches connect all 72 GPUs into onescale-updomainfor decode collectives and in-rack KV transfers. Traffic leaving the rack routes through the CPU first: every external network adapter sits on the Vera CPUs’ PCIe ports rather than on the GPUs [23,26], so any cache arriving from outside the rack also crosses NVLink-C2C. Eight ConnectX-9 adapters per tray connect to Spectrum-X Ethernet, thescale-outnetwork used for cross-rackKV transferfrom prefill servers to decode servers [23,31]. One shared BlueField-4 adapter per tray connects to thescale-innetwork for CMX, a shared Ethernet flash tier for paused caches, and cluster storage [26,32]. In NVIDIA’s numbering, these four cache tiers are G1 (HBM), G2 (Vera memory), G3.5 (CMX), and G4 (cluster storage) [26,32].

Alongside NVL72, NVIDIA offers the Groq 3 LPX rack, built to run decode from on-chip SRAM rather than HBM [28,33]. Because one million-token cache already takes over a quarter of an LPX rack’s SRAM before counting model weights, we trace the turn through Rubin’s HBM hierarchy first and examine LPX at the end.

## Faster HBM, fixed capacity, and the decode ceiling

A Rubin GPU has the same 288 GB of HBM as a B300, at 2.4× the bandwidth: 19.2 TB/s of HBM4 per GPU in an NVL72 [22], up from 8 TB/s of HBM3E on B300 [19]. Most of the gain comes from wider stacks (Figure 3). An HBM4 stack has twice as many data pins, arranged as 64 independent 32-bit pseudo-channels, and twice as many banks per die [34]. From the two chips’ bandwidths and pin counts, each pin runs only about a fifth faster on Rubin than on B300 (estimate). With eight 36 GB stacks, matching SK hynix’s production parts [35], total capacity per GPU stays at 288 GB [25].

Figure 3.
 HBM3E on B300 versus HBM4 on Rubin across eight 36 GB stacks (288 GB total) [
19
, 
22
, 
32
, 
35
]. Each column represents one 64-pin channel (two 32-bit pseudo-channels) whose height is its estimated rate per pin, so total column area equals chip bandwidth; the shaded band spans NVIDIA’s higher published Rubin figure [
21
] to Micron’s nominal HBM4 rate [
34
].

At a million tokens, each decode step loads all 32.9 GB of a request’s cached keys and values. We reuse each two-byte BF16 element across six query heads for one multiply-add apiece, or 6 FLOPs per byte loaded. On Rubin, the BF16ridge pointin the roofline model [36] is an estimated 208 FLOPs per byte from HBM, so decode attention is purely memory-bound.

When we batch requests together, we load the active model weights once per step across the batch while still loading a separate KV cache for every request. At short contexts, most of a step’s bytes are weights, so adding requests barely lengthens the step and total throughput scales with batch size. At a million tokens, active weights are 37% of the bytes loaded in a one-request step and between 5% and 21% across twelve requests, depending on how many routed experts they share [13] (our step timings do not isolate expert overlap). Adding a request adds another full cache load to the step, so four GPUs cannot generate faster than their combined HBM bandwidth divided by one cache’s size. That upper bound is thedecode ceiling: 972 tokens per second across four B300s, and an estimated 2,332 across four Rubins. Batching more requests approaches that ceiling without changing it.

Capacity divided by bandwidth is a memory’sscan time, the time to read every byte in it once [37]. Any decode step whose active caches fill memory takes at least one scan time: 36 ms on B300’s HBM3E and an estimated 15 ms on Rubin’s HBM4 [22] (slightly less under NVIDIA’s higher published bandwidth figure [21]). Modern inference chips fall into two scan-time regimes (Figure 4). HBM-based accelerators fit roughly 2 to 13 million-token caches if memory held nothing else, from SambaNova’s SN50 [38] to AMD’s MI455X [39], with scan times in the tens of milliseconds. On-chip SRAM and logic-stacked DRAM designs can be read in under a third of a millisecond, with capacity for at most 1.3 caches per card or wafer [28,40,41]. Even for HBM4 chips, vendor roofline numbers often assume short contexts: OpenAI’s published bandwidth-only ceiling for Jalapeño (marked unachieved) is computed from weight loads alone, alongside benchmarks on prompts of several thousand tokens [42]. At a few thousand tokens, decode is weight-bound; at a million tokens, it is KV-cache-bound.

Figure 4.
 Memory capacity versus scan time (capacity divided by bandwidth) across recent HBM, on-chip SRAM, and stacked-DRAM accelerators, from vendor specifications [
19
, 
22
, 
28
, 
38
, 
39
, 
40
, 
41
, 
42
, 
43
, 
44
] (WSE-3T values divide CS-4 totals by three wafers; LP30 values divide LPX rack totals by 256 chips). The horizontal dashed line marks one 10⁶-token Inkling cache (32.9 GB); thin diagonals mark lines of equal bandwidth.

In our four-B300 sweep, total Inkling throughput across twelve concurrent million-token requests reached 588 tokens per second, or 61% of the decode ceiling (Figure 5). Adding a request lengthened the step by 1.4 ms on average, above the 1.03 ms required to read one KV shard at peak HBM bandwidth, with uneven jumps at five and nine requests (each batch size was timed in a single window of one run). On the same plot, sparse-indexed models (DeepSeek-V4.1-Flash and Qwen4-35B-A3B) scale much more steeply with batch size because each added request loads far fewer KV bytes, a contrast we return to for host-memory gathers and SRAM decode. For Inkling, vLLM stopped admitting requests at twelve even with a third of the KV pool free, a prefill cost we return to below.

Figure 5.
 Measured million-token decode throughput across batch sizes, summed over each server’s GPUs in one 10-second decode-only window (single run per point). Inkling ran on four B300s; the rate fell at five and nine requests. Curves also show Kimi-K3.1-Pro [
45
] and DeepSeek-V4.1-Flash [
12
] on eight B300s (DeepSeek’s sweep hit its time limit) and Qwen4-35B-A3B [
46
] on one B300; dashed and dotted lines mark Inkling’s four-GPU B300 [
19
] and estimated Rubin [
22
] ceilings.

## All-reduce latency and the limits of tensor parallelism

HBM bandwidth sets the throughput ceiling when twelve requests decode together; at batch size one, cross-GPU synchronization over NVLink becomes nearly as large a bottleneck. Across four B300s, one Inkling decode step executes 98 collectives: two fused all-reduces per layer (96 total), one standalone all-reduce, and one all-gather. Almost every call sums a single token’s hidden state per request, just 9.2 kB at batch size one. Even at that tiny size, collectives accounted for 24% of a single-request step, nearly tying global attention over the full million-token KV cache (Figure 6).

Figure 6.
 Mean kernel time breakdown on GPU 0 across 127 consecutive decode steps for one Inkling 2 Small request at roughly 1,040,000 cached tokens across four B300 GPUs. Collective time includes local elementwise work fused into the all-reduce kernel plus synchronization wait for peer GPUs; overlapping intervals go to whichever kernel launched first, and gaps mark intervals with no recorded GPU kernel.

In Hockney’sα–βmodel [47], a collective ofnbytes takes approximately

T(n) =α+n/β,

whereαis the fixedstartup latencyto launch, synchronize, and complete the call, andβis the asymptotic algorithmic bandwidth (payload bytes reduced per second) at large sizes. Their product is thehalf-bandwidth size,n½=αβ, where transfer time equalsα; far belown½, runtime is almost purelyα. On four B300s over NVLink, standalone NCCL all-reduces took 23.1 µs at 4 KiB and approached 429 GB/s at large sizes, putting the two-point fit’sn½near 9.9 MB, about a thousand single-request decode collectives (Figure 7). Mid-size NCCL calls sit above that line, reaching half ofβonly at larger messages. Inside Inkling’s live decode loop, our vLLM server replaces NCCL with custom all-reduce kernels fused into local operations, cutting median collective latency to 10.1 µs (mean 12.0 µs; spread inFigure 9data). Even at 10.1 µs, transferring 9.2 kB [13] adds less than a thousandth ofα. Higher NVLink 6 bandwidth therefore speeds up chunked-prefill collectives (151 MB in vLLM, roughly fifteen timesn½) without shortening decode all-reduces.

Figure 7.
 Standalone NCCL all-reduce duration across message sizes on four B300 GPUs over NVLink (medians around eager PyTorch calls; vertical bars span minimum to 90th percentile), with the dashed 
α
 + 
n
/
β
 fit through the smallest and largest messages. Vertical markers compare a single-request Inkling decode collective [
13
] against a chunked-prefill collective; the diamond marks the median across 12,446 fused custom all-reduces timed inside Inkling’s decode loop.

Faster HBM instead lowers a decode step’sHBM bandwidth floor, the ideal time to load active weights and KV shards at peak HBM bandwidth. For one request at 2²⁰ tokens (the power-of-two window used in our microbenchmarks), that floor drops from 1.68 ms on B300 to an estimated 0.70 ms on Rubin, below the 1.17 ms spent in collectives per step on B300. On our B300 server at 1,040,000 tokens, the full step averaged 4.91 ms, nearly three times its bandwidth floor, so that floor is a loose lower bound; still, as single-request steps get faster on Rubin, collective latencyαbecomes the harder wall unlessαdrops too. Under batching, memory loads take back over: each extra request adds an estimated 0.45 ms to Rubin’s bandwidth floor (plus any unshared expert weights) while collective payloads stay tiny, so the bandwidth floor exceeds B300’s collective time from two or three requests upward, reaching an estimated 5.6 to 6.8 ms at twelve requests.

Why doesαstay near ten microseconds? Part of it is memory synchronization. Under CUDA’s weakly ordered memory model, peer-GPU writes can land out of order [48], so a GPU cannot sum peer contributions until local memory confirms every write has arrived. Each sequential one-way trip across NVLink sets a wire-latency floor underαregardless of link bandwidth. In NVIDIA’s baseline Blackwell transfer, the sender writes its data, issues a memory barrier, waits for the barrier acknowledgement, and then writes a completion flag for the receiver to poll, putting at least three one-way trips on the critical path. On NVLink 6, Rubin addscounted writes, which update a receiver-side hardware counter as stores arrive so the receiver polls that counter after one trip across NVLink [25] (Figure 8).

On our B300 server, those custom all-reduces already run in one trip in software. Both the fused all-reduce (97 of 98 step collectives) and the standalone one-shot all-reduce pre-fill each receive buffer with negative zero, a bit pattern regular stores avoid, broadcast partial sums over NVLink multicast, and poll the data words directly until no negative zero remains, aLamport buffer. Only the single all-gather uses a separate synchronization trip. Against a Lamport-buffer all-reduce, counted writes save no NVLink trips; they avoid resetting buffer words and let threads poll one counter instead of every word, an overhead saving NVIDIA does not time, and neither NVIDIA’s documentation nor the kernel source reports single-trip wire latency.

Figure 8.
 Critical-path NVLink trips for a traditional barrier-and-flag transfer, Rubin’s counted writes [
25
], and our B300 server’s negative-zero Lamport-buffer all-reduce (from the server’s kernel source). Numbered pipes mark sequential one-way NVLink trips, with stems pointing to the receiver memory word GPU 1 polls; buffer words are schematic and per-trip wire latency is unpublished.

NVLink 6 switches also support in-network reductions (NVLS, or NVLink SHARP) for summing partial results inside the switch fabric. NVIDIA lists switch reductions separately from NVLink’s latency advantage over scale-up Ethernet and publishes no reduction latency [25]; across eight B300s, forcing switch-reduced all-reduce (NVLS) gave no speedup on 4 KiB payloads over NCCL’s default on the same host or over a forced ring on our four-GPU sweep’s host (Figure 7data table).

Wider tensor parallelism divides per-GPU HBM loads while still payingαat every collective. Define thecritical TP widthp*as the GPU count where one GPU’s peak-bandwidth KV load for a global layer equals one collective latencyα:

p*=C/ (Bα),

whereCis one global layer’s KV cache andBis per-GPU HBM bandwidth. AcrosspGPUs, per-GPU cache load time scales as 1/pwhile the all-reduce stays nearα; pastp*GPUs, collective latency dominates and wider sharding yields little speedup unlessαshrinks too. One global layer of Inkling holds 4.3 GB per request at 2²⁰ tokens. At B300’s 10.1 µs median collective, single-layerp*is roughly 53 GPUs on B300 and an estimated 22 GPUs on Rubin, under a third of a 72-GPU NVL72 domain (Figure 9). Across twelve concurrent requests sharing the same collectives,p*scales twelvefold to an estimated 266 Rubin GPUs, exceeding one rack. Charging all 98 step collectives against Inkling’s eight global layers brings the whole-step critical width down to about 4.3 GPUs on B300 (consistent with our four-GPU trace, where global attention and collectives took similar time) and to an estimated 1.8 Rubin GPUs at one request, or 22 at twelve.

In practice,p*can shift either way. Two effects narrow it:αgrows with world size (NCCL’s 4 KiB all-reduce took longer on eight B300s than on four under both forced ring on the same host and default selection on another;Figure 9data), and because Inkling has eight KV heads, sharding past eight GPUs requires context-parallel split-KV attention with a log-sum-exp reduction we did not time. Two other factors widenp*: at our measured four-B300 global-attention read rate rather than peak HBM bandwidth, B300’s single-layerp*rises to about 65 GPUs, and any drop in NVLink 6 wire latency below B300’sαwidens Rubin’sp*proportionally (Exercise D;Figure 9).

Figure 9.
 Critical TP width of a 2²⁰-token Inkling cache mapped onto a 72-GPU NVL72 rack (ten upper and eight lower compute trays around central switch trays [
21
, 
23
, 
24
, 
25
]). The top bracket marks whole-step width across all 98 collectives at batch size one, circles mark single-layer 
p
*
 = 
C
 / (
B
 
α
) [
13
, 
19
, 
22
] at B300’s 10.1 µs median, and blue bars mark measured B300 world sizes.

How much of measured collective time is straggler skew versus the collective itself? Recording clock-aligned timestamps before and after every collective across all four B300s splits each GPU’s time into synchronization wait (until the last peer arrives) and collective execution (from last arrival until local finish). At one request, the four-GPU average spent 314 µs per step waiting, mostly after routed-expert layers, versus 1,071 µs per step executing the collective after all four GPUs had arrived (Figure 10). Most ofαis therefore the collective itself rather than straggler skew, though across a full 72-GPU rack straggler wait after routed experts would track the slowest GPU of all 72.

Figure 10.
 Four-GPU mean collective time per decode step across 2,130 single-request B300 steps, split into straggler wait and collective execution. Timestamping raised median step time from 4.76 ms to 5.30 ms (1,385 µs of stamped collectives versus 1,175 µs in 
Figure 6
); residual inter-GPU clock offsets remain up to twice the non-expert wait.

Published small-collective latencies on other recent fabrics land in the same single-digit-to-ten-microsecond range: roughly 4 µs or more for an eight-way all-reduce of tens of kilobytes on Microsoft’s Maia 200 [44], and roughly 8–10 µs for a sixteen-rank two-server all-reduce over Broadcom’s Thor Ultra NICs [49] (each from vendor benchmarks). On LP30, tensors travel in 8-byte flits with single-flit headers and tails and compiler-scheduled routing without hardware flow control, trimming per-message protocol overhead on small payloads [28].

## Tensor cores, SFUs, and score pruning in prefill

During prefill, large token chunks amortize cross-GPU collectives, shifting the bottleneck inside each SM across two execution pipelines: tensor cores for the two matrix products, and SFUs for the base-2 softmax exponentials. Prefilling a million-token prompt through Inkling requires roughly 130 PFLOPs, 75% of them in the global layers. Each scored query-key pair in global attention takes one exponential alongsidedmultiply-adds in the query-key product anddmultiply-adds in the score-value product, or four FLOPs per head dimension: 512 FLOPs per exponential atd= 128.

Just as memory bandwidth and compute define a roofline ridge point, dividing a chip’s peak tensor-core FLOP/s by its peak SFU exponential rate defines anSFU ridge point, measured inFLOPs per exponential. Below that threshold, tensor cores limit prefill attention; above it, SFUs do. Because the two pipelines scale independently across generations, the bottleneck can flip. From B200 to B300, per-SM exponential throughput doubled to 32 FP32 exponentials per clock [30], pulling the FP8 SFU ridge point down to 467 FLOPs per exponential and making dense FP8 attention tensor-core-bound [19].

On Rubin, NVIDIA specifies 32 FP32 exponentials per SM per clock, alongside 64 FP16 exponentials via packed half-precision execution [21,50]. Because scalar FP32 throughput per SM per clock is unchanged from B300, Rubin’s chip-wide FP32 exponential rate grows only with SM count, an estimated 1.5× at equal clock, whereas dense FP8 tensor-core throughput grows 3.5× [19,22]. Assuming all 224 Rubin SMs run at the 2.26 GHz implied by B300’s published chip rates [19] (Rubin’s clock is unpublished; derivation inFigure 11data), Rubin’s dense FP8 SFU ridge point rises to an estimated 1,080 FLOPs per FP32 exponential, or 540 in FP16 [22]. Across four GPUs on a million-token Inkling prefill, FP32 exponentials would take an estimated 3.0 s at peak SFU throughput versus 1.4 s for FP8 matrix products (down from 4.5 s of exponentials on B300), leaving dense FP8 attention SFU-bound by an estimated 2.1× in FP32 and by 6% in FP16 (14% if B300’s rated throughput spans all 160 SMs). In BF16, where tensor-core throughput is lower [22], Rubin’s SFU ridge point stays below 512 and tensor cores remain the bottleneck.

Kernels can offload part of the exponential workload to FMA pipelines using a degree-3 polynomial approximation. In FlashAttention-4’s CuTe implementation, software emulation handles up to a quarter of each row’s exponentials on B200 and is disabled on B300 once hardware SFU throughput doubled [30,51] (matching the kernel configuration on our B300 server). Emulating a quarter of the exponentials on Rubin’s FMA pipelines, assuming spare FMA issue slots alongside online softmax rescaling, would push FP16 below balance while leaving FP32 SFUs binding (estimate).

Rubin also adds hardware score pruning along the on-SM Tensor Memory (TMEM) readout path. On Blackwell and Rubin SMs, tensor-core matrix multiplies accumulate the query-key score tile in TMEM rather than registers, and warps load that tile into registers for online softmax via an LDTM instruction [50,52]. Rubin’s LDTM.Sparsify (tcgen05.ld.spcompress in PTX) fuses 2:4 structured compression directly into that TMEM-to-register load, dropping two of every four scores and emitting the index metadata for a 2:4 sparse score-value multiply, which NVIDIA demonstrates for NVFP4 with a 2× speedup across softmax and the score-value product [25,50]. Because compression happens as scores leave TMEM, after every key has already been loaded and multiplied in the query-key product, it trims SFU exponentials and score-value FLOPs without reducing KV loads. Keeping a fractionfof scores leaves the query-key product intact and scales exponentials and the score-value product byf, raising attention’s ratio to

2d(1 +f) /f

FLOPs per exponential: 768 atf= ½ if NVFP4’s 2× score-value speedup carries over to FP8 (or 1,024 without it;f= ½ is the only hardware ratio) [25]. Under either count, FP32 SFUs still bind peak FP8 attention on Rubin (by an estimated 1.41× at 768), whereas packed FP16 exponentials shift the bottleneck back to tensor cores (Figure 11).

Figure 11.
 Upper: SFU ridge points across B200, B300, and Rubin against attention’s FLOPs per exponential [
19
, 
21
, 
22
, 
25
]. Lower: ideal per-GPU tensor-core and SFU busy time across four GPUs on a million-token Inkling 2 Small prefill [
13
, 
53
, 
54
], with measured HGX B300 BF16 attention kernel times marked under B300 + BF16 [
20
].

In a kernel profile of one million-token Inkling prefill across our four B300s, attention accounted for 67% of total GPU time, with global-layer attention taking 62% (slightly below its 75% share of prefill FLOPs). Collectives, including fused local work, took just 5.5% of prefill time, down from 24% in single-request decode because chunked-prefill payloads sit well aboven½. Because softmax runs inline between tiled matrix products inside each FlashAttention kernel, the profiler cannot separate SFU time from tensor-core time. Our server ran attention in BF16, where tensor cores set an 11.0 s ideal floor per GPU at HGX B300’s dense BF16 rating [20] (well above the 5.0 s SFU floor at our GPUs’ 2.03 GHz max clock); measured attention kernels (global and sliding-window) ran in 16.1 to 17.2 s per GPU, at least 1.4× the BF16 tensor-core floor.

## Co-located prefill, disaggregation, and KV transfer

Running chunked prefill on the decode GPUs stalls the requests already generating. A mixed step spends almost all its SM time on a prefill chunk’s matrix products and exponentials, yet advances each decoding request by only one token. In the sweep ofFigure 5, we sent one million-token prompt at a time while one to eleven requests were already decoding. Between a prompt’s arrival and its first token, the decoding requests slowed to 3.9%–7.5% of their earlier rate, with a median of 6.3% across eleven prefills (Figure 12). Most of those tokens came in the brief gaps between chunks; while a chunk ran, generation nearly stopped. The prefill itself barely slowed, taking 27.0 s on an empty server and 28.1 s alongside eleven decoding requests.

Figure 12.
 Per-request decode rate before a million-token prompt arrived (circles) and until its first token (diamonds) across eleven co-located prefills from 
Figure 5
 (one run). Rates come from vLLM’s generation counter after subtracting margin tokens and the new prompt’s first token.

Sharing the GPUs also shrinks the decode batch. After loading Inkling’s weights and runtime buffers on our four B300s, 158.0 GB of HBM per GPU remained in the KV pool. At 8.23 GB per KV shard, that pool fits about 19 million-token requests by size (estimate), yet vLLM stopped at twelve activeslotsand queued the thirteenth (Figure 13). During each million-token prefill, vLLM temporarily allocated at least seven decoding caches’ worth of extra KV pool space (its counters do not record what that allocation held, so another allocator could admit more). Once twelve requests were decoding, less free space remained in the pool than that spike required, leaving a third of the KV pool unusable for steady decode.

Figure 13.
 Top and middle: allocated KV pool share and total decode rate logged every 10 s across the four-B300 sweep (each ≥37.6-point prefill spike is a lower bound; the thirteenth request queued with 36.9 points free). Bottom: per-GPU HBM at twelve active slots, split into weights, twelve 8.23 GB KV shards [
13
], unused KV pool, and runtime reserve.

Moving prefill onto separate GPUs (disaggregated prefill) removes both penalties from the decode servers [55,56]: active requests no longer stall while a new prompt prefills (Figure 12), and without prefill’s temporary spike the decode KV pool can hold roughly 19 million-token slots instead of twelve (estimate,Figure 13). The trade-off is oneKV transferper prompt to copy the finished cache onto the decode GPUs.

At a million tokens, that one-time copy is tiny next to prefill itself, because the KV cache grows linearly with prompt length while prefill attention grows quadratically. Across one million-token prefill on four B300s, Inkling’s attention time per token grew about six times from the shallowest to the deepest shown chunk (Figure 14). Even in Qwen4-35B-A3B, which pairs linear attention with a sparse block index, scoring cached blocks per token grew about seven times over the same span.

Figure 14.
 Kernel time per 1,000 prefilled tokens across cached depths in one million-token prefill of Qwen4-35B-A3B [
46
] (one B300, earlier run) and Inkling 2 Small [
13
] (four-B300 mean). Attention and collectives grow with depth in Inkling; block-index scoring grows in Qwen4. Kimi-K3.1-Pro is left out because its index kernels fell into the class of matrix products, and DeepSeek-V4.1-Flash because its prefill was not profiled in this run.

On our B300 server, copying four 8.23 GB KV shards (10⁶ tokens) across InfiniBand takes 108 ms at our measured four-rail rate, just 0.4% of the 27.0 s prefill. On Vera Rubin, copying one 2²⁰-token KV shard (8.63 GB) takes an estimated 5.8 ms inside an NVL72 rack at 1.5 TB/s per GPU over NVLink 6, or 43 ms between racks at 1.6 Tb/s (200 GB/s one-way) per GPU through two ConnectX-9 adapters on Spectrum-X [26,31]. KV transfer therefore adds almost nothing on B300 (comparing against prefill on Rubin awaits a timed prefill), and later turns that append a short tool output can prefill directly on the decode server where the cache already sits.

## Tool pauses, KV eviction, and CPU memory versus CMX

While an agent waits on a tool or the user, its request holds one of the server’sNactive slots (twelve on our B300 server) whenever a queued request is waiting. Keeping the cache in HBM costs that slot for the duration of the pause; evicting it frees the slot immediately, provided the slower tier already holds awrite-through copystreamed while the request decoded (writing the cache out after the pause starts would occupy the slot and the link on the way out too). Measuring both options inslot-seconds(slots held times seconds held), a pause of lengthtcostst, while a restore of durationrcostsrif it overlaps other requests’ decode steps (overlapping bound) andN rif it stalls allNslots (stalling bound). Keeping and evicting break even at abreak-even pausebetween

t=randt=Nr.

Shorter pauses favor keeping the cache in HBM; longer pauses favor evicting it, just as Gray and Graefe’s five-minute rule prices memory pages against disk transfers [37]. Faster links shortenrand lower both bounds, whereas unlocking extra slots through disaggregated prefill raisesNand pushes the stalling bound up 1.6 times across every tier (estimate). Faster HBM makes each slot-second more valuable during pause and restore alike, leaving the break-even pause unchanged.

To test where real agent pauses fall, we measured inter-call gaps across 213 of our Claude Code sessions. Across 69,800tool pauses(from a tool call to its returned output, including any user approval prompt), the median pause lasted 0.31 s; across 9,266user pauses(from an assistant reply to the next user prompt), the median lasted 134 s. Because our log extract records pause duration without tool type or prompt length, comparing these curves against million-token break-even times assumes tool calls run for similar durations at a million tokens.

On Vera Rubin, an evicted cache can sit in Vera’s LPDDR5X (G2) or in flash-backed CMX (G3.5) (Figure 15). Restoring from Vera’s memory crosses coherent NVLink-C2C: NVIDIA specifies 1.8 TB/s bidirectional per Vera CPU [21,27] and 900 GB/s CPU-to-GPU [24] without stating whether Vera’s two GPUs share that bandwidth. Under an even split, each GPU receives an estimated 450 GB/s one-way, narrower than its 600 GB/s half of Vera’s LPDDR5X, so NVLink-C2C binds the restore (if each GPU had the full link, LPDDR5X would bind instead). Restoring from CMX crosses the compute tray’s scale-in network, which receives only a ninth of the tray’s networking: out of nine 800 Gb/s adapters per tray, eight ConnectX-9 NICs serve scale-out while one shared BlueField-4 DPU serves scale-in [26] (NVIDIA has not published internal media rates for CMX flash or the adjacent local and network storage tiers).

Figure 15.
 Estimated one-way restore bandwidth per GPU across four restoring GPUs on one Vera Rubin compute tray, halving bidirectional specs and splitting shared links evenly [
21
, 
22
, 
23
, 
24
, 
26
, 
27
, 
31
] (HBM4’s 19.2 TB/s lies off scale; real restores take at least as long as contiguous copies). On multi-hop routes, the second-narrowest link runs only 1.28–1.33× faster than the binding link (double tick). Blue dots and open rings mark measured and specified B300 rates [
19
, 
57
].

Whether offloading to CPU memory pays off during a sub-second tool pause depends on link speed and whether restores overlap decode (which we have not measured on a live server). On B300, copying one 2²⁰-token KV shard (8.63 GB) from scattered host pages over PCIe took 186 ms, putting the break-even pause between 186 ms (58.6% of tool pauses) and 2.2 s (23.9% of tool pauses; Table 1,Figure 16). On Rubin, assuming the same twelve active slots for 288 GB of HBM4, restoring one shard from Vera’s memory takes an estimated 19.2 ms, dropping the break-even interval to between 19.2 ms and 0.23 s. More than half of tool pauses (54.3% at the stalling bound, 86.8% if overlapped) outlast that threshold, though stalling-bound headroom is tight: falling below roughly three quarters of NVLink-C2C’s estimated rate pushes the stalling break-even past the 0.31 s median tool pause. By comparison, AMD’s Helios tray links each MI455X to its Venice CPU at 128 GB/s one-way [58], giving an estimated 67 ms shard restore and a 0.81 s stalling break-even that 36.7% of tool pauses outlast. Capacity in Vera’s memory is ample: each GPU’s 750 GB half holds roughly 86 shards (74 paused shards alongside write-through copies of twelve active shards), at a lower cost per byte than HBM.

Because all four GPUs on a Rubin compute tray share one BlueField-4 scale-in link, restoring a four-shard request from CMX serializes across that link in an estimated 345 ms, 18 times slower than from Vera’s memory. Its break-even pause spans 345 ms (48.7% of tool pauses) to 4.1 s (17.6% of tool pauses and 91.4% of user pauses;Figure 16). Vera’s memory therefore handles routine pauses on the same tray, while CMX absorbs overflow beyond DRAM capacity and requests that resume on a different tray. Dropping the cache altogether and recomputing it by prefill is far costlier: a million-token prefill alongside eleven decoding requests took 28.1 s while throttling active decode to 7.5% (Figure 12), costing roughly 11.2rslot-seconds and setting a 5.2-minute break-even that virtually no tool pause and 27.3% of user pauses outlast.

Table 1.Off-HBM tiers and per-GPU one-way restore links for one 2²⁰-token Inkling KV shard (8.63 GB across four GPUs; recomputation was timed at 10⁶ tokens). B300 rates are measured (scattered-page PCIe copies; bulk NVLink and InfiniBand transfers); Vera Rubin rates and tier labels (G2–G3.5) are estimated from NVIDIA specifications [21,22,23,24,26,27].

Where the cache waits
B300 server (measured)
Vera Rubin NVL72 (estimate)
Peer HBM, over NVLink
NVLink, 652 GB/s
NVLink 6, 1.5 TB/s
G2: CPU memory
PCIe, 46.3 GB/s
NVLink-C2C, 450 GB/s
G3: local storage
–
no figures given
G3.5: CMX
–
scale-in, 25 GB/s (800 Gb/s per tray of four)
Another server or rack
InfiniBand, 76.5 GB/s
ConnectX-9, 200 GB/s
Recompute by prefill
prefill, 28.1 s
–

Figure 16.
 Survival curves for tool (69,800) and user (9,266) pause durations against twelve-slot break-even pauses on B300 (dashed; measured 2²⁰-token copies and 10⁶-token recomputation) and Vera Rubin (dotted; estimated at 2²⁰ tokens from Table 1). Toggle between stalling (
N r
) and overlapping (
r
) bounds; recomputation uses its measured stall under both.

Live restores add software and page-table overhead beyond bare copies, shifting every break-even pause slightly right. Starting a restore before the tool finishes hides wake-up latency, since only bytes still in flight when the tool returns delay the next token, though holding the slot early leaves total slot-seconds and the break-even pause unchanged. On Rubin, predicting tool completion just 19.2 ms ahead hides a Vera restore completely.

Sparse-indexed attention opens a fourth option: keep the full KV cache in CPU memory and fetch only the entries each decode step selects. In Qwen4-35B-A3B’s indexed layers, a block index scores contiguous four-token blocks and selects a fixed budget, reading an estimated 3.5% of the cache per step (index included) [46]. Holding the small index in HBM and the KV cache in host DRAM draws 15.3 GB/s across PCIe at Qwen4’s measured single-B300 decode rate, issued as scattered kilobyte-scale reads. On one B300, issuing one DMA copy-engine transfer per 2 KiB token entry paid per-transfer setup overhead, delivering less than half of one request’s demand and clearing it only when entries were packed into 8 KiB blocks;zero-copy SM reads, where GPU warps overlap coalesced PCIe loads directly, hit 50.4 GB/s from 2 KiB upward, nearly matching a contiguous bulk copy and feeding fewer than four concurrent requests per GPU (Figure 17). Over Rubin’s NVLink-C2C, zero-copy reads have up to an estimated 450 GB/s per GPU of headroom [21], though concurrent request capacity depends on Rubin’s unmeasured step time.

Figure 17.
 Host-to-GPU gather bandwidth across entry sizes on one B300 over PCIe (medians and min-to-p90 bars across 50 random-gather steps of one Qwen4 step’s selected bytes; 4 KiB slices unmeasured). Dashed horizontal line marks one Qwen4 request’s estimated 15.3 GB/s demand [
46
]. With four GPUs gathering concurrently, per-GPU DMA dropped to 1.5–3.3 GB/s (2 KiB) and 5.8–10.9 GB/s (8 KiB), while zero-copy SM reads held 49.5–50.0 GB/s.

## On-chip SRAM decode and LPX disaggregation

Where Rubin’s HBM4 trades scan time for capacity, a Groq 3 LPX rack makes the opposite bet, running low-batch decode directly from on-chip SRAM [28,33]. One rack packs 256 LP30 chips with 128 GB of SRAM, 40 PB/s of SRAM bandwidth, and 315 PFLOPS of FP8 compute, or 0.5 GB at 156 TB/s per chip [28]. That gives each LP30 an FP8 ridge point of just 7.9 FLOPs per byte loaded, down from an estimated 911 on a Rubin GPU [22]. With a one-byte FP8 KV cache, doubling attention’s arithmetic intensity over BF16, Inkling’s decode attention clears the LP30’s ridge point and becomes compute-bound (NVIDIA specifies no BF16 rate for LP30, so Inkling’s default BF16 cache cannot be compared directly [28]). The price of SRAM bandwidth is capacity: matching even one B300’s 288 GB of HBM takes three LPX racks, whose farthest SRAM sits 1.6 µs away one-way (Figure 18) [28].

Figure 18.
 Whole Groq 3 LPX racks (128 GB SRAM across 256 LP30 chips per rack [
28
]) required to hold long-context serving state in SRAM, rounded up from exact capacity (dashed line). One million-token Inkling cache fills 26% of a rack, Inkling’s weights (3.05 racks’ worth) take four racks [
13
], one and four B300s’ HBM take three (1.6 µs max one-way latency) and nine racks (2.95 µs, the end of NVIDIA’s published latency curve) [
19
], and one NVL72’s HBM4 equals 162 racks [
22
].

NVIDIA outlines three ways to partition generation between LPX and NVL72, differing in where the KV cache stays [28] (Figure 19). As anexternal speculative drafter, LPX generates draft tokens for NVL72 to verify; each rack holds its own model’s KV cache, and only draft token IDs and rejected positions cross twice per verification step. Underattention–FFN disaggregation, NVL72 holds the long-context KV cache and runs global-layer attention while LPX holds FFN weights in SRAM, sending hidden states across at every global layer. Underprefill–decode disaggregation, NVL72 prefills the prompt and transfers the completed KV cache to LPX once per turn for decode. On GPT-OSS-2T with 400K cached tokens, NVIDIA projects roughly 3× higher throughput per megawatt over Vera Rubin alone at matched per-user decode speed for external drafting, and 3× and 5× higher per-user decode speed at matched throughput per megawatt for attention–FFN and prefill–decode disaggregation [28].

For Inkling, attention–FFN disaggregation sends each request’s hidden state to NVL72 and back at all eight global layers, or sixteen crossings per generated token. Pricing each crossing at 44 µs (the median small all-to-all we measured across two B300 servers over InfiniBand, used as a proxy because NVIDIA has not published latency for the FPGA-bridged link outside LP30’s compiler-scheduled fabric [28]) adds an estimated 0.7 ms per decode step. Moving sliding-window attention onto NVL72 as well forces two crossings in all forty-eight layers, or an estimated 4.2 ms per step, consuming nearly the entire 4.85 ms median single-request B300 step (Figure 6reports the 4.91 ms mean).

Figure 19.
 Top: layer-by-layer execution across LPX and NVL72 for Inkling 2 Small [
13
] under three disaggregation modes [
28
] (ordered by layer without a time scale; toggle whether sliding-window attention runs on LPX or NVL72). Bottom: estimated per-step rack-crossing time in attention–FFN disaggregation, pricing each crossing at our 44 µs two-server B300 all-to-all median against the 4.85 ms median single-request B300 step.

Which models gain most from LPX comes down to where a million-token KV cache fits. For a dense-global model like Inkling, external drafting and attention–FFN disaggregation keep the target cache in NVL72 HBM, whereas prefill–decode disaggregation pushes each 32.9 GB cache onto LPX, consuming 26% of a rack’s SRAM per request (or spilling to FPGA-attached DRAM of unpublished bandwidth [28]). Sparse-indexed attention removes that capacity wall. At a million tokens, DeepSeek-V4.1-Flash’s index fits inside one LP30 chip’s SRAM and Qwen4’s inside two [12,46]. In our eight-B300 sweep, DeepSeek-V4.1-Flash’s decode step took 4.0 ms at batch size one and rose by just 0.19 ms per added million-token request across twelve batch sizes (before hitting the sweep’s time limit), showing that fixed weight loads rather than KV reads dominate low-batch latency. Holding weights in on-chip SRAM attacks that fixed cost directly, making sparse long-context models the strongest fit for SRAM decode.

## Summary

Serving a million-token agent turn is governed by a different hardware ratio at each stage of the loop, and Vera Rubin shifts those ratios unevenly (Figure 20; Table 2). Doubling HBM4 pin width and running pins roughly a fifth faster gives each Rubin GPU 2.4× B300’s bandwidth at the same capacity, lifting the batched decode ceiling without fitting more caches per chip. Coherent NVLink-C2C makes evicting paused caches to Vera DRAM beat HBM residency across 54.3% of our tool pauses even under the stalling bound (estimate), leaving flash-backed CMX behind the tray’s shared scale-in link for longer pauses and cross-tray resumes. Where latencies or asymmetric pipelines dominate, bandwidth helps less: single-request decode collectives sit far belown½, counted writes match our B300 Lamport kernel’s one-trip critical path (keeping whole-step critical TP widthp*near 4.3 GPUs on B300 and an estimated 1.8 on Rubin at B300’sα), and faster FP8 tensor cores push peak FP8 prefill attention onto FP32 SFUs even after LDTM.Sparsify 2:4 score pruning, while BF16 stays tensor-core-bound.

What chip-level bandwidth does not fix falls to disaggregation and model sparsity. On our four-B300 server, co-locating chunked prefill with decode throttled active requests to a median 6.3% of their earlier rate and capped admission at twelve slots out of roughly 19 by KV pool size; disaggregating prefill removes both penalties at the cost of one linear KV transfer across Spectrum-X. And while dense million-token caches remain bound to HBM capacity even when LPX racks join NVL72 for drafting or FFN offload, sparse-indexed architectures shrink per-step KV reads and index state enough to stream from CPU memory via zero-copy SM reads or decode weights directly out of on-chip SRAM.

Figure 20.
 Estimated binding hardware limits across an agent turn on Vera Rubin NVL72 versus our four-GPU HGX B300 server. Rows order SM compute pipelines (estimating Rubin SFUs at B300’s implied 2.26 GHz), one-way per-GPU memory and link bandwidths (halving bidirectional links and splitting shared tray links evenly), and unpublished NVLink 6 collective latency 
α
 [
19
, 
20
, 
21
, 
22
, 
24
, 
25
, 
26
, 
27
, 
31
]. Orange dots mark estimated peak-rate Rubin bottlenecks (single-request 
α
 binds on Rubin only if NVLink 6 
α
 stays near B300’s); blue squares and rings mark measured and specified B300 bottlenecks, and dashed pills show NVIDIA’s rack-level placement across NVL72, Vera, and LPX (LPX–NVL72 link bandwidth is unpublished) [
28
, 
33
].

Table 2.Governing hardware ratios across a million-token agent turn and the corresponding mechanisms on Vera Rubin NVL72 [21,22,25,26,34];Figure 20maps which limit binds at each stage.

Ratio
Mechanism
Cache bytes per generated token, against HBM bandwidth
HBM4's doubled width and faster pins
Collective payload, against the half-bandwidth size
none timed; counted writes match the measured kernel's single trip
Critical TP width p* of one request's cache
a lower α
Attention's FLOPs per exponential (4d), against the SFU ridge point
packed FP16 exponentials; LDTM.Sparsify
Pause duration, against restore time × stalled slots
NVLink-C2C to Vera memory; CMX on the scale-in network

॥

## Exercises

A. Scan time.Verify the scan times of B300’s and Rubin’s HBM. Why does the decode ceiling of four GPUs rise while the number of caches they hold does not?

Answer.Both chips hold the same capacity, read at their own bandwidths. The decode ceiling divides HBM bandwidth by the cache bytes per generated token, while the number of caches divides capacity by the cache size, and only bandwidth changed.

B. Pruned attention.With LDTM.Sparsify keeping half the scores, how many FLOPs per exponential does attention perform at Inkling’s head dimension, and which pipeline bounds FP8 attention on Rubin with FP32 exponentials and with packed FP16 ones?

Answer.768, below Rubin’s estimated SFU ridge point with FP32 exponentials and above it with FP16 ones, so FP32 SFUs still bind while with packed FP16 exponentials the tensor cores do.

C. Counted writes.Count the one-way trips across NVLink on the critical path of NVIDIA’s traditional transfer, of a counted write and of the measured server’s Lamport buffer. If the rest of a one-request Rubin decode step at 2²⁰ tokens ran at its HBM bandwidth floor, what collective latency would keep the step’s collectives to a quarter of the step?

Answer.A counted write makes one trip against at least three, since the barrier’s acknowledgement and the flag drop out; the Lamport buffer, with neither, also makes one. To stay under a quarter of total step time, the collectives can take at most a third of the step’s HBM bandwidth floor, about 2.4 µs each, a fifth of the mean measured on B300, whose kernel already makes a single trip.

D. Critical TP width.Verifyp*for Rubin at one request, 2²⁰ tokens and a collective latency of 3 µs.

Answer.About 75 GPUs, more than an NVL72 domain.

E. Vera’s break-even pause.Verify both bounds of the break-even pause for Vera’s memory from Table 1. What fraction of tool pauses exceeds each?

Answer.A restore that overlaps decode costs one restore, 19.2 ms, which 86.8% of tool pauses exceed; one that stalls the server costs twelve restores, 0.23 s, which 54.3% exceed (Figure 16).

F. CMX over scale-out.Suppose restores from CMX ran over the tray’s scale-out network instead. What would the restore time and the break-even pause at the stalling bound be?

Answer.If the storage side keeps up, the four KV shards cross the scale-out network in 43 ms, the time of a ConnectX-9 restore, and the break-even pause at the stalling bound falls to 0.52 s.

G. Recomputation cost.FromFigure 12, verify that recomputing a cache beside eleven decoding requests costs about 11.2 prefill-lengths of slot-seconds.

Answer.The recomputing request’s own slot, plus eleven decoding requests that each keep only 7.5% of their rate and so lose the rest of theirs.

H. Half-bandwidth size.From NCCL’s 23.1 µs and 429 GB/s on four B300s, verifyn½. How much would doublingβshorten a 9.2 kB decode all-reduce, and how large must a message be for doublingβto cut its time by a third?

Answer.About 9.9 MB. A decode collective’s transfer is under a thousandth ofα, so doublingβshortens it by under 0.05%; a third is saved atn= 2αβ, about 20 MB.

Data tables for all figures →

## Citation

Cite this post as:

Kumar Krishna Agrawal. A Million-Token Agent on Vera Rubin. Memory and Networks at the Frontier – 2, Blog post, 2026.https://people.eecs.berkeley.edu/~krishna/kernel/memory-networks-2.html

or in BibTeX:

@misc{agrawal2026memory2,
 author = {Kumar Krishna Agrawal},
 title = {A Million-Token Agent on Vera Rubin ({M}emory and {N}etworks at the {F}rontier -- 2)},
 howpublished = {Blog post},
 year = {2026},
 url = {https://people.eecs.berkeley.edu/~krishna/kernel/memory-networks-2.html}
}

## References

1. [1]Anthropic, “Formalizing Fermat’s Last Theorem,” Sep 4, 2026.https://www.anthropic.com/research/formalizing-fermats-last-theorem
2. [2]Anthropic, “Formalizing Fermat’s Last Theorem in Lean: A timeline and selected excerpts from Claude’s reasoning,” companion report, 2026, pp. 1–2, 14.https://assets.claude.com/9e431dff043da6538d99d6c2d231b670aa3da263.pdf
3. [3]Shuze Chen et al., “Prove2Me: An Open Collaborative Platform for Scaling Math Formalization,” arXiv:2608.28433, Aug 28, 2026.https://arxiv.org/abs/2608.28433
4. [4]Swarat Chaudhuri et al., “AlphaProof Code: Verifying Signal’s Security at the Machine-Code Level,” Google DeepMind, Nov 10, 2026.https://google-deepmind.github.io/code-verification/
5. [5]OpenAI, “GPT-6.3 Astra,” model page, OpenAI API documentation, accessed Dec 2026.https://developers.openai.com/api/docs/models/gpt-6.3-astra
6. [6]OpenAI, “Models,” ChatGPT and Codex documentation, accessed Dec 2026.https://learn.chatgpt.com/docs/models
7. [7]Anthropic, “Release notes — Claude Platform Docs,” accessed Dec 2026.https://platform.claude.com/docs/en/release-notes/overview
8. [8]Anthropic, “Context windows — Claude Platform Docs,” accessed Dec 2026.https://platform.claude.com/docs/en/build-with-claude/context-windows
9. [9]Anthropic, “Model configuration — Claude Code Docs,” accessed Dec 2026.https://code.claude.com/docs/en/model-config
10. [10]Koray Kavukcuoglu, “Introducing Gemini 4 Neon,” Google, Nov 18, 2026.https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/
11. [11]Meta, “The Llama 4 herd: The beginning of a new era of natively multimodal AI innovation,” Apr 5, 2025.https://ai.meta.com/blog/llama-4-multimodal-intelligence/
12. [12]DeepSeek-AI, “DeepSeek-V4.1-Flash: Pushing the Limits of KV Cache Compression,” arXiv:2609.19969, 2026 (and DeepSeek-V4.1-Flash configuration,https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash).https://arxiv.org/abs/2609.19969
13. [13]Thinking Machines, “Inkling 2 Small,” model card and configuration file, Hugging Face, 2026.https://huggingface.co/thinkingmachines/Inkling-2-Small
14. [14]Kumar Krishna Agrawal, “Memory and Networks at the Frontier – 1,” Blog post, 2026.https://people.eecs.berkeley.edu/~krishna/kernel/memory-networks-1.html
15. [15]Google Cloud, “Cloud TPU pricing,” accessed Dec 2026.https://cloud.google.com/tpu/pricing
16. [16]Google Cloud documentation, “TPU7x (Ironwood),” accessed Dec 2026.https://docs.cloud.google.com/tpu/docs/tpu7x
17. [17]Xin Cheng et al., “DSpark: Confidence-Scheduled Speculative Decoding with Semi-Autoregressive Generation,” arXiv:2607.05147, Jul 6, 2026.https://arxiv.org/abs/2607.05147
18. [18]Woosuk Kwon et al., “Efficient Memory Management for Large Language Model Serving with PagedAttention,” SOSP 2023 (arXiv:2309.06180).https://arxiv.org/abs/2309.06180
19. [19]Kyle Aubrey and Nick Stam, “Inside NVIDIA Blackwell Ultra: The Chip Powering the AI Factory Era,” NVIDIA Technical Blog, Aug 22, 2025.https://developer.nvidia.com/blog/inside-nvidia-blackwell-ultra-the-chip-powering-the-ai-factory-era/
20. [20]NVIDIA, “NVIDIA HGX Platform,” product page, accessed Dec 2026.https://www.nvidia.com/en-us/data-center/hgx/
21. [21]Kyle Aubrey, “Inside the NVIDIA Vera Rubin Platform: Six New Chips, One AI Supercomputer,” NVIDIA Technical Blog, Jan 5, 2026.https://developer.nvidia.com/blog/inside-the-nvidia-rubin-platform-six-new-chips-one-ai-supercomputer/
22. [22]NVIDIA, “NVIDIA Vera Rubin NVL72,” product page, accessed Dec 2026.https://www.nvidia.com/en-us/data-center/vera-rubin-nvl72/
23. [23]NVIDIA, “System Hardware,” NVIDIA Vera Rubin NVL72 AI Factory reference architecture, accessed Dec 2026.https://docs.nvidia.com/reference-architectures/vera-rubin-nvl72-ai-factory/system-hardware
24. [24]Frans Sijstermans, “Hot Chips Tutorial Part III: RISC-V CPUs in NVIDIA Servers,” NVIDIA, Hot Chips 2026 tutorial, Aug 23, 2026, pp. 13, 15.https://hc2026.hotchips.org/
25. [25]Manas Mandal, Rajballav Dash and Rouslan Dimitrov, “NVIDIA Rubin GPU: Driving the Era of Agentic AI,” NVIDIA, Hot Chips 2026, Aug 24, 2026, pp. 3, 8, 10–12, 15–16.https://hc2026.hotchips.org/#conference-day1
26. [26]Idan Burstein, “NVIDIA BlueField-4 Processor Powers the AI Factory Operating System,” NVIDIA, Hot Chips 2026, Aug 25, 2026, pp. 9, 14–16, 18, 24.https://hc2026.hotchips.org/#conference-day2
27. [27]Jonathon Evans and Polychronis Xekalakis, “NVIDIA Vera CPU,” NVIDIA, Hot Chips 2026, Aug 24, 2026, p. 28.https://hc2026.hotchips.org/#conference-day1
28. [28]Igor Arsovski and Santosh Raghavan, “Think Fast: LPU Accelerator for Heterogeneous Compute,” NVIDIA, Hot Chips 2026, Aug 25, 2026, pp. 6, 11, 20–24, 31, 33–36, 38–42.https://hc2026.hotchips.org/#conference-day2
29. [29]NVIDIA, “NVLink and NVLink Switch,” product page, accessed Dec 2026.https://www.nvidia.com/en-us/data-center/nvlink/
30. [30]Ted Zadouri, Markus Hoehnerbach, Jay Shah, Timmy Liu, Vijay Thakkar and Tri Dao, “FlashAttention-4: Algorithm and Kernel Pipelining Co-Design for Asymmetric Hardware Scaling,” arXiv:2603.05451, 2026, secs. 2.2, 3.1.3.https://arxiv.org/abs/2603.05451
31. [31]Gilad Shainer, “NVIDIA Spectrum-X Ethernet Multiplane Network Architecture,” NVIDIA, Hot Chips 2026, Aug 25, 2026, pp. 4, 14, 16, 18–19, 21, 25.https://hc2026.hotchips.org/#conference-day2
32. [32]Eduardo Alvarez, Jamie Li and Ronil Prasad, “Five Ways NVIDIA Co-Design Maximizes the Value of Every Byte in the AI Factory,” NVIDIA Technical Blog, Nov 5, 2026, secs. 1, 4, 5.https://developer.nvidia.com/blog/five-ways-nvidia-co-design-maximizes-the-value-of-every-byte-in-the-ai-factory/
33. [33]Kyle Aubrey and Farshad Ghodsian, “Inside NVIDIA Groq 3 LPX: The Low-Latency Inference Accelerator for the NVIDIA Vera Rubin Platform,” NVIDIA Technical Blog, Mar 16, 2026.https://developer.nvidia.com/blog/inside-nvidia-groq-3-lpx-the-low-latency-inference-accelerator-for-the-nvidia-vera-rubin-platform
34. [34]Raghu Sreeramaneni, “Evolving Memory Architectures for AI,” Micron, Hot Chips 2026 tutorial, Aug 23, 2026, pp. 7, 9.https://hc2026.hotchips.org/
35. [35]Jaesik Lee, HBM tutorial, SK hynix, Hot Chips 2026 tutorial, Aug 23, 2026, pp. 5–6.https://hc2026.hotchips.org/
36. [36]Samuel Williams, Andrew Waterman and David Patterson, “Roofline: an insightful visual performance model for multicore architectures,” Communications of the ACM 52(4):65–76, 2009.https://doi.org/10.1145/1498765.1498785
37. [37]Jim Gray and Goetz Graefe, “The Five-Minute Rule Ten Years Later, and Other Computer Storage Rules of Thumb,” SIGMOD Record 26(4), 1997 (arXiv:cs/9809005).https://arxiv.org/abs/cs/9809005
38. [38]Raghu Prabhakar, “Dataflow at Scale: the SN50 RDU,” SambaNova, Hot Chips 2026, Aug 25, 2026, p. 11.https://hc2026.hotchips.org/#conference-day2
39. [39]Alan Smith and Maiyuran Subramaniam, “AMD Instinct MI400 Series GPU Architecture,” AMD, Hot Chips 2026, Aug 24, 2026, pp. 4–5, 10, 15, 18.https://hc2026.hotchips.org/#conference-day1
40. [40]Jean-Philippe Fricker, “Rack-Scale Architecture for Wafer Scale Engine,” Cerebras, Hot Chips 2026, Aug 25, 2026, pp. 10, 29.https://hc2026.hotchips.org/#conference-day2
41. [41]Sudeep Bhoja and Aayush Ankit, “Raptor: The First 3D-DRAM Accelerator for Generative Inference,” d-Matrix, Hot Chips 2026 tutorial, Aug 23, 2026, pp. 10–13.https://hc2026.hotchips.org/
42. [42]Richard Ho, Ravi Narayanaswami and Chris Leary, “You Can Just Build Things … Chips,” OpenAI, Hot Chips 2026, Aug 25, 2026, pp. 6, 21, 23, 25–26, 32.https://hc2026.hotchips.org/#conference-day2
43. [43]Srinagesh Loke, Xing Cindy Chen and Jatinder Singh, “Meta’s Custom AI Silicon: From Recommendation to Dual-Mandate with GenAI,” Meta, Hot Chips 2026, Aug 25, 2026, pp. 10, 13, 19.https://hc2026.hotchips.org/#conference-day2
44. [44]Prashant Ranjan, Jackson Peng and Torsten Hoefler, “Maia 200: A Data Center Scale AI Accelerator for Large Scale Inference using Software Defined Dataflow,” Microsoft, Hot Chips 2026, Aug 25, 2026, pp. 13, 26–27, 32–33.https://hc2026.hotchips.org/#conference-day2
45. [45]Moonshot AI, “Kimi-K3.1-Pro,” model card and configuration file, Hugging Face, 2026.https://huggingface.co/moonshotai/Kimi-K3.1-Pro
46. [46]Qwen, “Qwen4-35B-A3B,” model card and configuration file, Hugging Face, 2026.https://huggingface.co/Qwen/Qwen4-35B-A3B
47. [47]Roger Hockney and Michael Berry (eds.), “Public International Benchmarks for Parallel Computers,” PARKBENCH Committee Report-1, Feb 7, 1994, sec. 3.3.1.https://www.netlib.org/parkbench/parkbench.ps
48. [48]NVIDIA, “Memory Fence Functions,” CUDA Programming Guide v13.5, sec. 5.4.4.3, accessed Dec 2026.https://docs.nvidia.com/cuda/cuda-programming-guide/05-appendices/cpp-language-extensions.html#memory-fence-functions
49. [49]Hemal Shah, “Thor Ultra Ethernet NIC for AI and HPC Markets,” Broadcom, Hot Chips 2026, Aug 25, 2026, p. 18.https://hc2026.hotchips.org/#conference-day2
50. [50]NVIDIA, “Parallel Thread Execution ISA Version 9.4,” CUDA Toolkit Documentation (tcgen05.ld, .spcompress, tcgen05.mma.sp, and ex2.approx.f16x2), accessed Dec 2026.https://docs.nvidia.com/cuda/parallel-thread-execution/index.html
51. [51]Dao-AILab, flash-attention repository, FlashAttention-4 kernel configuration, tuning of the software exponential by GPU architecture, commit b4a674a, Dec 2026.https://github.com/Dao-AILab/flash-attention/blob/b4a674a0405241d66756abe10d9e1f455145ae8c/flash_attn/cute/config.py
52. [52]NVIDIA, “CUTLASS 4.8+ Changelog (SM107 / Rubin CuTe and Tensor Memory support),” GitHub repository, accessed Dec 2026.https://github.com/NVIDIA/cutlass/blob/main/CHANGELOG.md
53. [53]NVIDIA, “NVIDIA GB200 NVL72,” product page, accessed Dec 2026.https://www.nvidia.com/en-us/data-center/gb200-nvl72/
54. [54]NVIDIA, “NVIDIA GB300 NVL72,” product page, accessed Dec 2026.https://www.nvidia.com/en-us/data-center/gb300-nvl72/
55. [55]Yinmin Zhong et al., “DistServe: Disaggregating Prefill and Decoding for Goodput-optimized Large Language Model Serving,” OSDI 2024 (arXiv:2401.09670).https://arxiv.org/abs/2401.09670
56. [56]Pratyush Patel et al., “Splitwise: Efficient generative LLM inference using phase splitting,” ISCA 2024 (arXiv:2311.18677).https://arxiv.org/abs/2311.18677
57. [57]NVIDIA, “Components,” NVIDIA HGX AI Factory reference architecture, accessed Dec 2026.https://docs.nvidia.com/reference-architectures/hgx-ai-factory/components
58. [58]Steve Scott, David Riddoch and Krishna Doddapaneni, “System Architecture of the AMD MI400 Series GPU,” AMD, Hot Chips 2026, Aug 24, 2026, pp. 4, 7–9.https://hc2026.hotchips.org/#conference-day1

## Figure data

← Return to the article

### Data for Figure 1

← Return to Figure 1

Selected historical API quotes, USD per million output tokens
Date
Model
Tier
USD
2025-04-14
GPT-4.1
flat
8.00
2025-08-12
Claude Sonnet 4
above 200K
22.50
2026-02-19
Gemini 3.1 Pro Preview
above 200K
18.00
2026-03-05
GPT-5.4
above 272K
22.50
2026-03-13
Claude Sonnet 4.6
flat
15.00
2026-06-30
Claude Sonnet 5
flat
10.00
2026-07-09
GPT-5.6 Terra
above 272K
18.00
2026-09-22
GPT-6 Sol
above 272K
15.00
2026-09-28
Claude Sonnet 5.5
flat
10.00
2026-09-29
GPT-6.1 Sol
above 272K
15.00
2026-11-17
GPT-6.2 Sol
above 272K, 922K max input
15.00
2026-11-18
Gemini 4 Neon
flat
15.00
Estimated cache reads per output token at 2²⁰ tokens, and their peak-bandwidth cost per million output tokens: the models drawn (counting two bytes per element of cache entries, index keys and convolution states, and four per element of recurrent states, unless the model's report, card, configuration or code specifies a narrower format; FP8 index keys would roughly halve the index reads of the other sparse models)
Month and model
GB read
Ironwood, USD
B300, USD
2025-04 · Llama 4 Maverick
52.75
10.7
16.5
2026-04 · DeepSeek-V4-Flash
0.48
0.098
0.15
2026-04 · DeepSeek-V4-Pro
0.71
0.144
0.22
2026-06 · Nemotron 3 Ultra
13.29
2.71
4.15
2026-08 · GLM-5.3-Flash
0.91
0.185
0.28
2026-09 · DeepSeek-V4.1-Flash
0.19
0.039
0.06
2026-10 · MiniMax-M3.1-Flash
16.36
3.33
5.11
2026-10 · Mistral Large 4
6.19
1.26
1.93
2026-11 · Kimi-K3.1-Pro
6.95
1.41
2.17
2026-11 · Inkling 2 Small
34.53
7.03
10.8
2026-11 · Inkling 2 Small with DSpark (estimate)
14.36
2.92
4.48
2026-12 · Qwen4-35B-A3B
0.78
0.158
0.24
The same for the other open-weight models with a million-token window that we checked, all released since December 2025
Month and model
GB read
Ironwood, USD
B300, USD
2025-12 · Nemotron 3 Nano
6.49
1.32
2.03
2026-03 · Nemotron 3 Super
8.76
1.78
2.73
2026-06 · GLM-5.2
5.82
1.18
1.82
2026-06 · MiniMax-M3
21.98
4.47
6.86
2026-07 · Kimi K3
29.44
5.99
9.19
2026-07 · Solar Open 2 250B
51.70
10.5
16.1
2026-10 · Step-5-Preview
1.17
0.24
0.37
2026-11 · ERNIE-5.5-Flash-Preview
0.62
0.125
0.192
2026-11 · Hy4
5.82
1.18
1.82
2026-11 · Hy4-flash
0.85
0.173
0.27
2026-12 · Ling-3.2-flash (a million tokens through YaRN)
11.15
2.27
3.48

← Return to Figure 1

### Data for Figure 2

← Return to Figure 2

Vera Rubin NVL72 and Groq 3 LPX architectural hierarchy and per-GPU one-way conduits
Component or conduit
Configuration
One-way rate per GPU
Where it binds
Rubin GPU · HBM4 (G1)
2 reticle dies (8 GPCs, 224 SMs, NV-HBI); 8 × 36 GB HBM4
19.2 TB/s (19,200 GB/s)
Batched decode ceiling (12 requests)
Rubin SMs (FP8 prefill)
17.5 PFLOPS dense FP8; 16.2 T FP32 exp/s est. (1,080 FLOPs/exp)
Compute units
SFUs bind FP8 prefill (>512 FLOPs/exp)
NVLink 6 spine & switches
9 switch trays × 4 ASICs (28.8 TB/s/tray, 72 GPUs)
1.5 TB/s (1,500 GB/s est.)
In-rack KV transfer (5.8 ms/shard); α latency at 1 req
Vera CPU · LPDDR5X (G2)
2 CPUs/tray, up to 1.5 TB/CPU; NVLink-C2C to 2 GPUs
450 GB/s C2C (600 GB/s DRAM est.)
G2 pause restore (19.2 ms/shard; C2C binds)
ConnectX-9 · Spectrum-X
8 × 800G NICs/tray (4/Vera on PCIe G6 x16 = 256 GB/s)
200 GB/s
Cross-rack KV transfer (43 ms/shard)
BlueField-4 · CMX (G3.5)
1 × 800G DPU/tray dual-homed on Vera PCIe G6 x16 (32 GB/s/GPU)
25 GB/s (est.)
CMX pause restore (345 ms for 4 shards)
Groq 3 LPX rack
256 LP30 chips; 128 GB SRAM/rack (26% per 1M Inkling cache)
NVL72 link unpublished
Evaluated in final section

← Return to Figure 2

### Data for Figure 3

← Return to Figure 3

One HBM stack and one GPU's HBM. B300's values are NVIDIA's or measured; Rubin's capacity and bandwidth are NVIDIA's, and its stack count, data pins, rate per pin and values per stack and per channel are estimates from NVIDIA's figures and the HBM vendors' tables
Quantity
B300
Rubin
Source
Compute dies
2
2
Blackwell Ultra blog; Rubin platform blog; Rubin deck p. 8
NV-HBI
between the dies, 10 TB/s
where the dies meet, and between each die and its I/O; no rate given
Blackwell Ultra blog; Rubin deck p. 8
I/O
NVLink 5; PCIe Gen6 x16; NVLink-C2C
NVLink 6; PCIe Gen6 x16; NVLink-C2C
Blackwell Ultra blog; Rubin deck p. 8
HBM controllers
16 of 512 bits (8,192 bits) in the text; 8 in the diagram
8 on the die diagram
Blackwell Ultra blog; Rubin deck p. 8
HBM stacks
8, 12-high
8, 12-high (estimate: 288 GB / 36 GB)
Blackwell Ultra blog (its update note says 12 stacks; 8 x 1,024 pins match its 8,192); SK hynix pp. 5-6
DRAM dies per stack
12 of 24 Gb
12 of 24 Gb (estimate)
Blackwell Ultra blog (12-Hi); SK hynix pp. 5-6; Micron p. 7
Capacity per stack
36 GB
36 GB (estimate)
SK hynix p. 5; 288 GB / 8
Capacity per GPU
288 GB (275,040 MiB as the measured GPUs report)
288 GB
Blackwell Ultra blog; measured GPUs; NVL72 page
Channels per stack
16
32
Micron p. 7
Data pins per channel
64: 2 pseudo-channels of 32
64: 2 pseudo-channels of 32
Micron pp. 7, 9
Data pins per stack
1,024
2,048
Micron pp. 7, 9; SK hynix p. 5
Data pins per GPU
8,192
16,384 (estimate)
Blackwell Ultra blog (8,192-bit width); Rubin platform blog (HBM4 doubles the interface width); 8 x 2,048
Banks per DRAM die
128
256
Micron p. 9
Bandwidth per GPU
8 TB/s
19.2 TB/s (22 TB/s in NVIDIA's Rubin platform blog)
Blackwell Ultra blog; NVL72 page; Every Byte blog, sec. 1; Rubin platform blog
Bandwidth per stack
1 TB/s
2.4 TB/s, estimate (2.75 TB/s at 22 TB/s)
bandwidth per GPU / 8
Bandwidth per channel
62.5 GB/s
75 GB/s (estimate)
64 data pins x rate per pin (7.81 and 9.38 Gb/s)
Rate per data pin
about 8 Gb/s: 7.8 from NVIDIA's 8 TB/s; the vendors' 8 Gb/s gives 8.19 TB/s
9.4 Gb/s, estimate (10.7 Gb/s at 22 TB/s)
bandwidth x 8 / data pins; Micron p. 7; SK hynix p. 5
Rate per pin, Rubin over B300
1.17 to 1.20 (estimate)
9.38 / 8 and 9.38 / 7.81
A Rubin stack's bandwidth, split
1 TB/s (B300's stack) + 1 TB/s (1,024 more pins at 7.8 Gb/s) + 0.4 TB/s (9.4 against 7.8 Gb/s on 2,048 pins) = 2.4 TB/s (estimate)
data pins x rate per pin
Rate per pin in the vendors' tables
8 Gb/s, SK hynix and Micron HBM3E
8 Gb/s SK hynix; 11 Gb/s Micron nominal HBM4
SK hynix p. 5; Micron p. 7
One GPU's share of one Inkling cache, and the time to read it once at each GPU's peak bandwidth. Each cache is split over four GPUs; the shares are from the model's configuration, at the 10⁶ tokens of the measured prompts and at 2²⁰ tokens, the context of the NVLink and restore estimates. Rubin's times are estimates; no Rubin time was measured
Quantity
B300
Rubin (estimate)
Source
One GPU's share of one cache at 10⁶ tokens
8.23 GB
8.23 GB
model configuration: 32.9 GB / 4
Time to read the share at 10⁶ tokens (8.23 GB) once, at peak bandwidth
1.03 ms
0.43 ms
8.23 GB / 8 and 19.2 TB/s
One GPU's share of one cache at 2²⁰ tokens
8.63 GB
8.63 GB
model configuration: 34.5 GB / 4
Time to read the share at 2²⁰ tokens (8.63 GB) once, at peak bandwidth
1.08 ms
0.45 ms
8.63 GB / 8 and 19.2 TB/s

← Return to Figure 3

### Data for Figure 4

← Return to Figure 4

Memory per device, its bandwidth, its scan time (capacity / bandwidth), and the caches of 1,000,000 tokens (32.9 GB each) that it holds. Vendor specifications.
Device
Memory · rate
Scan time
Caches
WSE-3T wafer (Cerebras, SRAM; Cerebras, Hot Chips 2026, p. 29: a CS-4's totals over its three wafers)
44 GB · 43.2 PB/s
1.02 µs
1.34
LP30 chip (NVIDIA, SRAM; NVIDIA LPX rack, Hot Chips 2026, p. 24, divided by its 256 chips)
500 MB · 156.2 TB/s
3.20 µs
0.0152
Maia 200 SRAM (Microsoft, SRAM; Microsoft, Hot Chips 2026, p. 13)
272 MB · 80 TB/s
3.40 µs
0.00826
Raptor card (d-Matrix, 3D DRAM; d-Matrix, Hot Chips 2026, p. 13)
32 GB · 100 TB/s
320.00 µs
0.972
Rubin (NVIDIA, HBM4; NVIDIA NVL72 page)
288 GB · 19.2 TB/s
15.00 ms
8.74
Jalapeño (OpenAI, HBM4; OpenAI, Hot Chips 2026, p. 32)
216 GiB (231.9 GB) · 15.4 TB/s
15.06 ms
7.04
MI455X (AMD, HBM4; AMD, Hot Chips 2026, p. 5)
432 GB · 23.3 TB/s
18.54 ms
13.1
MTIA 400 (Meta, HBM3E; Meta, Hot Chips 2026, p. 10)
288 GB · 9.4 TB/s
30.64 ms
8.74
Maia 200 (Microsoft, HBM3E; Microsoft, Hot Chips 2026, p. 13)
216 GB · 7 TB/s
30.86 ms
6.56
SN50 (SambaNova, HBM; SambaNova, Hot Chips 2026, p. 11)
64 GB · 1.84 TB/s
34.78 ms
1.94
B300 (NVIDIA, HBM3E; NVIDIA Blackwell Ultra blog)
288 GB · 8 TB/s
36.00 ms
8.74

← Return to Figure 4

### Data for Figure 5

← Return to Figure 5

Inkling 2 Small on 4 B300s (GPUs 0-3): one 10-second window per batch size, prompts of 1,000,000 tokens. Run status: complete: the server admitted 12 requests (request 13 queued, KV pool 63% in use). * marks a median gap more than a tenth above its minimum. Gaps under a tenth of their window's median are tokens that reached the client back to back (one token per chunk, at 5 requests); the step times are requests divided by tokens per second over each window and do not use the gaps.
Requests
Tokens/s, all requests
ms per step
Gaps between tokens, ms: min / median / p90 (count)
KV pool in use
1
209.9
4.76
1.46 / 4.76 / 5.00 (2,098) *
5.2%
2
312.2
6.41
1.75 / 6.41 / 6.65 (3,120) *
10.5%
3
380.4
7.89
3.49 / 7.90 / 8.18 (3,801) *
15.7%
4
425.2
9.41
8.67 / 9.41 / 9.69 (4,248)
21.0%
5
392.0
12.76
0.14 / 12.76 / 13.01 (3,915) *
26.2%
6
452.4
13.26
12.67 / 13.27 / 13.54 (4,518)
31.5%
7
501.9
13.95
13.04 / 13.97 / 14.22 (5,012)
36.7%
8
535.2
14.95
14.36 / 14.94 / 15.24 (5,344)
42.0%
9
488.6
18.42
17.37 / 18.40 / 18.69 (4,878)
47.2%
10
531.9
18.80
17.62 / 18.81 / 19.05 (5,310)
52.5%
11
566.4
19.42
18.81 / 19.43 / 19.71 (5,654)
57.8%
12
588.0
20.41
16.06 / 20.44 / 20.70 (5,868) *
63.0%
Kimi-K3.1-Pro on 8 B300s (GPUs 0-7): one 10-second window per batch size, prompts of 1,000,000 tokens. Run status: complete. * marks a median gap more than a tenth above its minimum. Gaps under a tenth of their window's median are tokens that reached the client back to back (some chunks of more than one token, at 1 request); the step times are requests divided by tokens per second over each window and do not use the gaps.
Requests
Tokens/s, all requests
ms per step
Gaps between tokens, ms: min / median / p90 (count)
KV pool in use
1
90.8
11.01
0.13 / 11.05 / 11.26 (906) *
39.5%
2
151.2
13.23
6.21 / 13.23 / 13.44 (1,510) *
79.0%
DeepSeek-V4.1-Flash on 8 B300s (GPUs 0-7): one 10-second window per batch size, prompts of 1,000,000 tokens. Run status: partial: the sweep reached its time limit after 12 of 16 planned requests; its windows are drawn. * marks a median gap more than a tenth above its minimum. Gaps under a tenth of their window's median are tokens that reached the client back to back (one token per chunk, at 5 requests; some chunks of more than one token, at 2 requests); the step times are requests divided by tokens per second over each window and do not use the gaps.
Requests
Tokens/s, all requests
ms per step
Gaps between tokens, ms: min / median / p90 (count)
KV pool in use
1
247.3
4.04
1.03 / 4.04 / 4.22 (2,472) *
0.7%
2
463.4
4.32
0.01 / 4.32 / 4.50 (4,630) *
1.5%
3
659.1
4.55
0.53 / 4.56 / 4.73 (6,588) *
2.2%
4
836.3
4.78
2.40 / 4.78 / 4.99 (8,360) *
3.0%
5
964.9
5.18
0.48 / 5.18 / 5.39 (9,645) *
3.7%
6
1,126.8
5.33
3.47 / 5.33 / 5.56 (11,262) *
4.5%
7
1,276.0
5.49
3.69 / 5.49 / 5.71 (12,754) *
5.2%
8
1,434.3
5.58
4.82 / 5.58 / 5.79 (14,336) *
6.0%
9
1,559.6
5.77
5.27 / 5.78 / 5.96 (15,588)
6.7%
10
1,695.8
5.90
4.35 / 5.90 / 6.07 (16,950) *
7.5%
11
1,820.8
6.04
1.76 / 6.04 / 6.22 (18,199) *
8.2%
12
1,940.7
6.18
2.49 / 6.19 / 6.37 (19,396) *
9.0%
Qwen4-35B-A3B on 1 B300 (GPU 0, an earlier run): one 10-second window per batch size, prompts of 1,000,000 tokens. Run status: complete. * marks a median gap more than a tenth above its minimum. Gaps under a tenth of their window's median are tokens that reached the client back to back (one token per chunk, at 1, 2, 3 requests); the step times are requests divided by tokens per second over each window and do not use the gaps.
Requests
Tokens/s, all requests
ms per step
Gaps between tokens, ms: min / median / p90 (count)
KV pool in use
1
356.9
2.80
0.03 / 2.78 / 3.32 (3,568) *
12.1%
2
602.7
3.32
0.01 / 3.32 / 3.78 (6,026) *
24.2%
3
697.0
4.30
0.01 / 4.30 / 4.79 (6,967) *
36.3%
4
938.7
4.26
2.45 / 4.25 / 4.81 (9,384) *
48.5%
5
1,017.9
4.91
1.27 / 4.91 / 5.45 (10,175) *
60.7%
6
1,129.1
5.31
2.16 / 5.32 / 5.77 (11,286) *
72.9%
7
1,218.0
5.75
2.32 / 5.75 / 6.28 (12,173) *
85.0%
8
1,370.3
5.84
3.74 / 5.84 / 6.24 (13,696) *
97.3%
Runs: status, windows used / excluded (/ held back), and notes
Run
Status
Windows
Notes
Inkling 2 Small, 4 B300s (GPUs 0-3)
complete: the server admitted 12 requests (request 13 queued, KV pool 63% in use)
12 / 0
–
Inkling 2 Small, 4 B300s (GPUs 4-7)
missing: no file, and the finished run has no record of this step
0 / 0
–
Kimi-K3.1-Pro, 8 B300s (GPUs 0-7)
complete
2 / 0
–
DeepSeek-V4.1-Flash, 8 B300s (GPUs 0-7)
partial: the sweep reached its time limit after 12 of 16 planned requests; its windows are drawn
12 / 0
–
Qwen4-35B-A3B, 1 B300, earlier run
complete
8 / 0
–
Reference values
Quantity
Value
Prompt length
1,000,000 tokens
One request's cache at that length
32.94 GB
Combined HBM bandwidth of 4 B300s
32 TB/s
Ceiling at the prompt length (dashed line)
972 tokens/s
Each GPU's part of one cache at peak bandwidth
1.03 ms
Step time per added request: endpoints / least squares
1.42 / 1.46 ms (R² 0.977, 12 windows)
Largest step increase between consecutive batch sizes
3.47 ms, to 9 requests (median increase 1.00 ms)
Batch sizes at which the rate fell below the previous one
5, 9
One request's step: this sweep / the profiled trace in the text
4.76 / 4.91 ms

← Return to Figure 5

### Data for Figure 6

← Return to Figure 6

Time on GPU 0 across 127 profiled decode steps (* marks a median more than a tenth above its minimum)
Activity
Mean, µs
Share
Min / median / p90, µs
Global attention (every sixth layer's prologue, attention and combine kernels, assigned by layer order)
1,312.6
26.7%
1,304.8 / 1,312.2 / 1,318.0
98 collectives (including fused work) (time on GPU 0 assigned to fused reductions, plain reductions and the logits gather; includes local work and any waiting)
1,174.6
23.9%
1,100.8 / 1,156.6 / 1,199.5
Other work (remaining kernels and copies, including dense projections, normalization and sampling)
662.4
13.5%
655.1 / 662.2 / 666.4
Routed-expert matrix products (grouped expert matrix products)
586.4
11.9%
549.3 / 588.8 / 605.2
Expert routing (named routing, quantization and expert dispatch kernels)
580.4
11.8%
568.7 / 580.4 / 585.8
Window attention (local attention, prologue, combine and cache metadata)
481.8
9.8%
470.9 / 482.0 / 489.5
Gaps (elapsed intervals outside recorded GPU kernels, copies and memory sets)
109.6
2.2%
60.1 / 67.9 / 73.4 *

← Return to Figure 6

### Data for Figure 7

← Return to Figure 7

Latency and bandwidth through the smallest and largest message
Series
α, µs
β, GB/s
n½, MB
NVLink, four GPUs
23.1
429
9.9
NVLink, eight GPUs (not drawn; another server)
26.1
413
10.8
NCCL all-reduce on B300, NVLink, four GPUs, µs (* marks a median more than a tenth above its minimum)
Message per GPU
Runs
Min / median / p90
4 KiB
24
21.8 / 23.1 / 27.2
64 KiB
24
16.7 / 19.6 / 24.5 *
1 MiB
24
20.4 / 22.2 / 25.2
16 MiB
24
97.8 / 103.2 / 106.0
64 MiB
24
187.0 / 190.1 / 191.9
256 MiB
24
677.6 / 682.0 / 687.1
1 GiB
24
2,517.6 / 2,527.0 / 2,541.7
NCCL all-reduce on B300, NVLink, eight GPUs (not drawn in the figure; NCCL's default algorithm, on a different server from the four-GPU series), µs
Message per GPU
Runs
Min / median / p90
4 KiB
20
25.6 / 26.1 / 26.3
64 KiB
20
27.7 / 28.0 / 28.6
1 MiB
20
28.7 / 29.2 / 31.8
16 MiB
20
102.9 / 104.7 / 108.7
64 MiB
20
281.0 / 285.6 / 288.4
256 MiB
20
718.4 / 727.7 / 735.9
1 GiB
20
2,609.6 / 2,627.4 / 2,652.7
Collectives inside Inkling's decode step, µs, including fused local work and waiting (* marks a median more than a tenth above its minimum)
Message
Collectives
Min / median / p90
9.2 kB
12,446
6.1 / 10.1 / 17.8 *
NCCL all-reduce of the smallest message, 4 KiB per GPU, on eight B300 GPUs over NVLink, by NCCL's algorithm, µs. The ring ran on the four-GPU series' server, the other two on another server of the same kind
Algorithm
Server
Runs
Min / median / p90
NCCL's default choice (the eight-GPU series)
another server
20
25.6 / 26.1 / 26.3
Reduced in the NVLink switches (NVLS)
another server
24
28.5 / 28.9 / 29.5
Ring
the four-GPU series' server
24
25.8 / 26.5 / 26.9

← Return to Figure 7

### Data for Figure 8

← Return to Figure 8

The events of one transfer from GPU 0 to GPU 1, with NVIDIA's names for the places (SM GPU 0, Memory GPU 1, SM GPU 1) and, where the slide labels an event, its label. The last column gives each crossing's place in the longest chain of events that wait for one another, which is how the trips on the critical path are counted.
Sequence (source)
Event (label)
From → to
Waits for
One-way NVLink trip
Traditional: barrier + flag (NVIDIA Rubin GPU specification, p. 15)
Data Store
SM GPU 0 → Memory GPU 1
nothing that crosses NVLink
1
Traditional: barrier + flag (NVIDIA Rubin GPU specification, p. 15)
Memory Barrier
SM GPU 0 → Memory GPU 1
nothing that crosses NVLink
1
Traditional: barrier + flag (NVIDIA Rubin GPU specification, p. 15)
Ack
Memory GPU 1 → SM GPU 0
the stores and the memory barrier
2
Traditional: barrier + flag (NVIDIA Rubin GPU specification, p. 15)
Atomic Flag
SM GPU 0 → Memory GPU 1
the acknowledgement, at GPU 0
3
Traditional: barrier + flag (NVIDIA Rubin GPU specification, p. 15)
Poll
SM GPU 1 → Memory GPU 1
none
none, inside GPU 1
Traditional: barrier + flag (NVIDIA Rubin GPU specification, p. 15)
the poll that reads the flag set
Memory GPU 1 → SM GPU 1
the flag, in GPU 1's memory
none, inside GPU 1
Traditional: barrier + flag (NVIDIA Rubin GPU specification, p. 15)
Data Load
Memory GPU 1 → SM GPU 1
the poll that reads the flag set
none, inside GPU 1
Rubin: counted writes (NVIDIA Rubin GPU specification, p. 15)
Data Store
SM GPU 0 → Memory GPU 1
nothing that crosses NVLink
1
Rubin: counted writes (NVIDIA Rubin GPU specification, p. 15)
Counter Update
Memory GPU 1 → Memory GPU 1
the stores
none, inside GPU 1
Rubin: counted writes (NVIDIA Rubin GPU specification, p. 15)
Poll
SM GPU 1 → Memory GPU 1
none
none, inside GPU 1
Rubin: counted writes (NVIDIA Rubin GPU specification, p. 15)
the poll that reads the full count
Memory GPU 1 → SM GPU 1
the counter update
none, inside GPU 1
Rubin: counted writes (NVIDIA Rubin GPU specification, p. 15)
Data Load
Memory GPU 1 → SM GPU 1
the poll that reads the full count
none, inside GPU 1
B300 as measured: Lamport buffer (the measured server's all-reduce code)
the stores
SM GPU 0 → Memory GPU 1
nothing that crosses NVLink
1
B300 as measured: Lamport buffer (the measured server's all-reduce code)
the polls that still find −0
SM GPU 1 → Memory GPU 1
none
none, inside GPU 1
B300 as measured: Lamport buffer (the measured server's all-reduce code)
the poll that finds no −0, which is the load
Memory GPU 1 → SM GPU 1
the stores
none, inside GPU 1
B300 as measured: Lamport buffer (the measured server's all-reduce code)
the reset of used words to −0 by the next call
Memory GPU 1 → Memory GPU 1
the poll that finds no −0, which is the load
off the critical path
One-way trips across NVLink on the critical path, counted along the longest chain of waits. Neither the slide nor the server's code gives the latency of a trip.
Sequence
Trips
Longest chain
Source
Traditional: barrier + flag
at least 3
the stores with the barrier behind them, the ack, the flag
NVIDIA Rubin GPU specification, p. 15
Rubin: counted writes
1
the stores; polls stay inside GPU 1
NVIDIA Rubin GPU specification, p. 15
B300 as measured: Lamport buffer
1
the stores; polls stay inside GPU 1
the measured server's all-reduce code
Collectives in each decode step of the measured server at one request, from the profiled step trace (127 steps).
Collective
Per step
Source
Fused all-reduce (Lamport buffers)
96
measured
One-shot all-reduce (Lamport buffers)
1
measured
All-gather (NCCL ring)
1
measured
All collectives
98
measured

← Return to Figure 8

### Data for Figure 9

← Return to Figure 9

The Vera Rubin NVL72 rack in NVIDIA's Hot Chips 2026 decks
Quantity
Value
Source
Compute trays
18
NVIDIA's Hot Chips 2026 tutorial, p. 13
Order in NVIDIA's rack image, top to bottom (the other units above and below the trays are not drawn)
10 compute trays, 9 switch trays, 8 compute trays
counted in the image, NVIDIA's Hot Chips 2026 tutorial, p. 13
Rubin GPUs and Vera CPUs per compute tray
4 and 2
NVIDIA's Hot Chips 2026 tutorial, p. 13
NVLink 6 switch trays, and switches in each
9, 4
NVIDIA's Hot Chips 2026 tutorial, p. 13
NVLink 6 switches in the rack, each wired to every GPU
36
NVIDIA's Hot Chips 2026 tutorial, p. 13, diagram; NVIDIA's Vera Rubin NVL72 reference architecture
GPUs in one NVLink domain
72
NVIDIA's Rubin talk, Hot Chips 2026, p. 16; NVIDIA's Hot Chips 2026 tutorial, p. 13
NVLink per switch tray
28.8 TB/s
NVIDIA's Hot Chips 2026 tutorial, p. 13
NVLink per GPU, all-to-all, counted in both directions
3.6 TB/s
NVIDIA's Hot Chips 2026 tutorial, p. 13; NVIDIA's Rubin talk, Hot Chips 2026, p. 16; both directions: NVIDIA's platform blog
One switch tray's rate, split evenly among its GPUs
400 GB/s
derived: 28.8 TB/s over 72 GPUs
NVLink per GPU on the NVL72 product page, used in the estimates
3 TB/s
NVIDIA's NVL72 product page
NVLink-C2C, Vera CPU to GPU
900 GB/s CPU to GPU; 1,800 GB/s per Vera
NVIDIA's Hot Chips 2026 tutorial, p. 13; NVIDIA's Vera talk, Hot Chips 2026, p. 28; neither says whether a Vera's two GPUs share it
Each GPU, each way, if the two GPUs split it evenly
450 GB/s (estimate)
1,800 GB/s per Vera over its two GPUs, halved because NVIDIA's platform blog counts NVLink-C2C rates in both directions
NVLink 6 against scale-up over Ethernet: latency; packet rate
3x lower; 10x higher
NVIDIA's Rubin talk, Hot Chips 2026, p. 16, factors against Ethernet; the talk gives no latency in µs
In-network compute
130 TFLOPS
NVIDIA's Rubin talk, Hot Chips 2026, p. 16
Collectives measured on B300 GPUs: the α that critical TP width p* uses, and NCCL's smallest all-reduce (4 KiB) on two, four and eight GPUs, µs
Collective
GPUs
Least / median / 90th percentile
Samples
Run
Inside Inkling's decode step, one request
4
6.1 / 10.1 / 17.8 (mean 12.0; median 1.7× the least)
12,446
measured in the served model
NCCL all-reduce, standalone
2
18.6 / 20.5 / 25.9 (median 1.103× the least)
24
measured; one run for two and four GPUs
NCCL all-reduce, standalone
4
21.8 / 23.1 / 27.2
24
measured; one run for two and four GPUs
NCCL all-reduce, standalone, forced ring
8
25.8 / 26.5 / 26.9
24
measured on the two- and four-GPU server
NCCL all-reduce, standalone, default choice
8
25.6 / 26.1 / 26.3
20
measured in a separate run on another server
Inputs to critical TP width p* = C / (B α)
Input
Value
Source
C: one global layer's cache per request, 2²⁰ tokens
4.29 GB
Inkling 2 Small's configuration: 8 KV heads of 128 dimensions, keys and values in BF16
B: HBM bandwidth per GPU, B300 and Rubin
8 and 19.2 TB/s
NVIDIA Blackwell Ultra specification; NVIDIA NVL72 specification
α: the median collective inside Inkling's decode step
10.1 µs
measured on four B300s, table above
Global attention per layer per decode step on four B300s, one request; its bytes at peak bandwidth
164.1 µs; 134.2 µs
measured: mean over 127 decode steps on GPU 0, including preparation and combine; the bytes at NVIDIA's HBM3E rate
Critical TP width p* per global layer, one global layer's cache against one collective, at the median collective and from the 90th-percentile collective to the fastest. Rubin values are estimates
Case
p*, GPUs
Range, GPUs
Basis
Rubin, one request (estimate)
22
13–37
NVIDIA's HBM4 rate; α measured on four B300s
Rubin, twelve requests (estimate)
266
151–440
NVIDIA's HBM4 rate; α measured on four B300s
B300, one request
53
30–88
NVIDIA's HBM3E rate; α measured on four B300s
B300, twelve requests
638
362–1,056
NVIDIA's HBM3E rate; α measured on four B300s
B300, one request, at the rate global attention ran
65
37–108
global attention measured on four B300s instead of the peak rate; α measured on four B300s
Critical TP width for the whole decode step: one GPU's reads of all eight global layers' caches against all 98 collectives of the step, at the median collective and from the 90th-percentile collective to the fastest. Rubin values are estimates
Case
Width, GPUs
Range, GPUs
Basis
Rubin, one request (estimate)
1.8
1.0–3.0
NVIDIA's HBM4 rate; α measured on four B300s
Rubin, twelve requests (estimate)
22
12–36
NVIDIA's HBM4 rate; α measured on four B300s
B300, one request
4.3
2.5–7.2
NVIDIA's HBM3E rate; α measured on four B300s
B300, twelve requests
52
30–86
NVIDIA's HBM3E rate; α measured on four B300s

← Return to Figure 9

### Data for Figure 10

← Return to Figure 10

Time per decode step at one request, µs, average over the 4 GPUs, mean over 2,130 steps
Waiting, after the experts
Waiting, other collectives
Collective execution
221
92.7
1,071
Spread over steps at one request, µs per step unless marked: min / median / mean / p90 (* where the median exceeds 1.1 times the minimum)
Quantity
Steps
Min / median / mean / p90
Average GPU, waiting, after the experts
2,130
160 / 221 / 221 / 248 *
Average GPU, waiting, all
2,130
232 / 310 / 314 / 346 *
Average GPU, collective execution
2,130
1,005 / 1,067 / 1,071 / 1,098
Decode step, ms (GPU 0, start to start)
2,129
5.23 / 5.30 / 5.31 / 5.33
Each collective at one request, µs: the first GPU's wait (last arrival minus first arrival) and the last GPU's collective execution (last completion minus last arrival), min / median / mean / p90
Collective
Count
First GPU's wait
Last GPU's collective execution
After the embedding
2,130
0.47 / 6.02 / 11.7 / 9.81 *
7.97 / 9.90 / 11.8 / 11.0 *
After attention
102,240
0.15 / 3.60 / 3.73 / 5.17 *
9.63 / 10.9 / 11.1 / 12.3 *
After the experts
102,240
0.05 / 8.24 / 9.16 / 16.3 *
10.7 / 13.4 / 13.8 / 16.5 *
Gather of the logits
2,130
0.22 / 3.57 / 3.71 / 5.39 *
17.2 / 18.4 / 19.1 / 20.4
Checks
Check
Value
Collectives per step, one request
after the embedding 1, after attention 48, after the experts 48, gather of the logits 1
Last arrival to first completion, smallest, one request (0 or more if the clocks agree)
2.62 µs; 0 of 208,740 below zero; by thirds of the window 2.62, 3.23, 4.31 µs
Clock offsets, worst pair, one request: half the shortest round trip; spread of estimates
1.06 µs; 0.13 µs
Residual clock offset, one request: each GPU's median completion minus the four-GPU mean; largest gap between GPUs; mean wait per collective elsewhere than after the experts
+1.65, +0.29, -1.82, -0.10 µs; 3.47 µs; 1.85 µs
Clock drift between the alignments before and after, largest, one request
2.72 ppm
Context at the start of the measured window, tokens, one request
1,000,241
Decode step with stamps and without, median inter-token interval, one request
5.30 ms and 4.76 ms (without: the plain server on the other four GPUs)
Synthetic step at batch 1
excluded: step timeout (rc 137, 240 s)
Synthetic step at batch 16, equal work on every GPU: first GPU's wait, median / p90
1.03 / 1.13 µs
Synthetic step at batch 16: stamp pair with nothing between, median
1.02 µs
Synthetic step at batch 16: added step time per collective with stamps
2.63 µs
Windows not used
16 requests: the stamped server admitted 12 million-token requests and request 13 waited, so no window at 16 was measured

← Return to Figure 10

### Data for Figure 11

← Return to Figure 11

Rates per GPU, the clock behind Rubin's exponential rate, and exponential ridge points
Quantity
Value
Source
B200: dense FP8 and exponentials
5 PFLOP/s and 5 trillion per second
NVIDIA's Blackwell Ultra technical blog, Table 2 (Blackwell column)
B300 chip rates: dense FP8 and exponentials
5 PFLOP/s and 10.7 trillion per second
NVIDIA's Blackwell Ultra technical blog, Table 2, a chip comparison that names no system. Its 5 PFLOP/s of dense FP8 are one GPU's share of a GB300 NVL72, NVIDIA's rack of 72 B300s with Grace CPUs (720 PFLOP/s sparse, dense half; its product page), against 4.5 for a GPU of an HGX B300
B200 and B300: dense BF16
2.5 PFLOP/s, half of dense FP8
NVIDIA's GB200 NVL72 and GB300 NVL72 product pages: 360 PFLOP/s of sparse BF16 per 72 GPUs, half of their 720 of sparse FP8
HGX B300, the server we measured: dense FP8 and BF16
4.5 and 2.25 PFLOP/s per GPU
NVIDIA's HGX product page: 72 and 36 PFLOP/s sparse per eight GPUs, dense half
The B300 server we measured
eight B300 SXM6 GPUs on an x86 host, each limited to 1,100 W, with a maximum SM clock of 2.03 GHz
reported by the server's GPUs
Exponentials per SM per clock: Blackwell (B200); B300; Rubin FP32 and FP16
16; 32; 32 and 64
Blackwell and Rubin: NVIDIA's Rubin technical blog, Table 2; B300: twice Blackwell's (the FlashAttention-4 paper, sec. 2.2)
B300 SMs
148
reported by the profiled B300 (measured); NVIDIA's Blackwell Ultra technical blog: up to 160, varying by SKU
Clock implied by NVIDIA's B300 chip rates
2.26 GHz (estimate)
10.7 trillion exponentials per second over 148 SMs at 32 per SM per clock. Rubin's clock is unpublished; the figure assumes this one for all 224 of Rubin's SMs
Rubin exponentials, FP32 and FP16
16.2 and 32.4 trillion per second (estimate)
32 and 64 per SM per clock on all 224 SMs (NVIDIA's Rubin technical blog) at 2.26 GHz, our assumption
Rubin: dense FP8 and BF16
17.5 and 4 PFLOP/s
NVIDIA's Vera Rubin NVL72 product page
Exponential ridge points, dense FP8: B200, B300, Rubin FP32 and FP16
1,000, 467, 1,080, 540 (Rubin: estimate)
the rates above, in FLOPs per exponential; attention's FLOPs per exponential are 512 at d = 128
Exponential ridge points, dense BF16: B200, B300, Rubin FP32 and FP16
500, 234, 247, 123 (Rubin: estimate)
the rates above
If NVIDIA's B300 rate counts all 160 SMs (the whiskers' ticks)
clock 2.09 GHz; Rubin's exponential ridge points rise 8%, to 1,170 and 584 with dense FP8 (267 and 134 BF16), so its FP32 and FP16 exponentials would bind by 2.28× and 1.14× in FP8, and the FP32 exponentials would take 3.2 s per GPU (estimates)
the same steps with 160 SMs; NVIDIA's Blackwell Ultra technical blog does not say which count its rate uses
If Rubin ran at the 2.03 GHz our B300s report (the whiskers' ends)
Rubin's exponential ridge points 1,200 and 601 with dense FP8 (275 and 137 BF16), so its FP32 and FP16 exponentials would bind by 2.35× and 1.17× in FP8 (estimates)
the same steps at the measured maximum SM clock, below both implied clocks
Our B300s' exponential rate at 2.03 GHz
at most 9.62 trillion per second (estimate)
148 SMs × 32 per clock × 2.03 GHz; for this prefill's exponentials, the 5.0 s floor at our servers' 2.03 GHz, against the 4.5 s floor at B300's rated exponential rate
HGX B300: exponential ridge points, dense FP8 and BF16
468 and 234 (estimate), against 467 and 234 at NVIDIA's B300 chip rates
the HGX B300's matrix rates over the exponential rate above; the choice of B300 system leaves the upper panel unchanged
Each unit's time at peak rate for the attention of a 1,000,000-token prefill, per GPU of four
Chip, matrix precision, scores kept
Tensor cores, QKᵀ + PV
Exponential units
Binds; source
B200, dense FP8, every score kept: attention's 512 FLOPs per exponential against the chip's exponential ridge point of 1,000
2.48 + 2.48 = 4.97 s
9.70 s
SFUs, by 1.95×; NVIDIA's rates
B200, dense BF16, every score kept: attention's 512 FLOPs per exponential against the chip's exponential ridge point of 500
4.97 + 4.97 = 9.93 s
9.70 s
tensor cores, by 1.02×; NVIDIA's rates
B300, dense FP8, every score kept: attention's 512 FLOPs per exponential against the chip's exponential ridge point of 467
2.48 + 2.48 = 4.97 s
4.53 s
tensor cores, by 1.10×; NVIDIA's rates
B300, dense BF16, every score kept: attention's 512 FLOPs per exponential against the chip's exponential ridge point of 234
4.97 + 4.97 = 9.93 s
4.53 s
tensor cores, by 2.2×; NVIDIA's rates
Rubin, FP32 exponentials, dense FP8, every score kept: attention's 512 FLOPs per exponential against the chip's exponential ridge point of 1,080 (estimate)
0.71 + 0.71 = 1.42 s (estimate)
2.99 s (estimate)
SFUs, by 2.1×; estimate
Rubin, FP32 exponentials, dense FP8, 2:4 pruned scores: attention's 768 FLOPs per exponential against the chip's exponential ridge point of 1,080 (estimate)
0.71 + 0.35 = 1.06 s (estimate)
1.50 s (estimate)
SFUs, by 1.41×; estimate
Rubin, FP32 exponentials, dense BF16, every score kept: attention's 512 FLOPs per exponential against the chip's exponential ridge point of 247 (estimate)
3.10 + 3.10 = 6.21 s (estimate)
2.99 s (estimate)
tensor cores, by 2.1×; estimate
Rubin, FP32 exponentials, dense BF16, 2:4 pruned scores: attention's 768 FLOPs per exponential against the chip's exponential ridge point of 247 (estimate)
3.10 + 1.55 = 4.66 s (estimate)
1.50 s (estimate)
tensor cores, by 3.1×; estimate
Rubin, FP16 exponentials, dense FP8, every score kept: attention's 512 FLOPs per exponential against the chip's exponential ridge point of 540 (estimate)
0.71 + 0.71 = 1.42 s (estimate)
1.50 s (estimate)
SFUs, by 1.06×; estimate
Rubin, FP16 exponentials, dense FP8, 2:4 pruned scores: attention's 768 FLOPs per exponential against the chip's exponential ridge point of 540 (estimate)
0.71 + 0.35 = 1.06 s (estimate)
0.75 s (estimate)
tensor cores, by 1.42×; estimate
Rubin, FP16 exponentials, dense BF16, every score kept: attention's 512 FLOPs per exponential against the chip's exponential ridge point of 123 (estimate)
3.10 + 3.10 = 6.21 s (estimate)
1.50 s (estimate)
tensor cores, by 4.1×; estimate
Rubin, FP16 exponentials, dense BF16, 2:4 pruned scores: attention's 768 FLOPs per exponential against the chip's exponential ridge point of 123 (estimate)
3.10 + 1.55 = 4.66 s (estimate)
0.75 s (estimate)
tensor cores, by 6.2×; estimate
The attention of a 1,000,000-token prefill, per GPU of four
Quantity
Value
Source
Scored query-key pairs, per GPU
4.85 × 10¹³
8 global layers × 48 query heads × half of 1,000,000² pairs, plus 40 window layers × 48 heads × 1,000,000 × 1,024, over four GPUs; Inkling 2 Small's configuration
Work per scored pair
f exponentials and 2d(1 + f) matrix FLOPs, 512 per exponential at f = 1 and 768 at f = ½
QKᵀ dense on every pair; PV on the kept scores at the dense rate per FLOP, which at f = ½ applies NVIDIA's 2× for the score-value product (BMM2 on its slide; NVIDIA's Rubin talk, Hot Chips 2026, p. 12) at FP8 and BF16, though the talk shows its 2:4 format for NVFP4 (p. 11). Without the 2×, attention would perform 1,024 per exponential at f = ½, and with FP8 Rubin's FP32 exponentials would bind by 1.06× and its tensor cores, with FP16 exponentials, by 1.90× (estimates)
What the model leaves out
the softmax's maxima, sums and rescaling, and all data movement
this figure's model counts only exponentials and the two matrix products
Where the profiled kernels compute exponentials
on the exponential units, every one
the kernel's exponential emulation is off for this chip, and its compiled B300 code holds only hardware exponentials (inspected)
Matrix precision of the profiled kernels
BF16
the profiled server's logged configuration: BF16 model and cache, no FP8 attention
Attention kernels, GPU 1 to 4
17.21, 16.10, 16.81, 16.10 s
measured: one profiled cold prefill of 1,000,000 tokens in 16,384-token steps on four B300s; the FlashAttention-4 forward and combine kernels of the global and window layers
Their spread: min, median, mean, p90 (n = 4)
16.10, 16.46, 16.56, 17.21 s
measured, as above; the 90th percentile of four is the slowest GPU
Least measured time over the BF16 matrix floor
1.46×, so at least 1.4×
measured, over 11.03 s at the HGX B300's dense BF16 rate, 2.25 PFLOP/s per GPU; over the 9.93 s at NVIDIA's B300 rate in the bars, 1.62×
Least measured time over the exponential floors
3.55×, so at least 3.5×
measured, over the 4.53 s floor at B300's rated exponential rate; over the 5.04 s floor at our servers' 2.03 GHz (148 SMs × 32 per clock, at most 9.62 trillion per second, estimate), 3.19×
What NVIDIA's Rubin talk shows of LDTM.Sparsify
Item
On the slides
Source
Where it acts
between BMM1 (the attention scores, on dense cores) and the SoftMax (scores to weights); BMM2 (weights × V) follows
NVIDIA's Rubin talk, Hot Chips 2026, p. 12
Speed of the sparse stages
SoftMax and BMM2 twice as fast, keeping only the tokens that matter
NVIDIA's claim, p. 12; the figure applies it to PV at FP8 and BF16, our assumption
The sparse format
2:4: K values become K/2 plus 2-bit indices, skipping near zeros; “No change to model and no finetuning for most cases”; shown for NVFP4
NVIDIA's Rubin talk, Hot Chips 2026, p. 11
When it appears
2026, Rubin Adaptive Compression Sparsity (dynamic activation compression), after FP8 weight sparsity in 2023
NVIDIA's Rubin talk, Hot Chips 2026, p. 10
Fractions other than half
not on the slides; the figure offers every score and half
NVIDIA's Rubin talk, Hot Chips 2026, pp. 10–12

← Return to Figure 11

### Data for Figure 12

← Return to Figure 12

Each decoding request's rate before and during the prefill of one 1,000,000-token prompt, on 4 B300 GPUs, tokens per second; the During column runs from the prompt's send to its first token. One run; the prefill with no request decoding took 27.03 s
Requests decoding
Prefill
Before
During
During / before
1
27.31 s
209.9
8.19
3.9%
2
27.48 s
156.1
7.20
4.6%
3
27.48 s
126.8
6.35
5.0%
4
27.58 s
106.3
5.66
5.3%
5
27.69 s
78.4
4.88
6.2%
6
27.73 s
75.4
4.72
6.3%
7
27.79 s
71.7
4.64
6.5%
8
27.83 s
66.9
4.40
6.6%
9
28.00 s
54.3
3.99
7.3%
10
28.06 s
53.2
3.97
7.5%
11
28.08 s
51.5
3.88
7.5%

← Return to Figure 12

### Data for Figure 13

← Return to Figure 13

The KV memory in use before each prompt was sent and its highest 10-s sample while the prompt prefilled, on four B300 GPUs, % of the server's KV memory, from the server's logger; the client's send and first-token times say which samples fall inside each prefill. Each rise is also given in decoding caches, at 5.25 points per decoding request. The logger samples every 10 s, so each peak is a lower bound: the KV memory in use grew until the first token, and the smaller rises belong to the prefills whose last sample fell furthest from it. The logger printed no line while the first prompt prefilled.
Prompt (requests decoding)
Before → highest (samples)
Rise, points (caches)
Last sample to first token
Source
1st (0)
no sample
–
–
measured
2nd (1)
5.2% → 43.4% (3)
38.2 (7.27)
5.05 s
measured
3rd (2)
10.5% → 48.8% (3)
38.3 (7.29)
3.56 s
measured
4th (3)
15.7% → 54.2% (3)
38.5 (7.33)
2.06 s
measured
5th (4)
21.0% → 59.7% (3)
38.7 (7.37)
0.66 s
measured
6th (5)
26.2% → 63.8% (2)
37.6 (7.16)
9.39 s
measured
7th (6)
31.5% → 69.2% (2)
37.7 (7.17)
8.14 s
measured
8th (7)
36.7% → 74.6% (3)
37.9 (7.21)
6.96 s
measured
9th (8)
42.0% → 80.1% (3)
38.1 (7.25)
5.82 s
measured
10th (9)
47.2% → 85.4% (3)
38.2 (7.27)
4.85 s
measured
11th (10)
52.5% → 90.8% (3)
38.3 (7.29)
3.93 s
measured
12th (11)
57.8% → 96.2% (3)
38.4 (7.31)
3.05 s
measured
Generation rate of the decoding requests around each prefill, tokens per second summed over requests: in the 10-s decode window before the prompt was sent (the client's count), and in the logger's 10-s averages that lie wholly inside the prefill. The whole-prefill ratio counts the server's generation counter from the send to the first token, less the margins around them, as the stall figure does. It exceeds the ratio of the wholly-inside averages in every prefill, by the tokens of 0.8 to 1.1 s of decoding at the rate before the send (the excess, in seconds at that rate); the counters do not show where in the prefill that time fell.
Prompt (requests decoding)
Before → wholly inside
Inside / before (whole prefill / before)
Excess, s
Source
2nd (1)
209.9 → 2.8, 1.8
1.1% (3.9%)
0.77
measured
3rd (2)
312.2 → 5.0, 3.4
1.3% (4.6%)
0.90
measured
4th (3)
380.4 → 6.9, 4.8
1.5% (5.0%)
0.95
measured
5th (4)
425.1 → 8.8, 6.0
1.7% (5.3%)
0.99
measured
6th (5)
392.0 → 10.0
2.6% (6.2%)
1.02
measured
7th (6)
452.4 → 11.4
2.5% (6.3%)
1.04
measured
8th (7)
501.9 → 22.4, 12.6
3.5% (6.5%)
0.83
measured
9th (8)
535.2 → 22.4, 14.4
3.4% (6.6%)
0.88
measured
10th (9)
488.6 → 22.5, 15.3
3.9% (7.3%)
0.97
measured
11th (10)
531.9 → 24.0, 17.0
3.9% (7.5%)
1.01
measured
12th (11)
566.4 → 25.3, 17.6
3.8% (7.5%)
1.05
measured
Every line of the server's logger from the first prompt's send to the stop, one each 10 s. Generation is the average over the preceding 10 s; minutes count from the first prompt's send.
Minute
KV in use
Generation, tokens/s
Running / waiting
Source
0.51
5.2%
74.9
1 / 0
measured
0.67
39.5%
175.0
2 / 0, 2nd prefilling
measured
0.84
41.9%
2.8
2 / 0, 2nd prefilling
measured
1.01
43.4%
1.8
2 / 0, 2nd prefilling
measured
1.17
10.5%
164.3
2 / 0
measured
1.34
45.3%
212.6
3 / 0, 3rd prefilling
measured
1.51
47.4%
5.0
3 / 0, 3rd prefilling
measured
1.67
48.8%
3.4
3 / 0, 3rd prefilling
measured
1.84
15.7%
257.2
3 / 0
measured
2.01
50.9%
204.0
4 / 0, 4th prefilling
measured
2.17
52.9%
6.9
4 / 0, 4th prefilling
measured
2.34
54.2%
4.8
4 / 0, 4th prefilling
measured
2.51
21.0%
351.7
4 / 0
measured
2.67
56.5%
168.4
5 / 0, 5th prefilling
measured
2.84
58.4%
8.8
5 / 0, 5th prefilling
measured
3.01
59.7%
6.0
5 / 0, 5th prefilling
measured
3.17
26.2%
378.4
5 / 0
measured
3.34
62.1%
106.0
6 / 0, 6th prefilling
measured
3.51
63.8%
10.0
6 / 0, 6th prefilling
measured
3.67
31.5%
47.8
6 / 0
measured
3.84
31.5%
452.3
6 / 0
measured
4.01
67.6%
66.0
7 / 0, 7th prefilling
measured
4.17
69.2%
11.4
7 / 0, 7th prefilling
measured
4.34
36.7%
115.0
7 / 0
measured
4.51
70.4%
493.5
8 / 0, 8th prefilling
measured
4.67
73.1%
22.4
8 / 0, 8th prefilling
measured
4.84
74.6%
12.6
8 / 0, 8th prefilling
measured
5.01
42.0%
186.2
8 / 0
measured
5.17
76.2%
466.9
9 / 0, 9th prefilling
measured
5.34
78.5%
22.4
9 / 0, 9th prefilling
measured
5.51
80.1%
14.4
9 / 0, 9th prefilling
measured
5.67
47.2%
227.8
9 / 0
measured
5.84
81.8%
376.2
10 / 0, 10th prefilling
measured
6.01
84.0%
22.5
10 / 0, 10th prefilling
measured
6.17
85.4%
15.3
10 / 0, 10th prefilling
measured
6.34
52.5%
297.3
10 / 0
measured
6.51
87.4%
360.0
11 / 0, 11th prefilling
measured
6.67
89.4%
24.0
11 / 0, 11th prefilling
measured
6.84
90.8%
17.0
11 / 0, 11th prefilling
measured
7.01
57.8%
366.9
11 / 0
measured
7.17
92.9%
336.6
12 / 0, 12th prefilling
measured
7.34
94.8%
25.3
12 / 0, 12th prefilling
measured
7.51
96.2%
17.6
12 / 0, 12th prefilling
measured
7.67
63.0%
431.6
12 / 0
measured
7.84
63.1%
586.8
12 / 1, 13th queued
measured
What each B300's HBM held with twelve requests decoding (the bar), per GPU. One request's cache is split over four GPUs, and each GPU holds a quarter of the weights and a share of each cache. Weights, KV memory and runtime are from the server's startup report, the shares from the model's configuration at 10⁶ tokens, and the total from the memory each GPU reports.
What one GPU holds
Size
Share of its HBM
Source
Its quarter of the weights
98.3 GB
34.1%
measured: the startup report, 91.55 GiB; checkpoint 390 GB / 4
Twelve shares, one per decoding request
98.8 GB (12 × 8.23 GB)
34.3%
model configuration, 10⁶ tokens
The same, by the server's counter of KV memory in use
99.6 GB, 63.0% of KV memory
measured: the client's scrape with twelve requests decoding
KV memory not in use
59.2 GB
20.5%
all KV memory less the shares
The same, by the counter, when the thirteenth request queued
36.9 points, 58.4 GB
measured: the client's scrape
All KV memory: the two parts above
158.0 GB (150,672 blocks, 147.14 GiB)
54.8%
measured: the startup report
One point of KV memory
1.58 GB
all KV memory / 100
Shares that would fit in all KV memory, by their bytes
19.2
estimate from measured values
Activations, CUDA graphs and runtime buffers
7.3 GB
measured: the startup report
Left free under the 92% memory cap, or reserved
24.8 GB
the GPU's 275,040 MiB less all of the above
The rest: the two rows above
32.1 GB
11.1%
HBM less the weights and KV memory
HBM, as each GPU reports it
288.4 GB (275,040 MiB); NVIDIA gives 288 GB
100%
measured: the GPUs; Blackwell Ultra blog
Summary
Quantity
Value
Source
The server's KV memory
150,672 blocks, 147.14 GiB per GPU
measured: the server's log
The step in KV memory in use as each request joined, after its first token (12 requests)
5.24 to 5.26 points
measured: the client's scrapes of the server's counter
One decoding request's part of KV memory: the twelve requests' mean when the thirteenth queued
5.25 points
measured: the client's scrape
Rise during a prefill, median and range over eleven prefills (each a lower bound)
38.2 points (37.6 to 38.7); 7.3 caches (7.2 to 7.4)
measured: the server's logger and the client's times
Generation in the 20 logger averages wholly inside a prefill, median
12.0 tokens/s
measured: the server's logger and the client's times
Generation in the 12 decode windows between prefills, median
470.5 tokens/s
measured: the client's windows
The sample nearest a send: 0.8 s after the eighth prompt's
33.7 points above the level before (37.9 at the prefill's highest sample)
measured: the server's logger and the client's times
Growth between later samples inside a prefill, per 10 s, over 20 pairs
1.3 to 2.7 points (median 1.65)
measured: the server's logger and the client's times
The first request's cache, 5.24 points, spread evenly over the median prefill
1.9 points per 10 s
estimate from measured values
KV memory in use at the stop, with the thirteenth request waiting
63.06%
measured: the client's scrape
Room left then
36.9 points
measured: the client's scrape
That level plus the median rise
101.3%
estimate from measured values
Logger stamps behind the true sample times (the stamps keep whole seconds)
0.36 s
measured: the generation counter, 0.345 to 0.381 s from 13 logger lines in the 12 decode windows
Lags that leave every sample inside the same prefill or gap
0.00 to 0.77 s
measured: the sample nearest a send or a first token lies 0.42 s from it

← Return to Figure 13

### Data for Figure 14

← Return to Figure 14

Qwen4-35B-A3B on one B300 (TP1): one cold prefill of 1,000,000 tokens in steps of 16,320. Each column is one step, the mean over the server's GPUs.
Tokens already cached
131K
261K
522K
979K
Exact count
130,560
261,120
522,240
979,200
Whole step, ms
168.2
179.6
217.5
278.2
Whole step per 1,000 tokens, ms
10.31
11.01
13.32
17.05
Index, ms per 1,000 tokens
1.19
2.22
4.33
8.26
Attention, ms per 1,000 tokens
1.66
1.47
1.78
1.65
Linear attention, ms per 1,000 tokens
1.35
1.32
1.28
1.25
Projection and expert matrix products, ms per 1,000 tokens
4.05
4.02
3.93
3.88
Other kernels and gaps, ms per 1,000 tokens
2.06
1.99
2.01
2.01
Qwen4-35B-A3B: the whole request
Quantity
Value
Steps, the last one partial
62
Summed step time per GPU, s, min / median / p90
13.1 / 13.1 / 13.1 (n = 1)
Time to first token with the profiler on, s
13.29
Index, s per GPU (share)
4.19 (32.0%)
Attention, s per GPU (share)
1.60 (12.2%)
of which the global layers, s per GPU (share)
1.60 (12.2%)
Linear attention, s per GPU (share)
1.30 (9.9%)
Projection and expert matrix products, s per GPU (share)
3.97 (30.3%)
Other kernels and gaps, s per GPU (share)
2.04 (15.6%)
Inkling 2 Small on four B300s (TP4): one cold prefill of 1,000,000 tokens in steps of 16,384. Each column is one step, the mean over the server's GPUs.
Tokens already cached
131K
262K
524K
983K
Exact count
131,072
262,144
524,288
983,040
Whole step, ms
220.0
299.7
448.2
712.2
Whole step per 1,000 tokens, ms
13.43
18.29
27.36
43.47
Attention, ms per 1,000 tokens
5.68
10.08
18.58
33.97
Projection and expert matrix products, ms per 1,000 tokens
3.11
3.24
3.33
3.44
Collectives, ms per 1,000 tokens
0.94
1.15
1.57
2.11
Other kernels and gaps, ms per 1,000 tokens
3.69
3.82
3.88
3.95
Step time across GPUs, min / median / p90, ms
220.0 / 220.0 / 220.0 (n = 4)
299.7 / 299.7 / 299.7 (n = 4)
448.2 / 448.2 / 448.2 (n = 4)
712.2 / 712.2 / 712.2 (n = 4)
Inkling 2 Small: the whole request
Quantity
Value
Steps, the last one partial
62
Summed step time per GPU, s, min / median / p90
26.2 / 26.2 / 26.2 (n = 4)
Time to first token with the profiler on, s
27.06
Attention, s per GPU (share)
17.62 (67.2%)
of which the global layers, s per GPU (share)
16.25 (62.0%)
Projection and expert matrix products, s per GPU (share)
3.29 (12.6%)
Collectives, s per GPU (share)
1.45 (5.5%)
Other kernels and gaps, s per GPU (share)
3.86 (14.7%)
Attention kernels that compute the exponentials, s per GPU
16.56
Exponential floor at this length, s per GPU (estimate)
4.53
Those kernels over the floor
3.65
Fused mixes that complete the all-gathers, s per GPU (in other)
1.99
Models not shown
Model
Why
Kimi-K3.1-Pro
left out: its index kernels fell into the class of matrix products
DeepSeek-V4.1-Flash
not measured in this run

← Return to Figure 14

### Data for Figure 15

← Return to Figure 15

Links on each route back into a GPU's HBM: our per-GPU, one-direction estimates beside the NVIDIA figures they come from. Rates are per GPU in one direction with the tray's four GPUs restoring at once, halving rates read as counting both directions and splitting a shared link evenly among its GPUs. The ConnectX-9 estimate only converts NVIDIA's rate per GPU to bytes, since an Ethernet port's rate holds in each direction and each GPU has its own adapters. The margin (×) is a link's rate over the route's binding link's. NVLink 6 and HBM4 take the rates of NVIDIA's NVL72 product page. NVIDIA does not say whether a Vera's two GPUs share NVLink-C2C's rate; if each had all of it, LPDDR5X would bind the route from Vera's memory, and a share would be restored in an estimated 14.4 ms. Sources are NVIDIA's Hot Chips 2026 tutorial and its decks on Vera, BlueField-4 and Spectrum-X, its NVL72 product page, its platform blog and its Vera Rubin NVL72 reference architecture
Route and link
Per GPU, one direction (estimate)
NVIDIA's figure
Source
Another GPU: NVLink 6 port, each end
1,500 GB/s, binds
3 TB/s per GPU, read as both directions; 3.6 TB/s in the Hot Chips tutorial
NVL72 product page; Hot Chips tutorial, p. 13
Another GPU: NVLink 6 switch trays
every GPU's full rate at once
Nine switch trays at 28.8 TB/s each, four switches per tray
Hot Chips tutorial, p. 13
Vera's memory: LPDDR5X, shared by two
600 GB/s, ×1.33
1.5 TB at 1.2 TB/s per Vera
Vera deck, p. 28
Vera's memory: NVLink-C2C, shared by two
450 GB/s, binds
1,800 GB/s per Vera, read as both directions; 900 GB/s CPU to GPU
Vera deck, p. 28; Hot Chips tutorial, p. 13; platform blog
CMX: scale-in link of BlueField-4, shared by four
25 GB/s, binds
800 Gb/s per tray
BlueField-4 deck, p. 15
CMX: PCIe Gen 6 x16 of BlueField-4, shared by four
32 GB/s, ×1.28
256 GB/s per x16 port, read as both directions
BlueField-4 deck, pp. 14, 16, 18; Vera deck, p. 28
CMX: NVLink-C2C, shared by two
450 GB/s, ×18
1,800 GB/s per Vera, read as both directions
Vera deck, p. 28; Hot Chips tutorial, p. 13; platform blog
Another rack: ConnectX-9 ports, two per GPU, each end
200 GB/s, binds
800 Gb/s each; 1.6 Tb/s per GPU, read as each way, as Ethernet rates are
BlueField-4 deck, p. 15; Spectrum-X deck, p. 14
Another rack: PCIe Gen 6 x16, one per adapter, each end
256 GB/s, ×1.28
256 GB/s per x16 port, read as both directions
Vera deck, p. 28; BlueField-4 deck, pp. 16, 18; reference architecture
Another rack: NVLink-C2C, shared by two, each end
450 GB/s, ×2.25
1,800 GB/s per Vera, read as both directions
Vera deck, p. 28; Hot Chips tutorial, p. 13; platform blog
Every route: HBM4 of each GPU
19,200 GB/s, NVIDIA's figure; never binds
288 GB at 19.2 TB/s
NVL72 product page
Restoring one GPU's share of a million-token Inkling cache split over four GPUs, 8.63 GB at 2²⁰ tokens. Vera Rubin times divide the share by the binding link's estimated rate, as if every link ran at its full specified rate with contiguous copies (estimates, lower bounds). B300 rates are measured; a B300 time is measured, or computed at the measured rate where marked
Route
Binding link on Vera Rubin
Vera Rubin (estimate)
B300 (measured)
Another GPU's HBM
NVLink 6 port
1,500 GB/s: 5.8 ms
NVLink 5, 652 GB/s per GPU of 900 specified: 13.2 ms at that rate
Vera's memory (G2)
NVLink-C2C
450 GB/s: 19.2 ms
host memory over PCIe: one share from scattered pages in 186 ms, 46.3 GB/s; contiguous copies to four GPUs at once, 55.0 GB/s each
CMX (G3.5)
BlueField-4's scale-in link, shared by four GPUs
25 GB/s each: four shares 345 ms; one share alone at least 86 ms
no such tier
Another rack
two ConnectX-9 per GPU
200 GB/s: 43 ms
InfiniBand, 76.5 GB/s per GPU of 100 specified (as Ethernet): 113 ms at that rate
The B300 copies behind the counterparts, one direction. The scattered copy of one share ran on a second B300 server
Copy
Bytes per GPU
n
Min / median / 90th percentile
Rate at the median
NVLink, four GPUs to four others at once
1 GiB
16
1.624 / 1.647 / 1.923 ms
652 GB/s per GPU
InfiniBand between two servers, all eight rails at once
1 GiB
16
13.98 / 14.04 / 14.08 ms
76.5 GB/s per GPU
Host DRAM to four GPUs at once over PCIe, contiguous
1 GiB
16
19.44 / 19.54 / 19.63 ms
55.0 GB/s per GPU
Host DRAM to one GPU over PCIe, 8,232 scattered pages of 1 MiB
8.63 GB
5
185.5 / 186.3 / 186.5 ms
46.3 GB/s

← Return to Figure 15

### Data for Figure 16

← Return to Figure 16

Pauses between model calls in our own Claude Code sessions
Pause
Count
Median
Tool pause
69,800
0.31 s
User pause
9,266
134 s
B300 server: restore of one 8.63 GB KV shard per GPU (measured copies, link rates and a prefill). Each pair gives the break-even pause, and the fraction of pauses longer than it, at the stalling bound (a restore stalls all 12 requests) / at the overlapping bound (it overlaps their decode steps)
Tier
Restore
Break-even
Tool pauses longer
User pauses longer
Another GPU's HBM, over NVLink
13.2 ms
158.9 ms / 13.2 ms
62.7% / 94.1%
98.3% / over 99.9%
Another server's GPU, over InfiniBand
112.9 ms
1.35 s / 112.9 ms
29.9% / 69.1%
96.4% / 98.5%
Host memory, over PCIe
186.3 ms
2.24 s / 186.3 ms
23.9% / 58.6%
93.5% / 98.3%
Recompute by prefill
28.08 s
5.2 min, measured stall
0.5%
27.3%
Vera Rubin NVL72: restore of one 8.63 GB KV shard per GPU (estimates from specified link rates). Each pair gives the break-even pause, and the fraction of pauses longer than it, at the stalling bound (a restore stalls all 12 requests) / at the overlapping bound (it overlaps their decode steps)
Tier
Restore
Break-even
Tool pauses longer
User pauses longer
Another GPU's HBM, over NVLink 6
5.8 ms
69.1 ms / 5.8 ms
71.6% / 99.4%
98.9% / over 99.9%
Vera's LPDDR5X, over NVLink-C2C
19.2 ms
230.2 ms / 19.2 ms
54.3% / 86.8%
98.3% / 99.9%
Another rack, over ConnectX-9
43.2 ms
517.9 ms / 43.2 ms
43.7% / 74.6%
98.2% / 99.4%
CMX storage, over the tray's scale-in link
345.3 ms
4.14 s / 345.3 ms
17.6% / 48.7%
91.4% / 98.2%

← Return to Figure 16

### Data for Figure 17

← Return to Figure 17

Gather rate per GPU, one GPU, GB/s, over the timed steps of one run
Method and entry size
Median
Min / mean / p90
Steps
per-entry DMA transfer, 512 B
1.69
1.55 / 1.67 / 1.72
50
per-entry DMA transfer, 2 KiB
6.61
6.3 / 6.64 / 6.88
50
per-entry DMA transfer, 8 KiB (median/min above 1.10 in wall time per step and kernel time on GPU 0)
18.5
18.2 / 19.6 / 23.6
50
per-entry DMA transfer, 32 KiB
37.1
35 / 37.3 / 38.7
50
zero-copy SM reads, 512 B
31.8
31.4 / 31.8 / 31.9
50
zero-copy SM reads, 2 KiB
50.4
50 / 50.4 / 50.5
50
zero-copy SM reads, 8 KiB
50.4
49.7 / 50.3 / 50.5
50
zero-copy SM reads, 32 KiB
50.4
50 / 50.4 / 50.5
50
contiguous bulk DMA, 512 B
54.2
53.7 / 54.2 / 54.3
50
contiguous bulk DMA, 2 KiB
54.3
53.8 / 54.2 / 54.3
50
contiguous bulk DMA, 8 KiB
54.3
53.9 / 54.2 / 54.3
50
contiguous bulk DMA, 32 KiB
54.2
53.9 / 54.2 / 54.3
50
Gather rate per GPU, four GPUs at once, GB/s, over the timed steps of one run
Method and entry size
Median
Min / mean / p90
Steps
per-entry DMA transfer, 512 B
0.393
0.362 / 0.393 / 0.4
50
per-entry DMA transfer, 2 KiB (median/min above 1.10 in rate and kernel time on GPU 1, 3)
1.52
0.964 / 1.51 / 1.54
50
per-entry DMA transfer, 8 KiB (median/min above 1.10 in rate and kernel time on GPU 0, 1, 2, 3)
5.61
2.58 / 5.6 / 5.95
50
per-entry DMA transfer, 32 KiB (median/min above 1.10 in kernel time on GPU 1, 2, 3)
17.5
16.8 / 17.5 / 17.9
50
zero-copy SM reads, 512 B
31.6
31.3 / 31.6 / 31.8
50
zero-copy SM reads, 2 KiB (median/min above 1.10 in rate and wall time per step)
40.3
33.8 / 42.9 / 49
50
zero-copy SM reads, 8 KiB (median/min above 1.10 in rate and wall time per step)
39.9
33.2 / 41.9 / 49
50
zero-copy SM reads, 32 KiB
49.1
47.8 / 49 / 49.5
50
contiguous bulk DMA, 512 B
51
49.3 / 51 / 51.9
50
contiguous bulk DMA, 2 KiB
51.3
49.3 / 51.3 / 52.4
50
contiguous bulk DMA, 8 KiB
51.5
49.4 / 51.6 / 52.8
50
contiguous bulk DMA, 32 KiB
51.5
49.3 / 51.5 / 52.9
50
Gather rate per GPU, eight GPUs as two groups of four, GPUs 0-3, GB/s, over the timed steps of one run
Method and entry size
Median
Min / mean / p90
Steps
per-entry DMA transfer, 512 B (median/min above 1.10 in rate and wall time per step and kernel time on GPU 1, 3)
0.382
0.295 / 0.389 / 0.42
50
per-entry DMA transfer, 2 KiB (median/min above 1.10 in rate)
1.5
1.15 / 1.49 / 1.52
50
per-entry DMA transfer, 8 KiB (median/min above 1.10 in rate and kernel time on GPU 0, 1, 2, 3)
6.06
2.71 / 6.01 / 6.2
50
per-entry DMA transfer, 32 KiB (median/min above 1.10 in rate and kernel time on GPU 1, 2, 3)
17.3
15.3 / 17.2 / 17.8
50
zero-copy SM reads, 512 B (median/min above 1.10 in wall time per step)
28.5
26.3 / 29.3 / 31.5
50
zero-copy SM reads, 2 KiB
48.7
46.8 / 48.6 / 49.2
50
zero-copy SM reads, 8 KiB
49
47.6 / 48.9 / 49.6
50
zero-copy SM reads, 32 KiB
48.8
47.6 / 48.8 / 49.6
50
contiguous bulk DMA, 512 B
50.9
48.2 / 50.9 / 52
50
contiguous bulk DMA, 2 KiB
51.5
50.2 / 51.5 / 52.6
50
contiguous bulk DMA, 8 KiB
51.6
50.1 / 51.5 / 52.4
50
contiguous bulk DMA, 32 KiB
51.5
49.4 / 51.4 / 52.5
50
Gather rate per GPU, eight GPUs as two groups of four, GPUs 4-7, GB/s, over the timed steps of one run
Method and entry size
Median
Min / mean / p90
Steps
per-entry DMA transfer, 512 B (median/min above 1.10 in rate and kernel time on GPU 6)
0.479
0.312 / 0.475 / 0.494
50
per-entry DMA transfer, 2 KiB
1.93
1.89 / 1.93 / 1.96
50
per-entry DMA transfer, 8 KiB (median/min above 1.10 in rate and wall time per step and kernel time on GPU 4, 5, 6, 7)
6.91
2.77 / 6.81 / 7.39
50
per-entry DMA transfer, 32 KiB
20
19.1 / 19.9 / 20.3
50
zero-copy SM reads, 512 B
31.6
31.2 / 31.5 / 31.7
50
zero-copy SM reads, 2 KiB
47.2
44.4 / 47.1 / 48
50
zero-copy SM reads, 8 KiB
48.2
47.2 / 48.2 / 48.9
50
zero-copy SM reads, 32 KiB
48.2
45.7 / 48.1 / 48.8
50
contiguous bulk DMA, 512 B
50
48.7 / 50 / 50.8
50
contiguous bulk DMA, 2 KiB
50.3
47.9 / 50.1 / 51.3
50
contiguous bulk DMA, 8 KiB
50.5
48.5 / 50.6 / 51.5
50
contiguous bulk DMA, 32 KiB
50.6
49.3 / 50.6 / 51.3
50
GPU time per step of each GPU, ms, for zero-copy SM gathers of 2 KiB entries
GPU
Median
Min / mean / p90
Steps
four GPUs at once, GPU 0
0.844
0.826 / 0.848 / 0.863
50
four GPUs at once, GPU 1
0.847
0.827 / 0.85 / 0.859
50
four GPUs at once, GPU 2
0.844
0.829 / 0.848 / 0.859
50
four GPUs at once, GPU 3
0.845
0.83 / 0.849 / 0.864
50
eight GPUs as two groups of four, GPU 0
0.844
0.828 / 0.843 / 0.854
50
eight GPUs as two groups of four, GPU 1
0.842
0.827 / 0.843 / 0.854
50
eight GPUs as two groups of four, GPU 2
0.844
0.83 / 0.844 / 0.853
50
eight GPUs as two groups of four, GPU 3
0.844
0.828 / 0.845 / 0.854
50
eight GPUs as two groups of four, GPU 4
0.872
0.84 / 0.871 / 0.89
50
eight GPUs as two groups of four, GPU 5
0.873
0.844 / 0.872 / 0.89
50
eight GPUs as two groups of four, GPU 6
0.869
0.842 / 0.871 / 0.885
50
eight GPUs as two groups of four, GPU 7
0.872
0.841 / 0.871 / 0.888
50
Requests fed by zero-copy SM gathers of 2 KiB entries, at 15.3 GB/s per request
GPUs gathering
GB/s per GPU
Requests per GPU
one GPU
50.4
3.3
Run conditions, statuses and exclusions
Item
Value
one GPU: status
ok
one GPU, run
1 x NVIDIA B300 SXM6 PC; host buffer 32 GiB on NUMA node 0, GPUs on NUMA node 0; 5 warm-up and 50 timed steps; seed 1; CUDA runtime 13.0, driver 13.0
four GPUs at once: status
ok
four GPUs at once, run
4 x NVIDIA B300 SXM6 PC; host buffer 32 GiB on NUMA node 0, GPUs on NUMA node 0; 5 warm-up and 50 timed steps; seed 1; CUDA runtime 13.0, driver 13.0
eight GPUs as two groups of four: status
ok
eight GPUs as two groups of four, GPUs 0-3
4 x NVIDIA B300 SXM6 PC; host buffer 32 GiB on NUMA node 0, GPUs on NUMA node 0; 5 warm-up and 50 timed steps; seed 1; CUDA runtime 13.0, driver 13.0
eight GPUs as two groups of four, GPUs 4-7
4 x NVIDIA B300 SXM6 PC; host buffer 32 GiB on NUMA node 1, GPUs on NUMA node 1; 5 warm-up and 50 timed steps; seed 1; CUDA runtime 13.0, driver 13.0
eight GPUs as two groups of four: note
two processes with no shared barrier; the two groups' 2048 B in-place cells likely did not overlap: estimated start offset 1.33 s against 0.044 s of timed steps (start-up, warm-up and setup are not recorded)
Note
The gathers ran while a page-cache prewarm read model weights from the network disks at idle I/O priority: inkling (8 threads, done 375 s after the gathers began); kimi (8 threads, done 1774 s after the gathers began)
Note
Four GPUs at once: the GPUs did not start each step together, so a rate per GPU from the group's wall time understates each GPU's own rate, and the text does not use it: in-place 2048 B cell: 40.3 GB/s per GPU from the group's wall time (median; min 33.8, p90 49.0, median/min 1.19) against 49.5-49.7 GB/s per GPU from each GPU's own kernel time; host wall median 1.040 ms against at most 0.847 ms per GPU
Four GPUs gathering at once from one process: each GPU's own rate, the bytes of one step over that GPU's event time, median of 50 steps, GB/s per GPU, against the rate per GPU from the group's wall time (* marks a GPU's median time more than a tenth above its minimum)
Method and entry size
GPU 0 / 1 / 2 / 3, own time
Per GPU, group wall time
per-entry DMA transfer, 512 B
0.8 / 0.4 / 0.4 / 0.4
0.39
per-entry DMA transfer, 2 KiB
3.3 / 1.5 / 1.5 / 1.5 *
1.52
per-entry DMA transfer, 8 KiB
10.9 / 5.8 / 5.9 / 5.8 *
5.61
per-entry DMA transfer, 32 KiB
27.2 / 19.0 / 19.0 / 19.0 *
17.47
zero-copy SM reads, 512 B
32.0 / 32.1 / 32.1 / 32.1
31.63
zero-copy SM reads, 2 KiB
49.7 / 49.5 / 49.7 / 49.7
40.35
zero-copy SM reads, 8 KiB
49.9 / 49.9 / 50.0 / 49.9
39.91
zero-copy SM reads, 32 KiB
50.2 / 50.1 / 50.0 / 50.1
49.08
contiguous bulk DMA, 512 B
52.3 / 52.3 / 52.3 / 52.3
51.04
contiguous bulk DMA, 2 KiB
52.6 / 52.5 / 52.5 / 52.5
51.35
contiguous bulk DMA, 8 KiB
52.8 / 52.6 / 52.6 / 52.7
51.54
contiguous bulk DMA, 32 KiB
52.7 / 52.6 / 52.7 / 52.8
51.55

← Return to Figure 17

### Data for Figure 18

← Return to Figure 18

Memory to hold in LPX SRAM, and the racks it would take at NVIDIA's 128 GB per rack of 256 LP30s (LP30 deck, p. 24). Racks' worth and racks are estimates; racks round up to whole racks. Latency: NVIDIA's one-way latency to reach that much SRAM, from its chart (p. 24)
Memory to hold
Size
Racks' worth
Racks
Latency to the farthest SRAM
One Inkling cache at 1,000,000 tokens, BF16
32.9 GB
0.26
one
0.75 µs to the 64 GB bar, which holds its 66 chips
One B300's HBM
288 GB
2.25
three
1.6 µs
Inkling's weights, the checkpoint as released
390.06 GB
3.05
four
no bar at four racks: 1.6 µs at three, 2.05 µs at five
Four B300s' HBM, the GPUs that served Inkling
1,152 GB
9
nine
2.95 µs
One Vera Rubin NVL72's HBM4
20,736 GB
162
162
beyond the chart, which ends at nine racks
NVIDIA's chart of LPX network latency against the SRAM within reach (Hot Chips 2026, LP30 deck, p. 24), as its bar labels print it; the figure uses the bars at three and nine racks. Chips and racks are derived from NVIDIA's 128 GB for a rack of 256 LP30s
SRAM within reach
Network latency
LP30s
Source
0.5 GB
0 µs
one, its own SRAM
NVIDIA's chart, p. 24
8 GB
0.35 µs
16, one hop of NVIDIA's 350 ns
NVIDIA's chart, p. 24; groups of 16 on p. 22
64 GB
0.75 µs
128 chips, half a rack
NVIDIA's chart, p. 24
128 GB
1.15 µs
256 chips, one rack
NVIDIA's chart, p. 24
384 GB
1.6 µs
768 chips in three racks
NVIDIA's chart, p. 24
640 GB
2.05 µs
1,280 chips in five racks
NVIDIA's chart, p. 24
896 GB
2.5 µs
1,792 chips in seven racks
NVIDIA's chart, p. 24
1,152 GB
2.95 µs
2,304 chips in nine racks
NVIDIA's chart, p. 24
Sources of the memory sizes
Memory
Size
Source
One Inkling cache at 1,000,000 tokens, BF16
32.9 GB
Inkling 2 Small's model card and configuration: eight global and forty sliding-window layers, BF16
Inkling's weights, the checkpoint as released
390.06 GB
the checkpoint's tensors, the vision tower included
One B300's HBM
288 GB
NVIDIA's B300 specification (Blackwell Ultra technical blog)
Four B300s' HBM, the GPUs that served Inkling
1,152 GB
four times 288 GB
One Vera Rubin NVL72's HBM4
20,736 GB
NVIDIA's NVL72 page: 20.7 TB of HBM4, 72 Rubin GPUs of 288 GB (NVIDIA tutorial, p. 13: 18 compute trays of 4)

← Return to Figure 18

### Data for Figure 19

← Return to Figure 19

NVIDIA's three splits between LPX and an NVL72 rack (LP30 talk, Hot Chips 2026, pp. 33-35), and the crossings between the racks for Inkling 2 Small. A crossing is one transfer from one rack to the other
Split
What crosses, in NVIDIA's words
Crossings for Inkling
External drafter (p. 33)
“Draft Tokens”, “One handoff per chunk”; “Rejected Positions”, “For the next chunk” (NVIDIA's chunk: one draft-and-verify step)
two per verification step, token IDs and positions only; none inside Inkling's 48 layers
Attention and FFN (p. 34)
“Intermediates Tokens”, “One handoff per full-attention layer”
16 per token in our reading, two at each of 8 global layers, 9.2 kB each; 18 if sampling ran on NVL72; 96 if all 48 layers' attention ran on NVL72
Prefill and decode (p. 35)
“KV Cache”, “One handoff per turn”
one per turn: 32.9 GB after a cold prefill of a million tokens; after a warm turn, 32.8 kB per new token plus window caches of at most 0.17 GB
What LPX would hold for Inkling 2 Small in our reading of each split, against LPX racks of 128 GB of SRAM, and what stays on NVL72. Rack counts are estimates, rounded up to whole racks; caches are at a million tokens in BF16. NVIDIA's diagrams label LPX's weights, and no cache, as stored in SRAM (pp. 34-35)
Quantity
Value
Source
LPX rack
256 LP30s, 128 GB of SRAM; NVIDIA rates the LP30 in FP8
NVIDIA, LP30 deck, p. 24
Checkpoint, as released
390.06 GB, 3.05 racks' worth: four racks
checkpoint tensors; racks: estimate
Routed experts
376.09 GB: NVFP4 (4-bit, a scale per 16) in 40 layers, FP8 (a scale per 32) in 8
checkpoint tensors and quantization config
Attention, all layers; router; embedding and LM head; vision
9.43; 0.17; 3.71; 0.66 GB, BF16
checkpoint tensors
Experts in FP8 throughout, a scale per 32
605 GB, 4.7 racks' worth
estimate
LPX, external drafter: the small draft model and its cache
not given: NVIDIA names no draft model for Inkling; a draft model's cache also spans the whole context
NVIDIA, LP30 deck, p. 33
NVL72, external drafter: Inkling, the target model, and its cache
390.06 GB of weights, 32.9 GB of cache per request
estimate
LPX, attention and FFN: experts, router, window layers' attention, embedding and LM head
387.8 GB, 3.03 racks' worth: four racks, plus 0.17 GB of window caches per request
estimate
NVL72, attention and FFN: global layers' attention and caches
1.57 GB of weights, 32.8 GB of cache per request
estimate
LPX, attention and FFN with every layer's attention on NVL72 (the switch): experts, router, embedding and LM head
380.0 GB, 2.97 racks' worth: three racks, with no cache
estimate
NVL72, the same: every layer's attention and the whole cache
9.43 GB of weights, 32.9 GB of cache per request
estimate
LPX, prefill and decode: text weights and caches
389.4 GB, 3.04 racks' worth; if caches stay in SRAM, which NVIDIA's diagram does not say, four racks hold at most three of 32.9 GB, and a fourth would take a fifth rack
estimate
NVL72, prefill and decode: its own copy of the weights, for the prefill, and the cache it builds
390.06 GB, the vision tower's 0.66 GB included; 32.9 GB of cache per request
estimate
KV cache at 1,000,000 tokens
32.9 GB, 26% of a rack
Inkling's configuration
Vera Rubin NVL72 rack
72 Rubin GPUs, 288 GB of HBM4 each
NVIDIA, LP30 deck, pp. 33-35; NVIDIA's Vera Rubin NVL72 product page
Time per decode step in the attention-FFN crossings, estimated from B300 measurements with medians throughout. Each crossing is priced as one whole collective at one request with nothing overlapped, a stand-in for a link whose latency NVIDIA has not published; NVIDIA overlaps the transfers with other batches' compute (p. 36). Every mean lies above its 90th percentile, raised by a few slow repetitions
Quantity
Min / median / mean / p90 / max
Source
One crossing: NCCL all-to-all of 4 KiB per GPU, 16 B300 GPUs in two servers over InfiniBand
42.5 / 43.9 / 50.5 / 49.2 / 152.2 µs, 20 repetitions
measured
The same all-to-all at 64 KiB per GPU
44.3 / 45.3 / 47.3 / 47.0 / 82.4 µs, 20 repetitions
measured
One token's hidden state per request, BF16, between the two sizes above
9.2 kB
Inkling's configuration
16 crossings at the median
0.70 ms per step
estimate
96 crossings at the median
4.22 ms per step, 87% of the median step
estimate
Decode step at one request of about 1,040,000 tokens on four B300s, the profiled trace
4.81 / 4.85 / 4.91 / 4.89 / 7.36 ms, 127 steps
measured
NVIDIA's results for GPT-OSS-2T (cached input 400K tokens, new input 4K, output 400), from its chart of throughput per megawatt, normalized to a 1.0X mark, against tokens per second per user (LP30 deck, pp. 39-41). Each page adds one curve and one gain label; where each arrow sits is read from the chart's vector drawing
Split (page)
NVIDIA's label
Where NVIDIA drew it
External drafter (p. 39)
3X throughput per megawatt, at equal tokens per second per user
a vertical arrow at about 1,000 tokens/s per user, where the Vera Rubin curve sits at 0.25 of the 1.0X mark and the drafter's at 0.78; at 500 tokens/s per user the two curves differ by about 1.2×
Attention and FFN (p. 40)
3X tokens per second per user, at equal throughput per megawatt
a horizontal arrow at 0.29 of the 1.0X mark, from about 1,000 to 3,300 tokens/s per user
Prefill and decode (p. 41)
5X tokens per second per user, at equal throughput per megawatt
a horizontal arrow at 0.09 of the 1.0X mark, from about 1,500 to 7,000 tokens/s per user, below the prefill-decode curve, which spans 0.11 to 0.25

← Return to Figure 19

### Data for Figure 20

← Return to Figure 20

What binds each moment of a turn, lane by lane
Moment
What binds
Values and sources
Generate, one request
Rubin: NVLink 6 collectives, if they kept B300's latency, which NVIDIA has not published for NVLink 6 (estimate). B300: global-attention kernels, which read the cache (measured).
Collectives 1.17 ms per step on B300 at about 1,040,000 tokens (measured), against a Rubin GPU's HBM bandwidth floor of 0.70 ms at 2²⁰ tokens (estimate); on B300, global attention 1.31 ms against those collectives (measured). Sources: profiled decode steps; NVIDIA's NVL72 page; section “All-reduce latency and the limits of tensor parallelism”.
Generate, twelve requests
Rubin: HBM4 bandwidth (estimate). B300: HBM3e bandwidth (measured rate).
Decode ceiling 2,332 tokens per second on four Rubin GPUs (estimate); 588 on four B300s (measured), 61% of their decode ceiling of 972. Sources: the decode sweep; NVIDIA's specified HBM bandwidths; section “Faster HBM, fixed capacity, and the decode ceiling”.
Pause for a tool, from Vera's memory
Rubin: NVLink-C2C (estimate). B300: PCIe from host memory (measured).
0.019 s per share (estimate); 0.186 s for a bare copy (measured). Sources: Vera deck, p. 28; NVIDIA tutorial, p. 13; NVIDIA's Rubin platform blog; B300 copies; section “Tool pauses, KV eviction, and CPU memory versus CMX”.
Pause for a tool, from CMX
Rubin: the scale-in link (estimate). B300: no counterpart.
0.35 s for a request's four shares (estimate). Sources: BlueField-4 deck, pp. 15, 24; section “Tool pauses, KV eviction, and CPU memory versus CMX”.
Prefill, FP32 exponentials
Rubin: exponential units (estimate). B300: tensor cores (NVIDIA's B300 chip rates).
1,080 FLOPs per exponential (estimate); B300 467; attention 512. Sources: NVIDIA's NVL72 page and Rubin platform blog; NVIDIA's Blackwell Ultra blog; section “Tensor cores, SFUs, and score pruning in prefill”.
Prefill, FP16 exponentials
Rubin: exponential units (estimate). B300: tensor cores (NVIDIA's B300 chip rates; one exponential rate).
540 FLOPs per exponential (estimate); B300 467; attention 512. Sources: NVIDIA's NVL72 page and Rubin platform blog; NVIDIA's Blackwell Ultra blog; section “Tensor cores, SFUs, and score pruning in prefill”.
KV transfer, inside the rack
Rubin: NVLink 6 (estimate). B300: NVLink 5 (from a measured rate).
5.8 ms per 2²⁰-token KV shard (estimate); 13.2 ms at the measured rate. Sources: NVIDIA's NVL72 page; B300 copies; section “Co-located prefill, disaggregation, and KV transfer”.
KV transfer, to another rack
Rubin: ConnectX-9 (estimate). B300: InfiniBand (from a measured rate).
43 ms per 2²⁰-token KV shard (estimate); 113 ms at the measured rate. A 10⁶-token request's KV shards would take 108 ms at that rate, 0.4% of its 27.0 s prefill (measured). Sources: Spectrum-X deck, p. 14; BlueField-4 deck, pp. 14, 16, 18; B300 copies; section “Co-located prefill, disaggregation, and KV transfer”.
Rows of the figure: rates per GPU in one direction
Row
Rubin, per GPU, and source
B300
Tensor cores
17.5 PFLOPS dense FP8, NVIDIA's figure (NVL72 page)
5 PFLOPS dense FP8 in NVIDIA's B300 chip rates (specified; Blackwell Ultra blog); 4.5 as an HGX B300, the server we measured (HGX page)
Exponential units
16.2 trillion FP32 exponentials per second, our estimate (marked est.): 32 FP32 and 64 FP16 per SM per clock over 224 SMs (Rubin platform blog), at the 2.26 GHz implied by NVIDIA's B300 chip rates (estimate)
10.7 trillion per second in NVIDIA's B300 chip rates (specified; Blackwell Ultra blog)
HBM4 (G1)
19.2 TB/s and 288 GB, NVIDIA's figures (NVL72 page); up to 22 TB/s (Rubin platform blog); G1 (BlueField-4 deck, p. 24)
HBM3e, 8 TB/s (specified; Blackwell Ultra blog)
NVLink 6
1.5 TB/s each way, our estimate (marked est.): NVIDIA's 3 TB/s per GPU (NVL72 page) read as both directions; the decks give 3.6 TB/s per GPU and 28.8 TB/s per switch tray (NVIDIA tutorial, p. 13; Rubin deck, p. 16)
NVLink 5, 652 GB/s (measured)
LPDDR5X (G2)
600 GB/s, our estimate (marked est.): half of one Vera's 1.2 TB/s; 1.5 TB per Vera (Vera deck, p. 28); G2 (BlueField-4 deck, p. 24)
Host DRAM, reached over PCIe (next row)
NVLink-C2C
NVIDIA gives 900 GB/s CPU to GPU (NVIDIA tutorial, p. 13) and 1,800 GB/s per Vera (Vera deck, p. 28); neither says whether a Vera's two GPUs share it. If they split it evenly, counted in both directions as NVIDIA's Rubin platform blog counts NVLink-C2C: 450 GB/s per GPU each way, our estimate (marked est.)
PCIe from host memory, 46.3 GB/s (measured)
ConnectX-9, scale-out
200 GB/s, NVIDIA's 1.6 Tb/s per GPU (Spectrum-X deck, p. 14), over two of a tray's eight 800 Gb/s adapters (BlueField-4 deck, pp. 14, 15, 16, 18)
InfiniBand, 76.5 GB/s (measured)
Scale-in to CMX (G3.5)
25 GB/s, our estimate (marked est.): a tray's 800 Gb/s, through its one BlueField-4, split over its four GPUs (BlueField-4 deck, pp. 14, 15, 24)
None
NVLink 6 collective latency α
Not published by NVIDIA
NVLink 5: 12.0 µs per collective at the mean, 10.1 µs at the median (measured, 12,446 collectives of the profiled decode steps at about 1,040,000 tokens)
LPX's link to the NVL72
No published rate (LP30 deck, pp. 24, 33–35; NVIDIA's LPX blog)
None
G4 storage, Vera CPU rack
No published rate of their own; reached over the scale-in link above (BlueField-4 deck, pp. 9, 24; Rubin deck, p. 3)
None
NVIDIA's five Vera Rubin racks, and where the figure puts them
Rack and role (Rubin deck, p. 3)
Contents in the decks
In the figure
Vera Rubin NVL72: “Foundation Platform”
72 Rubin GPUs and 36 Vera CPUs in 18 compute trays, joined by 9 switch trays of 4 NVLink 6 switches; per tray, eight ConnectX-9 adapters and one BlueField-4 (Rubin deck, p. 16; NVIDIA tutorial, p. 13; BlueField-4 deck, pp. 15, 16, 18)
HBM4, NVLink 6, LPDDR5X, NVLink-C2C, ConnectX-9 and scale-in rows; the collective-latency row
Groq 3 LPX: “Extend Interactivity”
256 LP30 chips, 128 GB of SRAM in all (LP30 deck, p. 24)
The “no published rate” line; the dashed labels of generate and handoff (LP30 deck, pp. 6, 35)
Vera CPU rack: “Tool Calls and Sandboxes”
No figures given; agentic CPUs on the scale-in network (BlueField-4 deck, p. 9)
The “no rate of their own” line, behind the scale-in link; the dashed label of wait for a tool (LP30 deck, p. 6)
Vera BlueField-4 STX: “Context Memory Storage”
Built on Vera CPU and ConnectX-9; 3.2 Tb/s of storage access; holds CMX (G3.5) in our reading (BlueField-4 deck, p. 24)
Scale-in row
Spectrum-6 SPX: “Scale-out Fabric”
Spectrum-X switches; 1.6 Tb/s of scale-out per GPU (Spectrum-X deck, p. 14)
ConnectX-9 row
Places a KV cache can live, as NVIDIA numbers them (BlueField-4 deck, p. 24)
Tier
Memory
NVIDIA's use
In the figure
G1
GPU HBM
Active KV
HBM4 row
G2
System memory
Staging and spillover KV
LPDDR5X row
G3
Local storage
Warm KV reuse
Not drawn; the decks give no figures for it
G3.5
CMX, on the scale-in network
Named only
Scale-in row
G4
Storage on the scale-in network
Cold or shared KV context
The “no rate of their own” line, behind the scale-in link
The B300 server we measured
Link, memory or step
Rate or time, and source
Least / median / 90th percentile
HBM3e
288 GB at 8 TB/s per GPU (specified; Blackwell Ultra blog)
–
Tensor cores and exponential units
NVIDIA's B300 chip rates: 5 PFLOPS dense FP8 and 10.7 trillion exponentials per second (specified; Blackwell Ultra blog). As an HGX B300, the server we measured: 4.5 PFLOPS dense FP8 per GPU (specified; HGX page)
–
NVLink 5, between two GPUs
652 GB/s per GPU in one direction (measured, four pairs at once)
16 copies of 1 GiB: 1.624 / 1.647 / 1.923 ms
PCIe, host memory to one GPU
46.3 GB/s from scattered host pages (measured, one GPU)
5 copies of one 8.63 GB share: 185.5 / 186.3 / 186.5 ms
InfiniBand, between two servers
76.5 GB/s per GPU in one direction (measured, eight rails at once)
16 copies of 1 GiB: 13.98 / 14.04 / 14.08 ms
One-request decode step: global-attention kernels, which read the cache
1.31 ms per step, 27% of it (mean; measured, profiled step trace at about 1,040,000 tokens)
127 steps: 1.30 / 1.31 / 1.32 ms
One-request decode step: 98 collectives
1.17 ms per step, 24% of it (mean; measured, profiled step trace at about 1,040,000 tokens)
127 steps: 1.10 / 1.16 / 1.20 ms

← Return to Figure 20