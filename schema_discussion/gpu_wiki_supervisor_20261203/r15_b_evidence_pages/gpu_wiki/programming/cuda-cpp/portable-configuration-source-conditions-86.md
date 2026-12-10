# PORTABLE · 内核配置如何取值（86）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-64fc8898fb20e"></a> `KernelTraits`。分支 `编译分支 FLASHINFER_MLA_FA2_CUH_`。流水级数 `NUM_STAGES` 取 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/mla.cuh#L1079)

<a id="rule-bb93600ea3062"></a> `KernelTraits`。分支 `编译分支 FLASHINFER_MLA_FA2_CUH_`。流水级数 `NUM_STAGES` 取 `NUM_STAGES_`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/mla.cuh#L76)

<a id="rule-62b0037b48768"></a> `KernelTraits`。分支 `编译分支 FLASHINFER_MLA_FA2_CUH_`。线程数 `NUM_THREADS` 取 `256`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/mla.cuh#L87)

<a id="rule-d54482c62266d"></a> `KernelType`。scale factor 配置 `KernelNoSF` 取 `2`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/tests/generators.py#L20)

<a id="rule-e199b75b44632"></a> `KernelWarpSpecializedSm100`。流水级数 `AccumulatorPipelineStageCount` 取 `AccumulatorPipelineStageCount_`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L445)

<a id="rule-7740a8dad5fba"></a> `KernelWarpSpecializedSm100`。流水级数 `AccumulatorPipelineStageCount` 取 `AccumulatorPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L445)

<a id="rule-e80386df1c579"></a> `KernelWarpSpecializedSm100`。流水级数 `AccumulatorPipelineStageCount` 取 `AccumulatorPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/dispatch_policy.hpp#L445)

<a id="rule-fda082481cc89"></a> `KernelWarpSpecializedSm100`。流水级数 `AccumulatorPipelineStageCount` 取 `AccumulatorPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L445)

<a id="rule-188ae40d33426"></a> `KernelWarpSpecializedSm100`。流水级数 `AccumulatorPipelineStageCount` 取 `AccumulatorPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/dispatch_policy.hpp#L445)

