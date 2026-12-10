# SM120 · 内核配置如何取值（4）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-5efb8c38886ba"></a> `_sparse_mla_sm120`。块配置 `_DECODE_DSV3_2_PAGE_BLOCK_SIZE` 取 `64`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_sparse_mla_sm120.py#L125)

<a id="rule-1a72ad99c70f7"></a> `_sparse_mla_sm120`。块配置 `_DECODE_DSV4_PAGE_BLOCK_SIZE` 取 `64`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_sparse_mla_sm120.py#L98)

<a id="rule-b8efdff97492e"></a> `bench_sparse_mla_sm120`。块配置 `_PAGE_BLOCK_SIZE_DSV4` 取 `64`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_sparse_mla_sm120.py#L52)

<a id="rule-823124d734992"></a> `nvfp4_attention_sm120`。块配置 `_TOKEN_BLOCK_SIZE` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/nvfp4_attention_sm120.py#L31)

<a id="rule-a695b0ec35e06"></a> `mla_sm120`。块配置 `multiBlockMinNbTilesPerCta` 取 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mla_sm120.cu#L60)

<a id="rule-eeb8075448d6c"></a> `mla_sm120`。块配置 `multiBlockMinNbTiles` 取 `multiBlockMinNbTilesPerCta * 2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mla_sm120.cu#L61)

<a id="rule-6774b4aaaec4b"></a> `sm120_gemm_f8_f8_f32_tensor_op_group_gemm`。对齐要求 `Alignment` 取 `128 / cutlass::sizeof_bits<ElementA>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f8_f8_f32_tensor_op_group_gemm.cu#L78)

<a id="rule-c8ec7bf28d0bd"></a> `sm120_gemm_f8_f8_f32_tensor_op_group_gemm`。对齐要求 `Alignment` 取 `128 / cutlass::sizeof_bits<ElementA>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f8_f8_f32_tensor_op_group_gemm.cu#L126)

<a id="rule-7df18e0367c8f"></a> `sm120_gemm_f8_f8_f32_tensor_op_group_gemm`。对齐要求 `Alignment` 取 `128 / cutlass::sizeof_bits<ElementA>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f8_f8_f32_tensor_op_group_gemm.cu#L174)

<a id="rule-dbe62ebb12ec4"></a> `sm120_gemm_f8_f8_f32_tensor_op_group_gemm`。对齐要求 `Alignment` 取 `128 / cutlass::sizeof_bits<ElementA>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f8_f8_f32_tensor_op_group_gemm.cu#L222)

<a id="rule-8732dd9827914"></a> `sm120_gemm_f8_f8_f32_tensor_op_group_gemm`。对齐要求 `Alignment` 取 `128 / cutlass::sizeof_bits<ElementA>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f8_f8_f32_tensor_op_group_gemm.cu#L274)

<a id="rule-17d04837a48e5"></a> `sm120_gemm_f8_f8_f32_tensor_op_group_gemm`。对齐要求 `Alignment` 取 `128 / cutlass::sizeof_bits<ElementA>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f8_f8_f32_tensor_op_group_gemm.cu#L322)

<a id="rule-b543c24f47e6f"></a> `sm120_gemm_f8_f8_f16_tensor_op`。对齐要求 `Alignment` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f8_f8_f16_tensor_op.cu#L71)

<a id="rule-4468c20915faa"></a> `sm120_gemm_f8_f8_f16_tensor_op`。对齐要求 `Alignment` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f8_f8_f16_tensor_op.cu#L71)

<a id="rule-8b7fa5dff225f"></a> `sm120_gemm_f8_f8_f32_tensor_op`。对齐要求 `Alignment` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f8_f8_f32_tensor_op.cu#L71)

<a id="rule-72e4f6c280d9c"></a> `sm120_gemm_f8_f8_f32_tensor_op`。对齐要求 `Alignment` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f8_f8_f32_tensor_op.cu#L71)

<a id="rule-47748d6ba3fa8"></a> `cute_sm120_mxfp8_op`。对齐要求 `kAlignment` 取 `4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/cute_sm120_mxfp8_op.cu#L75)

<a id="rule-779da01c764d8"></a> `cute_sm120_mxfp8_op`。对齐要求 `kTmaScaleAlignment` 取 `kTmaAlignmentBytes / kPackedScaleBytes`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/cute_sm120_mxfp8_op.cu#L83)

