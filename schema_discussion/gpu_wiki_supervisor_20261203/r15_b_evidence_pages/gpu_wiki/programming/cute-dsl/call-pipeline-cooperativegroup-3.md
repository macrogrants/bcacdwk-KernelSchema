# pipeline.CooperativeGroup · 调用时的参数与作用域（3）

指定 pipeline 的线程或线程块参与组，成员数要和 arrival 口径配对。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-eb8f23e3ae2552"></a> `NVFP4QuantizeTMAKernel.kernel`：`pipeline.Agent.Thread`，`1`。 [nvfp4_quantize.py 第 1115 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L1115)

<a id="args-5956e6385b4ba0"></a> `NVFP4QuantizeTMAKernel.kernel`：`pipeline.Agent.Thread`，`self.num_consumer_warps`。 [nvfp4_quantize.py 第 1116 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L1116)

<a id="args-6c07694d579b35"></a> `PersistentDenseGemmKernel.epilogue_tma_store`：`pipeline.Agent.Thread`，`32 * len(self.epilog_warp_id)`。 [dense_gemm_persistent_prefetch.py 第 1145 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L1145)

<a id="args-fec50383029d00"></a> `PersistentDenseGemmKernel.kernel`：`pipeline.Agent.Thread`。 [dense_gemm_persistent.py 第 605 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L605)

<a id="args-815e0f6266d74e"></a> `PersistentDenseGemmKernel.kernel`：`pipeline.Agent.Thread`，`32 * len(self.epilog_warp_id)`，`32 * len(self.epilog_warp_id)`。 [gemm_allreduce_two_shot.py 第 1191 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L1191)

<a id="args-702604d0e89f20"></a> `PersistentDenseGemmKernel.kernel`：`pipeline.Agent.Thread`，`32 * len(self.epilogue_warp_id)`。 [dense_gemm_persistent.py 第 985 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L985)

<a id="args-765af0b123171f"></a> `PersistentDenseGemmKernel.kernel`：`pipeline.Agent.Thread`，`num_acc_consumer_threads`。 [dense_gemm_persistent.py 第 625 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L625)

<a id="args-fb6dabf2e2b816"></a> `PersistentDenseGemmKernel.kernel`：`pipeline.Agent.Thread`，`num_tma_producer`。 [dense_gemm_persistent.py 第 607 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L607)

<a id="args-7c7accc245b12d"></a> `RMSNormBackward.kernel`：`pipeline.Agent.Thread`，`1`。 [rmsnorm.py 第 836 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L836)

<a id="args-ab48c0eeb9fa4e"></a> `RMSNormBackward.kernel`：`pipeline.Agent.Thread`，`num_threads_total`。 [rmsnorm.py 第 837 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L837)

<a id="args-a1822e3875a89d"></a> `SSDKernel._warp_epilog`：`pipeline.Agent.Thread`，`32 * len(self.epilog_warp_id)`。 [ssd_kernel.py 第 1854 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L1854)

<a id="args-545ae555fccbc7"></a> `SSDKernel._warp_pre_inter`：`pipeline.Agent.Thread`，`32 * len(self.pre_inter_warp_id)`。 [ssd_kernel.py 第 1370 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L1370)

<a id="args-73895f41db61b1"></a> `SSDKernel.make_and_init_b_pipeline`：`pipeline.Agent.Thread`，`32 * len(self.pre_inter_warp_id)`。 [ssd_kernel.py 第 3445 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3445)

<a id="args-f9f7e5c013e7a7"></a> `SSDKernel.make_and_init_b_pipeline`：`pipeline.Agent.Thread`，`len([self.mma_intra_warp_id])`。 [ssd_kernel.py 第 3442 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3442)

<a id="args-5f681b88b2c9f3"></a> `SSDKernel.make_and_init_b_pipeline`：`pipeline.Agent.Thread`，`len([self.tma_b_c_warp_id])`。 [ssd_kernel.py 第 3439 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3439)

