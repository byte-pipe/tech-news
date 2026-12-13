---
title: GitHub - QuixiAI/nvdriver · GitHub
url: https://github.com/QuixiAI/nvdriver
site_name: hackernews_api
content_file: hackernews_api-github-quixiainvdriver-github
fetched_at: '2026-12-01T08:59:44.176316'
original_url: https://github.com/QuixiAI/nvdriver
author: rreyes1979
date: '2026-11-30'
description: Contribute to QuixiAI/nvdriver development by creating an account on GitHub.
tags:
- hackernews
- trending
---

master
Branches
Tags
Go to file
Code
Open more actions menu

## Latest commit

 

## History

72 Commits
72 Commits

## Folders and files

Name
Name
Last commit message
Last commit date
abi
abi
 
 
analysis
analysis
 
 
docs
docs
 
 
kernel-open
kernel-open
 
 
licenses
licenses
 
 
reports
reports
 
 
src
src
 
 
tests
tests
 
 
tools
tools
 
 
.gitignore
.gitignore
 
 
.step
.step
 
 
AGENTS.md
AGENTS.md
 
 
CLAUDE.md
CLAUDE.md
 
 
Cargo.lock
Cargo.lock
 
 
Cargo.toml
Cargo.toml
 
 
HANDOFF.md
HANDOFF.md
 
 
Makefile
Makefile
 
 
NOTICE.txt
NOTICE.txt
 
 
README.md
README.md
 
 
README.txt
README.txt
 
 
dkms.conf
dkms.conf
 
 
install.sh
install.sh
 
 
rust-toolchain.toml
rust-toolchain.toml
 
 
utils.mk
utils.mk
 
 
version.mk
version.mk
 
 
View all files

## Repository files navigation

# nvdriver

nvdriver(nvidia_rs.ko) is a clean-room, open-source#![no_std]Rust Linux kernel driver for NVIDIA GPUs— built to be a drop-in replacement for NVIDIA's proprietary kernel driver while giving you back full control of the hardware you own. It works out of the box with unmodified NVIDIA userspace (CUDA,PyTorch,cuDNN,NCCL,llama.cpp,nvidia-smi,NVENC/NVDEC) and unmodified stock companion modules (nvidia-uvm.ko,nvidia-modeset.ko,nvidia-drm.ko), without reproducing the artificial software locks NVIDIA ships in its closed driver. That means PCIe & BAR1 P2P across consumer and datacenter GPUs, Resizable BAR1 enabled by default, GPUDirect RDMA, unlocked NVENC sessions, no vGPU/hypervisor/CSP allowlists, and native support for pre-GSP architectures (Maxwell, Pascal, Volta) alongside modern Turing–Blackwell–Rubin GSP-RM GPUs. OnTesla V100 (GV100)cards,nvdriveralso unlocks HBM2 memory clocks to1107 MHz (V100S factory spec, +26.2% memory bandwidth,1,041.7 GB/sper card /8.33 TB/sacross 8× V100)alongside dynamic P0 boost (1290 MHzall-bin stable default /1425 MHzgolden-bin OC,1380 MHzXBAR, and a 1 Hz on-die thermal guard) and live hardwarenvidia-smitelemetry — made possible by the pioneering hardware research ofarikamidotnetandFBR-ROM/FBR-RAM-Downloader.

## Whynvdriver?

