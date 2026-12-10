# PORTABLE · 内核配置如何取值（1）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-0206b6f88752b"></a> `ampere_gemm_universal_streamk`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/47_ampere_gemm_universal_streamk/ampere_gemm_universal_streamk.cu#L118)

<a id="rule-dcbd8dd85161d"></a> `ampere_gemm_universal_streamk`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/47_ampere_gemm_universal_streamk/ampere_gemm_universal_streamk.cu#L118)

<a id="rule-1d0e3df55ed88"></a> `ampere_gemm_universal_streamk_broadcast`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/47_ampere_gemm_universal_streamk/ampere_gemm_universal_streamk_broadcast.cu#L101)

<a id="rule-8917de74d5244"></a> `ampere_gemm_universal_streamk_broadcast`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/47_ampere_gemm_universal_streamk/ampere_gemm_universal_streamk_broadcast.cu#L101)

<a id="rule-0a539e396a8cd"></a> `65_distributed_gemm`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/65_distributed_gemm/65_distributed_gemm.cu#L158)

<a id="rule-2d674ecdbb506"></a> `65_distributed_gemm`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/65_distributed_gemm/65_distributed_gemm.cu#L159)

<a id="rule-e57018fdd51c5"></a> `65_distributed_gemm`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/65_distributed_gemm/65_distributed_gemm.cu#L158)

<a id="rule-d81ed6023461b"></a> `65_distributed_gemm`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/65_distributed_gemm/65_distributed_gemm.cu#L158)

<a id="rule-95aa0ef22ddde"></a> `ampere_gemm_operand_reduction_fusion`。A 的对齐常量 `AlignmentA` 取 `8`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/23_ampere_gemm_operand_reduction_fusion/ampere_gemm_operand_reduction_fusion.cu#L105)

<a id="rule-ed57ecedfe9b8"></a> `ampere_gemm_operand_reduction_fusion`。A 的对齐常量 `AlignmentA` 取 `8`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/23_ampere_gemm_operand_reduction_fusion/ampere_gemm_operand_reduction_fusion.cu#L105)

<a id="rule-d86e253a15b69"></a> `gemm_permute`。A 的对齐常量 `AlignmentA` 取 `8`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/39_gemm_permute/gemm_permute.cu#L122)

<a id="rule-d35e43e3ae941"></a> `gemm_permute`。A 的对齐常量 `AlignmentA` 取 `8`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/39_gemm_permute/gemm_permute.cu#L122)

<a id="rule-248ac4c8f1936"></a> `ampere_gemm_universal_streamk`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/47_ampere_gemm_universal_streamk/ampere_gemm_universal_streamk.cu#L123)

<a id="rule-1bfe4c9937aeb"></a> `ampere_gemm_universal_streamk`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/47_ampere_gemm_universal_streamk/ampere_gemm_universal_streamk.cu#L123)

<a id="rule-3b3eccf8860cb"></a> `ampere_gemm_universal_streamk_broadcast`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/47_ampere_gemm_universal_streamk/ampere_gemm_universal_streamk_broadcast.cu#L106)

<a id="rule-9c3163400d239"></a> `ampere_gemm_universal_streamk_broadcast`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/47_ampere_gemm_universal_streamk/ampere_gemm_universal_streamk_broadcast.cu#L106)

<a id="rule-15f02f770d3fa"></a> `65_distributed_gemm`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/65_distributed_gemm/65_distributed_gemm.cu#L163)

<a id="rule-7808f5ed70cc7"></a> `65_distributed_gemm`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/65_distributed_gemm/65_distributed_gemm.cu#L164)

<a id="rule-af6fd8fcc1802"></a> `65_distributed_gemm`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/65_distributed_gemm/65_distributed_gemm.cu#L163)

<a id="rule-29c32e2916891"></a> `65_distributed_gemm`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/65_distributed_gemm/65_distributed_gemm.cu#L163)

<a id="rule-10b0a4aa39647"></a> `ampere_gemm_operand_reduction_fusion`。B 的对齐常量 `AlignmentB` 取 `8`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/23_ampere_gemm_operand_reduction_fusion/ampere_gemm_operand_reduction_fusion.cu#L108)

<a id="rule-374e8408cc309"></a> `ampere_gemm_operand_reduction_fusion`。B 的对齐常量 `AlignmentB` 取 `8`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/23_ampere_gemm_operand_reduction_fusion/ampere_gemm_operand_reduction_fusion.cu#L108)

<a id="rule-15c1a7cefdc3a"></a> `gemm_permute`。B 的对齐常量 `AlignmentB` 取 `8`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/39_gemm_permute/gemm_permute.cu#L123)

