# SM90 · 内核配置如何取值（16）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-36d4ca80fbc25"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_tma.hpp#L115)

<a id="rule-03f7013c84f42"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_tma.hpp#L117)

<a id="rule-4ad029c7fe5d3"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_tma.hpp#L117)

<a id="rule-7c670b449aa5e"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L126)

<a id="rule-9c808e75f10ad"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L126)

<a id="rule-4830b19421434"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L126)

<a id="rule-58945decdc727"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L121)

<a id="rule-5b441809581e1"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L126)

<a id="rule-9f19981fc472b"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L136)

<a id="rule-0f80a88a4f6d4"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L136)

<a id="rule-85ac449d1b3d6"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L136)

<a id="rule-2b9c2160476f3"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L122)

<a id="rule-19f4396f749a3"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L136)

<a id="rule-c4d02ca2323ab"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L115)

<a id="rule-9a2392852efdd"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L114)

<a id="rule-2511877e9d4f7"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L115)

<a id="rule-6b9809d6e0c35"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L115)

<a id="rule-d611928a12b9a"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L120)

<a id="rule-2d8fc88684635"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L120)

<a id="rule-120cf9cbfe262"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L118)

<a id="rule-c31e817e0fb3c"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L120)

<a id="rule-0af8592352ac4"></a> `GemmUniversal`。寄存器项 `HeavyRegisterPressure` 取 `RegsPerThread >= 208`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L146)

<a id="rule-374a0bdc15a41"></a> `GemmUniversal`。寄存器项 `HeavyRegisterPressure` 取 `RegsPerThread >= 208`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L135)

<a id="rule-f6eb66775be77"></a> `GemmUniversal`。寄存器项 `HeavyRegisterPressure` 取 `RegsPerThread >= 208`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L146)

<a id="rule-561ceb655230a"></a> `GemmUniversal`。寄存器项 `HeavyRegisterPressure` 取 `RegsPerThread >= 208`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L146)

<a id="rule-bc147970a17bb"></a> `GemmUniversal`。寄存器项 `HeavyRegisterPressure` 取 `RegsPerThread >= 208`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L146)

<a id="rule-d5f93fe256f45"></a> `GemmUniversal`。寄存器项 `HeavyRegisterPressure` 取 `RegsPerThread >= 208`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L146)

<a id="rule-3760a5064e60c"></a> `GemmUniversal`。寄存器项 `LoadRegisterRequirement` 取 `!HeavyRegisterPressure ? 40 : 24`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L147)

<a id="rule-16abefd346b93"></a> `GemmUniversal`。寄存器项 `LoadRegisterRequirement` 取 `!HeavyRegisterPressure ? 40 : 24`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L136)

<a id="rule-8d1e2e4fd9c19"></a> `GemmUniversal`。寄存器项 `LoadRegisterRequirement` 取 `!HeavyRegisterPressure ? 40 : 24`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L147)

<a id="rule-93976b6aefa5d"></a> `GemmUniversal`。寄存器项 `LoadRegisterRequirement` 取 `!HeavyRegisterPressure ? 40 : 24`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L147)

<a id="rule-41b3f574b8473"></a> `GemmUniversal`。寄存器项 `LoadRegisterRequirement` 取 `!HeavyRegisterPressure ? 40 : 24`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L147)

<a id="rule-64af48f7f0f60"></a> `GemmUniversal`。寄存器项 `LoadRegisterRequirement` 取 `!HeavyRegisterPressure ? 40 : 24`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L147)

<a id="rule-f5188511b416c"></a> `GemmUniversal`。寄存器项 `LoadRegisterRequirement` 取 `40`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L111)

<a id="rule-8d9aa8bfafc51"></a> `GemmUniversal`。寄存器项 `LoadRegisterRequirement` 取 `40`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L112)

<a id="rule-9155e9a033d7e"></a> `GemmUniversal`。寄存器项 `LoadRegisterRequirement` 取 `40`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L126)

