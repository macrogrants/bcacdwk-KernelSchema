# RTX-PRO-5000-Blackwell 硬件与适用口径

此处采用 RTX PRO 5000 Blackwell 对应的原列。软件支持和历史卡档分别按原修订读。 [Wiki 入口](../../README.md)


<a id="compute"></a>

### 执行单元与算术精度



**原卡历史资料怎样区分指令、峰值和用途**

| 板型或原架构 | 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- | --- |
| <a id="v-e7e0270c15ee"></a>RTX-PRO-5000-Blackwell | FP64 (CUDA Core) | Peak TFLOPS / TOPS = 1.02 TFLOPS；With Sparsity = 原列 — | NVIDIA RTX PRO 5000 Blackwell (GB202 / sm_120a)；Program correctness / compatibility (derived as 1/64 of official FP32) · [hardware_specs_sm120.md L114](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-geforce/hardware-specs/hardware_specs_sm120.md#L114) |
| <a id="v-cc4dfe960393"></a>RTX-PRO-5000-Blackwell | FP32 (CUDA Core) | Peak TFLOPS / TOPS = 65.0 TFLOPS；With Sparsity = 原列 — | NVIDIA RTX PRO 5000 Blackwell (GB202 / sm_120a)；General-purpose computation, element-wise, reduction · [hardware_specs_sm120.md L115](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-geforce/hardware-specs/hardware_specs_sm120.md#L115) |
| <a id="v-afc12de87203"></a>RTX-PRO-5000-Blackwell | FP32 Single-Precision Performance | Value = 65.0 TFLOPS | NVIDIA RTX PRO 5000 Blackwell (GB202 / sm_120a) / Compute Units · [hardware_specs_sm120.md L144](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-geforce/hardware-specs/hardware_specs_sm120.md#L144) |



<a id="execution-limits"></a>

### 执行资源与启动上限



<details>
<summary>原卡历史资料怎样区分指令、峰值和用途（12 组）</summary>

| 板型或原架构 | 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- | --- |
| <a id="v-441277be2bf4"></a>RTX-PRO-5000-Blackwell | Repository-measured D2D memcpy ceiling | Value = 1.032-1.099 TB/s (from existing sm_120 optimization records) | NVIDIA RTX PRO 5000 Blackwell (GB202 / sm_120a) / Memory Specifications · [hardware_specs_sm120.md L129](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-geforce/hardware-specs/hardware_specs_sm120.md#L129) |
| <a id="v-f2dee6a7bde9"></a>RTX-PRO-5000-Blackwell | Streaming Multiprocessors (SMs) | Value = 110 | NVIDIA RTX PRO 5000 Blackwell (GB202 / sm_120a) / Compute Units · [hardware_specs_sm120.md L137](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-geforce/hardware-specs/hardware_specs_sm120.md#L137) |
| <a id="v-fa4442aabb85"></a>RTX-PRO-5000-Blackwell | CUDA Cores | Value = 14,080 | NVIDIA RTX PRO 5000 Blackwell (GB202 / sm_120a) / Compute Units · [hardware_specs_sm120.md L138](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-geforce/hardware-specs/hardware_specs_sm120.md#L138) |
| <a id="v-c0d3ec1a2e91"></a>RTX-PRO-5000-Blackwell | Tensor Cores (5th gen) | Value = 440 | NVIDIA RTX PRO 5000 Blackwell (GB202 / sm_120a) / Compute Units · [hardware_specs_sm120.md L139](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-geforce/hardware-specs/hardware_specs_sm120.md#L139) |
| <a id="v-1b5a7a276e86"></a>RTX-PRO-5000-Blackwell | RT Cores (4th gen) | Value = 110 | NVIDIA RTX PRO 5000 Blackwell (GB202 / sm_120a) / Compute Units · [hardware_specs_sm120.md L140](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-geforce/hardware-specs/hardware_specs_sm120.md#L140) |
| <a id="v-1ec151fc5a1e"></a>RTX-PRO-5000-Blackwell | CUDA Cores | SM / Value = 128 | NVIDIA RTX PRO 5000 Blackwell (GB202 / sm_120a) / Compute Units · [hardware_specs_sm120.md L141](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-geforce/hardware-specs/hardware_specs_sm120.md#L141) |
| <a id="v-b7a4d5e7d1e0"></a>RTX-PRO-5000-Blackwell | Tensor Cores | SM / Value = 4 | NVIDIA RTX PRO 5000 Blackwell (GB202 / sm_120a) / Compute Units · [hardware_specs_sm120.md L142](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-geforce/hardware-specs/hardware_specs_sm120.md#L142) |
| <a id="v-1c10d1c8f668"></a>RTX-PRO-5000-Blackwell | RT Cores | SM / Value = 1 | NVIDIA RTX PRO 5000 Blackwell (GB202 / sm_120a) / Compute Units · [hardware_specs_sm120.md L143](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-geforce/hardware-specs/hardware_specs_sm120.md#L143) |
| <a id="v-56a4e133ad83"></a>RTX-PRO-5000-Blackwell | RT Core Performance | Value = 196 TFLOPS | NVIDIA RTX PRO 5000 Blackwell (GB202 / sm_120a) / Compute Units · [hardware_specs_sm120.md L145](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-geforce/hardware-specs/hardware_specs_sm120.md#L145) |
| <a id="v-e248e36f631a"></a>RTX-PRO-5000-Blackwell | Tensor Core Instruction Route | SM120 / SM120a (RTX PRO 5000) = mma.sync / warp-level MMA | Blackwell GeForce / RTX PRO Architecture Key Parameters (sm_120) / Key Differences from SM100 Data Center Blackwell · [hardware_specs_sm120.md L174](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-geforce/hardware-specs/hardware_specs_sm120.md#L174) |
| <a id="v-adbe3a4c00fb"></a>RTX-PRO-5000-Blackwell | TMA | SM120 / SM120a (RTX PRO 5000) = Supported | Blackwell GeForce / RTX PRO Architecture Key Parameters (sm_120) / Key Differences from SM100 Data Center Blackwell · [hardware_specs_sm120.md L176](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-geforce/hardware-specs/hardware_specs_sm120.md#L176) |
| <a id="v-fab3b781d4ac"></a>RTX-PRO-5000-Blackwell | cp.async | SM120 / SM120a (RTX PRO 5000) = Supported | Blackwell GeForce / RTX PRO Architecture Key Parameters (sm_120) / Key Differences from SM100 Data Center Blackwell · [hardware_specs_sm120.md L177](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-geforce/hardware-specs/hardware_specs_sm120.md#L177) |

</details>



<a id="interconnect"></a>

### 互联与方向



**原卡历史资料怎样区分指令、峰值和用途**

| 板型或原架构 | 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- | --- |
| <a id="v-b6f2a57f826d"></a>RTX-PRO-5000-Blackwell | PCIe | Value = Gen 5.0 x16 | NVIDIA RTX PRO 5000 Blackwell (GB202 / sm_120a) / Memory Specifications · [hardware_specs_sm120.md L131](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-geforce/hardware-specs/hardware_specs_sm120.md#L131) |



<a id="memory"></a>

### 显存与带宽



**原卡历史资料怎样区分指令、峰值和用途**

| 板型或原架构 | 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- | --- |
| <a id="v-c1088920cb88"></a>RTX-PRO-5000-Blackwell | VRAM | Value = 48 GB or 72 GB GDDR7 ECC | NVIDIA RTX PRO 5000 Blackwell (GB202 / sm_120a) / Memory Specifications · [hardware_specs_sm120.md L126](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-geforce/hardware-specs/hardware_specs_sm120.md#L126) |
| <a id="v-bcb0ac8c7c5e"></a>RTX-PRO-5000-Blackwell | Memory Interface | Value = 512-bit | NVIDIA RTX PRO 5000 Blackwell (GB202 / sm_120a) / Memory Specifications · [hardware_specs_sm120.md L127](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-geforce/hardware-specs/hardware_specs_sm120.md#L127) |
| <a id="v-27ee75369e02"></a>RTX-PRO-5000-Blackwell | Memory Bandwidth | Value = 1.344 TB/s (datasheet: 1,344 GB/s) | NVIDIA RTX PRO 5000 Blackwell (GB202 / sm_120a) / Memory Specifications · [hardware_specs_sm120.md L128](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-geforce/hardware-specs/hardware_specs_sm120.md#L128) |



<a id="numeric-behavior"></a>

### 精度、数值转换与输入宽度



**原卡历史资料怎样区分指令、峰值和用途**

| 板型或原架构 | 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- | --- |
| <a id="v-11d56b123d9e"></a>RTX-PRO-5000-Blackwell | FP8 (Tensor Core, FP32 Accumulate) | Peak TFLOPS / TOPS = 516.0 TFLOPS；With Sparsity = 1,032.0 TFLOPS | NVIDIA RTX PRO 5000 Blackwell (GB202 / sm_120a)；Inference / low-precision training · [hardware_specs_sm120.md L118](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-geforce/hardware-specs/hardware_specs_sm120.md#L118) |
| <a id="v-70d0fb8129a9"></a>RTX-PRO-5000-Blackwell | FP4 (Tensor Core, FP32 Accumulate) | Peak TFLOPS / TOPS = 1,032.0 TOPS；With Sparsity = 2,064.0 TOPS | NVIDIA RTX PRO 5000 Blackwell (GB202 / sm_120a)；NVFP4 / MXFP4 quantized inference · [hardware_specs_sm120.md L119](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-geforce/hardware-specs/hardware_specs_sm120.md#L119) |



<a id="on-chip-memory"></a>

### 片上存储



**原卡历史资料怎样区分指令、峰值和用途**

| 板型或原架构 | 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- | --- |
| <a id="v-8b55ede098fc"></a>RTX-PRO-5000-Blackwell | Register File per SM | Value = 256 KB | NVIDIA RTX PRO 5000 Blackwell (GB202 / sm_120a) / Compute Units · [hardware_specs_sm120.md L146](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-geforce/hardware-specs/hardware_specs_sm120.md#L146) |
| <a id="v-6d80bbc96739"></a>RTX-PRO-5000-Blackwell | L1 Data Cache | Shared Memory per SM / Value = 128 KB physical pool | NVIDIA RTX PRO 5000 Blackwell (GB202 / sm_120a) / Compute Units · [hardware_specs_sm120.md L147](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-geforce/hardware-specs/hardware_specs_sm120.md#L147) |
| <a id="v-f31a845c8502"></a>RTX-PRO-5000-Blackwell | Available Dynamic Shared Memory Limit | Value = 99 KB / block (from existing sm_120 kernel design and measurement records) | NVIDIA RTX PRO 5000 Blackwell (GB202 / sm_120a) / Compute Units · [hardware_specs_sm120.md L148](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-geforce/hardware-specs/hardware_specs_sm120.md#L148) |
| <a id="v-6fc1b0b942fd"></a>RTX-PRO-5000-Blackwell | TMEM | SM120 / SM120a (RTX PRO 5000) = Not supported | Blackwell GeForce / RTX PRO Architecture Key Parameters (sm_120) / Key Differences from SM100 Data Center Blackwell · [hardware_specs_sm120.md L175](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-geforce/hardware-specs/hardware_specs_sm120.md#L175) |



<a id="power-thermal"></a>

### 功耗、稳态和温度



**原卡历史资料怎样区分指令、峰值和用途**

| 板型或原架构 | 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- | --- |
| <a id="v-4e5633f87f0a"></a>RTX-PRO-5000-Blackwell | TGP | Value = 300 W | NVIDIA RTX PRO 5000 Blackwell (GB202 / sm_120a) / Memory Specifications · [hardware_specs_sm120.md L130](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-geforce/hardware-specs/hardware_specs_sm120.md#L130) |



<a id="roofline"></a>

### 计算访存比与脊点



**原卡历史资料怎样区分指令、峰值和用途**

| 板型或原架构 | 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- | --- |
| <a id="v-b7f97e551c82"></a>RTX-PRO-5000-Blackwell | RTX PRO 5000 | Precision = FP16/BF16 Tensor；Ridge Point (FLOPs/Byte) = 258.0 / 1.344 ≈ 192 | Roofline Analysis Assistance / Identifying Bottlenecks · [hardware_specs_sm120.md L230](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-geforce/hardware-specs/hardware_specs_sm120.md#L230) |
| <a id="v-68ea7b1536cb"></a>RTX-PRO-5000-Blackwell | RTX PRO 5000 | Precision = FP8 Tensor；Ridge Point (FLOPs/Byte) = 516.0 / 1.344 ≈ 384 | Roofline Analysis Assistance / Identifying Bottlenecks · [hardware_specs_sm120.md L231](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-geforce/hardware-specs/hardware_specs_sm120.md#L231) |
| <a id="v-c4c1365a4141"></a>RTX-PRO-5000-Blackwell | RTX PRO 5000 | Precision = FP4 Tensor；Ridge Point (FLOPs/Byte) = 1032.0 / 1.344 ≈ 768 | Roofline Analysis Assistance / Identifying Bottlenecks · [hardware_specs_sm120.md L232](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-geforce/hardware-specs/hardware_specs_sm120.md#L232) |
| <a id="v-97a3d8ccd999"></a>RTX-PRO-5000-Blackwell | RTX PRO 5000 | Precision = FP32 CUDA；Ridge Point (FLOPs/Byte) = 65.0 / 1.344 ≈ 48 | Roofline Analysis Assistance / Identifying Bottlenecks · [hardware_specs_sm120.md L233](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-geforce/hardware-specs/hardware_specs_sm120.md#L233) |



<a id="tensor-core"></a>

### 矩阵计算与乘加



**原卡历史资料怎样区分指令、峰值和用途**

| 板型或原架构 | 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- | --- |
| <a id="v-3f658c9e0589"></a>RTX-PRO-5000-Blackwell | TF32 (Tensor Core) | Peak TFLOPS / TOPS = 129.0 TFLOPS；With Sparsity = 258.0 TFLOPS | NVIDIA RTX PRO 5000 Blackwell (GB202 / sm_120a)；Training / inference matrix multiply · [hardware_specs_sm120.md L116](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-geforce/hardware-specs/hardware_specs_sm120.md#L116) |
| <a id="v-84c619fc39a4"></a>RTX-PRO-5000-Blackwell | FP16 | BF16 (Tensor Core) / Peak TFLOPS / TOPS = 258.0 TFLOPS；BF16 (Tensor Core) / With Sparsity = 516.0 TFLOPS | NVIDIA RTX PRO 5000 Blackwell (GB202 / sm_120a)；Training / inference · [hardware_specs_sm120.md L117](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-geforce/hardware-specs/hardware_specs_sm120.md#L117) |
| <a id="v-02a24f26827e"></a>RTX-PRO-5000-Blackwell | INT8 (Tensor Core) | Peak TFLOPS / TOPS = 516.0 TOPS；With Sparsity = 1,032.0 TOPS | NVIDIA RTX PRO 5000 Blackwell (GB202 / sm_120a)；Quantized inference · [hardware_specs_sm120.md L120](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-geforce/hardware-specs/hardware_specs_sm120.md#L120) |
| <a id="v-a1b26d8916e0"></a>RTX-PRO-5000-Blackwell | FP4 | FP6 / SM120 / SM120a (RTX PRO 5000) = Supported | Blackwell GeForce / RTX PRO Architecture Key Parameters (sm_120) / Key Differences from SM100 Data Center Blackwell · [hardware_specs_sm120.md L178](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-geforce/hardware-specs/hardware_specs_sm120.md#L178) |