* Drop-In Compatibility:Runs unmodifiedlibcuda.so,libnvidia-ml.so,nvidia-smi,libnvidia-encode.so,libnvcuvid.so, PyTorch, cuDNN, NCCL, andllama.cpp— plus unmodified stocknvidia-uvm.koandnvidia-modeset.ko/nvidia-drm.kovia exactCONFIG_MODVERSIONSbridges.
* Unlocks Artificial Software Restrictions:Removes NVIDIA's closed-driver product-tier and chipset gates — enablingPCIe & Dynamic BAR1 P2P(RMDynBar1P2PEnable=1+RMDisableFeatureDisablement=1, including optional PCIe P2P Atomics),Resizable BAR1by default,Native Linuxdma-buf+P2PDMA/ GPUDirect RDMA, unrestrictedNVENCsessions/telemetry,CMP Mining Card Full Compute Unlock(CMP 100-210,170HX,90HX,70HX,50HX,40HX,30HX),Ada Lovelace SM Speed-Select Tensor Unlock(unlock_ada_tensor=1),Unprivileged Hardware Profiling(unpriv_profiling=1default for non-rootncu/nsys/CUPTI),Zero-Reboot Dynamic ECC Toggle(disable_ecc=1), andvGPU / SR-IOVwithout CPUID or GRID licensing timers.
* +26.2% Tesla V100 Memory Bandwidth Out of the Box (1,041.7 GB/s/8.33 TB/son 8× V100):Safely raises GV100 HBM2 clocks from the stock877.5 MHzcap to1107.0 MHz(v100_hbm_ndiv=82, V100S factory spec) with dynamic P0 boost (1290 MHzall-bin stable GPC /1380 MHzXBAR + 1 Hz thermal guard,1425 MHzconfigurable), live runtime-writable sysfs clocks (no module reload), per-partition lock verification, automatic rollback on error, and clean restore on unload — thanks toarikamidotnetandFBR-ROM/FBR-RAM-Downloader.
* Live Hardware Telemetry (nvidia-smi/ NVML + Native Linux/sys/class/hwmon):Exposes per-GPU Linuxhwmonsensors (temp1_input,power1_average,in0_input,gpc_clock_mhz,mem_clock_mhz,gpu_util_pct,mem_util_pctforlm-sensors,btop,nvtop, and Prometheusnode_exporter) alongside NVML/RMAPI telemetry (PROM BIT VBIOS version88.00.80.00.01, hardwareNV_PPWR_PMU_IDLE_COUNTGPU & memory utilization counters0x2080a097/0x20802087, and PMGR I2C INA3221 power probe).
* x86_64 & ARM64 / SBC PCIe Support (ARCH=arm64):Builds for bothx86_64-unknown-noneandaarch64-unknown-none(-C target-feature=-neon,-fp-armv8) with explicit non-coherent DMA cache sync (dma_sync_single_for_cpu/device) for ARM64 PCIe boards (RK3588, Ampere Altra, Apple Silicon Linux).
* Maxwell Through Blackwell & Rubin in One Driver:Supports pre-GSP GPUs (Maxwell, Pascal, Volta) natively in Rust alongside Turing, Ampere, Hopper, Ada Lovelace, Blackwell (620.70.06GSP-RM default,580compat), and Rubin (GR100).
* Built in#![no_std]Rust with Strict Kernel Hygiene:Pure#![no_std]Rust core statically linked into a minimal Linux C shim, passing a10/10kernel ABI audit (zero GOT relocations, zero SIMD/x87, zeromemcpy/memset/memmove, zero unwind sections, every stack frame<= 1,024bytes).
* Verified on Real 8-GPU Hardware:Battle-tested side-by-side against stock NVIDIA580.178.04on8× physical Tesla V100-SXM2-32GB (256 GiB VRAM)— passing 77/77 CUDA Parity Suite checks, 8-GPU PyTorch/NCCLAllReduce(59.71 GB/sBusBW,max_err = 0.0), 8-GPU8.33 TB/sHBM2 STREAM Triad, multi-GPU FP16/FP32 GEMM &llama.cpp, 25.781 Gbps NVLink 2.0, H.264/HEVC NVENC & NVDEC, S3/S4 suspend/resume, and automatic Xid 31 fault recovery with clean module unload.

## Performance vs. Proprietary NVIDIA580.178.04(Tesla V100-SXM2-32GB)

### Single-GPU & 2-GPU NVLink Head-to-Head (Identical VFIO VMs,0000:b2/b3:00.0)

Benchmark

Proprietary 
580.178.04

nvdriver
 (Default)

Delta

PyTorch STREAM Triad
 (768 MiB)

821.85 GB/s

1,041.72 GB/s

+26.8% (>1 TB/s!)

HBM2 D2D Copy
 (512 MiB)

819.01 GB/s

1,013.65 GB/s

+23.8%

FP16 Tensor Core GEMM
 (8192³)

97.69 TFLOPS

107.17 TFLOPS

+9.7%

FP32 GEMM
 (8192³)

14.18 TFLOPS

14.37 TFLOPS