<a id="rule-01107582e590d"></a> `gemm_permute`。B 的对齐常量 `AlignmentB` 取 `8`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/39_gemm_permute/gemm_permute.cu#L123)

<a id="rule-a45233cfcb656"></a> `ampere_gemm_universal_streamk`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/47_ampere_gemm_universal_streamk/ampere_gemm_universal_streamk.cu#L128)

<a id="rule-dcd443a38089b"></a> `ampere_gemm_universal_streamk`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/47_ampere_gemm_universal_streamk/ampere_gemm_universal_streamk.cu#L128)

<a id="rule-4c81069e81a0b"></a> `ampere_gemm_universal_streamk_broadcast`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/47_ampere_gemm_universal_streamk/ampere_gemm_universal_streamk_broadcast.cu#L111)

<a id="rule-ae4bdae35ac4f"></a> `ampere_gemm_universal_streamk_broadcast`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/47_ampere_gemm_universal_streamk/ampere_gemm_universal_streamk_broadcast.cu#L111)

<a id="rule-a2c3efd7ccced"></a> `65_distributed_gemm`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/65_distributed_gemm/65_distributed_gemm.cu#L168)

<a id="rule-d810a5ffeae1c"></a> `65_distributed_gemm`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/65_distributed_gemm/65_distributed_gemm.cu#L169)

<a id="rule-b4a9bfc38d927"></a> `65_distributed_gemm`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/65_distributed_gemm/65_distributed_gemm.cu#L168)

<a id="rule-1603066ac0357"></a> `65_distributed_gemm`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/65_distributed_gemm/65_distributed_gemm.cu#L168)

<a id="rule-d68cc30217c33"></a> `ampere_sparse_tensorop_gemm_with_visitor`。C 的元素对齐 `AlignmentComputeEpilogue` 取 `128 / cutlass::sizeof_bits<ElementComputeEpilogue>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm_with_visitor.cu#L77)

<a id="rule-3a7b8360a958f"></a> `ampere_sparse_tensorop_gemm_with_visitor`。C 的元素对齐 `AlignmentComputeEpilogue` 取 `128 / cutlass::sizeof_bits<ElementComputeEpilogue>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm_with_visitor.cu#L77)

<a id="rule-8f40b2fafe929"></a> `gemm_permute`。C 的对齐常量 `AlignmentC` 取 `8`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/39_gemm_permute/gemm_permute.cu#L124)

<a id="rule-da270b212b4e0"></a> `gemm_permute`。C 的对齐常量 `AlignmentC` 取 `8`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/39_gemm_permute/gemm_permute.cu#L124)

<a id="rule-93f8871a35331"></a> `65_distributed_gemm`。D 的对齐常量 `AlignmentD` 取 `AlignmentC`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/65_distributed_gemm/65_distributed_gemm.cu#L173)

<a id="rule-f850a1dce8e84"></a> `65_distributed_gemm`。D 的对齐常量 `AlignmentD` 取 `AlignmentC`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/65_distributed_gemm/65_distributed_gemm.cu#L174)

<a id="rule-ec1322d6d66ad"></a> `65_distributed_gemm`。D 的对齐常量 `AlignmentD` 取 `AlignmentC`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/65_distributed_gemm/65_distributed_gemm.cu#L173)

<a id="rule-76e3c11ccfca7"></a> `65_distributed_gemm`。D 的对齐常量 `AlignmentD` 取 `AlignmentC`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/65_distributed_gemm/65_distributed_gemm.cu#L173)

<a id="rule-fcca33f410aa9"></a> `diagnostic_preparation`。MMA 组织 `COMMAND` 取 `('python3', '__atrex_diagnostic.py', 'request.json')`。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/evaluation/diagnostic_preparation.py#L15)

<a id="rule-c6a35d0d251c4"></a> `hgemm_mma`。MMA 组织 `MMA_K` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma.cu#L320)

<a id="rule-88f2fd2037f88"></a> `hgemm_mma`。MMA 组织 `MMA_K` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma.cu#L345)

<a id="rule-55a02fd920535"></a> `hgemm_mma_stage`。MMA 组织 `MMA_K` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage.cu#L1935)

<a id="rule-e0516cfae9c24"></a> `hgemm_mma_stage`。MMA 组织 `MMA_K` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage.cu#L2102)

<a id="rule-173c6e5332836"></a> `hgemm_mma_stage`。MMA 组织 `MMA_K` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage.cu#L2221)

