# SM100 · 内核配置如何取值（13）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-99a4bab3be2af"></a> `::operator()`。cluster 配置 `cluster_size` 取 `size(ClusterShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L392)

<a id="rule-b7a2bf4a3038f"></a> `::operator()`。cluster 配置 `cluster_size` 取 `size(ClusterShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L485)

<a id="rule-611b2097bb9f1"></a> `::operator()`。cluster 配置 `cluster_size` 取 `size(ClusterShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L490)

<a id="rule-2cb4e6d30146d"></a> `::operator()`。cluster 配置 `cluster_size` 取 `size(ClusterShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L501)

<a id="rule-e429028869045"></a> `::operator()`。tile 配置 `NumEpiSubtilesM` 取 `CUTE_STATIC_V(size<3>(tTR_tAcc))`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L782)

<a id="rule-80987dae0e290"></a> `::operator()`。tile 配置 `NumEpiSubtilesM` 取 `CUTE_STATIC_V(size<3>(tTR_tAcc))`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L702)

<a id="rule-089ac5a3f4b30"></a> `::operator()`。tile 配置 `NumEpiSubtilesM` 取 `CUTE_STATIC_V(size<3>(tTR_tAcc))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L783)

<a id="rule-bee5dd41ce636"></a> `::operator()`。tile 配置 `NumEpiSubtilesM` 取 `CUTE_STATIC_V(size<3>(tTR_tAcc))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L744)

<a id="rule-ac739360b9a83"></a> `::operator()`。tile 配置 `NumEpiSubtilesM` 取 `CUTE_STATIC_V(size<3>(tTR_tAcc))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L774)

<a id="rule-eba7df88961da"></a> `::operator()`。tile 配置 `NumEpiSubtilesM` 取 `CUTE_STATIC_V(size<3>(tTR_tAcc))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L774)

<a id="rule-bdd58af806460"></a> `::operator()`。tile 配置 `NumEpiSubtilesM` 取 `CUTE_STATIC_V(size<3>(tTR_tAcc))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L694)

<a id="rule-520143abca558"></a> `::operator()`。tile 配置 `NumEpiSubtilesM` 取 `CUTE_STATIC_V(size<3>(tTR_tAcc))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L702)

<a id="rule-0b96c8a2c7c88"></a> `::operator()`。tile 配置 `NumEpiSubtilesM` 取 `CUTE_STATIC_V(size<3>(tTR_tAcc))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L694)

<a id="rule-7f02e489129b0"></a> `::operator()`。tile 配置 `NumEpiSubtilesN` 取 `CUTE_STATIC_V(size<4>(tTR_tAcc))`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L781)

<a id="rule-b23a848374be0"></a> `::operator()`。tile 配置 `NumEpiSubtilesN` 取 `CUTE_STATIC_V(size<4>(tTR_tAcc))`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L701)

<a id="rule-ac4aebf9808a0"></a> `::operator()`。tile 配置 `NumEpiSubtilesN` 取 `CUTE_STATIC_V(size<4>(tTR_tAcc))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L782)

<a id="rule-f8633f6faf1e8"></a> `::operator()`。tile 配置 `NumEpiSubtilesN` 取 `CUTE_STATIC_V(size<4>(tTR_tAcc))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L743)

<a id="rule-091d0ee59a97e"></a> `::operator()`。tile 配置 `NumEpiSubtilesN` 取 `CUTE_STATIC_V(size<4>(tTR_tAcc))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L773)

<a id="rule-61fe0f3452151"></a> `::operator()`。tile 配置 `NumEpiSubtilesN` 取 `CUTE_STATIC_V(size<4>(tTR_tAcc))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L773)

<a id="rule-c5b26a4a849cb"></a> `::operator()`。tile 配置 `NumEpiSubtilesN` 取 `CUTE_STATIC_V(size<4>(tTR_tAcc))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L693)

<a id="rule-9d1d447427f5a"></a> `::operator()`。tile 配置 `NumEpiSubtilesN` 取 `CUTE_STATIC_V(size<4>(tTR_tAcc))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L701)

