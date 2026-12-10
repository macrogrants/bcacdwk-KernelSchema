# MI355X 硬件与适用口径

在 CDNA4 上选 MFMA 时，要分别核输入/累加精度、CU 数和本卡显存带宽。对照表保留原作者为 MI355X 指定的列。 [Wiki 入口](../../README.md)

<a id="compute"></a>

### 执行单元与算术精度

**历史规格**

**MI355X**

| 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- |
| <a id="v-ad3ee22381c6"></a>Peak Compute (FP32) | Value = 157.3 TFLOPS | MI355X (gfx950 / CDNA4) · [hardware_specs_mi355x.md L24](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna4/hardware-specs/hardware_specs_mi355x.md?plain=1#L24) |
| <a id="v-9ca519481bc5"></a>Peak Compute (FP64) | Value = 78.6 TFLOPS | MI355X (gfx950 / CDNA4) · [hardware_specs_mi355x.md L25](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna4/hardware-specs/hardware_specs_mi355x.md?plain=1#L25) |

**历史字段**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="v-45e8753480d3"></a>fp32 dense | 157.3 TFLOPS | mi355x；arch=cdna4; sm_arch=None; cc=None; dtype=fp32; raw engine=cuda-core; provenance=architecture-analysis | [mi355x.json L72](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/amd/cdna4/mi355x.json#L72-L72) |
| <a id="v-1533eff53732"></a>fp64 dense | 78.6 TFLOPS | mi355x；arch=cdna4; sm_arch=None; cc=None; dtype=fp64; raw engine=cuda-core; provenance=architecture-analysis | [mi355x.json L79](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/amd/cdna4/mi355x.json#L79-L79) |

<a id="execution-limits"></a>

### 执行资源与启动上限

**固定实验或项目说明**

原卡、方法及输入：gfx950 / CDNA4 · 架构教程的原声称；依 bank 冲突、地址、读写方向和 wave 情况解释；未展示相应独立测量。 · L31–71；保留 · 架构分析/待核测法，不能作指令延迟实测。

| 原操作、字段或问题 | 数值、原单位或判断 | 原件 |
| --- | --- | --- |
| <a id="v-3fb6d80b56a0"></a>conflict-free theoretical peak | 256 bytes/cycle | [SKILL.md L53](https://github.com/ROCm/FlyDSL/blob/5cb28f6c9056389d6d32d98541618f5fd515d836/.claude/skills/lds-optimization/SKILL.md?plain=1#L53) |
| <a id="v-4e82a2a66cb3"></a>64-thread wavefront read dispatch | 4 cycles | [SKILL.md L56](https://github.com/ROCm/FlyDSL/blob/5cb28f6c9056389d6d32d98541618f5fd515d836/.claude/skills/lds-optimization/SKILL.md?plain=1#L56) |
| <a id="v-4317a2534488"></a>integer atomic units | 32 units | [SKILL.md L58](https://github.com/ROCm/FlyDSL/blob/5cb28f6c9056389d6d32d98541618f5fd515d836/.claude/skills/lds-optimization/SKILL.md?plain=1#L58) |

<details>
<summary>历史规格</summary>

**MI355X**

| 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- |
| <a id="v-f5dc14024126"></a>CU Count | Value = 256 (8 XCD × 32 CU/XCD) | MI355X (gfx950 / CDNA4) · [hardware_specs_mi355x.md L13](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna4/hardware-specs/hardware_specs_mi355x.md?plain=1#L13) |
| <a id="v-1d692b174fd5"></a>Stream Processors | Value = 16,384 (64 per CU) | MI355X (gfx950 / CDNA4) · [hardware_specs_mi355x.md L14](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna4/hardware-specs/hardware_specs_mi355x.md?plain=1#L14) |
| <a id="v-47ebc24cce82"></a>Matrix Cores | Value = 1,024 (4 per CU) | MI355X (gfx950 / CDNA4) · [hardware_specs_mi355x.md L15](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna4/hardware-specs/hardware_specs_mi355x.md?plain=1#L15) |
| <a id="v-2bfef88950b6"></a>Peak Frequency | Value = 2.4 GHz | MI355X (gfx950 / CDNA4) · [hardware_specs_mi355x.md L16](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna4/hardware-specs/hardware_specs_mi355x.md?plain=1#L16) |
| <a id="v-cda1fa2ccb86"></a>Peak Compute (MXFP8) | Value = 5 PFLOPS | MI355X (gfx950 / CDNA4) · [hardware_specs_mi355x.md L20](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna4/hardware-specs/hardware_specs_mi355x.md?plain=1#L20) |
| <a id="v-6a36d87424be"></a>Peak Compute (MXFP6) | Value = 10.1 PFLOPS | MI355X (gfx950 / CDNA4) · [hardware_specs_mi355x.md L21](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna4/hardware-specs/hardware_specs_mi355x.md?plain=1#L21) |
| <a id="v-0b8f792f21f7"></a>Peak Compute (MXFP4) | Value = 10.1 PFLOPS | MI355X (gfx950 / CDNA4) · [hardware_specs_mi355x.md L22](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna4/hardware-specs/hardware_specs_mi355x.md?plain=1#L22) |
| <a id="v-dbcc445443b6"></a>Warp Size | Value = 64 threads | MI355X (gfx950 / CDNA4) · [hardware_specs_mi355x.md L29](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna4/hardware-specs/hardware_specs_mi355x.md?plain=1#L29) |
| <a id="v-6645c3ebfbe5"></a>Matrix Instruction | Value = MFMA scaled (v_mfma_scale_bf16, FP4/FP6 support) | MI355X (gfx950 / CDNA4) · [hardware_specs_mi355x.md L31](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna4/hardware-specs/hardware_specs_mi355x.md?plain=1#L31) |
| <a id="v-3a5631f30b22"></a>Async Copy | Value = ✅ buffer_load_to_shared (DMA global→shared) | MI355X (gfx950 / CDNA4) · [hardware_specs_mi355x.md L33](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna4/hardware-specs/hardware_specs_mi355x.md?plain=1#L33) |
| <a id="v-df506a62a3ee"></a>In-thread Transpose | Value = ❌ Disabled (compiler limitation for gfx950) | MI355X (gfx950 / CDNA4) · [hardware_specs_mi355x.md L34](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna4/hardware-specs/hardware_specs_mi355x.md?plain=1#L34) |
| <a id="v-4c5c1950118c"></a>kpack | Value = Fixed at 1 | MI355X (gfx950 / CDNA4) · [hardware_specs_mi355x.md L35](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna4/hardware-specs/hardware_specs_mi355x.md?plain=1#L35) |
| <a id="v-a11e8684ac53"></a>Structured Sparsity | Value = 2:4 | MI355X (gfx950 / CDNA4) · [hardware_specs_mi355x.md L36](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna4/hardware-specs/hardware_specs_mi355x.md?plain=1#L36) |
| <a id="v-377d7000abb5"></a>Compute Units | CDNA4 MI355X (gfx950) = 256 (32/XCD, 8 XCD) | Architecture Parameter Comparison Table · [hardware-comparison-cdna3-cdna4.md L7](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/common/hardware-specs/hardware-comparison-cdna3-cdna4.md?plain=1#L7) |
| <a id="v-2775a2dbaefd"></a>Wavefront Size | CDNA4 MI355X (gfx950) = 64 | Architecture Parameter Comparison Table · [hardware-comparison-cdna3-cdna4.md L8](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/common/hardware-specs/hardware-comparison-cdna3-cdna4.md?plain=1#L8) |
| <a id="v-6b4104840895"></a>Async DMA | CDNA4 MI355X (gfx950) = Yes | Architecture Parameter Comparison Table · [hardware-comparison-cdna3-cdna4.md L21](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/common/hardware-specs/hardware-comparison-cdna3-cdna4.md?plain=1#L21) |

</details>

**历史字段**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="v-3ed8ae4c8e56"></a>summary | AMD GPU Hardware Compute Specification Table (CDNA4) | mi355x；arch=cdna4; sm_arch=None; cc=None | [mi355x.json L14](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/amd/cdna4/mi355x.json#L14-L14) |
| <a id="v-b363aa3851e7"></a>fp8 dense | 5000 TFLOPS | mi355x；arch=cdna4; sm_arch=None; cc=None; dtype=fp8; raw engine=cuda-core; provenance=architecture-analysis | [mi355x.json L44](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/amd/cdna4/mi355x.json#L44-L44) |
| <a id="v-ce09432597a4"></a>fp6 dense | 10100.0 TFLOPS | mi355x；arch=cdna4; sm_arch=None; cc=None; dtype=fp6; raw engine=cuda-core; provenance=architecture-analysis | [mi355x.json L51](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/amd/cdna4/mi355x.json#L51-L51) |
| <a id="v-980f25b6ea45"></a>fp4 dense | 10100.0 TOPS | mi355x；arch=cdna4; sm_arch=None; cc=None; dtype=fp4; raw engine=cuda-core; provenance=architecture-analysis | [mi355x.json L58](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/amd/cdna4/mi355x.json#L58-L58) |
| <a id="v-948531fdc4aa"></a>usage_notes | utilization = measured throughput / the peak that matches the kernel's dominant compute type. | mi355x；arch=cdna4; sm_arch=None; cc=None | [mi355x.json L90](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/amd/cdna4/mi355x.json#L90-L90) |
| <a id="v-a9f4c36b5f86"></a>usage_notes | Values are architecture-analysis: verify against cudaDeviceProp or the vendor tool on the deployed GPU before hard-coding launch geometry. | mi355x；arch=cdna4; sm_arch=None; cc=None | [mi355x.json L91](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/amd/cdna4/mi355x.json#L91-L91) |

<a id="identity"></a>

### 芯片与实例身份

**历史规格**

**MI355X**

| 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- |
| <a id="v-c5e1f8264f64"></a>Architecture | Value = CDNA4 | MI355X (gfx950 / CDNA4) · [hardware_specs_mi355x.md L11](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna4/hardware-specs/hardware_specs_mi355x.md?plain=1#L11) |
| <a id="v-5ff4e879c356"></a>Release | Value = June 2025 | MI355X (gfx950 / CDNA4) · [hardware_specs_mi355x.md L12](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna4/hardware-specs/hardware_specs_mi355x.md?plain=1#L12) |
| <a id="v-77154cad3c77"></a>LLVM Target | CDNA4 MI355X (gfx950) = gfx950 | Architecture Parameter Comparison Table · [hardware-comparison-cdna3-cdna4.md L18](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/common/hardware-specs/hardware-comparison-cdna3-cdna4.md?plain=1#L18) |

**历史记录的架构与指令适用范围**

| 具名对象 | 原声明的供应商、架构或产品 | 准入条件 | 来源 |
| --- | --- | --- | --- |
| <a id="v-c57b93c3debb"></a>`mi355x` | amd / cdna4 / mi355x | 原记录未给 compute_capability, sm_arch | [mi355x.json L7](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/amd/cdna4/mi355x.json#L7-L7) |

<a id="lds-bank-groups"></a>

### LDS bank 分组

**固定软件选型或实现条件**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="v-6bd6353457ad"></a>LDS | gfx950 的相应 LDS→VGPR 转置式读可用于 MFMA，元素格式与对齐受具体指令限制。 | CDNA,CDNA4（库或项目条件）；CDNA,CDNA4 | [SKILL.md L84](https://github.com/ROCm/FlyDSL/blob/5cb28f6c9056389d6d32d98541618f5fd515d836/.claude/skills/lds-optimization/SKILL.md?plain=1#L84) |

<a id="memory"></a>

### 显存与带宽

**历史规格**

**MI355X**

| 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- |
| <a id="v-fd1f0552636b"></a>HBM Capacity | Value = 288 GB HBM3e | MI355X (gfx950 / CDNA4) · [hardware_specs_mi355x.md L26](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna4/hardware-specs/hardware_specs_mi355x.md?plain=1#L26) |
| <a id="v-d34c99639b54"></a>HBM Bandwidth | Value = 8 TB/s | MI355X (gfx950 / CDNA4) · [hardware_specs_mi355x.md L27](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna4/hardware-specs/hardware_specs_mi355x.md?plain=1#L27) |
| <a id="v-842d9870951a"></a>VRAM | CDNA4 MI355X (gfx950) = 288 GB HBM3e | Architecture Parameter Comparison Table · [hardware-comparison-cdna3-cdna4.md L9](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/common/hardware-specs/hardware-comparison-cdna3-cdna4.md?plain=1#L9) |

<a id="numeric-behavior"></a>

### 精度、数值转换与输入宽度

**固定实验或项目说明**

| 原操作、字段或问题 | 数值、原单位或判断 | 原卡、方法及输入 | 原件 |
| --- | --- | --- | --- |
| <a id="v-50b231345612"></a>combined arch_vgpr + accum_vgpr occupancy budget | 512 entries | gfx950 / CDNA4 · 架构教程的原声称；依 bank 冲突、地址、读写方向和 wave 情况解释；未展示相应独立测量。 · L31–71；保留 · 架构分析/待核测法，不能作指令延迟实测 | [SKILL.md L59](https://github.com/ROCm/FlyDSL/blob/5cb28f6c9056389d6d32d98541618f5fd515d836/.claude/skills/lds-optimization/SKILL.md?plain=1#L59) |

**历史规格**

**MI355X**

| 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- |
| <a id="v-c431a0622a59"></a>Supported Formats | Value = FP64, FP32, FP16, BF16, FP8 (E4M3/E5M2), FP6, FP4 (E2M1) | MI355X (gfx950 / CDNA4) · [hardware_specs_mi355x.md L32](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna4/hardware-specs/hardware_specs_mi355x.md?plain=1#L32) |
| <a id="v-81b8523c2cd3"></a>FP8 Format | CDNA4 MI355X (gfx950) = OCP (standard) | Architecture Parameter Comparison Table · [hardware-comparison-cdna3-cdna4.md L20](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/common/hardware-specs/hardware-comparison-cdna3-cdna4.md?plain=1#L20) |

<a id="on-chip-memory"></a>

### 片上存储

<details>
<summary>固定实验或项目说明</summary>

原卡、方法及输入：gfx950 / CDNA4 · 架构教程的原声称；依 bank 冲突、地址、读写方向和 wave 情况解释；未展示相应独立测量。 · L31–71；保留 · 架构分析/待核测法，不能作指令延迟实测。

| 原操作、字段或问题 | 数值、原单位或判断 | 原件 |
| --- | --- | --- |
| <a id="v-2618158e68df"></a>LDS capacity | 160 KB/CU | [SKILL.md L48](https://github.com/ROCm/FlyDSL/blob/5cb28f6c9056389d6d32d98541618f5fd515d836/.claude/skills/lds-optimization/SKILL.md?plain=1#L48) |
| <a id="v-0673faec3494"></a>banks | 64 banks | [SKILL.md L49](https://github.com/ROCm/FlyDSL/blob/5cb28f6c9056389d6d32d98541618f5fd515d836/.claude/skills/lds-optimization/SKILL.md?plain=1#L49) |
| <a id="v-4841e6def0c3"></a>bank width | 4 B | [SKILL.md L49](https://github.com/ROCm/FlyDSL/blob/5cb28f6c9056389d6d32d98541618f5fd515d836/.claude/skills/lds-optimization/SKILL.md?plain=1#L49) |
| <a id="v-60fdfedf94d9"></a>bank depth | 640 DWords/bank | [SKILL.md L49](https://github.com/ROCm/FlyDSL/blob/5cb28f6c9056389d6d32d98541618f5fd515d836/.claude/skills/lds-optimization/SKILL.md?plain=1#L49) |
| <a id="v-da0b14470303"></a>bank index | (addr / 4) % 64 index | [SKILL.md L50](https://github.com/ROCm/FlyDSL/blob/5cb28f6c9056389d6d32d98541618f5fd515d836/.claude/skills/lds-optimization/SKILL.md?plain=1#L50) |
| <a id="v-997d4bd81176"></a>LDS operation range | ~2–64 cycles | [SKILL.md L54](https://github.com/ROCm/FlyDSL/blob/5cb28f6c9056389d6d32d98541618f5fd515d836/.claude/skills/lds-optimization/SKILL.md?plain=1#L54) |
| <a id="v-52726af7f6b0"></a>LDS allocation granularity & alignment | 1280 B | [SKILL.md L55](https://github.com/ROCm/FlyDSL/blob/5cb28f6c9056389d6d32d98541618f5fd515d836/.claude/skills/lds-optimization/SKILL.md?plain=1#L55) |
| <a id="v-018b7e7b60aa"></a>concurrent LDS operations | 32 operations | [SKILL.md L57](https://github.com/ROCm/FlyDSL/blob/5cb28f6c9056389d6d32d98541618f5fd515d836/.claude/skills/lds-optimization/SKILL.md?plain=1#L57) |
| <a id="v-153fd6e3dd4a"></a>max LDS/workgroup | 160 KB | [SKILL.md L70](https://github.com/ROCm/FlyDSL/blob/5cb28f6c9056389d6d32d98541618f5fd515d836/.claude/skills/lds-optimization/SKILL.md?plain=1#L70) |

</details>

<details>
<summary>历史规格</summary>

**MI355X**

| 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- |
| <a id="v-a821f2b3a261"></a>LDS Capacity/CU | Value = 160 KB | MI355X (gfx950 / CDNA4) · [hardware_specs_mi355x.md L28](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna4/hardware-specs/hardware_specs_mi355x.md?plain=1#L28) |
| <a id="v-6adde9f2b87e"></a>LDS/CU | CDNA4 MI355X (gfx950) = 160 KB | Architecture Parameter Comparison Table · [hardware-comparison-cdna3-cdna4.md L10](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/common/hardware-specs/hardware-comparison-cdna3-cdna4.md?plain=1#L10) |
| <a id="v-f9ccda8e9761"></a>LDS Bank Count | CDNA4 MI355X (gfx950) = 64 | Architecture Parameter Comparison Table · [hardware-comparison-cdna3-cdna4.md L11](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/common/hardware-specs/hardware-comparison-cdna3-cdna4.md?plain=1#L11) |
| <a id="v-2aeb214737a3"></a>LDS Read Bandwidth | CDNA4 MI355X (gfx950) = 256 bytes/clock | Architecture Parameter Comparison Table · [hardware-comparison-cdna3-cdna4.md L12](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/common/hardware-specs/hardware-comparison-cdna3-cdna4.md?plain=1#L12) |
| <a id="v-d78135d23385"></a>L1 Vector Cache | CDNA4 MI355X (gfx950) = 32 KB | Architecture Parameter Comparison Table · [hardware-comparison-cdna3-cdna4.md L13](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/common/hardware-specs/hardware-comparison-cdna3-cdna4.md?plain=1#L13) |
| <a id="v-42ddc215387f"></a>L2 Cache | CDNA4 MI355X (gfx950) = 32 MB (4/XCD) | Architecture Parameter Comparison Table · [hardware-comparison-cdna3-cdna4.md L14](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/common/hardware-specs/hardware-comparison-cdna3-cdna4.md?plain=1#L14) |
| <a id="v-0f7ff88c885e"></a>L3 Cache | CDNA4 MI355X (gfx950) = 256 MB | Architecture Parameter Comparison Table · [hardware-comparison-cdna3-cdna4.md L15](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/common/hardware-specs/hardware-comparison-cdna3-cdna4.md?plain=1#L15) |
| <a id="v-2680f51e7ba3"></a>VGPR File | CDNA4 MI355X (gfx950) = 512 KB | Architecture Parameter Comparison Table · [hardware-comparison-cdna3-cdna4.md L16](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/common/hardware-specs/hardware-comparison-cdna3-cdna4.md?plain=1#L16) |
| <a id="v-de2e7a5c9a81"></a>SGPR File | CDNA4 MI355X (gfx950) = 12.5 KB | Architecture Parameter Comparison Table · [hardware-comparison-cdna3-cdna4.md L17](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/common/hardware-specs/hardware-comparison-cdna3-cdna4.md?plain=1#L17) |

</details>

<a id="power-thermal"></a>

### 功耗、稳态和温度

**历史规格**

| 板型或原架构 | 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- | --- |
| <a id="v-11ab917f927a"></a>MI355X | Power Consumption | Value = 1400W max | MI355X (gfx950 / CDNA4) · [hardware_specs_mi355x.md L37](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna4/hardware-specs/hardware_specs_mi355x.md?plain=1#L37) |

<a id="roofline"></a>

### 计算访存比与脊点

**历史规格**

**MI355X**

| 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- |
| <a id="v-69bf40af1d2e"></a>Ridge Point (BF16) | Value = ~312.5 FLOPs/Byte dense; ~625 with structured sparsity FLOPs, Byte | MI355X (gfx950 / CDNA4) · [hardware_specs_mi355x.md L30](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna4/hardware-specs/hardware_specs_mi355x.md?plain=1#L30) |
| <a id="v-0c3d9544af74"></a>MI355X | BF16/FP16 Dense Matrix = 312.5；BF16/FP16 Sparse Matrix = 625；FP8 Dense Matrix = 625；FP32 = 19.7 | Ridge Points Calculation · [hardware_specs_mi355x.md L75](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna4/hardware-specs/hardware_specs_mi355x.md?plain=1#L75) |
| <a id="v-b69cb4576036"></a>BF16 Ridge Point | CDNA4 MI355X (gfx950) = ~312.5 dense / ~625 sparse | Architecture Parameter Comparison Table · [hardware-comparison-cdna3-cdna4.md L22](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/common/hardware-specs/hardware-comparison-cdna3-cdna4.md?plain=1#L22) |

<a id="roofline-model"></a>

### 软件使用的 roofline 分母

<details>
<summary>固定软件选型或实现条件</summary>

适用范围：AMD Instinct MI355X (gfx950, CDNA4, HBM3e)（库或项目条件）；工具内置 roofline 假设；对应版本、精度和稀疏条件须核。

| 参数或技术问题 | 值与原单位 | 证据 |
| --- | --- | --- |
| <a id="v-300230dc5350"></a>fp64 | 78.6 TFLOPS（原工具函数命名；整数原表另核 TOPS） | [compute_utilization.py L122](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/common/compute_utilization.py#L122) · [compute_utilization.py L122](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/resources/tools/compute_utilization.py#L122) |
| <a id="v-3491e6117029"></a>fp32 | 157.3 TFLOPS（原工具函数命名；整数原表另核 TOPS） | [compute_utilization.py L123](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/common/compute_utilization.py#L123) · [compute_utilization.py L123](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/resources/tools/compute_utilization.py#L123) |
| <a id="v-dfb07b6f1a4b"></a>fp16 | 5033.2 TFLOPS（原工具函数命名；整数原表另核 TOPS） | [compute_utilization.py L124](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/common/compute_utilization.py#L124) · [compute_utilization.py L124](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/resources/tools/compute_utilization.py#L124) |
| <a id="v-097c6eaef4a3"></a>bf16 | 5033.2 TFLOPS（原工具函数命名；整数原表另核 TOPS） | [compute_utilization.py L125](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/common/compute_utilization.py#L125) · [compute_utilization.py L125](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/resources/tools/compute_utilization.py#L125) |
| <a id="v-c93ec083d67f"></a>fp8 | 10066.4 TFLOPS（原工具函数命名；整数原表另核 TOPS） | [compute_utilization.py L126](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/common/compute_utilization.py#L126) · [compute_utilization.py L126](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/resources/tools/compute_utilization.py#L126) |
| <a id="v-f5027a43e8cc"></a>int8 | 10066.4 TFLOPS（原工具函数命名；整数原表另核 TOPS） | [compute_utilization.py L127](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/common/compute_utilization.py#L127) · [compute_utilization.py L127](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/resources/tools/compute_utilization.py#L127) |
| <a id="v-bfc2ab0b7442"></a>fp6 | 20132.6 TFLOPS（原工具函数命名；整数原表另核 TOPS） | [compute_utilization.py L128](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/common/compute_utilization.py#L128) · [compute_utilization.py L128](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/resources/tools/compute_utilization.py#L128) |
| <a id="v-8c8d7b01fbe6"></a>fp4 | 20132.6 TFLOPS（原工具函数命名；整数原表另核 TOPS） | [compute_utilization.py L129](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/common/compute_utilization.py#L129) · [compute_utilization.py L129](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/resources/tools/compute_utilization.py#L129) |
| <a id="v-72b3eed51aa1"></a>memory_bandwidth_tb_s | 8.0 TB/s | [compute_utilization.py L130](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/common/compute_utilization.py#L130) · [compute_utilization.py L130](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/resources/tools/compute_utilization.py#L130) |
| <a id="v-c0dc19d0e935"></a>num_units | 256 CU | [compute_utilization.py L131](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/common/compute_utilization.py#L131) · [compute_utilization.py L131](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/resources/tools/compute_utilization.py#L131) |
| <a id="v-66657beb97fd"></a>unit_type | CU | [compute_utilization.py L132](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/common/compute_utilization.py#L132) · [compute_utilization.py L132](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/resources/tools/compute_utilization.py#L132) |
| <a id="v-d46dee1f7d24"></a>description | AMD Instinct MI355X (gfx950, CDNA4, HBM3e) | [compute_utilization.py L133](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/common/compute_utilization.py#L133) · [compute_utilization.py L133](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/resources/tools/compute_utilization.py#L133) |

</details>

<a id="source-assumptions"></a>

### 资料中使用的设备假设

**固定软件选型或实现条件**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="v-dfe4d0aa529f"></a>LDS | 64KB；160KB | gfx942,gfx950（库或项目条件）；gfx942,gfx950 | [SKILL.md L67](https://github.com/ROCm/FlyDSL/blob/5cb28f6c9056389d6d32d98541618f5fd515d836/.claude/skills/gemm-optimization/SKILL.md?plain=1#L67) |
| <a id="v-54ad5893ffca"></a>LDS | gfx942 (CDNA3)=64 KB；gfx950 (CDNA4)=160 KB | LDS Architecture on CDNA4 (gfx950) / Key Differences from gfx942（库或项目条件）；LDS Architecture on CDNA4 (gfx950) / Key Differences from gfx942 | [SKILL.md L65](https://github.com/ROCm/FlyDSL/blob/5cb28f6c9056389d6d32d98541618f5fd515d836/.claude/skills/lds-optimization/SKILL.md?plain=1#L65) |
| <a id="v-5cd3b09e552f"></a>MFMA | gfx950 (CDNA4)=`DS_READ_B64_TR_B16/B8/B4`, `DS_READ_B96_TR_B6` B | LDS Architecture on CDNA4 (gfx950) / Key Differences from gfx942（库或项目条件）；LDS Architecture on CDNA4 (gfx950) / Key Differences from gfx942 | [SKILL.md L71](https://github.com/ROCm/FlyDSL/blob/5cb28f6c9056389d6d32d98541618f5fd515d836/.claude/skills/lds-optimization/SKILL.md?plain=1#L71) |
| <a id="v-348bb3fa1600"></a>LDS | 64 KB；160 KB | gfx942,gfx950（库或项目条件）；gfx942,gfx950 | [SKILL.md L340](https://github.com/ROCm/FlyDSL/blob/5cb28f6c9056389d6d32d98541618f5fd515d836/.claude/skills/lds-optimization/SKILL.md?plain=1#L340) |
| <a id="v-05054a631903"></a>LDS | Padding=gfx942: 64 KB, gfx950: 160 KB | gfx942,gfx950（库或项目条件）；gfx942,gfx950 | [SKILL.md L350](https://github.com/ROCm/FlyDSL/blob/5cb28f6c9056389d6d32d98541618f5fd515d836/.claude/skills/lds-optimization/SKILL.md?plain=1#L350) |
| <a id="v-3b996fa16236"></a>LDS | 160 KB | gfx950（库或项目条件）；gfx950 | [SKILL.md L353](https://github.com/ROCm/FlyDSL/blob/5cb28f6c9056389d6d32d98541618f5fd515d836/.claude/skills/lds-optimization/SKILL.md?plain=1#L353) |
| <a id="v-f1de06f1afee"></a>MFMA, LDS | Constraint=GPU arch must be **gfx950 (MI350)** today；Why=opus uses gfx950-only intrinsics (MFMA-32x32x16, ds_read_b64_t b | MI350,gfx942,gfx950（库或项目条件）；MI350,gfx942,gfx950 | [README.md L69](https://github.com/ROCm/aiter/blob/6d0304e8ce88bddef4ec875bdd844804fd631089/aiter/ops/opus/README.md?plain=1#L69) |
| <a id="v-35c67675ea97"></a>LDS | 160 KiB | gfx950（库或项目条件）；gfx950 | [opus_gemm_traits_a16w16_gfx950.cuh L263](https://github.com/ROCm/aiter/blob/6d0304e8ce88bddef4ec875bdd844804fd631089/csrc/opus_gemm/include/gfx950/opus_gemm_traits_a16w16_gfx950.cuh#L263) |

<a id="tensor-core"></a>

### 矩阵计算与乘加

**历史规格**

**MI355X**

| 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- |
| <a id="v-c2da22608f6f"></a>Peak Compute (BF16/FP16 Matrix) | Value = 2.5 PFLOPS dense; 5 PFLOPS with structured sparsity | MI355X (gfx950 / CDNA4) · [hardware_specs_mi355x.md L17](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna4/hardware-specs/hardware_specs_mi355x.md?plain=1#L17) |
| <a id="v-dbd17534b09a"></a>Peak Compute (OCP FP8 Matrix) | Value = 5 PFLOPS dense; 10.1 PFLOPS with structured sparsity | MI355X (gfx950 / CDNA4) · [hardware_specs_mi355x.md L18](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna4/hardware-specs/hardware_specs_mi355x.md?plain=1#L18) |
| <a id="v-23209194f639"></a>Peak Compute (INT8 Matrix) | Value = 5 POPS dense; 10.1 POPS with structured sparsity | MI355X (gfx950 / CDNA4) · [hardware_specs_mi355x.md L19](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna4/hardware-specs/hardware_specs_mi355x.md?plain=1#L19) |
| <a id="v-365ad94fa25f"></a>Peak Compute (FP16 non-Matrix) | Value = 157.3 TFLOPS | MI355X (gfx950 / CDNA4) · [hardware_specs_mi355x.md L23](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna4/hardware-specs/hardware_specs_mi355x.md?plain=1#L23) |
| <a id="v-2ece51469840"></a>MFMA Max K | CDNA4 MI355X (gfx950) = 128 (FP8) | Architecture Parameter Comparison Table · [hardware-comparison-cdna3-cdna4.md L19](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/common/hardware-specs/hardware-comparison-cdna3-cdna4.md?plain=1#L19) |
| <a id="v-24b94452bff7"></a>BF16 vs FP16 Performance | CDNA4 MI355X (gfx950) = BF16 is faster | Architecture Parameter Comparison Table · [hardware-comparison-cdna3-cdna4.md L23](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/common/hardware-specs/hardware-comparison-cdna3-cdna4.md?plain=1#L23) |

**历史字段**

mi355x；arch=cdna4; sm_arch=None; cc=None

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="v-a077e11fe729"></a>bf16 dense | 2500.0 TFLOPS | dtype=bf16; raw engine=tensor-core; provenance=architecture-analysis | [mi355x.json L20](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/amd/cdna4/mi355x.json#L20-L20) |
| <a id="v-00f065711f6a"></a>bf16 sparse_2to4 | 5000 TFLOPS | dtype=bf16; raw engine=tensor-core; provenance=architecture-analysis | [mi355x.json L22](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/amd/cdna4/mi355x.json#L22-L22) |
| <a id="v-64b2db4c23ca"></a>fp8 dense | 5000 TFLOPS | dtype=fp8; raw engine=tensor-core; provenance=architecture-analysis | [mi355x.json L28](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/amd/cdna4/mi355x.json#L28-L28) |
| <a id="v-3cba0029765b"></a>fp8 sparse_2to4 | 10100.0 TFLOPS | dtype=fp8; raw engine=tensor-core; provenance=architecture-analysis | [mi355x.json L30](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/amd/cdna4/mi355x.json#L30-L30) |
| <a id="v-80f6e345ee77"></a>int8 dense | 5000 TOPS | dtype=int8; raw engine=tensor-core; provenance=architecture-analysis | [mi355x.json L36](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/amd/cdna4/mi355x.json#L36-L36) |
| <a id="v-df0812e24d47"></a>int8 sparse_2to4 | 10100.0 TOPS | dtype=int8; raw engine=tensor-core; provenance=architecture-analysis | [mi355x.json L38](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/amd/cdna4/mi355x.json#L38-L38) |
| <a id="v-3eb3dd42a8be"></a>fp16 dense | 157.3 TFLOPS | dtype=fp16; raw engine=tensor-core; provenance=architecture-analysis | [mi355x.json L65](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/amd/cdna4/mi355x.json#L65-L65) |

<a id="gfx950-xor-column"></a>

## CDNA4 教程中的行相关 XOR 如何还原列号？

对同一 row，pair=(row>>1)&7、perm=pair XOR (((pair>>1) XOR (pair>>2))&1)，mask=perm<<4。设 row=2，则 mask=16，col=48 映射为 32；对该 row 再异或一次 16 即恢复 48。16×128 tile 的这个换址公式可复算；要断言无冲突仍需 wave 内地址、指令宽度及实际 bank 组织。 [旧章原位置](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna4/ref-docs/cdna4-fp8-gemm-optimization.md?plain=1#L119-L130)

<a id="historic-gqa-platform"></a>

## CDNA4 的 GQA D256 报告使用了哪种硬件和参考？

作者章首页写 MI355X/gfx950、256 CU、8 XCD、160 KB LDS/CU、8 TB/s HBM、2.5 PFLOP/s dense BF16 Matrix，以 aiter CK 的 flash_attn_varlen_func（BlockFmhaPipelineQRKSVS）为基线。数字属于这份 2026-04-28 环境描述；它没有给此投影的独立计数器样本或工具生产版本。

[cdna4-flash-attention-gqa-d256.md L1](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna4/ref-docs/flydsl/cdna4-flash-attention-gqa-d256.md?plain=1#L1-L11)

<a id="archived-method-449"></a>

## Core Optimization Workflow 的原测法适用于什么范围？

旧指南按总工作量/最小读写字节先做 roofline，再从原 trace 的单个 kernel 或 ISA 段检查地址、等待和占用，最后在固定 shape/精度下做参考数值与计时回归。compute_utilization 的模型只给上界，表内的 profiling 脚本/CLI 是步骤，不能替代运行产物。 固定原节为 Core Optimization Workflow。 其具名工具、选项或计数包括 rocprofv3。

[optimization-guide.md L32](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna4/kernel-opt/gluon/optimization-guide.md?plain=1#L32-L72)

<a id="archived-method-453"></a>

## Step 1: Bottleneck Analysis and Utilization Evaluation (Roofline Model) 的原测法适用于什么范围？

先固定输入规模与原精度，以算法有效 FLOP/字节计算算术强度，与同卡峰值算力/带宽之比比较；再看并行工作块相对实际 CU/SM 数、每组共享/LDS 与寄存器、是否只剩下填不满一波的工作量。上下界是推导，不能用单个指令计数断定整卡饱和。重复实验应对齐同一计时边界。 固定原节为 Step 1: Bottleneck Analysis and Utilization Evaluation (Roofline Model)。 其具名工具、选项或计数包括 ------, ---------, -----, -------------------, -----------------, --------------------------, --wrapper-name, --setup-name, ----------, ------------, ----------------------, ---, ---------------------, --gpu, --dtype, --flops-expr, --bytes-expr, --time-ms, --grid-blocks。

[optimization-guide.md L104](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna4/kernel-opt/gluon/optimization-guide.md?plain=1#L104-L243)

<a id="archived-method-454"></a>

## Step 2: Instruction-Level Profile Analysis 的原测法适用于什么范围？

先从 trace 中按设备与 dispatch/launch 确定单一 kernel，取该范围的指令位置、stall 分类及对应资源。原指南的命令是采集方法；相同源码行可映到多条 ISA，HIT、LATENCY、STALL 和 stall 原因必须保留各自分母。没有报告或指令序列时只能按操作类型提出下一次采集。 固定原节为 Step 2: Instruction-Level Profile Analysis。 其具名工具、选项或计数包括 rocprofv3, --stats, --att, --att-library-path, rocprof, --pmc, SQ_LDS_BANK_CONFLICT, SQ_INSTS_VMEM_RD, SQ_INSTS_VMEM_WR, ------------------------, ----------------, ----------------------------。

[optimization-guide.md L244](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna4/kernel-opt/gluon/optimization-guide.md?plain=1#L244-L293)

<a id="archived-method-458"></a>

## Validation And Inspection Guidance 的原测法适用于什么范围？

旧指南按总工作量/最小读写字节先做 roofline，再从原 trace 的单个 kernel 或 ISA 段检查地址、等待和占用，最后在固定 shape/精度下做参考数值与计时回归。compute_utilization 的模型只给上界，表内的 profiling 脚本/CLI 是步骤，不能替代运行产物。 固定原节为 Validation And Inspection Guidance。 其具名工具、选项或计数包括 ------, ----------, rocprofv3, ---。

[optimization-guide.md L331](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna4/kernel-opt/gluon/optimization-guide.md?plain=1#L331-L345)

<a id="historic-limits-hardware-specs-mi355x"></a>

## 哪些 gfx950 条件属于硬件，哪些属于编译器？

容量/银行数按该卡 LDS 资源表核。旧文给 CDNA4 160 KB/64 banks，对比 CDNA3 64 KB/32 banks。峰值 dense 与稀疏要用各自条件；dense BF16 转折约 312.5 FLOP/B。in-thread transpose 与 kpack=1 是历史 Triton/Gluon lowering 说法，DotOperandLayout 与 gl.amd.cdna4.mfma 示例属于该前端，不能据此断言芯片没有转置能力。

[旧章及其证据等级](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna4/hardware-specs/hardware_specs_mi355x.md?plain=1#L1-L86)

<a id="historic-quantitative-headings"></a>

## 旧标题里的速度、百分比和资源如何回到同一次比较？

下列历史标题包含独立数字、分母或容易误读的结论。保留原作者的版本标签和单位，回同节的测试输入、正确性与对照方法解释。

<details>
<summary>optimization-guide</summary>

载明 MI355X/gfx950 的作者配置或优化阈值。保留工作负载与比较器，Triton/FlyDSL/Gluon 本身沿前端边界；百分比不作卡规格。

| 旧章所述的改动或数值 | 固定章节 |
| --- | --- |
| <a id="old-heading-03929d343d51e3"></a>When utilization reaches 90% or no further optimization is possible | [L316](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna4/kernel-opt/gluon/optimization-guide.md?plain=1#L316-L321) |

</details>

<details>
<summary>flash-attn-d256-pitfalls</summary>

载明 MI355X/gfx950 的作者配置或优化阈值。保留工作负载与比较器，Triton/FlyDSL/Gluon 本身沿前端边界；百分比不作卡规格。

| 旧章所述的改动或数值 | 固定章节 |
| --- | --- |
| <a id="old-heading-158fcb4ba4447c"></a>5. K DMA placement affects performance by 7-11% | [L66](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna4/pitfalls/flydsl/flash-attn-d256-pitfalls.md?plain=1#L66-L71) |

</details>

<details>
<summary>cdna4-chunk-gdn</summary>

载明 MI355X/gfx950 的作者配置或优化阈值。保留工作负载与比较器，Triton/FlyDSL/Gluon 本身沿前端边界；百分比不作卡规格。

| 旧章所述的改动或数值 | 固定章节 |
| --- | --- |
| <a id="old-heading-844a10b8cd39b8"></a>Core Technique 1: LLVM O=3 Monkey-Patch (42% Speedup) | [L124](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna4/ref-docs/flydsl/cdna4-chunk-gdn.md?plain=1#L124-L129) |
| <a id="old-heading-35c3584587831f"></a>Core Technique 3: 4-LDS Double Buffering + Barrier 3 Removal (30% Speedup) | [L172](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna4/ref-docs/flydsl/cdna4-chunk-gdn.md?plain=1#L172-L177) |

</details>

<details>
<summary>cdna4-flash-attention-gqa-d256</summary>

载明 MI355X/gfx950 的作者配置或优化阈值。保留工作负载与比较器，Triton/FlyDSL/Gluon 本身沿前端边界；百分比不作卡规格。

| 旧章所述的改动或数值 | 固定章节 |
| --- | --- |
| <a id="old-heading-82d413da0b66f6"></a>Final Results: 10-15% faster than aiter CK | [L25](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna4/ref-docs/flydsl/cdna4-flash-attention-gqa-d256.md?plain=1#L25-L30) |
| <a id="old-heading-4d9e35f0c304bb"></a>1. K DMA after GEMM1 (+7-11%) | [L54](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna4/ref-docs/flydsl/cdna4-flash-attention-gqa-d256.md?plain=1#L54-L59) |
| <a id="old-heading-094be1cde5c928"></a>2. V Double-Buffering (+1%) | [L78](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna4/ref-docs/flydsl/cdna4-flash-attention-gqa-d256.md?plain=1#L78-L83) |
| <a id="old-heading-d3115ea8945e49"></a>3. Tile-Grouped Block Ordering for L3 KV Reuse (+3-5%) | [L86](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna4/ref-docs/flydsl/cdna4-flash-attention-gqa-d256.md?plain=1#L86-L91) |
| <a id="old-heading-1626877d9e02e3"></a>PMC Counters (shape 0, 22.7ms) | [L153](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna4/ref-docs/flydsl/cdna4-flash-attention-gqa-d256.md?plain=1#L153-L158) |

</details>

<details>
<summary>common_optimizations</summary>

载明 MI355X/gfx950 的作者配置或优化阈值。保留工作负载与比较器，Triton/FlyDSL/Gluon 本身沿前端边界；百分比不作卡规格。

| 旧章所述的改动或数值 | 固定章节 |
| --- | --- |
| <a id="old-heading-59b7665ff3acd9"></a>⭐ Narrow Tile ds_write_b16 Fix (Measured +6-13%) | [L117](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/amd/cdna4/ref-docs/gluon/common_optimizations.md?plain=1#L117-L122) |

</details>
