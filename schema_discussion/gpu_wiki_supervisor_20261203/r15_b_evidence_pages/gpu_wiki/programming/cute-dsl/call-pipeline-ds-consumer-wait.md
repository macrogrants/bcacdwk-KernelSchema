# pipeline_dS.consumer_wait · 调用时的参数与作用域

等当前 stage 的满屏障达到所需 phase。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-a28b91de6d6e43"></a> `FlashAttentionBackwardSm100.mma`：`consumer_state_dS`。 [flash_bwd_sm100.py 第 2442 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L2442)

<a id="args-d15bd717c009f8"></a> `dQdQvGemmKernel.kernel`：`consumer_state_dS`。 [flash_bwd_mla_dq_dqv_sm100.py 第 905 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L905)

[返回pipeline_dS.consumer_wait 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
