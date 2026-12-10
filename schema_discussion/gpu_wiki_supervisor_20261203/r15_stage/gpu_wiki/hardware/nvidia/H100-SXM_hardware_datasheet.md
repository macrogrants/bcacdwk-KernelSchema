# H100-SXM 硬件与适用口径

计算利用率时需选 SXM 分母；这里区分原卡硬件说明、工作负载和代码中内建的 roofline 峰值。 [Wiki 入口](../../README.md)


<a id="compute"></a>

### 执行单元与算术精度



**原卡历史资料怎样区分指令、峰值和用途**

| 板型或原架构 | 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- | --- |
| <a id="v-7b14065b2d66"></a>H100-SXM | FP64 (Tensor Core) | Peak TFLOPS = 33.5 TFLOPS；With Sparsity = 原列 — | NVIDIA H100 SXM (sm_90, Hopper)；Scientific computing · [hardware_specs_hopper.md L21](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md#L21) |
| <a id="v-156a5b60574c"></a>H100-SXM | FP32 (CUDA Core) | Peak TFLOPS = 67.0 TFLOPS；With Sparsity = 原列 — | NVIDIA H100 SXM (sm_90, Hopper)；General-purpose computing · [hardware_specs_hopper.md L23](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md#L23) |



**固定历史资料的原卡与字段**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="v-e9854f72c8ed"></a>fp64 dense | 33.5 TFLOPS | hopper；arch=hopper; sm_arch=sm_90; cc=9.0; dtype=fp64; raw engine=tensor-core; provenance=architecture-analysis; Scientific computing | [hopper.json L20](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/hopper/hopper.json#L20-L20) |
| <a id="v-d1279271a209"></a>fp32 dense | 67 TFLOPS | hopper；arch=hopper; sm_arch=sm_90; cc=9.0; dtype=fp32; raw engine=cuda-core; provenance=architecture-analysis; General-purpose computing | [hopper.json L37](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/hopper/hopper.json#L37-L37) |



<a id="execution-limits"></a>

### 执行资源与启动上限



**固定实验或项目说明**

原件：[hadamard_roofline_analysis.md L49](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/hadamard_roofline_analysis.md#L49)

| 原操作、字段或问题 | 数值、原单位或判断 | 原卡、方法及输入 |
| --- | --- | --- |
| <a id="v-5f7b535b6647"></a>SMs | 132 SM count | H100 SXM · 作者 roofline 模型；decimal bandwidth，SMEM 局部 roof=128 B/clk/SM · L26–53；保留 · 模型输入或推算；非本表实测 |
| <a id="v-f44a583416c0"></a>clock | 1.83 GHz GHz | H100 SXM · 作者 roofline 模型；decimal bandwidth，SMEM 局部 roof=128 B/clk/SM · L26–53；保留 · 模型输入或推算；非本表实测 |
| <a id="v-8ebe45991baf"></a>GMEM BW | 3.35 TB/s TB/s | H100 SXM · 作者 roofline 模型；decimal bandwidth，SMEM 局部 roof=128 B/clk/SM · L26–53；保留 · 模型输入或推算；非本表实测 |
| <a id="v-e46e9c3b5865"></a>GMEM B/clk/SM | 13.87 B/clk/SM | H100 SXM · 作者 roofline 模型；decimal bandwidth，SMEM 局部 roof=128 B/clk/SM · L26–53；保留 · 模型输入或推算；非本表实测 |



<details>
<summary>原卡历史资料怎样区分指令、峰值和用途（19 组）</summary>

| 板型或原架构 | 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- | --- |
| <a id="v-b075bc2aca1d"></a>H100-SXM | Streaming Multiprocessors (SMs) | Value = 132 | NVIDIA H100 SXM (sm_90, Hopper) / Compute Units · [hardware_specs_hopper.md L40](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md#L40) |
| <a id="v-af60f6a56a96"></a>H100-SXM | CUDA Cores | Value = 16,896 | NVIDIA H100 SXM (sm_90, Hopper) / Compute Units · [hardware_specs_hopper.md L41](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md#L41) |
| <a id="v-75561ce4ca0c"></a>H100-SXM | Tensor Cores (4th gen) | Value = 528 | NVIDIA H100 SXM (sm_90, Hopper) / Compute Units · [hardware_specs_hopper.md L42](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md#L42) |
| <a id="v-47a815059543"></a>H100-SXM | Peak Clock | Value = 1,830 MHz | NVIDIA H100 SXM (sm_90, Hopper) / Compute Units · [hardware_specs_hopper.md L43](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md#L43) |
| <a id="v-b8704af033b9"></a>H100-SXM | Registers per SM | Value = 65,536 × 32-bit | NVIDIA H100 SXM (sm_90, Hopper) / Compute Units · [hardware_specs_hopper.md L44](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md#L44) |
| <a id="v-a705ba25f44c"></a>H100-SXM | Max Registers per Thread | Value = 255 | NVIDIA H100 SXM (sm_90, Hopper) / Compute Units · [hardware_specs_hopper.md L45](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md#L45) |
| <a id="v-a0873cdec9a0"></a>Hopper / SM90 | Warp Size | Value = 32 threads | Hopper Architecture Key Parameters (sm_90) / Execution Units；32 threads per warp (AMD uses 64) · [hardware_specs_hopper.md L119](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md#L119) |
| <a id="v-3c006c6b8dee"></a>Hopper / SM90 | Warp Groups | Value = 4 warps = 1 warp group | Hopper Architecture Key Parameters (sm_90) / Execution Units；wgmma executes at warp group granularity · [hardware_specs_hopper.md L120](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md#L120) |
| <a id="v-cf6bd012ba2d"></a>Hopper / SM90 | Max Threads per SM | Value = 2,048 | Hopper Architecture Key Parameters (sm_90) / Execution Units；Maximum concurrent threads · [hardware_specs_hopper.md L121](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md#L121) |
| <a id="v-bd74ec349ff5"></a>Hopper / SM90 | Max Blocks per SM | Value = 32 | Hopper Architecture Key Parameters (sm_90) / Execution Units；Maximum concurrent blocks · [hardware_specs_hopper.md L122](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md#L122) |
| <a id="v-2dd623dab1a8"></a>Hopper / SM90 | Max Warps per SM | Value = 64 | Hopper Architecture Key Parameters (sm_90) / Execution Units；Maximum concurrent warps · [hardware_specs_hopper.md L123](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md#L123) |
| <a id="v-73c634500ca3"></a>Hopper / SM90 | Max Registers per Thread | Value = 255 | Hopper Architecture Key Parameters (sm_90) / Execution Units；Register spill threshold · [hardware_specs_hopper.md L124](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md#L124) |
| <a id="v-cd1bf3142999"></a>Hopper / SM90 | Registers | Size = 255 × 32-bit per thread, 65536 per SM bit, thread；Bandwidth / Latency = Fastest Bandwidth / Latency | Hopper Architecture Key Parameters (sm_90) / Memory Hierarchy；Optimal when no spill · [hardware_specs_hopper.md L130](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md#L130) |
| <a id="v-cf4b2cd00e4a"></a>Hopper / SM90 | Default | Shared Memory = 48 KB；L1 Cache = 208 KB | Hopper Architecture Key Parameters (sm_90) / Shared Memory Configuration · [hardware_specs_hopper.md L142](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md#L142) |
| <a id="v-d74b4114b790"></a>Hopper / SM90 | Medium | Shared Memory = 100 KB；L1 Cache = 156 KB | Hopper Architecture Key Parameters (sm_90) / Shared Memory Configuration · [hardware_specs_hopper.md L143](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md#L143) |
| <a id="v-2ec9cb13215f"></a>Hopper / SM90 | Maximum | Shared Memory = 228 KB；L1 Cache = 28 KB | Hopper Architecture Key Parameters (sm_90) / Shared Memory Configuration · [hardware_specs_hopper.md L144](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md#L144) |
| <a id="v-65f7ac1ccdac"></a>Hopper / SM90 | 64×N×16 | Input Type = FP16/BF16；Output Type = FP32 | Hopper Architecture Key Parameters (sm_90) / Tensor Core Instruction Specs (sm_90 wgmma)；N=8,16,24,...,256 · [hardware_specs_hopper.md L154](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md#L154) |
| <a id="v-d8c5afba30f3"></a>Hopper / SM90 | 64×N×32 | Input Type = FP8 (e4m3/e5m2)；Output Type = FP32 | Hopper Architecture Key Parameters (sm_90) / Tensor Core Instruction Specs (sm_90 wgmma)；N=8,16,24,...,256 · [hardware_specs_hopper.md L155](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md#L155) |
| <a id="v-cf66150a9b8c"></a>Hopper / SM90 | 64×N×8 | Input Type = TF32；Output Type = FP32 | Hopper Architecture Key Parameters (sm_90) / Tensor Core Instruction Specs (sm_90 wgmma)；N=8,16,24,...,256 · [hardware_specs_hopper.md L156](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md#L156) |

</details>



**固定历史资料的原卡与字段**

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

| 具名对象 | 原声明的供应商、架构或产品 | 适用键与约束 | 来源 |
| --- | --- | --- | --- |
| <a id="v-e7ca97f54625"></a>`hopper` | nvidia / hopper / sm_90 / 9.0 | 原记录未给 product | [hopper.json L7](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/hopper/hopper.json#L7-L7) |



<a id="library-capacity"></a>

### 库按计算能力选用的容量



<details>
<summary>固定软件选型或实现条件（13 组）</summary>

适用范围：CC 90（库或项目条件）；CUTLASS 或内嵌库选型表；相应版本的可用量。逐行是否扣除 driver 预留以源码注释为准。

| 参数或技术问题 | 值与原单位 | 证据 |
| --- | --- | --- |
| <a id="v-df465cd6150f"></a>SharedMemPerCC | 227 KB as documented | [library.py L1211](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/library.py#L1211) |
| <a id="v-a625c5c4441d"></a>SharedMemPerCC | 227 KB as documented | [cutlass_library.py L983](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/cutlass_library.py#L983) |
| <a id="v-bd9f58d8dde7"></a>SharedMemPerCC | 227 KB as documented | [library.py L1109](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/library.py#L1109) |
| <a id="v-0d53ac16f4d3"></a>SharedMemPerCC | 227 KB as documented | [library.py L1187](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/library.py#L1187) |
| <a id="v-ac4e08076874"></a>SharedMemPerCC | 227 KB as documented | [library.py L1211](https://github.com/NVIDIA/cutlass/blob/39b352fa9341cd39e5e0fa90721e6f09c751c8ff/python/cutlass_library/library.py#L1211) |
| <a id="v-8aa1b2b6c219"></a>SharedMemPerCC | 227 KB as documented | [library.py L1211](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/library.py#L1211) |
| <a id="v-d2cb0b30bbd0"></a>SharedMemPerCC | 227 KB as documented | [library.py L1211](https://github.com/NVIDIA/cutlass/blob/982748aa7356fa838c2ea4994ddcb0b2a4b4cefa/python/cutlass_library/library.py#L1211) |
| <a id="v-cd39c9b9f66b"></a>SharedMemPerCC | 227 KB as documented | [library.py L1187](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/library.py#L1187) |
| <a id="v-3801e04f4459"></a>SharedMemPerCC | 227 KB as documented | [library.py L1211](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/library.py#L1211) |
| <a id="v-5f131b97a8fc"></a>SharedMemPerCC | 227 KB as documented | [library.py L1030](https://github.com/NVIDIA/cutlass/blob/b2dd65dc864e09688245b316ac46c4a6cd07e15c/python/cutlass_library/library.py#L1030) |
| <a id="v-bc1f3bd3d122"></a>SharedMemPerCC | 227 KB as documented | [library.py L858](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/library.py#L858) |
| <a id="v-ea504e257da2"></a>SharedMemPerCC | 227 KB as documented | [library.py L391](https://github.com/NVIDIA/cutlass//blob/e0aaa3c3b38db9a89c31f04fef91e92123ad5e2e/python/cutlass/backend/library.py#L391) |
| <a id="v-72efc62f8763"></a>SharedMemPerCC | 227 KB as documented | [library.py L575](https://github.com/NVIDIA/cutlass//blob/e0aaa3c3b38db9a89c31f04fef91e92123ad5e2e/tools/library/scripts/library.py#L575) |

</details>



<a id="memory"></a>

### 显存与带宽



**原卡历史资料怎样区分指令、峰值和用途**

| 板型或原架构 | 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- | --- |
| <a id="v-80d0f2176a61"></a>H100-SXM | VRAM | Value = 80 GB HBM3 | NVIDIA H100 SXM (sm_90, Hopper) / Memory Specifications · [hardware_specs_hopper.md L32](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md#L32) |
| <a id="v-b2dd11487237"></a>H100-SXM | Memory Bandwidth | Value = 3.35 TB/s | NVIDIA H100 SXM (sm_90, Hopper) / Memory Specifications · [hardware_specs_hopper.md L33](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md#L33) |
| <a id="v-45fbf0b8a179"></a>Hopper / SM90 | HBM3/HBM3e | Size = 80–141 GB；Bandwidth / Latency = 3.35–4.8 TB/s | Hopper Architecture Key Parameters (sm_90) / Memory Hierarchy；Slowest, hidden via pipelining · [hardware_specs_hopper.md L134](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md#L134) |



**固定历史资料的原卡与字段**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="v-79290be3c7f1"></a>capacity_gb | 80 GB | hopper；arch=hopper; sm_arch=sm_90; cc=9.0 | [hopper.json L70](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/hopper/hopper.json#L70-L70) |



<a id="on-chip-memory"></a>

### 片上存储



**固定实验或项目说明**

| 原操作、字段或问题 | 数值、原单位或判断 | 原卡、方法及输入 | 原件 |
| --- | --- | --- | --- |
| <a id="v-f522275f570e"></a>aggregate SMEM BW | 30.92 TB/s TB/s | H100 SXM · 作者 roofline 模型；decimal bandwidth，SMEM 局部 roof=128 B/clk/SM · L26–53；保留 · 模型输入或推算；非本表实测 | [hadamard_roofline_analysis.md L49](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/hadamard_roofline_analysis.md#L49) |
| <a id="v-9151cb5de57f"></a>SMEM / GMEM | 9.23x × | H100 SXM · 作者 roofline 模型；decimal bandwidth，SMEM 局部 roof=128 B/clk/SM · L26–53；保留 · 模型输入或推算；非本表实测 | [hadamard_roofline_analysis.md L49](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/hadamard_roofline_analysis.md#L49) |



**原卡历史资料怎样区分指令、峰值和用途**

| 板型或原架构 | 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- | --- |
| <a id="v-3ead61abf6ce"></a>H100-SXM | Shared Memory per SM | Value = Up to 228 KB (configurable) | NVIDIA H100 SXM (sm_90, Hopper) / Compute Units · [hardware_specs_hopper.md L46](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md#L46) |
| <a id="v-248d39762341"></a>H100-SXM | L2 Cache | Value = 50 MB | NVIDIA H100 SXM (sm_90, Hopper) / Compute Units · [hardware_specs_hopper.md L47](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md#L47) |
| <a id="v-b466ef3a410a"></a>Hopper / SM90 | Shared Memory | Size = Up to 228 KB per SM (configurable)；Bandwidth / Latency = ~High throughput Bandwidth / Latency | Hopper Architecture Key Parameters (sm_90) / Memory Hierarchy；Bank conflicts reduce speed · [hardware_specs_hopper.md L131](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md#L131) |
| <a id="v-7c17d0d9f223"></a>Hopper / SM90 | L1 Cache | Size = Shared with Shared Memory；Bandwidth / Latency = Medium Bandwidth / Latency | Hopper Architecture Key Parameters (sm_90) / Memory Hierarchy；Automatically managed · [hardware_specs_hopper.md L132](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md#L132) |
| <a id="v-d13f87c01364"></a>Hopper / SM90 | L2 Cache | Size = 50 MB (H100)；Bandwidth / Latency = Medium Bandwidth / Latency | Hopper Architecture Key Parameters (sm_90) / Memory Hierarchy；Shared across all SMs · [hardware_specs_hopper.md L133](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md#L133) |



**固定历史资料的原卡与字段**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="v-def919705273"></a>shared_memory_kb_per_sm | 228 KB/SM | hopper；arch=hopper; sm_arch=sm_90; cc=9.0 | [hopper.json L77](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/hopper/hopper.json#L77-L77) |



<a id="power-thermal"></a>

### 功耗、稳态和温度



**原卡历史资料怎样区分指令、峰值和用途**

| 板型或原架构 | 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- | --- |
| <a id="v-e5a08b68da86"></a>H100-SXM | TDP | Value = 700 W | NVIDIA H100 SXM (sm_90, Hopper) / Memory Specifications · [hardware_specs_hopper.md L34](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md#L34) |



<a id="roofline"></a>

### 计算访存比与脊点



**原卡历史资料怎样区分指令、峰值和用途**

| 板型或原架构 | 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- | --- |
| <a id="v-cb1e53f1cbff"></a>H100-SXM | H100 SXM | Precision = FP16/BF16；Ridge Point (FLOPs/Byte) = 989.4 / 3.35 ≈ 295 | Roofline Analysis Aid / Identify Bottleneck · [hardware_specs_hopper.md L185](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md#L185) |
| <a id="v-cabd0112c5fa"></a>H100-SXM | H100 SXM | Precision = FP8；Ridge Point (FLOPs/Byte) = 1978.9 / 3.35 ≈ 591 | Roofline Analysis Aid / Identify Bottleneck · [hardware_specs_hopper.md L186](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md#L186) |
| <a id="v-00967063f137"></a>H100-SXM | H100 SXM | Precision = FP32；Ridge Point (FLOPs/Byte) = 67.0 / 3.35 ≈ 20 | Roofline Analysis Aid / Identify Bottleneck · [hardware_specs_hopper.md L187](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md#L187) |



<a id="roofline-model"></a>

### 软件使用的 roofline 分母



<details>
<summary>固定软件选型或实现条件（22 组）</summary>

适用范围：NVIDIA H100 SXM (sm_90, Hopper)（库或项目条件）；工具内置 roofline 假设；对应版本、精度和稀疏条件须核。

| 参数或技术问题 | 值与原单位 | 证据 |
| --- | --- | --- |
| <a id="v-b50faee532c7"></a>fp64_tensor | 33.5 TFLOPS（原工具函数命名；整数原表另核 TOPS） | [compute_utilization.py L59](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/common/compute_utilization.py#L59) |
| <a id="v-71aaa0131637"></a>fp32_cuda | 67.0 TFLOPS（原工具函数命名；整数原表另核 TOPS） | [compute_utilization.py L60](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/common/compute_utilization.py#L60) |
| <a id="v-b1ccc806e85c"></a>tf32 | 494.7 TFLOPS（原工具函数命名；整数原表另核 TOPS） | [compute_utilization.py L61](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/common/compute_utilization.py#L61) |
| <a id="v-c1d75311911e"></a>fp16 | 989.4 TFLOPS（原工具函数命名；整数原表另核 TOPS） | [compute_utilization.py L62](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/common/compute_utilization.py#L62) |
| <a id="v-1bb58aefe99f"></a>bf16 | 989.4 TFLOPS（原工具函数命名；整数原表另核 TOPS） | [compute_utilization.py L63](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/common/compute_utilization.py#L63) |
| <a id="v-5e117fb700f4"></a>fp8 | 1978.9 TFLOPS（原工具函数命名；整数原表另核 TOPS） | [compute_utilization.py L64](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/common/compute_utilization.py#L64) |
| <a id="v-223c713d5d3c"></a>int8 | 1978.9 TFLOPS（原工具函数命名；整数原表另核 TOPS） | [compute_utilization.py L65](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/common/compute_utilization.py#L65) |
| <a id="v-b13d5fd17501"></a>memory_bandwidth_tb_s | 3.35 TB/s | [compute_utilization.py L66](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/common/compute_utilization.py#L66) |
| <a id="v-bb1156eea498"></a>num_units | 132 SM | [compute_utilization.py L67](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/common/compute_utilization.py#L67) |
| <a id="v-d05654c66146"></a>unit_type | SM | [compute_utilization.py L68](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/common/compute_utilization.py#L68) |
| <a id="v-e48ac6e7e0db"></a>description | NVIDIA H100 SXM (sm_90, Hopper) | [compute_utilization.py L69](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/common/compute_utilization.py#L69) |
| <a id="v-407bd0c529bd"></a>fp64_tensor | 33.5 TFLOPS（原工具函数命名；整数原表另核 TOPS） | [compute_utilization.py L59](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/resources/tools/compute_utilization.py#L59) |
| <a id="v-6402c8e65195"></a>fp32_cuda | 67.0 TFLOPS（原工具函数命名；整数原表另核 TOPS） | [compute_utilization.py L60](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/resources/tools/compute_utilization.py#L60) |
| <a id="v-bd184b88d0d2"></a>tf32 | 494.7 TFLOPS（原工具函数命名；整数原表另核 TOPS） | [compute_utilization.py L61](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/resources/tools/compute_utilization.py#L61) |
| <a id="v-36f2ad78e554"></a>fp16 | 989.4 TFLOPS（原工具函数命名；整数原表另核 TOPS） | [compute_utilization.py L62](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/resources/tools/compute_utilization.py#L62) |
| <a id="v-6663386b5f09"></a>bf16 | 989.4 TFLOPS（原工具函数命名；整数原表另核 TOPS） | [compute_utilization.py L63](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/resources/tools/compute_utilization.py#L63) |
| <a id="v-47a8b9c7d0f6"></a>fp8 | 1978.9 TFLOPS（原工具函数命名；整数原表另核 TOPS） | [compute_utilization.py L64](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/resources/tools/compute_utilization.py#L64) |
| <a id="v-d1f8be36a664"></a>int8 | 1978.9 TFLOPS（原工具函数命名；整数原表另核 TOPS） | [compute_utilization.py L65](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/resources/tools/compute_utilization.py#L65) |
| <a id="v-1d99dde20437"></a>memory_bandwidth_tb_s | 3.35 TB/s | [compute_utilization.py L66](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/resources/tools/compute_utilization.py#L66) |
| <a id="v-079347083184"></a>num_units | 132 SM | [compute_utilization.py L67](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/resources/tools/compute_utilization.py#L67) |
| <a id="v-8f788b5a1b07"></a>unit_type | SM | [compute_utilization.py L68](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/resources/tools/compute_utilization.py#L68) |
| <a id="v-64a65bc78949"></a>description | NVIDIA H100 SXM (sm_90, Hopper) | [compute_utilization.py L69](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/resources/tools/compute_utilization.py#L69) |

</details>



<a id="tensor-core"></a>

### 矩阵计算与乘加



**原卡历史资料怎样区分指令、峰值和用途**

| 板型或原架构 | 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- | --- |
| <a id="v-8174845f98e5"></a>H100-SXM | FP32 (Tensor Core | TF32) / Peak TFLOPS = 494.7 TFLOPS；TF32) / With Sparsity = 989.4 TFLOPS | NVIDIA H100 SXM (sm_90, Hopper)；TF32 matrix multiply · [hardware_specs_hopper.md L22](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md#L22) |
| <a id="v-2375c0c36980"></a>H100-SXM | FP16 | BF16 (Tensor Core) / Peak TFLOPS = 989.4 TFLOPS；BF16 (Tensor Core) / With Sparsity = 1,978.9 TFLOPS | NVIDIA H100 SXM (sm_90, Hopper)；Training / Inference · [hardware_specs_hopper.md L24](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md#L24) |
| <a id="v-e4c20f902926"></a>H100-SXM | FP8 (Tensor Core) | Peak TFLOPS = 1,978.9 TFLOPS；With Sparsity = 3,957.8 TFLOPS | NVIDIA H100 SXM (sm_90, Hopper)；Inference · [hardware_specs_hopper.md L25](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md#L25) |
| <a id="v-db5d68307192"></a>H100-SXM | INT8 (Tensor Core) | Peak TFLOPS = 1,978.9 TOPS（INT 行，见同行及主表表头）；With Sparsity = 3,957.8 TOPS（INT 行，见同行及主表表头） | NVIDIA H100 SXM (sm_90, Hopper)；Quantized inference · [hardware_specs_hopper.md L26](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md#L26) |



**固定历史资料的原卡与字段**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="v-8b5eafbbc08d"></a>tf32 dense | 494.7 TFLOPS | hopper；arch=hopper; sm_arch=sm_90; cc=9.0; dtype=tf32; raw engine=tensor-core; provenance=architecture-analysis; TF32 matrix multiply | [hopper.json L28](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/hopper/hopper.json#L28-L28) |
| <a id="v-fd8403706892"></a>tf32 sparse_2to4 | 989.4 TFLOPS | hopper；arch=hopper; sm_arch=sm_90; cc=9.0; dtype=tf32; raw engine=tensor-core; provenance=architecture-analysis; TF32 matrix multiply | [hopper.json L30](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/hopper/hopper.json#L30-L30) |
| <a id="v-3be02d5149d4"></a>bf16 dense | 989.4 TFLOPS | hopper；arch=hopper; sm_arch=sm_90; cc=9.0; dtype=bf16; raw engine=tensor-core; provenance=architecture-analysis; Training / Inference | [hopper.json L45](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/hopper/hopper.json#L45-L45) |
| <a id="v-5243b4914e22"></a>bf16 sparse_2to4 | 1978.9 TFLOPS | hopper；arch=hopper; sm_arch=sm_90; cc=9.0; dtype=bf16; raw engine=tensor-core; provenance=architecture-analysis; Training / Inference | [hopper.json L47](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/hopper/hopper.json#L47-L47) |
| <a id="v-16501ecde372"></a>fp8 dense | 1978.9 TFLOPS | hopper；arch=hopper; sm_arch=sm_90; cc=9.0; dtype=fp8; raw engine=tensor-core; provenance=architecture-analysis; Inference | [hopper.json L54](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/hopper/hopper.json#L54-L54) |
| <a id="v-daa00769eb47"></a>fp8 sparse_2to4 | 3957.8 TFLOPS | hopper；arch=hopper; sm_arch=sm_90; cc=9.0; dtype=fp8; raw engine=tensor-core; provenance=architecture-analysis; Inference | [hopper.json L56](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/hopper/hopper.json#L56-L56) |
| <a id="v-265a460544cb"></a>int8 dense | 1978.9 TOPS | hopper；arch=hopper; sm_arch=sm_90; cc=9.0; dtype=int8; raw engine=tensor-core; provenance=architecture-analysis; Quantized inference | [hopper.json L63](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/hopper/hopper.json#L63-L63) |
| <a id="v-7fb44da18b53"></a>int8 sparse_2to4 | 3957.8 TOPS | hopper；arch=hopper; sm_arch=sm_90; cc=9.0; dtype=int8; raw engine=tensor-core; provenance=architecture-analysis; Quantized inference | [hopper.json L65](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/hopper/hopper.json#L65-L65) |
