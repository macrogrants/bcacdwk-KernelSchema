# acc_pipeline.consumer_release · 调用时的参数与作用域

本组结束读取后归还槽，防止提前覆盖。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-f396eec0737bd7"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`acc_consumer_state`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 2613 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2613)

<a id="args-3600d1d005a895"></a> `GemmSm100.epi_load_acc_subtile`：`acc_consumer_state`。 [gemm_sm100.py 第 1973 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1973)

<a id="args-bb0dc49827f190"></a> `PersistentDenseGemmKernel.epilogue`：`acc_consumer_state`。 [dense_gemm_persistent_prefetch.py 第 1340 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L1340)

<a id="args-eca9367cb46272"></a> `PersistentDenseGemmKernel.epilogue_tma_store`：`acc_consumer_state`。 [dense_gemm_persistent_prefetch.py 第 1236 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L1236)

<a id="args-aead45836d8a95"></a> `PersistentDenseGemmKernel.kernel`：`acc_consumer_state`。 [gemm_allreduce_two_shot.py 第 1330 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L1330)

<a id="args-d4d12116d6f1bd"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：`acc_consumer_state`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 2060 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L2060)

<a id="args-b18c2309136265"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`acc_consumer_state`。 [dense_blockscaled_gemm_sm100.py 第 1453 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L1453)

<a id="args-bacf9a9cd0996b"></a> `dKGemmKernel.epilogue_scatter_reduce`：`acc_consumer_state`。 [flash_bwd_mla_dk_sm100.py 第 1135 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L1135)

<a id="args-a7029c7cfeebd0"></a> `kernel`：`acc_consumer_state`。 [dense_gemm_6.py 第 571 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_6.py#L571)

[返回acc_pipeline.consumer_release 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