<a id="rule-acb83a1c65ea9"></a> `::operator()`。tile 配置 `NumEpiSubtilesN` 取 `CUTE_STATIC_V(size<4>(tTR_tAcc))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L693)

<a id="rule-d7b903323bad2"></a> `::sm100_bf16_gemm_impl`。分支 `编译分支 defined(__CLION_IDE__)`。MMA 组织 `UMMA_K` 取 `16`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_bf16_gemm.cuh#L62)

<a id="rule-77a543aa53df0"></a> `::sm100_bf16_gemm_impl`。分支 `编译分支 defined(__CLION_IDE__)`。MMA 组织 `UMMA_M` 取 `LAYOUT_AD_M * kNumMulticast`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_bf16_gemm.cuh#L60)

<a id="rule-f1b9ec7e4e33f"></a> `::sm100_bf16_gemm_impl`。分支 `编译分支 defined(__CLION_IDE__)`。MMA 组织 `UMMA_N` 取 `kSwapAB ? BLOCK_M : BLOCK_N`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_bf16_gemm.cuh#L61)

<a id="rule-6e41b67c5b8a0"></a> `::sm100_bf16_gemm_impl`。分支 `编译分支 defined(__CLION_IDE__)`。共享内存配置 `SMEM_A_SIZE_PER_STAGE` 取 `LOAD_BLOCK_M * BLOCK_K * sizeof(cutlass::bfloat16_t)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_bf16_gemm.cuh#L86)

<a id="rule-b738f3cd27eae"></a> `::sm100_bf16_gemm_impl`。分支 `编译分支 defined(__CLION_IDE__)`。共享内存配置 `SMEM_B_SIZE_PER_STAGE` 取 `LOAD_BLOCK_N * BLOCK_K * sizeof(cutlass::bfloat16_t)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_bf16_gemm.cuh#L87)

<a id="rule-67b6fd7ff117c"></a> `::sm100_bf16_gemm_impl`。分支 `编译分支 defined(__CLION_IDE__)`。共享内存配置 `SMEM_CD_SIZE_PER_STAGE` 取 `STORE_BLOCK_M * STORE_BLOCK_N * sizeof(cd_dtype_t)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_bf16_gemm.cuh#L84)

<a id="rule-9ebedf793122a"></a> `::sm100_bf16_gemm_impl`。分支 `编译分支 defined(__CLION_IDE__)`。坐标布局 `LAYOUT_AD_M` 取 `128`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_bf16_gemm.cuh#L59)

<a id="rule-5c1a88bd86e4c"></a> `::sm100_bf16_gemm_impl`。分支 `编译分支 defined(__CLION_IDE__)`。块配置 `BLOCK_K` 取 `BLOCK_K_ * kNumStagesPerMerge`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_bf16_gemm.cuh#L49)

<a id="rule-bb1cafd8d8f9f"></a> `::sm100_bf16_gemm_impl`。分支 `编译分支 defined(__CLION_IDE__)`。块配置 `LOAD_BLOCK_M` 取 `BLOCK_M / (kIsMulticastOnA ? kNumMulticast: 1)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_bf16_gemm.cuh#L63)

<a id="rule-03959a631a212"></a> `::sm100_bf16_gemm_impl`。分支 `编译分支 defined(__CLION_IDE__)`。块配置 `LOAD_BLOCK_N` 取 `BLOCK_N / (kIsMulticastOnA ? 1 : kNumMulticast)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_bf16_gemm.cuh#L64)

<a id="rule-d9983e6ed4cfd"></a> `::sm100_bf16_gemm_impl`。分支 `编译分支 defined(__CLION_IDE__)`。块配置 `STORE_BLOCK_M` 取 `kSwapAB ? 16 : cute::min<uint32_t>(BLOCK_M, LAYOUT_AD_M)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_bf16_gemm.cuh#L78)

<a id="rule-0dfb63838b680"></a> `::sm100_bf16_gemm_impl`。分支 `编译分支 defined(__CLION_IDE__)`。块配置 `STORE_BLOCK_N` 取 `kSwapAB ? BLOCK_N : kSwizzleCDMode / sizeof(cd_dtype_t)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_bf16_gemm.cuh#L79)