<a id="rule-40ed7c2e80d53"></a> `GemmUniversal`。寄存器项 `LoadRegisterRequirement` 取 `40`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L128)

<a id="rule-70cfe98911760"></a> `GemmUniversal`。寄存器项 `MmaRegisterRequirement` 取 `!HeavyRegisterPressure ? 232 : 240`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L148)

<a id="rule-4520d0c0636fe"></a> `GemmUniversal`。寄存器项 `MmaRegisterRequirement` 取 `!HeavyRegisterPressure ? 232 : 240`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L137)

<a id="rule-d551db6efeeda"></a> `GemmUniversal`。寄存器项 `MmaRegisterRequirement` 取 `!HeavyRegisterPressure ? 232 : 240`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L148)

<a id="rule-0ef8579cbe9c1"></a> `GemmUniversal`。寄存器项 `MmaRegisterRequirement` 取 `!HeavyRegisterPressure ? 232 : 240`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L148)

<a id="rule-30ce16198f44e"></a> `GemmUniversal`。寄存器项 `MmaRegisterRequirement` 取 `!HeavyRegisterPressure ? 232 : 240`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L148)

<a id="rule-6d5d6720a02de"></a> `GemmUniversal`。寄存器项 `MmaRegisterRequirement` 取 `!HeavyRegisterPressure ? 232 : 240`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L148)

<a id="rule-cf16de3fca66b"></a> `GemmUniversal`。寄存器项 `MmaRegisterRequirement` 取 `232`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L112)

<a id="rule-7a3685baaf3a5"></a> `GemmUniversal`。寄存器项 `MmaRegisterRequirement` 取 `232`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L113)

<a id="rule-50fd7bfff3fe3"></a> `GemmUniversal`。寄存器项 `MmaRegisterRequirement` 取 `232`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L127)

<a id="rule-f033ddcb9503d"></a> `GemmUniversal`。寄存器项 `MmaRegisterRequirement` 取 `232`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L129)

<a id="rule-2307d5658a843"></a> `GemmUniversal`。屏障 `NumFixupBarriers` 取 `NumMmaWarpGroups`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L127)

<a id="rule-f9702cf5f3d8c"></a> `GemmUniversal`。屏障 `NumFixupBarriers` 取 `NumMmaWarpGroups`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L127)

<a id="rule-a5ad646a9d381"></a> `GemmUniversal`。屏障 `NumFixupBarriers` 取 `NumMmaWarpGroups`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L127)

<a id="rule-6358e9e2cab2b"></a> `GemmUniversal`。屏障 `NumFixupBarriers` 取 `NumMmaWarpGroups`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L127)

<a id="rule-2ba7bea808986"></a> `GemmUniversal`。屏障 `NumFixupBarriers` 取 `NumMmaWarpGroups`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L122)

<a id="rule-88933cda871ef"></a> `GemmUniversal`。屏障 `NumFixupBarriers` 取 `NumMmaWarpGroups`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L127)

<a id="rule-74b8c854027b8"></a> `GemmUniversal`。流水级数 `StagesPerMathWarpGroup` 取 `2`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L156)

<a id="rule-fc898d643f9a3"></a> `GemmUniversal`。流水级数 `StagesPerMathWarpGroup` 取 `2`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L119)

<a id="rule-a31067acb0297"></a> `GemmUniversal`。流水级数 `StagesPerMathWarpGroup` 取 `2`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L120)

<a id="rule-402255db5b67c"></a> `GemmUniversal`。流水级数 `StagesPerMathWarpGroup` 取 `2`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L123)

<a id="rule-7202f38c4c9b7"></a> `GemmUniversal`。流水级数 `StagesPerMathWarpGroup` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L154)

<a id="rule-42a225b126f76"></a> `GemmUniversal`。流水级数 `StagesPerMathWarpGroup` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L156)

<a id="rule-b28ee3251fd51"></a> `GemmUniversal`。流水级数 `StagesPerMathWarpGroup` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L156)

