# SM100 · 内核配置如何取值（16）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-5e6901a99a904"></a> `::sm100_fp8_fp4_gemm_1d1d_impl`。分支 `编译分支 defined(__CLION_IDE__)`。共享内存配置 `SMEM_SFB_SIZE_PER_STAGE` 取 `SF_BLOCK_N * sizeof(uint32_t)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_fp8_fp4_gemm_1d1d.cuh#L89)

<a id="rule-d10e3b5ad0d87"></a> `::sm100_fp8_fp4_gemm_1d1d_impl`。分支 `编译分支 defined(__CLION_IDE__)`。坐标布局 `LAYOUT_AD_M` 取 `128`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_fp8_fp4_gemm_1d1d.cuh#L49)

<a id="rule-21e714cf96a01"></a> `::sm100_fp8_fp4_gemm_1d1d_impl`。分支 `编译分支 defined(__CLION_IDE__)`。块配置 `LOAD_BLOCK_M` 取 `BLOCK_M / (kIsMulticastOnA ? kNumMulticast: 1)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_fp8_fp4_gemm_1d1d.cuh#L53)

<a id="rule-0c4dda0a1a8c2"></a> `::sm100_fp8_fp4_gemm_1d1d_impl`。分支 `编译分支 defined(__CLION_IDE__)`。块配置 `LOAD_BLOCK_N` 取 `BLOCK_N / (kIsMulticastOnA ? 1 : kNumMulticast)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_fp8_fp4_gemm_1d1d.cuh#L54)

<a id="rule-fd62983de3557"></a> `::sm100_fp8_fp4_gemm_1d1d_impl`。分支 `编译分支 defined(__CLION_IDE__)`。块配置 `SF_BLOCK_M` 取 `math::constexpr_align(BLOCK_M, kNumUTCCPAlignedElems)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_fp8_fp4_gemm_1d1d.cuh#L63)

<a id="rule-4c4d91a172e39"></a> `::sm100_fp8_fp4_gemm_1d1d_impl`。分支 `编译分支 defined(__CLION_IDE__)`。块配置 `SF_BLOCK_N` 取 `math::constexpr_align(BLOCK_N, kNumUTCCPAlignedElems)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_fp8_fp4_gemm_1d1d.cuh#L64)

<a id="rule-c87697fbdfeff"></a> `::sm100_fp8_fp4_gemm_1d1d_impl`。分支 `编译分支 defined(__CLION_IDE__)`。块配置 `STORE_BLOCK_M` 取 `kSwapAB ? 16 : cute::min<uint32_t>(BLOCK_M, LAYOUT_AD_M)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_fp8_fp4_gemm_1d1d.cuh#L78)

<a id="rule-1964dde22fa09"></a> `::sm100_fp8_fp4_gemm_1d1d_impl`。分支 `编译分支 defined(__CLION_IDE__)`。块配置 `STORE_BLOCK_N` 取 `kSwapAB ? BLOCK_N : kSwizzleCDMode / sizeof(cd_dtype_t)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_fp8_fp4_gemm_1d1d.cuh#L79)