<a id="rule-fc96149717045"></a> `::sm100_bf16_gemm_impl`。分支 `编译分支 defined(__CLION_IDE__)`。尺寸 `UMMA_A_SIZE_PER_STAGE` 取 `math::constexpr_align(LOAD_BLOCK_M, LAYOUT_AD_M) * BLOCK_K * sizeof(nv_bfloat16)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_bf16_gemm.cuh#L93)

<a id="rule-f3babcf20ad36"></a> `::sm100_bf16_gemm_impl`。分支 `编译分支 defined(__CLION_IDE__)`。流水级数 `kNumEpilogueStages` 取 `2`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_bf16_gemm.cuh#L74)

<a id="rule-fa5b654b84c5c"></a> `::sm100_bf16_gemm_impl`。分支 `编译分支 defined(__CLION_IDE__)`。流水级数 `kNumMinStages` 取 `8`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_bf16_gemm.cuh#L47)

<a id="rule-4a98303f17ae0"></a> `::sm100_bf16_gemm_impl`。分支 `编译分支 defined(__CLION_IDE__)`。流水级数 `kNumStagesPerMerge` 取 `kDoMergeStages ? kNumStages_ / kNumMinStages : 1`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_bf16_gemm.cuh#L48)

<a id="rule-36689960d1f9e"></a> `::sm100_bf16_gemm_impl`。分支 `编译分支 defined(__CLION_IDE__)`。流水级数 `kNumStages` 取 `kNumStages_ / kNumStagesPerMerge`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_bf16_gemm.cuh#L50)

<a id="rule-2e5595ecda246"></a> `::sm100_bf16_gemm_impl`。分支 `编译分支 defined(__CLION_IDE__)`。流水级数 `kNumTMAStoreStages` 取 `2`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_bf16_gemm.cuh#L75)

<a id="rule-e2fccc4b3acb8"></a> `::sm100_bf16_gemm_impl`。分支 `编译分支 defined(__CLION_IDE__)`。线程数 `kNumUMMAStoreThreads` 取 `kSwapAB ? kNumEpilogueThreads: STORE_BLOCK_M`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_bf16_gemm.cuh#L80)

<a id="rule-165416be8dfe5"></a> `::sm100_bf16_gemm_impl`。分支 `编译分支 defined(__CLION_IDE__)，条件分支 (warp_idx == 0 and cute::elect_one_sync())，前项的 else 分支，条件分支 (warp_idx == 1 and is_leader_cta)`。块配置 `BLOCK_ATOM_K` 取 `BLOCK_K / kNumStagesPerMerge`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_bf16_gemm.cuh#L266)

<a id="rule-b498d6a9ab618"></a> `::sm100_bf16_gemm_impl`。分支 `编译分支 defined(__CLION_IDE__)，条件分支 (warp_idx == 0 and cute::elect_one_sync())，前项的 else 分支，条件分支 (warp_idx == 1 and is_leader_cta)`。块配置 `kMayHaveTailKBlock` 取 `is_k_grouped_contiguous(kGemmType) ? (kKAlignment % BLOCK_K != 0) : (SHAPE_K == 0 or SHAPE_K % BLOCK_K != 0)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_bf16_gemm.cuh#L313)

<a id="rule-971b5e16e1f29"></a> `::sm100_bf16_mega_moe_impl`。分支 `编译分支 defined(__CLION_IDE__)`。MMA 组织 `UMMA_K` 取 `16`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_bf16_mega_moe.cuh#L138)

<a id="rule-d716003b18a3c"></a> `::sm100_bf16_mega_moe_impl`。分支 `编译分支 defined(__CLION_IDE__)`。MMA 组织 `UMMA_M` 取 `LAYOUT_AD_M * 2`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_bf16_mega_moe.cuh#L135)

<a id="rule-dd46d15463638"></a> `::sm100_bf16_mega_moe_impl`。分支 `编译分支 defined(__CLION_IDE__)`。MMA 组织 `UMMA_N` 取 `BLOCK_M`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_bf16_mega_moe.cuh#L136)

