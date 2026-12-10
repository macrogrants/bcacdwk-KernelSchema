# H100-SXM 硬件与适用口径

旧 SXM 规格将 FP32 CUDA Core 列作 67.0 TFLOPS，将 TF32 matrix 列作 494.7 TFLOPS dense、989.4 TFLOPS sparse。计算利用率时先核执行单元与稀疏列。[FP32 CUDA](#v-156a5b60574c) · [TF32 Tensor](#v-8174845f98e5) [Wiki 入口](../../README.md)

<a id="compute"></a>

### 执行单元与算术精度

**历史规格**

**H100-SXM**

| 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- |
| <a id="v-7b14065b2d66"></a>FP64 (Tensor Core) | Peak TFLOPS = 33.5 TFLOPS；With Sparsity = 原列 — | NVIDIA H100 SXM (sm_90, Hopper)；Scientific computing · [hardware_specs_hopper.md L21](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md?plain=1#L21) · [FP64 dense，tensor-core，hopper, hopper, sm_90, 9.0，hopper.json L20](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/hopper/hopper.json#L20-L20) |
| <a id="v-156a5b60574c"></a>FP32 (CUDA Core) | Peak TFLOPS = 67.0 TFLOPS；With Sparsity = 原列 — | NVIDIA H100 SXM (sm_90, Hopper)；General-purpose computing · [hardware_specs_hopper.md L23](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md?plain=1#L23) · [FP32 dense，cuda-core，hopper, hopper, sm_90, 9.0，hopper.json L37](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/hopper/hopper.json#L37-L37) |

<a id="execution-limits"></a>

### 执行资源与启动上限

**固定实验或项目说明**

原件：[hadamard_roofline_analysis.md L49](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/hadamard_roofline_analysis.md?plain=1#L49)

原卡、方法及输入：H100 SXM · 作者 roofline 模型；decimal bandwidth，SMEM 局部 roof=128 B/clk/SM · L26–53；保留 · 模型输入或推算；非本表实测。

| 原操作、字段或问题 | 数值、原单位或判断 |
| --- | --- |
| <a id="v-5f7b535b6647"></a>SMs | 132 SM count |
| <a id="v-f44a583416c0"></a>clock | 1.83 GHz |
| <a id="v-8ebe45991baf"></a>GMEM BW | 3.35 TB/s |
| <a id="v-e46e9c3b5865"></a>GMEM B/clk/SM | 13.87 B/clk/SM |

<details>
<summary>历史规格</summary>

| 板型或原架构 | 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- | --- |
| <a id="v-b075bc2aca1d"></a>H100-SXM | Streaming Multiprocessors (SMs) | Value = 132 | NVIDIA H100 SXM (sm_90, Hopper) / Compute Units · [hardware_specs_hopper.md L40](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md?plain=1#L40) |
| <a id="v-af60f6a56a96"></a>H100-SXM | CUDA Cores | Value = 16,896 | NVIDIA H100 SXM (sm_90, Hopper) / Compute Units · [hardware_specs_hopper.md L41](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md?plain=1#L41) |
| <a id="v-75561ce4ca0c"></a>H100-SXM | Tensor Cores (4th gen) | Value = 528 | NVIDIA H100 SXM (sm_90, Hopper) / Compute Units · [hardware_specs_hopper.md L42](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md?plain=1#L42) |
| <a id="v-47a815059543"></a>H100-SXM | Peak Clock | Value = 1,830 MHz | NVIDIA H100 SXM (sm_90, Hopper) / Compute Units · [hardware_specs_hopper.md L43](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md?plain=1#L43) |
| <a id="v-b8704af033b9"></a>H100-SXM | Registers per SM | Value = 65,536 × 32-bit | NVIDIA H100 SXM (sm_90, Hopper) / Compute Units · [hardware_specs_hopper.md L44](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md?plain=1#L44) |
| <a id="v-a705ba25f44c"></a>H100-SXM | Max Registers per Thread | Value = 255 | NVIDIA H100 SXM (sm_90, Hopper) / Compute Units · [hardware_specs_hopper.md L45](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md?plain=1#L45) |
| <a id="v-a0873cdec9a0"></a>Hopper / SM90 | Warp Size | Value = 32 threads | Hopper Architecture Key Parameters (sm_90) / Execution Units；32 threads per warp (AMD uses 64) · [hardware_specs_hopper.md L119](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md?plain=1#L119) |
| <a id="v-3c006c6b8dee"></a>Hopper / SM90 | Warp Groups | Value = 4 warps = 1 warp group | Hopper Architecture Key Parameters (sm_90) / Execution Units；wgmma executes at warp group granularity · [hardware_specs_hopper.md L120](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md?plain=1#L120) |
| <a id="v-cf6bd012ba2d"></a>Hopper / SM90 | Max Threads per SM | Value = 2,048 | Hopper Architecture Key Parameters (sm_90) / Execution Units；Maximum concurrent threads · [hardware_specs_hopper.md L121](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md?plain=1#L121) |
| <a id="v-bd74ec349ff5"></a>Hopper / SM90 | Max Blocks per SM | Value = 32 | Hopper Architecture Key Parameters (sm_90) / Execution Units；Maximum concurrent blocks · [hardware_specs_hopper.md L122](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md?plain=1#L122) |
| <a id="v-2dd623dab1a8"></a>Hopper / SM90 | Max Warps per SM | Value = 64 | Hopper Architecture Key Parameters (sm_90) / Execution Units；Maximum concurrent warps · [hardware_specs_hopper.md L123](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md?plain=1#L123) |
| <a id="v-73c634500ca3"></a>Hopper / SM90 | Max Registers per Thread | Value = 255 | Hopper Architecture Key Parameters (sm_90) / Execution Units；Register spill threshold · [hardware_specs_hopper.md L124](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md?plain=1#L124) |
| <a id="v-cd1bf3142999"></a>Hopper / SM90 | Registers | Size = 255 × 32-bit per thread, 65536 per SM bit, thread；Bandwidth / Latency = Fastest Bandwidth / Latency | Hopper Architecture Key Parameters (sm_90) / Memory Hierarchy；Optimal when no spill · [hardware_specs_hopper.md L130](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md?plain=1#L130) |
| <a id="v-cf4b2cd00e4a"></a>Hopper / SM90 | Default | Shared Memory = 48 KB；L1 Cache = 208 KB | Hopper Architecture Key Parameters (sm_90) / Shared Memory Configuration · [hardware_specs_hopper.md L142](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md?plain=1#L142) |
| <a id="v-d74b4114b790"></a>Hopper / SM90 | Medium | Shared Memory = 100 KB；L1 Cache = 156 KB | Hopper Architecture Key Parameters (sm_90) / Shared Memory Configuration · [hardware_specs_hopper.md L143](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md?plain=1#L143) |
| <a id="v-2ec9cb13215f"></a>Hopper / SM90 | Maximum | Shared Memory = 228 KB；L1 Cache = 28 KB | Hopper Architecture Key Parameters (sm_90) / Shared Memory Configuration · [hardware_specs_hopper.md L144](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md?plain=1#L144) |
| <a id="v-65f7ac1ccdac"></a>Hopper / SM90 | 64×N×16 | Input Type = FP16/BF16；Output Type = FP32 | Hopper Architecture Key Parameters (sm_90) / Tensor Core Instruction Specs (sm_90 wgmma)；N=8,16,24,...,256 · [hardware_specs_hopper.md L154](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md?plain=1#L154) |
| <a id="v-d8c5afba30f3"></a>Hopper / SM90 | 64×N×32 | Input Type = FP8 (e4m3/e5m2)；Output Type = FP32 | Hopper Architecture Key Parameters (sm_90) / Tensor Core Instruction Specs (sm_90 wgmma)；N=8,16,24,...,256 · [hardware_specs_hopper.md L155](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md?plain=1#L155) |
| <a id="v-cf66150a9b8c"></a>Hopper / SM90 | 64×N×8 | Input Type = TF32；Output Type = FP32 | Hopper Architecture Key Parameters (sm_90) / Tensor Core Instruction Specs (sm_90 wgmma)；N=8,16,24,...,256 · [hardware_specs_hopper.md L156](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md?plain=1#L156) |

</details>

**历史字段**

适用范围：hopper；arch=hopper; sm_arch=sm_90; cc=9.0

| 参数或技术问题 | 值与原单位 | 证据 |
| --- | --- | --- |
| <a id="v-9d82e52aa92e"></a>summary | NVIDIA Hopper GPU Hardware Compute Specifications Table | [hopper.json L14](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/hopper/hopper.json#L14-L14) |
| <a id="v-ed251c2d63ce"></a>sm_count | 132 count | [hopper.json L74](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/hopper/hopper.json#L74-L74) |
| <a id="v-031c10b7f409"></a>cuda_cores | 16896 count | [hopper.json L75](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/hopper/hopper.json#L75-L75) |
| <a id="v-25b784c0f3ef"></a>tensor_cores | 528 count | [hopper.json L76](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/hopper/hopper.json#L76-L76) |
| <a id="v-d38bb3221ff0"></a>usage_notes | utilization = measured throughput / the peak that matches the kernel's dominant compute type. | [hopper.json L81](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/hopper/hopper.json#L81-L81) |
| <a id="v-a81ed82eb58d"></a>usage_notes | Values are architecture-analysis: verify against cudaDeviceProp or the vendor tool on the deployed GPU before hard-coding launch geometry. | [hopper.json L82](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/hopper/hopper.json#L82-L82) |

<a id="identity"></a>

### 芯片与实例身份

**历史记录的架构与指令适用范围**

| 具名对象 | 原声明的供应商、架构或产品 | 准入条件 | 来源 |
| --- | --- | --- | --- |
| <a id="v-e7ca97f54625"></a>`hopper` | nvidia / hopper / sm_90 / 9.0 | 原记录未给 product | [hopper.json L7](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/hopper/hopper.json#L7-L7) |

<a id="library-capacity"></a>

### 库按计算能力选用的容量

<details>
<summary>固定软件选型或实现条件</summary>

适用范围：CC 90（库或项目条件）；CUTLASS 或内嵌库选型表；相应版本的可用量。逐行是否扣除 driver 预留以源码注释为准。

| 参数或技术问题 | 值与原单位 | 证据 |
| --- | --- | --- |
| <a id="v-df465cd6150f"></a>SharedMemPerCC | 227 KB as documented | [library.py L1211](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/library.py#L1211) · [cutlass_library.py L983](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/cutlass_library.py#L983) · [library.py L1109](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/library.py#L1109) · [library.py L1187](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/library.py#L1187) · [library.py L1211](https://github.com/NVIDIA/cutlass/blob/39b352fa9341cd39e5e0fa90721e6f09c751c8ff/python/cutlass_library/library.py#L1211) · [library.py L1211](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/library.py#L1211) · [library.py L1211](https://github.com/NVIDIA/cutlass/blob/982748aa7356fa838c2ea4994ddcb0b2a4b4cefa/python/cutlass_library/library.py#L1211) · [library.py L1187](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/library.py#L1187) · [library.py L1211](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/library.py#L1211) · [library.py L1030](https://github.com/NVIDIA/cutlass/blob/b2dd65dc864e09688245b316ac46c4a6cd07e15c/python/cutlass_library/library.py#L1030) · [library.py L858](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/library.py#L858) · [library.py L391](https://github.com/NVIDIA/cutlass/blob/e0aaa3c3b38db9a89c31f04fef91e92123ad5e2e/python/cutlass/backend/library.py#L391) · [library.py L575](https://github.com/NVIDIA/cutlass/blob/e0aaa3c3b38db9a89c31f04fef91e92123ad5e2e/tools/library/scripts/library.py#L575) |

</details>

<a id="memory"></a>

### 显存与带宽

**历史规格**

| 板型或原架构 | 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- | --- |
| <a id="v-80d0f2176a61"></a>H100-SXM | VRAM | Value = 80 GB HBM3 | NVIDIA H100 SXM (sm_90, Hopper) / Memory Specifications · [hardware_specs_hopper.md L32](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md?plain=1#L32) |
| <a id="v-b2dd11487237"></a>H100-SXM | Memory Bandwidth | Value = 3.35 TB/s | NVIDIA H100 SXM (sm_90, Hopper) / Memory Specifications · [hardware_specs_hopper.md L33](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md?plain=1#L33) |
| <a id="v-45fbf0b8a179"></a>Hopper / SM90 | HBM3/HBM3e | Size = 80–141 GB；Bandwidth / Latency = 3.35–4.8 TB/s | Hopper Architecture Key Parameters (sm_90) / Memory Hierarchy；Slowest, hidden via pipelining · [hardware_specs_hopper.md L134](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md?plain=1#L134) |

**历史字段**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="v-79290be3c7f1"></a>capacity_gb | 80 GB | hopper；arch=hopper; sm_arch=sm_90; cc=9.0 | [hopper.json L70](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/hopper/hopper.json#L70-L70) |

<a id="on-chip-memory"></a>

### 片上存储

**固定实验或项目说明**

| 原操作、字段或问题 | 数值、原单位或判断 | 原卡、方法及输入 | 原件 |
| --- | --- | --- | --- |
| <a id="v-f522275f570e"></a>aggregate SMEM BW | 30.92 TB/s | H100 SXM · 作者 roofline 模型；decimal bandwidth，SMEM 局部 roof=128 B/clk/SM · L26–53；保留 · 模型输入或推算；非本表实测 | [hadamard_roofline_analysis.md L49](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/hadamard_roofline_analysis.md?plain=1#L49) |
| <a id="v-9151cb5de57f"></a>SMEM / GMEM | 9.23x × | H100 SXM · 作者 roofline 模型；decimal bandwidth，SMEM 局部 roof=128 B/clk/SM · L26–53；保留 · 模型输入或推算；非本表实测 | [hadamard_roofline_analysis.md L49](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/hadamard_roofline_analysis.md?plain=1#L49) |

**历史规格**

| 板型或原架构 | 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- | --- |
| <a id="v-3ead61abf6ce"></a>H100-SXM | Shared Memory per SM | Value = Up to 228 KB (configurable) | NVIDIA H100 SXM (sm_90, Hopper) / Compute Units · [hardware_specs_hopper.md L46](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md?plain=1#L46) |
| <a id="v-248d39762341"></a>H100-SXM | L2 Cache | Value = 50 MB | NVIDIA H100 SXM (sm_90, Hopper) / Compute Units · [hardware_specs_hopper.md L47](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md?plain=1#L47) |
| <a id="v-b466ef3a410a"></a>Hopper / SM90 | Shared Memory | Size = Up to 228 KB per SM (configurable)；Bandwidth / Latency = ~High throughput Bandwidth / Latency | Hopper Architecture Key Parameters (sm_90) / Memory Hierarchy；Bank conflicts reduce speed · [hardware_specs_hopper.md L131](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md?plain=1#L131) |
| <a id="v-7c17d0d9f223"></a>Hopper / SM90 | L1 Cache | Size = Shared with Shared Memory；Bandwidth / Latency = Medium Bandwidth / Latency | Hopper Architecture Key Parameters (sm_90) / Memory Hierarchy；Automatically managed · [hardware_specs_hopper.md L132](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md?plain=1#L132) |
| <a id="v-d13f87c01364"></a>Hopper / SM90 | L2 Cache | Size = 50 MB (H100)；Bandwidth / Latency = Medium Bandwidth / Latency | Hopper Architecture Key Parameters (sm_90) / Memory Hierarchy；Shared across all SMs · [hardware_specs_hopper.md L133](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md?plain=1#L133) |

**历史字段**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="v-def919705273"></a>shared_memory_kb_per_sm | 228 KB/SM | hopper；arch=hopper; sm_arch=sm_90; cc=9.0 | [hopper.json L77](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/hopper/hopper.json#L77-L77) |

<a id="power-thermal"></a>

### 功耗、稳态和温度

**历史规格**

| 板型或原架构 | 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- | --- |
| <a id="v-e5a08b68da86"></a>H100-SXM | TDP | Value = 700 W | NVIDIA H100 SXM (sm_90, Hopper) / Memory Specifications · [hardware_specs_hopper.md L34](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md?plain=1#L34) |

<a id="roofline"></a>

### 计算访存比与脊点

**历史规格**

**H100-SXM** · Roofline Analysis Aid / Identify Bottleneck

| 参数 | 值与原单位 | 出处 |
| --- | --- | --- |
| <a id="v-cb1e53f1cbff"></a>H100 SXM | Precision = FP16/BF16；Ridge Point (FLOPs/Byte) = 989.4 / 3.35 ≈ 295 | [hardware_specs_hopper.md L185](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md?plain=1#L185) |
| <a id="v-cabd0112c5fa"></a>H100 SXM | Precision = FP8；Ridge Point (FLOPs/Byte) = 1978.9 / 3.35 ≈ 591 | [hardware_specs_hopper.md L186](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md?plain=1#L186) |
| <a id="v-00967063f137"></a>H100 SXM | Precision = FP32；Ridge Point (FLOPs/Byte) = 67.0 / 3.35 ≈ 20 | [hardware_specs_hopper.md L187](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md?plain=1#L187) |

<a id="roofline-model"></a>

### 软件使用的 roofline 分母

<details>
<summary>固定软件选型或实现条件</summary>

适用范围：NVIDIA H100 SXM (sm_90, Hopper)（库或项目条件）；工具内置 roofline 假设；对应版本、精度和稀疏条件须核。

| 参数或技术问题 | 值与原单位 | 证据 |
| --- | --- | --- |
| <a id="v-b50faee532c7"></a>fp64_tensor | 33.5 TFLOPS（原工具函数命名；整数原表另核 TOPS） | [compute_utilization.py L59](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/common/compute_utilization.py#L59) · [compute_utilization.py L59](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/resources/tools/compute_utilization.py#L59) |
| <a id="v-71aaa0131637"></a>fp32_cuda | 67.0 TFLOPS（原工具函数命名；整数原表另核 TOPS） | [compute_utilization.py L60](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/common/compute_utilization.py#L60) · [compute_utilization.py L60](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/resources/tools/compute_utilization.py#L60) |
| <a id="v-b1ccc806e85c"></a>tf32 | 494.7 TFLOPS（原工具函数命名；整数原表另核 TOPS） | [compute_utilization.py L61](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/common/compute_utilization.py#L61) · [compute_utilization.py L61](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/resources/tools/compute_utilization.py#L61) |
| <a id="v-c1d75311911e"></a>fp16 | 989.4 TFLOPS（原工具函数命名；整数原表另核 TOPS） | [compute_utilization.py L62](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/common/compute_utilization.py#L62) · [compute_utilization.py L62](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/resources/tools/compute_utilization.py#L62) |
| <a id="v-1bb58aefe99f"></a>bf16 | 989.4 TFLOPS（原工具函数命名；整数原表另核 TOPS） | [compute_utilization.py L63](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/common/compute_utilization.py#L63) · [compute_utilization.py L63](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/resources/tools/compute_utilization.py#L63) |
| <a id="v-5e117fb700f4"></a>fp8 | 1978.9 TFLOPS（原工具函数命名；整数原表另核 TOPS） | [compute_utilization.py L64](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/common/compute_utilization.py#L64) · [compute_utilization.py L64](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/resources/tools/compute_utilization.py#L64) |
| <a id="v-223c713d5d3c"></a>int8 | 1978.9 TFLOPS（原工具函数命名；整数原表另核 TOPS） | [compute_utilization.py L65](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/common/compute_utilization.py#L65) · [compute_utilization.py L65](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/resources/tools/compute_utilization.py#L65) |
| <a id="v-b13d5fd17501"></a>memory_bandwidth_tb_s | 3.35 TB/s | [compute_utilization.py L66](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/common/compute_utilization.py#L66) · [compute_utilization.py L66](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/resources/tools/compute_utilization.py#L66) |
| <a id="v-bb1156eea498"></a>num_units | 132 SM | [compute_utilization.py L67](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/common/compute_utilization.py#L67) · [compute_utilization.py L67](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/resources/tools/compute_utilization.py#L67) |
| <a id="v-d05654c66146"></a>unit_type | SM | [compute_utilization.py L68](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/common/compute_utilization.py#L68) · [compute_utilization.py L68](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/resources/tools/compute_utilization.py#L68) |
| <a id="v-e48ac6e7e0db"></a>description | NVIDIA H100 SXM (sm_90, Hopper) | [compute_utilization.py L69](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/common/compute_utilization.py#L69) · [compute_utilization.py L69](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/resources/tools/compute_utilization.py#L69) |

</details>

<a id="tensor-core"></a>

### 矩阵计算与乘加

**历史规格**

**H100-SXM**

| 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- |
| <a id="v-8174845f98e5"></a>FP32 (Tensor Core / TF32) | Peak TFLOPS = 494.7 TFLOPS；With Sparsity = 989.4 TFLOPS | NVIDIA H100 SXM (sm_90, Hopper)；TF32 matrix multiply · [hardware_specs_hopper.md L22](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md?plain=1#L22) · [TF32 dense，tensor-core，hopper, hopper, sm_90, 9.0，hopper.json L28](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/hopper/hopper.json#L28-L28) · [TF32 2:4，tensor-core，hopper, hopper, sm_90, 9.0，hopper.json L30](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/hopper/hopper.json#L30-L30) |
| <a id="v-2375c0c36980"></a>FP16 / BF16 (Tensor Core) | Peak TFLOPS = 989.4 TFLOPS；With Sparsity = 1,978.9 TFLOPS | NVIDIA H100 SXM (sm_90, Hopper)；Training / Inference · [hardware_specs_hopper.md L24](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md?plain=1#L24) · [BF16 dense，tensor-core，hopper, hopper, sm_90, 9.0，hopper.json L45](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/hopper/hopper.json#L45-L45) · [BF16 2:4，tensor-core，hopper, hopper, sm_90, 9.0，hopper.json L47](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/hopper/hopper.json#L47-L47) |
| <a id="v-e4c20f902926"></a>FP8 (Tensor Core) | Peak TFLOPS = 1,978.9 TFLOPS；With Sparsity = 3,957.8 TFLOPS | NVIDIA H100 SXM (sm_90, Hopper)；Inference · [hardware_specs_hopper.md L25](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md?plain=1#L25) · [FP8 dense，tensor-core，hopper, hopper, sm_90, 9.0，hopper.json L54](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/hopper/hopper.json#L54-L54) · [FP8 2:4，tensor-core，hopper, hopper, sm_90, 9.0，hopper.json L56](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/hopper/hopper.json#L56-L56) |
| <a id="v-db5d68307192"></a>INT8 (Tensor Core) | Peak TFLOPS = 1,978.9 TOPS（INT 行，见同行及主表表头）；With Sparsity = 3,957.8 TOPS（INT 行，见同行及主表表头） | NVIDIA H100 SXM (sm_90, Hopper)；Quantized inference · [hardware_specs_hopper.md L26](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md?plain=1#L26) · [INT8 dense，tensor-core，hopper, hopper, sm_90, 9.0，hopper.json L63](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/hopper/hopper.json#L63-L63) · [INT8 2:4，tensor-core，hopper, hopper, sm_90, 9.0，hopper.json L65](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/hopper/hopper.json#L65-L65) |

<a id="quack-hadamard-roof"></a>

## Hadamard 屋顶随最后一次 shared 交换怎样变化？

作者对 N=2ᴸ 的每行计 N×L 个加减，BF16 输入输出共搬 4N B。假定 SM-local 屋顶 128 B/clk/SM。每个 staged shared 交换要 8N B；8K/16K 的尾部直接写回使 S=2，32K 下 S=3。旧 shuffle-heavy 路径需 48N B，每个点的预测取 GMEM、SM-local 等上界的最小值。 该模型对 H100 SXM 取 132 SM、1.83 GHz、GMEM 3.35 TB/s，即 13.87 B/clk/SM；全设备 SMEM 估计 30.92 TB/s，SMEM/GMEM=9.23x。staged-SMEM 在 N=8K、16K、32K 的预测依次为 45.1 GMEM / 48.5 GMEM / 52.0 GMEM op/clk/SM；标签指出限制该点的资源。旧 shuffle-heavy 在 N=8K、16K、32K 的预测依次为 34.7 SM-local / 37.3 SM-local / 40.0 SM-local op/clk/SM；标签指出限制该点的资源。同顺序预测速度比为 1.30x / 1.30x / 1.30x。这些是模型结果，真实时间还受驻留、依赖和末段可行性影响。 [作者原件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/hadamard_roofline_analysis.md?plain=1#L42-L266) · [原项目许可](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/LICENSE#L1-L4)

<a id="historic-limits-hardware-specs-hopper"></a>

## 同为 Hopper 如何选择 H100、H200 和 H20 的分母？

旧 H100 SXM 表用 dense BF16 989.4 与 FP32 67.0 TFLOP/s，BF16 ridge 约 295 FLOP/B。旧 H20 的 148 BF16 与约 39.6 FP32 TFLOP/s 以及约 37 FLOP/B 均是材料中的参考值，缺公开型号原表时保留限制。H200 改 HBM 规格，不能仅依同一 die 沿用带宽。SM 内 256 KB 合并 L1/shared 与可配 228 KB shared 是不同层级。

[旧章及其证据等级](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md?plain=1#L1-L212)