<a id="rule-3b65960e484a5"></a> `::sm100_fp8_fp4_gemm_1d1d_impl`。分支 `编译分支 defined(__CLION_IDE__)`。尺寸 `UMMA_A_SIZE_PER_STAGE` 取 `math::constexpr_align(LOAD_BLOCK_M, LAYOUT_AD_M) * BLOCK_K * sizeof(a_dtype_t)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_fp8_fp4_gemm_1d1d.cuh#L93)

<a id="rule-2fe6a19a0ca87"></a> `::sm100_fp8_fp4_gemm_1d1d_impl`。分支 `编译分支 defined(__CLION_IDE__)`。流水级数 `kNumEpilogueStages` 取 `2`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_fp8_fp4_gemm_1d1d.cuh#L74)

<a id="rule-3d28ffb053894"></a> `::sm100_fp8_fp4_gemm_1d1d_impl`。分支 `编译分支 defined(__CLION_IDE__)`。流水级数 `kNumSFAStagesPerLoad` 取 `kGranKA == 32 ? 1 : 4`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_fp8_fp4_gemm_1d1d.cuh#L65)

<a id="rule-23e2e9d9005b4"></a> `::sm100_fp8_fp4_gemm_1d1d_impl`。分支 `编译分支 defined(__CLION_IDE__)`。流水级数 `kNumSFBStagesPerLoad` 取 `kGranKB == 32 ? 1 : 4`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_fp8_fp4_gemm_1d1d.cuh#L66)

<a id="rule-b15d237ee27fc"></a> `::sm100_fp8_fp4_gemm_1d1d_impl`。分支 `编译分支 defined(__CLION_IDE__)`。流水级数 `kNumTMAStoreStages` 取 `2`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_fp8_fp4_gemm_1d1d.cuh#L75)

<a id="rule-63208dbd57560"></a> `::sm100_fp8_fp4_gemm_1d1d_impl`。分支 `编译分支 defined(__CLION_IDE__)`。线程数 `kNumUMMAStoreThreads` 取 `kSwapAB ? kNumEpilogueThreads: STORE_BLOCK_M`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_fp8_fp4_gemm_1d1d.cuh#L80)

<a id="rule-8861a5dc632fb"></a> `::sm100_fp8_fp4_gemm_1d1d_impl`。分支 `编译分支 defined(__CLION_IDE__)，条件分支 (warp_idx == 0 and cute::elect_one_sync())，前项的 else 分支，条件分支 (warp_idx == 1 and is_leader_cta)`。块配置 `kMayHaveTailKBlock` 取 `is_k_grouped_contiguous(kGemmType) ? (kKAlignment % BLOCK_K != 0) : (SHAPE_K == 0 or SHAPE_K % BLOCK_K != 0)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_fp8_fp4_gemm_1d1d.cuh#L338)

<a id="rule-2163c2e39f7a5"></a> `::sm100_fp8_fp4_mega_moe_impl`。分支 `编译分支 defined(__CLION_IDE__)`。MMA 组织 `UMMA_K` 取 `32`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_fp8_fp4_mega_moe.cuh#L174)

<a id="rule-3942a835edf6a"></a> `::sm100_fp8_fp4_mega_moe_impl`。分支 `编译分支 defined(__CLION_IDE__)`。MMA 组织 `UMMA_M` 取 `LAYOUT_AD_M * 2`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_fp8_fp4_mega_moe.cuh#L171)

<a id="rule-7dfe1723c297a"></a> `::sm100_fp8_fp4_mega_moe_impl`。分支 `编译分支 defined(__CLION_IDE__)`。MMA 组织 `UMMA_N` 取 `BLOCK_M`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_fp8_fp4_mega_moe.cuh#L172)

<a id="rule-7f05bbfe667f6"></a> `::sm100_fp8_fp4_mega_moe_impl`。分支 `编译分支 defined(__CLION_IDE__)`。坐标布局 `LAYOUT_AD_M` 取 `128`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_fp8_fp4_mega_moe.cuh#L170)

<a id="rule-85c3484a6e54a"></a> `::sm100_fp8_fp4_mega_moe_impl`。分支 `编译分支 defined(__CLION_IDE__)`。坐标布局 `bf16_token_layout` 取 `layout::Data(kHidden * sizeof(nv_bfloat16))`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_fp8_fp4_mega_moe.cuh#L101)

<a id="rule-f43314991dbb5"></a> `::sm100_fp8_fp4_mega_moe_impl`。分支 `编译分支 defined(__CLION_IDE__)`。坐标布局 `fp8_intermediate_sf_layout` 取 `layout::Data(kIntermediateHidden / 32)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_fp8_fp4_mega_moe.cuh#L104)

<a id="rule-2a2f9226c1e2b"></a> `::sm100_fp8_fp4_mega_moe_impl`。分支 `编译分支 defined(__CLION_IDE__)`。坐标布局 `fp8_intermediate_token_layout` 取 `layout::Data(kIntermediateHidden)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_fp8_fp4_mega_moe.cuh#L102)

