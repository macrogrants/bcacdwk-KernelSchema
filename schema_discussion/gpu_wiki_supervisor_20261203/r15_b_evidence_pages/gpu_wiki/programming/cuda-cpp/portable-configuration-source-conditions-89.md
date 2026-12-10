# PORTABLE · 内核配置如何取值（89）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-4724a506b162f"></a> `NumericArrayConverter<cutlass::half_t, cutlass::int4b_t, N, Round>::PackedResultType packed_convert`。缩放项 `hfma_scale_rep` 取 `0x2C003C00`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/numeric_conversion.h#L3077)

<a id="rule-480f51d6406a8"></a> `NumericArrayConverter<cutlass::half_t, cutlass::int4b_t, N, Round>::PackedResultType packed_convert`。缩放项 `hfma_scale_rep` 取 `0x2C003C00`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L6883)

<a id="rule-e4f835f835961"></a> `NumericArrayConverter<cutlass::half_t, cutlass::int4b_t, N, Round>::PackedResultType packed_convert`。缩放项 `hfma_scale_rep` 取 `0x2C003C00`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L5836)

<a id="rule-a042f2c9667cf"></a> `NumericArrayConverter<cutlass::half_t, cutlass::int4b_t, N, Round>::PackedResultType packed_convert`。缩放项 `hfma_scale_rep` 取 `0x2C003C00`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L5952)

<a id="rule-c40154993c589"></a> `NumericArrayConverter<cutlass::half_t, cutlass::int4b_t, N, Round>::PackedResultType packed_convert`。缩放项 `hfma_scale_rep` 取 `0x2C003C00`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L5952)

<a id="rule-64807ca094229"></a> `NumericArrayConverter<cutlass::half_t, cutlass::int4b_t, N, Round>::PackedResultType packed_convert`。缩放项 `hfma_scale_rep` 取 `0x2C003C00`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L6902)

<a id="rule-7a23bb91e3cf8"></a> `NumericArrayConverter<cutlass::half_t, cutlass::uint2b_t, N, Round>::PackedResultType packed_convert`。缩放项 `hfma_scale_rep` 取 `0x34003C00`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L6739)

<a id="rule-cfd6467eeefd5"></a> `NumericArrayConverter<cutlass::half_t, cutlass::uint2b_t, N, Round>::PackedResultType packed_convert`。缩放项 `hfma_scale_rep` 取 `0x34003C00`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L5692)

<a id="rule-2655530ba113f"></a> `NumericArrayConverter<cutlass::half_t, cutlass::uint2b_t, N, Round>::PackedResultType packed_convert`。缩放项 `hfma_scale_rep` 取 `0x34003C00`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L5808)

<a id="rule-b93c90d431315"></a> `NumericArrayConverter<cutlass::half_t, cutlass::uint2b_t, N, Round>::PackedResultType packed_convert`。缩放项 `hfma_scale_rep` 取 `0x34003C00`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L5808)

<a id="rule-f3ce59186ced6"></a> `NumericArrayConverter<cutlass::half_t, cutlass::uint2b_t, N, Round>::PackedResultType packed_convert`。缩放项 `hfma_scale_rep` 取 `0x34003C00`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L6758)

<a id="rule-43ddd1fb19b92"></a> `NumericArrayConverter<cutlass::half_t, cutlass::uint4b_t, N, Round>::PackedResultType packed_convert`。缩放项 `hfma_scale` 取 `0x2C003C00`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L7013)

<a id="rule-05b46a4302904"></a> `NumericArrayConverter<cutlass::half_t, cutlass::uint4b_t, N, Round>::PackedResultType packed_convert`。缩放项 `hfma_scale` 取 `0x2C003C00`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L5966)

<a id="rule-d322d4f254a32"></a> `NumericArrayConverter<cutlass::half_t, cutlass::uint4b_t, N, Round>::PackedResultType packed_convert`。缩放项 `hfma_scale` 取 `0x2C003C00`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L6082)