<a id="rule-dda6af1c1f35d"></a> `nvfp4_attention_sm120`。数据类型 `_SUPPORTED_OUT_DTYPES` 取 `(torch.float16, torch.bfloat16)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/nvfp4_attention_sm120.py#L34)

<a id="rule-709fe13d27e2b"></a> `nvfp4_attention_sm120`。数据类型 `_SUPPORTED_QKV_DTYPES` 取 `(torch.float16, torch.bfloat16)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/nvfp4_attention_sm120.py#L33)

<a id="rule-53efeb919b86b"></a> `fp8_quant`。步幅 `BF16_STRIDE` 取 `KV::Q_NOPE_BF16_STRIDE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/common/fp8_quant.cuh#L53)

<a id="rule-25b3c80ee2809"></a> `xv_rope_mma`。步幅 `GROUP_STRIDE` 取 `HPB * BI`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/common/xv_rope_mma.cuh#L140)

<a id="rule-10fdb9127cf0e"></a> `fp8_quant`。步幅 `Q_NOPE_STRIDE` 取 `KV::Q_NOPE_STRIDE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/common/fp8_quant.cuh#L73)

<a id="rule-f8cc6a1d9e249"></a> `fp8_quant`。缩放项 `NUM_SCALES` 取 `KV::NUM_SCALES`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/common/fp8_quant.cuh#L75)

<a id="rule-a802b6fb80c9c"></a> `gemm_groupwise_sm120`。缩放项 `SCALE_GRANULARITY_K` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/gemm_groupwise_sm120.cu#L36)

<a id="rule-a6ae881611759"></a> `group_gemm_fp8_groupwise_sm120`。缩放项 `SCALE_GRANULARITY_K` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/group_gemm_fp8_groupwise_sm120.cu#L34)

<a id="rule-9c9b94380ff3a"></a> `gemm_groupwise_sm120`。缩放项 `SCALE_GRANULARITY_M` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/gemm_groupwise_sm120.cu#L50)

<a id="rule-ae81b11f2dd6b"></a> `group_gemm_fp8_groupwise_sm120`。缩放项 `SCALE_GRANULARITY_M` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/group_gemm_fp8_groupwise_sm120.cu#L48)

<a id="rule-078a990f83693"></a> `gemm_groupwise_sm120`。缩放项 `SCALE_GRANULARITY_M` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/gemm_groupwise_sm120.cu#L46)

<a id="rule-990fe2a360929"></a> `group_gemm_fp8_groupwise_sm120`。缩放项 `SCALE_GRANULARITY_M` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/group_gemm_fp8_groupwise_sm120.cu#L44)

<a id="rule-64b78a96ea558"></a> `gemm_groupwise_sm120`。缩放项 `SCALE_GRANULARITY_N` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/gemm_groupwise_sm120.cu#L47)

<a id="rule-5b1edaa4737f9"></a> `gemm_groupwise_sm120`。缩放项 `SCALE_GRANULARITY_N` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/gemm_groupwise_sm120.cu#L51)

<a id="rule-8ed767ef5ad52"></a> `group_gemm_fp8_groupwise_sm120`。缩放项 `SCALE_GRANULARITY_N` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/group_gemm_fp8_groupwise_sm120.cu#L45)

<a id="rule-3fcec8a32e0a4"></a> `group_gemm_fp8_groupwise_sm120`。缩放项 `SCALE_GRANULARITY_N` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/group_gemm_fp8_groupwise_sm120.cu#L49)

<a id="rule-67d2fd7a49229"></a> `gemm_groupwise_sm120`。缩放项 `SCALE_MAJOR_K` 取 `false`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/gemm_groupwise_sm120.cu#L66)

<a id="rule-8a9426a65a500"></a> `group_gemm_fp8_groupwise_sm120`。缩放项 `SCALE_MAJOR_K` 取 `false`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/group_gemm_fp8_groupwise_sm120.cu#L64)

<a id="rule-38188ea7ce505"></a> `gemm_groupwise_sm120`。缩放项 `SCALE_MAJOR_K` 取 `true`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/gemm_groupwise_sm120.cu#L63)

<a id="rule-c45a4a62453c0"></a> `group_gemm_fp8_groupwise_sm120`。缩放项 `SCALE_MAJOR_K` 取 `true`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/group_gemm_fp8_groupwise_sm120.cu#L61)

