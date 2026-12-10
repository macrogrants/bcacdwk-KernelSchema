# HOPPER · 输入与测试条件（3）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-79350fcf57445"></a> `test_batch_ragged_prefill`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_hopper.py#L63)

<a id="rule-5d0bb8615da5a"></a> `test_batch_ragged_prefill`。测试把 `'head_dim'` 轮换为 `[128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_hopper.py#L64)

<a id="rule-277aaad587d6c"></a> `test_batch_ragged_prefill`。测试把 `'logits_soft_cap'` 轮换为 `[0.0, 30.0]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_hopper.py#L65)

<a id="rule-19908f47487a9"></a> `test_batch_ragged_prefill`。测试把 `'num_kv_heads'` 轮换为 `[1, 4, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_hopper.py#L62)

<a id="rule-7ba6f858686f8"></a> `test_batch_ragged_prefill`。测试把 `'num_qo_heads'` 轮换为 `[1, 4, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_hopper.py#L61)

<a id="rule-89e35c9359f55"></a> `test_batch_ragged_prefill`。测试把 `'seq_len'` 轮换为 `[11, 99, 1763, 9999, 32767]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_hopper.py#L60)

<a id="rule-df3c9806d7f8a"></a> `test_block_sparse_attention`。测试把 `'C'` 轮换为 `[1, 4, 16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_hopper_fp8_attention.py#L177)

<a id="rule-435a17cbb6819"></a> `test_block_sparse_attention`。测试把 `'M'` 轮换为 `[256, 512, 1024, 4096]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_hopper_fp8_attention.py#L178)

<a id="rule-0fad866cd9cad"></a> `test_block_sparse_attention`。测试把 `'N'` 轮换为 `[256, 512, 1024, 4096]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_hopper_fp8_attention.py#L179)

<a id="rule-e0323c4d21ed5"></a> `test_block_sparse_attention`。测试把 `'R'` 轮换为 `[1, 4, 16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_hopper_fp8_attention.py#L176)

<a id="rule-2b9ef380ad8eb"></a> `test_block_sparse_attention`。测试把 `'dtype'` 轮换为 `[torch.float8_e4m3fn, torch.float8_e5m2]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_hopper_fp8_attention.py#L183)

<a id="rule-0c3d6542b2d2e"></a> `test_block_sparse_attention`。测试把 `'head_dim'` 轮换为 `[64, 128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_hopper_fp8_attention.py#L181)

<a id="rule-a823348455a05"></a> `test_block_sparse_attention`。测试把 `'mask_inside_block'` 轮换为 `[False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_hopper_fp8_attention.py#L182)

<a id="rule-eaebb329d95c7"></a> `test_block_sparse_attention`。测试把 `'num_heads'` 轮换为 `[1, 8, 24, 32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_hopper_fp8_attention.py#L180)

<a id="rule-29fbc52171b79"></a> `test_deepseek_prefill`。测试把 `'batch_size'` 轮换为 `[1, 4, 8, 16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_hopper.py#L126)

<a id="rule-a1a61d1547304"></a> `test_deepseek_prefill`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_hopper.py#L129)

<a id="rule-bf8438ff29c53"></a> `test_deepseek_prefill`。测试把 `'dtype'` 轮换为 `[torch.half, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_hopper.py#L130)

<a id="rule-3cfe9147ad78f"></a> `test_deepseek_prefill`。测试把 `'num_heads'` 轮换为 `[4, 32, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_hopper.py#L128)

<a id="rule-8f95fff6a21b9"></a> `test_deepseek_prefill`。测试把 `'seq_len'` 轮换为 `[11, 99, 1763, 9999, 32767]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_hopper.py#L127)

<a id="rule-c10e017543c4e"></a> `test_flash_attn_cluster`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_flash_attn.py#L1081)

<a id="rule-d4295f604fd30"></a> `test_flash_attn_cluster`。测试把 `'d'` 轮换为 `[128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_flash_attn.py#L1083)

<a id="rule-eb54c08a8ea04"></a> `test_flash_attn_cluster`。测试把 `'dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_flash_attn.py#L1080)

<a id="rule-c06fbf45e2a75"></a> `test_flash_attn_cluster`。测试把 `'seqlen_q,seqlen_k'` 轮换为 `[(64, 8192)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_flash_attn.py#L1084)

<a id="rule-b2d75483851d1"></a> `test_flash_attn_combine`。测试把 `'d'` 轮换为 `[64, 96, 128, 192, 256, 512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_flash_attn.py#L1182)

<a id="rule-f04698f042cd2"></a> `test_flash_attn_combine`。测试把 `'dtype'` 轮换为 `[torch.float32, torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_flash_attn.py#L1179)

<a id="rule-591e0269180ec"></a> `test_flash_attn_combine`。测试把 `'num_splits'` 轮换为 `[1, 2, 3, 5, 17, 32, 55, 97, 133]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_flash_attn.py#L1187)

<a id="rule-e4bd8584fbf6e"></a> `test_flash_attn_combine`。测试把 `'seqlen'` 轮换为 `[1, 2, 3, 32, 64, 256, 113, 108, 640, 1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_flash_attn.py#L1184)

<a id="rule-e5c822b3adfca"></a> `test_flash_attn_kvcache`。测试把 `'causal,local'` 轮换为 `[(False, False), (True, False)] + ([(False, True)] if not DISABLE_LOCAL else [])`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_flash_attn.py#L671)

<a id="rule-81ab4b3dd7159"></a> `test_flash_attn_kvcache`。测试把 `'d'` 轮换为 `[128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_flash_attn.py#L694)

<a id="rule-c5936a35c7f21"></a> `test_flash_attn_kvcache`。测试把 `'dtype'` 轮换为 `[torch.bfloat16] + ([torch.float8_e4m3fn] if not DISABLE_FP8 else [])`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_flash_attn.py#L664)

<a id="rule-263d2f393bdf8"></a> `test_flash_attn_kvcache`。测试把 `'has_batch_idx'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_flash_attn.py#L686)

<a id="rule-c396ae08e8338"></a> `test_flash_attn_kvcache`。测试把 `'has_leftpad'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_flash_attn.py#L684)

<a id="rule-6f0163155ff12"></a> `test_flash_attn_kvcache`。测试把 `'has_rotary_seqlens'` 轮换为 `[False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_flash_attn.py#L677)

<a id="rule-4a836eb3273b2"></a> `test_flash_attn_kvcache`。测试把 `'mha_type'` 轮换为 `['mha', 'mqa', 'gqa']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_flash_attn.py#L667)

<a id="rule-ccbfefad94d13"></a> `test_flash_attn_kvcache`。测试把 `'new_kv'` 轮换为 `[False] + ([True] if not DISABLE_APPENDKV else [])`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_flash_attn.py#L669)

<a id="rule-6b7c13f0926b3"></a> `test_flash_attn_kvcache`。测试把 `'page_size'` 轮换为 `[None] + ([1, 4, 128] if not DISABLE_PAGEDKV else [])`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_flash_attn.py#L682)

<a id="rule-aadfb3c596641"></a> `test_flash_attn_kvcache`。测试把 `'rotary_fraction'` 轮换为 `[0.0, 0.5, 1.0] if not DISABLE_APPENDKV and apply_rotary_emb is not None else [0.0]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_flash_attn.py#L680)

<a id="rule-da8225dae59b6"></a> `test_flash_attn_kvcache`。测试把 `'rotary_interleaved'` 轮换为 `[False, True] if not DISABLE_APPENDKV else [False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_flash_attn.py#L678)

<a id="rule-b23974d9f8db9"></a> `test_flash_attn_kvcache`。测试把 `'seqlen_new_eq_seqlen_q'` 轮换为 `[True, False] if not DISABLE_APPENDKV else [True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_flash_attn.py#L674)

<a id="rule-f5dd344bdea60"></a> `test_flash_attn_kvcache`。测试把 `'seqlen_q,seqlen_k'` 轮换为 `[(1, 128), (1, 339), (3, 1024), (64, 800), (64, 256), (3, 799), (64, 2048), (16, 20000), (128, 128), (256, 512), (2048, 3577)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_flash_attn.py#L696)

<a id="rule-0c67006f0076c"></a> `test_flash_attn_kvcache`。测试把 `'varlen_q'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_flash_attn.py#L688)

<a id="rule-4a0c42bfc35c5"></a> `test_flash_attn_kvcache_nosplit`。测试把 `'causal'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_attn_kvcache.py#L135)

<a id="rule-fcd61fce19506"></a> `test_flash_attn_kvcache_nosplit`。测试把 `'context_seqlen'` 轮换为 `[1024, 3131, 4224]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_attn_kvcache.py#L138)

<a id="rule-e40140e116267"></a> `test_flash_attn_kvcache_nosplit`。测试把 `'gqa_parallel'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_attn_kvcache.py#L140)

<a id="rule-ecf226297740d"></a> `test_flash_attn_kvcache_nosplit`。测试把 `'headdim'` 轮换为 `[64, 128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_attn_kvcache.py#L139)

<a id="rule-de64d05e2e9fb"></a> `test_flash_attn_kvcache_nosplit`。测试把 `'nheads_kv, gqa_ratio'` 轮换为 `[(1, 1), (2, 5), (3, 3), (1, 32), (5, 7), (8, 1), (1, 16), (12, 4), (8, 2)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_attn_kvcache.py#L141)

<a id="rule-bb4f7a9d2c85a"></a> `test_flash_attn_kvcache_nosplit`。测试把 `'num_requests'` 轮换为 `[1, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_attn_kvcache.py#L136)

<a id="rule-e2a6d6c85831b"></a> `test_flash_attn_kvcache_nosplit`。测试把 `'query_seqlen'` 轮换为 `[1, 8, 120]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_attn_kvcache.py#L137)

<a id="rule-968944b9f4e7e"></a> `test_flash_attn_kvcache_nosplit_fp8`。测试把 `'causal'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_attn_kvcache.py#L197)

<a id="rule-d423553e16e60"></a> `test_flash_attn_kvcache_nosplit_fp8`。测试把 `'context_seqlen'` 轮换为 `[1600, 4000, 5555]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_attn_kvcache.py#L200)

<a id="rule-8291c8d46d74f"></a> `test_flash_attn_kvcache_nosplit_fp8`。测试把 `'gqa_parallel'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_attn_kvcache.py#L202)

<a id="rule-28315a909a3b5"></a> `test_flash_attn_kvcache_nosplit_fp8`。测试把 `'headdim'` 轮换为 `[64, 128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_attn_kvcache.py#L201)

<a id="rule-aa074f9103cf3"></a> `test_flash_attn_kvcache_nosplit_fp8`。测试把 `'nheads_kv, gqa_ratio'` 轮换为 `[(1, 1), (2, 5), (3, 3), (1, 32), (5, 7), (8, 1), (1, 16), (12, 4), (8, 2)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_attn_kvcache.py#L203)

<a id="rule-eb5e76c72bcf5"></a> `test_flash_attn_kvcache_nosplit_fp8`。测试把 `'num_requests'` 轮换为 `[1, 3]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_attn_kvcache.py#L198)

<a id="rule-fdc6623a6e92a"></a> `test_flash_attn_kvcache_nosplit_fp8`。测试把 `'query_seqlen'` 轮换为 `[1, 8, 120]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_attn_kvcache.py#L199)

<a id="rule-c2488b773a790"></a> `test_flash_attn_kvcache_output`。测试把 `'cache_seqlen_rand'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_attn_kvcache.py#L276)

<a id="rule-c6caf57f30f6a"></a> `test_flash_attn_kvcache_output`。测试把 `'causal'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_attn_kvcache.py#L268)

<a id="rule-2fdb82e3c92b0"></a> `test_flash_attn_kvcache_output`。测试把 `'context_seqlen'` 轮换为 `[1600, 4000, 5555]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_attn_kvcache.py#L274)

<a id="rule-e34fb81e19ac0"></a> `test_flash_attn_kvcache_output`。测试把 `'dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_attn_kvcache.py#L265)

<a id="rule-6198747ac378c"></a> `test_flash_attn_kvcache_output`。测试把 `'gqa_parallel'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_attn_kvcache.py#L277)

<a id="rule-c5e1e11df9aac"></a> `test_flash_attn_kvcache_output`。测试把 `'headdim'` 轮换为 `[64, 128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_attn_kvcache.py#L275)

<a id="rule-787cf7ea551b3"></a> `test_flash_attn_kvcache_output`。测试把 `'nheads_kv, gqa_ratio'` 轮换为 `[(1, 1), (4, 1), (2, 2), (3, 3), (4, 4), (2, 5), (3, 9), (1, 16), (1, 32)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_attn_kvcache.py#L278)

<a id="rule-32f015b9170ad"></a> `test_flash_attn_kvcache_output`。测试把 `'num_requests'` 轮换为 `[1, 3]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_attn_kvcache.py#L270)

<a id="rule-420718baec0c0"></a> `test_flash_attn_kvcache_output`。测试把 `'query_seqlen'` 轮换为 `[1, 8, 25]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_attn_kvcache.py#L272)

<a id="rule-6e0182d3f732f"></a> `test_flash_attn_kvcache_output`。测试把 `'use_heuristic_only'` 轮换为 `[True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_attn_kvcache.py#L266)

<a id="rule-ed7d3f6ef324b"></a> `test_flash_attn_kvcache_output_fp8`。测试把 `'cache_seqlen_rand'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_attn_kvcache.py#L383)

<a id="rule-af6294708d505"></a> `test_flash_attn_kvcache_output_fp8`。测试把 `'causal'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_attn_kvcache.py#L375)

<a id="rule-b99a69c35d44e"></a> `test_flash_attn_kvcache_output_fp8`。测试把 `'context_seqlen'` 轮换为 `[1600, 4000, 5555]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_attn_kvcache.py#L381)

<a id="rule-36f00c9c26b80"></a> `test_flash_attn_kvcache_output_fp8`。测试把 `'dtype'` 轮换为 `[torch.float8_e4m3fn]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_attn_kvcache.py#L372)

<a id="rule-0e6336dd46bfd"></a> `test_flash_attn_kvcache_output_fp8`。测试把 `'gqa_parallel'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_attn_kvcache.py#L384)

<a id="rule-8011b069677c0"></a> `test_flash_attn_kvcache_output_fp8`。测试把 `'headdim'` 轮换为 `[64, 128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_attn_kvcache.py#L382)

<a id="rule-d5d4f4a74dc4a"></a> `test_flash_attn_kvcache_output_fp8`。测试把 `'nheads_kv, gqa_ratio'` 轮换为 `[(1, 1), (4, 1), (2, 2), (3, 3), (4, 4), (2, 5), (3, 9), (1, 16), (1, 32)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_attn_kvcache.py#L385)

<a id="rule-f8c6b0af97ef2"></a> `test_flash_attn_kvcache_output_fp8`。测试把 `'num_requests'` 轮换为 `[1, 3]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_attn_kvcache.py#L377)

<a id="rule-746a5e41e80fd"></a> `test_flash_attn_kvcache_output_fp8`。测试把 `'query_seqlen'` 轮换为 `[1, 8, 25]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_attn_kvcache.py#L379)

<a id="rule-109a9b5792904"></a> `test_flash_attn_kvcache_output_fp8`。测试把 `'use_heuristic_only'` 轮换为 `[True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_attn_kvcache.py#L373)

<a id="rule-2fe6ae8289bba"></a> `test_flash_attn_output`。测试把 `'V_colmajor'` 轮换为 `[False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_flash_attn.py#L131)

<a id="rule-2a811bfac50bf"></a> `test_flash_attn_output`。测试把 `'V_colmajor'` 轮换为 `[False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_flash_attn_bwd_determinism.py#L73)

<a id="rule-096ca581d5392"></a> `test_flash_attn_output`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_flash_attn.py#L128)

<a id="rule-fe356b41b5aea"></a> `test_flash_attn_output`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_flash_attn_bwd_determinism.py#L70)

<a id="rule-e6e7108433d65"></a> `test_flash_attn_output`。测试把 `'d'` 轮换为 `COMPILED_HDIMS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_flash_attn.py#L139)

<a id="rule-fe4ef16da120a"></a> `test_flash_attn_output`。测试把 `'d'` 轮换为 `COMPILED_HDIMS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_flash_attn_bwd_determinism.py#L81)

<a id="rule-7f6f71c3a6410"></a> `test_flash_attn_output`。测试把 `'deterministic'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_flash_attn_bwd_determinism.py#L64)

<a id="rule-b434e6fd51fcf"></a> `test_flash_attn_output`。测试把 `'deterministic'` 轮换为 `[False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_flash_attn.py#L123)

<a id="rule-e3e153fcfdf59"></a> `test_flash_attn_output`。测试把 `'dtype'` 轮换为 `[torch.bfloat16] + ([torch.float16] if not DISABLE_FP16 else []) + ([torch.float8_e4m3fn] if not DISABLE_FP8 else [])`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_flash_attn.py#L115)

<a id="rule-9ca081227bfa3"></a> `test_flash_attn_output`。测试把 `'dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_flash_attn_bwd_determinism.py#L58)

<a id="rule-cff6ad0a490c7"></a> `test_flash_attn_output`。测试把 `'has_qv'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_flash_attn.py#L120)

<a id="rule-2abec17e13320"></a> `test_flash_attn_output`。测试把 `'has_qv'` 轮换为 `[False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_flash_attn_bwd_determinism.py#L63)

<a id="rule-d651abcb19e4d"></a> `test_flash_attn_output`。测试把 `'local'` 轮换为 `[False] + ([True] if not DISABLE_LOCAL else [])`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_flash_attn.py#L126)

<a id="rule-224bb49ab5983"></a> `test_flash_attn_output`。测试把 `'local'` 轮换为 `[False] + ([True] if not DISABLE_LOCAL else [])`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_flash_attn_bwd_determinism.py#L68)

<a id="rule-75af287c8e5d2"></a> `test_flash_attn_output`。测试把 `'mha_type'` 轮换为 `['mha', 'mqa', 'gqa']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_flash_attn.py#L118)

<a id="rule-d22af323d2240"></a> `test_flash_attn_output`。测试把 `'mha_type'` 轮换为 `['mha', 'mqa', 'gqa']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_flash_attn_bwd_determinism.py#L60)

<a id="rule-8fed141a2540c"></a> `test_flash_attn_output`。测试把 `'softcap'` 轮换为 `[0.0] + ([15.0] if not DISABLE_SOFTCAP else [])`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_flash_attn.py#L124)

<a id="rule-07c437235c489"></a> `test_flash_attn_output`。测试把 `'softcap'` 轮换为 `[0.0] + ([15.0] if not DISABLE_SOFTCAP else [])`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_flash_attn_bwd_determinism.py#L66)

<a id="rule-a39f951f69dde"></a> `test_flash_attn_race_condition`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_flash_attn.py#L1106)

<a id="rule-5fac3b37dceee"></a> `test_flash_attn_race_condition`。测试把 `'d'` 轮换为 `[32, 40, 59, 64, 80, 96, 111, 128, 160, 192, 224, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_flash_attn.py#L1108)

<a id="rule-d8b1edf8230fc"></a> `test_flash_attn_race_condition`。测试把 `'dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_flash_attn.py#L1105)

<a id="rule-5e22a9d2ebc70"></a> `test_flash_attn_varlen_output`。测试把 `'add_unused_qkv'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_flash_attn.py#L367)

<a id="rule-38207a1faaae0"></a> `test_flash_attn_varlen_output`。测试把 `'add_unused_qkv'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_flash_attn_bwd_determinism.py#L354)

<a id="rule-3b01259f7962e"></a> `test_flash_attn_varlen_output`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_flash_attn.py#L365)

<a id="rule-3451611f1570c"></a> `test_flash_attn_varlen_output`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_flash_attn_bwd_determinism.py#L352)

[返回HOPPER 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-c81fd6164)