<a id="rule-242b4ff2f7a4c"></a> `::sm100_fp8_fp4_mega_moe_impl`。分支 `编译分支 defined(__CLION_IDE__)`。坐标布局 `fp8_sf_layout` 取 `layout::Data(kHidden / 32)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_fp8_fp4_mega_moe.cuh#L103)

<a id="rule-2b998d1c1d37f"></a> `::sm100_fp8_fp4_mega_moe_impl`。分支 `编译分支 defined(__CLION_IDE__)`。坐标布局 `fp8_token_layout` 取 `layout::Data(kHidden)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_fp8_fp4_mega_moe.cuh#L100)

<a id="rule-641af0d68558b"></a> `::sm100_fp8_fp4_mega_moe_impl`。分支 `编译分支 defined(__CLION_IDE__)`。坐标布局 `input_topk_idx_layout` 取 `layout::Data(kNumTopk * sizeof(int64_t), false)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_fp8_fp4_mega_moe.cuh#L105)

<a id="rule-0efe11d2e352f"></a> `::sm100_fp8_fp4_mega_moe_impl`。分支 `编译分支 defined(__CLION_IDE__)`。坐标布局 `input_topk_weights_layout` 取 `layout::Data(kNumTopk * sizeof(float), false)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_fp8_fp4_mega_moe.cuh#L106)

<a id="rule-ee102c0fb35c7"></a> `::sm100_fp8_fp4_mega_moe_impl`。分支 `编译分支 defined(__CLION_IDE__)`。坐标布局 `l1_topk_weights_layout` 取 `layout::Data(sizeof(float), false)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_fp8_fp4_mega_moe.cuh#L107)

<a id="rule-e115bfcc8a01d"></a> `::sm100_fp8_fp4_mega_moe_impl`。分支 `编译分支 defined(__CLION_IDE__)`。坐标布局 `pull_layout` 取 `layout::Data(kNumBytesPerPull)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_fp8_fp4_mega_moe.cuh#L223)

<a id="rule-e28ac0903cd06"></a> `::sm100_fp8_fp4_mega_moe_impl`。分支 `编译分支 defined(__CLION_IDE__)`。块配置 `L1_OUT_BLOCK_N` 取 `BLOCK_N / 2`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_fp8_fp4_mega_moe.cuh#L196)

<a id="rule-3774d71aebe61"></a> `::sm100_fp8_fp4_mega_moe_impl`。分支 `编译分支 defined(__CLION_IDE__)`。块配置 `LOAD_BLOCK_M` 取 `BLOCK_M / 2`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_fp8_fp4_mega_moe.cuh#L175)

<a id="rule-031ac2a855f3d"></a> `::sm100_fp8_fp4_mega_moe_impl`。分支 `编译分支 defined(__CLION_IDE__)`。块配置 `LOAD_BLOCK_N` 取 `BLOCK_N`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_fp8_fp4_mega_moe.cuh#L176)

<a id="rule-0024e59868ad8"></a> `::sm100_fp8_fp4_mega_moe_impl`。分支 `编译分支 defined(__CLION_IDE__)`。块配置 `UMMA_BLOCK_K` 取 `128`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_fp8_fp4_mega_moe.cuh#L173)

<a id="rule-709a4351de21f"></a> `::sm100_fp8_fp4_mega_moe_impl`。分支 `编译分支 defined(__CLION_IDE__)`。寄存器项 `kNumDispatchRegisters` 取 `kUseMoreEpilogueRegisters ? 48 : 96`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_fp8_fp4_mega_moe.cuh#L318)

<a id="rule-2569f25ec27dc"></a> `::sm100_fp8_fp4_mega_moe_impl`。分支 `编译分支 defined(__CLION_IDE__)`。寄存器项 `kNumEpilogueRegisters` 取 `kUseMoreEpilogueRegisters ? 208 : 160`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_fp8_fp4_mega_moe.cuh#L320)

<a id="rule-4bbd439bcaf4f"></a> `::sm100_fp8_fp4_mega_moe_impl`。分支 `编译分支 defined(__CLION_IDE__)`。寄存器项 `kNumNonEpilogueRegisters` 取 `kUseMoreEpilogueRegisters ? 40 : 88`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_fp8_fp4_mega_moe.cuh#L319)