<a id="rule-f7c6c230de11c"></a> `::sm100_bf16_mega_moe_impl`。分支 `编译分支 defined(__CLION_IDE__)`。坐标布局 `LAYOUT_AD_M` 取 `128`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_bf16_mega_moe.cuh#L134)

<a id="rule-ec7bf00286705"></a> `::sm100_bf16_mega_moe_impl`。分支 `编译分支 defined(__CLION_IDE__)`。坐标布局 `bf16_intermediate_token_layout` 取 `layout::Data(kIntermediateHidden * sizeof(nv_bfloat16))`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_bf16_mega_moe.cuh#L91)

<a id="rule-ec490f55c1915"></a> `::sm100_bf16_mega_moe_impl`。分支 `编译分支 defined(__CLION_IDE__)`。坐标布局 `bf16_token_layout` 取 `layout::Data(kHidden * sizeof(nv_bfloat16))`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_bf16_mega_moe.cuh#L90)

<a id="rule-1d669458a48f2"></a> `::sm100_bf16_mega_moe_impl`。分支 `编译分支 defined(__CLION_IDE__)`。坐标布局 `input_topk_idx_layout` 取 `layout::Data(kNumTopk * sizeof(int64_t), false)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_bf16_mega_moe.cuh#L92)

<a id="rule-0b26d843de851"></a> `::sm100_bf16_mega_moe_impl`。分支 `编译分支 defined(__CLION_IDE__)`。坐标布局 `input_topk_weights_layout` 取 `layout::Data(kNumTopk * sizeof(float), false)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_bf16_mega_moe.cuh#L93)

<a id="rule-bedef6dce6081"></a> `::sm100_bf16_mega_moe_impl`。分支 `编译分支 defined(__CLION_IDE__)`。坐标布局 `l1_topk_weights_layout` 取 `layout::Data(sizeof(float), false)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_bf16_mega_moe.cuh#L94)

<a id="rule-80977b72a647d"></a> `::sm100_bf16_mega_moe_impl`。分支 `编译分支 defined(__CLION_IDE__)`。坐标布局 `pull_layout` 取 `layout::Data(kNumBytesPerPull)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_bf16_mega_moe.cuh#L189)

<a id="rule-6a827e415f0c2"></a> `::sm100_bf16_mega_moe_impl`。分支 `编译分支 defined(__CLION_IDE__)`。块配置 `L1_OUT_BLOCK_N` 取 `BLOCK_N / 2`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_bf16_mega_moe.cuh#L160)

<a id="rule-2900f69843af3"></a> `::sm100_bf16_mega_moe_impl`。分支 `编译分支 defined(__CLION_IDE__)`。块配置 `LOAD_BLOCK_M` 取 `BLOCK_M / 2`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_bf16_mega_moe.cuh#L139)

<a id="rule-76b46a36f3da1"></a> `::sm100_bf16_mega_moe_impl`。分支 `编译分支 defined(__CLION_IDE__)`。块配置 `LOAD_BLOCK_N` 取 `BLOCK_N`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_bf16_mega_moe.cuh#L140)

<a id="rule-251b2ba28b056"></a> `::sm100_bf16_mega_moe_impl`。分支 `编译分支 defined(__CLION_IDE__)`。块配置 `UMMA_BLOCK_K` 取 `64`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_bf16_mega_moe.cuh#L137)

<a id="rule-bdeba49fab37f"></a> `::sm100_bf16_mega_moe_impl`。分支 `编译分支 defined(__CLION_IDE__)`。寄存器项 `kNumDispatchRegisters` 取 `kUseMoreEpilogueRegisters ? 48 : 96`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_bf16_mega_moe.cuh#L275)

<a id="rule-da65582dc47f9"></a> `::sm100_bf16_mega_moe_impl`。分支 `编译分支 defined(__CLION_IDE__)`。寄存器项 `kNumEpilogueRegisters` 取 `kUseMoreEpilogueRegisters ? 208 : 160`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_bf16_mega_moe.cuh#L277)

