# SM90 · 内核配置如何取值（8）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-0aeb2f606218b"></a> `::sm90_fp8_mqa_logits`。共享内存配置 `smem_kv_size_per_stage` 取 `block_kv * head_dim * static_cast<int>(kv.element_size())`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm90_fp8_mqa_logits.hpp#L115)

<a id="rule-d15c873515a90"></a> `::sm90_fp8_mqa_logits`。共享内存配置 `smem_q_size_per_stage` 取 `block_q * num_heads * head_dim * static_cast<int>(q.element_size())`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm90_fp8_mqa_logits.hpp#L113)

<a id="rule-b10f69ed19203"></a> `::sm90_fp8_mqa_logits`。共享内存配置 `smem_weight_size_per_stage` 取 `block_q * num_heads * static_cast<int>(weights.element_size())`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm90_fp8_mqa_logits.hpp#L114)

<a id="rule-7ef00ebf0ecf5"></a> `::sm90_fp8_mqa_logits`。寄存器项 `kNumMathRegisters` 取 `112`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm90_fp8_mqa_logits.cuh#L118)

<a id="rule-2b5c57f072d79"></a> `::sm90_fp8_mqa_logits`。寄存器项 `kNumTMARegisters` 取 `32`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm90_fp8_mqa_logits.cuh#L117)

<a id="rule-ae20ec65a6d01"></a> `::sm90_fp8_mqa_logits`。对齐要求 `kSwizzleAlignment` 取 `kHeadDim * 8`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm90_fp8_mqa_logits.cuh#L60)

<a id="rule-351300dfab665"></a> `::sm90_fp8_mqa_logits`。流水级数 `num_q_stages` 取 `3, num_kv_stages = 3`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm90_fp8_mqa_logits.hpp#L95)

<a id="rule-6f87d1c57219f"></a> `::sm90_fp8_mqa_logits`。线程数 `num_math_threads` 取 `512`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm90_fp8_mqa_logits.hpp#L96)

<a id="rule-a5e99781d45e3"></a> `::sm90_fp8_mqa_logits`。线程数 `num_specialized_threads` 取 `128`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm90_fp8_mqa_logits.hpp#L94)

<a id="rule-fbc6dc82cff10"></a> `::sm90_fp8_mqa_logits`。缩放项 `SMEM_KV_SCALE_SIZE_PER_STAGE` 取 `BLOCK_KV * sizeof(float)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm90_fp8_mqa_logits.cuh#L64)

<a id="rule-f6d582c8aedfe"></a> `::sm90_fp8_mqa_logits`。缩放项 `kv_scale_size_per_stage` 取 `block_kv * static_cast<int>(kv_scales.element_size())`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm90_fp8_mqa_logits.hpp#L116)

<a id="rule-2f7e44c43461a"></a> `::sm90_fp8_paged_mqa_logits`。MMA 组织 `mma_m` 取 `64`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm90_fp8_mqa_logits.hpp#L328)

<a id="rule-e54bb0797e9ef"></a> `::sm90_fp8_paged_mqa_logits`。共享内存配置 `ALIGNED_SMEM_WEIGHT_SIZE_PER_STAGE` 取 `math::constexpr_align(SMEM_WEIGHT_SIZE_PER_STAGE, kSwizzleAlignment)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm90_fp8_paged_mqa_logits.cuh#L66)

<a id="rule-9c396097d290f"></a> `::sm90_fp8_paged_mqa_logits`。共享内存配置 `SMEM_KV_SIZE_PER_STAGE` 取 `BLOCK_KV * kHeadDim * sizeof(__nv_fp8_e4m3)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm90_fp8_paged_mqa_logits.cuh#L70)

<a id="rule-a1b569a332e85"></a> `::sm90_fp8_paged_mqa_logits`。共享内存配置 `SMEM_Q_SIZE_PER_STAGE` 取 `kNextN * kNumHeads * kHeadDim * sizeof(__nv_fp8_e4m3)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm90_fp8_paged_mqa_logits.cuh#L64)

<a id="rule-6c7917ff0b45a"></a> `::sm90_fp8_paged_mqa_logits`。共享内存配置 `SMEM_WEIGHT_SIZE_PER_STAGE` 取 `kNextN * kNumHeads * sizeof(float)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm90_fp8_paged_mqa_logits.cuh#L65)

<a id="rule-1e562d34ed5d2"></a> `::sm90_fp8_paged_mqa_logits`。共享内存配置 `aligned_smem_weight_size_per_stage` 取 `align(next_n * num_heads * static_cast<int>(weights.element_size()), swizzle_alignment)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm90_fp8_mqa_logits.hpp#L354)

<a id="rule-ea7be8142b7ce"></a> `::sm90_fp8_paged_mqa_logits`。共享内存配置 `smem_kv_size_per_stage` 取 `block_kv * head_dim * static_cast<int>(kv_cache.element_size())`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm90_fp8_mqa_logits.hpp#L356)