<a id="rule-8f9466ee4a1d5"></a> `cute_sm120_mxfp8_op`。缩放项 `kPackedScaleBytes` 取 `sizeof(int32_t)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/cute_sm120_mxfp8_op.cu#L80)

<a id="rule-259ad5feffad5"></a> `cute_sm120_mxfp8_op`。缩放项 `kScaleElementBytes` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/cute_sm120_mxfp8_op.cu#L81)

<a id="rule-c75bf538fdc19"></a> `cute_sm120_mxfp8_op`。缩放项 `kScalePackFactor` 取 `kPackedScaleBytes / kScaleElementBytes`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/cute_sm120_mxfp8_op.cu#L82)

<a id="rule-f8338cd8bc2a0"></a> `benchmark_sm120_cluster`。分支 `__name__ == '__main__'；args.dtype`。数据类型 `dtypes` 取 `[(str(args.dtype), cutlass_torch.dtype(args.dtype))]`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/benchmarks/benchmark_sm120_cluster.py#L261)

<a id="rule-c105b5b9966fa"></a> `benchmark_sm120_cluster`。分支 `__name__ == '__main__'；非（args.dtype）`。数据类型 `dtypes` 取 `[('BFloat16', torch.bfloat16), ('Float32', torch.float32)]`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/benchmarks/benchmark_sm120_cluster.py#L263)

<a id="rule-c05e8e2717e88"></a> `::Consumer::compute`。tile 配置 `tileNbInstK` 取 `exactDiv(tokensPerTile, kernelQmmaShape.k)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mla_sm120.cu#L1171)

<a id="rule-ab437767493bb"></a> `::Consumer::compute`。warp 配置 `warpTileNbAtomBx2` 取 `exactDiv(warpTile.x, kernelQmmaShape.n * 2)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mla_sm120.cu#L1172)

<a id="rule-07c00d947dc34"></a> `::Consumer::compute`。分支 `条件分支 (is_bf16)`。warp 配置 `nbVPartsPerWarp` 取 `exactDiv(warpTile.x, partElemsV)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mla_sm120.cu#L1261)

<a id="rule-1a6c13294441f"></a> `::CutlassFP8GroupwiseScaledGroupGEMMSM120`。分支 `编译分支 FLASHINFER_GROUP_GEMM_FP8_GROUPWISE_SM120_CUH_，编译分支 defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED)`。C 的对齐常量 `AlignmentC` 取 `0`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm_fp8_groupwise_sm120.cuh#L118)

<a id="rule-66f749895032e"></a> `::CutlassGroupwiseScaledGEMMSM120`。分支 `编译分支 FLASHINFER_GEMM_GEMM_GROUPWISE_SM120_CUH_，编译分支 defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED)`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/gemm_groupwise_sm120.cuh#L55)

<a id="rule-72f3d41088bb3"></a> `::CutlassGroupwiseScaledGEMMSM120`。分支 `编译分支 FLASHINFER_GEMM_GEMM_GROUPWISE_SM120_CUH_，编译分支 defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED)`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/gemm_groupwise_sm120.cuh#L59)

<a id="rule-b8899d204d29c"></a> `::CutlassGroupwiseScaledGEMMSM120`。分支 `编译分支 FLASHINFER_GEMM_GEMM_GROUPWISE_SM120_CUH_，编译分支 defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED)`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/gemm_groupwise_sm120.cuh#L63)

<a id="rule-053e4ba98feb4"></a> `::CutlassGroupwiseScaledGEMMSM120`。分支 `编译分支 FLASHINFER_GEMM_GEMM_GROUPWISE_SM120_CUH_，编译分支 defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED)`。D 的对齐常量 `AlignmentD` 取 `AlignmentC`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/gemm_groupwise_sm120.cuh#L67)

<a id="rule-ab2702d5f0e60"></a> `::SparseMlaSm120DecodeDsv4`。块配置 `page_block_size` 取 `kv_layout.page_block_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/sparse_mla_sm120_jit_binding.cu#L118)

<a id="rule-4a3f5ffd6c630"></a> `::SparseMlaSm120PagedAttention`。块配置 `page_block_size` 取 `kv_layout.page_block_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/sparse_mla_sm120.cu#L176)

<a id="rule-64055297ef89e"></a> `::attention_kernel_ws`。块配置 `kBlockMPerWG` 取 `Ktraits::kBlockMPerWG`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/kernel/attention_kernel.h#L73)

<a id="rule-992861e80d9ac"></a> `::attention_kernel_ws`。块配置 `kBlockM` 取 `Ktraits::kBlockM`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/kernel/attention_kernel.h#L72)

<a id="rule-c61943ecac363"></a> `::attention_kernel_ws`。线程数 `NumAllConsumerThreads` 取 `NumConsumerGroups * NumMmaThreads`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/kernel/attention_kernel.h#L111)

<a id="rule-8d0ab5ec7da44"></a> `::attention_kernel_ws`。线程数 `NumCopyThreads` 取 `cutlass::NumThreadsPerWarpGroup`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/kernel/attention_kernel.h#L70)

