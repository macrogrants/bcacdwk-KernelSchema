# MI300X 硬件与适用口径

gfx942 的 FP64 vector、matrix 峰值分别为 81.7、163.4 TFLOPS。同一工作量改用 matrix 指令后，roofline 的计算分母也随之改变。[FP64 Vector](#v-231e4dbb6fef) · [FP64 Matrix](#v-dd718fa7ea65) [Wiki 入口](../../README.md)

<a id="architecture-comparison"></a>

### 架构和指令形态

<details>
<summary>历史规格</summary>

**RDNA4 (gfx1250)** · Architecture Parameter Comparison Table

| 参数 | 值与原单位 | 出处 |
| --- | --- | --- |
| <a id="v-ac6af4f63d5b"></a>Compute Units | 原列 — | [hardware-comparison-cdna3-cdna4.md L7](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/common/hardware-specs/hardware-comparison-cdna3-cdna4.md?plain=1#L7) |
| <a id="v-40f891b35023"></a>Wavefront Size | 32 | [hardware-comparison-cdna3-cdna4.md L8](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/common/hardware-specs/hardware-comparison-cdna3-cdna4.md?plain=1#L8) |
| <a id="v-218cb4621dc9"></a>VRAM | 原列 — | [hardware-comparison-cdna3-cdna4.md L9](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/common/hardware-specs/hardware-comparison-cdna3-cdna4.md?plain=1#L9) |
| <a id="v-f12bdc2d9944"></a>LDS/CU | 128 KB | [hardware-comparison-cdna3-cdna4.md L10](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/common/hardware-specs/hardware-comparison-cdna3-cdna4.md?plain=1#L10) |
| <a id="v-550f816143be"></a>LDS Bank Count | 32 | [hardware-comparison-cdna3-cdna4.md L11](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/common/hardware-specs/hardware-comparison-cdna3-cdna4.md?plain=1#L11) |
| <a id="v-5f78a3b14d4a"></a>LDS Read Bandwidth | 原列 — | [hardware-comparison-cdna3-cdna4.md L12](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/common/hardware-specs/hardware-comparison-cdna3-cdna4.md?plain=1#L12) |
| <a id="v-fe2bb0b9a772"></a>L1 Vector Cache | 原列 — | [hardware-comparison-cdna3-cdna4.md L13](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/common/hardware-specs/hardware-comparison-cdna3-cdna4.md?plain=1#L13) |
| <a id="v-62a789bac2ea"></a>L2 Cache | 原列 — | [hardware-comparison-cdna3-cdna4.md L14](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/common/hardware-specs/hardware-comparison-cdna3-cdna4.md?plain=1#L14) |
| <a id="v-88fda3601c4b"></a>L3 Cache | 原列 — | [hardware-comparison-cdna3-cdna4.md L15](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/common/hardware-specs/hardware-comparison-cdna3-cdna4.md?plain=1#L15) |
| <a id="v-531c2f0815da"></a>VGPR File | 原列 — | [hardware-comparison-cdna3-cdna4.md L16](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/common/hardware-specs/hardware-comparison-cdna3-cdna4.md?plain=1#L16) |
| <a id="v-099b9c145da6"></a>SGPR File | 原列 — | [hardware-comparison-cdna3-cdna4.md L17](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/common/hardware-specs/hardware-comparison-cdna3-cdna4.md?plain=1#L17) |
| <a id="v-6a1a040e06e9"></a>LLVM Target | gfx1250 | [hardware-comparison-cdna3-cdna4.md L18](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/common/hardware-specs/hardware-comparison-cdna3-cdna4.md?plain=1#L18) |
| <a id="v-ad007e36da21"></a>MFMA Max K | 16 (FP16, WMMA) | [hardware-comparison-cdna3-cdna4.md L19](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/common/hardware-specs/hardware-comparison-cdna3-cdna4.md?plain=1#L19) |
| <a id="v-0dfb9c39187b"></a>FP8 Format | OCP (standard) | [hardware-comparison-cdna3-cdna4.md L20](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/common/hardware-specs/hardware-comparison-cdna3-cdna4.md?plain=1#L20) |
| <a id="v-9f8e08effc77"></a>Async DMA | TDM | [hardware-comparison-cdna3-cdna4.md L21](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/common/hardware-specs/hardware-comparison-cdna3-cdna4.md?plain=1#L21) |
| <a id="v-56faba158a42"></a>BF16 Ridge Point | 原列 N/A | [hardware-comparison-cdna3-cdna4.md L22](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/common/hardware-specs/hardware-comparison-cdna3-cdna4.md?plain=1#L22) |
| <a id="v-95723590b4da"></a>BF16 vs FP16 Performance | Same | [hardware-comparison-cdna3-cdna4.md L23](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/common/hardware-specs/hardware-comparison-cdna3-cdna4.md?plain=1#L23) |

</details>

<a id="compute"></a>

### 执行单元与算术精度

**历史规格**

**MI300X**

| 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- |
| <a id="v-231e4dbb6fef"></a>FP64 (Vector) | Peak TFLOPS = 81.7 TFLOPS；With Sparsity = 原列 — | AMD Instinct MI300X (gfx942 / CDNA3)；Scientific computing · [hardware_specs_mi300x.md L21](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi300x/hardware-specs/hardware_specs_mi300x.md?plain=1#L21) · [FP64 dense，cuda-core，mi300x, cdna3，mi300x.json L20](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/amd/cdna3/mi300x.json#L20-L20) |
| <a id="v-dd718fa7ea65"></a>FP64 (Matrix) | Peak TFLOPS = 163.4 TFLOPS；With Sparsity = 原列 — | AMD Instinct MI300X (gfx942 / CDNA3)；FP64 matrix multiply · [hardware_specs_mi300x.md L22](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi300x/hardware-specs/hardware_specs_mi300x.md?plain=1#L22) · [FP64 dense，tensor-core，mi300x, cdna3，mi300x.json L28](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/amd/cdna3/mi300x.json#L28-L28) |
| <a id="v-4821fc700ef4"></a>FP32 (Vector) | Peak TFLOPS = 163.4 TFLOPS；With Sparsity = 原列 — | AMD Instinct MI300X (gfx942 / CDNA3)；General-purpose computation · [hardware_specs_mi300x.md L23](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi300x/hardware-specs/hardware_specs_mi300x.md?plain=1#L23) · [FP32 dense，cuda-core，mi300x, cdna3，mi300x.json L36](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/amd/cdna3/mi300x.json#L36-L36) |

<a id="execution-limits"></a>

### 执行资源与启动上限

**固定实验或项目说明**

| 原操作、字段或问题 | 数值、原单位或判断 | 原卡、方法及输入 | 原件 |
| --- | --- | --- | --- |
| <a id="v-949769ccdbc3"></a>conflict-free theoretical peak | 128 bytes/cycle | gfx942 / CDNA3 · 架构教程的原声称；依 bank 冲突、地址、读写方向和 wave 情况解释；未展示相应独立测量。 · L31–71；保留 · 架构分析/待核测法，不能作指令延迟实测 | [SKILL.md L40](https://github.com/ROCm/FlyDSL/blob/5cb28f6c9056389d6d32d98541618f5fd515d836/.claude/skills/lds-optimization/SKILL.md?plain=1#L40) |

<details>
<summary>历史规格</summary>

| 板型或原架构 | 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- | --- |
| <a id="v-6b9674e84bf1"></a>MI300X | Compute Units | Value = 304 | AMD Instinct MI300X (gfx942 / CDNA3) / Compute Units · [hardware_specs_mi300x.md L41](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi300x/hardware-specs/hardware_specs_mi300x.md?plain=1#L41) |
| <a id="v-0c0bb5fc4bfb"></a>MI300X | Stream Processors | Value = 19,456 | AMD Instinct MI300X (gfx942 / CDNA3) / Compute Units · [hardware_specs_mi300x.md L42](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi300x/hardware-specs/hardware_specs_mi300x.md?plain=1#L42) |
| <a id="v-c0ee57a7e438"></a>MI300X | Peak Clock | Value = 2,100 MHz | AMD Instinct MI300X (gfx942 / CDNA3) / Compute Units · [hardware_specs_mi300x.md L44](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi300x/hardware-specs/hardware_specs_mi300x.md?plain=1#L44) |
| <a id="v-d777fe63a60b"></a>CDNA3 / gfx942 | Wavefront size | Value = 64 threads | CDNA3 Architecture Key Parameters (gfx942) / Execution Units；64 threads per wave · [hardware_specs_mi300x.md L77](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi300x/hardware-specs/hardware_specs_mi300x.md?plain=1#L77) · CDNA3 Architecture Key Parameters (gfx942) / Execution Units；64 threads per wave · [hardware_specs_mi308x.md L65](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi308x/hardware-specs/hardware_specs_mi308x.md?plain=1#L65) |
| <a id="v-ab7fe1f8f271"></a>CDNA3 / gfx942 | SIMD count | CU / Value = 4 | CDNA3 Architecture Key Parameters (gfx942) / Execution Units；4 SIMD units · [hardware_specs_mi300x.md L78](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi300x/hardware-specs/hardware_specs_mi300x.md?plain=1#L78) · CDNA3 Architecture Key Parameters (gfx942) / Execution Units；4 SIMD units per CU · [hardware_specs_mi308x.md L66](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi308x/hardware-specs/hardware_specs_mi308x.md?plain=1#L66) |
| <a id="v-d010dd3f8a7c"></a>CDNA3 / gfx942 | Max waves | SIMD / Value = Depends on VGPR usage | CDNA3 Architecture Key Parameters (gfx942) / Execution Units；Occupancy upper limit · [hardware_specs_mi300x.md L81](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi300x/hardware-specs/hardware_specs_mi300x.md?plain=1#L81) · CDNA3 Architecture Key Parameters (gfx942) / Execution Units；Occupancy upper limit · [hardware_specs_mi308x.md L69](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi308x/hardware-specs/hardware_specs_mi308x.md?plain=1#L69) |
| <a id="v-e09861a70330"></a>CDNA3 / gfx942 | 16×16×4 | Input Type = FP32；Output Type = FP32；Execution Cycles per Instruction = 32 Execution Cycles per Instruction | CDNA3 Architecture Key Parameters (gfx942) / MFMA Instruction Specifications · [hardware_specs_mi300x.md L97](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi300x/hardware-specs/hardware_specs_mi300x.md?plain=1#L97) |
| <a id="v-d90b8d6dcfd0"></a>CDNA3 / gfx942 | 32×32×2 | Input Type = FP32；Output Type = FP32；Execution Cycles per Instruction = 64 Execution Cycles per Instruction | CDNA3 Architecture Key Parameters (gfx942) / MFMA Instruction Specifications · [hardware_specs_mi300x.md L98](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi300x/hardware-specs/hardware_specs_mi300x.md?plain=1#L98) |
| <a id="v-114e4ff2dcce"></a>CDNA3 / gfx942 | 16×16×16 | Input Type = FP16/BF16；Output Type = FP32；Execution Cycles per Instruction = 16 Execution Cycles per Instruction | CDNA3 Architecture Key Parameters (gfx942) / MFMA Instruction Specifications · [hardware_specs_mi300x.md L99](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi300x/hardware-specs/hardware_specs_mi300x.md?plain=1#L99) |
| <a id="v-2d36a5eaf0bf"></a>CDNA3 / gfx942 | 32×32×8 | Input Type = FP16/BF16；Output Type = FP32；Execution Cycles per Instruction = 32 Execution Cycles per Instruction | CDNA3 Architecture Key Parameters (gfx942) / MFMA Instruction Specifications · [hardware_specs_mi300x.md L100](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi300x/hardware-specs/hardware_specs_mi300x.md?plain=1#L100) |
| <a id="v-8b1212ed5f68"></a>CDNA3 / gfx942 | 16×16×32 | Input Type = FP8；Output Type = FP32；Execution Cycles per Instruction = 16 Execution Cycles per Instruction | CDNA3 Architecture Key Parameters (gfx942) / MFMA Instruction Specifications · [hardware_specs_mi300x.md L101](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi300x/hardware-specs/hardware_specs_mi300x.md?plain=1#L101) |
| <a id="v-2f07d7956f07"></a>CDNA3 / gfx942 | 32×32×16 | Input Type = FP8；Output Type = FP32；Execution Cycles per Instruction = 32 Execution Cycles per Instruction | CDNA3 Architecture Key Parameters (gfx942) / MFMA Instruction Specifications · [hardware_specs_mi300x.md L102](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi300x/hardware-specs/hardware_specs_mi300x.md?plain=1#L102) |
| <a id="v-6fd5d0685d68"></a>CDNA3 / gfx942 | 16×16×4 | Input Type = FP32；Output Type = FP32 | CDNA3 Architecture Key Parameters (gfx942) / MFMA Instruction Specifications · [hardware_specs_mi308x.md L96](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi308x/hardware-specs/hardware_specs_mi308x.md?plain=1#L96) |
| <a id="v-d9d11c9fcdf2"></a>CDNA3 / gfx942 | 32×32×2 | Input Type = FP32；Output Type = FP32 | CDNA3 Architecture Key Parameters (gfx942) / MFMA Instruction Specifications · [hardware_specs_mi308x.md L97](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi308x/hardware-specs/hardware_specs_mi308x.md?plain=1#L97) |
| <a id="v-96b70743d707"></a>CDNA3 / gfx942 | 16×16×16 | Input Type = FP16/BF16；Output Type = FP32 | CDNA3 Architecture Key Parameters (gfx942) / MFMA Instruction Specifications · [hardware_specs_mi308x.md L98](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi308x/hardware-specs/hardware_specs_mi308x.md?plain=1#L98) |
| <a id="v-31ae6692741d"></a>CDNA3 / gfx942 | 32×32×8 | Input Type = FP16/BF16；Output Type = FP32 | CDNA3 Architecture Key Parameters (gfx942) / MFMA Instruction Specifications · [hardware_specs_mi308x.md L99](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi308x/hardware-specs/hardware_specs_mi308x.md?plain=1#L99) |
| <a id="v-c76b05bb36f2"></a>CDNA3 / gfx942 | 16×16×32 | Input Type = FP8；Output Type = FP32 | CDNA3 Architecture Key Parameters (gfx942) / MFMA Instruction Specifications · [hardware_specs_mi308x.md L100](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi308x/hardware-specs/hardware_specs_mi308x.md?plain=1#L100) |
| <a id="v-cdce19ec3ebd"></a>CDNA3 / gfx942 | 32×32×16 | Input Type = FP8；Output Type = FP32 | CDNA3 Architecture Key Parameters (gfx942) / MFMA Instruction Specifications · [hardware_specs_mi308x.md L101](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi308x/hardware-specs/hardware_specs_mi308x.md?plain=1#L101) |
| <a id="v-9c17e8c8eb1b"></a>MI300X | XCDs | 8 | MI308X vs MI300X Quick Comparison · [hardware_specs_mi308x.md L140](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi308x/hardware-specs/hardware_specs_mi308x.md?plain=1#L140) |
| <a id="v-e8e63992ead4"></a>MI300X | CUs | 304 | MI308X vs MI300X Quick Comparison · [hardware_specs_mi308x.md L141](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi308x/hardware-specs/hardware_specs_mi308x.md?plain=1#L141) |
| <a id="v-394e8f0ae493"></a>MI300X | Compute Units | CDNA3 MI300X (gfx942) = 304 (38/XCD, 8 XCD) | Architecture Parameter Comparison Table · [hardware-comparison-cdna3-cdna4.md L7](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/common/hardware-specs/hardware-comparison-cdna3-cdna4.md?plain=1#L7) |
| <a id="v-94da4b2132ce"></a>MI300X | Wavefront Size | CDNA3 MI300X (gfx942) = 64 | Architecture Parameter Comparison Table · [hardware-comparison-cdna3-cdna4.md L8](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/common/hardware-specs/hardware-comparison-cdna3-cdna4.md?plain=1#L8) |
| <a id="v-f552a8c7c1e6"></a>MI300X | Async DMA | CDNA3 MI300X (gfx942) = No | Architecture Parameter Comparison Table · [hardware-comparison-cdna3-cdna4.md L21](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/common/hardware-specs/hardware-comparison-cdna3-cdna4.md?plain=1#L21) |

</details>

**历史字段**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="v-0553d580a9b7"></a>summary | AMD GPU Hardware Compute Power Specification Table | mi300x；arch=cdna3; sm_arch=None; cc=None | [mi300x.json L14](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/amd/cdna3/mi300x.json#L14-L14) |
| <a id="v-5125758798ec"></a>sm_count | 304 count | mi300x；arch=cdna3; sm_arch=None; cc=None | [mi300x.json L82](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/amd/cdna3/mi300x.json#L82-L82) |
| <a id="v-9cc3f0faa2e5"></a>cuda_cores | 19456 count | mi300x；arch=cdna3; sm_arch=None; cc=None | [mi300x.json L83](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/amd/cdna3/mi300x.json#L83-L83) |
| <a id="v-0e748da9306f"></a>usage_notes | utilization = measured throughput / the peak that matches the kernel's dominant compute type. | mi300x；arch=cdna3; sm_arch=None; cc=None | [mi300x.json L88](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/amd/cdna3/mi300x.json#L88-L88) |
| <a id="v-a9bab7026a52"></a>usage_notes | Values are architecture-analysis: verify against cudaDeviceProp or the vendor tool on the deployed GPU before hard-coding launch geometry. | mi300x；arch=cdna3; sm_arch=None; cc=None | [mi300x.json L89](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/amd/cdna3/mi300x.json#L89-L89) |
| <a id="v-c6157e2db1ce"></a>summary | Hardware Specification Comparison: CDNA3 vs CDNA4 vs RDNA4 Architecture Parameters | generic；arch=generic; sm_arch=None; cc=None | [generic.json L14](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/amd/generic/generic.json#L14-L14) |
| <a id="v-5e0284f1800f"></a>usage_notes | utilization = measured throughput / the peak that matches the kernel's dominant compute type. | generic；arch=generic; sm_arch=None; cc=None | [generic.json L33](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/amd/generic/generic.json#L33-L33) |
| <a id="v-250029881464"></a>usage_notes | Values are architecture-analysis: verify against cudaDeviceProp or the vendor tool on the deployed GPU before hard-coding launch geometry. | generic；arch=generic; sm_arch=None; cc=None | [generic.json L34](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/amd/generic/generic.json#L34-L34) |

<a id="identity"></a>

### 芯片与实例身份

**历史规格**

| 板型或原架构 | 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- | --- |
| <a id="v-e6ee34093158"></a>MI300X | LLVM Target | CDNA3 MI300X (gfx942) = gfx942 | Architecture Parameter Comparison Table · [hardware-comparison-cdna3-cdna4.md L18](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/common/hardware-specs/hardware-comparison-cdna3-cdna4.md?plain=1#L18) |

**历史记录的架构与指令适用范围**

| 具名对象 | 原声明的供应商、架构或产品 | 准入条件 | 来源 |
| --- | --- | --- | --- |
| <a id="v-c1d3c4443a72"></a>`mi300x` | amd / cdna3 / mi300x | 原记录未给 compute_capability, sm_arch | [mi300x.json L7](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/amd/cdna3/mi300x.json#L7-L7) |
| <a id="v-5f3f534008ac"></a>`generic` | amd / generic | 原记录未给 compute_capability, product, sm_arch | [generic.json L7](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/amd/generic/generic.json#L7-L7) |

<a id="lds-bank-groups"></a>

### LDS bank 分组

<details>
<summary>固定软件选型或实现条件</summary>

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="v-09a7616e6f28"></a>bank count | 32 or 64 banks | AMD LDS；原文家族（库或项目条件）；取决于具体架构 | [lds_bank_conflicts.rst L14](https://github.com/ROCm/composable_kernel/blob/2089713f94fe2d23aa2ea94b90f38d09f6fbbded/docs/conceptual/ck_tile/hardware/lds_bank_conflicts.rst#L14) |
| <a id="v-30479057dcad"></a>bank width | 4 B/bank | AMD LDS；原文家族（库或项目条件）；按引用的 AMD LDS 架构 | [lds_bank_conflicts.rst L14](https://github.com/ROCm/composable_kernel/blob/2089713f94fe2d23aa2ea94b90f38d09f6fbbded/docs/conceptual/ck_tile/hardware/lds_bank_conflicts.rst#L14) |
| <a id="v-33658f4fe4a8"></a>bank selector | floor(addr_bytes / 4) mod 32 bank id | AMD LDS；原文家族（库或项目条件）；原文限典型 32-bank GCN | [lds_bank_conflicts.rst L23](https://github.com/ROCm/composable_kernel/blob/2089713f94fe2d23aa2ea94b90f38d09f6fbbded/docs/conceptual/ck_tile/hardware/lds_bank_conflicts.rst#L23) |
| <a id="v-8dbf0ffac88d"></a>ds_write_b128 wave64 phases | 8 phases | AMD LDS；原文家族（库或项目条件）；64 lanes，8 lanes 每 phase | [lds_bank_conflicts.rst L30](https://github.com/ROCm/composable_kernel/blob/2089713f94fe2d23aa2ea94b90f38d09f6fbbded/docs/conceptual/ck_tile/hardware/lds_bank_conflicts.rst#L30) |
| <a id="v-bf3d7971e5c1"></a>ds_write_b128 conflict-free group | 8 consecutive lanes lanes/phase | AMD LDS；原文家族（库或项目条件）；同 phase 写不同 banks | [lds_bank_conflicts.rst L51](https://github.com/ROCm/composable_kernel/blob/2089713f94fe2d23aa2ea94b90f38d09f6fbbded/docs/conceptual/ck_tile/hardware/lds_bank_conflicts.rst#L51) |
| <a id="v-f4600bd23d32"></a>illustrated read map | 4-way bank conflict | AMD LDS；原文家族（库或项目条件）；只限原图读模式；无设备实测数 | [lds_bank_conflicts.rst L71](https://github.com/ROCm/composable_kernel/blob/2089713f94fe2d23aa2ea94b90f38d09f6fbbded/docs/conceptual/ck_tile/hardware/lds_bank_conflicts.rst#L71) |
| <a id="v-7c96928f7069"></a>effective bandwidth loss model | up to 75 % | AMD LDS；原文家族（库或项目条件）；4-way conflicts 的原文估算；排队/并发/广播影响另核 | [lds_bank_conflicts.rst L185](https://github.com/ROCm/composable_kernel/blob/2089713f94fe2d23aa2ea94b90f38d09f6fbbded/docs/conceptual/ck_tile/hardware/lds_bank_conflicts.rst#L185) |
| <a id="v-6162b4475e41"></a>padding overhead in examples | 12.5–25 % LDS | AMD LDS；原文家族（库或项目条件）；原示例额外空间；不是硬件容量 | [lds_bank_conflicts.rst L187](https://github.com/ROCm/composable_kernel/blob/2089713f94fe2d23aa2ea94b90f38d09f6fbbded/docs/conceptual/ck_tile/hardware/lds_bank_conflicts.rst#L187) |
| <a id="v-904e6fb123a6"></a>ds_read_b128 groups | 0:3+20:23 lane IDs | AMD LDS；原文 wave64（库或项目条件）；原例按 phase 分组，各组内避免同 bank 冲突；适用具体架构再核。 | [lds_bank_conflicts.rst L58](https://github.com/ROCm/composable_kernel/blob/2089713f94fe2d23aa2ea94b90f38d09f6fbbded/docs/conceptual/ck_tile/hardware/lds_bank_conflicts.rst#L58) |
| <a id="v-92a63cbc935d"></a>ds_read_b128 groups | 4:7+16:19 lane IDs | AMD LDS；原文 wave64（库或项目条件）；原例按 phase 分组，各组内避免同 bank 冲突；适用具体架构再核。 | [lds_bank_conflicts.rst L59](https://github.com/ROCm/composable_kernel/blob/2089713f94fe2d23aa2ea94b90f38d09f6fbbded/docs/conceptual/ck_tile/hardware/lds_bank_conflicts.rst#L59) |
| <a id="v-e878224f8f5a"></a>ds_read_b128 groups | 8:11+28:31 lane IDs | AMD LDS；原文 wave64（库或项目条件）；原例按 phase 分组，各组内避免同 bank 冲突；适用具体架构再核。 | [lds_bank_conflicts.rst L60](https://github.com/ROCm/composable_kernel/blob/2089713f94fe2d23aa2ea94b90f38d09f6fbbded/docs/conceptual/ck_tile/hardware/lds_bank_conflicts.rst#L60) |
| <a id="v-df074add75a8"></a>ds_read_b128 groups | 12:15+24:27 lane IDs | AMD LDS；原文 wave64（库或项目条件）；原例按 phase 分组，各组内避免同 bank 冲突；适用具体架构再核。 | [lds_bank_conflicts.rst L61](https://github.com/ROCm/composable_kernel/blob/2089713f94fe2d23aa2ea94b90f38d09f6fbbded/docs/conceptual/ck_tile/hardware/lds_bank_conflicts.rst#L61) |
| <a id="v-b65c61b80245"></a>ds_read_b128 groups | 32:35+52:55 lane IDs | AMD LDS；原文 wave64（库或项目条件）；原例按 phase 分组，各组内避免同 bank 冲突；适用具体架构再核。 | [lds_bank_conflicts.rst L62](https://github.com/ROCm/composable_kernel/blob/2089713f94fe2d23aa2ea94b90f38d09f6fbbded/docs/conceptual/ck_tile/hardware/lds_bank_conflicts.rst#L62) |
| <a id="v-19be700e9d38"></a>ds_read_b128 groups | 36:39+48:51 lane IDs | AMD LDS；原文 wave64（库或项目条件）；原例按 phase 分组，各组内避免同 bank 冲突；适用具体架构再核。 | [lds_bank_conflicts.rst L63](https://github.com/ROCm/composable_kernel/blob/2089713f94fe2d23aa2ea94b90f38d09f6fbbded/docs/conceptual/ck_tile/hardware/lds_bank_conflicts.rst#L63) |
| <a id="v-06ac8560dab4"></a>ds_read_b128 groups | 40:43+60:63 lane IDs | AMD LDS；原文 wave64（库或项目条件）；原例按 phase 分组，各组内避免同 bank 冲突；适用具体架构再核。 | [lds_bank_conflicts.rst L64](https://github.com/ROCm/composable_kernel/blob/2089713f94fe2d23aa2ea94b90f38d09f6fbbded/docs/conceptual/ck_tile/hardware/lds_bank_conflicts.rst#L64) |
| <a id="v-42a5612ce407"></a>ds_read_b128 groups | 44:47+56:59 lane IDs | AMD LDS；原文 wave64（库或项目条件）；原例按 phase 分组，各组内避免同 bank 冲突；适用具体架构再核。 | [lds_bank_conflicts.rst L65](https://github.com/ROCm/composable_kernel/blob/2089713f94fe2d23aa2ea94b90f38d09f6fbbded/docs/conceptual/ck_tile/hardware/lds_bank_conflicts.rst#L65) |
| <a id="v-e6cde31afbab"></a>扫描命中 | ~20-40 cycles | b_tile structure: k_unroll × [(packs0[num_acc_n], packs1[num_acc_n])] / 4.3 A0 Prefetch (Cross-Tile LDS Prefetch)（库或项目条件）；b_tile structure: k_unroll × [(packs0[num_acc_n], packs1[num_acc_n])] / 4.3 A0 Prefetch (Cross-Tile LDS Prefetch) | [SKILL.md L248](https://github.com/ROCm/FlyDSL/blob/5cb28f6c9056389d6d32d98541618f5fd515d836/.claude/skills/gemm-optimization/SKILL.md?plain=1#L248) |
| <a id="v-cbba47c5f214"></a>LDS, bank conflicts | Symptom=High `s_waitcnt lgkmcnt(0)` stall | FP4 (MXFP4): / 8.4 Bottleneck Identification from ATT Traces（库或项目条件）；FP4 (MXFP4): / 8.4 Bottleneck Identification from ATT Traces | [SKILL.md L467](https://github.com/ROCm/FlyDSL/blob/5cb28f6c9056389d6d32d98541618f5fd515d836/.claude/skills/gemm-optimization/SKILL.md?plain=1#L467) |
| <a id="v-e0d215407f6d"></a>LDS | CDNA3 (gfx942)=64 KB；CDNA4 (gfx950)=160 KB | before K loads, to maximise latency hiding distance / Register pressure check (architecture-aware)（库或项目条件）；before K loads, to maximise latency hiding distance / Register pressure check (architecture-aware) | [SKILL.md L289](https://github.com/ROCm/FlyDSL/blob/5cb28f6c9056389d6d32d98541618f5fd515d836/.claude/skills/kernel-trace-analysis/SKILL.md?plain=1#L289) |
| <a id="v-1ca78adea76a"></a>LDS | 64KB；160KB | CDNA3,CDNA4（库或项目条件）；CDNA3,CDNA4 | [SKILL.md L294](https://github.com/ROCm/FlyDSL/blob/5cb28f6c9056389d6d32d98541618f5fd515d836/.claude/skills/kernel-trace-analysis/SKILL.md?plain=1#L294) |
| <a id="v-857fdd6dc4e8"></a>LDS | 区分 LDS 指令本身的 bank 冲突与等待其完成的 lgkmcnt/屏障停顿。独立指令可填写读间距，依赖消费者仍需正确同步。 | reference-projects/FlyDSL（库或项目条件）；reference-projects/FlyDSL | [SKILL.md L8](https://github.com/ROCm/FlyDSL/blob/5cb28f6c9056389d6d32d98541618f5fd515d836/.claude/skills/lds-optimization/SKILL.md?plain=1#L8) |
| <a id="v-7504ed9a5bf2"></a>`ds_write` / `ds_read` with high latency | Threshold=&gt; 500 cycles per instance；Example=`L761: stall=960 ds_write2_b32` cycles, b | LDS Optimization / When To Use（库或项目条件）；LDS Optimization / When To Use | [SKILL.md L27](https://github.com/ROCm/FlyDSL/blob/5cb28f6c9056389d6d32d98541618f5fd515d836/.claude/skills/lds-optimization/SKILL.md?plain=1#L27) |
| <a id="v-1d3fff3df8a9"></a>LDS | Signal=Total LDS-related stall &gt; 15% of kernel stall | LDS Optimization / When To Use（库或项目条件）；LDS Optimization / When To Use | [SKILL.md L29](https://github.com/ROCm/FlyDSL/blob/5cb28f6c9056389d6d32d98541618f5fd515d836/.claude/skills/lds-optimization/SKILL.md?plain=1#L29) |
| <a id="v-9c7a358922c7"></a>Bank conflict | 不同 lane 在同一服务组访问同 bank 的不同地址会串行。检查具体读写宽度、bank 映射和 LDS 指令的 lane 分组，并区分广播。 | LDS Architecture on CDNA3 (gfx942) / Hardware Facts（库或项目条件）；LDS Architecture on CDNA3 (gfx942) / Hardware Facts | [SKILL.md L38](https://github.com/ROCm/FlyDSL/blob/5cb28f6c9056389d6d32d98541618f5fd515d836/.claude/skills/lds-optimization/SKILL.md?plain=1#L38) |
| <a id="v-f106c6fb279d"></a>LDS | 行填充改变 stride 并占用额外 LDS；XOR swizzle 改变 bank 映射，要让读写双方采用同一地址置换。 | LDS Architecture on CDNA4 (gfx950) / LDS Instruction Model（库或项目条件）；LDS Architecture on CDNA4 (gfx950) / LDS Instruction Model | [SKILL.md L102](https://github.com/ROCm/FlyDSL/blob/5cb28f6c9056389d6d32d98541618f5fd515d836/.claude/skills/lds-optimization/SKILL.md?plain=1#L102) |
| <a id="v-0fa3e29aabb1"></a>LDS | CK 示例以协作加载重用 tile；以元素宽度、tile 数与缓冲级数核 LDS 占用，并与寄存器压力和流水重叠一起判断。 | gfx950 (64 banks): / Swizzle vs Padding Trade-offs（库或项目条件）；gfx950 (64 banks): / Swizzle vs Padding Trade-offs | [SKILL.md L351](https://github.com/ROCm/FlyDSL/blob/5cb28f6c9056389d6d32d98541618f5fd515d836/.claude/skills/lds-optimization/SKILL.md?plain=1#L351) |
| <a id="v-73209b6711b0"></a>LDS | ~20-40 cycle | Optimization Method 3: Increase Write-Read Distance / The Problem（库或项目条件）；Optimization Method 3: Increase Write-Read Distance / The Problem | [SKILL.md L359](https://github.com/ROCm/FlyDSL/blob/5cb28f6c9056389d6d32d98541618f5fd515d836/.claude/skills/lds-optimization/SKILL.md?plain=1#L359) |
| <a id="v-cb8ccecf6ce6"></a>MFMA, LDS | ~64 cycles | Optimization Method 3: Increase Write-Read Distance / The Solution（库或项目条件）；Optimization Method 3: Increase Write-Read Distance / The Solution | [SKILL.md L374](https://github.com/ROCm/FlyDSL/blob/5cb28f6c9056389d6d32d98541618f5fd515d836/.claude/skills/lds-optimization/SKILL.md?plain=1#L374) |
| <a id="v-e69f3b7818ab"></a>LDS | Arch=`gfx1250`；Chips=MI450；Wave size=32；Notes=FP8/FP4 GEMM, MoE, async/TDM copy helpers, 320KB LDS. NOTE: `i | RDNA（库或项目条件）；RDNA | [CLAUDE.md L172](https://github.com/ROCm/FlyDSL/blob/5cb28f6c9056389d6d32d98541618f5fd515d836/CLAUDE.md?plain=1#L172) |
| <a id="v-a5451cf8a1df"></a>`gfx1201` (Radeon AI PRO R9700) | Architecture=`gfx1201` (Radeon AI PRO R9700)；LDS per CU=64 KB | Load/store through SmemPtr / 6.3 LDS Capacity（库或项目条件）；Load/store through SmemPtr / 6.3 LDS Capacity | [kernel_authoring_guide.md L416](https://github.com/ROCm/FlyDSL/blob/5cb28f6c9056389d6d32d98541618f5fd515d836/docs/kernel_authoring_guide.md?plain=1#L416) |
| <a id="v-1c274feeb135"></a>`gfx1250` (MI450) | Architecture=`gfx1250` (MI450)；LDS per CU=320 KB | Load/store through SmemPtr / 6.3 LDS Capacity（库或项目条件）；Load/store through SmemPtr / 6.3 LDS Capacity | [kernel_authoring_guide.md L417](https://github.com/ROCm/FlyDSL/blob/5cb28f6c9056389d6d32d98541618f5fd515d836/docs/kernel_authoring_guide.md?plain=1#L417) |
| <a id="v-a19b80b4735a"></a>LDS | 64KB | CDNA,MI300（库或项目条件）；CDNA,MI300 | [smem_allocator.py L241](https://github.com/ROCm/FlyDSL/blob/5cb28f6c9056389d6d32d98541618f5fd515d836/python/flydsl/utils/smem_allocator.py#L241) |
| <a id="v-b9eb4e70ab9a"></a>LDS | 160KB | CDNA,CDNA4,MI350（库或项目条件）；CDNA,CDNA4,MI350 | [smem_allocator.py L243](https://github.com/ROCm/FlyDSL/blob/5cb28f6c9056389d6d32d98541618f5fd515d836/python/flydsl/utils/smem_allocator.py#L243) |
| <a id="v-be192495ab4a"></a>LDS, shared memory | 64 KB | MI300（库或项目条件）；MI300 | [gemm_optimization.rst L125](https://github.com/ROCm/composable_kernel/blob/2089713f94fe2d23aa2ea94b90f38d09f6fbbded/docs/conceptual/ck_tile/hardware/gemm_optimization.rst#L125) |
| <a id="v-af137be8df0d"></a>LDS, global memory | 32 KB | 作者 AMD 示例（板型未给）（库或项目条件）；reference-projects/composable_kernel | [gemm_optimization.rst L187](https://github.com/ROCm/composable_kernel/blob/2089713f94fe2d23aa2ea94b90f38d09f6fbbded/docs/conceptual/ck_tile/hardware/gemm_optimization.rst#L187) |
| <a id="v-794f5c5af74a"></a>LDS | 64KB | 作者 AMD 示例（板型未给）（库或项目条件）；reference-projects/composable_kernel | [gpu_basics.rst L28](https://github.com/ROCm/composable_kernel/blob/2089713f94fe2d23aa2ea94b90f38d09f6fbbded/docs/conceptual/ck_tile/hardware/gpu_basics.rst#L28) |
| <a id="v-18a6f1de1315"></a>扫描命中 | 64KB | 作者 AMD 示例（板型未给）（库或项目条件）；reference-projects/composable_kernel | [index.rst L68](https://github.com/ROCm/composable_kernel/blob/2089713f94fe2d23aa2ea94b90f38d09f6fbbded/docs/conceptual/ck_tile/hardware/index.rst#L68) |

</details>

<a id="memory"></a>

### 显存与带宽

**历史规格**

| 板型或原架构 | 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- | --- |
| <a id="v-e3d6c0d13df7"></a>MI300X | VRAM | Value = 192 GB HBM3 | AMD Instinct MI300X (gfx942 / CDNA3) / Memory Specifications · [hardware_specs_mi300x.md L33](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi300x/hardware-specs/hardware_specs_mi300x.md?plain=1#L33) |
| <a id="v-f325cdae1575"></a>MI300X | Memory Bandwidth | Value = 5.3 TB/s | AMD Instinct MI300X (gfx942 / CDNA3) / Memory Specifications · [hardware_specs_mi300x.md L34](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi300x/hardware-specs/hardware_specs_mi300x.md?plain=1#L34) |
| <a id="v-0df83a4aecef"></a>CDNA3 / gfx942 | HBM3 (Global Memory) | Size = 192 GB；Bandwidth/Latency = 5.3 TB/s | CDNA3 Architecture Key Parameters (gfx942) / Memory Hierarchy；Slowest, masked by pipelining · [hardware_specs_mi300x.md L91](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi300x/hardware-specs/hardware_specs_mi300x.md?plain=1#L91) |
| <a id="v-f3b9913bb934"></a>CDNA3 / gfx942 | HBM3 (Global Memory) | Bandwidth/Latency = 5.3 TB/s | CDNA3 Architecture Key Parameters (gfx942) / Memory Hierarchy · [hardware_specs_mi308x.md L80](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi308x/hardware-specs/hardware_specs_mi308x.md?plain=1#L80) |
| <a id="v-cfc74f50d920"></a>MI300X | HBM Bandwidth | 5.3 TB/s | MI308X vs MI300X Quick Comparison · [hardware_specs_mi308x.md L143](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi308x/hardware-specs/hardware_specs_mi308x.md?plain=1#L143) |
| <a id="v-a52e773d5fe2"></a>MI300X | VRAM | 192 GB | MI308X vs MI300X Quick Comparison · [hardware_specs_mi308x.md L144](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi308x/hardware-specs/hardware_specs_mi308x.md?plain=1#L144) |
| <a id="v-ff0c2662ad62"></a>MI300X | VRAM | CDNA3 MI300X (gfx942) = 192 GB HBM3 | Architecture Parameter Comparison Table · [hardware-comparison-cdna3-cdna4.md L9](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/common/hardware-specs/hardware-comparison-cdna3-cdna4.md?plain=1#L9) |

**历史字段**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="v-beede6b3277e"></a>capacity_gb | 192 GB | mi300x；arch=cdna3; sm_arch=None; cc=None | [mi300x.json L78](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/amd/cdna3/mi300x.json#L78-L78) |

<a id="numeric-behavior"></a>

### 精度、数值转换与输入宽度

**固定实验或项目说明**

| 原操作、字段或问题 | 数值、原单位或判断 | 原卡、方法及输入 | 原件 |
| --- | --- | --- | --- |
| <a id="v-62a432932bbb"></a>combined arch_vgpr + accum_vgpr occupancy budget | 512 entries | gfx942 / CDNA3 · 架构教程的原声称；依 bank 冲突、地址、读写方向和 wave 情况解释；未展示相应独立测量。 · L31–71；保留 · 架构分析/待核测法，不能作指令延迟实测 | [SKILL.md L42](https://github.com/ROCm/FlyDSL/blob/5cb28f6c9056389d6d32d98541618f5fd515d836/.claude/skills/lds-optimization/SKILL.md?plain=1#L42) |

**历史规格**

| 板型或原架构 | 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- | --- |
| <a id="v-b0184e269645"></a>MI300X | FP8 Format | CDNA3 MI300X (gfx942) = FNUZ (non-standard) | Architecture Parameter Comparison Table · [hardware-comparison-cdna3-cdna4.md L20](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/common/hardware-specs/hardware-comparison-cdna3-cdna4.md?plain=1#L20) |

<a id="on-chip-memory"></a>

### 片上存储

**固定实验或项目说明**

原卡、方法及输入：gfx942 / CDNA3 · 架构教程的原声称；依 bank 冲突、地址、读写方向和 wave 情况解释；未展示相应独立测量。 · L31–71；保留 · 架构分析/待核测法，不能作指令延迟实测。

| 原操作、字段或问题 | 数值、原单位或判断 | 原件 |
| --- | --- | --- |
| <a id="v-883326d0e1f2"></a>LDS capacity | 64 KB/CU | [SKILL.md L35](https://github.com/ROCm/FlyDSL/blob/5cb28f6c9056389d6d32d98541618f5fd515d836/.claude/skills/lds-optimization/SKILL.md?plain=1#L35) |
| <a id="v-b57116161cf5"></a>banks | 32 banks | [SKILL.md L36](https://github.com/ROCm/FlyDSL/blob/5cb28f6c9056389d6d32d98541618f5fd515d836/.claude/skills/lds-optimization/SKILL.md?plain=1#L36) |
| <a id="v-9c92484f6dc5"></a>bank width | 4 B | [SKILL.md L36](https://github.com/ROCm/FlyDSL/blob/5cb28f6c9056389d6d32d98541618f5fd515d836/.claude/skills/lds-optimization/SKILL.md?plain=1#L36) |
| <a id="v-ec9ad08fd9fb"></a>bank index | (addr / 4) % 32 index | [SKILL.md L37](https://github.com/ROCm/FlyDSL/blob/5cb28f6c9056389d6d32d98541618f5fd515d836/.claude/skills/lds-optimization/SKILL.md?plain=1#L37) |
| <a id="v-f0401fd75f6c"></a>async LDS latency range | ~20–40 cycles | [SKILL.md L41](https://github.com/ROCm/FlyDSL/blob/5cb28f6c9056389d6d32d98541618f5fd515d836/.claude/skills/lds-optimization/SKILL.md?plain=1#L41) |
| <a id="v-d5434ae10f41"></a>LDS allocation granularity | 256 B | [SKILL.md L69](https://github.com/ROCm/FlyDSL/blob/5cb28f6c9056389d6d32d98541618f5fd515d836/.claude/skills/lds-optimization/SKILL.md?plain=1#L69) |
| <a id="v-752590805f52"></a>max LDS/workgroup | 64 KB | [SKILL.md L70](https://github.com/ROCm/FlyDSL/blob/5cb28f6c9056389d6d32d98541618f5fd515d836/.claude/skills/lds-optimization/SKILL.md?plain=1#L70) |

<details>
<summary>历史规格</summary>

| 板型或原架构 | 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- | --- |
| <a id="v-a8b4474a9d23"></a>MI300X | Total VGPRs per CU | Value = 512 × 4 SIMD = 2048 32-bit VGPRs | AMD Instinct MI300X (gfx942 / CDNA3) / Compute Units · [hardware_specs_mi300x.md L45](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi300x/hardware-specs/hardware_specs_mi300x.md?plain=1#L45) |
| <a id="v-559473df38d7"></a>MI300X | Max VGPRs per Wave | Value = 512 | AMD Instinct MI300X (gfx942 / CDNA3) / Compute Units · [hardware_specs_mi300x.md L46](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi300x/hardware-specs/hardware_specs_mi300x.md?plain=1#L46) |
| <a id="v-4b8bb18c4399"></a>MI300X | LDS per CU | Value = 64 KB | AMD Instinct MI300X (gfx942 / CDNA3) / Compute Units · [hardware_specs_mi300x.md L47](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi300x/hardware-specs/hardware_specs_mi300x.md?plain=1#L47) |
| <a id="v-908473ce3dd3"></a>CDNA3 / gfx942 | VGPR | SIMD / Value = 512 (arch), actual depends on occupancy | CDNA3 Architecture Key Parameters (gfx942) / Execution Units；Register spill threshold · [hardware_specs_mi300x.md L79](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi300x/hardware-specs/hardware_specs_mi300x.md?plain=1#L79) |
| <a id="v-cdaac152661d"></a>CDNA3 / gfx942 | SGPR | wave / Value = 108 (max usable) | CDNA3 Architecture Key Parameters (gfx942) / Execution Units；Scalar registers · [hardware_specs_mi300x.md L80](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi300x/hardware-specs/hardware_specs_mi300x.md?plain=1#L80) · CDNA3 Architecture Key Parameters (gfx942) / Execution Units；Scalar registers · [hardware_specs_mi308x.md L68](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi308x/hardware-specs/hardware_specs_mi308x.md?plain=1#L68) |
| <a id="v-c10007e6520e"></a>CDNA3 / gfx942 | VGPR (Registers) | Size = 512 × 32-bit / wave；Bandwidth/Latency = Fastest Bandwidth/Latency | CDNA3 Architecture Key Parameters (gfx942) / Memory Hierarchy；Optimal when no spills · [hardware_specs_mi300x.md L87](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi300x/hardware-specs/hardware_specs_mi300x.md?plain=1#L87) · CDNA3 Architecture Key Parameters (gfx942) / Memory Hierarchy；Optimal when no spills · [hardware_specs_mi308x.md L75](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi308x/hardware-specs/hardware_specs_mi308x.md?plain=1#L75) |
| <a id="v-732eb8c08a92"></a>CDNA3 / gfx942 | LDS (Shared Memory) | Size = 64 KB / CU；Bandwidth/Latency = ~High throughput Bandwidth/Latency | CDNA3 Architecture Key Parameters (gfx942) / Memory Hierarchy；Bank conflicts reduce speed · [hardware_specs_mi300x.md L88](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi300x/hardware-specs/hardware_specs_mi300x.md?plain=1#L88) · CDNA3 Architecture Key Parameters (gfx942) / Memory Hierarchy；Bank conflicts reduce speed · [hardware_specs_mi308x.md L76](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi308x/hardware-specs/hardware_specs_mi308x.md?plain=1#L76) |
| <a id="v-58df7ad594c6"></a>CDNA3 / gfx942 | L1 Cache (TCP) | Size = 32 KB / CU；Bandwidth/Latency = Medium Bandwidth/Latency | CDNA3 Architecture Key Parameters (gfx942) / Memory Hierarchy；Vector cache · [hardware_specs_mi300x.md L89](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi300x/hardware-specs/hardware_specs_mi300x.md?plain=1#L89) · CDNA3 Architecture Key Parameters (gfx942) / Memory Hierarchy；Vector cache · [hardware_specs_mi308x.md L77](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi308x/hardware-specs/hardware_specs_mi308x.md?plain=1#L77) |
| <a id="v-2afda1773a60"></a>CDNA3 / gfx942 | L2 Cache (TCC) | Size = 256 MB (total)；Bandwidth/Latency = Medium Bandwidth/Latency | CDNA3 Architecture Key Parameters (gfx942) / Memory Hierarchy；Shared cache · [hardware_specs_mi300x.md L90](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi300x/hardware-specs/hardware_specs_mi300x.md?plain=1#L90) |
| <a id="v-4ba256532811"></a>CDNA3 / gfx942 | L2 Cache (TCC) | Bandwidth/Latency = Medium Bandwidth/Latency | CDNA3 Architecture Key Parameters (gfx942) / Memory Hierarchy · [hardware_specs_mi308x.md L78](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi308x/hardware-specs/hardware_specs_mi308x.md?plain=1#L78) |
| <a id="v-01074f80b27b"></a>MI300X | LDS | CU / MI300X = 64 KB | MI308X vs MI300X Quick Comparison · [hardware_specs_mi308x.md L146](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi308x/hardware-specs/hardware_specs_mi308x.md?plain=1#L146) |
| <a id="v-91774e84bbd9"></a>MI300X | LDS/CU | CDNA3 MI300X (gfx942) = 64 KB | Architecture Parameter Comparison Table · [hardware-comparison-cdna3-cdna4.md L10](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/common/hardware-specs/hardware-comparison-cdna3-cdna4.md?plain=1#L10) |
| <a id="v-3290d150f56c"></a>MI300X | LDS Bank Count | CDNA3 MI300X (gfx942) = 32 | Architecture Parameter Comparison Table · [hardware-comparison-cdna3-cdna4.md L11](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/common/hardware-specs/hardware-comparison-cdna3-cdna4.md?plain=1#L11) |
| <a id="v-d80a7e592b2b"></a>MI300X | LDS Read Bandwidth | CDNA3 MI300X (gfx942) = 128 bytes/clock | Architecture Parameter Comparison Table · [hardware-comparison-cdna3-cdna4.md L12](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/common/hardware-specs/hardware-comparison-cdna3-cdna4.md?plain=1#L12) |
| <a id="v-980d31805251"></a>MI300X | L1 Vector Cache | CDNA3 MI300X (gfx942) = 32 KB | Architecture Parameter Comparison Table · [hardware-comparison-cdna3-cdna4.md L13](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/common/hardware-specs/hardware-comparison-cdna3-cdna4.md?plain=1#L13) |
| <a id="v-53a8d3351fa2"></a>MI300X | L2 Cache | CDNA3 MI300X (gfx942) = 32 MB (4/XCD) | Architecture Parameter Comparison Table · [hardware-comparison-cdna3-cdna4.md L14](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/common/hardware-specs/hardware-comparison-cdna3-cdna4.md?plain=1#L14) |
| <a id="v-6cc71b82032c"></a>MI300X | L3 Cache | CDNA3 MI300X (gfx942) = 256 MB | Architecture Parameter Comparison Table · [hardware-comparison-cdna3-cdna4.md L15](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/common/hardware-specs/hardware-comparison-cdna3-cdna4.md?plain=1#L15) |
| <a id="v-a4e9b4a7df33"></a>MI300X | VGPR File | CDNA3 MI300X (gfx942) = 512 KB | Architecture Parameter Comparison Table · [hardware-comparison-cdna3-cdna4.md L16](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/common/hardware-specs/hardware-comparison-cdna3-cdna4.md?plain=1#L16) |
| <a id="v-c9896cb5b828"></a>MI300X | SGPR File | CDNA3 MI300X (gfx942) = 12.5 KB | Architecture Parameter Comparison Table · [hardware-comparison-cdna3-cdna4.md L17](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/common/hardware-specs/hardware-comparison-cdna3-cdna4.md?plain=1#L17) |

</details>

<a id="power-thermal"></a>

### 功耗、稳态和温度

**历史规格**

| 板型或原架构 | 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- | --- |
| <a id="v-09444880837c"></a>MI300X | TDP | Value = 750 W | AMD Instinct MI300X (gfx942 / CDNA3) / Memory Specifications · [hardware_specs_mi300x.md L35](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi300x/hardware-specs/hardware_specs_mi300x.md?plain=1#L35) |

<a id="roofline"></a>

### 计算访存比与脊点

FP16 稠密峰值除以哪一列带宽，原表的脊点才能以 FLOP/byte 计？

<a id="reading-history-ridge"></a>

原比较表的约 247、39 是 MI300X、MI308X 各自 BF16 脊点，单位 FLOP/byte。迁移出的同卡 BF16 dense 247、sparse 39 TFLOPS 两行作废。 同一行 MI355X 自身另给 dense/sparse 脊点。不同执行和存储路径的值各归原列。

**历史规格**

**MI300X**

| 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- |
| <a id="v-95e565ff521c"></a>BF16 Ridge Point | ~247 | MI308X vs MI300X Quick Comparison · [hardware_specs_mi308x.md L145](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi308x/hardware-specs/hardware_specs_mi308x.md?plain=1#L145) |
| <a id="v-8be07b9d8f5d"></a>BF16 Ridge Point | CDNA3 MI300X (gfx942) = ~247 FLOP/byte | Architecture Parameter Comparison Table · [hardware-comparison-cdna3-cdna4.md L22](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/common/hardware-specs/hardware-comparison-cdna3-cdna4.md?plain=1#L22) |

<a id="roofline-model"></a>

### 软件使用的 roofline 分母

<details>
<summary>固定软件选型或实现条件</summary>

适用范围：AMD Instinct MI300X (gfx942, CDNA3)（库或项目条件）；工具内置 roofline 假设；对应版本、精度和稀疏条件须核。

| 参数或技术问题 | 值与原单位 | 证据 |
| --- | --- | --- |
| <a id="v-b989fdbe033e"></a>fp64_vector | 81.7 TFLOPS（原工具函数命名；整数原表另核 TOPS） | [compute_utilization.py L97](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/common/compute_utilization.py#L97) · [compute_utilization.py L97](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/resources/tools/compute_utilization.py#L97) |
| <a id="v-3257b0c0b2ab"></a>fp64_matrix | 163.4 TFLOPS（原工具函数命名；整数原表另核 TOPS） | [compute_utilization.py L98](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/common/compute_utilization.py#L98) · [compute_utilization.py L98](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/resources/tools/compute_utilization.py#L98) |
| <a id="v-2503467349ee"></a>fp32 | 163.4 TFLOPS（原工具函数命名；整数原表另核 TOPS） | [compute_utilization.py L99](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/common/compute_utilization.py#L99) · [compute_utilization.py L99](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/resources/tools/compute_utilization.py#L99) |
| <a id="v-c153e29c3f65"></a>tf32 | 653.7 TFLOPS（原工具函数命名；整数原表另核 TOPS） | [compute_utilization.py L100](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/common/compute_utilization.py#L100) · [compute_utilization.py L100](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/resources/tools/compute_utilization.py#L100) |
| <a id="v-878894a87301"></a>fp16 | 1307.4 TFLOPS（原工具函数命名；整数原表另核 TOPS） | [compute_utilization.py L101](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/common/compute_utilization.py#L101) · [compute_utilization.py L101](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/resources/tools/compute_utilization.py#L101) |
| <a id="v-996211ad48a8"></a>bf16 | 1307.4 TFLOPS（原工具函数命名；整数原表另核 TOPS） | [compute_utilization.py L102](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/common/compute_utilization.py#L102) · [compute_utilization.py L102](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/resources/tools/compute_utilization.py#L102) |
| <a id="v-dada20fa61d0"></a>fp8 | 2614.9 TFLOPS（原工具函数命名；整数原表另核 TOPS） | [compute_utilization.py L103](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/common/compute_utilization.py#L103) · [compute_utilization.py L103](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/resources/tools/compute_utilization.py#L103) |
| <a id="v-9566d9bd0a5b"></a>int8 | 2614.9 TFLOPS（原工具函数命名；整数原表另核 TOPS） | [compute_utilization.py L104](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/common/compute_utilization.py#L104) · [compute_utilization.py L104](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/resources/tools/compute_utilization.py#L104) |
| <a id="v-de8312ba18da"></a>memory_bandwidth_tb_s | 5.3 TB/s | [compute_utilization.py L105](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/common/compute_utilization.py#L105) · [compute_utilization.py L105](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/resources/tools/compute_utilization.py#L105) |
| <a id="v-07cf75ef4289"></a>num_units | 304 CU | [compute_utilization.py L106](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/common/compute_utilization.py#L106) · [compute_utilization.py L106](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/resources/tools/compute_utilization.py#L106) |
| <a id="v-ea69b0ab9156"></a>unit_type | CU | [compute_utilization.py L107](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/common/compute_utilization.py#L107) · [compute_utilization.py L107](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/resources/tools/compute_utilization.py#L107) |
| <a id="v-36a083422673"></a>description | AMD Instinct MI300X (gfx942, CDNA3) | [compute_utilization.py L108](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/common/compute_utilization.py#L108) · [compute_utilization.py L108](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/resources/tools/compute_utilization.py#L108) |

</details>

<a id="software-target-presets-architecture"></a>

### 软件预设 / architecture

按 target 在同版完整参数表中定位 `architecture`。不同 target 只有在各列完全相同时才共用一行。[查看具名配置](#target-1a0f2afb64ca)

**具有相同完整选型参数的 target**

| 同版 target tag | 具名字段和原值 | 适用代码与修订 |
| --- | --- | --- |
| <a id="target-fd10221c2d19"></a>gfx908 | architecture = cdna name；family = cdna1 name；lds_capacity_kb = 64 KB；target_family = gfx9 tag；warp_size = 64 threads/warp | Composable Kernel dispatcher。CK dispatcher 1.2.0 编译模型；映射 AMD Instinct MI100；属于软件选型约束，实卡需另证。 · [arch_specs.json](https://github.com/ROCm/composable_kernel/blob/2089713f94fe2d23aa2ea94b90f38d09f6fbbded/dispatcher/codegen/arch_specs.json) `/architectures/gfx908/family` · [arch_specs.json](https://github.com/ROCm/composable_kernel/blob/af7118e342580ecd3f71edce7b1d0ba465012ecf/dispatcher/codegen/arch_specs.json) `/architectures/gfx908/family` · [arch_specs.json](https://github.com/ROCm/composable_kernel/blob/791afc64655301487cac6e5361c677a0a4b82059/dispatcher/codegen/arch_specs.json) `/architectures/gfx908/family` · [arch_specs.json](https://github.com/ROCm/composable_kernel/blob/859acb5ae7fdd7f1016a7bfbd1a85c26bb403c6b/dispatcher/codegen/arch_specs.json) `/architectures/gfx908/family` · [arch_specs.json](https://github.com/ROCm/composable_kernel/blob/b0c13f312443332c7c13a8cd26b3662582c8d3d4/dispatcher/codegen/arch_specs.json) `/architectures/gfx908/family` |
| <a id="target-c0d1472f6591"></a>gfx90a | architecture = cdna name；family = cdna2 name；lds_capacity_kb = 64 KB；target_family = gfx9 tag；warp_size = 64 threads/warp | Composable Kernel dispatcher。CK dispatcher 1.2.0 编译模型；映射 AMD Instinct MI200 series；属于软件选型约束，实卡需另证。 · [arch_specs.json](https://github.com/ROCm/composable_kernel/blob/2089713f94fe2d23aa2ea94b90f38d09f6fbbded/dispatcher/codegen/arch_specs.json) `/architectures/gfx90a/family` · [arch_specs.json](https://github.com/ROCm/composable_kernel/blob/af7118e342580ecd3f71edce7b1d0ba465012ecf/dispatcher/codegen/arch_specs.json) `/architectures/gfx90a/family` · [arch_specs.json](https://github.com/ROCm/composable_kernel/blob/791afc64655301487cac6e5361c677a0a4b82059/dispatcher/codegen/arch_specs.json) `/architectures/gfx90a/family` · [arch_specs.json](https://github.com/ROCm/composable_kernel/blob/859acb5ae7fdd7f1016a7bfbd1a85c26bb403c6b/dispatcher/codegen/arch_specs.json) `/architectures/gfx90a/family` · [arch_specs.json](https://github.com/ROCm/composable_kernel/blob/b0c13f312443332c7c13a8cd26b3662582c8d3d4/dispatcher/codegen/arch_specs.json) `/architectures/gfx90a/family` |
| <a id="target-1a0f2afb64ca"></a>gfx942 | architecture = cdna name；family = cdna3 name；lds_capacity_kb = 64 KB；target_family = gfx9 tag；warp_size = 64 threads/warp | Composable Kernel dispatcher。CK dispatcher 1.2.0 编译模型；映射 AMD Instinct MI300 series；属于软件选型约束，实卡需另证。 · [arch_specs.json](https://github.com/ROCm/composable_kernel/blob/2089713f94fe2d23aa2ea94b90f38d09f6fbbded/dispatcher/codegen/arch_specs.json) `/architectures/gfx942/family` · [arch_specs.json](https://github.com/ROCm/composable_kernel/blob/af7118e342580ecd3f71edce7b1d0ba465012ecf/dispatcher/codegen/arch_specs.json) `/architectures/gfx942/family` · [arch_specs.json](https://github.com/ROCm/composable_kernel/blob/791afc64655301487cac6e5361c677a0a4b82059/dispatcher/codegen/arch_specs.json) `/architectures/gfx942/family` · [arch_specs.json](https://github.com/ROCm/composable_kernel/blob/859acb5ae7fdd7f1016a7bfbd1a85c26bb403c6b/dispatcher/codegen/arch_specs.json) `/architectures/gfx942/family` · [arch_specs.json](https://github.com/ROCm/composable_kernel/blob/b0c13f312443332c7c13a8cd26b3662582c8d3d4/dispatcher/codegen/arch_specs.json) `/architectures/gfx942/family` |
| <a id="target-b87d0c5dce7e"></a>gfx950 | architecture = cdna name；family = cdna4 name；lds_capacity_kb = 160 KB；target_family = gfx9 tag；warp_size = 64 threads/warp | Composable Kernel dispatcher。CK dispatcher 1.2.0 编译模型；映射 AMD Instinct MI350 series；属于软件选型约束，实卡需另证。 · [arch_specs.json](https://github.com/ROCm/composable_kernel/blob/2089713f94fe2d23aa2ea94b90f38d09f6fbbded/dispatcher/codegen/arch_specs.json) `/architectures/gfx950/family` · [arch_specs.json](https://github.com/ROCm/composable_kernel/blob/af7118e342580ecd3f71edce7b1d0ba465012ecf/dispatcher/codegen/arch_specs.json) `/architectures/gfx950/family` · [arch_specs.json](https://github.com/ROCm/composable_kernel/blob/791afc64655301487cac6e5361c677a0a4b82059/dispatcher/codegen/arch_specs.json) `/architectures/gfx950/family` · [arch_specs.json](https://github.com/ROCm/composable_kernel/blob/859acb5ae7fdd7f1016a7bfbd1a85c26bb403c6b/dispatcher/codegen/arch_specs.json) `/architectures/gfx950/family` · [arch_specs.json](https://github.com/ROCm/composable_kernel/blob/b0c13f312443332c7c13a8cd26b3662582c8d3d4/dispatcher/codegen/arch_specs.json) `/architectures/gfx950/family` |
| <a id="target-99946d865e34"></a>gfx1100 | architecture = rdna name；family = rdna3 name；lds_capacity_kb = 64 KB；target_family = gfx11 tag；warp_size = 32 threads/warp | Composable Kernel dispatcher。CK dispatcher 1.2.0 编译模型；映射 AMD Radeon RX 7900 series (RDNA3)；属于软件选型约束，实卡需另证。 · [arch_specs.json](https://github.com/ROCm/composable_kernel/blob/2089713f94fe2d23aa2ea94b90f38d09f6fbbded/dispatcher/codegen/arch_specs.json) `/architectures/gfx1100/family` · [arch_specs.json](https://github.com/ROCm/composable_kernel/blob/af7118e342580ecd3f71edce7b1d0ba465012ecf/dispatcher/codegen/arch_specs.json) `/architectures/gfx1100/family` · [arch_specs.json](https://github.com/ROCm/composable_kernel/blob/791afc64655301487cac6e5361c677a0a4b82059/dispatcher/codegen/arch_specs.json) `/architectures/gfx1100/family` · [arch_specs.json](https://github.com/ROCm/composable_kernel/blob/859acb5ae7fdd7f1016a7bfbd1a85c26bb403c6b/dispatcher/codegen/arch_specs.json) `/architectures/gfx1100/family` · [arch_specs.json](https://github.com/ROCm/composable_kernel/blob/b0c13f312443332c7c13a8cd26b3662582c8d3d4/dispatcher/codegen/arch_specs.json) `/architectures/gfx1100/family` |
| <a id="target-23612c8ac9d1"></a>gfx1200、gfx1201 | architecture = rdna name；family = rdna4 name；lds_capacity_kb = 64 KB；target_family = gfx12 tag；warp_size = 32 threads/warp | Composable Kernel dispatcher。CK dispatcher 1.2.0 编译模型；映射 AMD Radeon RX 9000 series (RDNA4)；属于软件选型约束，实卡需另证。 · [arch_specs.json](https://github.com/ROCm/composable_kernel/blob/2089713f94fe2d23aa2ea94b90f38d09f6fbbded/dispatcher/codegen/arch_specs.json) `/architectures/gfx1200/family` · [arch_specs.json](https://github.com/ROCm/composable_kernel/blob/af7118e342580ecd3f71edce7b1d0ba465012ecf/dispatcher/codegen/arch_specs.json) `/architectures/gfx1200/family` · [arch_specs.json](https://github.com/ROCm/composable_kernel/blob/791afc64655301487cac6e5361c677a0a4b82059/dispatcher/codegen/arch_specs.json) `/architectures/gfx1200/family` · [arch_specs.json](https://github.com/ROCm/composable_kernel/blob/859acb5ae7fdd7f1016a7bfbd1a85c26bb403c6b/dispatcher/codegen/arch_specs.json) `/architectures/gfx1200/family` · [arch_specs.json](https://github.com/ROCm/composable_kernel/blob/b0c13f312443332c7c13a8cd26b3662582c8d3d4/dispatcher/codegen/arch_specs.json) `/architectures/gfx1200/family` |

<a id="software-target-presets-family"></a>

### 软件预设 / family

按 target 在同版完整参数表中定位 `family`。不同 target 只有在各列完全相同时才共用一行。[查看具名配置](#target-1a0f2afb64ca)

<a id="software-target-presets-lds-capacity-kb"></a>

### 软件预设 / lds capacity kb

按 target 在同版完整参数表中定位 `lds_capacity_kb`。不同 target 只有在各列完全相同时才共用一行。[查看具名配置](#target-1a0f2afb64ca)

<a id="software-target-presets-target-family"></a>

### 软件预设 / target family

按 target 在同版完整参数表中定位 `target_family`。不同 target 只有在各列完全相同时才共用一行。[查看具名配置](#target-1a0f2afb64ca)

<a id="software-target-presets-warp-size"></a>

### 软件预设 / warp size

按 target 在同版完整参数表中定位 `warp_size`。不同 target 只有在各列完全相同时才共用一行。[查看具名配置](#target-1a0f2afb64ca)

<a id="source-assumptions"></a>

### 资料中使用的设备假设

**固定软件选型或实现条件**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="v-535983218c2f"></a>LDS | 64KB | MI300,MI300A,MI300X,gfx942（库或项目条件）；MI300,MI300A,MI300X,gfx942 | [smem_allocator.py L242](https://github.com/ROCm/FlyDSL/blob/5cb28f6c9056389d6d32d98541618f5fd515d836/python/flydsl/utils/smem_allocator.py#L242) |
| <a id="v-0c2824352066"></a>LDS | 64KB | MI300,MI300C,MI300X,gfx950（库或项目条件）；MI300,MI300C,MI300X,gfx950 | [smem_allocator.py L244](https://github.com/ROCm/FlyDSL/blob/5cb28f6c9056389d6d32d98541618f5fd515d836/python/flydsl/utils/smem_allocator.py#L244) |

<a id="tensor-core"></a>

### 矩阵计算与乘加

**历史规格**

**MI300X**

| 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- |
| <a id="v-41663ac10606"></a>TF32 (Matrix) | Peak TFLOPS = 653.7 TFLOPS；With Sparsity = 1,307.4 TFLOPS | AMD Instinct MI300X (gfx942 / CDNA3)；Training (low-precision matmul) · [hardware_specs_mi300x.md L24](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi300x/hardware-specs/hardware_specs_mi300x.md?plain=1#L24) · [TF32 dense，tensor-core，mi300x, cdna3，mi300x.json L44](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/amd/cdna3/mi300x.json#L44-L44) · [TF32 2:4，tensor-core，mi300x, cdna3，mi300x.json L46](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/amd/cdna3/mi300x.json#L46-L46) |
| <a id="v-bdb78cf588c5"></a>FP16 / BF16 (Matrix) | Peak TFLOPS = 1,307.4 TFLOPS；With Sparsity = 2,614.9 TFLOPS | AMD Instinct MI300X (gfx942 / CDNA3)；Inference / Training · [hardware_specs_mi300x.md L25](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi300x/hardware-specs/hardware_specs_mi300x.md?plain=1#L25) · [BF16 dense，tensor-core，mi300x, cdna3，mi300x.json L53](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/amd/cdna3/mi300x.json#L53-L53) · [BF16 2:4，tensor-core，mi300x, cdna3，mi300x.json L55](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/amd/cdna3/mi300x.json#L55-L55) |
| <a id="v-169a154cc50c"></a>FP8 (Matrix) | Peak TFLOPS = 2,614.9 TFLOPS；With Sparsity = 5,229.8 TFLOPS | AMD Instinct MI300X (gfx942 / CDNA3)；Inference · [hardware_specs_mi300x.md L26](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi300x/hardware-specs/hardware_specs_mi300x.md?plain=1#L26) · [FP8 dense，tensor-core，mi300x, cdna3，mi300x.json L62](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/amd/cdna3/mi300x.json#L62-L62) · [FP8 2:4，tensor-core，mi300x, cdna3，mi300x.json L64](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/amd/cdna3/mi300x.json#L64-L64) |
| <a id="v-85bc753ddf7a"></a>INT8 (Matrix) | Peak TFLOPS = 2,614.9 TOPS（INT 行，见同行及主表表头）；With Sparsity = 5,229.8 列头 Peak TFLOPS；INT8 行按整数运算解读，见原行 | AMD Instinct MI300X (gfx942 / CDNA3)；Quantized inference · [hardware_specs_mi300x.md L27](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi300x/hardware-specs/hardware_specs_mi300x.md?plain=1#L27) · [INT8 dense，tensor-core，mi300x, cdna3，mi300x.json L71](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/amd/cdna3/mi300x.json#L71-L71) |
| <a id="v-3da71ae2a573"></a>Matrix Cores (MFMA units) | Value = 1,216 | AMD Instinct MI300X (gfx942 / CDNA3) / Compute Units · [hardware_specs_mi300x.md L43](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi300x/hardware-specs/hardware_specs_mi300x.md?plain=1#L43) |
| <a id="v-354f86fb2384"></a>BF16 Peak TFLOPS | 1,307.4 | MI308X vs MI300X Quick Comparison · [hardware_specs_mi308x.md L142](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi308x/hardware-specs/hardware_specs_mi308x.md?plain=1#L142) |
| <a id="v-26e2057e4c7a"></a>MFMA Max K | CDNA3 MI300X (gfx942) = 32 (BF16) | Architecture Parameter Comparison Table · [hardware-comparison-cdna3-cdna4.md L19](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/common/hardware-specs/hardware-comparison-cdna3-cdna4.md?plain=1#L19) |
| <a id="v-1ad546f74f38"></a>BF16 vs FP16 Performance | CDNA3 MI300X (gfx942) = BF16 is faster | Architecture Parameter Comparison Table · [hardware-comparison-cdna3-cdna4.md L23](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/common/hardware-specs/hardware-comparison-cdna3-cdna4.md?plain=1#L23) |

<details>
<summary>历史字段</summary>

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="v-2b45253b5a0b"></a>int8 sparse_2to4 | 5229.8 TOPS | mi300x；arch=cdna3; sm_arch=None; cc=None; dtype=int8; raw engine=tensor-core; provenance=architecture-analysis; Quantized inference | [mi300x.json L73](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/amd/cdna3/mi300x.json#L73-L73) |
| <a id="v-8c38f24d1e06"></a>tensor_cores | 1216 count | mi300x；arch=cdna3; sm_arch=None; cc=None | [mi300x.json L84](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/amd/cdna3/mi300x.json#L84-L84) |

</details>

<a id="rocprof-isa-window"></a>

## 同一条 MI300X 指令的 HIT 与 STALL 是什么来源？

固定旧报告标 ROCm 7.0.1、MI300X/gfx942、rocprofv3 1.0.0。作者的 chunk_gated_delta_rule_fwd_kernel_h_blockdim64 摘录在代码行 280 的 buffer_load_dwordx4 有 hit=2352、stall=507076，代码行 290 的 dwordx2 为 2352/440816，行 275 的 dwordx4 为 2352/373356。它们是原 trace 导出的两列，实际卡与生产版本来自章首；不能从源码位置标签换算 ns，或独自判定缺少哪条预取。原二进制 trace/decoder 可用性另核。 [旧章原位置](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/ref-docs/gluon/profiling_guide.md?plain=1#L333-L352)

<a id="backend-weight-layout"></a>

## 切换 CK 与 ASM GEMM 后权重应按哪个布局准备？

AMD 旧说明分别给 ASM 的 32×16 重排块、Flat GEMM/CK 的 [N/128,K×128] 表示。两者都写作量化权重时也要核后端、原始 N/K 整除和消费者读址。这里保留的是旧库调用的候选表示，精确版本和兼容性取实际固定实现。 [旧章原位置](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/common/ref-docs/aiter-optimization-techniques.md?plain=1#L502-L514)

<a id="cdna3-fp8-tile"></a>

## 读到 CDNA3 的 32×32×16 FP8 示例，哪些数指 tile？

旧章标签 32×32×16 指 M/N/K 的矩阵指令几何；示例依赖 HIP FP8 类型与 CDNA3 MFMA 的 lane 分布。它不表示线程块维数、一次内存事务宽度或实测 FLOP/s。要与另一个精度比较需另核累加类型和每 wave 的操作次数。 [旧章原位置](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/common/ref-docs/amd-mfma-matrix-cores.md?plain=1#L146-L160)

<a id="ck-distribution-levels"></a>

## CK 编码中的 4、2、8、4 分别由谁遍历？

旧 CK 笔记将 sequence<4,2,8,4> 解为每线程重复 4、每块 2 个 warp、每 warp 8 个参与线程及最内侧 4 个元素。乘积只给该轴的组合覆盖；完整坐标还要看另一维的分解和 P/RH 映射，不能把 4×2×8×4 当线程数。 [旧章原位置](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/common/ref-docs/ck-architecture-overview.md?plain=1#L205-L217)

<a id="rocprof-buffer-defaults"></a>

## rocprof 旧文的 1 GB 和 64 KB 能否当作 GPU 容量？

这两个数在 rocprofv3 的 Perfetto Integration 段，紧跟 --sys-trace -f pftrace、--perfetto-buffer-size 2097152 和 --perfetto-buffer-fill-policy ring_buffer 的示例。旧说明称 Perfetto trace buffer 默认 1 GB、此采集器的共享缓冲默认 64 KB，而 system backend 另需 traced daemon。按实际 rocprofv3 版核对默认参数；不能并入卡上 HBM 总量或每个工作组可用 LDS。 [旧章原位置](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/common/ref-docs/rocprofv3-profiling-guide.md?plain=1#L266-L282)

<a id="tools-and-observed-traces"></a>

## 工具说明中的版本和已观测 trace 如何分开？

MI300X/gfx942 的指令级说明写 ROCm 7.0.1、rocprofv3 1.0.0；CDNA4/gfx950 的另一份 guide 在 2026-03-28 更新，更新日期不能给另一份 trace 定版本。AMD 原通用入口使用 /opt/rocm/bin 下 rocprofv3 做应用 tracing 或计数器采集；ATT 指令解码另需对应 decoder。Hopper 工具说明只将 CUDA 12.x、SM90 及 H20/H100/H200 列为目标环境，未提供一个真实报告的生产版。

[profiling_guide.md L1](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/ref-docs/gluon/profiling_guide.md?plain=1#L1-L7) · [profiling_guide.md L1](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna4/ref-docs/gluon/profiling_guide.md?plain=1#L1-L6) · [rocprofv3-profiling-guide.md L1](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/common/ref-docs/rocprofv3-profiling-guide.md?plain=1#L1-L6) · [profiling_guide.md L1](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/hopper/ref-docs/gluon/profiling_guide.md?plain=1#L1-L7)

<a id="archived-method-472"></a>

## 1. Building a Tile-Level Roofline Model 的原测法适用于什么范围？

先固定输入规模与原精度，以算法有效 FLOP/字节计算算术强度，与同卡峰值算力/带宽之比比较；再看并行工作块相对实际 CU/SM 数、每组共享/LDS 与寄存器、是否只剩下填不满一波的工作量。上下界是推导，不能用单个指令计数断定整卡饱和。重复实验应对齐同一计时边界。 固定原节为 1. Building a Tile-Level Roofline Model。 其具名工具、选项或计数包括 ------, ---------, ----, -----, -----------, ---------------------, -------------------, -----------------, --------------------------, ---。

[roofline-analysis-methodology.md L7](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/common/kernel-opt/roofline-analysis-methodology.md?plain=1#L7-L79)

<a id="archived-method-474"></a>

## 3. CU Utilization Pre-check 的原测法适用于什么范围？

先固定输入规模与原精度，以算法有效 FLOP/字节计算算术强度，与同卡峰值算力/带宽之比比较；再看并行工作块相对实际 CU/SM 数、每组共享/LDS 与寄存器、是否只剩下填不满一波的工作量。上下界是推导，不能用单个指令计数断定整卡饱和。重复实验应对齐同一计时边界。 固定原节为 3. CU Utilization Pre-check。 其具名工具、选项或计数包括 ----, -----, ------------, ----------, ----------------------, ---------, -------------------, ---。

[roofline-analysis-methodology.md L109](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/common/kernel-opt/roofline-analysis-methodology.md?plain=1#L109-L138)

<a id="archived-method-475"></a>

## 4. Utilization Assessment 的原测法适用于什么范围？

先固定输入规模与原精度，以算法有效 FLOP/字节计算算术强度，与同卡峰值算力/带宽之比比较；再看并行工作块相对实际 CU/SM 数、每组共享/LDS 与寄存器、是否只剩下填不满一波的工作量。上下界是推导，不能用单个指令计数断定整卡饱和。重复实验应对齐同一计时边界。 固定原节为 4. Utilization Assessment。 其具名工具、选项或计数包括 -----, ------, ---------, -----------, ---。

[roofline-analysis-methodology.md L139](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/common/kernel-opt/roofline-analysis-methodology.md?plain=1#L139-L170)

<a id="archived-method-476"></a>

## 5. Theoretical Performance Upper Bound Assessment 的原测法适用于什么范围？

先固定输入规模与原精度，以算法有效 FLOP/字节计算算术强度，与同卡峰值算力/带宽之比比较；再看并行工作块相对实际 CU/SM 数、每组共享/LDS 与寄存器、是否只剩下填不满一波的工作量。上下界是推导，不能用单个指令计数断定整卡饱和。重复实验应对齐同一计时边界。 固定原节为 5. Theoretical Performance Upper Bound Assessment。 其具名工具、选项或计数包括 ---。

[roofline-analysis-methodology.md L171](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/common/kernel-opt/roofline-analysis-methodology.md?plain=1#L171-L213)

<a id="amd-ir-isa-or-trace"></a>

## 导出 AMDGCN/MLIR 和启用 HSA debug agent 是否得到性能计数？

旧示意区分 AMDGCN_ENABLE_DUMP=1 的 ISA 文本与 MLIR_ENABLE_DUMP=1 的 IR；内存调试则通过 HSA_TOOLS_LIB 指向 librocm-debug-agent.so.2 并设置 HSA_ENABLE_DEBUG=1，示例构建使用 -ggdb -O0。调试构建的指令/时长不同于优化产物，这些选项也不会自行生成 rocprofv3 counter 或 ATT 报告。原版本、实际库和运行输出仍应与本机对应。

[profiling-tools-overview.md L11](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/common/kernel-opt/profiling-tools-overview.md?plain=1#L11-L17) · [profiling-tools-overview.md L18](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/common/kernel-opt/profiling-tools-overview.md?plain=1#L18-L27)

<a id="amd-roof-tile"></a>

## 选 tile 时怎样同时约束算术强度和 CU 占用？

先用同一 tile 的有效工作/有效字节比对机器 ridge，再算 grid 可提供多少 CTA、每 CTA 的 LDS 与寄存器，以及可容纳的驻留数。较大 tile 可以提高复用却减少可用工作，N 边界和 stride 还会造成无效载入。算术强度不能单独决定最优 tile。

[roofline-analysis-methodology.md L80](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/common/kernel-opt/roofline-analysis-methodology.md?plain=1#L80-L108)

<a id="legacy-tool-option-semantics"></a>

## 如何辨别旧命令选择了哪次采集、哪些指标，还是只导出或查询？

从要获取的 evidence 选择命令。下面保留旧例中实际出现的参数以及缺件：占位的应用、过滤正则和输出文件必须在真实环境填写。查询/导出、请求采集和已有某次报告是三个不同状态；仅接受参数不会验证设备或应用已执行。

<details>
<summary>rocprofv3 旧命令的选择条件</summary>

| 工具/版本边界 | 原参数（数据，不直接执行） | 能检查什么 | 来源 |
| --- | --- | --- | --- |
| <a id="command-09c5fbf8fc647"></a>rocprofv3；固定旧章示例 | <code>--att -- ./a.out</code> | 采集 AMD Thread Trace；decoder 与 ROCm SDK/库需匹配，命令不证明已有可解码 .att | [原章](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/kernel-opt/gluon/rocprof-trace-decoder.md?plain=1#L16) |
| <a id="command-c70a456d73326"></a>rocprofv3；固定旧章示例 | <code>--att --att-library-path /path/to/lib -- ./a.out</code> | 采集 AMD Thread Trace；decoder 与 ROCm SDK/库需匹配，命令不证明已有可解码 .att | [原章](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/kernel-opt/gluon/rocprof-trace-decoder.md?plain=1#L22) |
| <a id="command-44dce6a7aca1e"></a>rocprofv3；固定旧章示例 | <code>--att --att-library-path ./tools/rocprof-trace-decoder/releases/linux_glibc_2_28_x86_64 -i tools/input_att.yaml -- python &lt;kernel.py&gt;</code> | 采集 AMD Thread Trace；decoder 与 ROCm SDK/库需匹配，命令不证明已有可解码 .att；读取 counter 配置、查询可用性或按指令/硬件事件计数，保留原设备和单位 | [原章](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi308x/kernel-opt/gluon/optimization-guide.md?plain=1#L243-L247) |
| <a id="command-a4e21b3e1a260"></a>rocprofv3；固定旧章示例 | <code>--pmc SQ_LDS_BANK_CONFLICT,SQ_INSTS_VMEM_RD,SQ_INSTS_VMEM_WR, SPI_RA_VGPR_SGPR_FULL_CSN,TCP_TCC_MISS -d ./pmc_output -- python &lt;kernel.py&gt;</code> | 读取 counter 配置、查询可用性或按指令/硬件事件计数，保留原设备和单位；导出格式及缓冲属于采集器设置，不是目标 GPU 的资源数 | [原章](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi308x/kernel-opt/gluon/optimization-guide.md?plain=1#L252-L255) |
| <a id="command-fe04b7bb96c08"></a>rocprofv3；固定旧章示例 | <code>--pmc SQ_LDS_BANK_CONFLICT,SQ_INSTS_VMEM_RD,SQ_INSTS_VMEM_WR, SPI_RA_VGPR_SGPR_FULL_CSN,TCP_TCC_MISS -d ./pmc_output -- python &lt;kernel_script.py&gt;</code> | 读取 counter 配置、查询可用性或按指令/硬件事件计数，保留原设备和单位；导出格式及缓冲属于采集器设置，不是目标 GPU 的资源数 | [原章](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/ref-docs/gluon/profiling_guide.md?plain=1#L280-L284) |
| <a id="command-82a5ee65c07dd"></a>rocprofv3；固定旧章示例 | <code>--att --att-library-path /opt/rocm/lib -i input_att.yaml -- python profile.py</code> | 采集 AMD Thread Trace；decoder 与 ROCm SDK/库需匹配，命令不证明已有可解码 .att；读取 counter 配置、查询可用性或按指令/硬件事件计数，保留原设备和单位 | [原章](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna4/ref-docs/flydsl/cdna4-flash-attention-gqa-d256.md?plain=1#L143-L146) |
| <a id="command-2718daa86b26f"></a>rocprofv3；固定旧章示例 | <code>--att --att-library-path ./tools/rocprof-trace-decoder/releases/linux_glibc_2_28_x86_64 -i tools/input_att.yaml --python $KERNEL</code> | 采集 AMD Thread Trace；decoder 与 ROCm SDK/库需匹配，命令不证明已有可解码 .att；读取 counter 配置、查询可用性或按指令/硬件事件计数，保留原设备和单位 | [原章](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna4/ref-docs/gluon/profiling_guide.md?plain=1#L172-L175) |
| <a id="command-ff3cf0ecf899c"></a>rocprofv3；固定旧章示例 | <code>--runtime-trace --output-format csv -- ./app</code> | 按指定系统/API/dispatch 类别记录 trace，单 kernel 窗与端到端 wall 分开；导出格式及缓冲属于采集器设置，不是目标 GPU 的资源数 | [原章](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/common/ref-docs/rocprofv3-profiling-guide.md?plain=1#L42-L45) |
| <a id="command-6f1547e376ecb"></a>rocprofv3；固定旧章示例 | <code>--list-avail</code> | 读取 counter 配置、查询可用性或按指令/硬件事件计数，保留原设备和单位 | [原章](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/common/ref-docs/rocprofv3-profiling-guide.md?plain=1#L100) |
| <a id="command-4ac2b85cd2870"></a>rocprofv3；固定旧章示例 | <code>--extra-counters extra_counters.yaml -- ./app</code> | 读取 counter 配置、查询可用性或按指令/硬件事件计数，保留原设备和单位 | [原章](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/common/ref-docs/rocprofv3-profiling-guide.md?plain=1#L129) |
| <a id="command-c35c4236f37ea"></a>rocprofv3；固定旧章示例 | <code>--kernel-iteration-range 5-10 --pmc COUNTER1 -- ./app</code> | 读取 counter 配置、查询可用性或按指令/硬件事件计数，保留原设备和单位 | [原章](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/common/ref-docs/rocprofv3-profiling-guide.md?plain=1#L180) |
| <a id="command-74cf066db4196"></a>rocprofv3；固定旧章示例 | <code>--attach &lt;PID&gt; --sys-trace</code> | 按指定系统/API/dispatch 类别记录 trace，单 kernel 窗与端到端 wall 分开 | [原章](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/common/ref-docs/rocprofv3-profiling-guide.md?plain=1#L240-L241) |
| <a id="command-d682758ce2621"></a>rocprofv3；固定旧章示例 | <code>-p &lt;PID&gt; --kernel-trace</code> | 按指定系统/API/dispatch 类别记录 trace，单 kernel 窗与端到端 wall 分开 | [原章](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/common/ref-docs/rocprofv3-profiling-guide.md?plain=1#L240-L241) |
| <a id="command-40c95e4f47f22"></a>rocprofv3；固定旧章示例 | <code>--pc-sampling-beta-enabled --pc-sampling-unit time --pc-sampling-method host_trap --pc-sampling-interval 1000 -- ./app</code> | 按取样方法、单位和间隔定位 PC；不要把命中次数直接当单条延迟 | [原章](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/common/ref-docs/rocprofv3-profiling-guide.md?plain=1#L256-L260) |

</details>

<a id="rocm-att-and-pmc"></a>

## ATT 与 PMC 应在同一 YAML 里合并成一次测量吗？

该 MI300X 资料使用 ROCm 7.0.1、rocprofv3 1.0.0。ATT 需要可加载的 decoder 动态库和匹配的 AQL Profile；检查 LD_LIBRARY_PATH 与 --att-library-path，先核 source/HSACO 与实际 shader data。原例中的相对 output_directory 依赖工作目录。两个 YAML job 可能各自运行整个脚本，不能视作同次内核同时采集。可单独采 ATT，再用 PMC 读 SQ_LDS_BANK_CONFLICT、读/写的 VMEM 与 SPI 资源计数，注明运行、采样和字段单位。出现 INVALID_SHADER_DATA 或从 Bazel 的隔离环境运行时，先核 AQL/decoder 版本及传给 worker 的库和可见 GPU，保留原退出错误；命令本身不是可二次导入的 trace。

[profiling_guide.md L31](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/ref-docs/gluon/profiling_guide.md?plain=1#L31-L481)

<a id="rocprof-output-roles"></a>

## 系统 trace、PMC、ATT 和 NCU 文件怎样各归原件？

rocprofv3 的 --hip-trace 或 --sys-trace 采集 API 或系统时间线，--pmc 可请求 SQ_LDS_BANK_CONFLICT 等硬件事件，ATT 的原二进制还要用版本匹配的 decoder。旧指南称 --stats 的默认内容与旧 rocprof 的 kernel 统计不同，需实际检查输出是 dispatch 列还是汇总。旧表列 CSV/JSON/pftrace/OTF2/rocpd、Perfetto UI 等输出；NVIDIA 的报告则为 .ncu-rep 或导出的 CSV，另用 Nsight Systems 读系统级时间线。跨工具同名字段和时间单位不能合并。

[profiling_guide.md L147](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna4/ref-docs/gluon/profiling_guide.md?plain=1#L147) · [lds-bank-conflict-swizzle.md L37](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/common/kernel-opt/hands-on/lds-bank-conflict-swizzle.md?plain=1#L37) · [rocprofv3-profiling-guide.md L3](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/common/ref-docs/rocprofv3-profiling-guide.md?plain=1#L3-L394)

<a id="historic-limits-hardware-specs-mi300x"></a>

## 怎样选择 MI300X 的 dense 分母？

原表列 MI300X 的 BF16 MFMA 1307.4、FP32 vector 163.4、FP64 vector 81.7 TFLOP/s，除以 5.3 TB/s 得约 246.7、30.8、15.4 FLOP/B。按实际指令和 dtype 选峰值，在主循环、element-wise 和 epilogue 有不同比例时分阶段核。引用 MI308X 的数字沿其单独证据等级。

[旧章及其证据等级](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna3/mi300x/hardware-specs/hardware_specs_mi300x.md?plain=1#L1-L148)