<a id="rule-e166ee405b01d"></a> `::sm100_fp8_fp4_mega_moe_impl`。分支 `编译分支 defined(__CLION_IDE__)`。寄存器项 `kUseMoreEpilogueRegisters` 取 `kNumExpertsPerRank <= 64`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_fp8_fp4_mega_moe.cuh#L317)

<a id="rule-50686ef5f763b"></a> `::sm100_fp8_fp4_mega_moe_impl`。分支 `编译分支 defined(__CLION_IDE__)`。对齐要求 `kSharedMemoryAlignment` 取 `1024`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_fp8_fp4_mega_moe.cuh#L191)

<a id="rule-711a0efa02673"></a> `::sm100_fp8_fp4_mega_moe_impl`。分支 `编译分支 defined(__CLION_IDE__)`。屏障 `kAfterWorkspaceCleanBarrierTag` 取 `3`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_fp8_fp4_mega_moe.cuh#L313)

<a id="rule-8538fe962f938"></a> `::sm100_fp8_fp4_mega_moe_impl`。分支 `编译分支 defined(__CLION_IDE__)`。屏障 `kBeforeCombineReduceBarrierTag` 取 `2`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_fp8_fp4_mega_moe.cuh#L312)

<a id="rule-710bcd8e0335c"></a> `::sm100_fp8_fp4_mega_moe_impl`。分支 `编译分支 defined(__CLION_IDE__)`。屏障 `kBeforeDispatchPullBarrierTag` 取 `1`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_fp8_fp4_mega_moe.cuh#L311)

<a id="rule-de7ef72c08320"></a> `::sm100_fp8_fp4_mega_moe_impl`。分支 `编译分支 defined(__CLION_IDE__)`。屏障 `kDispatchBarrierIdx` 取 `0`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_fp8_fp4_mega_moe.cuh#L305)

<a id="rule-9e9c1f4e82f8c"></a> `::sm100_fp8_fp4_mega_moe_impl`。分支 `编译分支 defined(__CLION_IDE__)`。屏障 `kDispatchWithEpilogueBarrierIdx` 取 `1`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_fp8_fp4_mega_moe.cuh#L306)

<a id="rule-6a836b957c8b1"></a> `::sm100_fp8_fp4_mega_moe_impl`。分支 `编译分支 defined(__CLION_IDE__)`。屏障 `kEpilogueFullBarrierIdx` 取 `2`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_fp8_fp4_mega_moe.cuh#L307)

<a id="rule-a9df859ad8e7f"></a> `::sm100_fp8_fp4_mega_moe_impl`。分支 `编译分支 defined(__CLION_IDE__)`。屏障 `kEpilogueWGBarrierStartIdx` 取 `3`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_fp8_fp4_mega_moe.cuh#L308)

<a id="rule-167f4e096c373"></a> `::sm100_fp8_fp4_mega_moe_impl`。分支 `编译分支 defined(__CLION_IDE__)`。流水级数 `kNumEpilogueStages` 取 `2`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_fp8_fp4_mega_moe.cuh#L187)

<a id="rule-28d3b07d6ecca"></a> `::sm100_fp8_fp4_mega_moe_impl`。分支 `编译分支 defined(__CLION_IDE__)`。流水级数 `kNumTMAStoreStages` 取 `2`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_fp8_fp4_mega_moe.cuh#L188)

<a id="rule-cbcabf879bb67"></a> `::sm100_fp8_fp4_mega_moe_impl`。分支 `编译分支 defined(__CLION_IDE__)`。缓冲区 `AMAX_REDUCTION_WARP_BUFFER_SIZE` 取 `STORE_BLOCK_M / 2`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_fp8_fp4_mega_moe.cuh#L197)

<a id="rule-6378e2f55489d"></a> `::sm100_fp8_fp4_mega_moe_impl`。分支 `编译分支 defined(__CLION_IDE__)，条件分支 (warp_idx < kNumDispatchWarps)`。warp 数 `kNumGlobalWarps` 取 `kNumSMs * kNumDispatchWarps`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_fp8_fp4_mega_moe.cuh#L431)