<a id="rule-0aeb54a2fcdaf"></a> `::sm90_fp8_paged_mqa_logits`。共享内存配置 `smem_q_size_per_stage` 取 `next_n * num_heads * head_dim * static_cast<int>(q.element_size())`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm90_fp8_mqa_logits.hpp#L353)

<a id="rule-8509ebc7e0d9e"></a> `::sm90_fp8_paged_mqa_logits`。参与组或分组 `kNumMathWarpGroups` 取 `kNumMathThreads / 128`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm90_fp8_paged_mqa_logits.cuh#L51)

<a id="rule-f4ebf149f4fb5"></a> `::sm90_fp8_paged_mqa_logits`。参与组或分组 `num_math_warp_groups` 取 `split_kv / mma_m`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm90_fp8_mqa_logits.hpp#L329)

<a id="rule-97fe1173bae9c"></a> `::sm90_fp8_paged_mqa_logits`。寄存器项 `kNumMathRegisters` 取 `104`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm90_fp8_paged_mqa_logits.cuh#L132)

<a id="rule-f91bb72136e8f"></a> `::sm90_fp8_paged_mqa_logits`。寄存器项 `kNumTMARegisters` 取 `64`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm90_fp8_paged_mqa_logits.cuh#L131)

<a id="rule-1659c7cfe864b"></a> `::sm90_fp8_paged_mqa_logits`。对齐要求 `kSwizzleAlignment` 取 `kHeadDim * 8`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm90_fp8_paged_mqa_logits.cuh#L63)

<a id="rule-1e7984b73fb37"></a> `::sm90_fp8_paged_mqa_logits`。对齐要求 `swizzle_alignment` 取 `head_dim * 8`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm90_fp8_mqa_logits.hpp#L352)

<a id="rule-6e14d1c362695"></a> `::sm90_fp8_paged_mqa_logits`。屏障 `smem_umma_barriers` 取 `num_math_warp_groups * 2 * 8`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm90_fp8_mqa_logits.hpp#L359)

<a id="rule-9c3085467d96b"></a> `::sm90_fp8_paged_mqa_logits`。流水级数 `num_q_stages` 取 `3, num_kv_stages = 3`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm90_fp8_mqa_logits.hpp#L331)

<a id="rule-b6badd818622c"></a> `::sm90_fp8_paged_mqa_logits`。线程数 `num_math_threads` 取 `num_math_warp_groups * 128`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm90_fp8_mqa_logits.hpp#L330)

<a id="rule-7da69d4e4e9ab"></a> `::sm90_fp8_paged_mqa_logits`。线程数 `num_specialized_threads` 取 `128`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm90_fp8_mqa_logits.hpp#L327)

<a id="rule-51a9d26342600"></a> `::sm90_fp8_paged_mqa_logits`。缩放项 `ALIGNED_SMEM_KV_SCALE_SIZE_PER_STAGE` 取 `math::constexpr_align(SMEM_KV_SCALE_SIZE_PER_STAGE, kSwizzleAlignment)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm90_fp8_paged_mqa_logits.cuh#L72)

<a id="rule-4a357d2ecf59d"></a> `::sm90_fp8_paged_mqa_logits`。缩放项 `SMEM_KV_SCALE_SIZE_PER_STAGE` 取 `BLOCK_KV * sizeof(float)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm90_fp8_paged_mqa_logits.cuh#L71)

<a id="rule-b458c0189cacd"></a> `::sm90_fp8_paged_mqa_logits`。缩放项 `aligned_smem_kv_scale_size_per_stage` 取 `align(block_kv * static_cast<int>(kv_cache_scales.element_size()), swizzle_alignment)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm90_fp8_mqa_logits.hpp#L357)

<a id="rule-c99257683eeaf"></a> `::sm90_generic_mixed_gemm_kernelLauncher`。分支 `编译分支 COMPILE_HOPPER_TMA_GEMMS，条件分支 (!should_filter_tma_warp_specialized_gemm_problem_shape_v< cutlass::arch::Sm90, CTAShape, ClusterShape, false, ActivationType>)`。A 以元素计的对齐数等于 128 除以 `CutlassActivationType` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fpA_intB_gemm/launchers/fpA_intB_launcher_sm90.inl#L94)

<a id="rule-78ce13ab090a3"></a> `::sm90_generic_mixed_gemm_kernelLauncher`。分支 `编译分支 COMPILE_HOPPER_TMA_GEMMS，条件分支 (!should_filter_tma_warp_specialized_gemm_problem_shape_v< cutlass::arch::Sm90, CTAShape, ClusterShape, false, ActivationType>)`。B 以元素计的对齐数等于 128 除以 `CutlassWeightType` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fpA_intB_gemm/launchers/fpA_intB_launcher_sm90.inl#L97)

<a id="rule-20a2a1c2812b8"></a> `::sm90_generic_mixed_gemm_kernelLauncher`。分支 `编译分支 COMPILE_HOPPER_TMA_GEMMS，条件分支 (!should_filter_tma_warp_specialized_gemm_problem_shape_v< cutlass::arch::Sm90, CTAShape, ClusterShape, false, ActivationType>)`。B 的元素对齐 `AlignmentBias` 取 `128 / cutlass::sizeof_bits<CutlassBiasType>::value`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fpA_intB_gemm/launchers/fpA_intB_launcher_sm90.inl#L109)

<a id="rule-b19f5d1a1fe38"></a> `::sm90_generic_mixed_gemm_kernelLauncher`。分支 `编译分支 COMPILE_HOPPER_TMA_GEMMS，条件分支 (!should_filter_tma_warp_specialized_gemm_problem_shape_v< cutlass::arch::Sm90, CTAShape, ClusterShape, false, ActivationType>)`。tile 配置 `epi_tile_M` 取 `cute::min(shape<0>(TileShape{}), 128)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fpA_intB_gemm/launchers/fpA_intB_launcher_sm90.inl#L126)

