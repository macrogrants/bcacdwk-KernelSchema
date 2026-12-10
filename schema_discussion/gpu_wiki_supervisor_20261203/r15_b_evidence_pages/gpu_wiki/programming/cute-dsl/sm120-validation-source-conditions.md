# SM120 · 输入与测试条件

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-eb1e62c3d9ed1"></a> `FlashAttentionBackwardSm120.can_implement`。返回 `False` 的分支条件为 `dtype` 不属于 `[cutlass.Float16, cutlass.BFloat16]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm120.py#L33)

<a id="rule-8a7bf7de3cebb"></a> `FlashAttentionBackwardSm120.can_implement`。返回 `False` 的分支条件为 `head_dim % 8` 不等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm120.py#L35)

<a id="rule-db6146aa68d19"></a> `FlashAttentionBackwardSm120.can_implement`。返回 `False` 的分支条件为 `head_dim_v % 8` 不等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm120.py#L37)

<a id="rule-c7b64adb94fab"></a> `FlashAttentionBackwardSm120.can_implement`。返回 `False` 的分支条件为 `n_block_size % 16` 不等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm120.py#L39)

<a id="rule-5ad791d7c460f"></a> `FlashAttentionBackwardSm120.can_implement`。返回 `False` 的分支条件为 `num_threads % 32` 不等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm120.py#L41)

<a id="rule-2b7bb33aeb411"></a> `FlashAttentionBackwardSm120.can_implement`。返回 `False` 的分支条件为 `smem_usage` 大于 `smem_capacity`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm120.py#L54)

<a id="rule-4cac7ccf462aa"></a> `FlashAttentionForwardSm120.can_implement`。返回 `False` 的分支条件为 `dtype` 不属于 `[cutlass.Float16, cutlass.BFloat16]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm120.py#L36)

<a id="rule-4f5bd38a022e1"></a> `FlashAttentionForwardSm120.can_implement`。返回 `False` 的分支条件为 `head_dim % 8` 不等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm120.py#L38)

<a id="rule-58fbf1d16a616"></a> `FlashAttentionForwardSm120.can_implement`。返回 `False` 的分支条件为 `head_dim_v % 8` 不等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm120.py#L40)

<a id="rule-6e2c3e8d6f5b9"></a> `FlashAttentionForwardSm120.can_implement`。返回 `False` 的分支条件为 `num_threads % 32` 不等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm120.py#L44)

<a id="rule-4e19131126133"></a> `FlashAttentionForwardSm120.can_implement`。返回 `False` 的分支条件为 `smem_usage` 大于 `smem_capacity`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm120.py#L56)

<a id="rule-7bda6e1ea8a12"></a> `FlashAttentionForwardSm120.can_implement`。返回 `False` 的分支条件为 `tile_m * 2 % num_threads` 不等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm120.py#L58)

<a id="rule-656e743b95ab6"></a> `FlashAttentionForwardSm120.can_implement`。返回 `False` 的分支条件为 `tile_n % 16` 不等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm120.py#L42)

<a id="rule-0d8af437e80f4"></a> `GemmSm120.__init__`。断言要求 `len(tile_shape_mnk)` 属于 `[2, 3]`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm120.py#L68)

<a id="rule-d3b4a2c50b14b"></a> `GemmSm120.__init__`。断言要求 `self.num_mma_warps % 4` 等于 `0`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm120.py#L83)

<a id="rule-1de9aebf8086c"></a> `GemmSm120.__init__`。分支 `gather_A`。断言要求 `cluster_shape_mnk[1]` 等于 `1`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm120.py#L65)

<a id="rule-6e7cff5445f09"></a> `GemmSm120.__init__`。分支 `gather_A`。断言要求 `self.num_mcast_ctas_a` 等于 `1`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm120.py#L93)

<a id="rule-0075e7a415d6d"></a> `GemmSm120.__init__`。分支 `self.pingpong`。断言要求 `self.is_persistent`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm120.py#L63)

<a id="rule-4cf9c4019cea0"></a> `GemmSm120.__init__`。分支 `self.pingpong`。断言要求 `self.mma_warp_groups` 等于 `2`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm120.py#L86)

<a id="rule-67a201beb61fa"></a> `GemmSm120._setup_tiled_mma`。断言要求 `tile_k % self.mma_inst_mnk[2]` 等于 `0`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm120.py#L150)

<a id="rule-63f40fae1b16c"></a> `GemmSm120._setup_tiled_mma`。断言要求 `tile_k` 大于 `0`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm120.py#L149)

<a id="rule-fc7a7c3510d9c"></a> `GemmSm120.kernel`。分支 `const_expr(self.gather_A)`。断言要求 （`varlen_m`） 或 （`varlen_k`）。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm120.py#L185)

<a id="rule-5d902c436a24c"></a> `test_moe_gemm_mxfp8_nt_groupwise`。测试把 `'is_weight_scale_float'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/grouped_mm/test_cute_sm120_mxfp8.py#L253)

<a id="rule-6956eeb028eb7"></a> `test_moe_gemm_mxfp8_nt_groupwise`。测试把 `'k_gran'` 轮换为 `[32, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/grouped_mm/test_cute_sm120_mxfp8.py#L252)

<a id="rule-cd9a3b9830a43"></a> `test_moe_gemm_mxfp8_nt_groupwise`。测试把 `'n,k'` 轮换为 `[(4096, 7168), (7168, 4096)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/grouped_mm/test_cute_sm120_mxfp8.py#L251)

<a id="rule-a9152744916fb"></a> `test_moe_gemm_mxfp8_nt_groupwise`。测试把 `'num_groups'` 轮换为 `[2, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/grouped_mm/test_cute_sm120_mxfp8.py#L249)

<a id="rule-546589fabaffd"></a> `test_moe_gemm_mxfp8_nt_groupwise`。测试把 `'rows_per_group'` 轮换为 `[1, 8, 64, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/grouped_mm/test_cute_sm120_mxfp8.py#L250)

<a id="rule-ebf443bd3894e"></a> `test_moe_gemm_mxfp8_nt_groupwise_rejects_bad_scale_shape`。测试把 `'bad_scale'` 轮换为 `['a_m', 'a_k', 'b_expert', 'b_n', 'b_k']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/grouped_mm/test_cute_sm120_mxfp8.py#L332)

[返回SM120 专题](layout-and-pipelines.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-dispatch-guide.md#category-261ba1053)
