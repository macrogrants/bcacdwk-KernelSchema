# A100-SXM-80GB 硬件与适用口径

先选 80 GB SXM 的原卡列，再查看精度、Tensor Core 稀疏性和带宽。调度器为其他 target tag 设置的共享内存、线程数和寄存器只对该软件版本生效。 [Wiki 入口](../../README.md)

<a id="compute"></a>

### 执行单元与算术精度

**历史规格**

**A100-SXM-80GB**

| 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- |
| <a id="v-7e8460c211bc"></a>FP64 (CUDA Core) | Dense peak = 9.7 TFLOPS；With sparsity = 原列 — | NVIDIA A100 SXM 80 GB (Ampere / sm_80) · [hardware_specs_ampere.md L13](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/ampere/hardware-specs/hardware_specs_ampere.md?plain=1#L13) |
| <a id="v-39b678bd960b"></a>FP64 (Tensor Core) | Dense peak = 19.5 TFLOPS；With sparsity = 原列 — | NVIDIA A100 SXM 80 GB (Ampere / sm_80) · [hardware_specs_ampere.md L14](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/ampere/hardware-specs/hardware_specs_ampere.md?plain=1#L14) |

**历史字段**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="v-88b1a24dc1aa"></a>fp64 dense | 9.7 TFLOPS | ampere；arch=ampere; sm_arch=sm_80; cc=8.0; dtype=fp64; raw engine=cuda-core; provenance=architecture-analysis | [ampere.json L20](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/ampere/ampere.json#L20-L20) |
| <a id="v-2176639444fc"></a>fp64 dense | 19.5 TFLOPS | ampere；arch=ampere; sm_arch=sm_80; cc=8.0; dtype=fp64; raw engine=tensor-core; provenance=architecture-analysis | [ampere.json L27](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/ampere/ampere.json#L27-L27) |

<a id="execution-limits"></a>

### 执行资源与启动上限

**固定实验或项目说明**

原件：[hadamard_roofline_analysis.md L48](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/hadamard_roofline_analysis.md?plain=1#L48)

原卡、方法及输入：A100 80GB SXM · 作者 roofline 模型；decimal bandwidth，SMEM 局部 roof=128 B/clk/SM · L26–53；保留 · 模型输入或推算；非本表实测。

| 原操作、字段或问题 | 数值、原单位或判断 |
| --- | --- |
| <a id="v-ffb2c1f0689f"></a>SMs | 108 SM count |
| <a id="v-a85511e00032"></a>clock | 1.41 GHz |
| <a id="v-cce328f43de8"></a>GMEM BW | 2.039 TB/s |
| <a id="v-e0e03f2cea16"></a>GMEM B/clk/SM | 13.39 B/clk/SM |

**历史规格**

**A100-SXM-80GB** · NVIDIA A100 SXM 80 GB (Ampere / sm_80) / Memory and execution resources

| 参数 | 值与原单位 | 出处 |
| --- | --- | --- |
| <a id="v-8ec7286ca6f0"></a>Streaming Multiprocessors | Value = 108 | [hardware_specs_ampere.md L25](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/ampere/hardware-specs/hardware_specs_ampere.md?plain=1#L25) |
| <a id="v-7a3c62edc561"></a>CUDA cores | Value = 6,912 | [hardware_specs_ampere.md L26](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/ampere/hardware-specs/hardware_specs_ampere.md?plain=1#L26) |
| <a id="v-969e0bbea8b8"></a>Third-generation Tensor Cores | Value = 432 | [hardware_specs_ampere.md L27](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/ampere/hardware-specs/hardware_specs_ampere.md?plain=1#L27) |

**历史字段**

适用范围：ampere；arch=ampere; sm_arch=sm_80; cc=8.0

| 参数或技术问题 | 值与原单位 | 证据 |
| --- | --- | --- |
| <a id="v-59bad719f9d1"></a>summary | This page uses NVIDIA's published A100 80 GB SXM figures. Values in the "With sparsity" column assume NVIDIA's documented structured sparsity mode; use the dense column for ordinary kernels. | [ampere.json L14](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/ampere/ampere.json#L14-L14) |
| <a id="v-7962317e86b3"></a>usage_notes | utilization = measured throughput / the peak that matches the kernel's dominant compute type. | [ampere.json L62](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/ampere/ampere.json#L62-L62) |
| <a id="v-0f4ef5d47236"></a>usage_notes | Values are architecture-analysis: verify against cudaDeviceProp or the vendor tool on the deployed GPU before hard-coding launch geometry. | [ampere.json L63](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/ampere/ampere.json#L63-L63) |

<a id="identity"></a>

### 芯片与实例身份

**历史规格**

| 板型或原架构 | 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- | --- |
| <a id="v-301a70a85db5"></a>A100-SXM-80GB | Compute capability | Value = 8.0 (sm_80) | NVIDIA A100 SXM 80 GB (Ampere / sm_80) / Memory and execution resources · [hardware_specs_ampere.md L31](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/ampere/hardware-specs/hardware_specs_ampere.md?plain=1#L31) |

**历史记录的架构与指令适用范围**

| 具名对象 | 原声明的供应商、架构或产品 | 准入条件 | 来源 |
| --- | --- | --- | --- |
| <a id="v-cda98b701239"></a>`ampere` | nvidia / ampere / sm_80 / 8.0 | 原记录未给 product | [ampere.json L7](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/ampere/ampere.json#L7-L7) |

<a id="library-capacity"></a>

### 库按计算能力选用的容量

<details>
<summary>固定软件选型或实现条件</summary>

CUTLASS `SharedMemPerCC` 的 CC 选型表。CUTLASS 或内嵌库选型表；相应版本的可用量。逐行是否扣除 driver 预留以源码注释为准。

| CC | 库中可用量 | 固定代码 |
| --- | --- | --- |
| <a id="v-d47fde7119d5"></a>70 | 96 KB as documented | [library.py L1204](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/library.py#L1204) · [cutlass_library.py L976](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/cutlass_library.py#L976) · [library.py L1102](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/library.py#L1102) · [library.py L1180](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/library.py#L1180) · [library.py L1204](https://github.com/NVIDIA/cutlass/blob/39b352fa9341cd39e5e0fa90721e6f09c751c8ff/python/cutlass_library/library.py#L1204) · [library.py L1204](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/library.py#L1204) · [library.py L1204](https://github.com/NVIDIA/cutlass/blob/982748aa7356fa838c2ea4994ddcb0b2a4b4cefa/python/cutlass_library/library.py#L1204) · [library.py L1180](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/library.py#L1180) · [library.py L1204](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/library.py#L1204) · [library.py L1023](https://github.com/NVIDIA/cutlass/blob/b2dd65dc864e09688245b316ac46c4a6cd07e15c/python/cutlass_library/library.py#L1023) · [library.py L851](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/library.py#L851) · [library.py L471](https://github.com/NVIDIA/cutlass/blob/cc85b64cf676c45f98a17e3a47c0aafcf817f088/tools/library/scripts/library.py#L471) · [library.py L471](https://github.com/NVIDIA/cutlass/blob/cc85b64cf676c45f98a17e3a47c0aafcf817f088/tools/library/scripts/pycutlass/src/pycutlass/library.py#L471) · [library.py L384](https://github.com/NVIDIA/cutlass/blob/e0aaa3c3b38db9a89c31f04fef91e92123ad5e2e/python/cutlass/backend/library.py#L384) · [library.py L568](https://github.com/NVIDIA/cutlass/blob/e0aaa3c3b38db9a89c31f04fef91e92123ad5e2e/tools/library/scripts/library.py#L568) |
| <a id="v-49040042ab70"></a>72 | 96 KB as documented | [library.py L1205](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/library.py#L1205) · [cutlass_library.py L977](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/cutlass_library.py#L977) · [library.py L1103](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/library.py#L1103) · [library.py L1181](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/library.py#L1181) · [library.py L1205](https://github.com/NVIDIA/cutlass/blob/39b352fa9341cd39e5e0fa90721e6f09c751c8ff/python/cutlass_library/library.py#L1205) · [library.py L1205](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/library.py#L1205) · [library.py L1205](https://github.com/NVIDIA/cutlass/blob/982748aa7356fa838c2ea4994ddcb0b2a4b4cefa/python/cutlass_library/library.py#L1205) · [library.py L1181](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/library.py#L1181) · [library.py L1205](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/library.py#L1205) · [library.py L1024](https://github.com/NVIDIA/cutlass/blob/b2dd65dc864e09688245b316ac46c4a6cd07e15c/python/cutlass_library/library.py#L1024) · [library.py L852](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/library.py#L852) · [library.py L472](https://github.com/NVIDIA/cutlass/blob/cc85b64cf676c45f98a17e3a47c0aafcf817f088/tools/library/scripts/library.py#L472) · [library.py L472](https://github.com/NVIDIA/cutlass/blob/cc85b64cf676c45f98a17e3a47c0aafcf817f088/tools/library/scripts/pycutlass/src/pycutlass/library.py#L472) · [library.py L385](https://github.com/NVIDIA/cutlass/blob/e0aaa3c3b38db9a89c31f04fef91e92123ad5e2e/python/cutlass/backend/library.py#L385) · [library.py L569](https://github.com/NVIDIA/cutlass/blob/e0aaa3c3b38db9a89c31f04fef91e92123ad5e2e/tools/library/scripts/library.py#L569) |
| <a id="v-71b2c1feb8c6"></a>75 | 64 KB as documented | [library.py L1206](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/library.py#L1206) · [cutlass_library.py L978](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/cutlass_library.py#L978) · [library.py L1104](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/library.py#L1104) · [library.py L1182](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/library.py#L1182) · [library.py L1206](https://github.com/NVIDIA/cutlass/blob/39b352fa9341cd39e5e0fa90721e6f09c751c8ff/python/cutlass_library/library.py#L1206) · [library.py L1206](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/library.py#L1206) · [library.py L1206](https://github.com/NVIDIA/cutlass/blob/982748aa7356fa838c2ea4994ddcb0b2a4b4cefa/python/cutlass_library/library.py#L1206) · [library.py L1182](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/library.py#L1182) · [library.py L1206](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/library.py#L1206) · [library.py L1025](https://github.com/NVIDIA/cutlass/blob/b2dd65dc864e09688245b316ac46c4a6cd07e15c/python/cutlass_library/library.py#L1025) · [library.py L853](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/library.py#L853) · [library.py L473](https://github.com/NVIDIA/cutlass/blob/cc85b64cf676c45f98a17e3a47c0aafcf817f088/tools/library/scripts/library.py#L473) · [library.py L473](https://github.com/NVIDIA/cutlass/blob/cc85b64cf676c45f98a17e3a47c0aafcf817f088/tools/library/scripts/pycutlass/src/pycutlass/library.py#L473) · [library.py L386](https://github.com/NVIDIA/cutlass/blob/e0aaa3c3b38db9a89c31f04fef91e92123ad5e2e/python/cutlass/backend/library.py#L386) · [library.py L570](https://github.com/NVIDIA/cutlass/blob/e0aaa3c3b38db9a89c31f04fef91e92123ad5e2e/tools/library/scripts/library.py#L570) |
| <a id="v-2a08e7e0f75e"></a>80 | 163 KB as documented | [library.py L1207](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/library.py#L1207) · [cutlass_library.py L979](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/cutlass_library.py#L979) · [library.py L1105](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/library.py#L1105) · [library.py L1183](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/library.py#L1183) · [library.py L1207](https://github.com/NVIDIA/cutlass/blob/39b352fa9341cd39e5e0fa90721e6f09c751c8ff/python/cutlass_library/library.py#L1207) · [library.py L1207](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/library.py#L1207) · [library.py L1207](https://github.com/NVIDIA/cutlass/blob/982748aa7356fa838c2ea4994ddcb0b2a4b4cefa/python/cutlass_library/library.py#L1207) · [library.py L1183](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/library.py#L1183) · [library.py L1207](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/library.py#L1207) · [library.py L1026](https://github.com/NVIDIA/cutlass/blob/b2dd65dc864e09688245b316ac46c4a6cd07e15c/python/cutlass_library/library.py#L1026) · [library.py L854](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/library.py#L854) · [library.py L571](https://github.com/NVIDIA/cutlass/blob/e0aaa3c3b38db9a89c31f04fef91e92123ad5e2e/tools/library/scripts/library.py#L571) |
| <a id="v-95d5409aa103"></a>86 | 99 KB as documented | [library.py L1208](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/library.py#L1208) · [cutlass_library.py L980](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/cutlass_library.py#L980) · [library.py L1106](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/library.py#L1106) · [library.py L1184](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/library.py#L1184) · [library.py L1208](https://github.com/NVIDIA/cutlass/blob/39b352fa9341cd39e5e0fa90721e6f09c751c8ff/python/cutlass_library/library.py#L1208) · [library.py L1208](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/library.py#L1208) · [library.py L1208](https://github.com/NVIDIA/cutlass/blob/982748aa7356fa838c2ea4994ddcb0b2a4b4cefa/python/cutlass_library/library.py#L1208) · [library.py L1184](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/library.py#L1184) · [library.py L1208](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/library.py#L1208) · [library.py L1027](https://github.com/NVIDIA/cutlass/blob/b2dd65dc864e09688245b316ac46c4a6cd07e15c/python/cutlass_library/library.py#L1027) · [library.py L855](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/library.py#L855) · [library.py L572](https://github.com/NVIDIA/cutlass/blob/e0aaa3c3b38db9a89c31f04fef91e92123ad5e2e/tools/library/scripts/library.py#L572) |
| <a id="v-8d28bf30d561"></a>87 | 163 KB as documented | [library.py L1209](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/library.py#L1209) · [cutlass_library.py L981](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/cutlass_library.py#L981) · [library.py L1107](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/library.py#L1107) · [library.py L1185](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/library.py#L1185) · [library.py L1209](https://github.com/NVIDIA/cutlass/blob/39b352fa9341cd39e5e0fa90721e6f09c751c8ff/python/cutlass_library/library.py#L1209) · [library.py L1209](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/library.py#L1209) · [library.py L1209](https://github.com/NVIDIA/cutlass/blob/982748aa7356fa838c2ea4994ddcb0b2a4b4cefa/python/cutlass_library/library.py#L1209) · [library.py L1185](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/library.py#L1185) · [library.py L1209](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/library.py#L1209) · [library.py L1028](https://github.com/NVIDIA/cutlass/blob/b2dd65dc864e09688245b316ac46c4a6cd07e15c/python/cutlass_library/library.py#L1028) · [library.py L856](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/library.py#L856) · [library.py L573](https://github.com/NVIDIA/cutlass/blob/e0aaa3c3b38db9a89c31f04fef91e92123ad5e2e/tools/library/scripts/library.py#L573) |
| <a id="v-06a2a91d734a"></a>89 | 99 KB as documented | [library.py L1210](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/library.py#L1210) · [cutlass_library.py L982](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/cutlass_library.py#L982) · [library.py L1108](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/library.py#L1108) · [library.py L1186](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/library.py#L1186) · [library.py L1210](https://github.com/NVIDIA/cutlass/blob/39b352fa9341cd39e5e0fa90721e6f09c751c8ff/python/cutlass_library/library.py#L1210) · [library.py L1210](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/library.py#L1210) · [library.py L1210](https://github.com/NVIDIA/cutlass/blob/982748aa7356fa838c2ea4994ddcb0b2a4b4cefa/python/cutlass_library/library.py#L1210) · [library.py L1186](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/library.py#L1186) · [library.py L1210](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/library.py#L1210) · [library.py L1029](https://github.com/NVIDIA/cutlass/blob/b2dd65dc864e09688245b316ac46c4a6cd07e15c/python/cutlass_library/library.py#L1029) · [library.py L857](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/library.py#L857) · [library.py L574](https://github.com/NVIDIA/cutlass/blob/e0aaa3c3b38db9a89c31f04fef91e92123ad5e2e/tools/library/scripts/library.py#L574) |
| <a id="v-a75f987a7359"></a>80 | 160 KB as documented | [library.py L474](https://github.com/NVIDIA/cutlass/blob/cc85b64cf676c45f98a17e3a47c0aafcf817f088/tools/library/scripts/library.py#L474) · [library.py L474](https://github.com/NVIDIA/cutlass/blob/cc85b64cf676c45f98a17e3a47c0aafcf817f088/tools/library/scripts/pycutlass/src/pycutlass/library.py#L474) · [library.py L387](https://github.com/NVIDIA/cutlass/blob/e0aaa3c3b38db9a89c31f04fef91e92123ad5e2e/python/cutlass/backend/library.py#L387) |
| <a id="v-3bee09334fb6"></a>86 | 100 KB as documented | [library.py L475](https://github.com/NVIDIA/cutlass/blob/cc85b64cf676c45f98a17e3a47c0aafcf817f088/tools/library/scripts/library.py#L475) · [library.py L475](https://github.com/NVIDIA/cutlass/blob/cc85b64cf676c45f98a17e3a47c0aafcf817f088/tools/library/scripts/pycutlass/src/pycutlass/library.py#L475) · [library.py L388](https://github.com/NVIDIA/cutlass/blob/e0aaa3c3b38db9a89c31f04fef91e92123ad5e2e/python/cutlass/backend/library.py#L388) |
| <a id="v-a711270f4e6b"></a>87 | 160 KB as documented | [library.py L476](https://github.com/NVIDIA/cutlass/blob/cc85b64cf676c45f98a17e3a47c0aafcf817f088/tools/library/scripts/library.py#L476) · [library.py L476](https://github.com/NVIDIA/cutlass/blob/cc85b64cf676c45f98a17e3a47c0aafcf817f088/tools/library/scripts/pycutlass/src/pycutlass/library.py#L476) · [library.py L389](https://github.com/NVIDIA/cutlass/blob/e0aaa3c3b38db9a89c31f04fef91e92123ad5e2e/python/cutlass/backend/library.py#L389) |
| <a id="v-6b8245f68040"></a>89 | 100 KB as documented | [library.py L390](https://github.com/NVIDIA/cutlass/blob/e0aaa3c3b38db9a89c31f04fef91e92123ad5e2e/python/cutlass/backend/library.py#L390) |

</details>

<a id="memory"></a>

### 显存与带宽

**历史规格**

**A100-SXM-80GB**

| 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- |
| <a id="v-cbcb1579ed7d"></a>VRAM | Value = 80 GB HBM2e | NVIDIA A100 SXM 80 GB (Ampere / sm_80) / Memory and execution resources · [hardware_specs_ampere.md L23](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/ampere/hardware-specs/hardware_specs_ampere.md?plain=1#L23) |
| <a id="v-89a6869cf4a1"></a>Memory bandwidth | Value = 2,039 GB/s | NVIDIA A100 SXM 80 GB (Ampere / sm_80) / Memory and execution resources · [hardware_specs_ampere.md L24](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/ampere/hardware-specs/hardware_specs_ampere.md?plain=1#L24) |

<a id="on-chip-memory"></a>

### 片上存储

**固定实验或项目说明**

| 原操作、字段或问题 | 数值、原单位或判断 | 原卡、方法及输入 | 原件 |
| --- | --- | --- | --- |
| <a id="v-dffeefa28b56"></a>aggregate SMEM BW | 19.49 TB/s | A100 80GB SXM · 作者 roofline 模型；decimal bandwidth，SMEM 局部 roof=128 B/clk/SM · L26–53；保留 · 模型输入或推算；非本表实测 | [hadamard_roofline_analysis.md L48](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/hadamard_roofline_analysis.md?plain=1#L48) |
| <a id="v-ba8c658d539a"></a>SMEM / GMEM | 9.56x × | A100 80GB SXM · 作者 roofline 模型；decimal bandwidth，SMEM 局部 roof=128 B/clk/SM · L26–53；保留 · 模型输入或推算；非本表实测 | [hadamard_roofline_analysis.md L48](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/hadamard_roofline_analysis.md?plain=1#L48) |

**历史规格**

**A100-SXM-80GB**

| 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- |
| <a id="v-ef144f8c8253"></a>L2 cache | Value = 40 MB | NVIDIA A100 SXM 80 GB (Ampere / sm_80) / Memory and execution resources · [hardware_specs_ampere.md L28](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/ampere/hardware-specs/hardware_specs_ampere.md?plain=1#L28) |
| <a id="v-c4d736bea393"></a>Configurable shared memory per SM | Value = Up to 164 KB | NVIDIA A100 SXM 80 GB (Ampere / sm_80) / Memory and execution resources · [hardware_specs_ampere.md L29](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/ampere/hardware-specs/hardware_specs_ampere.md?plain=1#L29) |

<a id="power-thermal"></a>

### 功耗、稳态和温度

**历史规格**

| 板型或原架构 | 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- | --- |
| <a id="v-9261373ff20e"></a>A100-SXM-80GB | SXM TDP | Value = 400 W | NVIDIA A100 SXM 80 GB (Ampere / sm_80) / Memory and execution resources · [hardware_specs_ampere.md L30](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/ampere/hardware-specs/hardware_specs_ampere.md?plain=1#L30) |

<a id="roofline"></a>

### 计算访存比与脊点

**历史规格**

**A100-SXM-80GB** · Dense Roofline Ridge Points

| 参数 | 值与原单位 | 出处 |
| --- | --- | --- |
| <a id="v-696f8adca1ec"></a>FP16 | BF16 Tensor / Calculation = 312 / 2.039；BF16 Tensor / Ridge point = ~153 FLOPs/Byte FLOPs, Byte | [hardware_specs_ampere.md L37](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/ampere/hardware-specs/hardware_specs_ampere.md?plain=1#L37) |
| <a id="v-1c90d3b8dac6"></a>TF32 Tensor | Calculation = 156 / 2.039；Ridge point = ~77 FLOPs/Byte FLOPs, Byte | [hardware_specs_ampere.md L38](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/ampere/hardware-specs/hardware_specs_ampere.md?plain=1#L38) |
| <a id="v-d1c3efa5020f"></a>FP64 Tensor | Calculation = 19.5 / 2.039；Ridge point = ~9.6 FLOPs/Byte FLOPs, Byte | [hardware_specs_ampere.md L39](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/ampere/hardware-specs/hardware_specs_ampere.md?plain=1#L39) |
| <a id="v-28d28c8b536a"></a>FP64 CUDA | Calculation = 9.7 / 2.039；Ridge point = ~4.8 FLOPs/Byte FLOPs, Byte | [hardware_specs_ampere.md L40](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/ampere/hardware-specs/hardware_specs_ampere.md?plain=1#L40) |

<a id="software-target-presets-arch"></a>

### 软件预设 / arch

按 target 在同版完整参数表中定位 `arch`。不同 target 只有在各列完全相同时才共用一行。[查看具名配置](#target-04258b0b6531)

<details>
<summary>具有相同完整选型参数的 target</summary>

| 同版 target tag | 具名字段和原值 | 适用代码与修订 |
| --- | --- | --- |
| <a id="target-190c9c5cface"></a>nvidia/nvidia-a100 | arch = sm_80；l2_cache_size_bytes = 41943040 bytes；max_shared_memory_per_block = 49152 B/block；max_threads_per_block = 1024 threads/block；registers_per_block = 65536 个 32-bit 寄存器/block；thread_warp_size = 32 threads/warp | TVM CUDA tag registry。软件目标注册表/预设值；核型号、是否取默认、可配置上限及部署条件后方可进入卡页。 · [cuda.py L59](https://github.com/TileLang/tvm/blob/1ecfcc2e1e1fb9f75db9ed760a97aa9687372905/python/tvm/target/tag_registry/cuda.py#L59) |
| <a id="target-25c87bd340cc"></a>nvidia/nvidia-h100 | arch = sm_90a；l2_cache_size_bytes = 52428800 bytes；max_shared_memory_per_block = 49152 B/block；max_threads_per_block = 1024 threads/block；registers_per_block = 65536 个 32-bit 寄存器/block；thread_warp_size = 32 threads/warp | TVM CUDA tag registry。软件目标注册表/预设值；核型号、是否取默认、可配置上限及部署条件后方可进入卡页。 · [cuda.py L60](https://github.com/TileLang/tvm/blob/1ecfcc2e1e1fb9f75db9ed760a97aa9687372905/python/tvm/target/tag_registry/cuda.py#L60) |
| <a id="target-50958fe212e2"></a>nvidia/nvidia-b100 | arch = sm_100a；l2_cache_size_bytes = 52428800 bytes；max_shared_memory_per_block = 49152 B/block；max_threads_per_block = 1024 threads/block；registers_per_block = 65536 个 32-bit 寄存器/block；thread_warp_size = 32 threads/warp | TVM CUDA tag registry。软件目标注册表/预设值；核型号、是否取默认、可配置上限及部署条件后方可进入卡页。 · [cuda.py L61](https://github.com/TileLang/tvm/blob/1ecfcc2e1e1fb9f75db9ed760a97aa9687372905/python/tvm/target/tag_registry/cuda.py#L61) |
| <a id="target-ed1a43a6013e"></a>nvidia/geforce-rtx-3060、nvidia/geforce-rtx-3070、nvidia/geforce-rtx-3070-ti、nvidia/geforce-rtx-3080、nvidia/geforce-rtx-3080-ti、nvidia/geforce-rtx-3090、nvidia/geforce-rtx-3090-ti、nvidia/nvidia-a10、nvidia/nvidia-a10g、nvidia/nvidia-a16、nvidia/nvidia-a2、nvidia/nvidia-a40、nvidia/rtx-a6000 | arch = sm_86；max_shared_memory_per_block = 49152 B/block；max_threads_per_block = 1024 threads/block；registers_per_block = 65536 个 32-bit 寄存器/block；thread_warp_size = 32 threads/warp | TVM CUDA tag registry。软件目标注册表/预设值；核型号、是否取默认、可配置上限及部署条件后方可进入卡页。 · [cuda.py L62](https://github.com/TileLang/tvm/blob/1ecfcc2e1e1fb9f75db9ed760a97aa9687372905/python/tvm/target/tag_registry/cuda.py#L62) |
| <a id="target-98ff2cee9ad4"></a>nvidia/nvidia-a30 | arch = sm_80；max_shared_memory_per_block = 49152 B/block；max_threads_per_block = 1024 threads/block；registers_per_block = 65536 个 32-bit 寄存器/block；thread_warp_size = 32 threads/warp | TVM CUDA tag registry。软件目标注册表/预设值；核型号、是否取默认、可配置上限及部署条件后方可进入卡页。 · [cuda.py L63](https://github.com/TileLang/tvm/blob/1ecfcc2e1e1fb9f75db9ed760a97aa9687372905/python/tvm/target/tag_registry/cuda.py#L63) |
| <a id="target-04258b0b6531"></a>nvidia/geforce-rtx-2060、nvidia/geforce-rtx-2070、nvidia/geforce-rtx-2080、nvidia/geforce-rtx-2080-ti、nvidia/nvidia-t4、nvidia/nvidia-titan-rtx、nvidia/quadro-rtx-4000、nvidia/quadro-rtx-5000、nvidia/quadro-rtx-6000、nvidia/quadro-rtx-8000、nvidia/rtx-3000、nvidia/rtx-4000、nvidia/rtx-5000、nvidia/t1000、nvidia/t2000 | arch = sm_75；max_shared_memory_per_block = 49152 B/block；max_threads_per_block = 1024 threads/block；registers_per_block = 65536 个 32-bit 寄存器/block；thread_warp_size = 32 threads/warp | TVM CUDA tag registry。软件目标注册表/预设值；核型号、是否取默认、可配置上限及部署条件后方可进入卡页。 · [cuda.py L68](https://github.com/TileLang/tvm/blob/1ecfcc2e1e1fb9f75db9ed760a97aa9687372905/python/tvm/target/tag_registry/cuda.py#L68) |
| <a id="target-86556129facc"></a>nvidia/nvidia-titan-v、nvidia/nvidia-v100、nvidia/quadro-gv100 | arch = sm_70；max_shared_memory_per_block = 49152 B/block；max_threads_per_block = 1024 threads/block；registers_per_block = 65536 个 32-bit 寄存器/block；thread_warp_size = 32 threads/warp | TVM CUDA tag registry。软件目标注册表/预设值；核型号、是否取默认、可配置上限及部署条件后方可进入卡页。 · [cuda.py L69](https://github.com/TileLang/tvm/blob/1ecfcc2e1e1fb9f75db9ed760a97aa9687372905/python/tvm/target/tag_registry/cuda.py#L69) |
| <a id="target-612127030c6a"></a>nvidia/quadro-gp100、nvidia/tesla-p100 | arch = sm_60；max_shared_memory_per_block = 49152 B/block；max_threads_per_block = 1024 threads/block；registers_per_block = 65536 个 32-bit 寄存器/block；thread_warp_size = 32 threads/warp | TVM CUDA tag registry。软件目标注册表/预设值；核型号、是否取默认、可配置上限及部署条件后方可进入卡页。 · [cuda.py L70](https://github.com/TileLang/tvm/blob/1ecfcc2e1e1fb9f75db9ed760a97aa9687372905/python/tvm/target/tag_registry/cuda.py#L70) |
| <a id="target-e0e9be9a7868"></a>nvidia/geforce-gtx-1050、nvidia/geforce-gtx-1060、nvidia/geforce-gtx-1070、nvidia/geforce-gtx-1070-ti、nvidia/geforce-gtx-1080、nvidia/geforce-gtx-1080-ti、nvidia/nvidia-titan-x、nvidia/nvidia-titan-xp、nvidia/p520、nvidia/p620、nvidia/quadro-p1000、nvidia/quadro-p2000、nvidia/quadro-p2200、nvidia/quadro-p3000、nvidia/quadro-p3200、nvidia/quadro-p400、nvidia/quadro-p4000、nvidia/quadro-p4200、nvidia/quadro-p500、nvidia/quadro-p5000、nvidia/quadro-p5200、nvidia/quadro-p600、nvidia/quadro-p6000、nvidia/quadro-p620、nvidia/tesla-p4、nvidia/tesla-p40 | arch = sm_61；max_shared_memory_per_block = 49152 B/block；max_threads_per_block = 1024 threads/block；registers_per_block = 65536 个 32-bit 寄存器/block；thread_warp_size = 32 threads/warp | TVM CUDA tag registry。软件目标注册表/预设值；核型号、是否取默认、可配置上限及部署条件后方可进入卡页。 · [cuda.py L71](https://github.com/TileLang/tvm/blob/1ecfcc2e1e1fb9f75db9ed760a97aa9687372905/python/tvm/target/tag_registry/cuda.py#L71) |
| <a id="target-4cb47d70b369"></a>nvidia/geforce-910m、nvidia/geforce-gtx-950、nvidia/geforce-gtx-960、nvidia/geforce-gtx-965m、nvidia/geforce-gtx-970、nvidia/geforce-gtx-970m、nvidia/geforce-gtx-980、nvidia/geforce-gtx-980-ti、nvidia/geforce-gtx-980m、nvidia/geforce-gtx-titan-x、nvidia/quadro-m2000、nvidia/quadro-m2200、nvidia/quadro-m4000、nvidia/quadro-m5000、nvidia/quadro-m5500m、nvidia/quadro-m6000、nvidia/quadro-m6000-24gb、nvidia/quadro-m620、nvidia/tesla-m40、nvidia/tesla-m60 | arch = sm_52；max_shared_memory_per_block = 49152 B/block；max_threads_per_block = 1024 threads/block；registers_per_block = 65536 个 32-bit 寄存器/block；thread_warp_size = 32 threads/warp | TVM CUDA tag registry。软件目标注册表/预设值；核型号、是否取默认、可配置上限及部署条件后方可进入卡页。 · [cuda.py L73](https://github.com/TileLang/tvm/blob/1ecfcc2e1e1fb9f75db9ed760a97aa9687372905/python/tvm/target/tag_registry/cuda.py#L73) |
| <a id="target-f8537eaae798"></a>nvidia/tesla-k80 | arch = sm_37；max_shared_memory_per_block = 49152 B/block；max_threads_per_block = 1024 threads/block；registers_per_block = 65536 个 32-bit 寄存器/block；thread_warp_size = 32 threads/warp | TVM CUDA tag registry。软件目标注册表/预设值；核型号、是否取默认、可配置上限及部署条件后方可进入卡页。 · [cuda.py L75](https://github.com/TileLang/tvm/blob/1ecfcc2e1e1fb9f75db9ed760a97aa9687372905/python/tvm/target/tag_registry/cuda.py#L75) |
| <a id="target-e11185be7060"></a>nvidia/geforce-920m、nvidia/geforce-gt-640-gddr5、nvidia/geforce-gt-705、nvidia/geforce-gt-720、nvidia/geforce-gt-730、nvidia/geforce-gtx-780、nvidia/geforce-gtx-780-ti、nvidia/geforce-gtx-titan、nvidia/geforce-gtx-titan-black、nvidia/geforce-gtx-titan-z、nvidia/quadro-k510m、nvidia/quadro-k5200、nvidia/quadro-k6000、nvidia/quadro-k610m、nvidia/tesla-k20、nvidia/tesla-k40 | arch = sm_35；max_shared_memory_per_block = 49152 B/block；max_threads_per_block = 1024 threads/block；registers_per_block = 65536 个 32-bit 寄存器/block；thread_warp_size = 32 threads/warp | TVM CUDA tag registry。软件目标注册表/预设值；核型号、是否取默认、可配置上限及部署条件后方可进入卡页。 · [cuda.py L76](https://github.com/TileLang/tvm/blob/1ecfcc2e1e1fb9f75db9ed760a97aa9687372905/python/tvm/target/tag_registry/cuda.py#L76) |
| <a id="target-8940ced93386"></a>nvidia/geforce-gt-640m、nvidia/geforce-gt-640m-le、nvidia/geforce-gt-645m、nvidia/geforce-gt-650m、nvidia/geforce-gt-730m、nvidia/geforce-gt-735m、nvidia/geforce-gt-740、nvidia/geforce-gt-740m、nvidia/geforce-gt-745m、nvidia/geforce-gt-750m、nvidia/geforce-gt-755m、nvidia/geforce-gtx-650、nvidia/geforce-gtx-650-ti、nvidia/geforce-gtx-650-ti-boost、nvidia/geforce-gtx-660、nvidia/geforce-gtx-660-ti、nvidia/geforce-gtx-660m、nvidia/geforce-gtx-670、nvidia/geforce-gtx-670mx、nvidia/geforce-gtx-675mx、nvidia/geforce-gtx-680、nvidia/geforce-gtx-680m、nvidia/geforce-gtx-680mx、nvidia/geforce-gtx-690、nvidia/geforce-gtx-760、nvidia/geforce-gtx-760m、nvidia/geforce-gtx-765m、nvidia/geforce-gtx-770、nvidia/geforce-gtx-770m、nvidia/geforce-gtx-780m、nvidia/geforce-gtx-860m-sm-30、nvidia/geforce-gtx-870m、nvidia/geforce-gtx-880m、nvidia/nvidia-nvs-510、nvidia/quadro-410、nvidia/quadro-k1100m、nvidia/quadro-k2000、nvidia/quadro-k2000d、nvidia/quadro-k2100m、nvidia/quadro-k2200m、nvidia/quadro-k3100m、nvidia/quadro-k4000、nvidia/quadro-k4100m、nvidia/quadro-k420、nvidia/quadro-k4200、nvidia/quadro-k4200m、nvidia/quadro-k5000、nvidia/quadro-k500m、nvidia/quadro-k5100m、nvidia/quadro-k5200m、nvidia/quadro-k600、nvidia/quadro-k6000m、nvidia/tesla-k10 | arch = sm_30；max_shared_memory_per_block = 49152 B/block；max_threads_per_block = 1024 threads/block；registers_per_block = 65536 个 32-bit 寄存器/block；thread_warp_size = 32 threads/warp | TVM CUDA tag registry。软件目标注册表/预设值；核型号、是否取默认、可配置上限及部署条件后方可进入卡页。 · [cuda.py L78](https://github.com/TileLang/tvm/blob/1ecfcc2e1e1fb9f75db9ed760a97aa9687372905/python/tvm/target/tag_registry/cuda.py#L78) |
| <a id="target-c023efcbb199"></a>nvidia/geforce-gtx-465、nvidia/geforce-gtx-470、nvidia/geforce-gtx-480、nvidia/geforce-gtx-480m、nvidia/geforce-gtx-570、nvidia/geforce-gtx-580、nvidia/geforce-gtx-590、nvidia/quadro-plex-7000、nvidia/tesla-c2050、nvidia/tesla-c2070、nvidia/tesla-c2075 | arch = sm_20；max_shared_memory_per_block = 49152 B/block；max_threads_per_block = 1024 threads/block；registers_per_block = 32768 个 32-bit 寄存器/block；thread_warp_size = 32 threads/warp | TVM CUDA tag registry。软件目标注册表/预设值；核型号、是否取默认、可配置上限及部署条件后方可进入卡页。 · [cuda.py L79](https://github.com/TileLang/tvm/blob/1ecfcc2e1e1fb9f75db9ed760a97aa9687372905/python/tvm/target/tag_registry/cuda.py#L79) |
| <a id="target-74987307d746"></a>nvidia/geforce-830m、nvidia/geforce-840m、nvidia/geforce-930m、nvidia/geforce-940m、nvidia/geforce-gtx-750、nvidia/geforce-gtx-750-ti、nvidia/geforce-gtx-850m、nvidia/geforce-gtx-860m-sm-50、nvidia/geforce-gtx-950m、nvidia/geforce-gtx-960m、nvidia/nvidia-nvs-810、nvidia/quadro-k1200、nvidia/quadro-k2200、nvidia/quadro-k620、nvidia/quadro-k620m、nvidia/quadro-m1000m、nvidia/quadro-m1200、nvidia/quadro-m2000m、nvidia/quadro-m3000m、nvidia/quadro-m4000m、nvidia/quadro-m5000m、nvidia/quadro-m500m、nvidia/quadro-m520、nvidia/quadro-m600m | arch = sm_50；max_shared_memory_per_block = 49152 B/block；max_threads_per_block = 1024 threads/block；registers_per_block = 65536 个 32-bit 寄存器/block；thread_warp_size = 32 threads/warp | TVM CUDA tag registry。软件目标注册表/预设值；核型号、是否取默认、可配置上限及部署条件后方可进入卡页。 · [cuda.py L112](https://github.com/TileLang/tvm/blob/1ecfcc2e1e1fb9f75db9ed760a97aa9687372905/python/tvm/target/tag_registry/cuda.py#L112) |
| <a id="target-2edd75d46aed"></a>nvidia/geforce-410m、nvidia/geforce-610m、nvidia/geforce-705m、nvidia/geforce-710m、nvidia/geforce-800m、nvidia/geforce-820m、nvidia/geforce-gt-415m、nvidia/geforce-gt-420m、nvidia/geforce-gt-430、nvidia/geforce-gt-435m、nvidia/geforce-gt-440、nvidia/geforce-gt-445m、nvidia/geforce-gt-520、nvidia/geforce-gt-520m、nvidia/geforce-gt-520mx、nvidia/geforce-gt-525m、nvidia/geforce-gt-540m、nvidia/geforce-gt-550m、nvidia/geforce-gt-555m、nvidia/geforce-gt-610、nvidia/geforce-gt-620、nvidia/geforce-gt-620m、nvidia/geforce-gt-625m、nvidia/geforce-gt-630、nvidia/geforce-gt-630m、nvidia/geforce-gt-635m、nvidia/geforce-gt-640-gddr3、nvidia/geforce-gt-720m、nvidia/geforce-gt-730-ddr3,128bit、nvidia/geforce-gts-450、nvidia/geforce-gtx-460、nvidia/geforce-gtx-460m、nvidia/geforce-gtx-470m、nvidia/geforce-gtx-485m、nvidia/geforce-gtx-550-ti、nvidia/geforce-gtx-560-ti、nvidia/geforce-gtx-560m、nvidia/geforce-gtx-570m、nvidia/geforce-gtx-580m、nvidia/geforce-gtx-670m、nvidia/geforce-gtx-675m、nvidia/nvidia-nvs-310、nvidia/nvidia-nvs-315、nvidia/nvs-4200m、nvidia/nvs-5200m、nvidia/nvs-5400m | arch = sm_21；max_shared_memory_per_block = 49152 B/block；max_threads_per_block = 1024 threads/block；registers_per_block = 32768 个 32-bit 寄存器/block；thread_warp_size = 32 threads/warp | TVM CUDA tag registry。软件目标注册表/预设值；核型号、是否取默认、可配置上限及部署条件后方可进入卡页。 · [cuda.py L176](https://github.com/TileLang/tvm/blob/1ecfcc2e1e1fb9f75db9ed760a97aa9687372905/python/tvm/target/tag_registry/cuda.py#L176) |
| <a id="target-1c280b47e73b"></a>nvidia/geforce-rtx-5060-ti | arch = sm_120；l2_cache_size_bytes = 33554432 bytes；max_shared_memory_per_block = 49152 B/block；max_threads_per_block = 1024 threads/block；registers_per_block = 65536 个 32-bit 寄存器/block；thread_warp_size = 32 threads/warp | TVM CUDA tag registry。软件目标注册表/预设值；核型号、是否取默认、可配置上限及部署条件后方可进入卡页。 · [cuda.py L185](https://github.com/TileLang/tvm/blob/1ecfcc2e1e1fb9f75db9ed760a97aa9687372905/python/tvm/target/tag_registry/cuda.py#L185) |
| <a id="target-7ac1e07826ab"></a>nvidia/geforce-rtx-4090 | arch = sm_89；l2_cache_size_bytes = 75497472 bytes；max_shared_memory_per_block = 49152 B/block；max_threads_per_block = 1024 threads/block；registers_per_block = 65536 个 32-bit 寄存器/block；thread_warp_size = 32 threads/warp | TVM CUDA tag registry。软件目标注册表/预设值；核型号、是否取默认、可配置上限及部署条件后方可进入卡页。 · [cuda.py L190](https://github.com/TileLang/tvm/blob/1ecfcc2e1e1fb9f75db9ed760a97aa9687372905/python/tvm/target/tag_registry/cuda.py#L190) |
| <a id="target-296ab8e0e604"></a>nvidia/jetson-nano、nvidia/jetson-tx1、nvidia/tegra-x1 | arch = sm_53；max_shared_memory_per_block = 49152 B/block；max_threads_per_block = 1024 threads/block；registers_per_block = 32768 个 32-bit 寄存器/block；thread_warp_size = 32 threads/warp | TVM CUDA tag registry。软件目标注册表/预设值；核型号、是否取默认、可配置上限及部署条件后方可进入卡页。 · [cuda.py L363](https://github.com/TileLang/tvm/blob/1ecfcc2e1e1fb9f75db9ed760a97aa9687372905/python/tvm/target/tag_registry/cuda.py#L363) |
| <a id="target-1bc34d99e91c"></a>nvidia/jetson-tx2 | arch = sm_62；max_shared_memory_per_block = 49152 B/block；max_threads_per_block = 1024 threads/block；registers_per_block = 32768 个 32-bit 寄存器/block；thread_warp_size = 32 threads/warp | TVM CUDA tag registry。软件目标注册表/预设值；核型号、是否取默认、可配置上限及部署条件后方可进入卡页。 · [cuda.py L364](https://github.com/TileLang/tvm/blob/1ecfcc2e1e1fb9f75db9ed760a97aa9687372905/python/tvm/target/tag_registry/cuda.py#L364) |
| <a id="target-5eb80c5b0b40"></a>nvidia/jetson-agx-xavier | arch = sm_72；max_shared_memory_per_block = 49152 B/block；max_threads_per_block = 1024 threads/block；registers_per_block = 65536 个 32-bit 寄存器/block；thread_warp_size = 32 threads/warp | TVM CUDA tag registry。软件目标注册表/预设值；核型号、是否取默认、可配置上限及部署条件后方可进入卡页。 · [cuda.py L371](https://github.com/TileLang/tvm/blob/1ecfcc2e1e1fb9f75db9ed760a97aa9687372905/python/tvm/target/tag_registry/cuda.py#L371) |
| <a id="target-4cdafd982459"></a>nvidia/jetson-agx-orin-32gb、nvidia/jetson-agx-orin-64gb、nvidia/jetson-orin-nano | arch = sm_87；max_shared_memory_per_block = 49152 B/block；max_threads_per_block = 1024 threads/block；registers_per_block = 65536 个 32-bit 寄存器/block；thread_warp_size = 32 threads/warp | TVM CUDA tag registry。软件目标注册表/预设值；核型号、是否取默认、可配置上限及部署条件后方可进入卡页。 · [cuda.py L372](https://github.com/TileLang/tvm/blob/1ecfcc2e1e1fb9f75db9ed760a97aa9687372905/python/tvm/target/tag_registry/cuda.py#L372) |

</details>

<a id="software-target-presets-l2-cache-size-bytes"></a>

### 软件预设 / l2 cache size bytes

按 target 在同版完整参数表中定位 `l2_cache_size_bytes`。不同 target 只有在各列完全相同时才共用一行。[查看具名配置](#target-190c9c5cface)

<a id="software-target-presets-max-shared-memory-per-block"></a>

### 软件预设 / max shared memory per block

按 target 在同版完整参数表中定位 `max_shared_memory_per_block`。不同 target 只有在各列完全相同时才共用一行。[查看具名配置](#target-04258b0b6531)

<a id="software-target-presets-max-threads-per-block"></a>

### 软件预设 / max threads per block

按 target 在同版完整参数表中定位 `max_threads_per_block`。不同 target 只有在各列完全相同时才共用一行。[查看具名配置](#target-04258b0b6531)

<a id="software-target-presets-registers-per-block"></a>

### 软件预设 / registers per block

按 target 在同版完整参数表中定位 `registers_per_block`。不同 target 只有在各列完全相同时才共用一行。[查看具名配置](#target-04258b0b6531)

<a id="software-target-presets-thread-warp-size"></a>

### 软件预设 / thread warp size

按 target 在同版完整参数表中定位 `thread_warp_size`。不同 target 只有在各列完全相同时才共用一行。[查看具名配置](#target-04258b0b6531)

<a id="software-target-presets-warp-size-32"></a>

### 软件预设 / warp size 32

按 target 在同版完整参数表中定位 `warp_size_32`。不同 target 只有在各列完全相同时才共用一行。[查看具名配置](#v-6e45ea32439d)

**固定软件选型或实现条件**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="v-7527cf02d098"></a>warp_size": 32 | TVM 的 通用 GPU 注册函数为 thread_warp_size 填 32；单项 tag 的值另列。 thread | reference-projects/tilelang/3rdparty/tvm（库或项目条件）；reference-projects/tilelang/3rdparty/tvm | [cuda.py L29](https://github.com/TileLang/tvm/blob/1ecfcc2e1e1fb9f75db9ed760a97aa9687372905/python/tvm/target/tag_registry/cuda.py#L29) |
| <a id="v-6e45ea32439d"></a>warp_size": 32 | TVM 的 Jetson 注册函数为 thread_warp_size 填 32；单项 tag 的值另列。 thread | reference-projects/tilelang/3rdparty/tvm（库或项目条件）；reference-projects/tilelang/3rdparty/tvm | [cuda.py L44](https://github.com/TileLang/tvm/blob/1ecfcc2e1e1fb9f75db9ed760a97aa9687372905/python/tvm/target/tag_registry/cuda.py#L44) |

<a id="tensor-core"></a>

### 矩阵计算与乘加

**历史规格**

**A100-SXM-80GB** · NVIDIA A100 SXM 80 GB (Ampere / sm_80)

| 参数 | 值与原单位 | 出处 |
| --- | --- | --- |
| <a id="v-93e30247b37d"></a>TF32 (Tensor Core) | Dense peak = 156 TFLOPS；With sparsity = 312 TFLOPS | [hardware_specs_ampere.md L15](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/ampere/hardware-specs/hardware_specs_ampere.md?plain=1#L15) |
| <a id="v-3bed38cc1e8c"></a>FP16 / BF16 (Tensor Core) | Dense peak = 312 TFLOPS；With sparsity = 624 TFLOPS | [hardware_specs_ampere.md L16](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/ampere/hardware-specs/hardware_specs_ampere.md?plain=1#L16) |
| <a id="v-17de1d65bb9c"></a>INT8 (Tensor Core) | Dense peak = 624 TOPS；With sparsity = 1,248 TOPS | [hardware_specs_ampere.md L17](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/ampere/hardware-specs/hardware_specs_ampere.md?plain=1#L17) |

**历史字段**

ampere；arch=ampere; sm_arch=sm_80; cc=8.0

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="v-0a045232b2fe"></a>tf32 dense | 156 TFLOPS | dtype=tf32; raw engine=tensor-core; provenance=architecture-analysis | [ampere.json L34](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/ampere/ampere.json#L34-L34) |
| <a id="v-4f8aa65fea14"></a>tf32 sparse_2to4 | 312 TFLOPS | dtype=tf32; raw engine=tensor-core; provenance=architecture-analysis | [ampere.json L36](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/ampere/ampere.json#L36-L36) |
| <a id="v-307b3182d297"></a>bf16 dense | 312 TFLOPS | dtype=bf16; raw engine=tensor-core; provenance=architecture-analysis | [ampere.json L42](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/ampere/ampere.json#L42-L42) |
| <a id="v-aab87037c8e2"></a>bf16 sparse_2to4 | 624 TFLOPS | dtype=bf16; raw engine=tensor-core; provenance=architecture-analysis | [ampere.json L44](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/ampere/ampere.json#L44-L44) |
| <a id="v-c9a438222bb3"></a>int8 dense | 624 TOPS | dtype=int8; raw engine=tensor-core; provenance=architecture-analysis | [ampere.json L50](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/ampere/ampere.json#L50-L50) |
| <a id="v-9432fc939d18"></a>int8 sparse_2to4 | 1248 TOPS | dtype=int8; raw engine=tensor-core; provenance=architecture-analysis | [ampere.json L52](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/ampere/ampere.json#L52-L52) |

<a id="quack-hadamard-roof"></a>

## Hadamard 屋顶随最后一次 shared 交换怎样变化？

作者对 N=2ᴸ 的每行计 N×L 个加减，BF16 输入输出共搬 4N B。假定 SM-local 屋顶 128 B/clk/SM。每个 staged shared 交换要 8N B；8K/16K 的尾部直接写回使 S=2，32K 下 S=3。旧 shuffle-heavy 路径需 48N B，每个点的预测取 GMEM、SM-local 等上界的最小值。 该模型对 A100 80GB SXM 取 108 SM、1.41 GHz、GMEM 2.039 TB/s，即 13.39 B/clk/SM；全设备 SMEM 估计 19.49 TB/s，SMEM/GMEM=9.56x。staged-SMEM 在 N=8K、16K、32K 的预测依次为 43.5 GMEM / 46.9 GMEM / 50.2 GMEM op/clk/SM；标签指出限制该点的资源。旧 shuffle-heavy 在 N=8K、16K、32K 的预测依次为 34.7 SM-local / 37.3 SM-local / 40.0 SM-local op/clk/SM；标签指出限制该点的资源。同顺序预测速度比为 1.26x / 1.26x / 1.26x。这些是模型结果，真实时间还受驻留、依赖和末段可行性影响。 [作者原件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/hadamard_roofline_analysis.md?plain=1#L42-L266) · [原项目许可](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/LICENSE#L1-L4)

<a id="historic-limits-hardware-specs-ampere"></a>

## A100 80 GB SXM 的稀疏列和异步拷贝如何使用？

dense payload 选 dense 峰值，只有满足指定结构稀疏和相应指令才用 sparsity 列。原 A100 是 SM80，warp 级 MMA 与 cp.async 可作相应实现路径，SM90 的 WGMMA/TMA 和 SM100 的 tcgen05/TMEM 要回各自目标核。

[旧章及其证据等级](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/ampere/hardware-specs/hardware_specs_ampere.md?plain=1#L1-L52)
