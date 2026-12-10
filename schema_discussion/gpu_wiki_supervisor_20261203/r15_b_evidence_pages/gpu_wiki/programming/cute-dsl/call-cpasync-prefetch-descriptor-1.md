# cpasync.prefetch_descriptor · 调用时的参数与作用域（1）

预取 TMA 描述符以减小使用时的等待。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-d90cf59f99bb20"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.dkdv_bwd`：`tma_atom_K`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 849 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L849)

<a id="args-5f6a06d93e8959"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.dkdv_bwd`：`tma_atom_Q`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 850 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L850)

<a id="args-623949cfe61172"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.dkdv_bwd`：`tma_atom_QT`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 851 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L851)

<a id="args-ec3319aef266d1"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.dkdv_bwd`：`tma_atom_V`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 852 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L852)

<a id="args-c4ef7309876519"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.dkdv_bwd`：`tma_atom_dO`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 853 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L853)

<a id="args-585c4464ccd9de"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.dkdv_bwd`：`tma_atom_dOT`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 854 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L854)

<a id="args-e21ac9b0a58c5c"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.split_kv_kernel`：`tma_atom_c_latent`。 [mla_decode_fp16.py 第 938 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L938)

<a id="args-70dfb8b1083f0d"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.split_kv_kernel`：`tma_atom_c_latent_transpose`。 [mla_decode_fp16.py 第 940 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L940)

<a id="args-2c1c37d63961e1"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.split_kv_kernel`：`tma_atom_c_rope`。 [mla_decode_fp16.py 第 939 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L939)

<a id="args-ce27059fba339d"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.split_kv_kernel`：`tma_atom_q_latent`。 [mla_decode_fp16.py 第 936 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L936)

<a id="args-6340eb1f827759"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.split_kv_kernel`：`tma_atom_q_rope`。 [mla_decode_fp16.py 第 937 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L937)

<a id="args-da6fd61a9f53cd"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.split_kv_kernel`：`tma_atom_c_latent`。 [mla_decode_fp8.py 第 1049 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L1049)

<a id="args-3558db267e6172"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.split_kv_kernel`：`tma_atom_c_latent_transpose`。 [mla_decode_fp8.py 第 1051 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L1051)

<a id="args-1e369ca5a77ad8"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.split_kv_kernel`：`tma_atom_c_rope`。 [mla_decode_fp8.py 第 1050 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L1050)

<a id="args-3e524c12299e3a"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.split_kv_kernel`：`tma_atom_q_latent`。 [mla_decode_fp8.py 第 1047 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L1047)