<a id="rule-1f79e329a43a6"></a> `GemmUniversal`。流水级数 `StagesPerMathWarpGroup` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L135)

<a id="rule-8fe0864c5836e"></a> `GemmUniversal`。流水级数 `StagesPerMathWarpGroup` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L156)

<a id="rule-afb96bff91975"></a> `GemmUniversal`。流水级数 `StagesPerMathWarpGroup` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L123)

<a id="rule-527ebe820848c"></a> `GemmUniversal`。流水级数 `StagesPerMathWarpGroup` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L123)

<a id="rule-f21b13a7fafde"></a> `GemmUniversal`。流水级数 `StagesPerMathWarpGroup` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L121)

<a id="rule-cd8c17fea9872"></a> `GemmUniversal`。流水级数 `StagesPerMathWarpGroup` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L123)

<a id="rule-e13b7dac942fc"></a> `GemmUniversal`。线程数 `MaxThreadsPerBlock` 取 `CUTE_STATIC_V(size(TiledMma{})) + (NumLoadWarpGroups * NumThreadsPerWarpGroup)`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L107)

<a id="rule-b5e0c2e841c72"></a> `GemmUniversal`。线程数 `MaxThreadsPerBlock` 取 `CUTE_STATIC_V(size(TiledMma{})) + (NumMmaWarpGroups * NumThreadsPerWarpGroup)`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L108)

<a id="rule-1a826a59f77d1"></a> `GemmUniversal`。线程数 `MaxThreadsPerBlock` 取 `CollectiveMainloop::ThreadCount`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma.hpp#L115)

<a id="rule-c8ee87176d079"></a> `GemmUniversal`。线程数 `MaxThreadsPerBlock` 取 `CollectiveMainloop::ThreadCount`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma.hpp#L122)

<a id="rule-900d0aef9749a"></a> `GemmUniversal`。线程数 `MaxThreadsPerBlock` 取 `CollectiveMainloop::ThreadCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_tma.hpp#L113)

<a id="rule-ac79c0a058ba0"></a> `GemmUniversal`。线程数 `MaxThreadsPerBlock` 取 `CollectiveMainloop::ThreadCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_tma.hpp#L115)

<a id="rule-a1cb8523d0acf"></a> `GemmUniversal`。线程数 `MaxThreadsPerBlock` 取 `CollectiveMainloop::ThreadCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_tma.hpp#L115)

<a id="rule-6676710c2ed27"></a> `GemmUniversal`。线程数 `MaxThreadsPerBlock` 取 `NumMMAThreads * NumMmaWarpGroups + (NumLoadWarpGroups * NumThreadsPerWarpGroup)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L135)

<a id="rule-358995e0424ff"></a> `GemmUniversal`。线程数 `MaxThreadsPerBlock` 取 `NumMMAThreads * NumMmaWarpGroups + (NumLoadWarpGroups * NumThreadsPerWarpGroup)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L135)

<a id="rule-d65dd03d7d980"></a> `GemmUniversal`。线程数 `MaxThreadsPerBlock` 取 `NumMMAThreads * NumMmaWarpGroups + (NumLoadWarpGroups * NumThreadsPerWarpGroup)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L135)

<a id="rule-e77bf803295e1"></a> `GemmUniversal`。线程数 `MaxThreadsPerBlock` 取 `NumMMAThreads * NumMmaWarpGroups + (NumLoadWarpGroups * NumThreadsPerWarpGroup)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L135)

<a id="rule-9d1f2fe2de701"></a> `GemmUniversal`。线程数 `MaxThreadsPerBlock` 取 `NumMMAThreads * NumMmaWarpGroups + (NumLoadWarpGroups * NumThreadsPerWarpGroup)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L121)

<a id="rule-f7497d155d70b"></a> `GemmUniversal`。线程数 `MaxThreadsPerBlock` 取 `NumMMAThreads * NumMmaWarpGroups + (NumLoadWarpGroups * NumThreadsPerWarpGroup)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L135)

<a id="rule-2407abe9a702f"></a> `GemmUniversal`。线程数 `MaxThreadsPerBlock` 取 `NumMMAThreads + (NumLoadWarpGroups * NumThreadsPerWarpGroup)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L125)