<a id="args-874601341acb8e"></a> `SSDKernel.make_and_init_c_pipeline`：`pipeline.Agent.Thread`，`len([self.mma_intra_warp_id, self.mma_inter_warp_id])`。 [ssd_kernel.py 第 3461 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3461)

<a id="args-a73fdc20d4c614"></a> `SSDKernel.make_and_init_c_pipeline`：`pipeline.Agent.Thread`，`len([self.tma_b_c_warp_id])`。 [ssd_kernel.py 第 3458 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3458)

<a id="args-f6a6257643ca6b"></a> `SSDKernel.make_and_init_d_pipeline`：`pipeline.Agent.Thread`，`len([self.tma_deltas_x_d_states_warp_id])`。 [ssd_kernel.py 第 3514 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3514)

<a id="args-41172336771c6a"></a> `SSDKernel.make_and_init_d_pipeline`：`pipeline.Agent.Thread`，`len(self.epilog_warp_id)`。 [ssd_kernel.py 第 3517 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3517)

<a id="args-81a79257295088"></a> `SSDKernel.make_and_init_deltas_pipeline`：`pipeline.Agent.Thread`，`len([*self.pre_inter_warp_id, *self.pre_intra_warp_id, *self.epilog_warp_id])`。 [ssd_kernel.py 第 3476 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3476)

<a id="args-ed6d9a89b67285"></a> `SSDKernel.make_and_init_deltas_pipeline`：`pipeline.Agent.Thread`，`len([self.tma_deltas_x_d_states_warp_id])`。 [ssd_kernel.py 第 3473 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3473)

<a id="args-f56c8d06e770dd"></a> `SSDKernel.make_and_init_initial_states_pipeline`：`pipeline.Agent.Thread`，`len([self.tma_deltas_x_d_states_warp_id])`。 [ssd_kernel.py 第 3493 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3493)

<a id="args-4a0c8a9d426c8b"></a> `SSDKernel.make_and_init_initial_states_pipeline`：`pipeline.Agent.Thread`，`len(self.pre_inter_warp_id)`。 [ssd_kernel.py 第 3496 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3496)

<a id="args-1350cb363407b1"></a> `SSDKernel.make_and_init_inter1_acc_pipeline`：`pipeline.Agent.Thread`，`32 * len(self.pre_inter_warp_id)`。 [ssd_kernel.py 第 3590 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3590)

<a id="args-a226b7b9aef20f"></a> `SSDKernel.make_and_init_inter1_acc_pipeline`：`pipeline.Agent.Thread`，`len([self.mma_inter_warp_id])`。 [ssd_kernel.py 第 3587 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3587)

<a id="args-7c9986f8c7e03d"></a> `SSDKernel.make_and_init_inter1_b_pipeline`：`pipeline.Agent.Thread`，`32 * len(self.pre_inter_warp_id)`。 [ssd_kernel.py 第 3573 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3573)

<a id="args-9d6a8cad0c97a9"></a> `SSDKernel.make_and_init_inter1_b_pipeline`：`pipeline.Agent.Thread`，`len([self.mma_inter_warp_id])`。 [ssd_kernel.py 第 3576 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3576)

<a id="args-d972e9b07d782f"></a> `SSDKernel.make_and_init_inter2_acc_pipeline`：`pipeline.Agent.Thread`，`32 * len(self.epilog_warp_id)`。 [ssd_kernel.py 第 3618 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3618)

<a id="args-60dfa881349b5f"></a> `SSDKernel.make_and_init_inter2_acc_pipeline`：`pipeline.Agent.Thread`，`len([self.mma_inter_warp_id])`。 [ssd_kernel.py 第 3615 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3615)

<a id="args-1e9cdf78598933"></a> `SSDKernel.make_and_init_inter2_p_pipeline`：`pipeline.Agent.Thread`，`32 * len(self.pre_inter_warp_id)`。 [ssd_kernel.py 第 3601 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3601)

