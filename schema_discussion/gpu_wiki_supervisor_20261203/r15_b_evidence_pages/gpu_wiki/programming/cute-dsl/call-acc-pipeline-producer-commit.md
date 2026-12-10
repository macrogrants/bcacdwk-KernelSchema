# acc_pipeline.producer_commit · 调用时的参数与作用域

把本 stage 的生产完成交给消费者。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-9a32652c25ed36"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`acc_producer_state`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 2371 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2371)

<a id="args-10cec819e70f72"></a> `DenseGemmKernel.kernel`：`acc_producer_state`。 [dense_gemm.py 第 801 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L801)

<a id="args-0e1eea398b122d"></a> `GemmSm100.mma`：`acc_producer_state`。 [gemm_sm100.py 第 1942 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1942)

<a id="args-2cf92c809efefa"></a> `PersistentDenseGemmKernel.kernel`：`acc_producer_state`。 [dense_gemm_persistent.py 第 935 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L935)

<a id="args-53c96da24782c2"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：`acc_producer_state`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 1842 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1842)

<a id="args-060aa8b30cc4bc"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`acc_producer_state`。 [dense_blockscaled_gemm_sm100.py 第 1289 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L1289)

<a id="args-cf75460b8cfef2"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`：`acc_producer_state`。 [dense_blockscaled_gemm_sm103.py 第 1515 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1515)

<a id="args-a881ab1a58995b"></a> `dKGemmKernel.kernel`：`acc_producer_state`。 [flash_bwd_mla_dk_sm100.py 第 845 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L845)

<a id="args-5a753bd080f57f"></a> `kernel`：`acc_producer_state`。 [dense_gemm_6.py 第 506 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_6.py#L506)

[返回acc_pipeline.producer_commit 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
