# MI308X 硬件与适用口径

读 MI308X 的原卡列时区分矩阵算力、显存带宽和 FLOP/byte 脊点。迁移数据曾将若干备注和带宽列写入 sparse 字段，下面按原作者物理列判读。 [Wiki 入口](../../README.md)


<a id="comparison"></a>

### 原架构对照



**原卡历史资料怎样区分指令、峰值和用途**

| 板型或原架构 | 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- | --- |
| <a id="v-05729c0082d8"></a>MI308X vs MI300X Quick Comparison | XCDs | Ratio = 0.5× | MI308X vs MI300X Quick Comparison · [hardware_specs_mi308x.md L140](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi308x/hardware-specs/hardware_specs_mi308x.md#L140) |
| <a id="v-77d5ed9d1d1b"></a>MI308X vs MI300X Quick Comparison | CUs | Ratio = 0.26× | MI308X vs MI300X Quick Comparison · [hardware_specs_mi308x.md L141](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi308x/hardware-specs/hardware_specs_mi308x.md#L141) |
| <a id="v-6d9ffe39489d"></a>MI308X vs MI300X Quick Comparison | BF16 Peak TFLOPS | Ratio = 0.16× | MI308X vs MI300X Quick Comparison · [hardware_specs_mi308x.md L142](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi308x/hardware-specs/hardware_specs_mi308x.md#L142) |
| <a id="v-32a45c8d64be"></a>MI308X vs MI300X Quick Comparison | HBM Bandwidth | Ratio = 1.0× | MI308X vs MI300X Quick Comparison · [hardware_specs_mi308x.md L143](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi308x/hardware-specs/hardware_specs_mi308x.md#L143) |
| <a id="v-d23997c79062"></a>MI308X vs MI300X Quick Comparison | VRAM | Ratio = 0.67× | MI308X vs MI300X Quick Comparison · [hardware_specs_mi308x.md L144](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi308x/hardware-specs/hardware_specs_mi308x.md#L144) |
| <a id="v-b0743191b5ff"></a>MI308X vs MI300X Quick Comparison | BF16 Ridge Point | Ratio = 0.16× | MI308X vs MI300X Quick Comparison · [hardware_specs_mi308x.md L145](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi308x/hardware-specs/hardware_specs_mi308x.md#L145) |
| <a id="v-4a03358994f4"></a>MI308X vs MI300X Quick Comparison | LDS | CU / Ratio = 1.0× | MI308X vs MI300X Quick Comparison · [hardware_specs_mi308x.md L146](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi308x/hardware-specs/hardware_specs_mi308x.md#L146) |



<a id="compute"></a>

### 执行单元与算术精度



**原卡历史资料怎样区分指令、峰值和用途**

| 板型或原架构 | 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- | --- |
| <a id="v-2afb70d91492"></a>MI308X | FP64 (Vector) | Peak TFLOPS = 21.5 TFLOPS | AMD Instinct MI308X (gfx942 / CDNA3)；80 CUs × 64 lanes × 2100 MHz · [hardware_specs_mi308x.md L25](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi308x/hardware-specs/hardware_specs_mi308x.md#L25) |
| <a id="v-15cdeaea1bb4"></a>MI308X | FP64 (Matrix) | Peak TFLOPS = 43.0 TFLOPS | AMD Instinct MI308X (gfx942 / CDNA3)；2× FP64 vector · [hardware_specs_mi308x.md L26](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi308x/hardware-specs/hardware_specs_mi308x.md#L26) |
| <a id="v-934506077a35"></a>MI308X | FP32 (Vector) | Peak TFLOPS = 43.0 TFLOPS | AMD Instinct MI308X (gfx942 / CDNA3)；General-purpose computation · [hardware_specs_mi308x.md L27](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi308x/hardware-specs/hardware_specs_mi308x.md#L27) |



**固定历史资料的原卡与字段**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="v-c7e60b9251fa"></a>fp64 dense | 21.5 TFLOPS | mi308x；arch=cdna3; sm_arch=None; cc=None; dtype=fp64; raw engine=cuda-core; provenance=architecture-analysis | [mi308x.json L20](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/amd/cdna3/mi308x.json#L20-L20) |
| <a id="v-b9f7bf0758fb"></a>fp64 dense | 43 TFLOPS | mi308x；arch=cdna3; sm_arch=None; cc=None; dtype=fp64; raw engine=tensor-core; provenance=architecture-analysis | [mi308x.json L28](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/amd/cdna3/mi308x.json#L28-L28) |
| <a id="v-7cbee66180c6"></a>fp32 dense | 43 TFLOPS | mi308x；arch=cdna3; sm_arch=None; cc=None; dtype=fp32; raw engine=cuda-core; provenance=architecture-analysis | [mi308x.json L36](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/amd/cdna3/mi308x.json#L36-L36) |



<a id="execution-limits"></a>

### 执行资源与启动上限



<details>
<summary>原卡历史资料怎样区分指令、峰值和用途（16 组）</summary>

| 板型或原架构 | 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- | --- |
| <a id="v-940fa05fc5f7"></a>MI308X | Memory Type | Value = HBM3 | AMD Instinct MI308X (gfx942 / CDNA3) / Memory Specifications · [hardware_specs_mi300x.md L64](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi300x/hardware-specs/hardware_specs_mi300x.md#L64) |
| <a id="v-8c67173551a6"></a>MI308X | XCD Count | Value = 4 | AMD Instinct MI308X (gfx942 / CDNA3) / Compute Units · [hardware_specs_mi308x.md L44](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi308x/hardware-specs/hardware_specs_mi308x.md#L44) |
| <a id="v-94b371008c03"></a>MI308X | Compute Units | Value = 80 (20 per XCD) | AMD Instinct MI308X (gfx942 / CDNA3) / Compute Units · [hardware_specs_mi308x.md L45](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi308x/hardware-specs/hardware_specs_mi308x.md#L45) |
| <a id="v-4687f7b833a1"></a>MI308X | Stream Processors | Value = 5,120 | AMD Instinct MI308X (gfx942 / CDNA3) / Compute Units · [hardware_specs_mi308x.md L46](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi308x/hardware-specs/hardware_specs_mi308x.md#L46) |
| <a id="v-72d19c41e674"></a>MI308X | Peak Clock | Value = 2,100 MHz | AMD Instinct MI308X (gfx942 / CDNA3) / Compute Units · [hardware_specs_mi308x.md L48](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi308x/hardware-specs/hardware_specs_mi308x.md#L48) |
| <a id="v-57ba2104f125"></a>CDNA3 / gfx942 | 16×16×4 | Execution Cycles = 32 Execution Cycles | CDNA3 Architecture Key Parameters (gfx942) / MFMA Instruction Specifications · [hardware_specs_mi308x.md L96](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi308x/hardware-specs/hardware_specs_mi308x.md#L96) |
| <a id="v-5b4cad743520"></a>CDNA3 / gfx942 | 32×32×2 | Execution Cycles = 64 Execution Cycles | CDNA3 Architecture Key Parameters (gfx942) / MFMA Instruction Specifications · [hardware_specs_mi308x.md L97](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi308x/hardware-specs/hardware_specs_mi308x.md#L97) |
| <a id="v-e294e26b16b3"></a>CDNA3 / gfx942 | 16×16×16 | Execution Cycles = 16 Execution Cycles | CDNA3 Architecture Key Parameters (gfx942) / MFMA Instruction Specifications · [hardware_specs_mi308x.md L98](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi308x/hardware-specs/hardware_specs_mi308x.md#L98) |
| <a id="v-dc854862543e"></a>CDNA3 / gfx942 | 32×32×8 | Execution Cycles = 32 Execution Cycles | CDNA3 Architecture Key Parameters (gfx942) / MFMA Instruction Specifications · [hardware_specs_mi308x.md L99](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi308x/hardware-specs/hardware_specs_mi308x.md#L99) |
| <a id="v-ea55faca8e1e"></a>CDNA3 / gfx942 | 16×16×32 | Execution Cycles = 16 Execution Cycles | CDNA3 Architecture Key Parameters (gfx942) / MFMA Instruction Specifications · [hardware_specs_mi308x.md L100](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi308x/hardware-specs/hardware_specs_mi308x.md#L100) |
| <a id="v-0836b29e12ff"></a>CDNA3 / gfx942 | 32×32×16 | Execution Cycles = 32 Execution Cycles | CDNA3 Architecture Key Parameters (gfx942) / MFMA Instruction Specifications · [hardware_specs_mi308x.md L101](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi308x/hardware-specs/hardware_specs_mi308x.md#L101) |
| <a id="v-3678b8b379a9"></a>MI308X | XCDs | MI308X = 4 | MI308X vs MI300X Quick Comparison · [hardware_specs_mi308x.md L140](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi308x/hardware-specs/hardware_specs_mi308x.md#L140) |
| <a id="v-7ec048450b6a"></a>MI308X | CUs | MI308X = 80 | MI308X vs MI300X Quick Comparison · [hardware_specs_mi308x.md L141](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi308x/hardware-specs/hardware_specs_mi308x.md#L141) |
| <a id="v-68107149e8a0"></a>MI308X | Compute Units | CDNA3 MI308X (gfx942) = 80 (20/XCD, 4 XCD) | Architecture Parameter Comparison Table · [hardware-comparison-cdna3-cdna4.md L7](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/common/hardware-specs/hardware-comparison-cdna3-cdna4.md#L7) |
| <a id="v-971dd7e66ef9"></a>MI308X | Wavefront Size | CDNA3 MI308X (gfx942) = 64 | Architecture Parameter Comparison Table · [hardware-comparison-cdna3-cdna4.md L8](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/common/hardware-specs/hardware-comparison-cdna3-cdna4.md#L8) |
| <a id="v-a2a4b7d63916"></a>MI308X | Async DMA | CDNA3 MI308X (gfx942) = No | Architecture Parameter Comparison Table · [hardware-comparison-cdna3-cdna4.md L21](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/common/hardware-specs/hardware-comparison-cdna3-cdna4.md#L21) |

</details>



**固定历史资料的原卡与字段**

适用范围：mi308x；arch=cdna3; sm_arch=None; cc=None

| 参数或技术问题 | 值与原单位 | 证据 |
| --- | --- | --- |
| <a id="v-ab44d578fa8a"></a>summary | AMD MI308X (gfx942 / CDNA3) Hardware Compute Specifications | [mi308x.json L14](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/amd/cdna3/mi308x.json#L14-L14) |
| <a id="v-25eeaa5b3d2d"></a>sm_count | 80 count | [mi308x.json L86](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/amd/cdna3/mi308x.json#L86-L86) |
| <a id="v-999ba7e9abf5"></a>cuda_cores | 5120 count | [mi308x.json L87](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/amd/cdna3/mi308x.json#L87-L87) |
| <a id="v-3db83b158cf2"></a>usage_notes | utilization = measured throughput / the peak that matches the kernel's dominant compute type. | [mi308x.json L91](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/amd/cdna3/mi308x.json#L91-L91) |
| <a id="v-1870157709e7"></a>usage_notes | Values are architecture-analysis: verify against cudaDeviceProp or the vendor tool on the deployed GPU before hard-coding launch geometry. | [mi308x.json L92](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/amd/cdna3/mi308x.json#L92-L92) |



<a id="identity"></a>

### 芯片与实例身份



**原卡历史资料怎样区分指令、峰值和用途**

| 板型或原架构 | 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- | --- |
| <a id="v-ae8e537e893e"></a>MI308X | LLVM Target | CDNA3 MI308X (gfx942) = gfx942 | Architecture Parameter Comparison Table · [hardware-comparison-cdna3-cdna4.md L18](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/common/hardware-specs/hardware-comparison-cdna3-cdna4.md#L18) |



**历史记录的架构与指令适用范围**

| 具名对象 | 原声明的供应商、架构或产品 | 适用键与约束 | 来源 |
| --- | --- | --- | --- |
| <a id="v-927af87d6720"></a>`mi308x` | amd / cdna3 / mi308x | 原记录未给 compute_capability, sm_arch | [mi308x.json L7](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/amd/cdna3/mi308x.json#L7-L7) |



<a id="memory"></a>

### 显存与带宽



**原卡历史资料怎样区分指令、峰值和用途**

| 板型或原架构 | 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- | --- |
| <a id="v-02c85e3c041c"></a>MI308X | Memory Bandwidth | Value = 5.3 TB/s | AMD Instinct MI308X (gfx942 / CDNA3) / Memory Specifications · [hardware_specs_mi300x.md L65](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi300x/hardware-specs/hardware_specs_mi300x.md#L65) |
| <a id="v-9e2644ca6afd"></a>MI308X | VRAM | Value = 128 GB HBM3 | AMD Instinct MI308X (gfx942 / CDNA3) / Memory Specifications · [hardware_specs_mi308x.md L36](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi308x/hardware-specs/hardware_specs_mi308x.md#L36) |
| <a id="v-57f0fa22f20a"></a>MI308X | Memory Bandwidth | Value = 5.3 TB/s | AMD Instinct MI308X (gfx942 / CDNA3) / Memory Specifications · [hardware_specs_mi308x.md L37](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi308x/hardware-specs/hardware_specs_mi308x.md#L37) |
| <a id="v-d993e5c33b54"></a>CDNA3 / gfx942 | HBM3 (Global Memory) | Size = 128 GB | CDNA3 Architecture Key Parameters (gfx942) / Memory Hierarchy；Slowest, masked by pipelining · [hardware_specs_mi308x.md L80](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi308x/hardware-specs/hardware_specs_mi308x.md#L80) |
| <a id="v-f0b06c99c67f"></a>MI308X | HBM Bandwidth | MI308X = 5.3 TB/s | MI308X vs MI300X Quick Comparison · [hardware_specs_mi308x.md L143](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi308x/hardware-specs/hardware_specs_mi308x.md#L143) |
| <a id="v-c5d0a195820a"></a>MI308X | VRAM | MI308X = 128 GB | MI308X vs MI300X Quick Comparison · [hardware_specs_mi308x.md L144](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi308x/hardware-specs/hardware_specs_mi308x.md#L144) |
| <a id="v-2a31409bf891"></a>MI308X | VRAM | CDNA3 MI308X (gfx942) = 128 GB HBM3 | Architecture Parameter Comparison Table · [hardware-comparison-cdna3-cdna4.md L9](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/common/hardware-specs/hardware-comparison-cdna3-cdna4.md#L9) |



**固定历史资料的原卡与字段**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="v-1f494252732b"></a>capacity_gb | 128 GB | mi308x；arch=cdna3; sm_arch=None; cc=None | [mi308x.json L82](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/amd/cdna3/mi308x.json#L82-L82) |



<a id="numeric-behavior"></a>

### 精度、数值转换与输入宽度



**原卡历史资料怎样区分指令、峰值和用途**

| 板型或原架构 | 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- | --- |
| <a id="v-3d7e7faa678c"></a>MI308X | FP8 Format | CDNA3 MI308X (gfx942) = FNUZ (non-standard) | Architecture Parameter Comparison Table · [hardware-comparison-cdna3-cdna4.md L20](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/common/hardware-specs/hardware-comparison-cdna3-cdna4.md#L20) |



<a id="on-chip-memory"></a>

### 片上存储



<details>
<summary>原卡历史资料怎样区分指令、峰值和用途（22 组）</summary>

| 板型或原架构 | 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- | --- |
| <a id="v-d5f21713758e"></a>MI308X | Total VGPRs per CU | Value = 512 × 4 SIMD = 2048 32-bit VGPRs | AMD Instinct MI308X (gfx942 / CDNA3) / Compute Units · [hardware_specs_mi308x.md L49](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi308x/hardware-specs/hardware_specs_mi308x.md#L49) |
| <a id="v-0671a9dffbca"></a>MI308X | Max VGPRs per Wave | Value = 512 | AMD Instinct MI308X (gfx942 / CDNA3) / Compute Units · [hardware_specs_mi308x.md L50](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi308x/hardware-specs/hardware_specs_mi308x.md#L50) |
| <a id="v-6cc030c872df"></a>MI308X | LDS per CU | Value = 64 KB | AMD Instinct MI308X (gfx942 / CDNA3) / Compute Units · [hardware_specs_mi308x.md L51](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi308x/hardware-specs/hardware_specs_mi308x.md#L51) |
| <a id="v-c0117623598c"></a>MI308X | L2 Cache | Value = 16 MB (4 MB per XCD) | AMD Instinct MI308X (gfx942 / CDNA3) / Compute Units · [hardware_specs_mi308x.md L52](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi308x/hardware-specs/hardware_specs_mi308x.md#L52) |
| <a id="v-52f2f5d32994"></a>MI308X | L3 Cache (Infinity Cache) | Value = 128 MB | AMD Instinct MI308X (gfx942 / CDNA3) / Compute Units · [hardware_specs_mi308x.md L53](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi308x/hardware-specs/hardware_specs_mi308x.md#L53) |
| <a id="v-2e5dcfc3a3e9"></a>CDNA3 / gfx942 | VGPR | SIMD / Value = 512 (arch) | CDNA3 Architecture Key Parameters (gfx942) / Execution Units；Register spill threshold · [hardware_specs_mi308x.md L67](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi308x/hardware-specs/hardware_specs_mi308x.md#L67) |
| <a id="v-54bd828a8937"></a>CDNA3 / gfx942 | L2 Cache (TCC) | Size = 16 MB (total) | CDNA3 Architecture Key Parameters (gfx942) / Memory Hierarchy；4 MB per XCD · [hardware_specs_mi308x.md L78](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi308x/hardware-specs/hardware_specs_mi308x.md#L78) |
| <a id="v-e4ab09a11f52"></a>CDNA3 / gfx942 | L3 (Infinity Cache) | Size = 128 MB；Bandwidth/Latency = Medium Bandwidth/Latency | CDNA3 Architecture Key Parameters (gfx942) / Memory Hierarchy；Shared across XCDs · [hardware_specs_mi308x.md L79](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi308x/hardware-specs/hardware_specs_mi308x.md#L79) |
| <a id="v-9efab9b98f8f"></a>CDNA3 / gfx942 | LDS Size per CU | Value = 64 KB | CDNA3 Architecture Key Parameters (gfx942) / LDS Specifications · [hardware_specs_mi308x.md L86](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi308x/hardware-specs/hardware_specs_mi308x.md#L86) |
| <a id="v-c9ab43679a00"></a>CDNA3 / gfx942 | LDS Banks | Value = 32 | CDNA3 Architecture Key Parameters (gfx942) / LDS Specifications · [hardware_specs_mi308x.md L87](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi308x/hardware-specs/hardware_specs_mi308x.md#L87) |
| <a id="v-6ecb9bb45317"></a>CDNA3 / gfx942 | LDS Bank Width | Value = 4 bytes | CDNA3 Architecture Key Parameters (gfx942) / LDS Specifications · [hardware_specs_mi308x.md L88](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi308x/hardware-specs/hardware_specs_mi308x.md#L88) |
| <a id="v-828407b00dac"></a>CDNA3 / gfx942 | LDS Read Bandwidth | Value = 128 bytes/clock | CDNA3 Architecture Key Parameters (gfx942) / LDS Specifications · [hardware_specs_mi308x.md L89](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi308x/hardware-specs/hardware_specs_mi308x.md#L89) |
| <a id="v-3eecf9fedf4f"></a>CDNA3 / gfx942 | LDS Write Bandwidth | Value = 64 bytes/clock | CDNA3 Architecture Key Parameters (gfx942) / LDS Specifications · [hardware_specs_mi308x.md L90](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi308x/hardware-specs/hardware_specs_mi308x.md#L90) |
| <a id="v-0a6f329d1ada"></a>MI308X | LDS | CU / MI308X = 64 KB | MI308X vs MI300X Quick Comparison · [hardware_specs_mi308x.md L146](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi308x/hardware-specs/hardware_specs_mi308x.md#L146) |
| <a id="v-1d58ab5c9bfb"></a>MI308X | LDS/CU | CDNA3 MI308X (gfx942) = 64 KB | Architecture Parameter Comparison Table · [hardware-comparison-cdna3-cdna4.md L10](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/common/hardware-specs/hardware-comparison-cdna3-cdna4.md#L10) |
| <a id="v-20498d65585e"></a>MI308X | LDS Bank Count | CDNA3 MI308X (gfx942) = 32 | Architecture Parameter Comparison Table · [hardware-comparison-cdna3-cdna4.md L11](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/common/hardware-specs/hardware-comparison-cdna3-cdna4.md#L11) |
| <a id="v-500311f1d7a5"></a>MI308X | LDS Read Bandwidth | CDNA3 MI308X (gfx942) = 128 bytes/clock | Architecture Parameter Comparison Table · [hardware-comparison-cdna3-cdna4.md L12](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/common/hardware-specs/hardware-comparison-cdna3-cdna4.md#L12) |
| <a id="v-e4908bb4df80"></a>MI308X | L1 Vector Cache | CDNA3 MI308X (gfx942) = 32 KB | Architecture Parameter Comparison Table · [hardware-comparison-cdna3-cdna4.md L13](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/common/hardware-specs/hardware-comparison-cdna3-cdna4.md#L13) |
| <a id="v-9d5c04a8479b"></a>MI308X | L2 Cache | CDNA3 MI308X (gfx942) = 16 MB (4/XCD) | Architecture Parameter Comparison Table · [hardware-comparison-cdna3-cdna4.md L14](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/common/hardware-specs/hardware-comparison-cdna3-cdna4.md#L14) |
| <a id="v-5e1680905a1d"></a>MI308X | L3 Cache | CDNA3 MI308X (gfx942) = 128 MB | Architecture Parameter Comparison Table · [hardware-comparison-cdna3-cdna4.md L15](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/common/hardware-specs/hardware-comparison-cdna3-cdna4.md#L15) |
| <a id="v-aadafd8e2bf3"></a>MI308X | VGPR File | CDNA3 MI308X (gfx942) = 512 KB | Architecture Parameter Comparison Table · [hardware-comparison-cdna3-cdna4.md L16](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/common/hardware-specs/hardware-comparison-cdna3-cdna4.md#L16) |
| <a id="v-52f0c90e5a2d"></a>MI308X | SGPR File | CDNA3 MI308X (gfx942) = 12.5 KB | Architecture Parameter Comparison Table · [hardware-comparison-cdna3-cdna4.md L17](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/common/hardware-specs/hardware-comparison-cdna3-cdna4.md#L17) |

</details>



<a id="power-thermal"></a>

### 功耗、稳态和温度



**原卡历史资料怎样区分指令、峰值和用途**

| 板型或原架构 | 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- | --- |
| <a id="v-3a03809c5d38"></a>MI308X | TDP | Value = 500 W | AMD Instinct MI308X (gfx942 / CDNA3) / Memory Specifications · [hardware_specs_mi308x.md L38](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi308x/hardware-specs/hardware_specs_mi308x.md#L38) |



<a id="roofline"></a>

### 计算访存比与脊点


要从 MI308X 原表选择算力分母，应如何辨认迁移时读错的 Notes 和 Bandwidth 列？

<a id="reading-history-mi308"></a>

MI308X 旧文写的是仓内矩阵参考配置，BF16 206 TFLOPS、FP8 412，roofline 示例带宽 5.3 TB/s。迁移后的 sparse 字段抽到了 Notes 中的 80、2、型号片段 308 或带宽 5.3，另有两个 dense 被放入错误执行单元。 六 sparse 与两个错分 dense 在数据覆盖层全部撤出卡规格。原作者没有给这批数的厂商设备证明。


**原卡历史资料怎样区分指令、峰值和用途**

| 板型或原架构 | 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- | --- |
| <a id="v-ab8edd185593"></a>MI308X | FP16/BF16 | Peak TFLOPS = 206 TFLOPS；Bandwidth = 5.3 TB/s；Ridge Point (FLOPs/Byte) = 206 / 5.3 ≈ 38.9 | Roofline Analysis Aid / Roofline Ridge Points · [hardware_specs_mi308x.md L119](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi308x/hardware-specs/hardware_specs_mi308x.md#L119) |
| <a id="v-b490d523219a"></a>MI308X | FP8 | Peak TFLOPS = 412 TFLOPS；Bandwidth = 5.3 TB/s；Ridge Point (FLOPs/Byte) = 412 / 5.3 ≈ 77.7 | Roofline Analysis Aid / Roofline Ridge Points · [hardware_specs_mi308x.md L120](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi308x/hardware-specs/hardware_specs_mi308x.md#L120) |
| <a id="v-d1ef067c5b14"></a>MI308X | FP32 | Peak TFLOPS = 43.0 TFLOPS；Bandwidth = 5.3 TB/s；Ridge Point (FLOPs/Byte) = 43.0 / 5.3 ≈ 8.1 | Roofline Analysis Aid / Roofline Ridge Points · [hardware_specs_mi308x.md L121](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi308x/hardware-specs/hardware_specs_mi308x.md#L121) |
| <a id="v-e09445168e30"></a>MI308X | BF16 Ridge Point | MI308X = ~39 | MI308X vs MI300X Quick Comparison · [hardware_specs_mi308x.md L145](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi308x/hardware-specs/hardware_specs_mi308x.md#L145) |
| <a id="v-669cb3663fc7"></a>MI308X | BF16 Ridge Point | CDNA3 MI308X (gfx942) = ~39&lt;sup&gt;†&lt;/sup&gt; | Architecture Parameter Comparison Table · [hardware-comparison-cdna3-cdna4.md L22](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/common/hardware-specs/hardware-comparison-cdna3-cdna4.md#L22) |



<a id="roofline-model"></a>

### 软件使用的 roofline 分母



<details>
<summary>固定软件选型或实现条件（16 组）</summary>

适用范围：AMD Instinct MI308X (gfx942, CDNA3)（库或项目条件）；工具内置 roofline 假设；对应版本、精度和稀疏条件须核。

| 参数或技术问题 | 值与原单位 | 证据 |
| --- | --- | --- |
| <a id="v-7a875e15ddb8"></a>fp16 | 232.0 TFLOPS（原工具函数命名；整数原表另核 TOPS） | [compute_utilization.py L111](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/common/compute_utilization.py#L111) |
| <a id="v-7527ce3693a5"></a>bf16 | 232.0 TFLOPS（原工具函数命名；整数原表另核 TOPS） | [compute_utilization.py L112](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/common/compute_utilization.py#L112) |
| <a id="v-7672827abc92"></a>fp8 | 465.0 TFLOPS（原工具函数命名；整数原表另核 TOPS） | [compute_utilization.py L113](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/common/compute_utilization.py#L113) |
| <a id="v-8603407b640c"></a>int8 | 465.0 TFLOPS（原工具函数命名；整数原表另核 TOPS） | [compute_utilization.py L114](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/common/compute_utilization.py#L114) |
| <a id="v-b0bec7adedb6"></a>memory_bandwidth_tb_s | 5.3 TB/s | [compute_utilization.py L115](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/common/compute_utilization.py#L115) |
| <a id="v-57b34b433a74"></a>num_units | 80 CU | [compute_utilization.py L116](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/common/compute_utilization.py#L116) |
| <a id="v-f6e1b51cdcfa"></a>unit_type | CU | [compute_utilization.py L117](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/common/compute_utilization.py#L117) |
| <a id="v-95570524b05c"></a>description | AMD Instinct MI308X (gfx942, CDNA3) | [compute_utilization.py L118](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/common/compute_utilization.py#L118) |
| <a id="v-bef20f2e828f"></a>fp16 | 232.0 TFLOPS（原工具函数命名；整数原表另核 TOPS） | [compute_utilization.py L111](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/resources/tools/compute_utilization.py#L111) |
| <a id="v-7c756648bd2a"></a>bf16 | 232.0 TFLOPS（原工具函数命名；整数原表另核 TOPS） | [compute_utilization.py L112](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/resources/tools/compute_utilization.py#L112) |
| <a id="v-7de103154d65"></a>fp8 | 465.0 TFLOPS（原工具函数命名；整数原表另核 TOPS） | [compute_utilization.py L113](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/resources/tools/compute_utilization.py#L113) |
| <a id="v-6f8186524e22"></a>int8 | 465.0 TFLOPS（原工具函数命名；整数原表另核 TOPS） | [compute_utilization.py L114](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/resources/tools/compute_utilization.py#L114) |
| <a id="v-95ab3fc90818"></a>memory_bandwidth_tb_s | 5.3 TB/s | [compute_utilization.py L115](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/resources/tools/compute_utilization.py#L115) |
| <a id="v-021f7cb86ea2"></a>num_units | 80 CU | [compute_utilization.py L116](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/resources/tools/compute_utilization.py#L116) |
| <a id="v-d6a18510f67b"></a>unit_type | CU | [compute_utilization.py L117](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/resources/tools/compute_utilization.py#L117) |
| <a id="v-486f8abb1d7e"></a>description | AMD Instinct MI308X (gfx942, CDNA3) | [compute_utilization.py L118](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/resources/tools/compute_utilization.py#L118) |

</details>



<a id="tensor-core"></a>

### 矩阵计算与乘加



<details>
<summary>原卡历史资料怎样区分指令、峰值和用途（9 组）</summary>

| 板型或原架构 | 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- | --- |
| <a id="v-9a91964dfb25"></a>MI308X | FP16 | BF16 (Matrix) / Peak TFLOPS = 206 TFLOPS | AMD Instinct MI308X (gfx942 / CDNA3)；Repository reference peak; verify on deployed MI308X · [hardware_specs_mi300x.md L57](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi300x/hardware-specs/hardware_specs_mi300x.md#L57) |
| <a id="v-9fb9637fe338"></a>MI308X | FP8 | INT8 (Matrix) / Peak TFLOPS = 412 TFLOPS | AMD Instinct MI308X (gfx942 / CDNA3)；Based on CDNA3 architecture 2× BF16 ratio · [hardware_specs_mi300x.md L58](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi300x/hardware-specs/hardware_specs_mi300x.md#L58) |
| <a id="v-bd282da24bc1"></a>MI308X | TF32 (Matrix) | Peak TFLOPS = 172.0 TFLOPS | AMD Instinct MI308X (gfx942 / CDNA3)；Low-precision matmul training · [hardware_specs_mi308x.md L28](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi308x/hardware-specs/hardware_specs_mi308x.md#L28) |
| <a id="v-d65474798871"></a>MI308X | FP16 | BF16 (Matrix) / Peak TFLOPS = 206 TFLOPS | AMD Instinct MI308X (gfx942 / CDNA3)；Repository reference peak; verify on deployed MI308X · [hardware_specs_mi308x.md L29](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi308x/hardware-specs/hardware_specs_mi308x.md#L29) |
| <a id="v-d458b7347fba"></a>MI308X | FP8 | INT8 (Matrix) / Peak TFLOPS = 412 TFLOPS | AMD Instinct MI308X (gfx942 / CDNA3)；2× BF16 ratio per CDNA3 architecture · [hardware_specs_mi308x.md L30](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi308x/hardware-specs/hardware_specs_mi308x.md#L30) |
| <a id="v-dd628f523cff"></a>MI308X | MFMA Units | Value = 320 (4 per CU) | AMD Instinct MI308X (gfx942 / CDNA3) / Compute Units · [hardware_specs_mi308x.md L47](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi308x/hardware-specs/hardware_specs_mi308x.md#L47) |
| <a id="v-1285068117a4"></a>MI308X | BF16 Peak TFLOPS | MI308X = 206 | MI308X vs MI300X Quick Comparison · [hardware_specs_mi308x.md L142](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi308x/hardware-specs/hardware_specs_mi308x.md#L142) |
| <a id="v-d0bcfb3600a5"></a>MI308X | MFMA Max K | CDNA3 MI308X (gfx942) = 32 (BF16) | Architecture Parameter Comparison Table · [hardware-comparison-cdna3-cdna4.md L19](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/common/hardware-specs/hardware-comparison-cdna3-cdna4.md#L19) |
| <a id="v-ea2010bcc194"></a>MI308X | BF16 vs FP16 Performance | CDNA3 MI308X (gfx942) = BF16 is faster | Architecture Parameter Comparison Table · [hardware-comparison-cdna3-cdna4.md L23](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/common/hardware-specs/hardware-comparison-cdna3-cdna4.md#L23) |

</details>



**固定历史资料的原卡与字段**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="v-857d79cd0850"></a>tf32 dense | 172 TFLOPS | mi308x；arch=cdna3; sm_arch=None; cc=None; dtype=tf32; raw engine=tensor-core; provenance=architecture-analysis | [mi308x.json L43](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/amd/cdna3/mi308x.json#L43-L43) |
| <a id="v-1b419857e545"></a>bf16 dense | 206 TFLOPS | mi308x；arch=cdna3; sm_arch=None; cc=None; dtype=bf16; raw engine=tensor-core; provenance=architecture-analysis | [mi308x.json L50](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/amd/cdna3/mi308x.json#L50-L50) |
| <a id="v-b451647fece8"></a>fp8 dense | 412 TFLOPS | mi308x；arch=cdna3; sm_arch=None; cc=None; dtype=fp8; raw engine=tensor-core; provenance=architecture-analysis | [mi308x.json L58](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/amd/cdna3/mi308x.json#L58-L58) |
