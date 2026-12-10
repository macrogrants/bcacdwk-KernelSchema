# PORTABLE · 输入与测试条件（65）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-f2737ffd78a34"></a> `test_block_sum_prefix_op`。测试把 `'mode'` 轮换为 `['inclusive', 'exclusive']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_scan.py#L178)

<a id="rule-8fdb3b6b23002"></a> `test_block_sum_prefix_op`。测试把 `'threads_per_block'` 轮换为 `[32, (4, 16), (4, 8, 8)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_scan.py#L176)

<a id="rule-318e93b00b1fa"></a> `test_block_sum_valid`。测试把 `'T'` 轮换为 `[types.uint32, types.uint64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_reduce.py#L422)

<a id="rule-fc79eeaa95d26"></a> `test_block_sum_valid`。测试把 `'algorithm'` 轮换为 `['raking', 'raking_commutative_only', 'warp_reductions']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_reduce.py#L426)

<a id="rule-86f5636d096ff"></a> `test_block_sum_valid`。测试把 `'threads_per_block'` 轮换为 `[32, 64, 128, 256, 512, 1024, (4, 8), (2, 4, 8)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_reduce.py#L423)

<a id="rule-219ad7fd5bffc"></a> `test_blocksparse_qpertoken_perhead_kvpertensor_fp8`。测试把 `'head_dim'` 轮换为 `[128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_blocksparse_qpertoken_perhead_kvpertensor_fp8.py#L115)

<a id="rule-be58c1d4e38ce"></a> `test_blocksparse_qpertoken_perhead_kvpertensor_fp8`。测试把 `'kv_layout'` 轮换为 `['nhd', 'hnd']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_blocksparse_qpertoken_perhead_kvpertensor_fp8.py#L117)

<a id="rule-dca9855b82d82"></a> `test_blocksparse_qpertoken_perhead_kvpertensor_fp8`。测试把 `'num_batch'` 轮换为 `[2]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_blocksparse_qpertoken_perhead_kvpertensor_fp8.py#L112)

<a id="rule-56eb039153891"></a> `test_blocksparse_qpertoken_perhead_kvpertensor_fp8`。测试把 `'num_head_q,num_head_kv'` 轮换为 `[(4, 1)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_blocksparse_qpertoken_perhead_kvpertensor_fp8.py#L114)

<a id="rule-7ec6ebc8d0130"></a> `test_blocksparse_qpertoken_perhead_kvpertensor_fp8`。测试把 `'num_seq'` 轮换为 `[1024, 2048]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_blocksparse_qpertoken_perhead_kvpertensor_fp8.py#L113)

<a id="rule-2441f31bd5736"></a> `test_blocksparse_qpertoken_perhead_kvpertensor_fp8`。测试把 `'skip_ratio'` 轮换为 `[0.0, 0.5]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_blocksparse_qpertoken_perhead_kvpertensor_fp8.py#L116)

<a id="rule-72a238b5dc7c3"></a> `test_bmm_bf16`。测试把 `'b'` 轮换为 `[1, 16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_bmm_bf16.py#L15)

<a id="rule-cc9e28efa33da"></a> `test_bmm_bf16`。测试把 `'backend'` 轮换为 `['cutlass', 'cudnn', 'cutile', 'auto']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_bmm_bf16.py#L20)

<a id="rule-37760b3dd6bb2"></a> `test_bmm_bf16`。测试把 `'k'` 轮换为 `[64, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_bmm_bf16.py#L18)

<a id="rule-a08683981ab6a"></a> `test_bmm_bf16`。测试把 `'m'` 轮换为 `[48, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_bmm_bf16.py#L16)

<a id="rule-6e22e20433921"></a> `test_bmm_bf16`。测试把 `'n'` 轮换为 `[80, 64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_bmm_bf16.py#L17)

<a id="rule-c37b339573d31"></a> `test_bmm_bf16`。测试把 `'res_dtype'` 轮换为 `[torch.bfloat16, torch.float16, torch.float32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_bmm_bf16.py#L19)

<a id="rule-469e97d944999"></a> `test_bmm_bf16_reference_correctness`。测试把 `'shape_kwargs'` 轮换为 `[dict(batch_size=4, M=16, N=1024, K=1024), dict(batch_size=2, M=8, N=1024, K=1024)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_bmm_bf16_reference_correctness.py#L12)

<a id="rule-5f0b9ee5ac0c6"></a> `test_bmm_fp8`。测试把 `'auto_tuning'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_bmm_fp8.py#L18)

<a id="rule-32cff358fefc6"></a> `test_bmm_fp8`。测试把 `'b'` 轮换为 `[1, 16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_bmm_fp8.py#L10)

<a id="rule-89de7a0d082a7"></a> `test_bmm_fp8`。测试把 `'backend'` 轮换为 `['cudnn', 'cublas', 'cutlass', 'auto']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_bmm_fp8.py#L17)

<a id="rule-2088334767e59"></a> `test_bmm_fp8`。测试把 `'input_dtype'` 轮换为 `[torch.float8_e4m3fn, torch.float8_e5m2]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_bmm_fp8.py#L14)

<a id="rule-04bf1a16babaf"></a> `test_bmm_fp8`。测试把 `'k'` 轮换为 `[64, 256, 2688]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_bmm_fp8.py#L13)

<a id="rule-d1c243d89e606"></a> `test_bmm_fp8`。测试把 `'m'` 轮换为 `[1, 48, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_bmm_fp8.py#L11)

<a id="rule-347a83991528c"></a> `test_bmm_fp8`。测试把 `'mat2_dtype'` 轮换为 `[torch.float8_e4m3fn, torch.float8_e5m2]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_bmm_fp8.py#L15)

<a id="rule-51dcedd59e248"></a> `test_bmm_fp8`。测试把 `'n'` 轮换为 `[64, 80, 10304]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_bmm_fp8.py#L12)

<a id="rule-9d6a3e7aaa080"></a> `test_bmm_fp8`。测试把 `'res_dtype'` 轮换为 `[torch.bfloat16, torch.float16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_bmm_fp8.py#L16)

<a id="rule-6c7156f2a7a5c"></a> `test_bmm_fp8_reference_correctness`。测试把 `'shape_kwargs'` 轮换为 `[dict(device='cuda', batch_size=4, M=16, N=1024, K=1024), dict(device='cuda', batch_size=2, M=8, N=1024, K=1024)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_bmm_fp8_reference_correctness.py#L12)

<a id="rule-33414551f34be"></a> `test_bmm_mxfp8`。测试把 `'auto_tuning'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_bmm_mxfp8.py#L18)

<a id="rule-1f3d001e38184"></a> `test_bmm_mxfp8`。测试把 `'b'` 轮换为 `[1, 16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_bmm_mxfp8.py#L10)

<a id="rule-0f2d41b5e2c6c"></a> `test_bmm_mxfp8`。测试把 `'backend'` 轮换为 `['cudnn', 'cutlass']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_bmm_mxfp8.py#L17)

<a id="rule-472608bb717ec"></a> `test_bmm_mxfp8`。测试把 `'input_dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_bmm_mxfp8.py#L14)

<a id="rule-6ebe40efc0e43"></a> `test_bmm_mxfp8`。测试把 `'is_sf_swizzled_layout'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_bmm_mxfp8.py#L15)

<a id="rule-e2d4408338ce5"></a> `test_bmm_mxfp8`。测试把 `'k'` 轮换为 `[128, 256, 512, 1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_bmm_mxfp8.py#L13)

<a id="rule-d9a5792362a38"></a> `test_bmm_mxfp8`。测试把 `'m'` 轮换为 `[128, 256, 512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_bmm_mxfp8.py#L11)

<a id="rule-fe752fda17b15"></a> `test_bmm_mxfp8`。测试把 `'n'` 轮换为 `[128, 256, 512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_bmm_mxfp8.py#L12)

<a id="rule-89a03943cf38b"></a> `test_bmm_mxfp8`。测试把 `'res_dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_bmm_mxfp8.py#L16)

<a id="rule-48065a55786f4"></a> `test_btlm_generation`。测试把 `'model_name'` 轮换为 `['cerebras/btlm-3b-8k-base']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/models/test_btlm.py#L99)

<a id="rule-7e61b71eb85ae"></a> `test_btlm_init`。测试把 `'model_name'` 轮换为 `['cerebras/btlm-3b-8k-base']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/models/test_btlm.py#L205)

<a id="rule-35129a135677b"></a> `test_btlm_optimized`。测试把 `'model_name'` 轮换为 `['cerebras/btlm-3b-8k-base']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/models/test_btlm.py#L29)

<a id="rule-7ea4d2b3a303d"></a> `test_btlm_state_dict`。测试把 `'model_name'` 轮换为 `['cerebras/btlm-3b-8k-base']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/models/test_btlm.py#L15)

<a id="rule-18f5829be9e8d"></a> `test_c_pointers_static_value_works`。断言要求 `len(ptrs)` 等于 `1`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_complex.py#L565)

<a id="rule-e915030e43f80"></a> `test_chain_speculative_sampling`。测试把 `'batch_size'` 轮换为 `[1, 99, 989]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_sampling.py#L769)

<a id="rule-700fe0e49ad64"></a> `test_chain_speculative_sampling`。测试把 `'num_speculate_tokens'` 轮换为 `[1, 3, 5, 7]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_sampling.py#L771)

<a id="rule-b71709fc7dd83"></a> `test_chain_speculative_sampling`。测试把 `'onehot_target'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_sampling.py#L772)

<a id="rule-1da298b41ccef"></a> `test_chain_speculative_sampling`。测试把 `'vocab_size'` 轮换为 `[111, 32000, 128256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_sampling.py#L770)

<a id="rule-c5bb68bd07dd7"></a> `test_chain_speculative_sampling_reference_correctness`。测试把 `'shape_kwargs'` 轮换为 `[dict(batch_size=3, num_speculative=4, vocab_size=128), dict(batch_size=2, num_speculative=3, vocab_size=96)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_chain_speculative_sampling_reference_correctness.py#L11)

<a id="rule-56ec5a74c321f"></a> `test_check_tensor_param_top_k`。测试把 `'batch_size'` 轮换为 `[1, 99, 989]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_sampling.py#L931)

<a id="rule-7cb85b8b5ef42"></a> `test_check_tensor_param_top_k`。测试把 `'k'` 轮换为 `[10, 100, 500]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_sampling.py#L933)

<a id="rule-71c863dfa8bbb"></a> `test_check_tensor_param_top_k`。测试把 `'vocab_size'` 轮换为 `[111, 32000, 128256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_sampling.py#L932)

<a id="rule-cf0677cc9ef11"></a> `test_check_tensor_param_top_p`。测试把 `'batch_size'` 轮换为 `[1, 99, 989]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_sampling.py#L885)

<a id="rule-2a60bfae78a4d"></a> `test_check_tensor_param_top_p`。测试把 `'p'` 轮换为 `[0.1, 0.5, 0.9]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_sampling.py#L887)

<a id="rule-916a8e83914eb"></a> `test_check_tensor_param_top_p`。测试把 `'vocab_size'` 轮换为 `[111, 32000, 128256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_sampling.py#L886)

<a id="rule-fcc1d477d580c"></a> `test_checkpoint_correctness`。测试把 `'checkpoint_every_n_tokens'` 轮换为 `[64, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_prefill_delta_rule.py#L717)

<a id="rule-b275871267601"></a> `test_checkpoint_correctness`。测试把 `'dtype'` 轮换为 `['float16', 'bfloat16']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_prefill_delta_rule.py#L724)

<a id="rule-8c3433bbee831"></a> `test_checkpoint_correctness`。测试把 `'head_size'` 轮换为 `[128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_prefill_delta_rule.py#L718)

<a id="rule-ea595857361c4"></a> `test_checkpoint_correctness`。测试把 `'num_q_heads, num_k_heads, num_v_heads'` 轮换为 `[(4, 1, 1), (2, 2, 4)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_prefill_delta_rule.py#L719)

<a id="rule-b45437dc90731"></a> `test_checkpoint_correctness`。测试把 `'seq_lens'` 轮换为 `[[256], [128, 256, 512]]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_prefill_delta_rule.py#L723)

<a id="rule-73c1072fa57f1"></a> `test_checkpointing_philox_rounding_unbiased`。测试把 `'state_dtype'` 轮换为 `[torch.float16, torch.int8, torch.int16, torch.float8_e4m3fn]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_checkpointing_ssu.py#L3524)

<a id="rule-5ca0bed729a00"></a> `test_checkpointing_ssu_fp8_philox`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_checkpointing_ssu.py#L2601)

<a id="rule-58e76101920fa"></a> `test_checkpointing_ssu_fp8_philox`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_checkpointing_ssu.py#L2603)

<a id="rule-0b855df7c3974"></a> `test_checkpointing_ssu_fp8_philox`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_checkpointing_ssu.py#L2604)

<a id="rule-7ad336b81318a"></a> `test_checkpointing_ssu_fp8_philox`。测试把 `'T'` 轮换为 `[6, 16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_checkpointing_ssu.py#L2612)

<a id="rule-45310d98805eb"></a> `test_checkpointing_ssu_fp8_philox`。测试把 `'nheads,head_dim,d_state,ngroups'` 轮换为 `_CONFIGS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_checkpointing_ssu.py#L2608)

<a id="rule-57c2e9a3fef2a"></a> `test_checkpointing_ssu_fp8_philox`。测试把 `'paged_cache'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_checkpointing_ssu.py#L2609)

<a id="rule-81a299dde54c1"></a> `test_checkpointing_ssu_fp8_philox_unbiased`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_checkpointing_ssu.py#L2745)

<a id="rule-269c84954873b"></a> `test_checkpointing_ssu_fp8_philox_unbiased`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_checkpointing_ssu.py#L2747)

<a id="rule-4f68266ddeb97"></a> `test_checkpointing_ssu_fp8_philox_unbiased`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_checkpointing_ssu.py#L2748)

<a id="rule-6cb57ff2cbae8"></a> `test_checkpointing_ssu_fp8_rn_parity`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_checkpointing_ssu.py#L1387)

<a id="rule-e3bd7de1681f9"></a> `test_checkpointing_ssu_fp8_rn_parity`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_checkpointing_ssu.py#L1389)

<a id="rule-f02e94ebffc81"></a> `test_checkpointing_ssu_fp8_rn_parity`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_checkpointing_ssu.py#L1390)

<a id="rule-a4303dc375686"></a> `test_checkpointing_ssu_fp8_rn_parity`。测试把 `'T'` 轮换为 `[6, 16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_checkpointing_ssu.py#L1398)

<a id="rule-2ec62849e8b3f"></a> `test_checkpointing_ssu_fp8_rn_parity`。测试把 `'nheads,head_dim,d_state,ngroups'` 轮换为 `_CONFIGS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_checkpointing_ssu.py#L1394)

<a id="rule-cb0b4f35c3803"></a> `test_checkpointing_ssu_fp8_rn_parity`。测试把 `'paged_cache'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_checkpointing_ssu.py#L1395)

<a id="rule-ca7a2d9fdad6a"></a> `test_checkpointing_ssu_int8_philox`。测试把 `'T'` 轮换为 `[6, 16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_checkpointing_ssu.py#L2244)

<a id="rule-dbe35086d63b1"></a> `test_checkpointing_ssu_int8_philox`。测试把 `'nheads,head_dim,d_state,ngroups'` 轮换为 `_CONFIGS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_checkpointing_ssu.py#L2240)

<a id="rule-613e5680b5df4"></a> `test_checkpointing_ssu_int8_philox`。测试把 `'paged_cache'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_checkpointing_ssu.py#L2241)

<a id="rule-7610482248e1f"></a> `test_checkpointing_ssu_int8_rn_parity`。测试把 `'T'` 轮换为 `[6, 16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_checkpointing_ssu.py#L1198)

<a id="rule-387e3e6f0c126"></a> `test_checkpointing_ssu_int8_rn_parity`。测试把 `'nheads,head_dim,d_state,ngroups'` 轮换为 `_CONFIGS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_checkpointing_ssu.py#L1194)

<a id="rule-3f7a6b61bb919"></a> `test_checkpointing_ssu_int8_rn_parity`。测试把 `'paged_cache'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_checkpointing_ssu.py#L1195)

<a id="rule-2d90a404c0b55"></a> `test_checkpointing_ssu_max_window_gt_npredicted`。测试把 `'npredicted,max_window'` 轮换为 `[(4, 8), (10, 16)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_checkpointing_ssu.py#L488)

<a id="rule-f5928c024440c"></a> `test_checkpointing_ssu_max_window_gt_npredicted`。测试把 `'paged_cache'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_checkpointing_ssu.py#L478)

<a id="rule-f60eea0dea8fe"></a> `test_checkpointing_ssu_max_window_gt_npredicted`。测试把 `'state_dtype'` 轮换为 `[torch.float16, torch.bfloat16, torch.float32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_checkpointing_ssu.py#L477)

<a id="rule-90bdff1885869"></a> `test_checkpointing_ssu_mixed_checkpoint_batch`。测试把 `'nheads,head_dim,d_state,ngroups'` 轮换为 `_CONFIGS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_checkpointing_ssu.py#L1689)

<a id="rule-d8640cd42571b"></a> `test_checkpointing_ssu_mixed_checkpoint_batch`。测试把 `'paged_cache'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_checkpointing_ssu.py#L1690)

<a id="rule-fd42572963a09"></a> `test_checkpointing_ssu_mixed_checkpoint_batch`。测试把 `'with_philox'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_checkpointing_ssu.py#L1693)

<a id="rule-eaf1d6f32f9e0"></a> `test_checkpointing_ssu_noncontig`。测试把 `'state_dtype'` 轮换为 `[pytest.param(torch.bfloat16, id='bf16'), pytest.param(torch.int8, id='int8')]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_checkpointing_ssu.py#L4312)

<a id="rule-ce0fa4e4a71b7"></a> `test_checkpointing_ssu_noncontig`。测试把 `'varlen'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_checkpointing_ssu.py#L4319)

<a id="rule-ee9ceba1b0291"></a> `test_checkpointing_ssu_philox`。测试把 `'T'` 轮换为 `[6, 16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_checkpointing_ssu.py#L2000)

<a id="rule-f2f3fe119b8d1"></a> `test_checkpointing_ssu_philox`。测试把 `'nheads,head_dim,d_state,ngroups'` 轮换为 `_CONFIGS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_checkpointing_ssu.py#L1996)

<a id="rule-fccaf61a249f5"></a> `test_checkpointing_ssu_philox`。测试把 `'paged_cache'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_checkpointing_ssu.py#L1997)

<a id="rule-774a1aba3fa7a"></a> `test_checkpointing_ssu_philox_no_checkpoint`。测试把 `'nheads,head_dim,d_state,ngroups'` 轮换为 `_CONFIGS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_checkpointing_ssu.py#L709)

<a id="rule-ed8a6eeba125f"></a> `test_checkpointing_ssu_philox_no_checkpoint`。测试把 `'npredicted,max_window'` 轮换为 `[(4, 8)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_checkpointing_ssu.py#L714)

<a id="rule-3f2399fbf615a"></a> `test_checkpointing_ssu_philox_no_checkpoint`。测试把 `'paged_cache'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_checkpointing_ssu.py#L710)

<a id="rule-b4d1a893dbbb3"></a> `test_checkpointing_ssu_philox_with_checkpoint`。测试把 `'npredicted,max_window,prev_k,paged_cache,_cfg_idx'` 轮换为 `[(10, 16, 7, True, 0), (10, 16, 10, False, 1), (14, 16, 14, True, 1), (14, 16, 3, False, 0)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_checkpointing_ssu.py#L947)

<a id="rule-7b1f2b1fae233"></a> `test_checkpointing_ssu_rejects_large_T`。测试把 `'T'` 轮换为 `[27, 32, 55]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_checkpointing_ssu.py#L1938)

<a id="rule-7e55ad13b8b02"></a> `test_checkpointing_ssu_varlen_cuda_vs_triton_checkpoint`。测试把 `'state_dtype'` 轮换为 `_VARLEN_DTYPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_checkpointing_ssu.py#L4258)

<a id="rule-d283fef132ea0"></a> `test_checkpointing_ssu_varlen_cuda_vs_triton_no_checkpoint`。测试把 `'state_dtype'` 轮换为 `_VARLEN_DTYPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_checkpointing_ssu.py#L4239)

<a id="rule-49835d484156c"></a> `test_checkpointing_ssu_varlen_mixed_checkpoint`。测试把 `'state_dtype'` 轮换为 `_VARLEN_DTYPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_checkpointing_ssu.py#L4063)

<a id="rule-bfc35b8abc80c"></a> `test_checkpointing_ssu_varlen_mixed_no_checkpoint`。测试把 `'state_dtype'` 轮换为 `_VARLEN_DTYPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_checkpointing_ssu.py#L4043)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ad8ee0625)
