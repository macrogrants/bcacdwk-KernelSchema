# pipeline_dS.producer_acquire · 调用时的参数与作用域

等当前 stage 变为空闲，取得生产槽。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-df5b27c1589a95"></a> `FlashAttentionBackwardSm100.compute_loop`：`producer_state_dS`。 [flash_bwd_sm100.py 第 3228 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3228)

<a id="args-0352fa486a7d06"></a> `dQdQvGemmKernel.kernel`：`producer_state_dS`。 [flash_bwd_mla_dq_dqv_sm100.py 第 712 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L712)

[返回pipeline_dS.producer_acquire 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