<a id="rule-1a6c3a76659ed"></a> `hgemm_mma_stage`。MMA 组织 `MMA_K` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage.cu#L2347)

<a id="rule-d66c33d8cebfb"></a> `hgemm_mma_stage`。MMA 组织 `MMA_K` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage.cu#L2478)

<a id="rule-6bd21f27b4e2b"></a> `hgemm_mma_stage`。MMA 组织 `MMA_K` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage.cu#L2610)

<a id="rule-58043352cc7d1"></a> `hgemm_mma_stage_tn`。MMA 组织 `MMA_K` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage_tn.cu#L393)

<a id="rule-48cd7afa34954"></a> `hgemm_mma_stage_tn`。MMA 组织 `MMA_K` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage_tn.cu#L571)

<a id="rule-b985f809ea850"></a> `hgemm_mma_stage_swizzle`。MMA 组织 `MMA_K` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_swizzle.cu#L632)

<a id="rule-50b57d28f7866"></a> `hgemm_mma_stage_swizzle`。MMA 组织 `MMA_K` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_swizzle.cu#L822)

<a id="rule-5b9cbe5c04a4a"></a> `hgemm_mma_stage_tn_swizzle`。MMA 组织 `MMA_K` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_tn_swizzle.cu#L466)

<a id="rule-df8c720fc3f2c"></a> `hgemm_mma_stage_tn_swizzle`。MMA 组织 `MMA_K` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_tn_swizzle.cu#L648)

<a id="rule-dde08765b6cfe"></a> `hgemm_mma_stage_tn_swizzle_x2`。MMA 组织 `MMA_K` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_tn_swizzle_x2.cu#L653)

<a id="rule-f32fcac043d4c"></a> `hgemm_mma_stage_tn_swizzle_x2`。MMA 组织 `MMA_K` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_tn_swizzle_x2.cu#L835)

<a id="rule-1acf78e08dde7"></a> `hgemm_mma_stage_tn_swizzle_x4`。MMA 组织 `MMA_K` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_tn_swizzle_x4.cu#L685)

<a id="rule-aaeb43cabb0e7"></a> `hgemm_mma_stage_tn_swizzle_x4`。MMA 组织 `MMA_K` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_tn_swizzle_x4.cu#L906)

<a id="rule-7ef8258ccd8cf"></a> `hgemm_mma_swizzle`。MMA 组织 `MMA_K` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swizzle/hgemm_mma_swizzle.cu#L533)

<a id="rule-02f89fc3d91a3"></a> `hgemm_mma_swizzle`。MMA 组织 `MMA_K` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swizzle/hgemm_mma_swizzle.cu#L545)

<a id="rule-3a0e3bf9703bf"></a> `hgemm_mma_swizzle`。MMA 组织 `MMA_K` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swizzle/hgemm_mma_swizzle.cu#L557)

<a id="rule-69f1438c1bb70"></a> `hgemm_mma_swizzle`。MMA 组织 `MMA_K` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swizzle/hgemm_mma_swizzle.cu#L587)

<a id="rule-3ad78ae9e8906"></a> `mma_simple_swizzle`。MMA 组织 `MMA_K` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swizzle/mma_simple_swizzle.cu#L227)

<a id="rule-0b694b27cb11b"></a> `hgemm_mma`。MMA 组织 `MMA_M` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma.cu#L318)

<a id="rule-ed8ae2c561cdc"></a> `hgemm_mma`。MMA 组织 `MMA_M` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma.cu#L343)

<a id="rule-bc40c63ee2d0d"></a> `hgemm_mma_stage`。MMA 组织 `MMA_M` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage.cu#L1933)

<a id="rule-a93a7538f8944"></a> `hgemm_mma_stage`。MMA 组织 `MMA_M` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage.cu#L2100)

<a id="rule-a632bef75927c"></a> `hgemm_mma_stage`。MMA 组织 `MMA_M` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage.cu#L2219)

<a id="rule-669aa05b83fdb"></a> `hgemm_mma_stage`。MMA 组织 `MMA_M` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage.cu#L2345)

<a id="rule-18c511bb63b7d"></a> `hgemm_mma_stage`。MMA 组织 `MMA_M` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage.cu#L2476)

<a id="rule-56ec6ceeb8955"></a> `hgemm_mma_stage`。MMA 组织 `MMA_M` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage.cu#L2608)

<a id="rule-28f183153cf03"></a> `hgemm_mma_stage_tn`。MMA 组织 `MMA_M` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage_tn.cu#L391)

<a id="rule-81fee3048c9c8"></a> `hgemm_mma_stage_tn`。MMA 组织 `MMA_M` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage_tn.cu#L569)