<a id="rule-61ba85c252c8b"></a> `NumericArrayConverter<cutlass::half_t, cutlass::uint4b_t, N, Round>::PackedResultType packed_convert`。缩放项 `hfma_scale` 取 `0x2C003C00`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L6082)

<a id="rule-0f353c3236703"></a> `NumericArrayConverter<cutlass::half_t, cutlass::uint4b_t, N, Round>::PackedResultType packed_convert`。缩放项 `hfma_scale` 取 `0x2C003C00`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L7032)

<a id="rule-22619668967f2"></a> `OperationBase.__init__`。tile 配置 `self.tile_description` 取 `None`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/op/op.py#L75)

<a id="rule-9fd02af95a787"></a> `OperationBase.__init__`。tile 配置 `self.tile_description` 取 `None`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/op/op.py#L76)

<a id="rule-8b8a2bd0c453a"></a> `OperationBase.__init__`。tile 配置 `self.tile_description` 取 `None`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/op/op.py#L76)

<a id="rule-8219eede41298"></a> `OperationBase.epilogue_visitor`。流水级数 `mainloop_stages` 取 `(smem_capacity_bytes - epilogue_smem_bytes) // mainloop_smem_per_stage`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/op/op.py#L412)

<a id="rule-3fcc5fd20243b"></a> `OperationBase.epilogue_visitor`。流水级数 `mainloop_stages` 取 `(smem_capacity_bytes - epilogue_smem_bytes) // mainloop_smem_per_stage`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/op/op.py#L413)

<a id="rule-8e0f9470895e2"></a> `OperationBase.epilogue_visitor`。流水级数 `mainloop_stages` 取 `(smem_capacity_bytes - epilogue_smem_bytes) // mainloop_smem_per_stage`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/op/op.py#L413)

<a id="rule-99d4e160f3e85"></a> `OptimizationProfile.get_opt_shapes`。几何形状 `opt_shapes` 取 `[]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/autotuner.py#L367)

<a id="rule-9eb04981f3897"></a> `Options`。对齐要求 `Alignment` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/27_ampere_3xtf32_fast_accurate_tensorop_gemm/27_ampere_3xtf32_fast_accurate_tensorop_gemm.cu#L276)

<a id="rule-d8a73ec0ee621"></a> `Options`。对齐要求 `Alignment` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/27_ampere_3xtf32_fast_accurate_tensorop_gemm/27_ampere_3xtf32_fast_accurate_tensorop_gemm.cu#L276)

<a id="rule-2d23b92448be3"></a> `Options`。对齐要求 `Alignment` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/33_ampere_3xtf32_tensorop_symm/ampere_3xtf32_tensorop_symm.cu#L211)

<a id="rule-f4013917d58a2"></a> `Options`。对齐要求 `Alignment` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/33_ampere_3xtf32_tensorop_symm/ampere_3xtf32_tensorop_symm.cu#L211)

<a id="rule-60568d977d3ad"></a> `Options`。流水级数 `NumStages` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/21_quaternion_gemm/quaternion_gemm.cu#L211)

<a id="rule-94b18b9fad1ea"></a> `Options`。流水级数 `NumStages` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/21_quaternion_gemm/quaternion_gemm.cu#L211)

<a id="rule-43728fb7200ef"></a> `Options`。流水级数 `NumStages` 取 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/27_ampere_3xtf32_fast_accurate_tensorop_gemm/27_ampere_3xtf32_fast_accurate_tensorop_gemm.cu#L274)

<a id="rule-d68c25d4bddc8"></a> `Options`。流水级数 `NumStages` 取 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/27_ampere_3xtf32_fast_accurate_tensorop_gemm/27_ampere_3xtf32_fast_accurate_tensorop_gemm.cu#L274)

<a id="rule-9eb7cab384b9f"></a> `Options`。流水级数 `NumStages` 取 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/29_ampere_3xtf32_fast_accurate_tensorop_complex_gemm/29_3xtf32_complex_gemm.cu#L237)

<a id="rule-3dfae18a7badd"></a> `Options`。流水级数 `NumStages` 取 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/29_ampere_3xtf32_fast_accurate_tensorop_complex_gemm/29_3xtf32_complex_gemm.cu#L237)

<a id="rule-96b2081013c64"></a> `Options`。流水级数 `NumStages` 取 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/33_ampere_3xtf32_tensorop_symm/ampere_3xtf32_tensorop_symm.cu#L209)

<a id="rule-e722117f37eb4"></a> `Options`。流水级数 `NumStages` 取 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/33_ampere_3xtf32_tensorop_symm/ampere_3xtf32_tensorop_symm.cu#L209)

<a id="rule-b95105cc23a5d"></a> `Options`。流水级数 `NumStages` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/14_ampere_tf32_tensorop_gemm/ampere_tf32_tensorop_gemm.cu#L210)

<a id="rule-3083893538681"></a> `Options`。流水级数 `NumStages` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/14_ampere_tf32_tensorop_gemm/ampere_tf32_tensorop_gemm.cu#L210)

<a id="rule-7da792688de01"></a> `Options`。流水级数 `NumStages` 取 `5`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/36_gather_scatter_fusion/gather_scatter_fusion.cu#L235)

<a id="rule-4808f5784b468"></a> `Options`。流水级数 `NumStages` 取 `5`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/36_gather_scatter_fusion/gather_scatter_fusion.cu#L235)

<a id="rule-7afd35d890699"></a> `Options`。流水级数 `NumStages` 取 `5`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/36_gather_scatter_fusion/gather_scatter_fusion.cu#L235)

<a id="rule-b1f5c99708aaa"></a> `OutputTileThreadLayout`。流水级数 `Stages` 取 `Stages_`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/fusion/visitor_2x.hpp#L357)

<a id="rule-ca3244f672be7"></a> `OutputTileThreadLayout`。流水级数 `Stages` 取 `Stages_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/fusion/visitor_2x.hpp#L357)