<a id="rule-4003c4ba5ea2a"></a> `::sm100_fp8_fp4_mega_moe_impl`。分支 `编译分支 defined(__CLION_IDE__)，条件分支 (warp_idx < kNumDispatchWarps)`。块配置 `kNumL1BlockNs` 取 `L1_SHAPE_N / BLOCK_N`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_fp8_fp4_mega_moe.cuh#L528)

<a id="rule-5ff4a7619581a"></a> `::sm100_fp8_fp4_mega_moe_impl`。分支 `该源位置选中的条件分支`。warp 配置 `kNumRowsPerWarp` 取 `STORE_BLOCK_M / 8`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_fp8_fp4_mega_moe.cuh#L1142)

<a id="rule-2a61955e2d2d7"></a> `::sm100_fp8_fp4_mega_moe_impl`。分支 `该源位置选中的条件分支`。块配置 `WG_BLOCK_M` 取 `BLOCK_M / kNumEpilogueWarpgroups`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_fp8_fp4_mega_moe.cuh#L905)

<a id="rule-15d4a8654deb1"></a> `::sm100_fp8_fp4_mega_moe_impl`。分支 `该源位置选中的条件分支`。寄存器项 `kNumMaxRegistersForBuffer` 取 `128`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_fp8_fp4_mega_moe.cuh#L1263)