<a id="rule-596d4e12226f3"></a> `::sm100_bf16_mega_moe_impl`。分支 `编译分支 defined(__CLION_IDE__)`。寄存器项 `kNumNonEpilogueRegisters` 取 `kUseMoreEpilogueRegisters ? 40 : 88`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_bf16_mega_moe.cuh#L276)

<a id="rule-95712a08a2142"></a> `::sm100_bf16_mega_moe_impl`。分支 `编译分支 defined(__CLION_IDE__)`。寄存器项 `kUseMoreEpilogueRegisters` 取 `kNumExpertsPerRank <= 64`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_bf16_mega_moe.cuh#L274)

<a id="rule-e6cc584ae4ed1"></a> `::sm100_bf16_mega_moe_impl`。分支 `编译分支 defined(__CLION_IDE__)`。对齐要求 `kSharedMemoryAlignment` 取 `1024`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_bf16_mega_moe.cuh#L155)

<a id="rule-104bca5b565f6"></a> `::sm100_bf16_mega_moe_impl`。分支 `编译分支 defined(__CLION_IDE__)`。屏障 `kAfterWorkspaceCleanBarrierTag` 取 `3`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_bf16_mega_moe.cuh#L270)

<a id="rule-f25264df7051c"></a> `::sm100_bf16_mega_moe_impl`。分支 `编译分支 defined(__CLION_IDE__)`。屏障 `kBeforeCombineReduceBarrierTag` 取 `2`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_bf16_mega_moe.cuh#L269)

<a id="rule-ff56b153e9818"></a> `::sm100_bf16_mega_moe_impl`。分支 `编译分支 defined(__CLION_IDE__)`。屏障 `kBeforeDispatchPullBarrierTag` 取 `1`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_bf16_mega_moe.cuh#L268)

<a id="rule-c4637fd4e9ac2"></a> `::sm100_bf16_mega_moe_impl`。分支 `编译分支 defined(__CLION_IDE__)`。屏障 `kDispatchBarrierIdx` 取 `0`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_bf16_mega_moe.cuh#L262)

<a id="rule-8f659b6ae89c9"></a> `::sm100_bf16_mega_moe_impl`。分支 `编译分支 defined(__CLION_IDE__)`。屏障 `kDispatchWithEpilogueBarrierIdx` 取 `1`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_bf16_mega_moe.cuh#L263)

<a id="rule-623efebdb1bf7"></a> `::sm100_bf16_mega_moe_impl`。分支 `编译分支 defined(__CLION_IDE__)`。屏障 `kEpilogueFullBarrierIdx` 取 `2`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_bf16_mega_moe.cuh#L264)

<a id="rule-c61aea594aa32"></a> `::sm100_bf16_mega_moe_impl`。分支 `编译分支 defined(__CLION_IDE__)`。屏障 `kEpilogueWGBarrierStartIdx` 取 `3`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_bf16_mega_moe.cuh#L265)

<a id="rule-916576d490403"></a> `::sm100_bf16_mega_moe_impl`。分支 `编译分支 defined(__CLION_IDE__)`。流水级数 `kNumEpilogueStages` 取 `2`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_bf16_mega_moe.cuh#L151)

<a id="rule-c9486f466c0e2"></a> `::sm100_bf16_mega_moe_impl`。分支 `编译分支 defined(__CLION_IDE__)`。流水级数 `kNumTMAStoreStages` 取 `2`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_bf16_mega_moe.cuh#L152)

<a id="rule-36d0a040e14c7"></a> `::sm100_bf16_mega_moe_impl`。分支 `编译分支 defined(__CLION_IDE__)，条件分支 (warp_idx < kNumDispatchWarps)`。warp 数 `kNumGlobalWarps` 取 `kNumSMs * kNumDispatchWarps`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_bf16_mega_moe.cuh#L388)

<a id="rule-b002f9731d684"></a> `::sm100_bf16_mega_moe_impl`。分支 `编译分支 defined(__CLION_IDE__)，条件分支 (warp_idx < kNumDispatchWarps)`。块配置 `kNumL1BlockNs` 取 `L1_SHAPE_N / BLOCK_N`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_bf16_mega_moe.cuh#L486)

