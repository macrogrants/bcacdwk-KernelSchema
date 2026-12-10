# pipeline_k.producer_acquire · 调用时的参数与作用域

等当前 stage 变为空闲，取得生产槽。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-2e4296f09453b5"></a> `FFPAAttnFwdSm90SplitD.producer`：`k_producer_state`。 [_fwd_d512_sm90.py 第 932 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L932)

<a id="args-683ea71a141df3"></a> `FlashAttentionForwardSm90.load`：`kv_producer_state`。 [flash_fwd_sm90.py 第 786 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm90.py#L786)

<a id="args-7ad4388e74df97"></a> `load_block_list`：`kv_producer_state`。 [block_sparse_utils.py 第 164 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparse_utils.py#L164)

<a id="args-4de8ec9d879223"></a> `produce_block_sparse_loads`：`kv_producer_state`。 [block_sparse_utils.py 第 324 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparse_utils.py#L324)

[返回pipeline_k.producer_acquire 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