+1.3%

Memory-Bound LayerNorm + GELU

2.612 ms

2.126 ms

1.23× faster

llama.cpp
 Prompt Eval (
pp512
)

31,067 tok/s

34,884 tok/s

+12.3%

Transformer Layer Fwd + Bwd

13.245 ms

12.885 ms

+2.7% faster

CUDA Graph 50-op Replay

76.17 µs

80.20 µs

95.0% parity

PCIe Pinned H2D / D2H
 (256 MiB)

12.39 / 13.16 GB/s

12.40 / 13.16 GB/s

100% parity

2-GPU NVLink 2.0 
NV2
 Bidir / Unidir

94.0 / 48.1 GB/s

96.98 / 48.49 GB/s

+3.2% (25.781 Gbps)

### Bare-Metal 8× Tesla V100-SXM2-32GB (geodd03, 256 GiB VRAM)

Workload

Measured on 
nvidia_rs.ko

8× V100 HBM2 STREAM Triad (
1107 MHz
)

8,334.1 GB/s
 (
8.33 TB/s
)
 aggregate (
1,041.3–1,041.9 GB/s
 per GPU)

8-GPU PyTorch/NCCL 
AllReduce
 (FP16 256 MiB)

59.71 GB/s
 BusBW
 (
34.12 GB/s
 AlgBW, 
max_err = 0.0
)

8-GPU PyTorch DDP Transformer (92.4M, FP16 AMP)

497,072 tok/s
 (
970.8 samples/s
, 
275.4 TFLOPS
 eff., 
0.0e+00
 weight parity)

8-GPU Simultaneous FP16 / FP32 GEMM (
8192³
)

776.14 TFLOPS
 FP16 / 
103.44 TFLOPS
 FP32
 aggregate (
1290 MHz
, 
97.00–97.03 TFLOPS
/GPU; 
106.8 TFLOPS
/GPU @ 
1425 MHz
)

8-GPU Layer-Split 
llama.cpp
 (
-sm layer
, 256 GiB)

30,169.8 tok/s
 
pp512
, 
492.28 tok/s
 
tg128
 across all 8 GPUs

Seedocs/PARITY_AND_UNLOCKS.mdfor the complete 3-way benchmark breakdown (including stock-clock877.5 MHzvs. unlocked1107 MHzHBM2).

## Supported GPUs (At a Glance)

Family

Representative GPUs

Status

Volta (
GV100
)

Tesla V100 PCIe / SXM2 16GB & 32GB, Quadro GV100, Titan V, 
CMP 100-210

Live physical silicon verified (0-diff)
 on 8× V100-SXM2-32GB (with default 
1107 MHz
 HBM2 + dynamic P0 boost + 25.781 Gbps NVLink 2.0)

Maxwell & Pascal

GTX 750–1080 Ti, Titan X, Tesla M40/M60/P4/P40/P100

Native Rust HALs implemented & Unicorn-verified offline
 
(awaiting physical silicon test)

Turing, Ampere, Hopper, Ada, Blackwell, Rubin

RTX 20/30/40/50 series, T4, A100, H100/H200, L40S, B100/B200/GB200, GR100, 
CMP 30HX–170HX

GSP-RM (
620.70.06
 / 
580
) + MMU V2/V3 HALs wired & verified offline
 
(awaiting physical silicon test)

For the full43-chip architecture matrix,verified workload parity table, anddisassembly-backed table of unlocked NVIDIA restrictions, seedocs/PARITY_AND_UNLOCKS.md.

## Quick Start

### Prerequisites

* Linuxx86_64orarm64(aarch64) with kernel headers (/lib/modules/$(uname -r)/build)
* Rust toolchain withx86_64-unknown-none(oraarch64-unknown-nonefor ARM64/SBCs) target
* Existing NVIDIA userspace libraries (libcuda.so,nvidia-smi, etc.)

### Build & Validate

#
 Build nvidia_rs.ko and run the 30-step unit, oracle, QEMU guest & kernel-hygiene gate

sh tools/validate_all.sh

#
 ARM64 / SBC PCIe build (RK3588, Ampere Altra, Apple Silicon Linux)

ARCH=arm64 make modules

#
 Optional: x86_64 Unicorn binary oracles & companion module bridges