<a id="rule-d3e9c7751d57b"></a> `::sm90_generic_mixed_gemm_kernelLauncher`。分支 `编译分支 COMPILE_HOPPER_TMA_GEMMS，条件分支 (!should_filter_tma_warp_specialized_gemm_problem_shape_v< cutlass::arch::Sm90, CTAShape, ClusterShape, false, ActivationType>)`。对齐要求 `AlignmentOutput` 取 `128 / cutlass::sizeof_bits<CutlassOutputType>::value`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fpA_intB_gemm/launchers/fpA_intB_launcher_sm90.inl#L113)

<a id="rule-fcf1f52a87606"></a> `::sm90_get_tma_dispatch_policy`。tile 配置 `EpiTiles` 取 `size(shape_div(take<0,2>(TileShapeMNK{}), EpilogueTileMN{}))`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L69)

<a id="rule-90c7ef8de3cd7"></a> `::sm90_get_tma_dispatch_policy`。tile 配置 `EpiTiles` 取 `size(shape_div(take<0,2>(TileShapeMNK{}), EpilogueTileMN{}))`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L68)

<a id="rule-3b2c689417343"></a> `::sm90_get_tma_dispatch_policy`。tile 配置 `EpiTiles` 取 `size(shape_div(take<0,2>(TileShapeMNK{}), EpilogueTileMN{}))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L69)

<a id="rule-9f47ac9f00b67"></a> `::sm90_get_tma_dispatch_policy`。tile 配置 `EpiTiles` 取 `size(shape_div(take<0,2>(TileShapeMNK{}), EpilogueTileMN{}))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L69)

<a id="rule-2a6139a89714d"></a> `::sm90_get_tma_dispatch_policy`。tile 配置 `EpiTiles` 取 `size(shape_div(take<0,2>(TileShapeMNK{}), EpilogueTileMN{}))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L69)

<a id="rule-3a5bc06ffe539"></a> `::sm90_get_tma_dispatch_policy`。流水级数 `StagesC` 取 `ReuseSmemC ? cute::max(EpiTiles, StagesD + 1) : EpiTiles`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L72)

<a id="rule-51bef98fd38d6"></a> `::sm90_get_tma_dispatch_policy`。流水级数 `StagesD` 取 `2`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L71)

<a id="rule-aa09f8aa76135"></a> `::sm90_get_tma_dispatch_policy`。流水级数 `StagesD` 取 `cute::min(EpiTiles, 2)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L75)

<a id="rule-6da296ee67621"></a> `::sm90_get_tma_dispatch_policy`。流水级数 `StagesD` 取 `cute::min(EpiTiles, 2)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L75)

<a id="rule-fcb221aa07eaa"></a> `::sm90_get_tma_dispatch_policy`。流水级数 `StagesD` 取 `cute::min(EpiTiles, 2)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L75)

<a id="rule-5242698ee5668"></a> `::sm90_get_tma_dispatch_policy`。流水级数 `StagesD` 取 `cute::min(EpiTiles, 2)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L75)

<a id="rule-1102eb5fd4ab9"></a> `::sm90_paged_mqa_logits_metadata`。线程数 `num_threads` 取 `32`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm90_fp8_mqa_logits.hpp#L206)

<a id="rule-3e1c88127b858"></a> `::sm90_tf32_hc_prenorm_gemm`。共享内存配置 `smem_a_per_stage` 取 `block_m * block_k * static_cast<int>(sizeof(nv_bfloat16))`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm90_tf32_hc_prenorm_gemm.hpp#L108)

<a id="rule-d1dac47ce8675"></a> `::sm90_tf32_hc_prenorm_gemm`。共享内存配置 `smem_b_per_stage` 取 `block_n * block_k * static_cast<int>(sizeof(float))`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm90_tf32_hc_prenorm_gemm.hpp#L109)

<a id="rule-ea640a04dea05"></a> `::sm90_tf32_hc_prenorm_gemm`。块配置 `block_k` 取 `64`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm90_tf32_hc_prenorm_gemm.hpp#L73)

<a id="rule-a05775194c755"></a> `::sm90_tf32_hc_prenorm_gemm`。块配置 `block_m` 取 `64`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm90_tf32_hc_prenorm_gemm.hpp#L72)

<a id="rule-dca7daf934104"></a> `::sm90_tf32_hc_prenorm_gemm`。块配置 `block_n` 取 `align(n, 16)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm90_tf32_hc_prenorm_gemm.hpp#L78)