<a id="args-c2bf4ec6d1685a"></a> `SSDKernel.make_and_init_inter2_p_pipeline`：`pipeline.Agent.Thread`，`len([self.mma_inter_warp_id])`。 [ssd_kernel.py 第 3604 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3604)

<a id="args-03ad3a282de23e"></a> `SSDKernel.make_and_init_intra1_acc_pipeline`：`pipeline.Agent.Thread`，`32 * len(self.pre_intra_warp_id)`。 [ssd_kernel.py 第 3534 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3534)

<a id="args-35f57448b5889d"></a> `SSDKernel.make_and_init_intra1_acc_pipeline`：`pipeline.Agent.Thread`，`len([self.mma_intra_warp_id])`。 [ssd_kernel.py 第 3531 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3531)

<a id="args-471a80c79d97a5"></a> `SSDKernel.make_and_init_intra2_acc_pipeline`：`pipeline.Agent.Thread`，`32 * len(self.epilog_warp_id)`。 [ssd_kernel.py 第 3562 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3562)

<a id="args-3a7084f8e955a6"></a> `SSDKernel.make_and_init_intra2_acc_pipeline`：`pipeline.Agent.Thread`，`len([self.mma_intra_warp_id])`。 [ssd_kernel.py 第 3559 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3559)

<a id="args-e7db46c85dbdbf"></a> `SSDKernel.make_and_init_intra2_q_pipeline`：`pipeline.Agent.Thread`，`32 * len(self.pre_intra_warp_id)`。 [ssd_kernel.py 第 3545 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3545)

<a id="args-98aa908cd9033a"></a> `SSDKernel.make_and_init_intra2_q_pipeline`：`pipeline.Agent.Thread`，`len([self.mma_intra_warp_id])`。 [ssd_kernel.py 第 3548 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3548)

<a id="args-0d626b30983145"></a> `SSDKernel.make_and_init_x_pipeline`：`pipeline.Agent.Thread`，`32 * len(self.epilog_warp_id)`。 [ssd_kernel.py 第 3426 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3426)

<a id="args-42cfb4ed2dc5aa"></a> `SSDKernel.make_and_init_x_pipeline`：`pipeline.Agent.Thread`，`len([self.mma_intra_warp_id, self.mma_inter_warp_id])`。 [ssd_kernel.py 第 3410 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3410)

<a id="args-c007cc23ea59a6"></a> `SSDKernel.make_and_init_x_pipeline`：`pipeline.Agent.Thread`，`len([self.tma_deltas_x_d_states_warp_id])`。 [ssd_kernel.py 第 3406 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3406)

<a id="args-50b137cd2e146c"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：`pipeline.Agent.Thread`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 1087 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1087)

<a id="args-c0c30576977b75"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：`pipeline.Agent.Thread`，`num_acc_consumer_threads`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 1108 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1108)

<a id="args-4336a15f024b35"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：`pipeline.Agent.Thread`，`num_tma_producer`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 1089 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1089)

<a id="args-d369939b394572"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：`pipeline.Agent.Thread`，`self.threads_per_warp * 1`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 1120 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1120)

<a id="args-f944d90e80e9da"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：`pipeline.Agent.Thread`，`self.threads_per_warp * len(self.epilog_warp_id)`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 1140 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1140)

<a id="args-58c74477c54e86"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：`pipeline.Agent.Thread`，`self.threads_wo_sched`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 1124 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1124)

<a id="args-e75a18f1971201"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`pipeline.Agent.Thread`。 [dense_blockscaled_gemm_sm100.py 第 672 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L672)

<a id="args-f7fdd1ab52ce31"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`pipeline.Agent.Thread`，`32 * len(self.epilog_warp_id)`。 [dense_blockscaled_gemm_sm100.py 第 1369 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L1369)

<a id="args-df85722bb31afc"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`pipeline.Agent.Thread`，`num_acc_consumer_threads`。 [dense_blockscaled_gemm_sm100.py 第 691 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L691)