python3 tools/mock_gv100_diff.py
make uvm-bridge 
&&
 python3 tools/check_uvm_symbol_conformance.py
make modeset-bridge 
&&
 python3 tools/check_modeset_symbol_conformance.py

### Install & Useful Module Options

Use./install.sh(supports Secure Boot MOK signing) or configure/etc/modprobe.d/nvidia_rs.conf:

options nvidia_rs pci_target=* runtime_engines=1

Key tunable parameters:

* v100_hbm_ndiv=82(default, runtime-writable0644)— GV100 / CMP 100-210 HBM2 clock divider (82=1107 MHzV100S spec / +26.2%,80=1080 MHz/ +23%,78=1053 MHz/ +20%,0= stock877.5 MHz).
* v100_p0_gpc_ndiv=190(default, runtime-writable0644, auto-capped to172/1290 MHzunless Level-3 HS voltage scaling succeeds)— GV100 dynamic P0 boost GPC NAFLL divider; can be updated live via/sys/module/nvidia_rs/parameters/v100_p0_gpc_ndivwithout reloading the module.
* v100_p0_volt_uv=0(default, experimental)— Optional GV100 LOGIC rail voltage target in µV (hard-clamped to[800_000, 1_050_000] µVin<= 25 mVsteps;0keeps VBIOS boot voltage and caps GPC to1290 MHz).
* unlock_ada_tensor=0(opt-in)— Pre-GSP Ada Lovelace (AD10x/ RTX 40-series) SM Speed-Select FP32-accumulate Tensor Core unlock (SS0 = 0x88888888,SS1 = 0x8, PLM-guarded).
* dyn_bar1_p2p=1(default)— Enables Dynamic BAR1 P2P (RMDynBar1P2PEnable=1+RMDisableFeatureDisablement=1+RMForceP2PType=2) in the GSP-RM registry alongsideEnableResizableBar=1.
* unpriv_profiling=1(default)— Allows non-root userspace CUPTI /ncu/nsyshardware performance counters (RMRestrictProfilingToAdminUsers=0).
* disable_ecc=0(opt-in)— Zero-reboot dynamic ECC disable toggle across RMAPI, UVM, and GSP-RM without flashing InfoROM.
* live_pci_irq=1(default)— Enables storm-guarded hardware MSI-X/PCI IRQ servicing across PFIFO, PGRAPH, PMU, THERM, and HUB/MMU (live_pci_irq=0to disable).
* enable_resizable_bar=1(default)— Automatically expands BAR1 to the largest supported ReBAR aperture.
* force_p2p=0x11(default)— Enables PCIe P2P Read+Write (0x211opts into PCIe P2P Atomics).
* gsp_abi=620(default)— Selects GSP-RM620.70.06framing for Turing–Blackwell–Rubin (580for580.178.04compat).
* system_memory_pool_retain_mb=0(default)— Trims cached system-memory pages on client close soMemAvailablestays accurate.

### Live/sys/class/hwmonTelemetry & Runtime Clock Tuning

Every GPU exposes a native Linuxhwmonsensor node (name = nvdriver) readable bylm-sensors,btop,nvtop, and Prometheusnode_exporter, and GV100 clocks can be adjusted live without reloadingnvidia_rs.ko:

#
 Read live per-GPU sensors directly from sysfs (no libnvidia-ml.so required)

for
 
h
 
in
 /sys/class/hwmon/hwmon
*
;
 
do

 [ 
"
$(
cat 
"
$h
/name
"
 
2>
/dev/null
)
"
 
=
 
"
nvdriver
"
 ] 
&&
 \
 
echo
 
"
$h
: 
$((
 $(cat 
$h
/
temp
1
_input)
/
1000
 
))
C 
$((
 $(cat 
$h
/
power
1
_average)
/
1000000
 
))
W gpc=
$(
cat 
$h
/gpc_clock_mhz
)
MHz mem=
$(
cat 
$h
/mem_clock_mhz
)
MHz util=
$(
cat 
$h
/gpu_util_pct
)
%
"

done

#
 Dynamically tune GV100 GPC NAFLL clock live (takes effect within 1 s, no reload)

echo
 160 