<a id="rule-1bacc6a664335"></a> `::sm90_tf32_hc_prenorm_gemm`。屏障 `smem_barriers` 取 `num_stages * 2 * 8`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm90_tf32_hc_prenorm_gemm.hpp#L111)

<a id="rule-d77b236e29f6f"></a> `::sm90_tf32_hc_prenorm_gemm`。线程数 `num_math_threads` 取 `128`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm90_tf32_hc_prenorm_gemm.hpp#L74)

<a id="rule-94cf24eaf28e7"></a> `::sm90_tf32_hc_prenorm_gemm`。线程数 `num_threads` 取 `num_math_threads + num_tma_threads`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm90_tf32_hc_prenorm_gemm.hpp#L76)

<a id="rule-b439fd1a0986f"></a> `::sm90_tf32_hc_prenorm_gemm`。线程数 `num_tma_threads` 取 `128`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm90_tf32_hc_prenorm_gemm.hpp#L75)

<a id="rule-dd3ef3062caa5"></a> `::sm90_tf32_hc_prenorm_gemm_impl`。分支 `编译分支 defined(__CLION_IDE__)`。共享内存配置 `SMEM_A_SIZE_PER_STAGE` 取 `BLOCK_M * BLOCK_K * sizeof(nv_bfloat16)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm90_tf32_hc_prenorm_gemm.cuh#L69)

<a id="rule-d74c4357b91f2"></a> `::sm90_tf32_hc_prenorm_gemm_impl`。分支 `编译分支 defined(__CLION_IDE__)`。共享内存配置 `SMEM_B_SIZE_PER_STAGE` 取 `BLOCK_N * BLOCK_K * sizeof(float)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm90_tf32_hc_prenorm_gemm.cuh#L70)

<a id="rule-e5fa0ebc12b3e"></a> `::sm90_tf32_hc_prenorm_gemm_impl`。分支 `编译分支 defined(__CLION_IDE__)`。块配置 `kNumKBlocksPerSplit` 取 `kNumKBlocks / kNumSplits`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm90_tf32_hc_prenorm_gemm.cuh#L108)