<a id="rule-de0ab35992527"></a> `::attention_kernel_ws`。线程数 `NumMmaThreads` 取 `size(typename Ktraits::TiledMmaQK{})`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/kernel/attention_kernel.h#L69)

<a id="rule-7b9ae941bbfda"></a> `::can_implement`。对齐要求 `tma_alignment_bits_A` 取 `cutlass::detail::get_input_alignment_bits<ElementA, IsF8F6F4>()`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L464)

<a id="rule-9093e839900fe"></a> `::can_implement`。对齐要求 `tma_alignment_bits_A` 取 `cutlass::detail::get_input_alignment_bits<ElementA, IsF8F6F4>()`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L394)

<a id="rule-c2aa0d9703a4b"></a> `::can_implement`。对齐要求 `tma_alignment_bits_A` 取 `cutlass::detail::get_input_alignment_bits<ElementA, IsF8F6F4>()`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L388)

<a id="rule-e556d3734a688"></a> `::can_implement`。对齐要求 `tma_alignment_bits_A` 取 `cutlass::detail::get_input_alignment_bits<ElementA, IsF8F6F4>()`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_tma.hpp#L284)

<a id="rule-c4f81bd723efe"></a> `::can_implement`。对齐要求 `tma_alignment_bits_A` 取 `cutlass::detail::get_input_alignment_bits<ElementA, IsF8F6F4>()`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L332)

<a id="rule-04db9aa1aff08"></a> `::can_implement`。对齐要求 `tma_alignment_bits_A` 取 `cutlass::detail::get_input_alignment_bits<ElementA, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L464)

<a id="rule-5a5f93f64c642"></a> `::can_implement`。对齐要求 `tma_alignment_bits_A` 取 `cutlass::detail::get_input_alignment_bits<ElementA, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L464)

<a id="rule-46f52aa784820"></a> `::can_implement`。对齐要求 `tma_alignment_bits_A` 取 `cutlass::detail::get_input_alignment_bits<ElementA, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L475)

<a id="rule-9f7bfd17b9f95"></a> `::can_implement`。对齐要求 `tma_alignment_bits_A` 取 `cutlass::detail::get_input_alignment_bits<ElementA, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L405)

<a id="rule-5972f8d83598c"></a> `::can_implement`。对齐要求 `tma_alignment_bits_A` 取 `cutlass::detail::get_input_alignment_bits<ElementA, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L394)

<a id="rule-4e5feb5b154e5"></a> `::can_implement`。对齐要求 `tma_alignment_bits_A` 取 `cutlass::detail::get_input_alignment_bits<ElementA, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L394)

<a id="rule-913aa9f5b503a"></a> `::can_implement`。对齐要求 `tma_alignment_bits_A` 取 `cutlass::detail::get_input_alignment_bits<ElementA, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L449)

<a id="rule-14133731af8e6"></a> `::can_implement`。对齐要求 `tma_alignment_bits_A` 取 `cutlass::detail::get_input_alignment_bits<ElementA, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L450)

<a id="rule-5317f8243e2ea"></a> `::can_implement`。对齐要求 `tma_alignment_bits_A` 取 `cutlass::detail::get_input_alignment_bits<ElementA, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L450)

<a id="rule-7958463aee1ee"></a> `::can_implement`。对齐要求 `tma_alignment_bits_A` 取 `cutlass::detail::get_input_alignment_bits<ElementA, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L450)

<a id="rule-5979fa703ebcb"></a> `::can_implement`。对齐要求 `tma_alignment_bits_A` 取 `cutlass::detail::get_input_alignment_bits<ElementA, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma.hpp#L332)

<a id="rule-cd2bd32bf66e4"></a> `::can_implement`。对齐要求 `tma_alignment_bits_A` 取 `cutlass::detail::get_input_alignment_bits<ElementA, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L388)

<a id="rule-5172503653483"></a> `::can_implement`。对齐要求 `tma_alignment_bits_A` 取 `cutlass::detail::get_input_alignment_bits<ElementA, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L388)

<a id="rule-c47e50c462150"></a> `::can_implement`。对齐要求 `tma_alignment_bits_A` 取 `cutlass::detail::get_input_alignment_bits<ElementA, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L388)

<a id="rule-c28fdd00fa9bb"></a> `::can_implement`。对齐要求 `tma_alignment_bits_A` 取 `cutlass::detail::get_input_alignment_bits<ElementA, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_tma.hpp#L284)

<a id="rule-8230be2914466"></a> `::can_implement`。对齐要求 `tma_alignment_bits_A` 取 `cutlass::detail::get_input_alignment_bits<ElementA, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_tma.hpp#L284)