|
 sudo tee /sys/module/nvidia_rs/parameters/v100_p0_gpc_ndiv 
#
 1200 MHz

echo
 172 
|
 sudo tee /sys/module/nvidia_rs/parameters/v100_p0_gpc_ndiv 
#
 1290 MHz

### Safe Live Testing in a Disposable VFIO VM

#
 Single-GPU CUDA Parity Suite v19 on a VFIO-bound Tesla V100

sudo python3 tools/vm/run_vfio_guest.py --bdf 0000:b3:00.0 --driver rust

## 580.178.04Subsystem Parity & Kernel Module Suite

nvdriverships4 standalone Linux kernel modules(nvidia_rs.kowith integrated UVM,nvidia_rs_modeset.ko,nvidia_rs_drm.ko, andnvidia_rs_peermem.ko) with100% Linux UVM ioctl parity (73/73),2,096/2,096 RM controls dispatched, and899 passing Rust unit/oracle tests:

Domain

Ported Subsystems (
src/nvidia/src/
 & 
kernel-open/
)

Compute, Scheduling & Sync

CILP
 / 
GFXP
 preemption (
cilp_preempt.rs
), Persisting L2 
EVICT_LAST
 (
l2_cache.rs
), Explicit Sync 
dma_fence
 timelines 
0x00da
 (
sync_timeline.rs
), NVIDIA MPS (
UVM_REGISTER_MPS_*
), Async CE VRAM/ECC Scrubber (
mem_scrub.rs
)

Memory, UVM & P2P

100% Linux UVM ioctls (
73/73
), Linux HMM / SVA-ATS (
uvm/hmm.rs
), Thrashing/Prefetch heuristics (
uvm/perf_heuristics.rs
), Access Counter Notify Buffer 
0xc365
, Native 
dma-buf
 P2PDMA (
NV_ESC_EXPORT_TO_DMABUF_FD
), 
nvidia_rs_peermem.ko

Telemetry, Debug & Reliability

HWPM (
0x90cc
/
0xb0cc
/
0xb1cc
/
0xb2cc
) & 
cuda-gdb
 (
0x83de
/
0x83df
) + 13 
UVM_TOOLS_*
 ioctls, SPI/PROM InfoROM (
inforom_spi.rs
), ECC Poison Xid 94/95 containment (
ecc_poison.rs
), RC Watchdog (
rc_watchdog.rs
), FECS Ctxsw Timeout Dump (
ctxsw_dump.rs
), GSP CrashCat decoder (
crashcat.rs
), stock 
NVRM: Xid
 logs, full 
/proc/driver/nvidia/
 tree

Power, Thermals & Interconnect

Full PMU task stack 
VFE→THERM→VOLT→CLK→PMGR→PERF
 (
pmu_task_stack.rs
), LPWR 
GR-PG
/
MSCG
/
ELPG
 (
lpwr_pg.rs
), RTD3 & S3 VRAM preservation (
rtd3_pm.rs
), Fan 2.0/3.0 PWM (
fan_cooler.rs
), PCIe Gen1–5 & ASPM (
pcie_bif.rs
), NVLink 2.0 telemetry (
nvlink_telemetry.rs
), NVLink-C2C (
nvlink_c2c.rs
), NVSwitch/NVLS Multicast 
0x00fd
 (
nvls_multicast.rs
)

Display, Media & Datacenter

nvidia_rs_drm.ko
 (GEM/PRIME/KMS 
/dev/dri/renderD*
), 
nvidia_rs_modeset.ko
 (
/dev/nvidia-rs-modeset
), EDID/vblank (
display_kms.rs
), DP AUX/DPCD (
dp_aux.rs
), VRR/G-Sync (
vrr_gsync.rs
), HDCP 1.x/2.2 (
hdcp.rs
), ACPI NBCI mux (
acpi_nbci.rs
), Video Falcons 
NVDEC
/
NVENC
/
SEC2
 (
video_falcon.rs
), 
OFA
/
NVJPG
 (
ofa_nvjpg.rs
), MIG 
0xc637
/
0xc638
 & IMEX (
mig_fabric.rs
), SR-IOV/vGPU 
0xa080
–
0xa084
 (
sriov_vgpu.rs
), Live GSP-RM queue/LIBOS/CC (
gsp_live.rs
)