<a id="rule-5fc758a4df563"></a> `::sm90_tf32_hc_prenorm_gemm_impl`。分支 `编译分支 defined(__CLION_IDE__)`。块配置 `kNumKBlocks` 取 `math::constexpr_ceil_div(SHAPE_K, BLOCK_K)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm90_tf32_hc_prenorm_gemm.cuh#L107)

<a id="rule-575b826fd2c52"></a> `::sm90_tf32_hc_prenorm_gemm_impl`。分支 `编译分支 defined(__CLION_IDE__)`。块配置 `kRemainKBlocks` 取 `kNumKBlocks % kNumSplits`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm90_tf32_hc_prenorm_gemm.cuh#L109)

<a id="rule-8c19237cb3276"></a> `::sm90_tf32_hc_prenorm_gemm_impl`。分支 `编译分支 defined(__CLION_IDE__)`。寄存器项 `kNumMathRegisters` 取 `256`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm90_tf32_hc_prenorm_gemm.cuh#L117)

<a id="rule-eb730d0a205e4"></a> `::sm90_tf32_hc_prenorm_gemm_impl`。分支 `编译分支 defined(__CLION_IDE__)`。寄存器项 `kNumTMARegisters` 取 `40`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm90_tf32_hc_prenorm_gemm.cuh#L116)

<a id="rule-0c7bf96d3872a"></a> `::sm90_tf32_hc_prenorm_gemm_impl`。分支 `编译分支 defined(__CLION_IDE__)，条件分支 (warp_idx == kNumMathThreads / 32 and cute::elect_one_sync())，前项的 else 分支，条件分支 (warp_idx < kNumMathThreads / 32)`。MMA 组织 `WGMMA_K` 取 `8`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm90_tf32_hc_prenorm_gemm.cuh#L155)

<a id="rule-54684d53ba44f"></a> `::sm90_tf32_hc_prenorm_gemm_impl`。分支 `编译分支 defined(__CLION_IDE__)，条件分支 (warp_idx == kNumMathThreads / 32 and cute::elect_one_sync())，前项的 else 分支，条件分支 (warp_idx < kNumMathThreads / 32)`。MMA 组织 `WGMMA_M` 取 `64`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm90_tf32_hc_prenorm_gemm.cuh#L153)

<a id="rule-7fed7c570f16c"></a> `::sm90_tf32_hc_prenorm_gemm_impl`。分支 `编译分支 defined(__CLION_IDE__)，条件分支 (warp_idx == kNumMathThreads / 32 and cute::elect_one_sync())，前项的 else 分支，条件分支 (warp_idx < kNumMathThreads / 32)`。MMA 组织 `WGMMA_N` 取 `BLOCK_N`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm90_tf32_hc_prenorm_gemm.cuh#L154)

<a id="rule-56972fe682f8f"></a> `::sm90_tf32_hc_prenorm_gemm_impl`。分支 `编译分支 defined(__CLION_IDE__)，条件分支 (warp_idx == kNumMathThreads / 32 and cute::elect_one_sync())，前项的 else 分支，条件分支 (warp_idx < kNumMathThreads / 32)`。MMA 组织 `kNumRegPerWgmma` 取 `WGMMA::M * WGMMA::K / 128`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm90_tf32_hc_prenorm_gemm.cuh#L172)

<a id="rule-b9d7bad222805"></a> `::sm90_tf32_hc_prenorm_gemm_impl`。分支 `编译分支 defined(__CLION_IDE__)，条件分支 (warp_idx == kNumMathThreads / 32 and cute::elect_one_sync())，前项的 else 分支，条件分支 (warp_idx < kNumMathThreads / 32)`。块配置 `BLOCK_M_PER_WARP` 取 `BLOCK_M / 4`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm90_tf32_hc_prenorm_gemm.cuh#L152)

<a id="rule-4efcdd56eb8d7"></a> `::sm90_tf32_hc_prenorm_gemm_impl`。分支 `编译分支 defined(__CLION_IDE__)，条件分支 (warp_idx == kNumMathThreads / 32 and cute::elect_one_sync())，前项的 else 分支，条件分支 (warp_idx < kNumMathThreads / 32)`。块配置 `kNumWgmmaPerBlockK` 取 `BLOCK_K / WGMMA::K`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm90_tf32_hc_prenorm_gemm.cuh#L173)

<a id="rule-7ca0965044e13"></a> `::sm90_tf32_hc_prenorm_gemm_impl`。分支 `编译分支 defined(__CLION_IDE__)，条件分支 (warp_idx == kNumMathThreads / 32 and cute::elect_one_sync())，前项的 else 分支，条件分支 (warp_idx < kNumMathThreads / 32)`。访存 swizzle `kNumWgmmaInSwizzleRange` 取 `kNumElemsInSwizzleRange / WGMMA::K`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm90_tf32_hc_prenorm_gemm.cuh#L215)

<a id="rule-51b2d4c495ac8"></a> `::smallm_attention_decode_bf16_static_splitk_kernel`。分支 `编译分支 SRC_ATTENTION_DECODE_SM90_STATIC_SMALLM_BF16_DIM128_STATIC_SPLITK_KERNELS_CUH_`。warp 数 `kMathWarps` 取 `kMathThreads / 32`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_bf16_dim128_static_splitk_kernels.cuh#L46)

<a id="rule-1c7291215ef81"></a> `::smallm_attention_decode_bf16_static_splitk_kernel`。分支 `编译分支 SRC_ATTENTION_DECODE_SM90_STATIC_SMALLM_BF16_DIM128_STATIC_SPLITK_KERNELS_CUH_`。参与组或分组 `kWarpsPerWrapGroup` 取 `4`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_bf16_dim128_static_splitk_kernels.cuh#L47)

<a id="rule-9ebc12969ca7c"></a> `::smallm_attention_decode_bf16_static_splitk_kernel`。分支 `编译分支 SRC_ATTENTION_DECODE_SM90_STATIC_SMALLM_BF16_DIM128_STATIC_SPLITK_KERNELS_CUH_`。线程数 `kMathThreads` 取 `size(TiledMmaQK{})`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_bf16_dim128_static_splitk_kernels.cuh#L45)

<a id="rule-636ed19edbea1"></a> `::smallm_attention_decode_bf16_static_splitk_kernel`。分支 `编译分支 SRC_ATTENTION_DECODE_SM90_STATIC_SMALLM_BF16_DIM128_STATIC_SPLITK_KERNELS_CUH_，条件分支 (idx >= kMathThreads)`。块配置 `kBlockPerTileN` 取 `kTileN / kBlockSize`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_bf16_dim128_static_splitk_kernels.cuh#L167)

<a id="rule-ce22662df95b4"></a> `::smallm_attention_decode_fp8_qkpertoken_perhead_vperhead_dynamic_splitk_kernel`。分支 `编译分支 SRC_ATTENTION_DECODE_SM90_DYNAMIC_SMALLM_FP8_QKPERTOKEN_PERHEAD_VPERHEAD_DIM128_DYNAMIC_SPLITK_KERNELS_CUH_`。参与组或分组 `kWarpGroupN` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/dynamic/smallm_fp8_qkpertoken_perhead_vperhead_dim128_dynamic_splitk_kernels.cuh#L40)

<a id="rule-d2dfea7aeebf1"></a> `::smallm_attention_decode_fp8_qkpertoken_perhead_vperhead_dynamic_splitk_kernel`。分支 `编译分支 SRC_ATTENTION_DECODE_SM90_DYNAMIC_SMALLM_FP8_QKPERTOKEN_PERHEAD_VPERHEAD_DIM128_DYNAMIC_SPLITK_KERNELS_CUH_`。参与组或分组 `kWarpsPerWrapGroup` 取 `4`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/dynamic/smallm_fp8_qkpertoken_perhead_vperhead_dim128_dynamic_splitk_kernels.cuh#L42)

<a id="rule-96e92518f3ff4"></a> `::smallm_attention_decode_fp8_qkpertoken_perhead_vperhead_dynamic_splitk_kernel`。分支 `编译分支 SRC_ATTENTION_DECODE_SM90_DYNAMIC_SMALLM_FP8_QKPERTOKEN_PERHEAD_VPERHEAD_DIM128_DYNAMIC_SPLITK_KERNELS_CUH_`。步幅 `kTaskStride` 取 `dynamic::kTaskScheduleInfoStride`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/dynamic/smallm_fp8_qkpertoken_perhead_vperhead_dim128_dynamic_splitk_kernels.cuh#L43)

<a id="rule-3763bc92c1563"></a> `::smallm_attention_decode_fp8_qkpertoken_perhead_vperhead_dynamic_splitk_kernel`。分支 `编译分支 SRC_ATTENTION_DECODE_SM90_DYNAMIC_SMALLM_FP8_QKPERTOKEN_PERHEAD_VPERHEAD_DIM128_DYNAMIC_SPLITK_KERNELS_CUH_`。线程数 `kMathThreads` 取 `size(TiledMmaQK{}) * kWarpGroupN`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/dynamic/smallm_fp8_qkpertoken_perhead_vperhead_dim128_dynamic_splitk_kernels.cuh#L41)

<a id="rule-3880f91d50228"></a> `::smallm_attention_decode_fp8_qkpertoken_perhead_vperhead_dynamic_splitk_kernel`。分支 `编译分支 SRC_ATTENTION_DECODE_SM90_DYNAMIC_SMALLM_FP8_QKPERTOKEN_PERHEAD_VPERHEAD_DIM128_DYNAMIC_SPLITK_KERNELS_CUH_`。缩放项 `kScaleByteSize` 取 `sizeof(float)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/dynamic/smallm_fp8_qkpertoken_perhead_vperhead_dim128_dynamic_splitk_kernels.cuh#L70)