<a id="rule-1343118c43dc4"></a> `::sm100_bf16_mega_moe_impl`。分支 `该源位置选中的条件分支`。warp 配置 `kNumRowsPerWarp` 取 `STORE_BLOCK_M / 8`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_bf16_mega_moe.cuh#L990)

<a id="rule-c5fefa9fbf961"></a> `::sm100_bf16_mega_moe_impl`。分支 `该源位置选中的条件分支`。块配置 `WG_BLOCK_M` 取 `BLOCK_M / kNumEpilogueWarpgroups`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_bf16_mega_moe.cuh#L810)

<a id="rule-1442679ef7e1e"></a> `::sm100_bf16_mega_moe_impl`。分支 `该源位置选中的条件分支`。寄存器项 `kNumMaxRegistersForBuffer` 取 `128`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_bf16_mega_moe.cuh#L1111)

<a id="rule-39a164b639fd9"></a> `::sm100_bmn_bnk_mn_gemm`。共享内存配置 `smem_a_per_stage` 取 `block_m * block_k * sizeof(cutlass::bfloat16_t)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm100_bmk_bnk_mn.hpp#L89)

<a id="rule-10bc60d2ecc2a"></a> `::sm100_bmn_bnk_mn_gemm`。共享内存配置 `smem_b_per_stage` 取 `block_n * block_k * sizeof(cutlass::bfloat16_t)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm100_bmk_bnk_mn.hpp#L90)

<a id="rule-0bcefb4cabbb0"></a> `::sm100_bmn_bnk_mn_gemm`。块配置 `block_k` 取 `64`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm100_bmk_bnk_mn.hpp#L69)

<a id="rule-0bce18fab5b94"></a> `::sm100_bmn_bnk_mn_gemm`。块配置 `block_m` 取 `128`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm100_bmk_bnk_mn.hpp#L67)

<a id="rule-34c52b4f79cc0"></a> `::sm100_bmn_bnk_mn_gemm`。块配置 `block_n` 取 `128`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm100_bmk_bnk_mn.hpp#L68)

<a id="rule-3f762c58af9d9"></a> `::sm100_bmn_bnk_mn_gemm`。块配置 `num_mn_blocks` 取 `ceil_div(m, block_m) * ceil_div(n, block_n)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm100_bmk_bnk_mn.hpp#L80)

<a id="rule-710ff3e85f3f9"></a> `::sm100_bmn_bnk_mn_gemm`。块配置 `num_sk_blocks` 取 `s * (k / block_k)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm100_bmk_bnk_mn.hpp#L81)

<a id="rule-17ece1d934c90"></a> `::sm100_bmn_bnk_mn_gemm`。屏障 `smem_barrier` 取 `num_stages * 8 * 3 + 2 * 8 * 2 + 8`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm100_bmk_bnk_mn.hpp#L91)

<a id="rule-18beefd9ad0d2"></a> `::sm100_bmn_bnk_mn_gemm`。线程数 `num_threads` 取 `128`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm100_bmk_bnk_mn.hpp#L70)

<a id="rule-3fedf0c88f6ee"></a> `::sm100_bmn_bnk_mn_gemm_impl`。分支 `编译分支 defined(__CLION_IDE__)`。共享内存配置 `SMEM_A_SIZE_PER_STAGE` 取 `BLOCK_M * BLOCK_K * sizeof(cutlass::bfloat16_t)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_bmk_bnk_mn.cuh#L44)

<a id="rule-88855f2e13882"></a> `::sm100_bmn_bnk_mn_gemm_impl`。分支 `编译分支 defined(__CLION_IDE__)`。共享内存配置 `SMEM_B_SIZE_PER_STAGE` 取 `BLOCK_N * BLOCK_K * sizeof(cutlass::bfloat16_t)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_bmk_bnk_mn.cuh#L45)

