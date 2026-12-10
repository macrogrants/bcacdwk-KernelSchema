# cute.runtime.make_fake_compact_tensor · 调用时的参数与作用域（3）

为编译构造紧凑布局类型的占位输入，运行时仍须满足该 dtype、shape 和对齐。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-a605579e8e5400"></a> `compile_w4a16_fused_moe`：`cutlass.Float32`，`(max(hidden_size * max_m_blocks * moe_block_size, 4 * 256 * moe_block_size * 256),)`，`assumed_align=16`。 [moe_w4a16_kernel.py 第 3421 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L3421)

<a id="args-6180a452d09c21"></a> `compile_w4a16_fused_moe`：`cutlass.Float32`，`(num_experts,)`，`assumed_align=16`。 [moe_w4a16_kernel.py 第 3381 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L3381)

<a id="args-a7988c79a43e3a"></a> `compile_w4a16_fused_moe`：`cutlass.Float32`，`(size_m * top_k,)`，`assumed_align=4`。 [moe_w4a16_kernel.py 第 3406 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L3406)

<a id="args-36b01f87350875"></a> `compile_w4a16_fused_moe`：`cutlass.Int32`，`(1,)`，`assumed_align=4`。 [moe_w4a16_kernel.py 第 3401 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L3401)

<a id="args-7947211aef94be"></a> `compile_w4a16_fused_moe`：`cutlass.Int32`，`(4 * 256 + 2,)`，`assumed_align=16`。 [moe_w4a16_kernel.py 第 3431 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L3431)

<a id="args-6fa3dc2cf57e55"></a> `compile_w4a16_fused_moe`：`cutlass.Int32`，`(max_m_blocks * moe_block_size,)`，`assumed_align=16`。 [moe_w4a16_kernel.py 第 3391 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L3391)

<a id="args-c04a1b783c3ccb"></a> `compile_w4a16_fused_moe`：`cutlass.Int32`，`(max_m_blocks,)`，`assumed_align=16`。 [moe_w4a16_kernel.py 第 3396 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L3396)

<a id="args-f4e43f1a128e15"></a> `compile_w4a16_fused_moe`：`cutlass.Int32`，`(num_experts * (hidden_size // 16) * (fc1_cols // 16 * 32),)`，`assumed_align=16`。 [moe_w4a16_kernel.py 第 3346 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L3346)

<a id="args-48b563dc672dfd"></a> `compile_w4a16_fused_moe`：`cutlass.Int32`，`(num_experts * (hidden_size // 16) * (fc1_cols // 4),)`，`assumed_align=16`。 [moe_w4a16_kernel.py 第 3371 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L3371)

<a id="args-cdf7c948932356"></a> `compile_w4a16_fused_moe`：`cutlass.Int32`，`(num_experts * (intermediate_size // 16) * (hidden_size // 16 * 32),)`，`assumed_align=16`。 [moe_w4a16_kernel.py 第 3351 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L3351)

<a id="args-8a22c488742832"></a> `compile_w4a16_fused_moe`：`cutlass.Int32`，`(num_experts * (intermediate_size // 16) * (hidden_size // 4),)`，`assumed_align=16`。 [moe_w4a16_kernel.py 第 3376 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L3376)

<a id="args-24f3ec76061fd4"></a> `compile_w4a16_fused_moe`：`cutlass_dtype`，`(routed_rows * fc1_cols,)`，`assumed_align=16`。 [moe_w4a16_kernel.py 第 3356 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L3356)

<a id="args-e93ffdb816c5f8"></a> `compile_w4a16_fused_moe`：`cutlass_dtype`，`(routed_rows * hidden_size,)`，`assumed_align=16`。 [moe_w4a16_kernel.py 第 3366 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L3366)

<a id="args-971a035848cb38"></a> `compile_w4a16_fused_moe`：`cutlass_dtype`，`(routed_rows * intermediate_size,)`，`assumed_align=16`。 [moe_w4a16_kernel.py 第 3361 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L3361)

<a id="args-863239541eec13"></a> `compile_w4a16_fused_moe`：`cutlass_dtype`，`(size_m * hidden_size,)`，`assumed_align=16`。 [moe_w4a16_kernel.py 第 3341 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L3341)

<a id="args-9d50dd0ef00d57"></a> `compile_w4a16_gemm`：`cutlass.Float32`，`(max(size_n * max_m_blocks * moe_block_size, 4 * 256 * moe_block_size * 256),)`，`assumed_align=16`。 [moe_w4a16_kernel.py 第 3191 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L3191)

<a id="args-38f27b3de7414f"></a> `compile_w4a16_gemm`：`cutlass.Float32`，`(num_experts,)`，`assumed_align=16`。 [moe_w4a16_kernel.py 第 3166 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L3166)

<a id="args-959016329b414c"></a> `compile_w4a16_gemm`：`cutlass.Float32`，`(size_m * top_k,)`，`assumed_align=4`。 [moe_w4a16_kernel.py 第 3186 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L3186)

<a id="args-45ff8f3af9f85f"></a> `compile_w4a16_gemm`：`cutlass.Int32`，`(1,)`，`assumed_align=4`。 [moe_w4a16_kernel.py 第 3181 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L3181)

<a id="args-1b89fbd323c258"></a> `compile_w4a16_gemm`：`cutlass.Int32`，`(4 * 256,)`，`assumed_align=16`。 [moe_w4a16_kernel.py 第 3201 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L3201)

<a id="args-af84dfa88c643c"></a> `compile_w4a16_gemm`：`cutlass.Int32`，`(max_m_blocks * moe_block_size,)`，`assumed_align=16`。 [moe_w4a16_kernel.py 第 3171 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L3171)

<a id="args-2fef9de31356a8"></a> `compile_w4a16_gemm`：`cutlass.Int32`，`(max_m_blocks,)`，`assumed_align=16`。 [moe_w4a16_kernel.py 第 3176 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L3176)

<a id="args-a38028840ae0d6"></a> `compile_w4a16_gemm`：`cutlass.Int32`，`(num_experts * (size_k // 16) * (size_n // 16 * 32),)`，`assumed_align=16`。 [moe_w4a16_kernel.py 第 3151 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L3151)

<a id="args-ab746382620b92"></a> `compile_w4a16_gemm`：`cutlass.Int32`，`(num_experts * (size_k // 16) * (size_n // 4),)`，`assumed_align=16`。 [moe_w4a16_kernel.py 第 3161 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L3161)

<a id="args-234c6c9d8d612c"></a> `compile_w4a16_gemm`：`cutlass_dtype`，`(size_m * size_k,)`，`assumed_align=16`。 [moe_w4a16_kernel.py 第 3146 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L3146)

<a id="args-38d0991201746d"></a> `compile_w4a16_gemm`：`cutlass_dtype`，`(size_m * top_k * size_n,)`，`assumed_align=16`。 [moe_w4a16_kernel.py 第 3156 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L3156)

<a id="args-6dce4a4046fa48"></a> `compile_w4a16_topk_sum`：`cutlass_dtype`，`(m * hidden_size,)`，`assumed_align=16`。 [moe_w4a16_kernel.py 第 3576 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L3576)

<a id="args-49d5c7d62807c2"></a> `compile_w4a16_topk_sum`：`cutlass_dtype`，`(m * topk * hidden_size,)`，`assumed_align=16`。 [moe_w4a16_kernel.py 第 3571 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L3571)

[返回cute.runtime.make_fake_compact_tensor 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