<a id="rule-1b37680c74291"></a> `::can_implement`。对齐要求 `tma_alignment_bits_A` 取 `cutlass::detail::get_input_alignment_bits<ElementA, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L332)

<a id="rule-7bbb9704e3330"></a> `::can_implement`。对齐要求 `tma_alignment_bits_A` 取 `cutlass::detail::get_input_alignment_bits<ElementA, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L332)

<a id="rule-2fc2985ec6b52"></a> `::can_implement`。对齐要求 `tma_alignment_bits_A` 取 `cutlass::detail::get_input_alignment_bits<ElementA, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L332)

<a id="rule-1fc3c6fda65ec"></a> `::can_implement`。对齐要求 `tma_alignment_bits_A` 取 `cutlass::detail::get_input_alignment_bits<ElementA, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L367)

<a id="rule-7e3b82d475fae"></a> `::can_implement`。对齐要求 `tma_alignment_bits_A` 取 `cutlass::detail::get_input_alignment_bits<ElementA, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L367)

<a id="rule-f3e86ed29911f"></a> `::can_implement`。对齐要求 `tma_alignment_bits_A` 取 `cutlass::detail::get_input_alignment_bits<ElementA, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L367)

<a id="rule-642f7466bcc79"></a> `::can_implement`。对齐要求 `tma_alignment_bits_B` 取 `cutlass::detail::get_input_alignment_bits<ElementB, IsF8F6F4>()`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L465)

<a id="rule-0f1cceb2abb15"></a> `::can_implement`。对齐要求 `tma_alignment_bits_B` 取 `cutlass::detail::get_input_alignment_bits<ElementB, IsF8F6F4>()`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L395)

<a id="rule-d86ad47b3198b"></a> `::can_implement`。对齐要求 `tma_alignment_bits_B` 取 `cutlass::detail::get_input_alignment_bits<ElementB, IsF8F6F4>()`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L389)

<a id="rule-0f46a6e58cdfc"></a> `::can_implement`。对齐要求 `tma_alignment_bits_B` 取 `cutlass::detail::get_input_alignment_bits<ElementB, IsF8F6F4>()`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_tma.hpp#L285)

<a id="rule-cc733d4682345"></a> `::can_implement`。对齐要求 `tma_alignment_bits_B` 取 `cutlass::detail::get_input_alignment_bits<ElementB, IsF8F6F4>()`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L333)

<a id="rule-61ca152b5dcca"></a> `::can_implement`。对齐要求 `tma_alignment_bits_B` 取 `cutlass::detail::get_input_alignment_bits<ElementB, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L465)

<a id="rule-1b2955d4abebc"></a> `::can_implement`。对齐要求 `tma_alignment_bits_B` 取 `cutlass::detail::get_input_alignment_bits<ElementB, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L465)

<a id="rule-caad781673668"></a> `::can_implement`。对齐要求 `tma_alignment_bits_B` 取 `cutlass::detail::get_input_alignment_bits<ElementB, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L476)

<a id="rule-b24457e3b7bdf"></a> `::can_implement`。对齐要求 `tma_alignment_bits_B` 取 `cutlass::detail::get_input_alignment_bits<ElementB, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L406)

<a id="rule-5123ed3c4711f"></a> `::can_implement`。对齐要求 `tma_alignment_bits_B` 取 `cutlass::detail::get_input_alignment_bits<ElementB, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L395)

<a id="rule-3c25bb2f28e54"></a> `::can_implement`。对齐要求 `tma_alignment_bits_B` 取 `cutlass::detail::get_input_alignment_bits<ElementB, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L395)

<a id="rule-d7299cc57b1df"></a> `::can_implement`。对齐要求 `tma_alignment_bits_B` 取 `cutlass::detail::get_input_alignment_bits<ElementB, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L450)

<a id="rule-5ee3a7d8880cd"></a> `::can_implement`。对齐要求 `tma_alignment_bits_B` 取 `cutlass::detail::get_input_alignment_bits<ElementB, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L451)

<a id="rule-96833e8801a57"></a> `::can_implement`。对齐要求 `tma_alignment_bits_B` 取 `cutlass::detail::get_input_alignment_bits<ElementB, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L451)

<a id="rule-272db476a33dd"></a> `::can_implement`。对齐要求 `tma_alignment_bits_B` 取 `cutlass::detail::get_input_alignment_bits<ElementB, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L451)

[返回SM120 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-261ba1053)