<a id="rule-834f7f2bc340d"></a> `OutputTileThreadLayout`。流水级数 `Stages` 取 `Stages_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/fusion/visitor_2x.hpp#L357)

<a id="rule-09bf10e10a2bc"></a> `PODWithPagedKVCacheWrapper.run`。分支 `rope_scale_d is None`。缩放项 `rope_scale_d` 取 `1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/pod.py#L646)

<a id="rule-a6d122c81761a"></a> `PODWithPagedKVCacheWrapper.run`。分支 `rope_scale_p is None`。缩放项 `rope_scale_p` 取 `1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/pod.py#L597)

<a id="rule-49493842ae8a0"></a> `PODWithPagedKVCacheWrapper.run`。分支 `sm_scale_d is None`。缩放项 `sm_scale_d` 取 `1.0 / math.sqrt(head_dim)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/pod.py#L640)

<a id="rule-015b28c5df6b8"></a> `PODWithPagedKVCacheWrapper.run`。分支 `sm_scale_p is None`。缩放项 `sm_scale_p` 取 `1.0 / math.sqrt(q_p.size(-1))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/pod.py#L595)

<a id="rule-030fd1dd78106"></a> `ParallelFusedMLP.forward`。数据类型 `dtype` 取 `x.dtype if not torch.is_autocast_enabled() else torch.get_autocast_gpu_dtype()`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/ops/fused_dense.py#L665)

<a id="rule-6fc4234990ab6"></a> `PassLayoutManipulateElimination.get_all_layout_nodes`。坐标布局 `layout_nodes` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/passes/pass_layout_elimination.py#L70)

<a id="rule-7e42429decbb6"></a> `PerColLinCombPerColBiasEltAct`。对齐要求 `AlignmentScalar` 取 `AlignmentScalar_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/operations.hpp#L317)

<a id="rule-028a6d4a4f7c9"></a> `PerColLinCombPerColBiasEltAct`。对齐要求 `AlignmentScalar` 取 `AlignmentScalar_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/operations.hpp#L317)

<a id="rule-35b75b514df7b"></a> `PerColLinCombPerColBiasEltAct`。对齐要求 `AlignmentScalar` 取 `AlignmentScalar_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/operations.hpp#L316)

