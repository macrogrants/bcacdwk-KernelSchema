# pipeline_dO.producer_acquire · 调用时的参数与作用域

等当前 stage 变为空闲，取得生产槽。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-8c4bc1972f610e"></a> `FlashAttentionBackwardSm100.load`：`producer_state_O_Ot`。 [flash_bwd_sm100.py 第 2008 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L2008)

<a id="args-b41a7562b0ade5"></a> `FlashAttentionBackwardSm100.load`：`producer_state_O_Ot`，`extra_tx_count=self.tma_copy_bytes['V']`。 [flash_bwd_sm100.py 第 1979 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1979)

<a id="args-92f2fa47eefc91"></a> `FlashAttentionBackwardSm90.load`：`producer_state_dO_cur`。 [flash_bwd_sm90.py 第 983 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L983)

<a id="args-fbb89e7456268a"></a> `FlashAttentionBackwardSm90.load`：`producer_state_dO_cur`，`extra_tx_count=self.tma_copy_bytes['V']`。 [flash_bwd_sm90.py 第 965 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L965)

<a id="args-b6cbdc4e73bf56"></a> `_load_q_do_block_sm90`：`producer_state_dO_cur`。 [block_sparse_utils.py 第 1244 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparse_utils.py#L1244)

<a id="args-5b8a5b535c0ac7"></a> `_load_q_do_block_sm90`：`producer_state_dO_cur`，`extra_tx_count=tma_copy_bytes_V`。 [block_sparse_utils.py 第 1241 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparse_utils.py#L1241)

<a id="args-3535dfc19ccc73"></a> `produce_block_sparse_q_loads_bwd_sm100`：`producer_state_dO_dPsum`。 [block_sparse_utils.py 第 1130 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparse_utils.py#L1130)

<a id="args-bbf43a9a74786b"></a> `produce_block_sparse_q_loads_bwd_sm100`：`producer_state_dO_dPsum`，`extra_tx_count=tma_copy_bytes_V`。 [block_sparse_utils.py 第 1101 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparse_utils.py#L1101)

[返回pipeline_dO.producer_acquire 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
