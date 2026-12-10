# H20 硬件与适用口径

下列信息来自固定的选型或历史卡档，保留 H20 对应的原列、软件修订和带宽口径。 [Wiki 入口](../../README.md)


<a id="compute"></a>

### 执行单元与算术精度



**原卡历史资料怎样区分指令、峰值和用途**

| 板型或原架构 | 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- | --- |
| <a id="v-b890950829cc"></a>H20 | FP32 (CUDA Core) | Peak TFLOPS = ~39.6 TFLOPS | NVIDIA H20 (sm_90, Hopper)；78 SMs · [hardware_specs_hopper.md L61](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md#L61) |



<a id="execution-limits"></a>

### 执行资源与启动上限



**原卡历史资料怎样区分指令、峰值和用途**

| 板型或原架构 | 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- | --- |
| <a id="v-f48854d54a28"></a>H20 | Streaming Multiprocessors (SMs) | Value = 78 | NVIDIA H20 (sm_90, Hopper) / Compute Units · [hardware_specs_hopper.md L75](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md#L75) |
| <a id="v-38eb8fd3914a"></a>H20 | CUDA Cores | Value = 9,984 | NVIDIA H20 (sm_90, Hopper) / Compute Units · [hardware_specs_hopper.md L76](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md#L76) |
| <a id="v-66ef83fc75b3"></a>H20 | Tensor Cores (4th gen) | Value = 312 | NVIDIA H20 (sm_90, Hopper) / Compute Units · [hardware_specs_hopper.md L77](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md#L77) |
| <a id="v-a28cdfdc98f3"></a>H20 | Registers per SM | Value = 65,536 × 32-bit | NVIDIA H20 (sm_90, Hopper) / Compute Units · [hardware_specs_hopper.md L78](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md#L78) |
| <a id="v-91c2a7279018"></a>H20 | Max Registers per Thread | Value = 255 | NVIDIA H20 (sm_90, Hopper) / Compute Units · [hardware_specs_hopper.md L79](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md#L79) |



<a id="memory"></a>

### 显存与带宽



**原卡历史资料怎样区分指令、峰值和用途**

| 板型或原架构 | 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- | --- |
| <a id="v-00f4f3f04290"></a>H20 | VRAM | Value = 96 GB HBM3 | NVIDIA H20 (sm_90, Hopper) / Memory Specifications · [hardware_specs_hopper.md L67](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md#L67) |
| <a id="v-00795561506f"></a>H20 | Memory Bandwidth | Value = 4.0 TB/s | NVIDIA H20 (sm_90, Hopper) / Memory Specifications · [hardware_specs_hopper.md L68](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md#L68) |



<a id="on-chip-memory"></a>

### 片上存储



**原卡历史资料怎样区分指令、峰值和用途**

| 板型或原架构 | 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- | --- |
| <a id="v-bce2e0f728bf"></a>H20 | Shared Memory per SM | Value = Up to 228 KB (configurable) | NVIDIA H20 (sm_90, Hopper) / Compute Units · [hardware_specs_hopper.md L80](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md#L80) |



<a id="power-thermal"></a>

### 功耗、稳态和温度



**原卡历史资料怎样区分指令、峰值和用途**

| 板型或原架构 | 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- | --- |
| <a id="v-f4b88e83fe20"></a>H20 | TDP | Value = 400 W | NVIDIA H20 (sm_90, Hopper) / Memory Specifications · [hardware_specs_hopper.md L69](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md#L69) |



<a id="roofline"></a>

### 计算访存比与脊点



**原卡历史资料怎样区分指令、峰值和用途**

| 板型或原架构 | 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- | --- |
| <a id="v-b79216b255d5"></a>H20 | H20 | Precision = FP16/BF16；Ridge Point (FLOPs/Byte) = 148.0 / 4.0 ≈ 37 | Roofline Analysis Aid / Identify Bottleneck · [hardware_specs_hopper.md L188](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md#L188) |
| <a id="v-83753937db09"></a>H20 | H20 | Precision = FP8；Ridge Point (FLOPs/Byte) = 296.0 / 4.0 ≈ 74 | Roofline Analysis Aid / Identify Bottleneck · [hardware_specs_hopper.md L189](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md#L189) |



<a id="roofline-model"></a>

### 软件使用的 roofline 分母



<details>
<summary>固定软件选型或实现条件（18 组）</summary>

适用范围：NVIDIA H20 (sm_90, Hopper)（库或项目条件）；工具内置 roofline 假设；对应版本、精度和稀疏条件须核。

| 参数或技术问题 | 值与原单位 | 证据 |
| --- | --- | --- |
| <a id="v-a4c2de74f97d"></a>fp16 | 148.0 TFLOPS（原工具函数命名；整数原表另核 TOPS） | [compute_utilization.py L72](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/common/compute_utilization.py#L72) |
| <a id="v-5378d41be2f0"></a>bf16 | 148.0 TFLOPS（原工具函数命名；整数原表另核 TOPS） | [compute_utilization.py L73](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/common/compute_utilization.py#L73) |
| <a id="v-e14d9acffd5e"></a>fp8 | 296.0 TFLOPS（原工具函数命名；整数原表另核 TOPS） | [compute_utilization.py L74](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/common/compute_utilization.py#L74) |
| <a id="v-5015847bc36c"></a>int8 | 296.0 TFLOPS（原工具函数命名；整数原表另核 TOPS） | [compute_utilization.py L75](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/common/compute_utilization.py#L75) |
| <a id="v-933ebe6de105"></a>fp32_cuda | 39.6 TFLOPS（原工具函数命名；整数原表另核 TOPS） | [compute_utilization.py L76](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/common/compute_utilization.py#L76) |
| <a id="v-d6a0f04b0ba7"></a>memory_bandwidth_tb_s | 4.0 TB/s | [compute_utilization.py L77](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/common/compute_utilization.py#L77) |
| <a id="v-72742d3173c0"></a>num_units | 78 SM | [compute_utilization.py L78](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/common/compute_utilization.py#L78) |
| <a id="v-9e49297de9af"></a>unit_type | SM | [compute_utilization.py L79](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/common/compute_utilization.py#L79) |
| <a id="v-0fa75f387aee"></a>description | NVIDIA H20 (sm_90, Hopper) | [compute_utilization.py L80](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/common/compute_utilization.py#L80) |
| <a id="v-ba806bcbe01b"></a>fp16 | 148.0 TFLOPS（原工具函数命名；整数原表另核 TOPS） | [compute_utilization.py L72](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/resources/tools/compute_utilization.py#L72) |
| <a id="v-a09955bd51ad"></a>bf16 | 148.0 TFLOPS（原工具函数命名；整数原表另核 TOPS） | [compute_utilization.py L73](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/resources/tools/compute_utilization.py#L73) |
| <a id="v-762abb77a103"></a>fp8 | 296.0 TFLOPS（原工具函数命名；整数原表另核 TOPS） | [compute_utilization.py L74](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/resources/tools/compute_utilization.py#L74) |
| <a id="v-56853016500c"></a>int8 | 296.0 TFLOPS（原工具函数命名；整数原表另核 TOPS） | [compute_utilization.py L75](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/resources/tools/compute_utilization.py#L75) |
| <a id="v-171d06c5ebf1"></a>fp32_cuda | 39.6 TFLOPS（原工具函数命名；整数原表另核 TOPS） | [compute_utilization.py L76](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/resources/tools/compute_utilization.py#L76) |
| <a id="v-99695d04e07d"></a>memory_bandwidth_tb_s | 4.0 TB/s | [compute_utilization.py L77](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/resources/tools/compute_utilization.py#L77) |
| <a id="v-35560ad6bc1e"></a>num_units | 78 SM | [compute_utilization.py L78](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/resources/tools/compute_utilization.py#L78) |
| <a id="v-e9e5343af976"></a>unit_type | SM | [compute_utilization.py L79](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/resources/tools/compute_utilization.py#L79) |
| <a id="v-0b7ba78b19ad"></a>description | NVIDIA H20 (sm_90, Hopper) | [compute_utilization.py L80](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/resources/tools/compute_utilization.py#L80) |

</details>



<a id="tensor-core"></a>

### 矩阵计算与乘加



**原卡历史资料怎样区分指令、峰值和用途**

| 板型或原架构 | 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- | --- |
| <a id="v-774eb2fd98b4"></a>H20 | FP16 | BF16 (Tensor Core) / Peak TFLOPS = ~148 TFLOPS | NVIDIA H20 (sm_90, Hopper)；78 SMs · [hardware_specs_hopper.md L59](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md#L59) |
| <a id="v-123899aa1d83"></a>H20 | FP8 (Tensor Core) | Peak TFLOPS = ~296 TFLOPS | NVIDIA H20 (sm_90, Hopper)；78 SMs · [hardware_specs_hopper.md L60](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md#L60) |