<a id="rule-55b0a732fda92"></a> `hgemm_mma_stage_swizzle`。MMA 组织 `MMA_M` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_swizzle.cu#L630)

<a id="rule-8d870d3441935"></a> `hgemm_mma_stage_swizzle`。MMA 组织 `MMA_M` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_swizzle.cu#L820)

<a id="rule-e06aaae773dc1"></a> `hgemm_mma_stage_tn_swizzle`。MMA 组织 `MMA_M` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_tn_swizzle.cu#L464)

<a id="rule-005fb6fca07d4"></a> `hgemm_mma_stage_tn_swizzle`。MMA 组织 `MMA_M` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_tn_swizzle.cu#L646)

<a id="rule-9329cb5a738fd"></a> `hgemm_mma_stage_tn_swizzle_x2`。MMA 组织 `MMA_M` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_tn_swizzle_x2.cu#L651)

<a id="rule-030c2296ac977"></a> `hgemm_mma_stage_tn_swizzle_x2`。MMA 组织 `MMA_M` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_tn_swizzle_x2.cu#L833)

<a id="rule-ac50afb198d3e"></a> `hgemm_mma_stage_tn_swizzle_x4`。MMA 组织 `MMA_M` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_tn_swizzle_x4.cu#L683)

<a id="rule-f884ef1f5e740"></a> `hgemm_mma_stage_tn_swizzle_x4`。MMA 组织 `MMA_M` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_tn_swizzle_x4.cu#L904)

<a id="rule-f0f785af9fa7c"></a> `hgemm_mma_swizzle`。MMA 组织 `MMA_M` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swizzle/hgemm_mma_swizzle.cu#L531)

<a id="rule-915b6acb22968"></a> `hgemm_mma_swizzle`。MMA 组织 `MMA_M` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swizzle/hgemm_mma_swizzle.cu#L543)

<a id="rule-e7c65518f34b5"></a> `hgemm_mma_swizzle`。MMA 组织 `MMA_M` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swizzle/hgemm_mma_swizzle.cu#L555)

<a id="rule-5a02047ff1b95"></a> `hgemm_mma_swizzle`。MMA 组织 `MMA_M` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swizzle/hgemm_mma_swizzle.cu#L585)

<a id="rule-4d52d05bff742"></a> `mma_simple_swizzle`。MMA 组织 `MMA_M` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swizzle/mma_simple_swizzle.cu#L225)

<a id="rule-5cd999ed5e60f"></a> `hgemm_mma`。MMA 组织 `MMA_N` 取 `8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma.cu#L319)

<a id="rule-7fabc4f7b84ab"></a> `hgemm_mma`。MMA 组织 `MMA_N` 取 `8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma.cu#L344)

<a id="rule-22922f69e8a10"></a> `hgemm_mma_stage`。MMA 组织 `MMA_N` 取 `8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage.cu#L1934)

<a id="rule-6f2a42f206653"></a> `hgemm_mma_stage`。MMA 组织 `MMA_N` 取 `8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage.cu#L2101)

<a id="rule-f47081cdbc28f"></a> `hgemm_mma_stage`。MMA 组织 `MMA_N` 取 `8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage.cu#L2220)

<a id="rule-36ac0b7f917e3"></a> `hgemm_mma_stage`。MMA 组织 `MMA_N` 取 `8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage.cu#L2346)

<a id="rule-0dbf05fac1f1b"></a> `hgemm_mma_stage`。MMA 组织 `MMA_N` 取 `8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage.cu#L2477)

<a id="rule-864e306327d8c"></a> `hgemm_mma_stage`。MMA 组织 `MMA_N` 取 `8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage.cu#L2609)

<a id="rule-ca466ea9392d6"></a> `hgemm_mma_stage_tn`。MMA 组织 `MMA_N` 取 `8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage_tn.cu#L392)

<a id="rule-55544a526ac6b"></a> `hgemm_mma_stage_tn`。MMA 组织 `MMA_N` 取 `8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage_tn.cu#L570)

<a id="rule-5c573c23f579c"></a> `hgemm_mma_stage_swizzle`。MMA 组织 `MMA_N` 取 `8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_swizzle.cu#L631)

<a id="rule-b318577cefca1"></a> `hgemm_mma_stage_swizzle`。MMA 组织 `MMA_N` 取 `8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_swizzle.cu#L821)

<a id="rule-017b8710180ce"></a> `hgemm_mma_stage_tn_swizzle`。MMA 组织 `MMA_N` 取 `8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_tn_swizzle.cu#L465)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
