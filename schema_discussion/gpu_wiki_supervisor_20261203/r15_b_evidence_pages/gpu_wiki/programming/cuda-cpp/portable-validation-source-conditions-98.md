# PORTABLE · 输入与测试条件（98）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-ce80f79f2fd67"></a> `test_trtllm_ragged_dit_qk_bf16_v_fp8`。测试把 `'s_qo,s_kv'` 轮换为 `[(512, 512), (256, 512)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_ragged_dit.py#L219)

<a id="rule-40b261fe6856d"></a> `test_trtllm_ragged_dit_qkv_fp8`。测试把 `'batch_size'` 轮换为 `[1, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_ragged_dit.py#L127)

<a id="rule-60aed1c40a64f"></a> `test_trtllm_ragged_dit_qkv_fp8`。测试把 `'causal'` 轮换为 `[False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_ragged_dit.py#L126)

<a id="rule-152aafebdc6d2"></a> `test_trtllm_ragged_dit_qkv_fp8`。测试把 `'head_dim'` 轮换为 `[128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_ragged_dit.py#L130)

<a id="rule-d097017ef4f1f"></a> `test_trtllm_ragged_dit_qkv_fp8`。测试把 `'num_heads'` 轮换为 `[1, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_ragged_dit.py#L129)

<a id="rule-11e66c4eb02e5"></a> `test_trtllm_ragged_dit_qkv_fp8`。测试把 `'s_qo,s_kv'` 轮换为 `[(512, 512), (256, 512)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_ragged_dit.py#L128)

<a id="rule-e926e8dd4fd94"></a> `test_trtllm_ragged_dit_sage_qk_int8_v_fp8`。测试把 `'batch_size'` 轮换为 `[1, 2]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_ragged_dit.py#L311)

<a id="rule-d3cc61c49e15f"></a> `test_trtllm_ragged_dit_sage_qk_int8_v_fp8`。测试把 `'causal'` 轮换为 `[False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_ragged_dit.py#L310)

<a id="rule-8427ee2042de0"></a> `test_trtllm_ragged_dit_sage_qk_int8_v_fp8`。测试把 `'head_dim'` 轮换为 `[128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_ragged_dit.py#L314)

<a id="rule-77dc8ec92d93c"></a> `test_trtllm_ragged_dit_sage_qk_int8_v_fp8`。测试把 `'num_heads'` 轮换为 `[1, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_ragged_dit.py#L313)

<a id="rule-a66d8f013bb43"></a> `test_trtllm_ragged_dit_sage_qk_int8_v_fp8`。测试把 `'s_qo,s_kv'` 轮换为 `[(256, 256), (512, 2048)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_ragged_dit.py#L312)

<a id="rule-2c3d231ffb996"></a> `test_trtllm_ragged_dit_sage_qk_int8_v_fp8`。测试把 `'sage_blk_k'` 轮换为 `[4, 16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_ragged_dit.py#L316)

<a id="rule-0f08eeb405332"></a> `test_trtllm_ragged_dit_sage_qk_int8_v_fp8`。测试把 `'sage_blk_q'` 轮换为 `[1]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_ragged_dit.py#L315)

<a id="rule-cc3f32a0b92ed"></a> `test_ue8m0_quant_rejected_on_pre_blackwell_for_nixl`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe_ep/test_constraints.py#L58)

<a id="rule-6d00a7e8aaa18"></a> `test_ulysses_varlen_attn_parallel`。测试把 `'attn_type'` 轮换为 `['flash-attn3', 'cutlass']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_parallel_attention.py#L262)

<a id="rule-14e77413856e0"></a> `test_ulysses_varlen_attn_parallel`。测试把 `'head_dim'` 轮换为 `[128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_parallel_attention.py#L261)

<a id="rule-b54e6b0df8f6e"></a> `test_ulysses_varlen_attn_parallel`。测试把 `'num_heads'` 轮换为 `[24]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_parallel_attention.py#L259)

<a id="rule-697a6c9748dd8"></a> `test_ulysses_varlen_attn_parallel`。测试把 `'seq_len_list'` 轮换为 `[[1 * 8 * 1024 - 1, 3 * 8 * 1024]]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_parallel_attention.py#L260)

<a id="rule-2e6b6a552cfd0"></a> `test_ulysses_varlen_attn_parallel`。测试把 `'tensor_layout'` 轮换为 `['HND', 'NHD']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_parallel_attention.py#L263)

<a id="rule-58830fbe2f103"></a> `test_uneven_attn_parallel`。测试把 `'attn_type'` 轮换为 `['flash-attn3', 'cutlass']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_parallel_attention.py#L186)

<a id="rule-91b9d9793f042"></a> `test_uneven_attn_parallel`。测试把 `'head_dim'` 轮换为 `[128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_parallel_attention.py#L184)

<a id="rule-0aa0a29c90f5a"></a> `test_uneven_attn_parallel`。测试把 `'num_heads'` 轮换为 `[24]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_parallel_attention.py#L182)

<a id="rule-058279127f822"></a> `test_uneven_attn_parallel`。测试把 `'seq_len_padded'` 轮换为 `[6 * 8 * 1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_parallel_attention.py#L183)

<a id="rule-72519f2513ce6"></a> `test_uneven_attn_parallel`。测试把 `'tensor_layout'` 轮换为 `['HND', 'NHD']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_parallel_attention.py#L187)

<a id="rule-e53b6715097f2"></a> `test_uneven_attn_parallel`。测试把 `'ulysses_size,ring_size'` 轮换为 `[(2, 2)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_parallel_attention.py#L185)

<a id="rule-94ec3fd465f51"></a> `test_unified_moe_fuzz`。测试把 `'cfg'` 轮换为 `_CONFIGS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_unified_moe_fuzz.py#L500)

<a id="rule-d690b85d25f8b"></a> `test_unique_by_key`。测试把 `'dtype, num_items, op'` 轮换为 `unique_by_key_params`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_unique_by_key.py#L126)

<a id="rule-6f5cd019fcf6c"></a> `test_unique_by_key_iterators`。测试把 `'dtype, num_items, op'` 轮换为 `unique_by_key_params`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_unique_by_key.py#L173)

<a id="rule-82dac1022f7b0"></a> `test_upper_bound_basic`。测试把 `'dtype'` 轮换为 `DTYPE_LIST`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_binary_search.py#L61)

<a id="rule-147ef47fbf531"></a> `test_upper_bound_basic`。测试把 `'num_items,num_values'` 轮换为 `[(0, 0), (0, 128), (128, 0), (512, 128)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_binary_search.py#L62)

<a id="rule-36110e1d20f70"></a> `test_variable_block_sparse_attention_wrapper`。测试把 `'block_density'` 轮换为 `[0.2, 0.7, 0.9]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_block_sparse.py#L184)

<a id="rule-cb45599a89090"></a> `test_variable_block_sparse_attention_wrapper`。测试把 `'head_dim'` 轮换为 `[64, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_block_sparse.py#L180)

<a id="rule-ea607491f9a22"></a> `test_variable_block_sparse_attention_wrapper`。测试把 `'num_blocks_col'` 轮换为 `[50, 100]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_block_sparse.py#L183)

<a id="rule-3e3c367d39a6e"></a> `test_variable_block_sparse_attention_wrapper`。测试把 `'num_blocks_row'` 轮换为 `[10, 20]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_block_sparse.py#L182)

<a id="rule-2e572cb53f7a9"></a> `test_variable_block_sparse_attention_wrapper`。测试把 `'num_kv_heads'` 轮换为 `[1, 4, 16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_block_sparse.py#L179)

<a id="rule-2ecce83d04d08"></a> `test_variable_block_sparse_attention_wrapper`。测试把 `'num_qo_heads'` 轮换为 `[1, 4, 16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_block_sparse.py#L178)

<a id="rule-b4f932534b6ba"></a> `test_variable_block_sparse_attention_wrapper`。测试把 `'seq_len'` 轮换为 `[256, 4096, 8192]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_block_sparse.py#L181)

<a id="rule-27a1a51858024"></a> `test_varlen_against_fla`。测试把 `'H'` 轮换为 `[1, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_chunk_delta_h.py#L215)

<a id="rule-5502a921ae010"></a> `test_varlen_against_fla`。测试把 `'seq_lens'` 轮换为 `[[128, 128], [50, 192, 100], [33, 128, 200, 95]]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_chunk_delta_h.py#L207)

<a id="rule-bf3375d449813"></a> `test_varlen_against_fla`。测试把 `'use_gk'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_chunk_delta_h.py#L216)

<a id="rule-1568a6bf36f0b"></a> `test_varlen_against_fla`。测试把 `'use_h0'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_chunk_delta_h.py#L217)

<a id="rule-cf7c1cc404b55"></a> `test_varlen_construction`。断言要求 `args._fields` 等于 `('mCuSeqlensM', 'mCuSeqlensK', 'mAIdx')`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_namedtuple_tvm_ffi.py#L71)

<a id="rule-c3c2da14e0b26"></a> `test_varlen_construction`。断言要求 `args.mAIdx` 对象是 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_namedtuple_tvm_ffi.py#L69)

<a id="rule-0be33c04956a0"></a> `test_varlen_construction`。断言要求 `args.mCuSeqlensK` 对象是 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_namedtuple_tvm_ffi.py#L68)

<a id="rule-61d5a161f0abd"></a> `test_varlen_construction`。断言要求 `args.mCuSeqlensM` 对象是 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_namedtuple_tvm_ffi.py#L67)

<a id="rule-6a543800bd8a0"></a> `test_varlen_construction`。断言要求 `args2.mAIdx` 对象是 `t`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_namedtuple_tvm_ffi.py#L78)

<a id="rule-22970df40671a"></a> `test_varlen_construction`。断言要求 `args2.mCuSeqlensK` 对象是 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_namedtuple_tvm_ffi.py#L77)

<a id="rule-a3c66fc07eaae"></a> `test_varlen_construction`。断言要求 `args2.mCuSeqlensM` 对象是 `t`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_namedtuple_tvm_ffi.py#L76)

<a id="rule-5ac2d894fe7e4"></a> `test_varlen_construction`。断言要求 `hasattr(args, '_fields')`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_namedtuple_tvm_ffi.py#L70)

<a id="rule-108c348b5a5c5"></a> `test_varlen_namedtuple_tvm_ffi`。测试把 `'N'` 轮换为 `[8, 32, 64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_namedtuple_tvm_ffi.py#L53)

<a id="rule-3d5a650d40787"></a> `test_verify_kernel_mtp`。测试把 `'alpha'` 轮换为 `[True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L1222)

<a id="rule-d4283ed9ddc37"></a> `test_verify_kernel_mtp`。测试把 `'batch_size'` 轮换为 `[1, 2, 4, 8, 16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L1230)

<a id="rule-facedb2db613b"></a> `test_verify_kernel_mtp`。测试把 `'beta'` 轮换为 `[True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L1221)

<a id="rule-75526cca0643c"></a> `test_verify_kernel_mtp`。测试把 `'cache_intermediate_states'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L1220)

<a id="rule-41fb5731810d4"></a> `test_verify_kernel_mtp`。测试把 `'dtype'` 轮换为 `['bfloat16']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L1231)

<a id="rule-8cc83b6c28770"></a> `test_verify_kernel_mtp`。测试把 `'head_size'` 轮换为 `[128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L1225)

<a id="rule-f14d43d9fe10c"></a> `test_verify_kernel_mtp`。测试把 `'num_q_heads, num_k_heads, num_v_heads'` 轮换为 `[(16, 16, 32)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L1226)

<a id="rule-336f395fbef4a"></a> `test_verify_kernel_mtp`。测试把 `'scale'` 轮换为 `[1.0]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L1223)

<a id="rule-aaf655cdfa688"></a> `test_verify_kernel_mtp`。测试把 `'seq_len'` 轮换为 `[2, 4, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L1224)

<a id="rule-4f0364c0602b5"></a> `test_vit`。测试把 `'fused_mlp'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/models/test_vit.py#L9)

<a id="rule-fa7045bf17c07"></a> `test_vit`。测试把 `'optimized'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/models/test_vit.py#L11)

<a id="rule-a8b77eb644ce2"></a> `test_vllm_custom_allreduce`。测试把 `'world_size'` 轮换为 `[2, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_vllm_custom_allreduce.py#L228)

<a id="rule-361b47a499bca"></a> `test_vnew_no_gating`。测试把 `'B,T,H,K,V'` 轮换为 `[(1, 64, 1, 128, 128), (2, 128, 4, 128, 128), (4, 512, 4, 128, 128)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_chunk_delta_h.py#L147)

<a id="rule-4d2431d0d4773"></a> `test_vs_fla`。测试把 `'B'` 轮换为 `[1, 8, 32, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_la_decode.py#L197)

<a id="rule-f84c7084f0b9c"></a> `test_w4a16_direct_micro_rejects_cutlass45_wide_multi_token_shape`。断言要求 `captured['k']` 等于 `4096`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L272)

<a id="rule-bae0627ce4f6b"></a> `test_w4a16_direct_micro_rejects_cutlass45_wide_multi_token_shape`。断言要求 `captured['n']` 等于 `4096`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L273)

<a id="rule-deb7cd5d9c0b2"></a> `test_w4a16_direct_micro_rejects_cutlass45_wide_multi_token_shape`。断言要求 `captured['routed_rows']` 等于 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L274)

<a id="rule-302dfe144927f"></a> `test_w4a16_direct_micro_rejects_cutlass45_wide_multi_token_shape`。断言要求 `workspace` 等于 `'w4a16-workspace'`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L271)

<a id="rule-a1ca036a047f4"></a> `test_w4a16_direct_micro_shape_guard_rejects_cached_wide_shape`。断言要求 `fc1_cols` 等于 `8192`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L305)

<a id="rule-0ac16fe7a735e"></a> `test_w4a16_direct_micro_shape_guard_rejects_cached_wide_shape`。断言要求 `fc1_scratch` 大于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L306)

<a id="rule-7009ab252beed"></a> `test_w4a16_direct_micro_shape_guard_rejects_cached_wide_shape`。断言要求 `fc2_scratch` 大于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L307)

<a id="rule-c1d06d5663736"></a> `test_w4a16_direct_micro_shape_guard_rejects_cached_wide_shape`。断言要求 `workspace_blocks` 至少为 `route_blocks`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L304)

<a id="rule-9ef0c0e9ad51c"></a> `test_w4a16_direct_micro_shape_guard_rejects_cached_wide_shape`。断言要求 `workspace_slots` 至少为 `route_slots`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L303)

<a id="rule-d4ca78b9d9395"></a> `test_w4a16_quant_mode_selects_internal_workspace`。断言要求 `captured['k']` 等于 `256`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L147)

<a id="rule-924bb6c50514a"></a> `test_w4a16_quant_mode_selects_internal_workspace`。断言要求 `captured['n']` 等于 `192`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L148)

<a id="rule-652816e6a16e3"></a> `test_w4a16_quant_mode_selects_internal_workspace`。断言要求 `captured['routed_rows']` 等于 `64`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L146)

<a id="rule-ac20bc05f0d77"></a> `test_w4a16_quant_mode_selects_internal_workspace`。断言要求 `workspace` 等于 `'w4a16-workspace'`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L145)

<a id="rule-1b2c320c79bcc"></a> `test_w4a16_static_cutover_env_override_is_precision_scoped`。断言要求 `moe_dispatch._get_static_compact_cutover_pairs('fp4')` 等于 `256`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L226)

<a id="rule-9e67a5d9834b1"></a> `test_w4a16_static_cutover_env_override_is_precision_scoped`。断言要求 `moe_dispatch._get_static_compact_cutover_pairs('fp4')` 等于 `640`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L203)

<a id="rule-94b83605c80db"></a> `test_w4a16_static_cutover_env_override_is_precision_scoped`。断言要求 `moe_dispatch.select_sm120_moe_backend(num_tokens=32, num_topk=8, quant_mode='nvfp4')` 等于 `'static'`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L227)

<a id="rule-0686c881760de"></a> `test_w4a16_static_cutover_env_override_is_precision_scoped`。断言要求 `moe_dispatch.select_sm120_moe_backend(num_tokens=32, num_topk=8, quant_mode='w4a16')` 等于 `'w4a16'`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L204)

<a id="rule-d9686291d885d"></a> `test_w4a16_static_cutover_env_override_is_precision_scoped`。断言要求 `moe_dispatch.select_sm120_moe_backend(num_tokens=33, num_topk=8, quant_mode='nvfp4')` 等于 `'dynamic'`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L235)

<a id="rule-8ca247247d1fa"></a> `test_w4a16_static_cutover_env_override_is_precision_scoped`。断言要求 `moe_dispatch.select_sm120_moe_backend(num_tokens=33, num_topk=8, quant_mode='w4a16')` 等于 `'w4a16'`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L212)

<a id="rule-b29f990cb6488"></a> `test_w4a16_static_tiler_uses_64_when_intermediate_not_128_aligned`。断言要求 `tile_n` 等于 `64`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L118)

<a id="rule-6f687df2997e4"></a> `test_warmpup_llama_sm90`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_jit_warmup.py#L62)

<a id="rule-874d2a34edc21"></a> `test_warp_exclusive_sum`。测试把 `'T'` 轮换为 `[types.uint32, types.uint64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_warp_scan.py#L16)

<a id="rule-b9768c35aa04c"></a> `test_warp_merge_sort`。测试把 `'T'` 轮换为 `[types.int8, types.int16, types.uint32, types.uint64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_warp_merge_sort.py#L15)

<a id="rule-22b34394ef11f"></a> `test_warp_merge_sort`。测试把 `'items_per_thread'` 轮换为 `[1, 3]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_warp_merge_sort.py#L16)

<a id="rule-18b4ae26ebf95"></a> `test_warp_reduction_of_integral_type`。测试把 `'T'` 轮换为 `[types.uint32, types.uint64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_warp_reduce.py#L16)

<a id="rule-ddca3866e1335"></a> `test_warp_sum`。测试把 `'T'` 轮换为 `[types.uint32, types.uint64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_warp_reduce.py#L50)

<a id="rule-4af60982a682f"></a> `test_wrapper_stores_and_passes_source_format`。断言要求 `captured['source_format']` 等于 `'compressed_tensors'`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L458)

<a id="rule-bb0c7d96b64d5"></a> `test_wrapper_stores_and_passes_source_format`。断言要求 `moe.source_format` 等于 `'compressed_tensors'`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L456)

<a id="rule-1b2fba491a24a"></a> `test_wrapper_stores_and_passes_source_format`。断言要求 `output` 对象是 `captured['scatter_output']`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L457)

<a id="rule-cf6eef00bbc32"></a> `test_ws_ss_f16`。断言要求 `rel` 小于 `0.02`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_ptx_umma_ws.py#L564)

<a id="rule-89c350504f4cd"></a> `test_ws_ss_tf32`。断言要求 `rel` 小于 `0.02`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_ptx_umma_ws.py#L543)

<a id="rule-0ae2f41786566"></a> `test_ws_ss_tf32_collector`。断言要求 `rel` 小于 `0.02`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_ptx_umma_ws.py#L583)

<a id="rule-be2614fcf5ef3"></a> `test_xqa`。测试把 `'batch_size'` 轮换为 `[1, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_xqa.py#L147)

<a id="rule-e413a7948bb67"></a> `test_xqa`。测试把 `'enable_pdl'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_xqa.py#L127)

<a id="rule-0b60a98eafa6c"></a> `test_xqa`。测试把 `'fp8_kv_cache,kv_scale,use_fp8_output'` 轮换为 `[(False, 1.0, False), (True, 1.0, False), (True, 1.0, True), (True, 0.5, False), (True, 0.5, True)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_xqa.py#L154)

<a id="rule-939030b0bdff9"></a> `test_xqa`。测试把 `'head_grp_size'` 轮换为 `[8, 16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_xqa.py#L151)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ad8ee0625)
