# pipeline_v.producer_acquire · 调用时的参数与作用域

等当前 stage 变为空闲，取得生产槽。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-441f2a3b84d05d"></a> `FFPAAttnFwdSm90SplitD.producer`：`v_producer_state`。 [_fwd_d512_sm90.py 第 952 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L952)

<a id="args-683ea71a141df3"></a> `FlashAttentionForwardSm90.load`：`kv_producer_state`。 [flash_fwd_sm90.py 第 806 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm90.py#L806)

<a id="args-2706391d8ab171"></a> `FlashAttentionForwardSm90.load`：`kv_producer_state_prev`。 [flash_fwd_sm90.py 第 855 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm90.py#L855)

<a id="args-3dd2a1c6d98772"></a> `finish_overlap_v_load`：`kv_producer_state`。 [block_sparse_utils.py 第 199 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparse_utils.py#L199)

<a id="args-7ad4388e74df97"></a> `load_block_list`：`kv_producer_state`。 [block_sparse_utils.py 第 166 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparse_utils.py#L166)

<a id="args-4ffd705cf71f3f"></a> `load_block_list`：`kv_producer_state_prev`。 [block_sparse_utils.py 第 182 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparse_utils.py#L182)

<a id="args-9bf116a80f5104"></a> `produce_block_sparse_loads`：`kv_producer_state_prev`。 [block_sparse_utils.py 第 326 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparse_utils.py#L326)

[返回pipeline_v.producer_acquire 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