<a id="rule-82d156e146c03"></a> `::smallm_attention_decode_fp8_qkpertoken_perhead_vperhead_dynamic_splitk_kernel`。分支 `编译分支 SRC_ATTENTION_DECODE_SM90_DYNAMIC_SMALLM_FP8_QKPERTOKEN_PERHEAD_VPERHEAD_DIM128_DYNAMIC_SPLITK_KERNELS_CUH_`。缩放项 `num_scale_per_row` 取 `num_dim_qk / kScaleByteSize`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/dynamic/smallm_fp8_qkpertoken_perhead_vperhead_dim128_dynamic_splitk_kernels.cuh#L71)

<a id="rule-fe82c85653321"></a> `::smallm_attention_decode_fp8_qkpertoken_perhead_vperhead_dynamic_splitk_kernel`。分支 `编译分支 SRC_ATTENTION_DECODE_SM90_DYNAMIC_SMALLM_FP8_QKPERTOKEN_PERHEAD_VPERHEAD_DIM128_DYNAMIC_SPLITK_KERNELS_CUH_，条件分支 (idx >= kMathThreads)`。tile 配置 `num_tile_full` 取 `task.num_tile_full`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/dynamic/smallm_fp8_qkpertoken_perhead_vperhead_dim128_dynamic_splitk_kernels.cuh#L156)

<a id="rule-7700cd137b691"></a> `::smallm_attention_decode_fp8_qkpertoken_perhead_vperhead_dynamic_splitk_kernel`。分支 `编译分支 SRC_ATTENTION_DECODE_SM90_DYNAMIC_SMALLM_FP8_QKPERTOKEN_PERHEAD_VPERHEAD_DIM128_DYNAMIC_SPLITK_KERNELS_CUH_，条件分支 (idx >= kMathThreads)`。tile 配置 `num_tile_kv` 取 `task.num_tile_kv`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/dynamic/smallm_fp8_qkpertoken_perhead_vperhead_dim128_dynamic_splitk_kernels.cuh#L155)

<a id="rule-cde90d18a8311"></a> `::smallm_attention_decode_fp8_qkpertoken_perhead_vperhead_dynamic_splitk_kernel`。分支 `编译分支 SRC_ATTENTION_DECODE_SM90_DYNAMIC_SMALLM_FP8_QKPERTOKEN_PERHEAD_VPERHEAD_DIM128_DYNAMIC_SPLITK_KERNELS_CUH_，条件分支 (idx >= kMathThreads)`。块配置 `num_blocks` 取 `task.num_blocks`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/dynamic/smallm_fp8_qkpertoken_perhead_vperhead_dim128_dynamic_splitk_kernels.cuh#L154)

