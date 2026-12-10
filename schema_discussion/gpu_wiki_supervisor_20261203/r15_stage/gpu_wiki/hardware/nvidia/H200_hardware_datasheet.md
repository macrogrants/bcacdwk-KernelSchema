# H200 硬件与适用口径

估算 H200 时保留 Hopper 精度、封装、容量和各自的来源。论文的执行时延另按其方法和目标读。 [Wiki 入口](../../README.md)


<a id="compute"></a>

### 执行单元与算术精度



**原卡历史资料怎样区分指令、峰值和用途**

| 板型或原架构 | 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- | --- |
| <a id="v-577c9c0ce6d2"></a>H200 | FP32 (CUDA Core) | Peak TFLOPS = 67.0 TFLOPS | NVIDIA H200 (sm_90, Hopper)；Same as H100 · [hardware_specs_hopper.md L92](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md#L92) |



<a id="execution-limits"></a>

### 执行资源与启动上限



**原卡历史资料怎样区分指令、峰值和用途**

| 板型或原架构 | 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- | --- |
| <a id="v-49ee3287ced3"></a>H200 | Streaming Multiprocessors (SMs) | Value = 132 | NVIDIA H200 (sm_90, Hopper) / Compute Units · [hardware_specs_hopper.md L106](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md#L106) |
| <a id="v-632bc4b4ec3a"></a>H200 | All other parameters same as H100 | Value = 原列 — | NVIDIA H200 (sm_90, Hopper) / Compute Units · [hardware_specs_hopper.md L107](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md#L107) |



<a id="memory"></a>

### 显存与带宽



**原卡历史资料怎样区分指令、峰值和用途**

| 板型或原架构 | 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- | --- |
| <a id="v-803fc0edbdfd"></a>H200 | VRAM | Value = 141 GB HBM3e | NVIDIA H200 (sm_90, Hopper) / Memory Specifications · [hardware_specs_hopper.md L98](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md#L98) |
| <a id="v-3ac30088a850"></a>H200 | Memory Bandwidth | Value = 4.8 TB/s | NVIDIA H200 (sm_90, Hopper) / Memory Specifications · [hardware_specs_hopper.md L99](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md#L99) |



<a id="power-thermal"></a>

### 功耗、稳态和温度



**原卡历史资料怎样区分指令、峰值和用途**

| 板型或原架构 | 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- | --- |
| <a id="v-39d64be1213b"></a>H200 | TDP | Value = 700 W | NVIDIA H200 (sm_90, Hopper) / Memory Specifications · [hardware_specs_hopper.md L100](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md#L100) |



<a id="roofline"></a>

### 计算访存比与脊点



**原卡历史资料怎样区分指令、峰值和用途**

| 板型或原架构 | 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- | --- |
| <a id="v-dd1fd7e98222"></a>H200 | H200 | Precision = FP16/BF16；Ridge Point (FLOPs/Byte) = 989.4 / 4.8 ≈ 206 | Roofline Analysis Aid / Identify Bottleneck · [hardware_specs_hopper.md L190](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md#L190) |
| <a id="v-e49e1f40e66f"></a>H200 | H200 | Precision = FP8；Ridge Point (FLOPs/Byte) = 1978.9 / 4.8 ≈ 412 | Roofline Analysis Aid / Identify Bottleneck · [hardware_specs_hopper.md L191](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md#L191) |



<a id="roofline-model"></a>

### 软件使用的 roofline 分母



<details>
<summary>固定软件选型或实现条件（22 组）</summary>

适用范围：NVIDIA H200 (sm_90, Hopper, HBM3e)（库或项目条件）；工具内置 roofline 假设；对应版本、精度和稀疏条件须核。

| 参数或技术问题 | 值与原单位 | 证据 |
| --- | --- | --- |
| <a id="v-98f99edeba22"></a>fp64_tensor | 33.5 TFLOPS（原工具函数命名；整数原表另核 TOPS） | [compute_utilization.py L83](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/common/compute_utilization.py#L83) |
| <a id="v-c043547ead3d"></a>fp32_cuda | 67.0 TFLOPS（原工具函数命名；整数原表另核 TOPS） | [compute_utilization.py L84](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/common/compute_utilization.py#L84) |
| <a id="v-a9b80be890f3"></a>tf32 | 494.7 TFLOPS（原工具函数命名；整数原表另核 TOPS） | [compute_utilization.py L85](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/common/compute_utilization.py#L85) |
| <a id="v-627f35430645"></a>fp16 | 989.4 TFLOPS（原工具函数命名；整数原表另核 TOPS） | [compute_utilization.py L86](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/common/compute_utilization.py#L86) |
| <a id="v-2f168c66f2b5"></a>bf16 | 989.4 TFLOPS（原工具函数命名；整数原表另核 TOPS） | [compute_utilization.py L87](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/common/compute_utilization.py#L87) |
| <a id="v-fb39fdb71380"></a>fp8 | 1978.9 TFLOPS（原工具函数命名；整数原表另核 TOPS） | [compute_utilization.py L88](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/common/compute_utilization.py#L88) |
| <a id="v-d8605ec258f8"></a>int8 | 1978.9 TFLOPS（原工具函数命名；整数原表另核 TOPS） | [compute_utilization.py L89](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/common/compute_utilization.py#L89) |
| <a id="v-74bcdfde62d5"></a>memory_bandwidth_tb_s | 4.8 TB/s | [compute_utilization.py L90](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/common/compute_utilization.py#L90) |
| <a id="v-e502bd9f34d2"></a>num_units | 132 SM | [compute_utilization.py L91](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/common/compute_utilization.py#L91) |
| <a id="v-3ce71be12c0c"></a>unit_type | SM | [compute_utilization.py L92](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/common/compute_utilization.py#L92) |
| <a id="v-73add7fe6d89"></a>description | NVIDIA H200 (sm_90, Hopper, HBM3e) | [compute_utilization.py L93](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/common/compute_utilization.py#L93) |
| <a id="v-1e80c0493393"></a>fp64_tensor | 33.5 TFLOPS（原工具函数命名；整数原表另核 TOPS） | [compute_utilization.py L83](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/resources/tools/compute_utilization.py#L83) |
| <a id="v-42d1b5e84ca9"></a>fp32_cuda | 67.0 TFLOPS（原工具函数命名；整数原表另核 TOPS） | [compute_utilization.py L84](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/resources/tools/compute_utilization.py#L84) |
| <a id="v-2ee2a8e7cc8b"></a>tf32 | 494.7 TFLOPS（原工具函数命名；整数原表另核 TOPS） | [compute_utilization.py L85](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/resources/tools/compute_utilization.py#L85) |
| <a id="v-e695b92ecbfa"></a>fp16 | 989.4 TFLOPS（原工具函数命名；整数原表另核 TOPS） | [compute_utilization.py L86](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/resources/tools/compute_utilization.py#L86) |
| <a id="v-16fca2f43dad"></a>bf16 | 989.4 TFLOPS（原工具函数命名；整数原表另核 TOPS） | [compute_utilization.py L87](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/resources/tools/compute_utilization.py#L87) |
| <a id="v-b4cff3f99571"></a>fp8 | 1978.9 TFLOPS（原工具函数命名；整数原表另核 TOPS） | [compute_utilization.py L88](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/resources/tools/compute_utilization.py#L88) |
| <a id="v-cb003d73a484"></a>int8 | 1978.9 TFLOPS（原工具函数命名；整数原表另核 TOPS） | [compute_utilization.py L89](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/resources/tools/compute_utilization.py#L89) |
| <a id="v-620df46b8b26"></a>memory_bandwidth_tb_s | 4.8 TB/s | [compute_utilization.py L90](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/resources/tools/compute_utilization.py#L90) |
| <a id="v-5d5d2b831dc9"></a>num_units | 132 SM | [compute_utilization.py L91](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/resources/tools/compute_utilization.py#L91) |
| <a id="v-19bda7bcf31a"></a>unit_type | SM | [compute_utilization.py L92](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/resources/tools/compute_utilization.py#L92) |
| <a id="v-8009d4fff34d"></a>description | NVIDIA H200 (sm_90, Hopper, HBM3e) | [compute_utilization.py L93](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/resources/tools/compute_utilization.py#L93) |

</details>



<a id="source-assumptions"></a>

### source assumptions



**固定软件选型或实现条件**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="v-bf45921e123e"></a>shared memory | 228 KB | H100,H200,sm_90（库或项目条件）；H100,H200,sm_90 | [kernel_config.h L6](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/bgmv_moe/kernel_config.h#L6) |



<a id="tensor-core"></a>

### 矩阵计算与乘加



**原卡历史资料怎样区分指令、峰值和用途**

| 板型或原架构 | 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- | --- |
| <a id="v-00028149b7f8"></a>H200 | FP16 | BF16 (Tensor Core) / Peak TFLOPS = 989.4 TFLOPS | NVIDIA H200 (sm_90, Hopper)；Same as H100 · [hardware_specs_hopper.md L90](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md#L90) |
| <a id="v-b402858a31d8"></a>H200 | FP8 (Tensor Core) | Peak TFLOPS = 1,978.9 TFLOPS | NVIDIA H200 (sm_90, Hopper)；Same as H100 · [hardware_specs_hopper.md L91](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md#L91) |