## Documentation & Deep Dives

* docs/PARITY_AND_UNLOCKS.md— Full 43-GPU architecture matrix, verified workload & digest parity table, and complete NVIDIA artificial-restrictions unlock reference.
* docs/blog-nvidia-artificial-restrictions.md— Deep-dive write-up on the software locks discovered in NVIDIA's closed driver.
* reports/nvidia-580-artificial-restrictions-rea.md— Full reverse-engineering notes, disassembly,.rodatatables, and struct offsets.
* HANDOFF.md— Detailed engineering log and verified artifact digests.

## Repository Layout

.
├── src/nvidia/
│ ├── abi/ # Stable C/Rust ABI definitions (nv_rs_abi)
│ ├── src/ # Core #![no_std] Rust driver (nv_rs_core): gpu, mmu, fifo, rmapi, uvm
│ └── kernel/ # Linux kernel FFI & live GV100/GSP bring-up (nv_rs_kernel)
├── kernel-open/
│ ├── nvidia/ # Minimal Linux PCI/chardev/DMA/hwmon/dmabuf C shim -> nvidia_rs.ko
│ ├── nvidia-modeset/ # Standalone /dev/nvidia-rs-modeset module -> nvidia_rs_modeset.ko
│ ├── nvidia-drm/ # Standalone Linux DRM GEM/PRIME/KMS module -> nvidia_rs_drm.ko
│ ├── nvidia-peermem/ # Standalone GPUDirect RDMA peermem bridge -> nvidia_rs_peermem.ko
│ ├── uvm_bridge/ # 76-symbol CONFIG_MODVERSIONS bridge -> nvidia_rs_uvm_bridge.ko
│ └── modeset_bridge/ # nvidia_get_rm_ops bridge -> nvidia_rs_modeset_bridge.ko
├── docs/ # Parity/unlock tables & technical write-ups
├── tools/ # Validation gate, Unicorn binary oracles, VFIO VM harness & parity suites
├── dkms.conf # DKMS packaging for automatic rebuilds across kernel upgrades
└── install.sh # Installer with Secure Boot MOK signing support

## Known Limitations & Roadmap

* GV100 Dynamic V/F Above 1290 MHz:RaisingNV_THERM_VID0_PWM_1(0x20344, Priv Level 3) above VBIOS boot voltage (~0.72 V) for1425–1530 MHzacross all silicon bins requires full PMUVFE+THERM+CLK+VOLTprerequisite bring-up. Until complete,nvidia_rs.kosafely caps GPC to1290 MHzby default whenever voltage scaling is inactive.
* Non-Volta & Display-Attached Silicon:Maxwell, Pascal, and Turing–Blackwell–Rubin GSP-RM/Display HALs are implemented and verified offline (119/119mock_gv100_diff.py+19/19oracle_gsp_620.py), but have not yet been validated on physical non-Volta or display-attached GPUs.
* Discrete PCIe GPUs Only (x86_64 & ARM64):Tegra integrated SoCs (Jetson Orin / Thor) are not supported.

## Credits & Acknowledgments

* arikamidotnet&FBR-ROM/FBR-RAM-Downloader(MIT): Live GV100 / Tesla V100 HBM2 memory-clock unlock (0x98BC98multicast HBMPLL coefficient programming,PMC_BOOT_0canary, PRI-ring write-only safety window, 16-partition lock + readback verification, and 36-bit hardware DRAM cycle-counter metering), along with the upstream research it credits (cmpunlocker,170tune,CMP100-210).
* Zagitta/gpu-unlock&JustAResearcher/gpu-unlock-ada: Ada Lovelace (AD10x) pre-GSP SM Speed-Select (SS0/SS1) FP32-accumulate Tensor Core unlock research.
* Cinderella-Man/geforce-dynbar1-p2p&tinygrad/open-gpu-kernel-modules: Consumer GeForce Dynamic BAR1 P2P (RMDynBar1P2PEnable) & P2P unlock research.
* us4us/nvidia-open-gpu-kernel-modules&scottjg/nvidia-armsbc: Mainline Linuxdma-buf/ P2PDMA export and non-coherent ARM64 SBC PCIe support inspiration.