<a id="rule-ae9fb0c0c245d"></a> `GemmUniversal`。线程数 `MaxThreadsPerBlock` 取 `NumMMAThreads + (NumLoadWarpGroups * NumThreadsPerWarpGroup)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L125)

<a id="rule-a2c6cde74f4af"></a> `GemmUniversal`。线程数 `MaxThreadsPerBlock` 取 `NumMMAThreads + (NumLoadWarpGroups * NumThreadsPerWarpGroup)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L125)

<a id="rule-c68cd70d18336"></a> `GemmUniversal`。线程数 `MaxThreadsPerBlock` 取 `NumMMAThreads + (NumLoadWarpGroups * NumThreadsPerWarpGroup)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L125)

<a id="rule-065adcef22980"></a> `GemmUniversal`。线程数 `MaxThreadsPerBlock` 取 `NumMMAThreads + (NumLoadWarpGroups * NumThreadsPerWarpGroup)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L120)

<a id="rule-194cbed9ffa9c"></a> `GemmUniversal`。线程数 `MaxThreadsPerBlock` 取 `NumMMAThreads + (NumLoadWarpGroups * NumThreadsPerWarpGroup)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L125)

<a id="rule-e82735058167f"></a> `GemmUniversal`。线程数 `MaxThreadsPerBlock` 取 `NumWarpGroups * NumThreadsPerWarpGroup`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L114)

<a id="rule-67a4a9158e1da"></a> `GemmUniversal`。线程数 `MaxThreadsPerBlock` 取 `NumWarpGroups * NumThreadsPerWarpGroup`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L113)

<a id="rule-86c70fae1b6b3"></a> `GemmUniversal`。线程数 `MaxThreadsPerBlock` 取 `NumWarpGroups * NumThreadsPerWarpGroup`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L116)

<a id="rule-7d632163a4eb3"></a> `GemmUniversal`。线程数 `MaxThreadsPerBlock` 取 `NumWarpGroups * NumThreadsPerWarpGroup`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L119)

<a id="rule-071d4dc250734"></a> `GemmUniversal`。线程数 `MaxThreadsPerBlock` 取 `NumWarpGroups * NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L114)

<a id="rule-9c925e6f57dfc"></a> `GemmUniversal`。线程数 `MaxThreadsPerBlock` 取 `NumWarpGroups * NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L113)

<a id="rule-2a0f5a1f3ce52"></a> `GemmUniversal`。线程数 `MaxThreadsPerBlock` 取 `NumWarpGroups * NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L114)

<a id="rule-fc1485e2c7a44"></a> `GemmUniversal`。线程数 `MaxThreadsPerBlock` 取 `NumWarpGroups * NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L114)

<a id="rule-c576c1ebc16d0"></a> `GemmUniversal`。线程数 `MaxThreadsPerBlock` 取 `NumWarpGroups * NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L119)

<a id="rule-eba424b0f2cc1"></a> `GemmUniversal`。线程数 `MaxThreadsPerBlock` 取 `NumWarpGroups * NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L119)

<a id="rule-5e980504a5353"></a> `GemmUniversal`。线程数 `MaxThreadsPerBlock` 取 `NumWarpGroups * NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L117)

<a id="rule-b59e3d46593dd"></a> `GemmUniversal`。线程数 `MaxThreadsPerBlock` 取 `NumWarpGroups * NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L119)

<a id="rule-03c3825d58d57"></a> `GemmUniversal`。线程数 `NumEpilogueLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L118)

<a id="rule-872ca35e39a34"></a> `GemmUniversal`。线程数 `NumEpilogueLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L130)

<a id="rule-727e2d0ac13ee"></a> `GemmUniversal`。线程数 `NumEpilogueLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L118)

[返回SM90 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-907c823e8)
