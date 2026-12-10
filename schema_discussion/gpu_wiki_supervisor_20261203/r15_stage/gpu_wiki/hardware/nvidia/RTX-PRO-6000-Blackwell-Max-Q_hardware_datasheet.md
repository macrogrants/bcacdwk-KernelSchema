# RTX-PRO-6000-Blackwell-Max-Q 硬件与适用口径

预算适用 Max-Q 版。每项保留原列及其限定，功耗与时钟应依据相同的版本和运行条件。 [Wiki 入口](../../README.md)


<a id="compute"></a>

### 执行单元与算术精度



**原卡历史资料怎样区分指令、峰值和用途**

| 板型或原架构 | 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- | --- |
| <a id="v-42dd7e7deb86"></a>RTX-PRO-6000-Blackwell-Max-Q | FP64 (CUDA Core) | Peak TFLOPS / TOPS = 1.71 TFLOPS；With Sparsity = 原列 — | NVIDIA RTX PRO 6000 Blackwell Max-Q Workstation Edition (GB202 / sm_120)；Program correctness / compatibility (officially 1/64 of FP32) · [hardware_specs_sm120.md L72](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-geforce/hardware-specs/hardware_specs_sm120.md#L72) |
| <a id="v-1747c8a79080"></a>RTX-PRO-6000-Blackwell-Max-Q | FP32 (CUDA Core) | Peak TFLOPS / TOPS = 109.7 TFLOPS；With Sparsity = 原列 — | NVIDIA RTX PRO 6000 Blackwell Max-Q Workstation Edition (GB202 / sm_120)；General-purpose compute, element-wise, reduction · [hardware_specs_sm120.md L73](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-geforce/hardware-specs/hardware_specs_sm120.md#L73) |



<a id="execution-limits"></a>

### 执行资源与启动上限



<details>
<summary>原卡历史资料怎样区分指令、峰值和用途（9 组）</summary>

| 板型或原架构 | 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- | --- |
| <a id="v-e9980b0da9e3"></a>RTX-PRO-6000-Blackwell-Max-Q | GPCs | Value = 12 | NVIDIA RTX PRO 6000 Blackwell Max-Q Workstation Edition (GB202 / sm_120) / Compute Units · [hardware_specs_sm120.md L96](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-geforce/hardware-specs/hardware_specs_sm120.md#L96) |
| <a id="v-c1d706bc48f8"></a>RTX-PRO-6000-Blackwell-Max-Q | TPCs | Value = 94 | NVIDIA RTX PRO 6000 Blackwell Max-Q Workstation Edition (GB202 / sm_120) / Compute Units · [hardware_specs_sm120.md L97](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-geforce/hardware-specs/hardware_specs_sm120.md#L97) |
| <a id="v-b97f6e717404"></a>RTX-PRO-6000-Blackwell-Max-Q | SMs | Value = 188 | NVIDIA RTX PRO 6000 Blackwell Max-Q Workstation Edition (GB202 / sm_120) / Compute Units · [hardware_specs_sm120.md L98](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-geforce/hardware-specs/hardware_specs_sm120.md#L98) |
| <a id="v-77f988f9fff7"></a>RTX-PRO-6000-Blackwell-Max-Q | CUDA Cores | Value = 24,064 | NVIDIA RTX PRO 6000 Blackwell Max-Q Workstation Edition (GB202 / sm_120) / Compute Units · [hardware_specs_sm120.md L99](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-geforce/hardware-specs/hardware_specs_sm120.md#L99) |
| <a id="v-03c6b1b0dd77"></a>RTX-PRO-6000-Blackwell-Max-Q | Tensor Cores (5th gen) | Value = 752 | NVIDIA RTX PRO 6000 Blackwell Max-Q Workstation Edition (GB202 / sm_120) / Compute Units · [hardware_specs_sm120.md L100](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-geforce/hardware-specs/hardware_specs_sm120.md#L100) |
| <a id="v-98f9fe79d936"></a>RTX-PRO-6000-Blackwell-Max-Q | RT Cores (4th gen) | Value = 188 | NVIDIA RTX PRO 6000 Blackwell Max-Q Workstation Edition (GB202 / sm_120) / Compute Units · [hardware_specs_sm120.md L101](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-geforce/hardware-specs/hardware_specs_sm120.md#L101) |
| <a id="v-951ede53c163"></a>RTX-PRO-6000-Blackwell-Max-Q | Texture Units | Value = 752 | NVIDIA RTX PRO 6000 Blackwell Max-Q Workstation Edition (GB202 / sm_120) / Compute Units · [hardware_specs_sm120.md L102](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-geforce/hardware-specs/hardware_specs_sm120.md#L102) |
| <a id="v-34e19baca47d"></a>RTX-PRO-6000-Blackwell-Max-Q | ROPs | Value = 192 | NVIDIA RTX PRO 6000 Blackwell Max-Q Workstation Edition (GB202 / sm_120) / Compute Units · [hardware_specs_sm120.md L103](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-geforce/hardware-specs/hardware_specs_sm120.md#L103) |
| <a id="v-e0123831e1c9"></a>RTX-PRO-6000-Blackwell-Max-Q | GPU Boost Clock | Value = 2,280 MHz | NVIDIA RTX PRO 6000 Blackwell Max-Q Workstation Edition (GB202 / sm_120) / Compute Units · [hardware_specs_sm120.md L104](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-geforce/hardware-specs/hardware_specs_sm120.md#L104) |

</details>



<a id="interconnect"></a>

### 互联与方向



**原卡历史资料怎样区分指令、峰值和用途**

| 板型或原架构 | 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- | --- |
| <a id="v-58b51925c8dc"></a>RTX-PRO-6000-Blackwell-Max-Q | PCIe | Value = Gen 5 | NVIDIA RTX PRO 6000 Blackwell Max-Q Workstation Edition (GB202 / sm_120) / Memory Specifications · [hardware_specs_sm120.md L90](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-geforce/hardware-specs/hardware_specs_sm120.md#L90) |



<a id="memory"></a>

### 显存与带宽



**原卡历史资料怎样区分指令、峰值和用途**

| 板型或原架构 | 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- | --- |
| <a id="v-bd8d10f63e49"></a>RTX-PRO-6000-Blackwell-Max-Q | VRAM | Value = 96 GB GDDR7 ECC | NVIDIA RTX PRO 6000 Blackwell Max-Q Workstation Edition (GB202 / sm_120) / Memory Specifications · [hardware_specs_sm120.md L84](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-geforce/hardware-specs/hardware_specs_sm120.md#L84) |
| <a id="v-2e81e881a38b"></a>RTX-PRO-6000-Blackwell-Max-Q | Memory Interface | Value = 512-bit | NVIDIA RTX PRO 6000 Blackwell Max-Q Workstation Edition (GB202 / sm_120) / Memory Specifications · [hardware_specs_sm120.md L85](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-geforce/hardware-specs/hardware_specs_sm120.md#L85) |
| <a id="v-3f6e9204611d"></a>RTX-PRO-6000-Blackwell-Max-Q | Memory Data Rate | Value = 28 Gbps | NVIDIA RTX PRO 6000 Blackwell Max-Q Workstation Edition (GB202 / sm_120) / Memory Specifications · [hardware_specs_sm120.md L86](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-geforce/hardware-specs/hardware_specs_sm120.md#L86) |
| <a id="v-e20a04b64c83"></a>RTX-PRO-6000-Blackwell-Max-Q | Memory Bandwidth | Value = 1.792 TB/s | NVIDIA RTX PRO 6000 Blackwell Max-Q Workstation Edition (GB202 / sm_120) / Memory Specifications · [hardware_specs_sm120.md L87](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-geforce/hardware-specs/hardware_specs_sm120.md#L87) |



<a id="numeric-behavior"></a>

### 精度、数值转换与输入宽度



**原卡历史资料怎样区分指令、峰值和用途**

| 板型或原架构 | 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- | --- |
| <a id="v-1118164bbc3d"></a>RTX-PRO-6000-Blackwell-Max-Q | FP8 (Tensor Core, FP32 Accumulate) | Peak TFLOPS / TOPS = 877.9 TFLOPS；With Sparsity = 1,755.7 TFLOPS | NVIDIA RTX PRO 6000 Blackwell Max-Q Workstation Edition (GB202 / sm_120)；Inference / low-precision training · [hardware_specs_sm120.md L76](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-geforce/hardware-specs/hardware_specs_sm120.md#L76) |
| <a id="v-48e13a5d2826"></a>RTX-PRO-6000-Blackwell-Max-Q | FP4 (Tensor Core, FP32 Accumulate) | Peak TFLOPS / TOPS = 1,755.7 TOPS；With Sparsity = 3,511.4 TOPS | NVIDIA RTX PRO 6000 Blackwell Max-Q Workstation Edition (GB202 / sm_120)；NVFP4 / MXFP4 quantized inference · [hardware_specs_sm120.md L77](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-geforce/hardware-specs/hardware_specs_sm120.md#L77) |



<a id="on-chip-memory"></a>

### 片上存储



**原卡历史资料怎样区分指令、峰值和用途**

| 板型或原架构 | 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- | --- |
| <a id="v-06b6cd8df12a"></a>RTX-PRO-6000-Blackwell-Max-Q | L2 Cache | Value = 128 MB | NVIDIA RTX PRO 6000 Blackwell Max-Q Workstation Edition (GB202 / sm_120) / Memory Specifications · [hardware_specs_sm120.md L88](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-geforce/hardware-specs/hardware_specs_sm120.md#L88) |
| <a id="v-3328328833b2"></a>RTX-PRO-6000-Blackwell-Max-Q | Register File per SM | Value = 256 KB | NVIDIA RTX PRO 6000 Blackwell Max-Q Workstation Edition (GB202 / sm_120) / Compute Units · [hardware_specs_sm120.md L105](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-geforce/hardware-specs/hardware_specs_sm120.md#L105) |
| <a id="v-8e26dc8d579d"></a>RTX-PRO-6000-Blackwell-Max-Q | L1 Data Cache | Shared Memory per SM / Value = 128 KB physical pool | NVIDIA RTX PRO 6000 Blackwell Max-Q Workstation Edition (GB202 / sm_120) / Compute Units · [hardware_specs_sm120.md L106](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-geforce/hardware-specs/hardware_specs_sm120.md#L106) |



<a id="power-thermal"></a>

### 功耗、稳态和温度



**原卡历史资料怎样区分指令、峰值和用途**

| 板型或原架构 | 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- | --- |
| <a id="v-7972e3da4d36"></a>RTX-PRO-6000-Blackwell-Max-Q | TGP | Value = 300 W | NVIDIA RTX PRO 6000 Blackwell Max-Q Workstation Edition (GB202 / sm_120) / Memory Specifications · [hardware_specs_sm120.md L89](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-geforce/hardware-specs/hardware_specs_sm120.md#L89) |



<a id="tensor-core"></a>

### 矩阵计算与乘加



**原卡历史资料怎样区分指令、峰值和用途**

| 板型或原架构 | 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- | --- |
| <a id="v-6830414c7bc7"></a>RTX-PRO-6000-Blackwell-Max-Q | TF32 (Tensor Core) | Peak TFLOPS / TOPS = 219.5 TFLOPS；With Sparsity = 438.9 TFLOPS | NVIDIA RTX PRO 6000 Blackwell Max-Q Workstation Edition (GB202 / sm_120)；Training / inference matrix multiply · [hardware_specs_sm120.md L74](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-geforce/hardware-specs/hardware_specs_sm120.md#L74) |
| <a id="v-3878aaa5afb8"></a>RTX-PRO-6000-Blackwell-Max-Q | FP16 | BF16 (Tensor Core) / Peak TFLOPS / TOPS = 438.9 TFLOPS；BF16 (Tensor Core) / With Sparsity = 877.9 TFLOPS | NVIDIA RTX PRO 6000 Blackwell Max-Q Workstation Edition (GB202 / sm_120)；Training / inference · [hardware_specs_sm120.md L75](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-geforce/hardware-specs/hardware_specs_sm120.md#L75) |
| <a id="v-0308807bd738"></a>RTX-PRO-6000-Blackwell-Max-Q | INT8 (Tensor Core) | Peak TFLOPS / TOPS = 877.9 TOPS；With Sparsity = 1,755.7 TOPS | NVIDIA RTX PRO 6000 Blackwell Max-Q Workstation Edition (GB202 / sm_120)；Quantized inference · [hardware_specs_sm120.md L78](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-geforce/hardware-specs/hardware_specs_sm120.md#L78) |
