# acc_pipeline.consumer_wait · 调用时的参数与作用域

等当前 stage 的满屏障达到所需 phase。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-7df15ab63fb9e3"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`acc_consumer_state`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 2569 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2569)

<a id="args-f231e76cdd7da1"></a> `DenseGemmKernel.kernel`：`acc_consumer_state`。 [dense_gemm.py 第 811 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L811)

<a id="args-94b9b729e4c066"></a> `GemmSm100.kernel`：`acc_consumer_state`。 [gemm_sm100.py 第 1614 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1614)

<a id="args-74e2c4557202e5"></a> `PersistentDenseGemmKernel.epilogue`：`acc_consumer_state`。 [dense_gemm_persistent_prefetch.py 第 1311 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L1311)

<a id="args-7514cf20ff65f5"></a> `PersistentDenseGemmKernel.epilogue_tma_store`：`acc_consumer_state`。 [dense_gemm_persistent_prefetch.py 第 1183 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L1183)

<a id="args-a69cf167e8435f"></a> `PersistentDenseGemmKernel.kernel`：`acc_consumer_state`。 [gemm_allreduce_two_shot.py 第 1247 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L1247)

<a id="args-3608456f586d3d"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：`acc_consumer_state`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 2032 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L2032)

<a id="args-754ddcc5188938"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`acc_consumer_state`。 [dense_blockscaled_gemm_sm100.py 第 1419 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L1419)

<a id="args-95910a0b7cd627"></a> `dKGemmKernel.epilogue_scatter_reduce`：`acc_consumer_state`。 [flash_bwd_mla_dk_sm100.py 第 1072 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L1072)

<a id="args-bdb0b25adedc41"></a> `kernel`：`acc_consumer_state`。 [dense_gemm_6.py 第 514 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_6.py#L514)

[返回acc_pipeline.consumer_wait 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