<a id="rule-2ec3820c1507b"></a> `::smallm_attention_decode_fp8_qkpertoken_perhead_vperhead_dynamic_splitk_kernel`。分支 `编译分支 SRC_ATTENTION_DECODE_SM90_DYNAMIC_SMALLM_FP8_QKPERTOKEN_PERHEAD_VPERHEAD_DIM128_DYNAMIC_SPLITK_KERNELS_CUH_，条件分支 (idx >= kMathThreads)，前项的 else 分支`。tile 配置 `num_tile_causal` 取 `task.num_tile_causal`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/dynamic/smallm_fp8_qkpertoken_perhead_vperhead_dim128_dynamic_splitk_kernels.cuh#L287)

<a id="rule-d8dd2f6cb1cf9"></a> `::smallm_attention_decode_fp8_qkpertoken_perhead_vperhead_dynamic_splitk_kernel`。分支 `编译分支 SRC_ATTENTION_DECODE_SM90_DYNAMIC_SMALLM_FP8_QKPERTOKEN_PERHEAD_VPERHEAD_DIM128_DYNAMIC_SPLITK_KERNELS_CUH_，条件分支 (idx >= kMathThreads)，前项的 else 分支`。tile 配置 `num_tile_full` 取 `task.num_tile_full`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/dynamic/smallm_fp8_qkpertoken_perhead_vperhead_dim128_dynamic_splitk_kernels.cuh#L286)

<a id="rule-8c0cda9c1c941"></a> `::smallm_attention_decode_fp8_qkpertoken_perhead_vperhead_dynamic_splitk_kernel`。分支 `编译分支 SRC_ATTENTION_DECODE_SM90_DYNAMIC_SMALLM_FP8_QKPERTOKEN_PERHEAD_VPERHEAD_DIM128_DYNAMIC_SPLITK_KERNELS_CUH_，条件分支 (idx >= kMathThreads)，前项的 else 分支`。tile 配置 `num_tile_kv` 取 `task.num_tile_kv`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/dynamic/smallm_fp8_qkpertoken_perhead_vperhead_dim128_dynamic_splitk_kernels.cuh#L285)

<a id="rule-c772cc2fdf94d"></a> `::smallm_attention_decode_fp8_qkpertoken_perhead_vperhead_dynamic_splitk_kernel`。分支 `编译分支 SRC_ATTENTION_DECODE_SM90_DYNAMIC_SMALLM_FP8_QKPERTOKEN_PERHEAD_VPERHEAD_DIM128_DYNAMIC_SPLITK_KERNELS_CUH_，条件分支 (idx >= kMathThreads)，前项的 else 分支`。参与组或分组 `idx_in_warpgroup` 取 `idx % 128`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/dynamic/smallm_fp8_qkpertoken_perhead_vperhead_dim128_dynamic_splitk_kernels.cuh#L204)

<a id="rule-f0002daaab2bf"></a> `::smallm_attention_decode_fp8_qkpertoken_perhead_vperhead_dynamic_splitk_kernel`。分支 `编译分支 SRC_ATTENTION_DECODE_SM90_DYNAMIC_SMALLM_FP8_QKPERTOKEN_PERHEAD_VPERHEAD_DIM128_DYNAMIC_SPLITK_KERNELS_CUH_，条件分支 (idx >= kMathThreads)，前项的 else 分支`。参与组或分组 `ilane_in_warpgroup` 取 `idx_in_warpgroup % 32`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/dynamic/smallm_fp8_qkpertoken_perhead_vperhead_dim128_dynamic_splitk_kernels.cuh#L206)

<a id="rule-5ebbf7aeabfdc"></a> `::smallm_attention_decode_fp8_qkpertoken_perhead_vperhead_dynamic_splitk_kernel`。分支 `编译分支 SRC_ATTENTION_DECODE_SM90_DYNAMIC_SMALLM_FP8_QKPERTOKEN_PERHEAD_VPERHEAD_DIM128_DYNAMIC_SPLITK_KERNELS_CUH_，条件分支 (idx >= kMathThreads)，前项的 else 分支`。参与组或分组 `iwarp_in_warpgroup` 取 `idx_in_warpgroup / 32`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/dynamic/smallm_fp8_qkpertoken_perhead_vperhead_dim128_dynamic_splitk_kernels.cuh#L205)

<a id="rule-f153485a93f58"></a> `::smallm_attention_decode_fp8_qkpertoken_perhead_vperhead_dynamic_splitk_kernel`。分支 `编译分支 SRC_ATTENTION_DECODE_SM90_DYNAMIC_SMALLM_FP8_QKPERTOKEN_PERHEAD_VPERHEAD_DIM128_DYNAMIC_SPLITK_KERNELS_CUH_，条件分支 (idx >= kMathThreads)，前项的 else 分支`。参与组或分组 `kIWarpgroup` 取 `0`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/dynamic/smallm_fp8_qkpertoken_perhead_vperhead_dim128_dynamic_splitk_kernels.cuh#L209)