<a id="rule-2c136c0bab522"></a> `KernelWarpSpecializedSm100`。流水级数 `AccumulatorPipelineStageCount` 取 `AccumulatorPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L445)

<a id="rule-f174908a3cf38"></a> `KernelWarpSpecializedSm100`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L444)

<a id="rule-6fbe4ca762808"></a> `KernelWarpSpecializedSm100`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L444)

<a id="rule-e57b1e49139e2"></a> `KernelWarpSpecializedSm100`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/dispatch_policy.hpp#L444)

<a id="rule-7bd1a9247fb3b"></a> `KernelWarpSpecializedSm100`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L444)

<a id="rule-5dc90a3a6d478"></a> `KernelWarpSpecializedSm100`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/dispatch_policy.hpp#L444)

<a id="rule-ebb54a4e90b4e"></a> `KernelWarpSpecializedSm100`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L444)

<a id="rule-887bd5379b109"></a> `KernelsForDataType.__init__`。对齐要求 `self.kernels_by_alignment` 取 `{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/library_defaults.py#L82)

<a id="rule-4b2622646bde5"></a> `KernelsForDataType.__init__`。对齐要求 `self.kernels_by_alignment` 取 `{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/library_defaults.py#L64)

<a id="rule-3af6f90a2f06b"></a> `KernelsForDataType.__init__`。对齐要求 `self.kernels_by_alignment` 取 `{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/library_defaults.py#L64)

<a id="rule-88aabb1e69750"></a> `KernelsForDataType.add`。分支 `alignment_key not in self.kernels_by_alignment`。对齐要求 `self.kernels_by_alignment[alignment_key]` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/library_defaults.py#L90)

<a id="rule-441df1fce0caf"></a> `KernelsForDataType.add`。分支 `alignment_key not in self.kernels_by_alignment`。对齐要求 `self.kernels_by_alignment[alignment_key]` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/library_defaults.py#L72)

<a id="rule-a7cc70d2a6605"></a> `KernelsForDataType.add`。分支 `alignment_key not in self.kernels_by_alignment`。对齐要求 `self.kernels_by_alignment[alignment_key]` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/library_defaults.py#L72)

<a id="rule-398d3cf4c9848"></a> `LayerNormKernel.__call__`。tile 配置 `tiler_mn` 取 `(1, self.cols_per_tile)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/layernorm.py#L99)

<a id="rule-842fb2cd17406"></a> `LayerNormKernel.__init__`。tile 配置 `self.cols_per_tile` 取 `self.vec_size * self.num_vec_blocks * self.threads_per_row`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/layernorm.py#L74)

<a id="rule-ed52b5df5a435"></a> `LayerNormKernel.kernel`。块配置 `block_idx` 取 `i // vec_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/layernorm.py#L210)

<a id="rule-55ea581fe6290"></a> `LayerNormModeTrait`。MMA 组织 `use_gamma_beta` 取 `(mode == FusedLayerNormMode::GATE_RESIDUAL_GAMMA_BETA)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm/fused_dit_layernorm.cuh#L485)

<a id="rule-6ce1da1d57424"></a> `LayerNormModeTrait`。步幅 `gate_shift_scale_stride` 取 `6`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm/fused_dit_layernorm.cuh#L501)

<a id="rule-a8810d2427f1d"></a> `LayoutDetailsB<TypeA, bfloat16_t, Arch, typename platform::enable_if<Arch::kMinComputeCapability >= 75>::type`。线程布局 `ThreadblockK` 取 `128 * 8 / cutlass::sizeof_bits<TypeA>::value`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/mixed_gemm_B_layout.h#L57)

<a id="rule-98cf26c647b8a"></a> `LayoutDetailsB<TypeA, cutlass::float_e4m3_t, arch::Sm89>`。线程布局 `ThreadblockK` 取 `64`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/mixed_gemm_B_layout.h#L65)

<a id="rule-54111ad6ef497"></a> `LayoutDetailsB<TypeA, half_t, Arch, typename platform::enable_if<Arch::kMinComputeCapability >= 75>::type`。线程布局 `ThreadblockK` 取 `128 * 8 / cutlass::sizeof_bits<TypeA>::value`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/mixed_gemm_B_layout.h#L48)

<a id="rule-6db95c9b8b1ab"></a> `LayoutDetailsB<TypeA, uint4b_t, Arch, typename platform::enable_if<Arch::kMinComputeCapability >= 75>::type`。线程布局 `ThreadblockK` 取 `128 * 8 / cutlass::sizeof_bits<TypeA>::value`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/mixed_gemm_B_layout.h#L100)

<a id="rule-5184623e75f92"></a> `LayoutDetailsB<TypeA, uint8_t, Arch, typename platform::enable_if<Arch::kMinComputeCapability >= 75>::type`。线程布局 `ThreadblockK` 取 `128 * 8 / cutlass::sizeof_bits<TypeA>::value`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/mixed_gemm_B_layout.h#L85)

<a id="rule-394c075c26c7d"></a> `LinCombBlockScaleFactor`。缩放项 `IsBlockScaleSupported` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/operations.hpp#L519)

<a id="rule-1953c6f472499"></a> `LinCombBlockScaleFactor`。缩放项 `IsBlockScaleSupported` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/operations.hpp#L519)

<a id="rule-b1e2cd624eaef"></a> `LinCombBlockScaleFactor`。缩放项 `IsBlockScaleSupported` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/operations.hpp#L500)

<a id="rule-c0ea8733717e8"></a> `LinCombDeEltAct`。A 的元素对齐 `AlignmentAux` 取 `AlignmentAux_`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/fusion/operations.hpp#L282)

<a id="rule-8132e1b6fce56"></a> `LinCombDeEltAct`。A 的元素对齐 `AlignmentAux` 取 `AlignmentAux_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/operations.hpp#L476)

<a id="rule-05fce55beb574"></a> `LinCombDeEltAct`。A 的元素对齐 `AlignmentAux` 取 `AlignmentAux_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/operations.hpp#L476)

<a id="rule-ac1a89a8629ec"></a> `LinCombDeEltAct`。A 的元素对齐 `AlignmentAux` 取 `AlignmentAux_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/operations.hpp#L457)

<a id="rule-24ac0c909602b"></a> `LinCombDeEltActDePerRowBias`。B 的元素对齐 `AlignmentBias` 取 `AlignmentBias_`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/fusion/operations.hpp#L307)

<a id="rule-cd0511f7cd3f9"></a> `LinCombDeEltActDePerRowBias`。B 的元素对齐 `AlignmentBias` 取 `AlignmentBias_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/operations.hpp#L501)

<a id="rule-85e1a3b4d4376"></a> `LinCombDeEltActDePerRowBias`。B 的元素对齐 `AlignmentBias` 取 `AlignmentBias_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/operations.hpp#L501)

<a id="rule-8befe5ce668d3"></a> `LinCombDeEltActDePerRowBias`。B 的元素对齐 `AlignmentBias` 取 `AlignmentBias_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/operations.hpp#L482)

<a id="rule-044cb5a2ad19e"></a> `LinCombEltActBlockScaleFactor`。缩放项 `IsBlockScaleSupported` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/operations.hpp#L540)

<a id="rule-66a46aa5e8eb3"></a> `LinCombEltActBlockScaleFactor`。缩放项 `IsBlockScaleSupported` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/operations.hpp#L540)

<a id="rule-6376844c9e1b8"></a> `LinCombEltActBlockScaleFactor`。缩放项 `IsBlockScaleSupported` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/operations.hpp#L521)

<a id="rule-f63c711bf387d"></a> `LinCombPerColBias`。B 的元素对齐 `AlignmentBias` 取 `AlignmentBias_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/operations.hpp#L181)

<a id="rule-1a03f3fc4f75d"></a> `LinCombPerColBias`。B 的元素对齐 `AlignmentBias` 取 `AlignmentBias_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/operations.hpp#L181)

<a id="rule-d6a4ab7c16661"></a> `LinCombPerColBias`。B 的元素对齐 `AlignmentBias` 取 `AlignmentBias_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/operations.hpp#L180)

<a id="rule-85d7fa9abf244"></a> `LinCombPerColBiasBlockScaleFactor`。缩放项 `IsBlockScaleSupported` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/operations.hpp#L585)

<a id="rule-373f25e5e31f6"></a> `LinCombPerColBiasBlockScaleFactor`。缩放项 `IsBlockScaleSupported` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/operations.hpp#L585)

<a id="rule-edcdefc72f3f9"></a> `LinCombPerColBiasBlockScaleFactor`。缩放项 `IsBlockScaleSupported` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/operations.hpp#L566)

<a id="rule-404c88489e14a"></a> `LinCombPerColBiasEltActAux`。A 的元素对齐 `AlignmentAux` 取 `AlignmentAux_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/operations.hpp#L279)

<a id="rule-8ee493c1feeb3"></a> `LinCombPerColBiasEltActAux`。A 的元素对齐 `AlignmentAux` 取 `AlignmentAux_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/operations.hpp#L279)

<a id="rule-9327264c8c83a"></a> `LinCombPerColBiasEltActAux`。A 的元素对齐 `AlignmentAux` 取 `AlignmentAux_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/operations.hpp#L278)

<a id="rule-e7655491a7c3f"></a> `LinCombPerColBiasEltActBlockScaleFactor`。缩放项 `IsBlockScaleSupported` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/operations.hpp#L633)

<a id="rule-ba2d10eb20c4d"></a> `LinCombPerColBiasEltActBlockScaleFactor`。缩放项 `IsBlockScaleSupported` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/operations.hpp#L633)

<a id="rule-f7a9606542fc4"></a> `LinCombPerColBiasEltActBlockScaleFactor`。缩放项 `IsBlockScaleSupported` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/operations.hpp#L614)

<a id="rule-b08c3e2f9c24d"></a> `LinCombPerRowBias`。B 的元素对齐 `AlignmentBias` 取 `AlignmentBias_`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/fusion/operations.hpp#L138)

<a id="rule-b6470dbf6f905"></a> `LinCombPerRowBias`。B 的元素对齐 `AlignmentBias` 取 `AlignmentBias_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/operations.hpp#L164)

<a id="rule-622c7240a831c"></a> `LinCombPerRowBias`。B 的元素对齐 `AlignmentBias` 取 `AlignmentBias_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/operations.hpp#L164)

<a id="rule-86326f5678682"></a> `LinCombPerRowBias`。B 的元素对齐 `AlignmentBias` 取 `AlignmentBias_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/operations.hpp#L163)

<a id="rule-79334a0b8462a"></a> `LinCombPerRowBiasBlockScaleFactor`。缩放项 `IsBlockScaleSupported` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/operations.hpp#L562)

<a id="rule-515fb364b357c"></a> `LinCombPerRowBiasBlockScaleFactor`。缩放项 `IsBlockScaleSupported` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/operations.hpp#L562)

<a id="rule-49ac1f97a1fc1"></a> `LinCombPerRowBiasBlockScaleFactor`。缩放项 `IsBlockScaleSupported` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/operations.hpp#L543)

<a id="rule-2007931fc666e"></a> `LinCombPerRowBiasEltActAux`。A 的元素对齐 `AlignmentAux` 取 `AlignmentAux_`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/fusion/operations.hpp#L180)

<a id="rule-6362fdd6546c1"></a> `LinCombPerRowBiasEltActAux`。A 的元素对齐 `AlignmentAux` 取 `AlignmentAux_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/operations.hpp#L255)

<a id="rule-cc47c074c8ff8"></a> `LinCombPerRowBiasEltActAux`。A 的元素对齐 `AlignmentAux` 取 `AlignmentAux_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/operations.hpp#L255)

<a id="rule-bf99c1ea2c6b3"></a> `LinCombPerRowBiasEltActAux`。A 的元素对齐 `AlignmentAux` 取 `AlignmentAux_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/operations.hpp#L254)

<a id="rule-76110494855b8"></a> `LinCombPerRowBiasEltActBlockScaleFactor`。缩放项 `IsBlockScaleSupported` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/operations.hpp#L609)

<a id="rule-35393d10e336d"></a> `LinCombPerRowBiasEltActBlockScaleFactor`。缩放项 `IsBlockScaleSupported` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/operations.hpp#L609)

<a id="rule-e93a101af19a6"></a> `LinCombPerRowBiasEltActBlockScaleFactor`。缩放项 `IsBlockScaleSupported` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/operations.hpp#L590)

<a id="rule-c8f6735c960ac"></a> `LinearStore`。坐标布局 `is_layout_right` 取 `cuda::std::is_same_v<layout_t, cuda::std::layout_right>`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_for_each_in_layout.cu#L157)

<a id="rule-dd06ae72ec9b5"></a> `LinearStore`。坐标布局 `is_layout_right` 取 `cuda::std::is_same_v<layout_t, cuda::std::layout_right>`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_for_each_in_layout.cu#L186)

<a id="rule-3a6284cc2dc53"></a> `LoadInternal`。线程数 `WARP_THREADS` 取 `detail::warp_threads`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/block_load.cuh#L1015)

<a id="rule-06d14861b008d"></a> `LoadInternal`。线程数 `WARP_THREADS` 取 `detail::warp_threads`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/block_load.cuh#L1057)

<a id="rule-602c32992532b"></a> `LowLatencyLayout::LowLatencyLayout`。缩放项 `num_scales` 取 `hidden / 128`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/include/common.hpp#L198)

<a id="rule-69df4851ad327"></a> `MM1`。A 的对齐常量 `kAlignmentA` 取 `DefaultConfig::kAlignmentA`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/kernel_forward.h#L487)

<a id="rule-56b080acc17aa"></a> `MM1`。A 的对齐常量 `kAlignmentA` 取 `DefaultConfig::kAlignmentA`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/kernel_forward.h#L487)

<a id="rule-ed84fae59c54e"></a> `MM1`。对齐要求 `kAlignmentK` 取 `MM0::kAlignmentB`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/kernel_forward.h#L550)

<a id="rule-b32775b19d747"></a> `MM1`。对齐要求 `kAlignmentK` 取 `MM0::kAlignmentB`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/kernel_forward.h#L550)

<a id="rule-3cc405eaa3d51"></a> `MM1`。对齐要求 `kAlignmentQ` 取 `MM0::kAlignmentA`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/kernel_forward.h#L549)

<a id="rule-9565eeb0febd5"></a> `MM1`。对齐要求 `kAlignmentQ` 取 `MM0::kAlignmentA`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/kernel_forward.h#L549)

<a id="rule-bfde1cd80c5ef"></a> `MM1`。对齐要求 `kAlignmentV` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/kernel_forward.h#L551)

<a id="rule-3bbce1b5eb9dd"></a> `MM1`。对齐要求 `kAlignmentV` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/kernel_forward.h#L551)

<a id="rule-2b7f340a29366"></a> `MQALogitsSharedStorage`。对齐要求 `kScaleAlignment` 取 `kIsFP4 ? 16 : 512`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/layout/mqa_logits.cuh#L34)

<a id="rule-d592d18115a38"></a> `MQALogitsSharedStorage`。对齐要求 `kSwizzleAlignment` 取 `kIsFP4 ? (8 * kNumQKBytesPerToken) : 512`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/layout/mqa_logits.cuh#L23)

<a id="rule-7d523354ed498"></a> `MQALogitsSharedStorage`。对齐要求 `kWeightsTmaAlignment` 取 `128`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/layout/mqa_logits.cuh#L38)

<a id="rule-8c3d52c1f91c9"></a> `MQALogitsSharedStorage`。数量 `kNumKVBytesPerStage` 取 `SPLIT_KV * kNumQKBytesPerToken`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/layout/mqa_logits.cuh#L27)

<a id="rule-72bd91d83aacc"></a> `MQALogitsSharedStorage`。数量 `kNumKVElementsPerStage` 取 `kNumKVBytesPerStage / kQKBytesPerElem`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/layout/mqa_logits.cuh#L29)

<a id="rule-70606fe7e86b1"></a> `MQALogitsSharedStorage`。数量 `kNumQBytesPerStage` 取 `BLOCK_Q * kNumHeads * kNumQKBytesPerToken`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/layout/mqa_logits.cuh#L26)

<a id="rule-d9066fd05adf1"></a> `MQALogitsSharedStorage`。数量 `kNumQElementsPerStage` 取 `kNumQBytesPerStage / kQKBytesPerElem`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/layout/mqa_logits.cuh#L28)

<a id="rule-77f4a53b92455"></a> `MQALogitsSharedStorage`。缩放项 `kNumScaleKV` 取 `kIsFP4 ? kNumSFKV : SPLIT_KV`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/layout/mqa_logits.cuh#L32)

<a id="rule-7a266a72f8f77"></a> `MQALogitsSharedStorage`。缩放项 `kNumScaleQ` 取 `kIsFP4 ? kNumSFQ : 1`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/layout/mqa_logits.cuh#L31)

<a id="rule-1da09324240a4"></a> `MXFP4QuantizeLinearKernel.__call__`。线程数 `threads_per_block` 取 `self.WARPS_PER_BLOCK * WARP_SIZE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp4_quantize.py#L203)

<a id="rule-988e28db1f837"></a> `MXFP4QuantizeLinearKernel.__init__`。块配置 `self.num_sf_blocks_per_row` 取 `K // MXFP4_SF_VEC_SIZE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp4_quantize.py#L190)

<a id="rule-1597c610ceea6"></a> `MXFP4QuantizeLinearKernel.kernel`。分支 `cutlass.const_expr(self.use_4t_per_sf)`。warp 配置 `sf_in_warp` 取 `lane_idx // Int32(_4T_THREADS_PER_SF)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp4_quantize.py#L251)

<a id="rule-ad909fdab3391"></a> `MXFP4QuantizeLinearKernel.kernel`。分支 `cutlass.const_expr(self.use_4t_per_sf)`。warp 配置 `warp_idx` 取 `tidx // WARP_SIZE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp4_quantize.py#L249)

<a id="rule-3ca3dc693ec93"></a> `MXFP4QuantizeLinearKernel.kernel`。分支 `cutlass.const_expr(self.use_4t_per_sf)`。步幅 `stride` 取 `grid_dim_x * sf_blocks_per_tb`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp4_quantize.py#L256)

<a id="rule-f7b28e44d7998"></a> `MXFP4QuantizeLinearKernel.kernel`。分支 `cutlass.const_expr(self.use_4t_per_sf)`。线程布局 `thread_in_sf` 取 `lane_idx % Int32(_4T_THREADS_PER_SF)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp4_quantize.py#L252)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
