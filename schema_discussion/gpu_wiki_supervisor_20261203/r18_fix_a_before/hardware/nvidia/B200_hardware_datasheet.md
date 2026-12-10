# B200 硬件与适用口径

读旧 B200 峰值表时留意原列的单位。FP8 Tensor dense / 2:4 两列为 4,500 / 9,000 TFLOPS；同表 FP4 两列写作 9,000 / 18,000 TOPS。架构对照页另以 PFLOPS 记 FP4，引用时保留各自来源。[FP8](#v-e60a88a1c464) · [FP4 原列](#v-bfb13079c494) · [架构对照](#v-f50ad2d544b2) [Wiki 入口](../../README.md)

<a id="architecture-comparison"></a>

### 架构和指令形态

**历史规格**

**SM120 (RTX PRO / GeForce)** · Blackwell Data Center Architecture Key Parameters (sm_100) / Key Differences from SM120 Client Blackwell

| 参数 | 值与原单位 | 出处 |
| --- | --- | --- |
| <a id="v-f3c011391b9d"></a>Tensor Core Instruction Route | mma.sync / warp-level MMA | [hardware_specs_b200.md L91](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/b200/hardware-specs/hardware_specs_b200.md?plain=1#L91) |
| <a id="v-d122d324c089"></a>TMEM (Tensor Memory) | Not supported | [hardware_specs_b200.md L92](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/b200/hardware-specs/hardware_specs_b200.md?plain=1#L92) |
| <a id="v-5bc198cc07ac"></a>TMA (Tensor Memory Accelerator) | Supported | [hardware_specs_b200.md L93](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/b200/hardware-specs/hardware_specs_b200.md?plain=1#L93) |
| <a id="v-6ab1f87f0ff4"></a>cp.async | Supported | [hardware_specs_b200.md L94](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/b200/hardware-specs/hardware_specs_b200.md?plain=1#L94) |
| <a id="v-02aa92ce7224"></a>FP4 / FP6 | Supported | [hardware_specs_b200.md L95](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/b200/hardware-specs/hardware_specs_b200.md?plain=1#L95) |
| <a id="v-fa519c015eed"></a>Memory Type | GDDR7 (1.3-1.8 TB/s) | [hardware_specs_b200.md L96](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/b200/hardware-specs/hardware_specs_b200.md?plain=1#L96) |

**历史字段**

适用范围：SM100 / Blackwell（SM100；B300 另核工具版本和 10.3 目标）

| 参数或技术问题 | 值与原单位 | 证据 |
| --- | --- | --- |
| <a id="v-f29fd416f3da"></a>Architecture Comparison | Hopper WGMMA、数据中心 Blackwell 的 tcgen05/TMEM 以及 SM120 的寄存器 fragment 是比较对象；同代架构名不足以共享资源假设。 | [gpu-architecture-resource-model.md L7](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/kernel-opt/hardware/gpu-architecture-resource-model.md?plain=1#L7-L16) |
| <a id="v-e880c939d2e9"></a>Decision Rules | 从主瓶颈选路径：改变 operand/accumulator 位置时一并重新核 SMEM、寄存器和驻留。 | [gpu-architecture-resource-model.md L17](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/kernel-opt/hardware/gpu-architecture-resource-model.md?plain=1#L17-L23) |
| <a id="v-49c2e712774a"></a>Profiling Questions | 报告应区分流量、执行和尾效应；例子不能作为实际 kernel 限制。 | [gpu-architecture-resource-model.md L24](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/kernel-opt/hardware/gpu-architecture-resource-model.md?plain=1#L24-L29) |

<a id="comparison"></a>

### 原架构对照

**历史规格**

**Blackwell Data Center Architecture Key Parameters (sm_100) / Key Differences from SM120 Client Blackwell** · Blackwell Data Center Architecture Key Parameters (sm_100) / Key Differences from SM120 Client Blackwell

| 参数 | 值与原单位 | 出处 |
| --- | --- | --- |
| <a id="v-a105831ee277"></a>Tensor Core Instruction Route | Optimization Implication = SM100 uses UMMA fast path, not portable to SM120 | [hardware_specs_b200.md L91](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/b200/hardware-specs/hardware_specs_b200.md?plain=1#L91) |
| <a id="v-08040b46b037"></a>TMEM (Tensor Memory) | Optimization Implication = SM100 accumulators can reside in TMEM | [hardware_specs_b200.md L92](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/b200/hardware-specs/hardware_specs_b200.md?plain=1#L92) |
| <a id="v-38c2ff5f152e"></a>TMA (Tensor Memory Accelerator) | Optimization Implication = Bulk global-to-shared memory transfers | [hardware_specs_b200.md L93](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/b200/hardware-specs/hardware_specs_b200.md?plain=1#L93) |
| <a id="v-f214fb94a42c"></a>cp.async | Optimization Implication = Multi-stage G2S pipelines | [hardware_specs_b200.md L94](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/b200/hardware-specs/hardware_specs_b200.md?plain=1#L94) |
| <a id="v-5d6a5fb62ddb"></a>FP4 / FP6 | Optimization Implication = Both support NVFP4 block-scaled MMA | [hardware_specs_b200.md L95](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/b200/hardware-specs/hardware_specs_b200.md?plain=1#L95) |
| <a id="v-cfcc0f01601d"></a>Memory Type | Optimization Implication = SM100 significantly higher bandwidth ceiling | [hardware_specs_b200.md L96](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/b200/hardware-specs/hardware_specs_b200.md?plain=1#L96) |

<a id="compute"></a>

### 执行单元与算术精度

**历史规格**

**B200**

| 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- |
| <a id="v-8d048a1bf2ed"></a>FP32 CUDA | B200 (GB200 / sm_100) = 75 TFLOPS | B300 vs B200 Key Differences · [hardware_specs_b300.md L76](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md?plain=1#L76) |
| <a id="v-14336abc9353"></a>FP64 CUDA | B200 (GB200 / sm_100) = 37 TFLOPS | B300 vs B200 Key Differences · [hardware_specs_b300.md L77](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md?plain=1#L77) |
| <a id="v-89cd9417bbd4"></a>FP64 CUDA throughput | SM100 (B200 Blackwell) = 37 TFLOPS | Blackwell Ultra Architecture Key Parameters (sm_103) / Key Differences from SM100 (B200) · [hardware_specs_b300.md L110](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md?plain=1#L110) |
| <a id="v-ec23efbfa98e"></a>FP32 CUDA throughput | SM100 (B200 Blackwell) = 75 TFLOPS | Blackwell Ultra Architecture Key Parameters (sm_103) / Key Differences from SM100 (B200) · [hardware_specs_b300.md L111](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md?plain=1#L111) |
| <a id="v-118b8c613f5b"></a>FP64 (CUDA Core) | Peak TFLOPS / TOPS = 37.0 TFLOPS；With 2:4 Sparsity = 原列 — | NVIDIA B200 Data Center GPU (GB200 / sm_100)；Scientific computing, double-precision HPC · [hardware_specs_b200.md L25](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/b200/hardware-specs/hardware_specs_b200.md?plain=1#L25) · [FP64 dense，cuda-core，b200, blackwell, sm_100, 10.0，b200.json L20](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/blackwell/b200.json#L20-L20) |
| <a id="v-f5a0c6aac1ad"></a>FP32 (CUDA Core) | Peak TFLOPS / TOPS = 75.0 TFLOPS；With 2:4 Sparsity = 原列 — | NVIDIA B200 Data Center GPU (GB200 / sm_100)；Official HGX B200 total (600 TFLOPS / 8 GPUs) · [hardware_specs_b200.md L26](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/b200/hardware-specs/hardware_specs_b200.md?plain=1#L26) · [FP32 dense，cuda-core，b200, blackwell, sm_100, 10.0，b200.json L28](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/blackwell/b200.json#L28-L28) |

<a id="execution-limits"></a>

### 执行资源与启动上限

**固定实验或项目说明**

原件：[hadamard_roofline_analysis.md L50](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/hadamard_roofline_analysis.md?plain=1#L50)

原卡、方法及输入：B200 · 作者 roofline 模型；decimal bandwidth，SMEM 局部 roof=128 B/clk/SM · L26–53；保留 · 模型输入或推算；非本表实测。

| 原操作、字段或问题 | 数值、原单位或判断 |
| --- | --- |
| <a id="v-4a5c23e41523"></a>SMs | 148 SM count |
| <a id="v-9bedb697c3bc"></a>clock | 1.85 GHz |
| <a id="v-3b260afeeda1"></a>GMEM BW | 8.0 TB/s |
| <a id="v-941621ce285a"></a>GMEM B/clk/SM | 29.22 B/clk/SM |

<details>
<summary>历史规格</summary>

| 板型或原架构 | 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- | --- |
| <a id="v-3e27b0791f3d"></a>B200 | TMA | SM100 (B200 Blackwell) = Supported | Blackwell Ultra Architecture Key Parameters (sm_103) / Key Differences from SM100 (B200) · [hardware_specs_b300.md L116](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md?plain=1#L116) |
| <a id="v-20fe6b1455e6"></a>B200 | Graphics Processing Clusters (GPCs) | Value = 8 | NVIDIA B200 Data Center GPU (GB200 / sm_100) / Compute Units · [hardware_specs_b200.md L49](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/b200/hardware-specs/hardware_specs_b200.md?plain=1#L49) |
| <a id="v-72f9203144c9"></a>B200 | Streaming Multiprocessors (SMs) | Value = 148 (dual-die, 74 SMs per die; each die has 80 physical SMs, 74 enabled for yield optimization) | NVIDIA B200 Data Center GPU (GB200 / sm_100) / Compute Units · [hardware_specs_b200.md L50](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/b200/hardware-specs/hardware_specs_b200.md?plain=1#L50) |
| <a id="v-6fa3f93f9037"></a>B200 | CUDA Cores | Value = 18,944 | NVIDIA B200 Data Center GPU (GB200 / sm_100) / Compute Units · [hardware_specs_b200.md L51](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/b200/hardware-specs/hardware_specs_b200.md?plain=1#L51) |
| <a id="v-bbfcc48f7114"></a>B200 | Tensor Cores (5th gen) | Value = 592 | NVIDIA B200 Data Center GPU (GB200 / sm_100) / Compute Units · [hardware_specs_b200.md L52](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/b200/hardware-specs/hardware_specs_b200.md?plain=1#L52) |
| <a id="v-895f96c37ab9"></a>B200 | RT Cores (4th gen) | Value = 148 | NVIDIA B200 Data Center GPU (GB200 / sm_100) / Compute Units · [hardware_specs_b200.md L53](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/b200/hardware-specs/hardware_specs_b200.md?plain=1#L53) |
| <a id="v-5021708923c4"></a>B200 | Texture Units | Value = 592 | NVIDIA B200 Data Center GPU (GB200 / sm_100) / Compute Units · [hardware_specs_b200.md L54](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/b200/hardware-specs/hardware_specs_b200.md?plain=1#L54) |
| <a id="v-4f96e6445f2a"></a>B200 | GPU Boost Clock | Value = 2,100 MHz | NVIDIA B200 Data Center GPU (GB200 / sm_100) / Compute Units · [hardware_specs_b200.md L55](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/b200/hardware-specs/hardware_specs_b200.md?plain=1#L55) |
| <a id="v-5f3a6fda4428"></a>B200 | Base Clock | Value = 1,200 MHz | NVIDIA B200 Data Center GPU (GB200 / sm_100) / Compute Units · [hardware_specs_b200.md L56](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/b200/hardware-specs/hardware_specs_b200.md?plain=1#L56) |
| <a id="v-a407183b769a"></a>B200 | CUDA Cores per SM | Value = 128 | NVIDIA B200 Data Center GPU (GB200 / sm_100) / Compute Units · [hardware_specs_b200.md L57](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/b200/hardware-specs/hardware_specs_b200.md?plain=1#L57) |
| <a id="v-7cbb3cb663ab"></a>B200 | Tensor Cores per SM | Value = 4 (5th gen) | NVIDIA B200 Data Center GPU (GB200 / sm_100) / Compute Units · [hardware_specs_b200.md L58](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/b200/hardware-specs/hardware_specs_b200.md?plain=1#L58) |
| <a id="v-6f2f6ae69681"></a>B200 | RT Cores per SM | Value = 1 | NVIDIA B200 Data Center GPU (GB200 / sm_100) / Compute Units · [hardware_specs_b200.md L59](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/b200/hardware-specs/hardware_specs_b200.md?plain=1#L59) |
| <a id="v-0f9d5c7ed134"></a>Blackwell / SM100 | Warp size | Value = 32 threads | Blackwell Data Center Architecture Key Parameters (sm_100) / Execution Units；32 threads per warp · [hardware_specs_b200.md L77](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/b200/hardware-specs/hardware_specs_b200.md?plain=1#L77) |
| <a id="v-6832cb5321f1"></a>Blackwell / SM100 | CUDA Cores per SM | Value = 128 | Blackwell Data Center Architecture Key Parameters (sm_100) / Execution Units；Basis for FP32/INT32/element-wise throughput · [hardware_specs_b200.md L78](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/b200/hardware-specs/hardware_specs_b200.md?plain=1#L78) |
| <a id="v-7b991ac63302"></a>Blackwell / SM100 | Tensor Cores per SM | Value = 4 (5th gen) | Blackwell Data Center Architecture Key Parameters (sm_100) / Execution Units；Basis for FP16/BF16/TF32/FP8/FP4 matrix throughput · [hardware_specs_b200.md L79](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/b200/hardware-specs/hardware_specs_b200.md?plain=1#L79) |
| <a id="v-30385b5a23f5"></a>Blackwell / SM100 | RT Cores per SM | Value = 1 (4th gen) | Blackwell Data Center Architecture Key Parameters (sm_100) / Execution Units；Ray tracing acceleration · [hardware_specs_b200.md L80](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/b200/hardware-specs/hardware_specs_b200.md?plain=1#L80) |
| <a id="v-3b44a8253dfc"></a>Blackwell / SM100 | Max Registers per Thread | Value = 255 | Blackwell Data Center Architecture Key Parameters (sm_100) / Execution Units；Register spill threshold · [hardware_specs_b200.md L82](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/b200/hardware-specs/hardware_specs_b200.md?plain=1#L82) |
| <a id="v-2459a451eeda"></a>Blackwell / SM100 | Warp Schedulers per SM | Value = 4 | Blackwell Data Center Architecture Key Parameters (sm_100) / Execution Units；Supports concurrent warp execution · [hardware_specs_b200.md L85](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/b200/hardware-specs/hardware_specs_b200.md?plain=1#L85) |
| <a id="v-dfd274c1d61a"></a>B200 | Tensor Core Instruction Route | SM100 (B200 Data Center) = tcgen05.mma / UMMA | Blackwell Data Center Architecture Key Parameters (sm_100) / Key Differences from SM120 Client Blackwell · [hardware_specs_b200.md L91](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/b200/hardware-specs/hardware_specs_b200.md?plain=1#L91) |
| <a id="v-fc906141d51b"></a>B200 | TMA (Tensor Memory Accelerator) | SM100 (B200 Data Center) = Supported | Blackwell Data Center Architecture Key Parameters (sm_100) / Key Differences from SM120 Client Blackwell · [hardware_specs_b200.md L93](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/b200/hardware-specs/hardware_specs_b200.md?plain=1#L93) |
| <a id="v-e9e97e1e1aa6"></a>B200 | cp.async | SM100 (B200 Data Center) = Supported | Blackwell Data Center Architecture Key Parameters (sm_100) / Key Differences from SM120 Client Blackwell · [hardware_specs_b200.md L94](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/b200/hardware-specs/hardware_specs_b200.md?plain=1#L94) |
| <a id="v-61da5ee3f4af"></a>B200 | Memory Type | SM100 (B200 Data Center) = HBM3e (8.0 TB/s) | Blackwell Data Center Architecture Key Parameters (sm_100) / Key Differences from SM120 Client Blackwell · [hardware_specs_b200.md L96](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/b200/hardware-specs/hardware_specs_b200.md?plain=1#L96) |
| <a id="v-a37ede6141b9"></a>Blackwell / SM100 | Registers | Size = 256 KB / SM, up to 255 regs/thread；Bandwidth/Latency = Fastest Bandwidth/Latency | Blackwell Data Center Architecture Key Parameters (sm_100) / Memory Hierarchy；High register pressure rapidly reduces occupancy · [hardware_specs_b200.md L104](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/b200/hardware-specs/hardware_specs_b200.md?plain=1#L104) |
| <a id="v-b5d96a4e2ec3"></a>Blackwell / SM100 | Attention | FA / SM100 Path = Dedicated SM100 UMMA fast path | Blackwell Data Center Architecture Key Parameters (sm_100) / Tensor Core / MMA Programming Tips；Leverage TMEM for persistent accumulators · [hardware_specs_b200.md L118](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/b200/hardware-specs/hardware_specs_b200.md?plain=1#L118) |

</details>

<details>
<summary>历史字段</summary>

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="v-0c2746aed463"></a>what | 同一 TPC 内双 SM 协同 MMA，作者给出 m256×n256×k16 的示例形状。 | blackwell；arch=blackwell; sm_arch=sm_100; cc=None | [2sm-cooperative.json L20](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/arch-feature/nvidia/blackwell/2sm-cooperative.json#L20-L20) |
| <a id="v-dcb399aa3433"></a>why_it_matters | Defines a capability of blackwell that a kernel must target explicitly; the constraints below are hardware-imposed, not tuning choices. | blackwell；arch=blackwell; sm_arch=sm_100; cc=None | [2sm-cooperative.json L21](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/arch-feature/nvidia/blackwell/2sm-cooperative.json#L21-L21) · [cuda-memory-hierarchy.json L21](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/arch-feature/nvidia/blackwell/cuda-memory-hierarchy.json#L21-L21) · [gpu-architecture-resource-model.json L21](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/arch-feature/nvidia/blackwell/gpu-architecture-resource-model.json#L21-L21) |
| <a id="v-38299482c00e"></a>what | 用受限的存储层级及访问行为选择优化方向。 | blackwell；arch=blackwell; sm_arch=sm_100; cc=None | [cuda-memory-hierarchy.json L20](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/arch-feature/nvidia/blackwell/cuda-memory-hierarchy.json#L20-L20) |
| <a id="v-0493d1fd17e9"></a>what | CTA、寄存器、SMEM 与调度资源需分别核算。 | blackwell；arch=blackwell; sm_arch=sm_100; cc=None | [gpu-architecture-resource-model.json L20](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/arch-feature/nvidia/blackwell/gpu-architecture-resource-model.json#L20-L20) |
| <a id="v-b8c72fd3db7f"></a>constraints.0 | If the kernel is GEMM-like and targets SM100, first ask whether a tcgen05/TMEM path exists in CUTLASS, CuTe DSL, Triton 3.6+, or a tracked PR. | blackwell；arch=blackwell; sm_arch=sm_100; cc=None | [gpu-architecture-resource-model.json L23](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/arch-feature/nvidia/blackwell/gpu-architecture-resource-model.json#L23-L23) |
| <a id="v-447c251e0d81"></a>constraints.1 | If the kernel is memory-bound, architecture differences mostly change the bandwidth/L2/occupancy tradeoff; coalescing and vectorized loads remain first checks. | blackwell；arch=blackwell; sm_arch=sm_100; cc=None | [gpu-architecture-resource-model.json L24](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/arch-feature/nvidia/blackwell/gpu-architecture-resource-model.json#L24-L24) |
| <a id="v-ff038e8de699"></a>constraints.2 | If the kernel is tail-limited, SM100 CLC may be the right primitive; on SM90/SM120 use persistent scheduling or tile splitting. | blackwell；arch=blackwell; sm_arch=sm_100; cc=None | [gpu-architecture-resource-model.json L25](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/arch-feature/nvidia/blackwell/gpu-architecture-resource-model.json#L25-L25) |
| <a id="v-d8aefb4bf10a"></a>constraints.3 | If porting from Hopper to Blackwell, do not just enlarge tiles. Re-check accumulator location, shared-memory usage, TMA overlap, and resident blocks. | blackwell；arch=blackwell; sm_arch=sm_100; cc=None | [gpu-architecture-resource-model.json L26](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/arch-feature/nvidia/blackwell/gpu-architecture-resource-model.json#L26-L26) |
| <a id="v-f83ab98d1e8f"></a>what | SM100 系列矩阵运算可使用 tcgen05.mma，CUTLASS 中有 UMMA 抽象。 | blackwell；arch=blackwell; sm_arch=sm_100; cc=None | [tcgen05-mma.json L20](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/arch-feature/nvidia/blackwell/tcgen05-mma.json#L20-L20) |
| <a id="v-6ea81bdbed93"></a>why_it_matters | Key differences from `wgmma`: | blackwell；arch=blackwell; sm_arch=sm_100; cc=None | [tcgen05-mma.json L21](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/arch-feature/nvidia/blackwell/tcgen05-mma.json#L21-L21) |
| <a id="v-434cf8c894bf"></a>semantics | 从描述符指定的操作数执行 MMA，累加目标在 TMEM，含两个 CTA group 形式。 | blackwell；arch=blackwell; sm_arch=sm_100; cc=None | [tcgen05-mma.json L25](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/instruction/nvidia/blackwell/tcgen05-mma.json#L25-L25) |
| <a id="v-afb5798ce430"></a>summary | NVIDIA B200 GPU Hardware Compute Specification Table | b200；arch=blackwell; sm_arch=sm_100; cc=10.0 | [b200.json L14](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/blackwell/b200.json#L14-L14) |
| <a id="v-668be64d2705"></a>gpcs | 8 count | b200；arch=blackwell; sm_arch=sm_100; cc=10.0 | [b200.json L84](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/blackwell/b200.json#L84-L84) |
| <a id="v-ec6cae0c1414"></a>sm_count | 148 count | b200；arch=blackwell; sm_arch=sm_100; cc=10.0 | [b200.json L85](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/blackwell/b200.json#L85-L85) |
| <a id="v-ab0614b321ce"></a>cuda_cores | 18944 count | b200；arch=blackwell; sm_arch=sm_100; cc=10.0 | [b200.json L86](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/blackwell/b200.json#L86-L86) |
| <a id="v-0812fea7ef2a"></a>tensor_cores | 592 count | b200；arch=blackwell; sm_arch=sm_100; cc=10.0 | [b200.json L87](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/blackwell/b200.json#L87-L87) |
| <a id="v-800279441dd3"></a>rt_cores | 148 count | b200；arch=blackwell; sm_arch=sm_100; cc=10.0 | [b200.json L88](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/blackwell/b200.json#L88-L88) |
| <a id="v-7d80c910c563"></a>texture_units | 592 count | b200；arch=blackwell; sm_arch=sm_100; cc=10.0 | [b200.json L89](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/blackwell/b200.json#L89-L89) |
| <a id="v-cf913c0b2474"></a>cuda_cores_per_sm | 128 /SM | b200；arch=blackwell; sm_arch=sm_100; cc=10.0 | [b200.json L90](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/blackwell/b200.json#L90-L90) |
| <a id="v-f7f919cf4a54"></a>tensor_cores_per_sm | 4 /SM | b200；arch=blackwell; sm_arch=sm_100; cc=10.0 | [b200.json L91](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/blackwell/b200.json#L91-L91) |
| <a id="v-d7b627192840"></a>rt_cores_per_sm | 1 /SM | b200；arch=blackwell; sm_arch=sm_100; cc=10.0 | [b200.json L92](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/blackwell/b200.json#L92-L92) |
| <a id="v-b2f28145f333"></a>usage_notes | utilization = measured throughput / the peak that matches the kernel's dominant compute type. | b200；arch=blackwell; sm_arch=sm_100; cc=10.0 | [b200.json L99](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/blackwell/b200.json#L99-L99) |
| <a id="v-76e98bb8cc00"></a>usage_notes | Values are architecture-analysis: verify against cudaDeviceProp or the vendor tool on the deployed GPU before hard-coding launch geometry. | b200；arch=blackwell; sm_arch=sm_100; cc=10.0 | [b200.json L100](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/blackwell/b200.json#L100-L100) |
| <a id="v-5e1b33867f65"></a>Overview | SM100 文档以双 SM 分摊 MMA 描述 CTA group::2。 | SM100 / Blackwell（SM100；B300 另核工具版本和 10.3 目标） | [2sm-cooperative.md L3](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/kernel-opt/hardware/2sm-cooperative.md?plain=1#L3-L6) |
| <a id="v-e848277136b9"></a>How It Works | 两个 CTA 在 cluster 中协作以增大 M tile；两边的 TMEM 生命周期与完成协议需一致。 | SM100 / Blackwell（SM100；B300 另核工具版本和 10.3 目标） | [2sm-cooperative.md L7](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/kernel-opt/hardware/2sm-cooperative.md?plain=1#L7-L18) |
| <a id="v-591dedf4959a"></a>PTX | 原 PTX 为示意，两个 CTA 的实际指令发行及操作数合同按 P12–P15。 | SM100 / Blackwell（SM100；B300 另核工具版本和 10.3 目标） | [2sm-cooperative.md L19](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/kernel-opt/hardware/2sm-cooperative.md?plain=1#L19-L26) |
| <a id="v-0233c4283e7d"></a>Requirements | cluster 与 CTA 配对须满足原目标的 launch 与布局条件；任务实例 10.3a 按另一个目标核。 | SM100 / Blackwell（SM100；B300 另核工具版本和 10.3 目标） | [2sm-cooperative.md L27](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/kernel-opt/hardware/2sm-cooperative.md?plain=1#L27-L32) |
| <a id="v-2e15ae267f3c"></a>Advantages | 示例 m256×n256×k16 把累加结果分给两 SM，减轻单 SM 的列预算。 | SM100 / Blackwell（SM100；B300 另核工具版本和 10.3 目标） | [2sm-cooperative.md L33](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/kernel-opt/hardware/2sm-cooperative.md?plain=1#L33-L38) |
| <a id="v-d619821571c7"></a>Overheads / Costs | 为此增加双边协议、片上通信与不能任意混用 group 的限制。 | SM100 / Blackwell（SM100；B300 另核工具版本和 10.3 目标） | [2sm-cooperative.md L39](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/kernel-opt/hardware/2sm-cooperative.md?plain=1#L39-L47) |
| <a id="v-a936ed0d0645"></a>When to Use — decide by *net* cost | 当单 SM 可放下且受同步限制时，双 SM 不必然加速；比较负载和总窗。 | SM100 / Blackwell（SM100；B300 另核工具版本和 10.3 目标） | [2sm-cooperative.md L48](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/kernel-opt/hardware/2sm-cooperative.md?plain=1#L48-L56) |
| <a id="v-a2c15b01ddd6"></a>Overview | 持久 kernel 尝试接管尚未派发的工作以缓和尾波。 | SM100 / Blackwell（SM100；B300 另核工具版本和 10.3 目标） | [clc.md L3](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/kernel-opt/hardware/clc.md?plain=1#L3-L12) |
| <a id="v-f8455235d4ae"></a>Static Scheduling vs CLC | 静态块分配遇到每 tile 时长不齐时可能留下空 SM；动态分派有自身成本。 | SM100 / Blackwell（SM100；B300 另核工具版本和 10.3 目标） | [clc.md L13](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/kernel-opt/hardware/clc.md?plain=1#L13-L42) |
| <a id="v-f329163194e4"></a>How CLC Works | 成功取消后才可按返回的工作索引执行，失败要保留结束分支。 | SM100 / Blackwell（SM100；B300 另核工具版本和 10.3 目标） | [clc.md L43](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/kernel-opt/hardware/clc.md?plain=1#L43-L120) |
| <a id="v-953f0894c496"></a>try_cancel API | try_cancel 请求和结果查询是异步协议，代码须经相应 PTX、目标和 barrier 复核。 | SM100 / Blackwell（SM100；B300 另核工具版本和 10.3 目标） | [clc.md L121](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/kernel-opt/hardware/clc.md?plain=1#L121-L145) |
| <a id="v-d4d6d0fe2b4a"></a>CUTLASS Integration | CUTLASS 的调度器、共享响应缓冲区及 pipeline 需要互相配合。 | SM100 / Blackwell（SM100；B300 另核工具版本和 10.3 目标） | [clc.md L146](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/kernel-opt/hardware/clc.md?plain=1#L146-L199) |
| <a id="v-7e0dd95141da"></a>CLC with 2-SM Cooperative Mode | 双 CTA 必须对接管的工作 tile 和退出决定保持一致。 | SM100 / Blackwell（SM100；B300 另核工具版本和 10.3 目标） | [clc.md L231](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/kernel-opt/hardware/clc.md?plain=1#L231-L261) |
| <a id="v-45cc0a52a4ed"></a>L2 Cache Swizzling with CLC | tile 遍历顺序影响 L2 局部性；着眼于实际邻接 tile 的访问和 hit/miss。 | SM100 / Blackwell（SM100；B300 另核工具版本和 10.3 目标） | [clc.md L262](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/kernel-opt/hardware/clc.md?plain=1#L262-L282) |
| <a id="v-79706e49a19c"></a>Comparison: CLC vs Software Persistent Scheduling | 硬件取消与全局原子工作队列的接口不同；作者的“零开销、最优”没有独立测法。 | SM100 / Blackwell（SM100；B300 另核工具版本和 10.3 目标） | [clc.md L283](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/kernel-opt/hardware/clc.md?plain=1#L283-L292) |

</details>

<a id="identity"></a>

### 芯片与实例身份

**历史规格**

| 板型或原架构 | 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- | --- |
| <a id="v-a668c8c1c915"></a>B200 | Compute Capability | B200 (GB200 / sm_100) = 10.0 (sm_100) | B300 vs B200 Key Differences · [hardware_specs_b300.md L81](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md?plain=1#L81) |
| <a id="v-65880a1cefcc"></a>B200 | Form Factor | Value = SXM6 | NVIDIA B200 Data Center GPU (GB200 / sm_100) / Memory Specifications · [hardware_specs_b200.md L41](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/b200/hardware-specs/hardware_specs_b200.md?plain=1#L41) |
| <a id="v-e7d1eaa83b95"></a>Blackwell / SM100 | Compute Capability | Value = 10.0 (sm_100) | Blackwell Data Center Architecture Key Parameters (sm_100) / Execution Units；Blackwell data center lineup · [hardware_specs_b200.md L76](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/b200/hardware-specs/hardware_specs_b200.md?plain=1#L76) |

<details>
<summary>历史记录的架构与指令适用范围</summary>

| 具名对象 | 原声明的供应商、架构或产品 | 准入条件 | 来源 |
| --- | --- | --- | --- |
| <a id="v-069c540f4ee4"></a>`2sm-cooperative` | nvidia / blackwell / sm_100 | feature=2sm-cooperative；availability=sm_arch=[sm_100] · 原记录未给 product | [2sm-cooperative.json L7](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/arch-feature/nvidia/blackwell/2sm-cooperative.json#L7-L7) |
| <a id="v-ecc1795c1189"></a>`clc` | nvidia / blackwell / sm_100 | feature=clc；availability=sm_arch=[sm_100] · 原记录未给 product | [clc.json L7](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/arch-feature/nvidia/blackwell/clc.json#L7-L7) |
| <a id="v-fa5d5e24e871"></a>`cuda-memory-hierarchy` | nvidia / blackwell / sm_100 | feature=cuda-memory-hierarchy；availability=sm_arch=[sm_100] · 原记录未给 product | [cuda-memory-hierarchy.json L7](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/arch-feature/nvidia/blackwell/cuda-memory-hierarchy.json#L7-L7) |
| <a id="v-68d32cda688f"></a>`gpu-architecture-resource-model` | nvidia / blackwell / sm_100 | feature=gpu-architecture-resource-model；availability=sm_arch=[sm_100] · 原记录未给 product | [gpu-architecture-resource-model.json L7](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/arch-feature/nvidia/blackwell/gpu-architecture-resource-model.json#L7-L7) |
| <a id="v-e0f805f6ebf3"></a>`mbarrier` | nvidia / blackwell / sm_100 | feature=mbarrier；availability=sm_arch=[sm_100] · 原记录未给 product | [mbarrier.json L7](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/arch-feature/nvidia/blackwell/mbarrier.json#L7-L7) |
| <a id="v-d37282df259e"></a>`nvfp4` | nvidia / blackwell / sm_100 | feature=nvfp4；availability=sm_arch=[sm_100] · 原记录未给 product | [nvfp4.json L7](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/arch-feature/nvidia/blackwell/nvfp4.json#L7-L7) |
| <a id="v-e967d48664ab"></a>`pdl-gdc` | nvidia / blackwell / sm_100 | feature=pdl-gdc；availability=sm_arch=[sm_100] · 原记录未给 product | [pdl-gdc.json L7](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/arch-feature/nvidia/blackwell/pdl-gdc.json#L7-L7) |
| <a id="v-6dce09eceb8f"></a>`tcgen05-mma` | nvidia / blackwell / sm_100 | feature=tcgen05-mma；availability=sm_arch=[sm_100] · 原记录未给 product | [tcgen05-mma.json L7](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/arch-feature/nvidia/blackwell/tcgen05-mma.json#L7-L7) |
| <a id="v-4d3b5a7bb26d"></a>`tma` | nvidia / blackwell / sm_100 | feature=tma；availability=sm_arch=[sm_100] · 原记录未给 product | [tma.json L7](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/arch-feature/nvidia/blackwell/tma.json#L7-L7) |
| <a id="v-fc0c75166a85"></a>`tmem` | nvidia / blackwell / sm_100 | feature=tmem；availability=sm_arch=[sm_100] · 原记录未给 product | [tmem.json L7](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/arch-feature/nvidia/blackwell/tmem.json#L7-L7) |
| <a id="v-545ffa105bf0"></a>`clusterlaunchcontrol-try-cancel` | nvidia / blackwell / sm_100 | isa=ptx；mnemonic=clusterlaunchcontrol.try_cancel；availability=sm_arch=[sm_100] · 原记录未给 product | [clusterlaunchcontrol-try-cancel.json L7](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/instruction/nvidia/blackwell/clusterlaunchcontrol-try-cancel.json#L7-L7) |
| <a id="v-899f2e7e1e2a"></a>`cp-async` | nvidia / blackwell / sm_100 | isa=ptx；mnemonic=cp.async；availability=sm_arch=[sm_100] · 原记录未给 product | [cp-async.json L7](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/instruction/nvidia/blackwell/cp-async.json#L7-L7) |
| <a id="v-78ae20037bae"></a>`cvt-rn` | nvidia / blackwell / sm_100 | isa=ptx；mnemonic=cvt.rn；availability=sm_arch=[sm_100] · 原记录未给 product | [cvt-rn.json L7](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/instruction/nvidia/blackwell/cvt-rn.json#L7-L7) |
| <a id="v-2ba24fb8fd75"></a>`ld-global` | nvidia / blackwell / sm_100 | isa=ptx；mnemonic=ld.global；availability=sm_arch=[sm_100] · 原记录未给 product | [ld-global.json L7](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/instruction/nvidia/blackwell/ld-global.json#L7-L7) |
| <a id="v-f2a93f436dc8"></a>`tcgen05-alloc` | nvidia / blackwell / sm_100 | isa=ptx；mnemonic=tcgen05.alloc；availability=sm_arch=[sm_100] · 原记录未给 product | [tcgen05-alloc.json L7](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/instruction/nvidia/blackwell/tcgen05-alloc.json#L7-L7) |
| <a id="v-f9195bf6e8f4"></a>`tcgen05-cp` | nvidia / blackwell / sm_100 | isa=ptx；mnemonic=tcgen05.cp；availability=sm_arch=[sm_100] · 原记录未给 product | [tcgen05-cp.json L7](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/instruction/nvidia/blackwell/tcgen05-cp.json#L7-L7) |
| <a id="v-fa62e458d4c1"></a>`tcgen05-dealloc` | nvidia / blackwell / sm_100 | isa=ptx；mnemonic=tcgen05.dealloc；availability=sm_arch=[sm_100] · 原记录未给 product | [tcgen05-dealloc.json L7](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/instruction/nvidia/blackwell/tcgen05-dealloc.json#L7-L7) |
| <a id="v-c5f5e0038ba5"></a>`tcgen05-fence-after-thread-sync` | nvidia / blackwell / sm_100 | isa=ptx；mnemonic=tcgen05.fence::after_thread_sync；availability=sm_arch=[sm_100] · 原记录未给 product | [tcgen05-fence-after-thread-sync.json L7](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/instruction/nvidia/blackwell/tcgen05-fence-after-thread-sync.json#L7-L7) |
| <a id="v-06711bb7df6f"></a>`tcgen05-ld` | nvidia / blackwell / sm_100 | isa=ptx；mnemonic=tcgen05.ld；availability=sm_arch=[sm_100] · 原记录未给 product | [tcgen05-ld.json L7](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/instruction/nvidia/blackwell/tcgen05-ld.json#L7-L7) |
| <a id="v-a8b078c1c6cd"></a>`tcgen05-mma` | nvidia / blackwell / sm_100 | isa=ptx；mnemonic=tcgen05.mma；availability=sm_arch=[sm_100] · 原记录未给 product | [tcgen05-mma.json L7](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/instruction/nvidia/blackwell/tcgen05-mma.json#L7-L7) |
| <a id="v-c91dcd012207"></a>`tcgen05-st` | nvidia / blackwell / sm_100 | isa=ptx；mnemonic=tcgen05.st；availability=sm_arch=[sm_100] · 原记录未给 product | [tcgen05-st.json L7](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/instruction/nvidia/blackwell/tcgen05-st.json#L7-L7) |
| <a id="v-c50304dd04b7"></a>`b200` | nvidia / blackwell / b200 / sm_100 / 10.0 | — | [b200.json L7](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/blackwell/b200.json#L7-L7) |

</details>

<a id="interconnect"></a>

### 互联与方向

**历史规格**

**B200**

| 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- |
| <a id="v-b0ae63787245"></a>PCIe | B200 (GB200 / sm_100) = Gen 5 | B300 vs B200 Key Differences · [hardware_specs_b300.md L78](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md?plain=1#L78) |
| <a id="v-006106b3e69c"></a>PCIe generation | SM100 (B200 Blackwell) = Gen 5 | Blackwell Ultra Architecture Key Parameters (sm_103) / Key Differences from SM100 (B200) · [hardware_specs_b300.md L113](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md?plain=1#L113) |
| <a id="v-5d30c4cbdf4f"></a>NVLink 5 | Value = 18 links × 100 GB/s = 1.8 TB/s (bidirectional) | NVIDIA B200 Data Center GPU (GB200 / sm_100) / Memory Specifications · [hardware_specs_b200.md L42](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/b200/hardware-specs/hardware_specs_b200.md?plain=1#L42) |
| <a id="v-1002acf82b95"></a>PCIe | Value = Gen 5.0 | NVIDIA B200 Data Center GPU (GB200 / sm_100) / Memory Specifications · [hardware_specs_b200.md L43](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/b200/hardware-specs/hardware_specs_b200.md?plain=1#L43) |

<a id="library-capacity"></a>

### 库按计算能力选用的容量

**固定软件选型或实现条件**

适用范围：CC 100（库或项目条件）；CUTLASS 或内嵌库选型表；相应版本的可用量。逐行是否扣除 driver 预留以源码注释为准。

| 参数或技术问题 | 值与原单位 | 证据 |
| --- | --- | --- |
| <a id="v-f9d11558696a"></a>SharedMemPerCC | 227 KB as documented | [library.py L1212](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/library.py#L1212) · [library.py L1110](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/library.py#L1110) · [library.py L1188](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/library.py#L1188) · [library.py L1212](https://github.com/NVIDIA/cutlass/blob/39b352fa9341cd39e5e0fa90721e6f09c751c8ff/python/cutlass_library/library.py#L1212) · [library.py L1212](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/library.py#L1212) · [library.py L1212](https://github.com/NVIDIA/cutlass/blob/982748aa7356fa838c2ea4994ddcb0b2a4b4cefa/python/cutlass_library/library.py#L1212) · [library.py L1188](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/library.py#L1188) · [library.py L1212](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/library.py#L1212) |

<a id="memory"></a>

### 显存与带宽

**历史规格**

| 板型或原架构 | 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- | --- |
| <a id="v-84d5ebedea80"></a>B200 | VRAM | B200 (GB200 / sm_100) = 180 GB HBM3e | B300 vs B200 Key Differences · [hardware_specs_b300.md L70](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md?plain=1#L70) |
| <a id="v-680549456de1"></a>B200 | Memory capacity | SM100 (B200 Blackwell) = 180 GB | Blackwell Ultra Architecture Key Parameters (sm_103) / Key Differences from SM100 (B200) · [hardware_specs_b300.md L112](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md?plain=1#L112) |
| <a id="v-f790289419a6"></a>B200 | VRAM | Value = 180 GB HBM3e (DGX B200: 1,440 GB total / 8 GPUs) GB, B | NVIDIA B200 Data Center GPU (GB200 / sm_100) / Memory Specifications · [hardware_specs_b200.md L37](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/b200/hardware-specs/hardware_specs_b200.md?plain=1#L37) |
| <a id="v-fdd11147e95f"></a>B200 | Memory Bandwidth | Value = 8.0 TB/s | NVIDIA B200 Data Center GPU (GB200 / sm_100) / Memory Specifications · [hardware_specs_b200.md L38](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/b200/hardware-specs/hardware_specs_b200.md?plain=1#L38) |
| <a id="v-ebe1a5bc7946"></a>B200 | Shared Memory Capacity | Value = Up to 228 KB per SM; 227 KB addressable per block | NVIDIA B200 Data Center GPU (GB200 / sm_100) / Compute Units · [hardware_specs_b200.md L62](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/b200/hardware-specs/hardware_specs_b200.md?plain=1#L62) |
| <a id="v-20abc00c3898"></a>Blackwell / SM100 | Shared Memory Capacity | Value = Up to 228 KB per SM | Blackwell Data Center Architecture Key Parameters (sm_100) / Execution Units；A block can address up to 227 KB after CUDA's 1 KB reservation · [hardware_specs_b200.md L84](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/b200/hardware-specs/hardware_specs_b200.md?plain=1#L84) |
| <a id="v-abd810de8c43"></a>Blackwell / SM100 | HBM3e | Size = 180 GB；Bandwidth/Latency = 8.0 TB/s | Blackwell Data Center Architecture Key Parameters (sm_100) / Memory Hierarchy；Extremely high bandwidth; still a bottleneck for pure streaming kernels · [hardware_specs_b200.md L108](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/b200/hardware-specs/hardware_specs_b200.md?plain=1#L108) |

<details>
<summary>历史字段</summary>

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="v-37185293bc34"></a>capacity_gb | 180 GB | b200；arch=blackwell; sm_arch=sm_100; cc=10.0 | [b200.json L79](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/blackwell/b200.json#L79-L79) |
| <a id="v-4a22433a7f95"></a>shared_memory_kb_per_sm | 228 KB/SM | b200；arch=blackwell; sm_arch=sm_100; cc=10.0 | [b200.json L94](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/blackwell/b200.json#L94-L94) |
| <a id="v-3bfab369523e"></a>Overview | tensor map 让硬件按布局执行异步 tile 搬运。 | SM100 / Blackwell（SM100；B300 另核工具版本和 10.3 目标） | [tma.md L3](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/kernel-opt/hardware/tma.md?plain=1#L3-L8) |
| <a id="v-8ec132748d76"></a>Key Properties | 原表的“256 B/元素”“所有 tcgen05 需 128B swizzle”和任意 FP32↔BF16/FP16 转换缺少 CUDA API 依据；以 P21 的 dtype 与 box/stride 条件为准。 | SM100 / Blackwell（SM100；B300 另核工具版本和 10.3 目标） | [tma.md L9](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/kernel-opt/hardware/tma.md?plain=1#L9-L21) |
| <a id="v-4c6bd1d34cb7"></a>TMA Descriptor | host 编码 tensor map，把 rank、base、byte strides、box 和 interleave/swizzle 一并核。 | SM100 / Blackwell（SM100；B300 另核工具版本和 10.3 目标） | [tma.md L22](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/kernel-opt/hardware/tma.md?plain=1#L22-L90) |
| <a id="v-fc09f404d0d7"></a>Asynchronous Copy Operations | load 与 store 的完成机制不同，不能互换 arrival 和 bulk group 等待。 | SM100 / Blackwell（SM100；B300 另核工具版本和 10.3 目标） | [tma.md L91](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/kernel-opt/hardware/tma.md?plain=1#L91-L151) |
| <a id="v-ee381055068a"></a>mbarrier Synchronization | 为正确的 barrier 阶段登记字节并等待。 | SM100 / Blackwell（SM100；B300 另核工具版本和 10.3 目标） | [tma.md L152](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/kernel-opt/hardware/tma.md?plain=1#L152-L240) |
| <a id="v-48bf342bfc03"></a>TMA Multicast | multicast 要求同 cluster 确定收件者、rank mask 和各自完成条件；输入 tile 被共享不蕴含固定 DRAM 节省倍数。 | SM100 / Blackwell（SM100；B300 另核工具版本和 10.3 目标） | [tma.md L241](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/kernel-opt/hardware/tma.md?plain=1#L241-L290) |
| <a id="v-830faaa50386"></a>Blackwell-Specific Enhancements | Blackwell 的 cluster/CTA-group 变体按支持表、rank 与 operand 检查。 | SM100 / Blackwell（SM100；B300 另核工具版本和 10.3 目标） | [tma.md L291](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/kernel-opt/hardware/tma.md?plain=1#L291-L322) |
| <a id="v-682495bc2082"></a>Performance Considerations | 原稿建议 3–5 stages 是策略假设，随 SMEM、延迟和并发变化；128B/swizzle 或固定节省倍数无通用保证。 | SM100 / Blackwell（SM100；B300 另核工具版本和 10.3 目标） | [tma.md L323](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/kernel-opt/hardware/tma.md?plain=1#L323-L332) |
| <a id="v-b72b64c8e748"></a>CuTe-DSL Example | 示例属于 CuTe DSL 代码，前期资料 以真实包和 kernel 核生效路径。 | SM100 / Blackwell（SM100；B300 另核工具版本和 10.3 目标） | [tma.md L333](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/kernel-opt/hardware/tma.md?plain=1#L333-L358) |

</details>

<a id="numeric-behavior"></a>

FP4/FP6 的表 VI 累加栏写 FP16，正文 §VI.B 写 .f32 输出与 FP32 accumulation。该原件保留两种记载，核实需同一构建的 descriptor、SASS 与实际输入输出。[B200 论文的原段](../../microbench/nvidia/B200/instructions.md#v-31e9c0adc69e)

### 精度、数值转换与输入宽度

**历史规格**

**B200**

| 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- |
| <a id="v-e60a88a1c464"></a>FP8 (Tensor Core, FP32 Accumulate) | Peak TFLOPS / TOPS = 4,500.0 TFLOPS；With 2:4 Sparsity = 9,000.0 TFLOPS | NVIDIA B200 Data Center GPU (GB200 / sm_100)；Inference / low-precision training · [hardware_specs_b200.md L29](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/b200/hardware-specs/hardware_specs_b200.md?plain=1#L29) · [FP8 dense，tensor-core，b200, blackwell, sm_100, 10.0，b200.json L54](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/blackwell/b200.json#L54-L54) · [FP8 2:4，tensor-core，b200, blackwell, sm_100, 10.0，b200.json L56](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/blackwell/b200.json#L56-L56) |
| <a id="v-bfb13079c494"></a>FP4 (Tensor Core, FP32 Accumulate) | Peak TFLOPS / TOPS = 9,000.0 TOPS；With 2:4 Sparsity = 18,000.0 TOPS | NVIDIA B200 Data Center GPU (GB200 / sm_100)；NVFP4 / MXFP4 quantized inference · [hardware_specs_b200.md L30](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/b200/hardware-specs/hardware_specs_b200.md?plain=1#L30) · [FP4 dense，tensor-core，b200, blackwell, sm_100, 10.0，b200.json L63](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/blackwell/b200.json#L63-L63) · [FP4 2:4，tensor-core，b200, blackwell, sm_100, 10.0，b200.json L65](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/blackwell/b200.json#L65-L65) |

<details>
<summary>历史字段</summary>

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="v-6f4540cc77cb"></a>what | E2M1 元素结合块 scale，编码与累加精度需分别记录。 | blackwell；arch=blackwell; sm_arch=sm_100; cc=None | [nvfp4.json L20](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/arch-feature/nvidia/blackwell/nvfp4.json#L20-L20) |
| <a id="v-d94a95c53f90"></a>why_it_matters | Defines a capability of blackwell that a kernel must target explicitly; the constraints below are hardware-imposed, not tuning choices. | blackwell；arch=blackwell; sm_arch=sm_100; cc=None | [nvfp4.json L21](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/arch-feature/nvidia/blackwell/nvfp4.json#L21-L21) |
| <a id="v-0ea581a20204"></a>semantics | 示例为两个打包 FP4 元素的转换，需依官方指令类型核验。 | blackwell；arch=blackwell; sm_arch=sm_100; cc=None | [cvt-rn.json L24](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/instruction/nvidia/blackwell/cvt-rn.json#L24-L24) |
| <a id="v-5356ee137e03"></a>Overview | FP4 payload、block scale 和累加 dtype 单列。 | SM100 / Blackwell（SM100；B300 另核工具版本和 10.3 目标） | [nvfp4.md L3](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/kernel-opt/hardware/nvfp4.md?plain=1#L3-L6) |
| <a id="v-4cd5069ead92"></a>Format Details | E2M1 表示值含符号，有限非负值 0、0.5、1、1.5、2、3、4、6；有符号零与 block scale 需分别处理。 | SM100 / Blackwell（SM100；B300 另核工具版本和 10.3 目标） | [nvfp4.md L7](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/kernel-opt/hardware/nvfp4.md?plain=1#L7-L19) |
| <a id="v-1b5784dd2bd0"></a>tcgen05 Variants for FP4 | 原表把两类 block-scale 路径同列“4× Hopper”，缺操作数、被除数和测量窗，不作通用加速。 | SM100 / Blackwell（SM100；B300 另核工具版本和 10.3 目标） | [nvfp4.md L20](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/kernel-opt/hardware/nvfp4.md?plain=1#L20-L26) |
| <a id="v-614f0846b474"></a>PTX for FP4 Conversion | 打包转换需按实际 PTX 目标核 lane 与低/高 nibble；示意语法本身不证 lowering。 | SM100 / Blackwell（SM100；B300 另核工具版本和 10.3 目标） | [nvfp4.md L27](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/kernel-opt/hardware/nvfp4.md?plain=1#L27-L36) |
| <a id="v-950d4472a8d0"></a>NVFP4 vs MXFP4 | 此资料列 NVFP4 16 元素 E4M3 scale、MXFP4 32 元素 UE8M0 scale。两种尺度精度不同，误差仍随量化输入。 | SM100 / Blackwell（SM100；B300 另核工具版本和 10.3 目标） | [nvfp4.md L37](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/kernel-opt/hardware/nvfp4.md?plain=1#L37-L45) |

</details>

<a id="on-chip-memory"></a>

### 片上存储

**固定实验或项目说明**

| 原操作、字段或问题 | 数值、原单位或判断 | 原卡、方法及输入 | 原件 |
| --- | --- | --- | --- |
| <a id="v-808612339308"></a>aggregate SMEM BW | 35.05 TB/s | B200 · 作者 roofline 模型；decimal bandwidth，SMEM 局部 roof=128 B/clk/SM · L26–53；保留 · 模型输入或推算；非本表实测 | [hadamard_roofline_analysis.md L50](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/hadamard_roofline_analysis.md?plain=1#L50) |
| <a id="v-a303e220d258"></a>SMEM / GMEM | 4.38x × | B200 · 作者 roofline 模型；decimal bandwidth，SMEM 局部 roof=128 B/clk/SM · L26–53；保留 · 模型输入或推算；非本表实测 | [hadamard_roofline_analysis.md L50](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/hadamard_roofline_analysis.md?plain=1#L50) |

<details>
<summary>历史规格</summary>

| 板型或原架构 | 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- | --- |
| <a id="v-286df601084d"></a>B200 | TMEM | SM100 (B200 Blackwell) = Supported | Blackwell Ultra Architecture Key Parameters (sm_103) / Key Differences from SM100 (B200) · [hardware_specs_b300.md L115](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md?plain=1#L115) |
| <a id="v-9b938ce12078"></a>B200 | L2 Cache | Value = 126 MB | NVIDIA B200 Data Center GPU (GB200 / sm_100) / Memory Specifications · [hardware_specs_b200.md L39](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/b200/hardware-specs/hardware_specs_b200.md?plain=1#L39) |
| <a id="v-f1efd9d4051a"></a>B200 | Register File per SM | Value = 256 KB | NVIDIA B200 Data Center GPU (GB200 / sm_100) / Compute Units · [hardware_specs_b200.md L60](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/b200/hardware-specs/hardware_specs_b200.md?plain=1#L60) |
| <a id="v-1ec3e44776a4"></a>B200 | Unified L1 | Texture / Shared Memory Pool / Value = 256 KB per SM | NVIDIA B200 Data Center GPU (GB200 / sm_100) / Compute Units · [hardware_specs_b200.md L61](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/b200/hardware-specs/hardware_specs_b200.md?plain=1#L61) |
| <a id="v-11489b808470"></a>B200 | Total Register File | Value = 37,888 KB | NVIDIA B200 Data Center GPU (GB200 / sm_100) / Compute Units · [hardware_specs_b200.md L63](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/b200/hardware-specs/hardware_specs_b200.md?plain=1#L63) |
| <a id="v-01098f52c1f3"></a>B200 | Total Unified L1 | Texture / Shared Memory Pool / Value = 37,888 KB (148 × 256 KB) | NVIDIA B200 Data Center GPU (GB200 / sm_100) / Compute Units · [hardware_specs_b200.md L64](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/b200/hardware-specs/hardware_specs_b200.md?plain=1#L64) |
| <a id="v-cfc81fe0328b"></a>Blackwell / SM100 | Register File per SM | Value = 256 KB | Blackwell Data Center Architecture Key Parameters (sm_100) / Execution Units；Core constraint for register pressure and occupancy · [hardware_specs_b200.md L81](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/b200/hardware-specs/hardware_specs_b200.md?plain=1#L81) |
| <a id="v-a497ca6d3601"></a>Blackwell / SM100 | Unified L1 | Texture / Shared Memory Pool / Value = 256 KB per SM | Blackwell Data Center Architecture Key Parameters (sm_100) / Execution Units；Same maximum combined capacity as Hopper · [hardware_specs_b200.md L83](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/b200/hardware-specs/hardware_specs_b200.md?plain=1#L83) |
| <a id="v-d464dab2f350"></a>B200 | TMEM (Tensor Memory) | SM100 (B200 Data Center) = Supported | Blackwell Data Center Architecture Key Parameters (sm_100) / Key Differences from SM120 Client Blackwell · [hardware_specs_b200.md L92](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/b200/hardware-specs/hardware_specs_b200.md?plain=1#L92) |
| <a id="v-97efcf5d1b06"></a>Blackwell / SM100 | Shared Memory | Size = Up to 228 KB per SM (256 KB combined pool)；Bandwidth/Latency = High throughput Bandwidth/Latency | Blackwell Data Center Architecture Key Parameters (sm_100) / Memory Hierarchy；Bank conflicts impact performance · [hardware_specs_b200.md L105](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/b200/hardware-specs/hardware_specs_b200.md?plain=1#L105) |
| <a id="v-a7f359b88f56"></a>Blackwell / SM100 | L1/TEX Cache | Size = Shares physical SRAM with Shared Memory；Bandwidth/Latency = Medium Bandwidth/Latency | Blackwell Data Center Architecture Key Parameters (sm_100) / Memory Hierarchy；Automatic caching of global loads · [hardware_specs_b200.md L106](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/b200/hardware-specs/hardware_specs_b200.md?plain=1#L106) |
| <a id="v-5c4db242c7a8"></a>Blackwell / SM100 | L2 Cache | Size = 126 MB；Bandwidth/Latency = Medium Bandwidth/Latency | Blackwell Data Center Architecture Key Parameters (sm_100) / Memory Hierarchy；Very large L2 benefits working set locality · [hardware_specs_b200.md L107](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/b200/hardware-specs/hardware_specs_b200.md?plain=1#L107) |

</details>

<details>
<summary>历史字段</summary>

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="v-161702082114"></a>what | 硬件异步搬运 global/shared 间数据，记录给出多维与 multicast 参数。 | blackwell；arch=blackwell; sm_arch=sm_100; cc=None | [tma.json L20](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/arch-feature/nvidia/blackwell/tma.json#L20-L20) |
| <a id="v-dc84a2461b34"></a>why_it_matters | TMA offloads data movement from CUDA cores entirely -- a single thread issues the transfer, and the TMA hardware engine handles the multi-dimensional copy, address calculation, out-of-bounds clamping, and format conversion. | blackwell；arch=blackwell; sm_arch=sm_100; cc=None | [tma.json L21](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/arch-feature/nvidia/blackwell/tma.json#L21-L21) |
| <a id="v-4130706f358e"></a>parameters.transfer_direction | GMEM &lt;-&gt; SMEM (bidirectional) | blackwell；arch=blackwell; sm_arch=sm_100; cc=None | [tma.json L23](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/arch-feature/nvidia/blackwell/tma.json#L23-L23) |
| <a id="v-b918b765f2e7"></a>parameters.dimensionality | 1D to 5D tensor copies | blackwell；arch=blackwell; sm_arch=sm_100; cc=None | [tma.json L24](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/arch-feature/nvidia/blackwell/tma.json#L24-L24) |
| <a id="v-b3cc17e7793a"></a>parameters.max_transfer_size | Up to 256 bytes per element, tiles up to 128x256 | blackwell；arch=blackwell; sm_arch=sm_100; cc=None | [tma.json L25](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/arch-feature/nvidia/blackwell/tma.json#L25-L25) |
| <a id="v-daadea707dd5"></a>parameters.swizzle_modes | None, 32B, 64B, 128B (128B required for tcgen05) | blackwell；arch=blackwell; sm_arch=sm_100; cc=None | [tma.json L26](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/arch-feature/nvidia/blackwell/tma.json#L26-L26) |
| <a id="v-c344eb0e6c51"></a>parameters.format_conversion | FP32&lt;-&gt;BF16, FP32&lt;-&gt;FP16 during transfer | blackwell；arch=blackwell; sm_arch=sm_100; cc=None | [tma.json L27](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/arch-feature/nvidia/blackwell/tma.json#L27-L27) |
| <a id="v-a373da7e3e36"></a>parameters.multicast | Single GMEM tile -&gt; multiple CTAs in a cluster | blackwell；arch=blackwell; sm_arch=sm_100; cc=None | [tma.json L28](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/arch-feature/nvidia/blackwell/tma.json#L28-L28) |
| <a id="v-c2f76e294748"></a>parameters.synchronization | mbarrier-based (arrive/wait) | blackwell；arch=blackwell; sm_arch=sm_100; cc=None | [tma.json L29](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/arch-feature/nvidia/blackwell/tma.json#L29-L29) |
| <a id="v-9c92f3f5ff32"></a>parameters.thread_requirement | Single thread issues the operation | blackwell；arch=blackwell; sm_arch=sm_100; cc=None | [tma.json L30](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/arch-feature/nvidia/blackwell/tma.json#L30-L30) |
| <a id="v-d1bc2b7686f7"></a>what | SM100 分析文记载每 SM 256KB TMEM，可放 tcgen05.mma 累加器，部署规格另证。 | blackwell；arch=blackwell; sm_arch=sm_100; cc=None | [tmem.json L20](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/arch-feature/nvidia/blackwell/tmem.json#L20-L20) |
| <a id="v-3a7945f9a443"></a>why_it_matters | Defines a capability of blackwell that a kernel must target explicitly; the constraints below are hardware-imposed, not tuning choices. | blackwell；arch=blackwell; sm_arch=sm_100; cc=None | [tmem.json L21](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/arch-feature/nvidia/blackwell/tmem.json#L21-L21) |
| <a id="v-79bf38d4f257"></a>semantics | 条目涵盖异步 tensor copy 和 cluster multicast；具体方向和变体见原 syntax。 | blackwell；arch=blackwell; sm_arch=sm_100; cc=None | [cp-async.json L25](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/instruction/nvidia/blackwell/cp-async.json#L25-L25) |
| <a id="v-468e8dceca3c"></a>semantics | 区分 cache hint、一次性流式读取和向量读；hint 的硬件效果需要测量。 | blackwell；arch=blackwell; sm_arch=sm_100; cc=None | [ld-global.json L26](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/instruction/nvidia/blackwell/ld-global.json#L26-L26) |
| <a id="v-82bc946be7eb"></a>semantics | 分配 TMEM columns。 | blackwell；arch=blackwell; sm_arch=sm_100; cc=None | [tcgen05-alloc.json L24](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/instruction/nvidia/blackwell/tcgen05-alloc.json#L24-L24) |
| <a id="v-871df5daf1e8"></a>semantics | 将 SMEM 侧数据转往 TMEM。 | blackwell；arch=blackwell; sm_arch=sm_100; cc=None | [tcgen05-cp.json L24](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/instruction/nvidia/blackwell/tcgen05-cp.json#L24-L24) |
| <a id="v-e1d8fa411808"></a>semantics | 释放已分配 TMEM。 | blackwell；arch=blackwell; sm_arch=sm_100; cc=None | [tcgen05-dealloc.json L24](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/instruction/nvidia/blackwell/tcgen05-dealloc.json#L24-L24) |
| <a id="v-0044d3401f37"></a>semantics | 从 TMEM 读入寄存器。 | blackwell；arch=blackwell; sm_arch=sm_100; cc=None | [tcgen05-ld.json L24](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/instruction/nvidia/blackwell/tcgen05-ld.json#L24-L24) |
| <a id="v-d30f235d7e3e"></a>semantics | 将寄存器数据写入 TMEM。 | blackwell；arch=blackwell; sm_arch=sm_100; cc=None | [tcgen05-st.json L24](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/instruction/nvidia/blackwell/tcgen05-st.json#L24-L24) |
| <a id="v-fe334ee6fb3e"></a>l2_cache_mb | 126 MB | b200；arch=blackwell; sm_arch=sm_100; cc=10.0 | [b200.json L80](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/blackwell/b200.json#L80-L80) |
| <a id="v-399b8545903c"></a>register_file_kb_per_sm | 256 KB/SM | b200；arch=blackwell; sm_arch=sm_100; cc=10.0 | [b200.json L93](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/blackwell/b200.json#L93-L93) |
| <a id="v-c57c3a06e876"></a>register_file_kb_total | 37888 KB | b200；arch=blackwell; sm_arch=sm_100; cc=10.0 | [b200.json L95](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/blackwell/b200.json#L95-L95) |
| <a id="v-4274c4b4d2d2"></a>What To Inspect | 把单位有效元素所需 sectors、shared bank conflicts、长 scoreboard 与 async wait 分开查，分别尝试布局或预取改动。 | SM100 / Blackwell（SM100；B300 另核工具版本和 10.3 目标） | [cuda-memory-hierarchy.md L6](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/kernel-opt/hardware/cuda-memory-hierarchy.md?plain=1#L6-L16) |
| <a id="v-a80ccf3b2465"></a>Minimal Debug Snippet | 代码片段用于比较资源分配；编译产物、目标和输入另核。 | SM100 / Blackwell（SM100；B300 另核工具版本和 10.3 目标） | [cuda-memory-hierarchy.md L17](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/kernel-opt/hardware/cuda-memory-hierarchy.md?plain=1#L17-L26) |
| <a id="v-c5971f543180"></a>Overview | TMEM 是独立的累加及 operand 地址空间，生命周期和 shared memory 分开。 | SM100 / Blackwell（SM100；B300 另核工具版本和 10.3 目标） | [tmem.md L3](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/kernel-opt/hardware/tmem.md?plain=1#L3-L6) |
| <a id="v-2d0864d42fae"></a>Architecture Layout | 原模型 128 行×512 列×4 byte=256 KiB/SM，每列 512 B；lane 对应仍取决于实际数据布局。 | SM100 / Blackwell（SM100；B300 另核工具版本和 10.3 目标） | [tmem.md L7](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/kernel-opt/hardware/tmem.md?plain=1#L7-L47) |
| <a id="v-14e9ccde3f58"></a>Allocation and Deallocation Lifecycle | 资源申请以列为单位；合法 nCols 与释放确认查 P12、P13。 | SM100 / Blackwell（SM100；B300 另核工具版本和 10.3 目标） | [tmem.md L48](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/kernel-opt/hardware/tmem.md?plain=1#L48-L129) |
| <a id="v-8dc7791cd945"></a>Data Movement Operations | tcgen05.ld/st 对寄存器与 TMEM 搬运；cp 等指令的源空间和可发表语法按各自 PTX。 | SM100 / Blackwell（SM100；B300 另核工具版本和 10.3 目标） | [tmem.md L130](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/kernel-opt/hardware/tmem.md?plain=1#L130-L205) |
| <a id="v-b9272bd17c52"></a>Double-Buffering with TMEM | 双缓冲容量例：128×128 FP32 占 128 列；128×256 占 256 列，两份占满 512，余量为零。128×192 的 192 个数据列不等于可按 192 调用 alloc；P13 要求合法分配粒度。 | SM100 / Blackwell（SM100；B300 另核工具版本和 10.3 目标） | [tmem.md L206](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/kernel-opt/hardware/tmem.md?plain=1#L206-L281) |
| <a id="v-64646e49605e"></a>TMEM in the CUTLASS Abstraction | CUTLASS 中对象布局与 TMEM 地址的生命周期相配合；占位代码移交 前期资料 查固定源。 | SM100 / Blackwell（SM100；B300 另核工具版本和 10.3 目标） | [tmem.md L294](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/kernel-opt/hardware/tmem.md?plain=1#L294-L317) |
| <a id="v-4f7373ae5a1f"></a>Common Pitfalls | 过量分配须看 API/真实返回，不能把作者“静默损坏或崩溃”当确定硬件行为。 | SM100 / Blackwell（SM100；B300 另核工具版本和 10.3 目标） | [tmem.md L318](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/kernel-opt/hardware/tmem.md?plain=1#L318-L324) |

</details>

<a id="power-thermal"></a>

### 功耗、稳态和温度

**历史规格**

**B200**

| 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- |
| <a id="v-dc5e97b63865"></a>TDP | B200 (GB200 / sm_100) = 1,000 W | B300 vs B200 Key Differences · [hardware_specs_b300.md L79](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md?plain=1#L79) |
| <a id="v-9bd9ed5b9a17"></a>Cooling | B200 (GB200 / sm_100) = Air/Liquid | B300 vs B200 Key Differences · [hardware_specs_b300.md L80](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md?plain=1#L80) |
| <a id="v-73480315d558"></a>TDP | Value = 1,000 W (max 1,200 W) | NVIDIA B200 Data Center GPU (GB200 / sm_100) / Memory Specifications · [hardware_specs_b200.md L40](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/b200/hardware-specs/hardware_specs_b200.md?plain=1#L40) |

<a id="roofline"></a>

### 计算访存比与脊点

**历史规格**

**B200** · Roofline Analysis Assistance / Identifying Bottlenecks

| 参数 | 值与原单位 | 出处 |
| --- | --- | --- |
| <a id="v-3230a6a49616"></a>B200 | Precision = FP16/BF16 Tensor；Ridge Point (FLOPs/Byte) = 2,250 / 8.0 ≈ 281 | [hardware_specs_b200.md L145](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/b200/hardware-specs/hardware_specs_b200.md?plain=1#L145) |
| <a id="v-a3afc1e48cfa"></a>B200 | Precision = FP8 Tensor；Ridge Point (FLOPs/Byte) = 4,500 / 8.0 ≈ 563 | [hardware_specs_b200.md L146](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/b200/hardware-specs/hardware_specs_b200.md?plain=1#L146) |
| <a id="v-6c0993e0a492"></a>B200 | Precision = FP4 Tensor；Ridge Point (FLOPs/Byte) = 9,000 / 8.0 ≈ 1,125 | [hardware_specs_b200.md L147](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/b200/hardware-specs/hardware_specs_b200.md?plain=1#L147) |
| <a id="v-10949346bcb5"></a>B200 | Precision = FP32 CUDA；Ridge Point (FLOPs/Byte) = 75.0 / 8.0 ≈ 9.4 | [hardware_specs_b200.md L148](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/b200/hardware-specs/hardware_specs_b200.md?plain=1#L148) |
| <a id="v-67b93ab1772b"></a>B200 | Precision = TF32 Tensor；Ridge Point (FLOPs/Byte) = 1,100 / 8.0 ≈ 138 | [hardware_specs_b200.md L149](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/b200/hardware-specs/hardware_specs_b200.md?plain=1#L149) |

<a id="synchronization"></a>

### 同步与参与条件

<details>
<summary>历史字段</summary>

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="v-80eb7b5f7104"></a>what | 持久 CTA 借助 CLC 动态取得工作。 | blackwell；arch=blackwell; sm_arch=sm_100; cc=None | [clc.json L20](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/arch-feature/nvidia/blackwell/clc.json#L20-L20) |
| <a id="v-59361c09a18b"></a>why_it_matters | With CLC, persistent CTAs dynamically request work from a hardware queue, enabling: | blackwell；arch=blackwell; sm_arch=sm_100; cc=None | [clc.json L21](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/arch-feature/nvidia/blackwell/clc.json#L21-L21) |
| <a id="v-d91d03236f2e"></a>what | 共享内存中的 64-bit mbarrier 可对接异步生产者/消费者。 | blackwell；arch=blackwell; sm_arch=sm_100; cc=None | [mbarrier.json L20](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/arch-feature/nvidia/blackwell/mbarrier.json#L20-L20) |
| <a id="v-3a5b92c95734"></a>why_it_matters | Defines a capability of blackwell that a kernel must target explicitly; the constraints below are hardware-imposed, not tuning choices. | blackwell；arch=blackwell; sm_arch=sm_100; cc=None | [mbarrier.json L21](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/arch-feature/nvidia/blackwell/mbarrier.json#L21-L21) · [pdl-gdc.json L21](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/arch-feature/nvidia/blackwell/pdl-gdc.json#L21-L21) |
| <a id="v-8ce5fb3e4a8f"></a>what | 依赖 kernel 可依赖主 kernel 发出的信号实现部分重叠。 | blackwell；arch=blackwell; sm_arch=sm_100; cc=None | [pdl-gdc.json L20](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/arch-feature/nvidia/blackwell/pdl-gdc.json#L20-L20) |
| <a id="v-e3ab98e5352c"></a>semantics | 持久 kernel 的下一 tile 获取；try_cancel 自身的取消成功状态应依官方 PTX 细节核实。 | blackwell；arch=blackwell; sm_arch=sm_100; cc=None | [clusterlaunchcontrol-try-cancel.json L24](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/instruction/nvidia/blackwell/clusterlaunchcontrol-try-cancel.json#L24-L24) |
| <a id="v-7f55401f6690"></a>semantics | 在既有线程同步后建立 tcgen05 所需顺序，精确 scope 需查官方 PTX。 | blackwell；arch=blackwell; sm_arch=sm_100; cc=None | [tcgen05-fence-after-thread-sync.json L24](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/instruction/nvidia/blackwell/tcgen05-fence-after-thread-sync.json#L24-L24) |
| <a id="v-9cef71c4f449"></a>Overview | 共享内存中的 64-bit barrier 可把异步事务与线程到达关联起来。 | SM100 / Blackwell（SM100；B300 另核工具版本和 10.3 目标） | [mbarrier.md L3](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/kernel-opt/hardware/mbarrier.md?plain=1#L3-L6) |
| <a id="v-227d792f7c67"></a>Key Operations | 区分 init、arrive/expect_tx、try_wait。参与者、事务字节和对象范围决定阶段能否完成。 | SM100 / Blackwell（SM100；B300 另核工具版本和 10.3 目标） | [mbarrier.md L7](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/kernel-opt/hardware/mbarrier.md?plain=1#L7-L25) |
| <a id="v-fb471a68de63"></a>Phase/Parity Semantics | 多阶段复用时跟踪 parity，避免将旧阶段的完成认作新 tile 到达。 | SM100 / Blackwell（SM100；B300 另核工具版本和 10.3 目标） | [mbarrier.md L26](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/kernel-opt/hardware/mbarrier.md?plain=1#L26-L46) |
| <a id="v-ca8adc681941"></a>TMA Integration | TMA load 将预期事务量挂在匹配阶段，消费者按该 barrier 等待。 | SM100 / Blackwell（SM100；B300 另核工具版本和 10.3 目标） | [mbarrier.md L47](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/kernel-opt/hardware/mbarrier.md?plain=1#L47-L63) |
| <a id="v-6a50ca368223"></a>Pitfalls | 初始化可见性、目标地址空间和 cluster/CTA 范围需核；不能只靠同名屏障。 | SM100 / Blackwell（SM100；B300 另核工具版本和 10.3 目标） | [mbarrier.md L64](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/kernel-opt/hardware/mbarrier.md?plain=1#L64-L70) |
| <a id="v-1b21189d70a3"></a>Overview | 程序化依赖 launch 可让后一 kernel 的独立准备部分与前一 kernel 尾部重叠。 | SM100 / Blackwell（SM100；B300 另核工具版本和 10.3 目标） | [pdl-gdc.md L3](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/kernel-opt/hardware/pdl-gdc.md?plain=1#L3-L6) |
| <a id="v-d55579919d4d"></a>How It Works | 生产者发出触发与消费者等待前驱数据是两件事，读依赖数据须完成相应等待。 | SM100 / Blackwell（SM100；B300 另核工具版本和 10.3 目标） | [pdl-gdc.md L7](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/kernel-opt/hardware/pdl-gdc.md?plain=1#L7-L16) |
| <a id="v-e52033b1b84b"></a>Blackwell Default Behavior | 原稿对 Blackwell 默认行为的叙述依 CUTLASS/launch 属性和版本，不能写成所有应用自动开启。 | SM100 / Blackwell（SM100；B300 另核工具版本和 10.3 目标） | [pdl-gdc.md L17](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/kernel-opt/hardware/pdl-gdc.md?plain=1#L17-L23) |
| <a id="v-4cf57069a631"></a>When It Matters | 存在足够独立指令、资源和重叠窗口时才有获益空间。 | SM100 / Blackwell（SM100；B300 另核工具版本和 10.3 目标） | [pdl-gdc.md L24](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/kernel-opt/hardware/pdl-gdc.md?plain=1#L24-L28) |
| <a id="v-c6b127a046ac"></a>Overview | SM100 归纳表服务语义检索，目标编译由实际工具判定。 | SM100 / Blackwell（SM100；B300 另核工具版本和 10.3 目标） | [ptx-sm100.md L3](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/kernel-opt/languages/ptx-sm100.md?plain=1#L3-L6) |
| <a id="v-3dc9e618f2ed"></a>tcgen05 Instructions | 通过 alloc、MMA、ld/st、dealloc 理解生命周期；cp 的原稿示意不作为可装配的精确 form。 | SM100 / Blackwell（SM100；B300 另核工具版本和 10.3 目标） | [ptx-sm100.md L7](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/kernel-opt/languages/ptx-sm100.md?plain=1#L7-L34) |
| <a id="v-ca625f8105ee"></a>NVFP4 Conversion Instructions | FP4 打包转换的 rounding/satfinite 与源/目标类型必须同完整 form 读取。 | SM100 / Blackwell（SM100；B300 另核工具版本和 10.3 目标） | [ptx-sm100.md L35](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/kernel-opt/languages/ptx-sm100.md?plain=1#L35-L44) |
| <a id="v-89c37580349e"></a>Cache Control for Memory-Bound Kernels | cache hint 表示请求或策略，不能从助记符推出实测流量和周期。 | SM100 / Blackwell（SM100；B300 另核工具版本和 10.3 目标） | [ptx-sm100.md L45](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/kernel-opt/languages/ptx-sm100.md?plain=1#L45-L57) |
| <a id="v-22b7b51ea8fc"></a>Cluster Launch Control | 取消请求、成功状态和工作编号是不同阶段。 | SM100 / Blackwell（SM100；B300 另核工具版本和 10.3 目标） | [ptx-sm100.md L58](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/kernel-opt/languages/ptx-sm100.md?plain=1#L58-L65) |
| <a id="v-3466fe6f1a7f"></a>TMA (Tensor Memory Accelerator) | 张量搬运按维度、方向、scope、事务 barrier 选匹配 form。 | SM100 / Blackwell（SM100；B300 另核工具版本和 10.3 目标） | [ptx-sm100.md L66](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/kernel-opt/languages/ptx-sm100.md?plain=1#L66-L77) |

</details>

<a id="tensor-core"></a>

### 矩阵计算与乘加

<details>
<summary>历史规格</summary>

| 板型或原架构 | 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- | --- |
| <a id="v-a53deb326f07"></a>B200 | FP4 Peak (dense) | B200 (GB200 / sm_100) = 9,000 TFLOPS (9 PFLOPS) TFLOPS, PFLOPS | B300 vs B200 Key Differences · [hardware_specs_b300.md L71](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md?plain=1#L71) |
| <a id="v-429275b9d878"></a>B200 | FP4 Peak (sparse) | B200 (GB200 / sm_100) = 18,000 TFLOPS (18 PFLOPS) TFLOPS, PFLOPS | B300 vs B200 Key Differences · [hardware_specs_b300.md L72](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md?plain=1#L72) |
| <a id="v-dca3a6777617"></a>B200 | FP16/BF16 Tensor | B200 (GB200 / sm_100) = 2,250 TFLOPS | B300 vs B200 Key Differences · [hardware_specs_b300.md L73](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md?plain=1#L73) |
| <a id="v-2b2bc23d1248"></a>B200 | FP8 Tensor | B200 (GB200 / sm_100) = 4,500 TFLOPS | B300 vs B200 Key Differences · [hardware_specs_b300.md L74](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md?plain=1#L74) |
| <a id="v-45e00aa4e57a"></a>B200 | INT8 Tensor | B200 (GB200 / sm_100) = 4,500 TOPS | B300 vs B200 Key Differences · [hardware_specs_b300.md L75](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md?plain=1#L75) |
| <a id="v-f50ad2d544b2"></a>B200 | FP4 Tensor throughput | SM100 (B200 Blackwell) = 9 PFLOPS dense / 18 PFLOPS sparse | Blackwell Ultra Architecture Key Parameters (sm_103) / Key Differences from SM100 (B200) · [hardware_specs_b300.md L109](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md?plain=1#L109) |
| <a id="v-2f53f937a47d"></a>B200 | tcgen05.mma | UMMA / SM100 (B200 Blackwell) = Supported | Blackwell Ultra Architecture Key Parameters (sm_103) / Key Differences from SM100 (B200) · [hardware_specs_b300.md L114](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md?plain=1#L114) |
| <a id="v-5be29bcebb42"></a>B200 | TF32 (Tensor Core) | Peak TFLOPS / TOPS = 1,100.0 TFLOPS；With 2:4 Sparsity = 2,200.0 TFLOPS | NVIDIA B200 Data Center GPU (GB200 / sm_100)；Training / inference matrix multiply · [hardware_specs_b200.md L27](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/b200/hardware-specs/hardware_specs_b200.md?plain=1#L27) · [TF32 dense，tensor-core，b200, blackwell, sm_100, 10.0，b200.json L36](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/blackwell/b200.json#L36-L36) · [TF32 2:4，tensor-core，b200, blackwell, sm_100, 10.0，b200.json L38](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/blackwell/b200.json#L38-L38) |
| <a id="v-5a429b9ea255"></a>B200 | FP16 / BF16 (Tensor Core) | Peak TFLOPS / TOPS = 2,250.0 TFLOPS；With 2:4 Sparsity = 4,500.0 TFLOPS | NVIDIA B200 Data Center GPU (GB200 / sm_100)；Training / inference · [hardware_specs_b200.md L28](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/b200/hardware-specs/hardware_specs_b200.md?plain=1#L28) · [BF16 dense，tensor-core，b200, blackwell, sm_100, 10.0，b200.json L45](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/blackwell/b200.json#L45-L45) · [BF16 2:4，tensor-core，b200, blackwell, sm_100, 10.0，b200.json L47](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/blackwell/b200.json#L47-L47) |
| <a id="v-8074f18729fc"></a>B200 | INT8 (Tensor Core) | Peak TFLOPS / TOPS = 4,500.0 TOPS；With 2:4 Sparsity = 9,000.0 TOPS | NVIDIA B200 Data Center GPU (GB200 / sm_100)；Quantized inference · [hardware_specs_b200.md L31](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/b200/hardware-specs/hardware_specs_b200.md?plain=1#L31) · [INT8 dense，tensor-core，b200, blackwell, sm_100, 10.0，b200.json L72](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/blackwell/b200.json#L72-L72) · [INT8 2:4，tensor-core，b200, blackwell, sm_100, 10.0，b200.json L74](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/blackwell/b200.json#L74-L74) |
| <a id="v-716c1013574c"></a>B200 | FP4 / FP6 | SM100 (B200 Data Center) = Supported | Blackwell Data Center Architecture Key Parameters (sm_100) / Key Differences from SM120 Client Blackwell · [hardware_specs_b200.md L95](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/b200/hardware-specs/hardware_specs_b200.md?plain=1#L95) |
| <a id="v-2601e699abc2"></a>Blackwell / SM100 | FP16 | BF16 GEMM / SM100 Path = tcgen05.mma (UMMA) | Blackwell Data Center Architecture Key Parameters (sm_100) / Tensor Core / MMA Programming Tips；Warp-group level MMA with TMEM accumulators · [hardware_specs_b200.md L114](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/b200/hardware-specs/hardware_specs_b200.md?plain=1#L114) |
| <a id="v-691fe09861a2"></a>Blackwell / SM100 | TF32 GEMM | SM100 Path = tcgen05.mma (UMMA) | Blackwell Data Center Architecture Key Parameters (sm_100) / Tensor Core / MMA Programming Tips；TF32 path with FP32 accumulate · [hardware_specs_b200.md L115](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/b200/hardware-specs/hardware_specs_b200.md?plain=1#L115) |
| <a id="v-b6fc4e04f60b"></a>Blackwell / SM100 | FP8 GEMM | SM100 Path = Block-scaled UMMA | Blackwell Data Center Architecture Key Parameters (sm_100) / Tensor Core / MMA Programming Tips；Handle scale factors and mixed-input types · [hardware_specs_b200.md L116](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/b200/hardware-specs/hardware_specs_b200.md?plain=1#L116) |
| <a id="v-11f42d25ac91"></a>Blackwell / SM100 | FP4 GEMM | SM100 Path = NVFP4 / MXFP4 block-scaled UMMA | Blackwell Data Center Architecture Key Parameters (sm_100) / Tensor Core / MMA Programming Tips；e2m1 packed data with e4m3/e8m0 scale factors · [hardware_specs_b200.md L117](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/b200/hardware-specs/hardware_specs_b200.md?plain=1#L117) |

</details>

<details>
<summary>历史字段</summary>

SM100 / Blackwell（SM100；B300 另核工具版本和 10.3 目标）

| 参数或技术问题 | 值与原单位 | 证据 |
| --- | --- | --- |
| <a id="v-47fa613af569"></a>Overview | 原稿的 A 只从 SMEM 读取概括过宽；真实 PTX 的 SS 与 TS 分别支持不同 A 来源。累加目标在 TMEM。 | [tcgen05-mma.md L3](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/kernel-opt/hardware/tcgen05-mma.md?plain=1#L3-L17) |
| <a id="v-b400bdc46110"></a>Instruction Variants | SM100 各 dtype 的例形状不是 SM103 指令支持清单。P07 限定 i8；f8f6f4 基本型与明示 block-scale 型分开。 | [tcgen05-mma.md L18](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/kernel-opt/hardware/tcgen05-mma.md?plain=1#L18-L31) |
| <a id="v-aea9c23a1cde"></a>MMA Shapes: 1-SM vs 2-SM | 单/双 SM 扩大 M 的候选 tile 受具体 kind、group 和 tile 约束。 | [tcgen05-mma.md L32](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/kernel-opt/hardware/tcgen05-mma.md?plain=1#L32-L53) |
| <a id="v-5623a4772bdb"></a>Single-Thread Issuance Model | elected thread 发出 MMA 不代表 alloc/dealloc 等集体操作也由一个线程完成。 | [tcgen05-mma.md L54](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/kernel-opt/hardware/tcgen05-mma.md?plain=1#L54-L79) |
| <a id="v-49ecf4624bdf"></a>PTX Examples | 原 PTX 小段供寻找同源实现，P27 与同目标 cubin 用于复核实际形状及编码。 | [tcgen05-mma.md L80](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/kernel-opt/hardware/tcgen05-mma.md?plain=1#L80-L144) |
| <a id="v-9483f071ca84"></a>Critical Fences | 阶段完成、scope fence 和线程同步分别满足可见性与顺序要求。 | [tcgen05-mma.md L145](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/kernel-opt/hardware/tcgen05-mma.md?plain=1#L145-L206) |
| <a id="v-9b58b547ddac"></a>Comparison with wgmma | wgmma 使用 warpgroup；迁移时重新安排寄存器累加、TMEM staging 和发行者。 | [tcgen05-mma.md L207](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/kernel-opt/hardware/tcgen05-mma.md?plain=1#L207-L269) |
| <a id="v-8cdfe23ac1a1"></a>SMEM Layout Requirements | SMEM descriptor、swizzle、stride 和基址需同时满足所选 MMA/数据类型。不能概括为所有形状一律 128 B。 | [tcgen05-mma.md L270](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/kernel-opt/hardware/tcgen05-mma.md?plain=1#L270-L291) |

</details>

[FlashInfer 0.6.2 的 FP8、MoE、归一化、采样及 RoPE 计时](../../microbench/nvidia/B200/flashinfer-operator-windows.md)

<a id="historical-b200-labels"></a>

## 旧 B200 资料的芯片名和板型如何核？

前史标题写 GB202，内文将 GB200 与 dual-die B200 混列，其中的 148 SM、18,944 个 FP32/INT32 核、256 KB 统一缓存、228 KB 可配置 shared、178/180 GB HBM3E、7,680-bit、4,000 MHz、126 MB L2 和 64 KB constant 只能带这条历史身份。尤其 178/180 的容量与 SKU/显示口径不能凭该文定型。估算单 die 3.84 TB/s 和两 die 7.68 TB/s 亦需明确每方向、有效数据率与实际系统。选参数时回具名原设备或厂商同栏。 [前史具名原节](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/ref-docs/blackwell-architecture-instruction-analysis.md?plain=1#L9-L18)

<a id="historical-b200-throughput"></a>

## 从旧笔记的时钟和 MAC 数能复算哪一层峰值？

在 18,944 核、1.97 GHz、每核每周期做一次 FP32 FMA 的假设下，18,944 × 1.97×10⁹ × 2 = 74.63936 TFLOP/s。该笔记将按 148 SM、4 SMSP/SM、每 SMSP 的 MAC/cycle 参数给出的 FP16/BF16、FP8、FP4 估计写为约 4.8、9.55、19.1 PFLOP/s；复算还要声明 FMA=2 FLOP 及稀疏模式。原式没有标明 sparse／dense 和 operand form，不能选作另一 GPU 实测的峰值分母。 [前史具名原节](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/ref-docs/blackwell-architecture-instruction-analysis.md?plain=1#L24-L32)

<a id="historical-b200-cache"></a>

## 旧笔记的远近 L2 延迟有哪几项缺测条件？

前史按 V100、A100、H100、所称 Blackwell 依次列 6、40、50、126 MB，并以两个约 63 MB 分区解释最后一项。该笔记给近/远访问约 300/800 cycles，H200 远端约 700，A100 近/远约 200/550。原节缺工作集、指针链、发起 SM、频率及逐点报告，且标题与内文的设备身份冲突。这些只作历史估算。若要复现分区差异，需先固定设备与首发 SM，控制工作集、访问模式和命中层级，成对记录依赖 load 的原始周期。 [前史具名原节](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/ref-docs/blackwell-architecture-instruction-analysis.md?plain=1#L34-L41)

<a id="quack-hadamard-roof"></a>

## Hadamard 屋顶随最后一次 shared 交换怎样变化？

作者对 N=2ᴸ 的每行计 N×L 个加减，BF16 输入输出共搬 4N B。假定 SM-local 屋顶 128 B/clk/SM。每个 staged shared 交换要 8N B；8K/16K 的尾部直接写回使 S=2，32K 下 S=3。旧 shuffle-heavy 路径需 48N B，每个点的预测取 GMEM、SM-local 等上界的最小值。 该模型对 B200 取 148 SM、1.85 GHz、GMEM 8.0 TB/s，即 29.22 B/clk/SM；全设备 SMEM 估计 35.05 TB/s，SMEM/GMEM=4.38x。staged-SMEM 在 N=8K、16K、32K 的预测依次为 95.0 GMEM / 102.3 GMEM / 80.0 SM-local op/clk/SM；标签指出限制该点的资源。旧 shuffle-heavy 在 N=8K、16K、32K 的预测依次为 34.7 SM-local / 37.3 SM-local / 40.0 SM-local op/clk/SM；标签指出限制该点的资源。同顺序预测速度比为 2.74x / 2.74x / 2.00x。这些是模型结果，真实时间还受驻留、依赖和末段可行性影响。 [作者原件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/hadamard_roofline_analysis.md?plain=1#L42-L266) · [原项目许可](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/LICENSE#L1-L4)

<a id="flashmla-prefill"></a>

## FlashMLA 在 B200 的稀疏与稠密报告分别用了什么？

未充分优化的 FP8 cache 稀疏 decode 作者报告可达 350 TFLOP/s；稀疏 MLA prefill 前向在 B200 / CUDA 12.9 报 1,450 TFLOP/s。另有 NVIDIA 所报的稠密 MHA prefill 前向/反向 1,460/1,000 TFLOP/s，源码入口和结果都属于不同任务。该汇总没有列这些最大值对应的逐点形状，不能直接当同形状的速度比。 [作者原件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/README.md?plain=1#L29-L51) · [原项目许可](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/LICENSE#L1-L4)

<a id="source-h-b200-clock"></a>

## B200 旧章的 clock-corrected MFU 应按哪个方向归一？

原文定义 nominal MFU=F/(t×peak_nom)。假设相同指令构成且峰值随频率线性变，改用实际时钟对应的峰值应乘 f_ref/f_actual。2048³ 的 46.63%×1965/1939≈47.26%，4096³ 的 58.50%×1965/1586≈72.48%；旧公式反写 f_actual/f_ref，给出不同值。TCA 仍以自己的 active/elapsed 计数定义，不由这一折算直接得到。 对 2048³、4096³，旧表的 TCA 分别 50.0%、74.25%，功率分别 964、984 W。TCA 与按实际时钟换算的 MFU 相减分别约 2.74、1.77 个百分点。

[tca-51-mfu-8-hidden-performance-loss.md L54–64](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/b200/ref-docs/tca-51-mfu-8-hidden-performance-loss.md?plain=1#L54-L64) · [tca-51-mfu-8-hidden-performance-loss.md L68–88](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/b200/ref-docs/tca-51-mfu-8-hidden-performance-loss.md?plain=1#L68-L88)

<a id="source-h-b200-active"></a>

## 为什么不能把 B200 这两次 FA2/cuDNN 的“四倍”当每条 HMMA 的普适实际吞吐？

作者同表给两组 34,359,738,368 FLOPs，分别除指令数 8,388,608 和 65,536，得 4,096 和 524,288 FLOP/instruction；除以各自 TC active cycles 67,108,864 和 16,777,216，得 512 和 2048 FLOP/active-cycle。工作量和两种分母均保留。这个 4 倍属于所报两次观察；同章以原始 MFU 7.63% 除 TCA 51% 约为 0.150，不能直接复出标为 0.254 的另一列。

[tca-51-mfu-8-hidden-performance-loss.md L133–154](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/b200/ref-docs/tca-51-mfu-8-hidden-performance-loss.md?plain=1#L133-L154) · [tca-51-mfu-8-hidden-performance-loss.md L183–199](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/b200/ref-docs/tca-51-mfu-8-hidden-performance-loss.md?plain=1#L183-L199)

<a id="history-b200-mfu-model"></a>

## TCA、MFU 和每条矩阵指令的工作量该怎样归一？

原笔记用 Tensor Core 忙周期占观测周期定义 TCA，用模型有效 FLOP/(时间×选定峰值) 定义 MFU。FMA 按 2 FLOP，矩阵乘有效工作 2MNK；涉及 attention 训练还应报告是否额外重算 score。在作者的 B200 模型中每 SM 四个 SMSP，各列 16,384 个 32-bit 寄存器（64 KiB/SMSP），SM 层列 TMA 和 256 KB L1/shared。原章混用 Tensor Core 个数、warp 投递和微架构归因；应分别核对应 MMA 的实际发射粒度、tile 和指令，不能从 active/elapsed 单列推出额定忙槽数。

[固定旧章与原条件](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/b200/ref-docs/tca-51-mfu-8-hidden-performance-loss.md?plain=1#L1-L66)

<a id="history-b200-clock-sampling"></a>

## NVML 与内核时钟的时间窗怎样影响 MFU？

低负载 1024³ 原表列 409 W、1965 MHz、MFU 9.66%、TCA 9.6%；重负载作者见到 1643 MHz、1 kW 并引空冷 1.2 kW 参照。在峰值随时钟线性且指令路径不变的模型下，名义分母换成实际频率要乘 f_ref/f_actual。原式写成相反方向，按原两格的 1939、1586 MHz 复算结果与印出的 47.26%、72.48% 一致。原文自述 200 Hz 的 NVML 采样与另一个 clock64/时间窗不同，表中保留各原值。

| Config | MFU | TCA | Avg Clock | Power | Corrected MFU | Gap |
| --- | --- | --- | --- | --- | --- | --- |
| 1024³ | 9.66% | 9.6% | 1965 MHz | 409W | 9.66% | -0.06% |
| 2048³ | 46.63% | 50.0% | 1939 MHz | 964W | 47.26% | 2.74% |
| 4096³ | 58.50% | 74.25% | 1586 MHz | 984W | 72.48% | 1.77% |

| Config | NVML Clock | clock64 Actual | Overclock % | TCA | Corrected MFU | Gap |
| --- | --- | --- | --- | --- | --- | --- |
| 4096³ | 1515 MHz | 1376 MHz | 10.1% | 90.26% | 89.68% | 0.58% |
| 16384×4K×16K | 1471 MHz | 1340 MHz | 9.8% | 94.70% | 93.07% | 1.63% |

[固定旧章与原条件](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/b200/ref-docs/tca-51-mfu-8-hidden-performance-loss.md?plain=1#L68-L99)

<a id="history-b200-tile-padding"></a>

## padding 对计量的影响能否从同一形状复算？

作者的 4096³、tile 256×128 中，tensor_active 与 FLOPs/FPC 理论数同为 134,217,728；16384×4K×16K 的 320×128 tile 中，两列为 2,181,038,080 和 2,147,483,648，比例约 1.01563。较大 tile 的复用收益与尾部浪费可并存；同一有效 FLOP 分子不包含被填充的元素。该表把第二格另报为 corrected MFU 94.52%、gap 0.18 点，与前一时钟表 93.07%、1.63 点应各留其窗。

| Config | Kernel | Tile | tensor_active | Theoretical (FLOPs/FPC) | Ratio | Corrected MFU | Gap |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 4096³ | nvjet_tst_256x128 | 256×128 | 134,217,728 | 134,217,728 | 1.000000 | 89.68% | 0.58% |
| 16384×4K×16K | nvjet_tst_320x128 | 320×128 | 2,181,038,080 | 2,147,483,648 | 1.01563 | 94.52% | 0.18% |

[固定旧章与原条件](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/b200/ref-docs/tca-51-mfu-8-hidden-performance-loss.md?plain=1#L101-L116)

<a id="history-b200-attention-counts"></a>

## 不同比例列能否直接证明 HMMA 只用四分之一资源？

不要。下面三组分别是模型层统计、分离的两次 batch matmul 和单 attention 的作者表。原 7.63%/51%≈0.150，并非印出的 0.254。第一张表的某些印数接近 MFU/TCA，虽表头写 MFU/(TCA×0.588)，不能由所有行一致复算。除非给出各次相同的时钟口径、有效工作和实际执行路径，不可从这些数量推广为所有 D、S、B、H 的常数。

Clock：1965。

| Config | Attn % | MFU | TCA | MFU/(TCA×0.588) |
| --- | --- | --- | --- | --- |
| d=1024, seq=512 | 7.7% | 19.91% | 24.45% | 0.814 |
| d=256, seq=1024 | 40% | 7.13% | 14.36% | 0.496 |
| d=256, seq=2048 | 57% | 8.20% | 20.68% | 0.396 |
| d=128, seq=2048 | 73% | 6.49% | 18.19% | 0.357 |

| Component | MFU | TCA | Ratio (clock-corrected) |
| --- | --- | --- | --- |
| bmm Q@K^T (N=512) | 9.28% | 15.7% | 1.005 |
| bmm P@V (N=64) | 11.67% | 39% | 0.509 |
| Flash Attention 2 | 7.65% | 51% | 0.255 |

| Config | D | B×H | MFU | TCA | Ratio |
| --- | --- | --- | --- | --- | --- |
| S512_D64_H16 | 64 | 512 | 7.63% | 51% | 0.254 |
| S512_D128_H8 | 128 | 256 | 8.81% | 59% | 0.254 |
| S512_D32_H32 | 32 | 1024 | 5.81% | 39% | 0.253 |
| S1024_D64_H16 | 64 | 1024 | 6.68% | 45% | 0.252 |
| S2048_D64_H16 | 64 | 256 | 8.57% | 57% | 0.256 |
| S4096_D64_H4 | 64 | 16 | 7.92% | 53% | 0.254 |
| flash_attn_v2 (Dao) | 64 | 512 | 8.49% | 57% | 0.253 |
| pytorch_sdpa_flash | 64 | 512 | 7.63% | 51% | 0.254 |

[固定旧章与原条件](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/b200/ref-docs/tca-51-mfu-8-hidden-performance-loss.md?plain=1#L118-L156)

<a id="history-b200-mma-issue-data"></a>

## 相同 FLOP 数为何对应不同指令条数和驻留形态？

旧 FA2 launch 的 block 128 threads、255 regs/thread 得裸乘 32,640 regs/block，按 65,536 regs/SM 至多二块；66,560 B/CTA 按 233,472 B/SM 给三块，因此此简化模型由寄存器先限。原文另用 256 块、160 SM×2 槽，与本章其他位置的 148 SM 矛盾，不能据此标定具体板卡。两组各给相同 34,359,738,368 FLOP，除以对应指令数得 4096 和 524288 FLOP/instruction，除相应 active cycles 得 512 和 2048 FLOP/active-cycle。同窗比较另列 65.25% 的 Tensor Inst Rate 与 TCA 相等；单凭两个派生指标无法识别物理内部闲置 lane。

| SMSP Metric | min (1-block SM) | max (2-block SM) | Ratio |
| --- | --- | --- | --- |
| TCA | 37.75% | 75.50% | 2.0x |
| Warps Active | 0.66 | 2.04 | 3.1x |
| Tensor Instructions | 8,192 | 16,384 | 2.0x |
| HMMA FLOPs | 134,217,728 | 268,435,456 | 2.0x |

| Counter | FA2 | cuDNN |
| --- | --- | --- |
| ops_path_tensor_op_hmma (per-warp) | 34,359,738,368 | 0 |
| ops_path_tensor_op_utchmma (per-warp-group) | 0 | 34,359,738,368 |

| Metric | FA2 (HMMA) | cuDNN (UTCHMMA) | Ratio |
| --- | --- | --- | --- |
| Tensor Instructions | 8,388,608 | 65,536 | 128x |
| FLOPs/Instruction | 4,096 | 524,288 | 1/128 |
| TC Active Cycles | 67,108,864 | 16,777,216 | 4x |
| FLOPs/Active-Cycle | 512 | 2,048 | 1/4 |

| Metric | FA2 | cuDNN |
| --- | --- | --- |
| Block Size | 128 (4 warps) | 512 (16 warps) |
| Registers/Thread | 255 | 128 |
| SharedMem/Block | 66,560 B | 233,472 B |
| SMSP Warps Active (avg) | 1.64 | 3.99 |

[固定旧章与原条件](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/b200/ref-docs/tca-51-mfu-8-hidden-performance-loss.md?plain=1#L158-L212)

<a id="history-b200-clock-inverse"></a>

## 由指令数反推时钟需要哪些额外假设？

在 F=2,250 TFLOP/s、148×4 个等价单元、2,048 FLOP/active-cycle 且全活跃的假设下，反算时钟约 1,856 MHz；与 1,965 MHz 的差值还需实机和指令调度条件解释。旧文将 HMMA 与 UTCHMMA 归因为不同“lane”利用率，是作者解释；不能从两次实测推导普适代际效率。0.200、0.180、0.100、0.425 ms/step 的四条路径各有自己的 MFU/TCA/ratio，保留适用范围。

| Backend | ms/step | Corrected MFU | TCA | Corrected Ratio |
| --- | --- | --- | --- | --- |
| FA2 (PyTorch SDPA) | 0.200 | 7.63% | 51% | 0.254 |
| FA2 (Dao flash_attn) | 0.180 | 8.49% | 57% | 0.253 |
| cuDNN Attention | 0.100 | 15.25% | 26% | 0.997 |
| Efficient (xFormers) | 0.425 | 3.59% | 48% | 0.127 |

[固定旧章与原条件](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/b200/ref-docs/tca-51-mfu-8-hidden-performance-loss.md?plain=1#L214-L241)

<a id="history-b200-porting-operand"></a>

## 为什么跨代 MMA 不能只替换助记符？

m16n8k16 若按满 tile 计每条 2×16×8×16=4096 FLOP。旧文用 A100 的 warp 协作、Hopper 的四 warp WGMMA、Blackwell 的 tcgen05/TMEM 解释布局与同步变更。Blackwell 的 tcgen05 需要区分单线程发射、CTA group、A/B 的实际来源与 D 放在 TMEM；不能把“4 个 warp 协作”当所有 SM100 单条指令的 issuer。示意中 256 KB TMEM、寄存器、32/128 线程或约 30 cycles 要分别核对应规格/实测。FP64 GEMM 的 80.7% 与 H200 的 55.6% 来自另一报告的 workload，约 25.1 个百分点，与 attention 的速度不同。章内所列 100%、约 63%、约 25% 是未给同源码/同窗的历史概括。

[固定旧章与原条件](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/b200/ref-docs/tca-51-mfu-8-hidden-performance-loss.md?plain=1#L243-L287)

<a id="history-b200-method-choice"></a>

## 同一后端的形状、耗时和 MFU 应怎样配对？

以原文相同的 S、D 配对时间与 MFU，可把形状变化和换后端分开。以 cuDNN 为例，四形状 S512/D64、S1024/D128、S2048/D128、S4096/D128 的耗时依次 0.064/0.037/0.035/0.064 ms，MFU 23.98/40.98/43.80/47.64%；FA4 为 0.091/0.091/0.090/0.091 ms 和 16.84/16.82/16.90/33.53%。该组不列 Hopper-specific FA3 的 B200 执行。作者还报告 fused 路径峰值显存为 224–225 MB 或 12–64 MB，未融合 math 为 160–1272 MB，需原 shape 对齐。整组按作者的计算与内核身份读，其他前端的名次和“代际普适”概括不作设备常数。由三个源头分别核实频率与功耗、实际指令、padding 的无效工作。

| Backend | S=512 D=64 | S=1024 D=128 | S=2048 D=128 | S=4096 D=128 |
| --- | --- | --- | --- | --- |
| cuDNN | 23.98% | 40.98% | 43.80% | 47.64% |
| FA4 (CuTe-DSL) | 16.84% | 16.82% | 16.90% | 33.53% |
| FA2 (Dao) | 14.03% | 15.06% | 15.46% | 16.01% |
| SDPA Flash | 12.73% | 13.80% | 14.06% | 14.48% |
| Flex (Triton) | 12.50% | 12.73% | 13.55% | 14.52% |
| Efficient | 5.97% | 7.04% | 6.16% | 6.21% |
| Math (unfused) | 0.78% | 1.20% | 1.24% | 1.25% |

| Backend | S=512 D=64 | S=1024 D=128 | S=2048 D=128 | S=4096 D=128 |
| --- | --- | --- | --- | --- |
| cuDNN | 0.064 | 0.037 | 0.035 | 0.064 |
| FA4 (CuTe-DSL) | 0.091 | 0.091 | 0.090 | 0.091 |
| FA2 (Dao) | 0.109 | 0.101 | 0.099 | 0.191 |
| SDPA Flash | 0.120 | 0.111 | 0.109 | 0.211 |
| Flex (Triton) | 0.122 | 0.120 | 0.113 | 0.210 |
| Efficient | 0.256 | 0.217 | 0.248 | 0.492 |
| Math (unfused) | 1.955 | 1.276 | 1.232 | 2.450 |

[固定旧章与原条件](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/b200/ref-docs/tca-51-mfu-8-hidden-performance-loss.md?plain=1#L288-L336)

<a id="fa4-dual-cta-counters"></a>

## 双 CTA 的 shared 预算错误怎样同时影响 wall 与 NCU？

旧 Verda B200 的 LoRA shared 被多计约 16 KB，挤压主路 stage；按 CTA group 再分摊一次，作者报生产 shape 566→1685 TFLOP/s、MFU 4.2%→16.9%。相同 launch 的 NCU Duration −31.2%、SM 吞吐 +11.99 个百分点、SM Active Cycles −36.3%。UTCQMMA 的精度 ops-path 与 HMMA subpipe active cycles 是两类量；sm__pipe_tensor_subpipe_hmma_cycles_active.avg.pct_of_peak_sustained_active 并不等于某种精度的指令条数。

[flash-attention-4-warp-specialization-2cta.md 原位置](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/ref-docs/flash-attention-4-warp-specialization-2cta.md?plain=1#L25-L367)

<a id="historic-limits-gpu-architecture-resource-model"></a>

## 降低寄存器或多加一级 stage 何时真的改变驻留？

按 CTA 的 threads/warps、寄存器和动态 shared 计算各自限制，再核实际 waves、eligible warps 与端到端时间。资源上限、MMA 型号及向其发指令的高级 API 是不同问题。

[旧章及其证据等级](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/kernel-opt/hardware/gpu-architecture-resource-model.md?plain=1#L1-L29)

<a id="historic-limits-hardware-specs-b200"></a>

## B200 旧规格中哪些数字来自系统总数？

按板级工作量对应 FP32 75、FP64 37、BF16 2250、FP8 4500、dense FP4 9000 TFLOP/s 与 8.0 TB/s 读原表。八卡总数须先除八，稀疏和 dense 保留原条件。不同精度的 ridge 分别除带宽，tensor mainloop 与 SIMT epilogue 各看自己的上限。具体同锁指令、时钟和卡档以具名证据行为准。

[旧章及其证据等级](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/b200/hardware-specs/hardware_specs_b200.md?plain=1#L1-L174)

<a id="historic-limits-2sm-cooperative"></a>

## 双 CTA 怎样在更大 tile 与同步代价间取舍？

cta_group::2 按指定 cluster 和配对约束协作，示例把 M=256 分成各 128 行，决定因素还包括 A/B 布局、两侧 TMEM 资源与生命周期、leader/peer 的完成握手。单 CTA 也可完成满足条件的工作。旧文“单 SM 只达约 50%”无通用同窗实证。

[旧章及其证据等级](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/kernel-opt/hardware/2sm-cooperative.md?plain=1#L1-L59)

<a id="historic-limits-nvfp4"></a>

## FP4 值、块缩放和传输字节各是什么？

E2M1 的有限非负值为 0、0.5、1、1.5、2、3、4、6。NVFP4 原例每 16 个 payload 共用 E4M3 scale，MXFP4 每 32 个用 UE8M0。核两 nibbles 在字节内次序、scale 布局及累加类型，量化误差或实际流量需按输入和对齐单验。

[旧章及其证据等级](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/kernel-opt/hardware/nvfp4.md?plain=1#L1-L49)

<a id="historic-limits-mbarrier"></a>

## 怎样确认 mbarrier 已满足本阶段的两个完成条件？

在目标 shared 地址用匹配的 expected arrivals 初始化，在发布点保证初始化可见性，每阶段分别满足到达数与异步事务的预期字节。try_wait 的 phase/parity 与当前 slot 相配后再消费，跨 CTA 还要核 cluster 可见性。

[旧章及其证据等级](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/kernel-opt/hardware/mbarrier.md?plain=1#L1-L73)

<a id="historic-limits-cuda-memory-hierarchy"></a>

## 定位访存瓶颈时应先查哪种流量？

global request 的 sector 合并、L2 命中、DRAM 字节与 shared-bank wavefront 属不同层。对齐同一次运行、相同请求分母和读/写方向，再选择重排、tiling、向量化或 shared swizzle。旧博客索引仅为实例来源。

[旧章及其证据等级](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/kernel-opt/hardware/cuda-memory-hierarchy.md?plain=1#L1-L31)

<a id="historic-limits-tmem"></a>

## TMEM 数据列、可分配列和旧延迟读数怎样区分？

128 行×512 列×4 B=256 KiB，每列有 512 B；128×192 的 FP32 数据占 192 列，申请须按所选指令合法 nCols 取整。两份 128×256 FP32 刚好 512 列。申请/释放按集体参与与对应 CTA group，分配句柄、列偏移与真正的 ld/st 完成分开。旧表约 420/30/4 cycles 未给出同卡原件、依赖链或时钟，不能当成 TMEM/shared/register 的固定访问延迟。

[旧章及其证据等级](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/kernel-opt/hardware/tmem.md?plain=1#L1-L324)

<a id="historic-limits-tma"></a>

## TMA 描述符、目标地址和完成量怎样相互约束？

host tensor map 的 rank、元素类型、全局 byte stride、box 与 swizzle 共同控制寻址。32/64/128 B swizzle 选择与 MMA 的 SMEM descriptor 相符，旧文“每个元素 256 B”“所有 tcgen05 必须 128 B”不能作通则。G2S load 靠正确 barrier/phase 和期望事务字节，S2G store 按 bulk group 完成。multicast 须收件 CTA 在同 cluster、mask 和 barrier 相符。两个 CTA 共用 B tile 不保证实报 DRAM 恰好减半。

[旧章及其证据等级](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/kernel-opt/hardware/tma.md?plain=1#L1-L358)

<a id="historic-limits-ptx-sm100"></a>

## 怎样将 SM100 示例拼法接到可靠的汇编形式？

示例中的 tcgen05 分配、MMA、取回与释放围绕同一 TMEM 生命周期。完整 form 要核数据类型、CTA group、地址和 predicate；FP4 打包转换另有 rounding/satfinite。缓存 hint 只表达操作请求；耗时与命中率需原报告。

[旧章及其证据等级](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/kernel-opt/languages/ptx-sm100.md?plain=1#L1-L81)

<a id="historic-limits-tcgen05-mma"></a>

## 如何核实教程中 255→1476 TFLOP/s 的优化序列？

同一作者序列给 255、695、940、1476 TFLOP/s，参考 cuBLAS 1507，末项约 97.94%。最后一步同时改变 persistent 与 CLC，不能把全部增益单归取消调度。1/2 CTA、A 来源、block scale、指令 kind 及 TMEM 结果与目标版本分开；elected thread 发出 MMA，commit/mbarrier 完成与可见性 fence 分开，alloc/dealloc 另有集体参与合同。示例位域与“128 B swizzle 必需”不向全部合法描述符推广。

[旧章及其证据等级](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/kernel-opt/hardware/tcgen05-mma.md?plain=1#L1-L300)

<a id="historic-limits-pdl-gdc"></a>

## 旧笔记的“默认开启”怎样落到一次实际 launch？

对每个版本、kernel 与 stream 查 launch attribute、producer 是否调用触发、consumer 是否在第一处依赖读前等待。单条注释或架构名字不能证明这次 launch 已启用 PDL，也不能给出实际重叠时长。

[旧章及其证据等级](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/kernel-opt/hardware/pdl-gdc.md?plain=1#L1-L31)

<a id="historic-limits-clc"></a>

## CLC 的利用率、尾波和 GFLOP 分母来自哪种试验？

旧示例假设 132 个 SM、每 SM 一 CTA、256 个 tile，第二波 124 个，8/132≈6.06% 的空位只属第二波。CLC 接管尚未启动的工作需 try_cancel、等异步响应、检成功谓词再取 CTA 坐标；只发每 SM 一个常驻块的普通任务队列需有独立工作来源。示意的 16×16 网格不含 (0,131)。作者给 2048²/4096²/8192² 的利用率 86→98、92→98、97→99%，分别是 +12/+6/+2 个百分点；相对变化约 14.0%/6.5%/2.1%。M=32,N=K=8192 是独立 decode 例子。缺配套原卡/计数窗时只作历史示例。

[旧章及其证据等级](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/kernel-opt/hardware/clc.md?plain=1#L1-L292)

<a id="historic-quantitative-headings"></a>

## 旧标题里的速度、百分比和资源如何回到同一次比较？

下列历史标题包含独立数字、分母或容易误读的结论。保留原作者的版本标签和单位，回同节的测试输入、正确性与对照方法解释。

<details>
<summary>colfax-blackwell-gemm-part3-85-percent-sota</summary>

85% 以该教程的 cuBLAS SOTA 对照为分母，路径组合 multicast、2-SM、warp-specialization 与输出双缓冲，各项无独立归因。

| 旧章所述的改动或数值 | 固定章节 |
| --- | --- |
| <a id="old-heading-a173c28fbf6f4e"></a>Blackwell Matrix Multiplication Part 3: Achieving 85% SOTA | [L1](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/b200/ref-docs/cutedsl/colfax-blackwell-gemm-part3-85-percent-sota.md?plain=1#L1-L6) |

</details>

<details>
<summary>cutlass-python-blackwell-gemm-peak-performance</summary>

讲义同时写目标/参考 1640 TFLOP/s 与 1.35 GHz；各阶段结合 tile/输入、GPU 及实际表行，不能把转述的参考值当这次 GPU 采样。

| 旧章所述的改动或数值 | 固定章节 |
| --- | --- |
| <a id="old-heading-0eb7dfc3722f1a"></a>5.1 Compute-Bound Optimization Summary (Baseline: 1640 TFLOPS @ 1.35 GHz) | [L292](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/b200/ref-docs/cutlass-python-blackwell-gemm-peak-performance.md?plain=1#L292-L297) |

</details>

<details>
<summary>blackwell-tcgen05-gemm-from-scratch</summary>

原 B200 教程的 1476/1507 TFLOP/s≈97.94%，基线 cuBLAS 与最终 kernel 的 tile/调度组合限定该比值。

| 旧章所述的改动或数值 | 固定章节 |
| --- | --- |
| <a id="old-heading-f7ab5bc8856aab"></a>Building a tcgen05 GEMM from Scratch: Reaching 98% of cuBLAS on Blackwell | [L1](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/ref-docs/cutedsl/blackwell-tcgen05-gemm-from-scratch.md?plain=1#L1-L6) |

</details>