<a id="rule-09c60e1afc159"></a> `::sm100_bmn_bnk_mn_gemm_impl`。分支 `编译分支 defined(__CLION_IDE__)`。共享内存配置 `SMEM_CD_SIZE_PER_STAGE` 取 `BLOCK_M * kSwizzleCDMode`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_bmk_bnk_mn.cuh#L42)

<a id="rule-5e2948662e4f9"></a> `::sm100_bmn_bnk_mn_gemm_impl`。分支 `编译分支 defined(__CLION_IDE__)`。坐标布局 `LAYOUT_AD_M` 取 `128`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_bmk_bnk_mn.cuh#L29)

<a id="rule-9c416a1eebd98"></a> `::sm100_bmn_bnk_mn_gemm_impl`。分支 `编译分支 defined(__CLION_IDE__)`。块配置 `STORE_BLOCK_N` 取 `kSwizzleCDMode / sizeof(float)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_bmk_bnk_mn.cuh#L194)

<a id="rule-74b775a51a71c"></a> `::sm100_bmn_bnk_mn_gemm_impl`。分支 `编译分支 defined(__CLION_IDE__)`。流水级数 `kNumTMAStoreStages` 取 `2`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_bmk_bnk_mn.cuh#L30)

<a id="rule-8f9444a352220"></a> `::sm100_bmn_bnk_mn_gemm_impl`。分支 `编译分支 defined(__CLION_IDE__)，条件分支 (warp_idx == 0)，前项的 else 分支，条件分支 (warp_idx == 1)`。MMA 组织 `UMMA_K` 取 `32 / sizeof(cutlass::bfloat16_t)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_bmk_bnk_mn.cuh#L137)

<a id="rule-23d5d39e0c5d8"></a> `::sm100_bmn_bnk_mn_gemm_impl`。分支 `编译分支 defined(__CLION_IDE__)，条件分支 (warp_idx == 0)，前项的 else 分支，条件分支 (warp_idx == 1)`。MMA 组织 `UMMA_M` 取 `LAYOUT_AD_M`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_bmk_bnk_mn.cuh#L135)

<a id="rule-8ba3a0d8091b6"></a> `::sm100_bmn_bnk_mn_gemm_impl`。分支 `编译分支 defined(__CLION_IDE__)，条件分支 (warp_idx == 0)，前项的 else 分支，条件分支 (warp_idx == 1)`。MMA 组织 `UMMA_N` 取 `BLOCK_N`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_bmk_bnk_mn.cuh#L136)

<a id="rule-94ac4eb10bf66"></a> `::sm100_cluster_shape_to_im2col_tma_atom_A`。cluster 配置 `IsDynamicCluster` 取 `not cute::is_static_v<ClusterShapeMNK>`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/collective/builders/sm100_common.inl#L67)

<a id="rule-a3a20da11b3bf"></a> `::sm100_cluster_shape_to_im2col_tma_atom_A`。cluster 配置 `IsDynamicCluster` 取 `not cute::is_static_v<ClusterShapeMNK>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/builders/sm100_common.inl#L67)

<a id="rule-8c94d19828c5e"></a> `::sm100_cluster_shape_to_im2col_tma_atom_A`。cluster 配置 `IsDynamicCluster` 取 `not cute::is_static_v<ClusterShapeMNK>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/builders/sm100_common.inl#L67)

<a id="rule-ed835ec1681c5"></a> `::sm100_cluster_shape_to_im2col_tma_atom_B`。cluster 配置 `IsDynamicCluster` 取 `not cute::is_static_v<ClusterShapeMNK>`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/collective/builders/sm100_common.inl#L103)

<a id="rule-f34125ca31531"></a> `::sm100_cluster_shape_to_im2col_tma_atom_B`。cluster 配置 `IsDynamicCluster` 取 `not cute::is_static_v<ClusterShapeMNK>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/builders/sm100_common.inl#L103)

<a id="rule-4cda6ac9e8703"></a> `::sm100_cluster_shape_to_im2col_tma_atom_B`。cluster 配置 `IsDynamicCluster` 取 `not cute::is_static_v<ClusterShapeMNK>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/builders/sm100_common.inl#L103)

[返回SM100 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-d9935fe34)