<a id="args-a9671652a08c0e"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.split_kv_kernel`：`tma_atom_q_rope`。 [mla_decode_fp8.py 第 1048 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L1048)

<a id="args-f79e7f7c9715a7"></a> `BlackwellMultiLatentAttentionForward.split_kv_kernel`：`tma_atom_c_latent`。 [mla_decode.py 第 364 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode.py#L364)

<a id="args-ac524959a699b0"></a> `BlackwellMultiLatentAttentionForward.split_kv_kernel`：`tma_atom_c_latent_transpose`。 [mla_decode.py 第 366 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode.py#L366)

<a id="args-f6b9eb56b5d841"></a> `BlackwellMultiLatentAttentionForward.split_kv_kernel`：`tma_atom_c_rope`。 [mla_decode.py 第 365 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode.py#L365)

<a id="args-30dcbfbd19c011"></a> `BlackwellMultiLatentAttentionForward.split_kv_kernel`：`tma_atom_q_latent`。 [mla_decode.py 第 362 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode.py#L362)

<a id="args-92e145e0485407"></a> `BlackwellMultiLatentAttentionForward.split_kv_kernel`：`tma_atom_q_rope`。 [mla_decode.py 第 363 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode.py#L363)

<a id="args-4530a51d8d1f0d"></a> `BlackwellMultiLatentAttentionForwardFP8.split_kv_kernel`：`tma_atom_c_latent`。 [mla_decode_fp8.py 第 368 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode_fp8.py#L368)

<a id="args-2bf655ae782d54"></a> `BlackwellMultiLatentAttentionForwardFP8.split_kv_kernel`：`tma_atom_c_latent_transpose`。 [mla_decode_fp8.py 第 370 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode_fp8.py#L370)

<a id="args-c3936706989f19"></a> `BlackwellMultiLatentAttentionForwardFP8.split_kv_kernel`：`tma_atom_c_rope`。 [mla_decode_fp8.py 第 369 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode_fp8.py#L369)

<a id="args-3e07f12d7db2e4"></a> `BlackwellMultiLatentAttentionForwardFP8.split_kv_kernel`：`tma_atom_q_latent`。 [mla_decode_fp8.py 第 366 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode_fp8.py#L366)

<a id="args-a911bd072fefbd"></a> `BlackwellMultiLatentAttentionForwardFP8.split_kv_kernel`：`tma_atom_q_rope`。 [mla_decode_fp8.py 第 367 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode_fp8.py#L367)

<a id="args-26202374fca332"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`tma_atom_b`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 1179 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1179)

<a id="args-d17198d75ef9f8"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`tma_atom_c`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 1181 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1181)

<a id="args-143fd6a9145a56"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`tma_atom_sfb`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 1180 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1180)

<a id="args-8c9e2c31526902"></a> `CPDeltaRuleFixupSm90.kernel`：`tma_atom_m`。 [delta_rule_cp_sm90.py 第 2145 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2145)

<a id="args-dc5d4056a3bd3c"></a> `CPDeltaRuleFixupSm90.kernel`：`tma_atom_n`。 [delta_rule_cp_sm90.py 第 2147 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2147)

<a id="args-ff5d9f56b89582"></a> `CPDeltaRuleMNPrecomputeSm90.kernel`：`tma_atom_k`。 [delta_rule_cp_sm90.py 第 1394 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1394)

<a id="args-d75cac6ba17f93"></a> `CPDeltaRuleMNPrecomputeSm90.kernel`：`tma_atom_t`。 [delta_rule_cp_sm90.py 第 1398 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1398)

<a id="args-e247049b4d30af"></a> `CPDeltaRuleMNPrecomputeSm90.kernel`：`tma_atom_v`。 [delta_rule_cp_sm90.py 第 1396 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1396)

<a id="args-c0b4a0bc83b96e"></a> `CPDeltaRulePrefillSm90.kernel`：`tma_atom_k`。 [delta_rule_cp_sm90.py 第 3293 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3293)

<a id="args-3afdee30cd9f42"></a> `CPDeltaRulePrefillSm90.kernel`：`tma_atom_o`。 [delta_rule_cp_sm90.py 第 3295 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3295)

<a id="args-b585c85701e46e"></a> `CPDeltaRulePrefillSm90.kernel`：`tma_atom_q`。 [delta_rule_cp_sm90.py 第 3292 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3292)

<a id="args-287b2b0bc31856"></a> `CPDeltaRulePrefillSm90.kernel`：`tma_atom_t`。 [delta_rule_cp_sm90.py 第 3297 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3297)

<a id="args-26c21718946de1"></a> `CPDeltaRulePrefillSm90.kernel`：`tma_atom_v`。 [delta_rule_cp_sm90.py 第 3294 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3294)

<a id="args-fd9b84324a1fbc"></a> `CPDeltaRuleTPrecomputeSm90.kernel`：`tma_atom_k`。 [delta_rule_cp_sm90.py 第 369 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L369)

<a id="args-5d9c1188449858"></a> `ChunkGlaFwdO.kernel`：`tma_atom_a`。 [fwd_o_sm100.py 第 869 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L869)

<a id="args-0e23a45238504c"></a> `ChunkGlaFwdO.kernel`：`tma_atom_g`。 [fwd_o_sm100.py 第 866 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L866)

<a id="args-7ba7cf457025ae"></a> `ChunkGlaFwdO.kernel`：`tma_atom_h`。 [fwd_o_sm100.py 第 867 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L867)

<a id="args-fe8bc072f32cf3"></a> `ChunkGlaFwdO.kernel`：`tma_atom_o`。 [fwd_o_sm100.py 第 974 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L974)

<a id="args-89310f684eed90"></a> `ChunkGlaFwdO.kernel`：`tma_atom_q`。 [fwd_o_sm100.py 第 865 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L865)

<a id="args-60320b1f56bc69"></a> `ChunkGlaFwdO.kernel`：`tma_atom_v`。 [fwd_o_sm100.py 第 868 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L868)

<a id="args-952713e4f4560b"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`tma_atom_A`。 [chunk_wy_dqkg_sm100.py 第 1194 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1194)

<a id="args-cca7e5280329c2"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`tma_atom_dg`。 [chunk_wy_dqkg_sm100.py 第 1204 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1204)

<a id="args-8be44df257d613"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`tma_atom_dh`。 [chunk_wy_dqkg_sm100.py 第 1197 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1197)

<a id="args-e0a085b7e70346"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`tma_atom_do`。 [chunk_wy_dqkg_sm100.py 第 1198 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1198)

<a id="args-a0a946717e55b7"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`tma_atom_dv`。 [chunk_wy_dqkg_sm100.py 第 1195 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1195)

<a id="args-242092398251b9"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`tma_atom_g`。 [chunk_wy_dqkg_sm100.py 第 1199 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1199)

<a id="args-f8acacdf48662c"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`tma_atom_h`。 [chunk_wy_dqkg_sm100.py 第 1196 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1196)

<a id="args-7bfad797eccd1f"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`tma_atom_k`。 [chunk_wy_dqkg_sm100.py 第 1202 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1202)

<a id="args-d0ab1b8082756b"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`tma_atom_q`。 [chunk_wy_dqkg_sm100.py 第 1203 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1203)

<a id="args-2df6b52ddb2017"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`tma_atom_v`。 [chunk_wy_dqkg_sm100.py 第 1200 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1200)

<a id="args-2f33d4270350ad"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`tma_atom_vnew`。 [chunk_wy_dqkg_sm100.py 第 1201 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1201)

<a id="args-3c3c5050b9d6b1"></a> `DenseGemmKernel.kernel`：`tma_atom_a`。 [dense_gemm.py 第 483 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L483)

<a id="args-1847120d2f8902"></a> `DenseGemmKernel.kernel`：`tma_atom_b`。 [dense_gemm.py 第 484 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L484)

<a id="args-8ed2ec6d787b4f"></a> `DenseGemmKernel.kernel`：`tma_atom_c`。 [dense_gemm.py 第 486 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L486)

<a id="args-0ba4a52a7ffa8b"></a> `DenseGemmKernel.kernel`：`tma_atom_sfa`。 [dense_blockscaled_gemm_sm120_b12x.py 第 859 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L859)

<a id="args-ca17359d827355"></a> `DenseGemmKernel.kernel`：`tma_atom_sfb`。 [dense_blockscaled_gemm_sm120_b12x.py 第 861 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L861)

<a id="args-b16be8b033dd97"></a> `FFPAAttnBwdDKDVSm90SplitD.kernel`：`atom`。 [_dkdv_d512_sm90.py 第 531 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L531)

<a id="args-d6b1ca86d59347"></a> `FFPAAttnBwdDKDVSm90SplitDD384.kernel`：`atom`。 [_dkdv_d384_sm90.py 第 724 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L724)

<a id="args-b5b34a42a3ea98"></a> `FFPAAttnBwdDQSm90SplitD.kernel`：`atom`。 [_dq_d512_sm90.py 第 544 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L544)

[返回cpasync.prefetch_descriptor 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