<a id="args-7e92f7c9d62a4f"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`pipeline.Agent.Thread`，`num_tma_producer`。 [dense_blockscaled_gemm_sm100.py 第 674 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L674)

<a id="args-9d87b609a1538f"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`pipeline.Agent.Thread`，`self.threads_per_warp * len(self.epilog_warp_id)`。 [grouped_gemm_masked_blackwell.py 第 1839 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L1839)

<a id="args-3a580a97dc9af6"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`：`pipeline.Agent.Thread`。 [dense_blockscaled_gemm_sm103.py 第 654 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L654)

<a id="args-31ae39ab830be3"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`：`pipeline.Agent.Thread`，`32 * len(self.epilogue_warp_id)`。 [dense_blockscaled_gemm_sm103.py 第 1568 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1568)

<a id="args-3dee55c8cacbfd"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`：`pipeline.Agent.Thread`，`num_acc_consumer_threads`。 [dense_blockscaled_gemm_sm103.py 第 690 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L690)

<a id="args-924c68140b3631"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`：`pipeline.Agent.Thread`，`num_sf_tma_producer`。 [dense_blockscaled_gemm_sm103.py 第 672 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L672)

<a id="args-17e82ab1d7d50e"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`：`pipeline.Agent.Thread`，`num_tma_producer`。 [dense_blockscaled_gemm_sm103.py 第 656 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L656)

<a id="args-5365bde1861095"></a> `_FullyFusedDeltaRuleSm120.kernel`：`pipeline.Agent.Thread`，`1`。 [delta_rule_sm120.py 第 1784 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1784)

<a id="args-3e5902f3671167"></a> `_FullyFusedDeltaRuleSm120.kernel`：`pipeline.Agent.Thread`，`32`。 [delta_rule_sm120.py 第 1786 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1786)

<a id="args-327e60f22d7bb3"></a> `_FullyFusedDeltaRuleSm120.kernel`：`pipeline.Agent.Thread`，`8`。 [delta_rule_sm120.py 第 1785 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1785)

<a id="args-2cd4695dc07f17"></a> `_FullyFusedDeltaRuleSm120.kernel`：`pipeline.Agent.Thread`，`NUM_MMA_WARP_GROUPS * THREADS_PER_WARP_GROUP`。 [delta_rule_sm120.py 第 1787 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1787)

<a id="args-ff3b003d267485"></a> `_FullyFusedDeltaRuleSm90.kernel`：`pipeline.Agent.Thread`，`(NUM_AUX_MMA_WARP_GROUPS + NUM_STATE_MMA_WARP_GROUPS) * THREADS_PER_WARP_GROUP`。 [delta_rule_sm90.py 第 2084 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L2084)

<a id="args-23efacab2fb754"></a> `_FullyFusedDeltaRuleSm90.kernel`：`pipeline.Agent.Thread`，`(NUM_STATE_MMA_WARP_GROUPS + NUM_AUX_MMA_WARP_GROUPS) * WARPS_PER_WARP_GROUP`。 [delta_rule_sm90.py 第 2074 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L2074)

<a id="args-787ec87cc83d6e"></a> `_FullyFusedDeltaRuleSm90.kernel`：`pipeline.Agent.Thread`，`1`。 [delta_rule_sm90.py 第 2072 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L2072)

<a id="args-adb4a087082892"></a> `_FullyFusedDeltaRuleSm90.kernel`：`pipeline.Agent.Thread`，`32`。 [delta_rule_sm90.py 第 2083 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L2083)

<a id="args-6ed14d3801f011"></a> `_FullyFusedDeltaRuleSm90.kernel`：`pipeline.Agent.Thread`，`NUM_AUX_MMA_WARP_GROUPS * THREADS_PER_WARP_GROUP`。 [delta_rule_sm90.py 第 2089 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L2089)

[返回pipeline.CooperativeGroup 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
