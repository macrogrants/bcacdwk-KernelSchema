# acc_pipeline.producer_acquire · 调用时的参数与作用域

等当前 stage 变为空闲，取得生产槽。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-406b127cdcc4d9"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`acc_producer_state`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 2251 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2251)

<a id="args-a534d4fb796243"></a> `GemmSm100.mma`：`acc_producer_state`。 [gemm_sm100.py 第 1903 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1903)

<a id="args-dc0889c8d1467d"></a> `PersistentDenseGemmKernel.kernel`：`acc_producer_state`。 [dense_gemm_persistent.py 第 893 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L893)

<a id="args-bb6ed03cdf48c2"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：`acc_producer_state`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 1756 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1756)

<a id="args-b93091f2ee2b2a"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`acc_producer_state`。 [dense_blockscaled_gemm_sm100.py 第 1175 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L1175)

<a id="args-c53fdc0ae26e02"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`：`acc_producer_state`。 [dense_blockscaled_gemm_sm103.py 第 1255 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1255)

<a id="args-163abe6786a295"></a> `dKGemmKernel.kernel`：`acc_producer_state`。 [flash_bwd_mla_dk_sm100.py 第 823 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L823)

<a id="args-2c09a94854c69d"></a> `kernel`：`acc_producer_state`。 [dense_gemm_6.py 第 455 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_6.py#L455)

[返回acc_pipeline.producer_acquire 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