<a id="rule-2d025c3b65353"></a> `PerColLinCombPerColBiasEltAct`。缩放项 `IsPerColScaleSupported` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/operations.hpp#L318)

<a id="rule-25bffd96707c4"></a> `PerColLinCombPerColBiasEltAct`。缩放项 `IsPerColScaleSupported` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/operations.hpp#L318)

<a id="rule-831dfd2029405"></a> `PerColLinCombPerColBiasEltAct`。缩放项 `IsPerColScaleSupported` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/operations.hpp#L317)

<a id="rule-c8b7a735a1093"></a> `PerRowLinCombPerRowBiasEltAct`。对齐要求 `AlignmentScalar` 取 `AlignmentScalar_`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/fusion/operations.hpp#L199)

<a id="rule-4a90ccaaf7f73"></a> `PerRowLinCombPerRowBiasEltAct`。对齐要求 `AlignmentScalar` 取 `AlignmentScalar_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/operations.hpp#L298)

<a id="rule-ec57a1759b655"></a> `PerRowLinCombPerRowBiasEltAct`。对齐要求 `AlignmentScalar` 取 `AlignmentScalar_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/operations.hpp#L298)

<a id="rule-78635c04493e2"></a> `PerRowLinCombPerRowBiasEltAct`。对齐要求 `AlignmentScalar` 取 `AlignmentScalar_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/operations.hpp#L297)

<a id="rule-d20bb62d3388d"></a> `PerRowLinCombPerRowBiasEltAct`。缩放项 `IsPerRowScaleSupported` 取 `true`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/fusion/operations.hpp#L200)

<a id="rule-d7a444484844f"></a> `PerRowLinCombPerRowBiasEltAct`。缩放项 `IsPerRowScaleSupported` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/operations.hpp#L299)

<a id="rule-ab3f51c5b9acf"></a> `PerRowLinCombPerRowBiasEltAct`。缩放项 `IsPerRowScaleSupported` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/operations.hpp#L299)

<a id="rule-92e72db700539"></a> `PerRowLinCombPerRowBiasEltAct`。缩放项 `IsPerRowScaleSupported` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/operations.hpp#L298)

<a id="rule-f293ef72ef6bd"></a> `PersistentDenseGemmKernel.__init__`。tile 配置 `self.mma_tiler` 取 `(*mma_tiler_mn, 1)`。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/persistent-kernels/full/dense_gemm_persistent_prefetch.py#L323)

<a id="rule-7ffb134971b74"></a> `PersistentDenseGemmKernel.__init__`。warp 配置 `self.epilog_warp_id` 取 `(0, 1, 2, 3)`。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/persistent-kernels/full/dense_gemm_persistent_prefetch.py#L335)

<a id="rule-925879c84cddc"></a> `PersistentDenseGemmKernel.__init__`。warp 配置 `self.mma_warp_id` 取 `4`。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/persistent-kernels/full/dense_gemm_persistent_prefetch.py#L336)

<a id="rule-25e5ac7a7be27"></a> `PersistentDenseGemmKernel.__init__`。warp 配置 `self.tma_warp_id` 取 `5`。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/persistent-kernels/full/dense_gemm_persistent_prefetch.py#L337)

<a id="rule-cfe7d0c40ef99"></a> `PersistentDenseGemmKernel.__init__`。线程数 `self.threads_per_cta` 取 `32 * len((self.mma_warp_id, self.tma_warp_id, *self.epilog_warp_id))`。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/persistent-kernels/full/dense_gemm_persistent_prefetch.py#L338)

<a id="rule-fc10bdf471ce1"></a> `PersistentDenseGemmKernel._compute_grid`。cluster 配置 `cluster_shape_mnl` 取 `(*cluster_shape_mn, 1)`。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/persistent-kernels/full/dense_gemm_persistent_prefetch.py#L1474)

<a id="rule-fefa7cdd9eafe"></a> `PersistentDenseGemmKernel._setup_attributes`。tile 配置 `mma_inst_tile_k` 取 `4`。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/persistent-kernels/full/dense_gemm_persistent_prefetch.py#L373)

<a id="rule-2ef93908f173b"></a> `PersistentDenseGemmKernel._setup_attributes`。tile 配置 `self.mma_tiler` 取 `(self.mma_tiler[0], self.mma_tiler[1], mma_inst_shape_k * mma_inst_tile_k)`。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/persistent-kernels/full/dense_gemm_persistent_prefetch.py#L374)

<a id="rule-976dbfe740bf9"></a> `PersistentDenseGemmKernel._setup_attributes`。几何形状 `self.cta_tile_shape_mnk` 取 `(self.mma_tiler[0] // cute.size(tiled_mma.thr_id.shape), self.mma_tiler[1], self.mma_tiler[2])`。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/persistent-kernels/full/dense_gemm_persistent_prefetch.py#L379)

<a id="rule-2debe1781406a"></a> `PersistentDenseGemmKernel._setup_attributes`。坐标布局 `c_smem_layout` 取 `None`。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/persistent-kernels/full/dense_gemm_persistent_prefetch.py#L408)

<a id="rule-95c17539399ad"></a> `PersistentDenseGemmKernel._setup_attributes`。坐标布局 `self.c_smem_layout_staged` 取 `None`。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/persistent-kernels/full/dense_gemm_persistent_prefetch.py#L435)

<a id="rule-28a6d8def17c3"></a> `PersistentDenseGemmKernel.epilogue`。tile 配置 `mma_tile_coord_mnl` 取 `(cur_tile_coord[0] // cute.size(tiled_mma.thr_id.shape), cur_tile_coord[1], cur_tile_coord[2])`。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/persistent-kernels/full/dense_gemm_persistent_prefetch.py#L1286)

<a id="rule-027070ae5692f"></a> `PersistentDenseGemmKernel.epilogue_tma_store`。tile 配置 `mma_tile_coord_mnl` 取 `(cur_tile_coord[0] // cute.size(tiled_mma.thr_id.shape), cur_tile_coord[1], cur_tile_coord[2])`。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/persistent-kernels/full/dense_gemm_persistent_prefetch.py#L1160)

<a id="rule-46a6b32d43e89"></a> `PersistentDenseGemmKernel.epilogue_tma_store`。tile 配置 `num_prev_subtiles` 取 `tile_sched.num_tiles_executed * subtile_cnt`。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/persistent-kernels/full/dense_gemm_persistent_prefetch.py#L1190)

<a id="rule-fc581190527e6"></a> `PersistentDenseGemmKernel.is_valid_epilog_store_option`。几何形状 `cta_tile_shape_mn` 取 `(self.mma_tiler_mn[0] // (2 if self.use_2cta_instrs else 1), self.mma_tiler_mn[1])`。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/persistent-kernels/full/dense_gemm_persistent_prefetch.py#L1691)

<a id="rule-3420453d6c6d6"></a> `PersistentDenseGemmKernel.is_valid_tensor_alignment.check_contiguous_16B_alignment`。数量 `num_contiguous_elements` 取 `16 * 8 // dtype.width`。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/persistent-kernels/full/dense_gemm_persistent_prefetch.py#L1665)

<a id="rule-8a664e625da2c"></a> `PersistentDenseGemmKernel.kernel`。tile 配置 `mma_tile_coord_v` 取 `bidx % cute.size(tiled_mma.thr_id.shape)`。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/persistent-kernels/full/dense_gemm_persistent_prefetch.py#L630)

<a id="rule-e807d54ef1cf8"></a> `PersistentDenseGemmKernel.kernel`。屏障 `tmem_dealloc_barrier` 取 `None`。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/persistent-kernels/full/dense_gemm_persistent_prefetch.py#L694)

<a id="rule-577e38c64dfa1"></a> `PersistentDenseGemmKernel.kernel`。线程数 `num_acc_consumer_threads` 取 `len(self.epilog_warp_id) * (2 if use_2cta_instrs else 1)`。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/persistent-kernels/full/dense_gemm_persistent_prefetch.py#L675)

<a id="rule-9efe5a20ee8e1"></a> `PersistentDenseGemmKernel.kernel`。分支 `warp_idx == self.mma_warp_id`。tile 配置 `mma_tile_coord_mnl` 取 `(cur_tile_coord[0] // cute.size(tiled_mma.thr_id.shape), cur_tile_coord[1], cur_tile_coord[2])`。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/persistent-kernels/full/dense_gemm_persistent_prefetch.py#L953)

<a id="rule-1a912b0fbce09"></a> `PersistentDenseGemmKernel.kernel`。分支 `warp_idx == self.tma_warp_id`。tile 配置 `mma_tile_coord_mnl` 取 `(cur_tile_coord[0] // cute.size(tiled_mma.thr_id.shape), cur_tile_coord[1], cur_tile_coord[2])`。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/persistent-kernels/full/dense_gemm_persistent_prefetch.py#L836)

<a id="rule-598d98397f5b4"></a> `PersistentDenseGemmKernel.kernel`。分支 `warp_idx == self.tma_warp_id；self.prefetch_enabled；k_tile < k_tile_cnt - self.prefetch_dist`。tile 配置 `future_k_tile` 取 `handle.count + self.prefetch_dist`。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/persistent-kernels/full/dense_gemm_persistent_prefetch.py#L900)

<a id="rule-46ae54324e42a"></a> `PipelineConfig`。缩放项 `SCALE_OFFSET` 取 `UNIT_SIZE * UNIT_PER_ITER * sizeof(int)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_alltoall_prepare.cuh#L49)

<a id="rule-1e29bfe4e46f1"></a> `PipelineTest`。块配置 `BlockSize` 取 `GroupCount_ * ThreadsPerGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/sequence_barrier.cu#L135)

<a id="rule-0656e8be381b3"></a> `PipelineTest`。块配置 `BlockSize` 取 `GroupCount_ * ThreadsPerGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/sequence_barrier.cu#L135)

<a id="rule-833b59e2ca41a"></a> `PipelineTest`。块配置 `kBlockSize` 取 `128 * 3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized.cu#L252)

<a id="rule-cec7450843e09"></a> `PipelineTest`。块配置 `kBlockSize` 取 `128 * 3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async_warp_specialized.cu#L252)

<a id="rule-fcb9b5fa24518"></a> `PipelineTest`。块配置 `kBlockSize` 取 `128 * 3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async_warp_specialized_persistent.cu#L306)

<a id="rule-8d621a4a724ab"></a> `PipelineTest`。块配置 `kBlockSize` 取 `128 * 3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized_persistent.cu#L306)

<a id="rule-a85b67b36dbda"></a> `PipelineTest`。块配置 `kBlockSize` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async.cu#L182)

<a id="rule-52cc7276d6bde"></a> `PipelineTest`。块配置 `kBlockSize` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async.cu#L182)

<a id="rule-737d062ee774c"></a> `PipelineTest`。块配置 `kBlockSize` 取 `96`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_async.cu#L141)

<a id="rule-23168c9ac2fe7"></a> `PipelineTest`。块配置 `kBlockSize` 取 `96`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_async.cu#L141)

<a id="rule-ff7a3b1e0f537"></a> `PipelineTest`。流水级数 `Stages` 取 `Stages_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_async.cu#L140)

<a id="rule-58754362639d7"></a> `PipelineTest`。流水级数 `Stages` 取 `Stages_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_async.cu#L140)

<a id="rule-72546774ff5e5"></a> `PipelineTest`。流水级数 `Stages` 取 `Stages_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async.cu#L181)

<a id="rule-7f9daa2d1802d"></a> `PipelineTest`。流水级数 `Stages` 取 `Stages_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async.cu#L181)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