<a id="rule-e3c37d28eb4b9"></a> `::smallm_attention_decode_fp8_qkpertoken_perhead_vperhead_dynamic_splitk_kernel`。分支 `编译分支 SRC_ATTENTION_DECODE_SM90_DYNAMIC_SMALLM_FP8_QKPERTOKEN_PERHEAD_VPERHEAD_DIM128_DYNAMIC_SPLITK_KERNELS_CUH_，条件分支 (idx >= kMathThreads)，条件分支 (is_leader_in_load)`。块配置 `kBlockPerTileN` 取 `kTileN / kBlockSize`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/dynamic/smallm_fp8_qkpertoken_perhead_vperhead_dim128_dynamic_splitk_kernels.cuh#L175)

<a id="rule-0cc1d8684e01a"></a> `::smallm_attention_decode_fp8_qkpertoken_perhead_vperhead_static_splitk_kernel`。分支 `编译分支 SRC_ATTENTION_DECODE_SM90_STATIC_SMALLM_FP8_QKPERTOKEN_PERHEAD_VPERHEAD_DIM128_STATIC_SPLITK_KERNELS_CUH_`。warp 数 `kMathWarps` 取 `kMathThreads / 32`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_fp8_qkpertoken_perhead_vperhead_dim128_static_splitk_kernels.cuh#L49)

<a id="rule-62cbc14d0410d"></a> `::smallm_attention_decode_fp8_qkpertoken_perhead_vperhead_static_splitk_kernel`。分支 `编译分支 SRC_ATTENTION_DECODE_SM90_STATIC_SMALLM_FP8_QKPERTOKEN_PERHEAD_VPERHEAD_DIM128_STATIC_SPLITK_KERNELS_CUH_`。参与组或分组 `kWarpsPerWrapGroup` 取 `4`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_fp8_qkpertoken_perhead_vperhead_dim128_static_splitk_kernels.cuh#L50)

<a id="rule-ba2fde3aaa200"></a> `::smallm_attention_decode_fp8_qkpertoken_perhead_vperhead_static_splitk_kernel`。分支 `编译分支 SRC_ATTENTION_DECODE_SM90_STATIC_SMALLM_FP8_QKPERTOKEN_PERHEAD_VPERHEAD_DIM128_STATIC_SPLITK_KERNELS_CUH_`。线程数 `kMathThreads` 取 `size(TiledMmaQK{}) * kWarpGroupN`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_fp8_qkpertoken_perhead_vperhead_dim128_static_splitk_kernels.cuh#L48)

<a id="rule-5d7d13702ace0"></a> `::smallm_attention_decode_fp8_qkpertoken_perhead_vperhead_static_splitk_kernel`。分支 `编译分支 SRC_ATTENTION_DECODE_SM90_STATIC_SMALLM_FP8_QKPERTOKEN_PERHEAD_VPERHEAD_DIM128_STATIC_SPLITK_KERNELS_CUH_`。缩放项 `kScaleByteSize` 取 `sizeof(float)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_fp8_qkpertoken_perhead_vperhead_dim128_static_splitk_kernels.cuh#L98)

<a id="rule-806545ca02546"></a> `::smallm_attention_decode_fp8_qkpertoken_perhead_vperhead_static_splitk_kernel`。分支 `编译分支 SRC_ATTENTION_DECODE_SM90_STATIC_SMALLM_FP8_QKPERTOKEN_PERHEAD_VPERHEAD_DIM128_STATIC_SPLITK_KERNELS_CUH_`。缩放项 `num_scale_per_row` 取 `num_dim_qk / kScaleByteSize`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_fp8_qkpertoken_perhead_vperhead_dim128_static_splitk_kernels.cuh#L99)

<a id="rule-dd3d59369ff91"></a> `::smallm_attention_decode_fp8_qkpertoken_perhead_vperhead_static_splitk_kernel`。分支 `编译分支 SRC_ATTENTION_DECODE_SM90_STATIC_SMALLM_FP8_QKPERTOKEN_PERHEAD_VPERHEAD_DIM128_STATIC_SPLITK_KERNELS_CUH_，条件分支 (idx >= kMathThreads)`。块配置 `kBlockPerTileN` 取 `kTileN / kBlockSize`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_fp8_qkpertoken_perhead_vperhead_dim128_static_splitk_kernels.cuh#L187)

<a id="rule-31d50a0810036"></a> `::smallm_attention_decode_fp8_qpertoken_perhead_kvpertensor_dynamic_splitk_kernel`。分支 `编译分支 SRC_ATTENTION_DECODE_SM90_DYNAMIC_SMALLM_FP8_QPERTOKEN_PERHEAD_KVPERTENSOR_DIM128_DYNAMIC_SPLITK_KERNELS_CUH_`。参与组或分组 `kWarpGroupN` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/dynamic/smallm_fp8_qpertoken_perhead_kvpertensor_dim128_dynamic_splitk_kernels.cuh#L39)

[返回SM90 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-907c823e8)
