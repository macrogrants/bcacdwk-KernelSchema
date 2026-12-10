# pipeline_dS.consumer_release · 调用时的参数与作用域

本组结束读取后归还槽，防止提前覆盖。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-07d359ad4040dc"></a> `FlashAttentionBackwardSm100.mma`：`consumer_state_dS`。 [flash_bwd_sm100.py 第 2446 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L2446)

<a id="args-de664198cdbc7b"></a> `dQdQvGemmKernel.kernel`：`consumer_state_dS`。 [flash_bwd_mla_dq_dqv_sm100.py 第 936 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L936)

[返回pipeline_dS.consumer_release 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