<a id="rule-40896ea2186af"></a> `::sm100_gemm_check_for_f8f6f4_mix8bit_requirement`。几何形状 `TileShape_K` 取 `size<2>(TileShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_common.inl#L591)

<a id="rule-a9cb143d37541"></a> `::sm100_gemm_check_for_f8f6f4_mix8bit_requirement`。几何形状 `TileShape_M` 取 `Is2sm ? size<0>(TileShape_MNK{}) / 2 : size<0>(TileShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_common.inl#L589)

<a id="rule-9c17e752150b8"></a> `::sm100_gemm_check_for_f8f6f4_mix8bit_requirement`。几何形状 `TileShape_N` 取 `size<1>(TileShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_common.inl#L590)

<a id="rule-c30f75bd211d1"></a> `::sm100_make_simt_f32_tiled_mma`。几何形状 `CtaShape_K` 取 `cute::size<2>(CtaShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_simt_builder.inl#L57)

<a id="rule-51b9031051602"></a> `::sm100_make_simt_f32_tiled_mma`。几何形状 `CtaShape_K` 取 `cute::size<2>(CtaShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_simt_builder.inl#L57)

<a id="rule-81bf128c95a1c"></a> `::sm100_make_simt_f32_tiled_mma`。几何形状 `CtaShape_K` 取 `cute::size<2>(CtaShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_simt_builder.inl#L57)

<a id="rule-29d8ac67c39c7"></a> `::sm100_make_simt_f32_tiled_mma`。几何形状 `CtaShape_M` 取 `cute::size<0>(CtaShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_simt_builder.inl#L55)

<a id="rule-5972ee273abf8"></a> `::sm100_make_simt_f32_tiled_mma`。几何形状 `CtaShape_M` 取 `cute::size<0>(CtaShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_simt_builder.inl#L55)

<a id="rule-28ffa11e8dfdb"></a> `::sm100_make_simt_f32_tiled_mma`。几何形状 `CtaShape_M` 取 `cute::size<0>(CtaShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_simt_builder.inl#L55)

<a id="rule-63ef89713fe40"></a> `::sm100_make_simt_f32_tiled_mma`。几何形状 `CtaShape_N` 取 `cute::size<1>(CtaShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_simt_builder.inl#L56)

<a id="rule-7db3bd0bd834a"></a> `::sm100_make_simt_f32_tiled_mma`。几何形状 `CtaShape_N` 取 `cute::size<1>(CtaShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_simt_builder.inl#L56)

<a id="rule-f09077bb578bc"></a> `::sm100_make_simt_f32_tiled_mma`。几何形状 `CtaShape_N` 取 `cute::size<1>(CtaShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_simt_builder.inl#L56)

<a id="rule-a6199668584aa"></a> `::sm100_make_simt_f32_tiled_mma`。几何形状 `WarpShape_K` 取 `cute::size<2>(WarpShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_simt_builder.inl#L61)

<a id="rule-078756b3f6ad6"></a> `::sm100_make_simt_f32_tiled_mma`。几何形状 `WarpShape_K` 取 `cute::size<2>(WarpShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_simt_builder.inl#L61)

<a id="rule-5a16e9c76c247"></a> `::sm100_make_simt_f32_tiled_mma`。几何形状 `WarpShape_K` 取 `cute::size<2>(WarpShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_simt_builder.inl#L61)

<a id="rule-216907326594b"></a> `::sm100_make_simt_f32_tiled_mma`。几何形状 `WarpShape_M` 取 `cute::size<0>(WarpShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_simt_builder.inl#L59)

<a id="rule-f0d510c4eb38d"></a> `::sm100_make_simt_f32_tiled_mma`。几何形状 `WarpShape_M` 取 `cute::size<0>(WarpShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_simt_builder.inl#L59)

<a id="rule-f7e15bae0bff6"></a> `::sm100_make_simt_f32_tiled_mma`。几何形状 `WarpShape_M` 取 `cute::size<0>(WarpShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_simt_builder.inl#L59)

<a id="rule-b3520c63e85a9"></a> `::sm100_make_simt_f32_tiled_mma`。几何形状 `WarpShape_N` 取 `cute::size<1>(WarpShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_simt_builder.inl#L60)

<a id="rule-04d4bc593be8f"></a> `::sm100_make_simt_f32_tiled_mma`。几何形状 `WarpShape_N` 取 `cute::size<1>(WarpShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_simt_builder.inl#L60)

<a id="rule-957817163cdf5"></a> `::sm100_make_simt_f32_tiled_mma`。几何形状 `WarpShape_N` 取 `cute::size<1>(WarpShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_simt_builder.inl#L60)

<a id="rule-42264a7cdfadb"></a> `::sm100_make_simt_f32_tiled_mma`。步幅 `WarpStride_M` 取 `(WarpShape_M != 1) * NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_simt_builder.inl#L77)

<a id="rule-f8f73b30aa85e"></a> `::sm100_make_simt_f32_tiled_mma`。步幅 `WarpStride_M` 取 `(WarpShape_M != 1) * NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_simt_builder.inl#L77)

<a id="rule-bcd92a3580c62"></a> `::sm100_make_simt_f32_tiled_mma`。步幅 `WarpStride_M` 取 `(WarpShape_M != 1) * NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_simt_builder.inl#L77)

<a id="rule-048fd35604dc4"></a> `::sm100_make_simt_f32_tiled_mma`。步幅 `WarpStride_N` 取 `WarpShape_M * NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_simt_builder.inl#L78)

<a id="rule-b48586becd599"></a> `::sm100_make_simt_f32_tiled_mma`。步幅 `WarpStride_N` 取 `WarpShape_M * NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_simt_builder.inl#L78)

<a id="rule-ef54a1ae89f61"></a> `::sm100_make_simt_f32_tiled_mma`。步幅 `WarpStride_N` 取 `WarpShape_M * NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_simt_builder.inl#L78)

<a id="rule-85a62f8ea5097"></a> `::sm100_make_simt_gmem_tiled_copy_SFA`。缩放项 `ScaleGranularityK` 取 `size<1,0>(LayoutSFA{})`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L124)

<a id="rule-22ccc02ca510d"></a> `::sm100_make_simt_gmem_tiled_copy_SFA`。缩放项 `ScaleGranularityK` 取 `size<1,0>(LayoutSFA{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L122)

<a id="rule-ea254eff9fd75"></a> `::sm100_make_simt_gmem_tiled_copy_SFA`。缩放项 `ScaleGranularityK` 取 `size<1,0>(LayoutSFA{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L124)

<a id="rule-e06ef90ed6b7a"></a> `::sm100_make_simt_gmem_tiled_copy_SFA`。缩放项 `ScaleGranularityK` 取 `size<1,0>(LayoutSFA{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L122)

<a id="rule-b082f87d88714"></a> `::sm100_make_simt_gmem_tiled_copy_SFA`。缩放项 `ScaleGranularityK` 取 `size<1,0>(LayoutSFA{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L122)

<a id="rule-e35fb161f6a95"></a> `::sm100_make_simt_gmem_tiled_copy_SFA`。缩放项 `ScaleGranularityM` 取 `size<0,0>(LayoutSFA{})`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L122)

<a id="rule-2021b54f054cc"></a> `::sm100_make_simt_gmem_tiled_copy_SFA`。缩放项 `ScaleGranularityM` 取 `size<0,0>(LayoutSFA{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L120)

<a id="rule-dc37aefefbc5e"></a> `::sm100_make_simt_gmem_tiled_copy_SFA`。缩放项 `ScaleGranularityM` 取 `size<0,0>(LayoutSFA{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L122)

<a id="rule-0f354ebb04ba9"></a> `::sm100_make_simt_gmem_tiled_copy_SFA`。缩放项 `ScaleGranularityM` 取 `size<0,0>(LayoutSFA{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L120)

<a id="rule-ac08225e2c0a4"></a> `::sm100_make_simt_gmem_tiled_copy_SFA`。缩放项 `ScaleGranularityM` 取 `size<0,0>(LayoutSFA{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L120)

<a id="rule-8b48462d6152c"></a> `::sm100_make_simt_gmem_tiled_copy_SFA`。缩放项 `ScaleKsPerTile` 取 `size<2>(CtaShape_MNK{}) / ScaleGranularityK`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L125)

<a id="rule-2039118aa16d9"></a> `::sm100_make_simt_gmem_tiled_copy_SFA`。缩放项 `ScaleKsPerTile` 取 `size<2>(CtaShape_MNK{}) / ScaleGranularityK`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L123)

<a id="rule-6314510aba7e9"></a> `::sm100_make_simt_gmem_tiled_copy_SFA`。缩放项 `ScaleKsPerTile` 取 `size<2>(CtaShape_MNK{}) / ScaleGranularityK`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L125)

<a id="rule-7ce10f240973c"></a> `::sm100_make_simt_gmem_tiled_copy_SFA`。缩放项 `ScaleKsPerTile` 取 `size<2>(CtaShape_MNK{}) / ScaleGranularityK`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L123)

<a id="rule-b5e4e4cb348be"></a> `::sm100_make_simt_gmem_tiled_copy_SFA`。缩放项 `ScaleKsPerTile` 取 `size<2>(CtaShape_MNK{}) / ScaleGranularityK`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L123)

<a id="rule-aa0db58ffce35"></a> `::sm100_make_simt_gmem_tiled_copy_SFA`。缩放项 `ScaleMsPerTile` 取 `size<0>(CtaShape_MNK{}) / ScaleGranularityM`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L123)

<a id="rule-e119e7f3ac0f1"></a> `::sm100_make_simt_gmem_tiled_copy_SFA`。缩放项 `ScaleMsPerTile` 取 `size<0>(CtaShape_MNK{}) / ScaleGranularityM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L121)

<a id="rule-3e9c39ba4f3b0"></a> `::sm100_make_simt_gmem_tiled_copy_SFA`。缩放项 `ScaleMsPerTile` 取 `size<0>(CtaShape_MNK{}) / ScaleGranularityM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L123)

<a id="rule-c467a519f75db"></a> `::sm100_make_simt_gmem_tiled_copy_SFA`。缩放项 `ScaleMsPerTile` 取 `size<0>(CtaShape_MNK{}) / ScaleGranularityM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L121)

<a id="rule-56e56733d7832"></a> `::sm100_make_simt_gmem_tiled_copy_SFA`。缩放项 `ScaleMsPerTile` 取 `size<0>(CtaShape_MNK{}) / ScaleGranularityM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L121)

<a id="rule-24a25e6a513b2"></a> `::sm100_make_simt_gmem_tiled_copy_SFA`。分支 `条件分支 (size<0,1>(LayoutSFA{}.stride()) == 1)`。缩放项 `LeadingScalesPerTileSFA` 取 `ScaleMsPerTile`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L128)

[返回SM100 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-d9935fe34)
