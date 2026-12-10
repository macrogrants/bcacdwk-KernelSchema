# cute.runtime.make_fake_compact_tensor · 调用时的参数与作用域（2）

为编译构造紧凑布局类型的占位输入，运行时仍须满足该 dtype、shape 和对齐。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-49775c5df5d143"></a> `_get_compiled_rmsnorm_kernel`：`dtype`，`(H,)`，`assumed_align=16`。 [rmsnorm.py 第 1144 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L1144)

<a id="args-b4a5d2a5e52490"></a> `_get_compiled_rmsnorm_kernel`：`dtype`，`(sym_m, H)`，`stride_order=(1, 0)`，`assumed_align=tensor_align`。 [rmsnorm.py 第 1128 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L1128)

<a id="args-4eb70e692c3fee"></a> `_get_compiled_rmsnorm_quant_kernel`：`Float32`，`(1,)`，`assumed_align=4`。 [rmsnorm.py 第 1258 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L1258)

<a id="args-1c5c7d818748aa"></a> `_get_compiled_rmsnorm_quant_kernel`：`dtype`，`(H,)`，`assumed_align=16`。 [rmsnorm.py 第 1257 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L1257)

<a id="args-109e274c933ae2"></a> `_get_compiled_rmsnorm_quant_kernel`：`dtype`，`(sym_m, H)`，`stride_order=(1, 0)`，`assumed_align=in_align`。 [rmsnorm.py 第 1241 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L1241)

<a id="args-c6c28b839a9f25"></a> `_get_compiled_rmsnorm_quant_kernel`：`out_dtype`，`(sym_m, H)`，`stride_order=(1, 0)`，`assumed_align=out_align`。 [rmsnorm.py 第 1244 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L1244)

<a id="args-866737f1d8dc26"></a> `_get_compiled_ssd_kernel`：`cumsum_dtype`，`(L, sym_C, sym_EH, sym_B)`，`stride_order=(0, 1, 2, 3)`，`assumed_align=16`。 [ssd_combined.py 第 108 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_combined.py#L108)

<a id="args-3bfd4167b5312f"></a> `_get_compiled_ssd_kernel`：`cutlass.Int32`，`(sym_nlc,)`，`assumed_align=4`。 [ssd_combined.py 第 205 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_combined.py#L205)

<a id="args-86f119786a7fd6"></a> `_get_compiled_ssd_kernel`：`cutlass.Int32`，`(sym_nsp1,)`，`assumed_align=4`。 [ssd_combined.py 第 216 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_combined.py#L216)

<a id="args-9874f49f5539f2"></a> `_get_compiled_ssd_kernel`：`io_dtype`，`(D, L, sym_C, sym_EH, sym_B)`，`stride_order=(0, 2, 3, 1, 4)`，`assumed_align=16`。 [ssd_combined.py 第 100 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_combined.py#L100)

<a id="args-b6237e54e6323c"></a> `_get_compiled_ssd_kernel`：`io_dtype`，`(L, D, sym_C, sym_EH, sym_B)`，`stride_order=(0, 2, 1, 3, 4)`，`assumed_align=16`。 [ssd_combined.py 第 140 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_combined.py#L140)

<a id="args-47fb7175513b6d"></a> `_get_compiled_ssd_kernel`：`io_dtype`，`(L, N, sym_C, sym_G, sym_B)`，`stride_order=(2, 0, 3, 1, 4)`，`assumed_align=16`。 [ssd_combined.py 第 124 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_combined.py#L124)

<a id="args-fcf3df25027d32"></a> `_get_compiled_ssd_kernel`：`io_dtype`，`(L, sym_C, sym_EH, sym_B)`，`stride_order=(0, 1, 2, 3)`，`assumed_align=16`。 [ssd_combined.py 第 116 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_combined.py#L116)

<a id="args-ca8896803dcd9b"></a> `_get_compiled_ssd_kernel`：`io_dtype`，`(d_dim, sym_EH)`，`stride_order=(0, 1)`，`assumed_align=16`。 [ssd_combined.py 第 173 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_combined.py#L173)

<a id="args-f93bf25e65ac3a"></a> `_get_compiled_ssd_kernel`：`seq_idx_dtype`，`(sym_batch_dim, sym_seqlen)`，`stride_order=(1, 0)`，`assumed_align=4`。 [ssd_combined.py 第 198 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_combined.py#L198)

<a id="args-a9876ebbfc8733"></a> `_get_compiled_ssd_kernel`：`state_dtype`，`(N, D, sym_EH, sym_state_B)`，`stride_order=(0, 1, 2, 3)`，`assumed_align=16`。 [ssd_combined.py 第 154 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_combined.py#L154)

<a id="args-ecfa574899b0c5"></a> `_get_compiled_vtile_kernel.make_fake`：`dtype`，`shape`，`assumed_align=32`，`stride_order=tuple(reversed(range(len(shape))))`。 [recurrent_kda.py 第 1723 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L1723)

<a id="args-1ac34aec7461af"></a> `_get_compiled_vtile_spec_decode_d128_kernel.make_fake`：`dtype`，`shape`，`assumed_align=32`，`stride_order=tuple(reversed(range(len(shape))))`。 [recurrent_kda.py 第 1799 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L1799)

<a id="args-b44c0c36dfb223"></a> `_get_cute_dsl_bf16_fp4_gemm`：`a_cutlass_dtype`，`(sym_m, sym_k)`，`stride_order=(1, 0)`，`assumed_align=16`。 [gemm_bf16_fp4_cute_dsl.py 第 132 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_bf16_fp4_cute_dsl.py#L132)

<a id="args-5c85a75240cbdc"></a> `_get_cute_dsl_bf16_fp4_gemm`：`c_cutlass_dtype`，`(sym_m, sym_n)`，`stride_order=(1, 0)`，`assumed_align=16`。 [gemm_bf16_fp4_cute_dsl.py 第 144 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_bf16_fp4_cute_dsl.py#L144)

<a id="args-1ab78f5407ef1b"></a> `_get_cute_dsl_bf16_fp4_gemm`：`cutlass.Float32`，`(1,)`，`assumed_align=4`。 [gemm_bf16_fp4_cute_dsl.py 第 147 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_bf16_fp4_cute_dsl.py#L147)

<a id="args-54e563dd7ee059"></a> `_get_cute_dsl_bf16_fp4_gemm`：`cutlass.Int32`，`(sym_k_tiles, sym_n_packed)`，`stride_order=(1, 0)`，`assumed_align=16`。 [gemm_bf16_fp4_cute_dsl.py 第 135 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_bf16_fp4_cute_dsl.py#L135)

<a id="args-acaea5448f78df"></a> `_get_cute_dsl_bf16_fp4_gemm`：`cutlass.Uint8`，`(sym_k_tiles, sym_n)`，`stride_order=(1, 0)`，`assumed_align=16`。 [gemm_bf16_fp4_cute_dsl.py 第 141 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_bf16_fp4_cute_dsl.py#L141)

<a id="args-900a7e6ad7da87"></a> `_get_dynamic_kernel`：`alpha_dtype`，`(E,)`，`assumed_align=16`。 [moe_dispatch.py 第 1665 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L1665)

<a id="args-e20424373692df"></a> `_get_dynamic_kernel`：`cutlass.Int32`，`(1,)`，`assumed_align=4`。 [moe_dispatch.py 第 1598 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L1598)

<a id="args-5c8d12d83f9377"></a> `_get_dynamic_kernel`：`cutlass.Int32`，`(E + 1,)`，`assumed_align=4`。 [moe_dispatch.py 第 1662 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L1662)

<a id="args-4b02dbb2e0748b"></a> `_get_dynamic_kernel`：`cutlass.Int32`，`(E,)`，`assumed_align=4`。 [moe_dispatch.py 第 1656 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L1656)

<a id="args-c005f8e71e8c32"></a> `_get_dynamic_kernel`：`weight_dtype`，`(k, n, E)`，`stride_order=(1, 0, 2)`，`assumed_align=16`。 [moe_dispatch.py 第 1649 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L1649)

<a id="args-d7242274d6a0cf"></a> `_get_dynamic_kernel`：`weight_dtype`，`(w1_rows, k, E)`，`stride_order=(1, 0, 2)`，`assumed_align=16`。 [moe_dispatch.py 第 1642 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L1642)

<a id="args-5fb1b8c7b7acfc"></a> `_get_micro_kernel`：`a_dtype`，`(m, k)`，`stride_order=(1, 0)`，`assumed_align=16`。 [moe_dispatch.py 第 801 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L801)

<a id="args-022364498f5310"></a> `_get_micro_kernel`：`ab_dtype`，`(k, n, weight_E)`，`stride_order=(1, 0, 2)`，`assumed_align=16`。 [moe_dispatch.py 第 855 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L855)

<a id="args-01805117fdd429"></a> `_get_micro_kernel`：`ab_dtype`，`(max_rows, k, state_E)`，`stride_order=(1, 0, 2)`，`assumed_align=16`。 [moe_dispatch.py 第 821 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L821)

<a id="args-9a2750c3f12384"></a> `_get_micro_kernel`：`ab_dtype`，`(w1_rows, k, weight_E)`，`stride_order=(1, 0, 2)`，`assumed_align=16`。 [moe_dispatch.py 第 848 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L848)

<a id="args-ce5f6410130b15"></a> `_get_micro_kernel`：`alpha_dtype`，`(state_E, max_rows)`，`stride_order=(1, 0)`，`assumed_align=16`。 [moe_dispatch.py 第 914 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L914)

<a id="args-2db61fd21889ba"></a> `_get_micro_kernel`：`alpha_dtype`，`(weight_E,)`，`assumed_align=16`。 [moe_dispatch.py 第 882 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L882)

<a id="args-52163e7792a8a9"></a> `_get_micro_kernel`：`cutlass.Float32`，`(m * num_topk,)`，`assumed_align=4`。 [moe_dispatch.py 第 816 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L816)

<a id="args-07f0370c9a515a"></a> `_get_micro_kernel`：`cutlass.Int32`，`(1,)`，`assumed_align=4`。 [moe_dispatch.py 第 838 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L838)

<a id="args-c96e2b31bb1225"></a> `_get_micro_kernel`：`cutlass.Int32`，`(state_E, max_rows)`，`stride_order=(1, 0)`，`assumed_align=4`。 [moe_dispatch.py 第 908 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L908)

<a id="args-0747a2d7da5cac"></a> `_get_micro_kernel`：`cutlass.Int32`，`(state_E,)`，`assumed_align=4`。 [moe_dispatch.py 第 862 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L862)

<a id="args-79198ae4bab070"></a> `_get_micro_kernel`：`cutlass.Int32`，`(weight_E,)`，`assumed_align=4`。 [moe_dispatch.py 第 877 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L877)

<a id="args-32b81be49c0e71"></a> `_get_micro_kernel`：`cutlass.Uint8`，`(state_E * max_rows * (k // 2),)`，`assumed_align=16`。 [moe_dispatch.py 第 828 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L828)

<a id="args-bd7bb0f8ed43c6"></a> `_get_micro_kernel`：`cutlass.Uint8`，`(state_E * rows_pad_k * cols_pad_k,)`，`assumed_align=16`。 [moe_dispatch.py 第 833 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L833)

<a id="args-723a6e662dcb71"></a> `_get_micro_kernel`：`topk_ids_cutlass_dtype`，`(m * num_topk,)`，`assumed_align=topk_ids_align`。 [moe_dispatch.py 第 811 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L811)

<a id="args-b1dd9f13a9898d"></a> `_get_static_kernel`：`a_dtype`，`(m, k)`，`stride_order=(1, 0)`，`assumed_align=16`。 [moe_dispatch.py 第 565 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L565)

<a id="args-c0bdb596ea8ad0"></a> `_get_static_kernel`：`ab_dtype`，`(max_rows, k, state_E)`，`stride_order=(1, 0, 2)`，`assumed_align=16`。 [moe_dispatch.py 第 585 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L585)

<a id="args-681e3486a0dbc4"></a> `_get_static_kernel`：`alpha_dtype`，`(state_E, max_rows)`，`stride_order=(1, 0)`，`assumed_align=16`。 [moe_dispatch.py 第 678 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L678)

<a id="args-ae186640d7374f"></a> `_get_static_kernel`：`alpha_dtype`，`(weight_E,)`，`assumed_align=16`。 [moe_dispatch.py 第 646 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L646)

<a id="args-2e1eaeb1ec31f4"></a> `_get_static_kernel`：`cutlass.Float32`，`(m * num_topk,)`，`assumed_align=4`。 [moe_dispatch.py 第 580 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L580)

<a id="args-c44c660191bf12"></a> `_get_static_kernel`：`cutlass.Int32`，`(1,)`，`assumed_align=4`。 [moe_dispatch.py 第 602 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L602)

<a id="args-5f8dc9c9390515"></a> `_get_static_kernel`：`cutlass.Int32`，`(state_E, max_rows)`，`stride_order=(1, 0)`，`assumed_align=4`。 [moe_dispatch.py 第 672 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L672)

<a id="args-ce750f55e80dbc"></a> `_get_static_kernel`：`cutlass.Int32`，`(state_E,)`，`assumed_align=4`。 [moe_dispatch.py 第 626 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L626)

<a id="args-a3f482d8586564"></a> `_get_static_kernel`：`cutlass.Int32`，`(weight_E,)`，`assumed_align=4`。 [moe_dispatch.py 第 641 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L641)

<a id="args-c2e240def91c80"></a> `_get_static_kernel`：`cutlass.Uint8`，`(state_E * max_rows * (k // 2),)`，`assumed_align=16`。 [moe_dispatch.py 第 592 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L592)

<a id="args-e686043270916f"></a> `_get_static_kernel`：`cutlass.Uint8`，`(state_E * rows_pad_k * cols_pad_k,)`，`assumed_align=16`。 [moe_dispatch.py 第 597 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L597)

<a id="args-27d247e0a7f027"></a> `_get_static_kernel`：`topk_ids_cutlass_dtype`，`(m * num_topk,)`，`assumed_align=topk_ids_align`。 [moe_dispatch.py 第 575 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L575)

<a id="args-4c2a6d989b4eca"></a> `_get_static_kernel`：`weight_dtype`，`(k, n, weight_E)`，`stride_order=(1, 0, 2)`，`assumed_align=16`。 [moe_dispatch.py 第 619 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L619)

<a id="args-6cdeb046edf400"></a> `_get_static_kernel`：`weight_dtype`，`(w1_rows, k, weight_E)`，`stride_order=(1, 0, 2)`，`assumed_align=16`。 [moe_dispatch.py 第 612 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L612)

<a id="args-a8905190413a11"></a> `_make_mla_fake_tensors`：`cutlass.Float32`，`(sym_batch, sym_seq_q, sym_heads)`，`stride_order=(2, 1, 0)`，`assumed_align=16`。 [batch_mla.py 第 165 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_mla.py#L165)

<a id="args-de6d9c9e6d2c03"></a> `_make_mla_fake_tensors`：`cutlass.Int32`，`(sym_batch, sym_page_count)`，`stride_order=(1, 0)`，`assumed_align=16`。 [batch_mla.py 第 153 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_mla.py#L153)

<a id="args-2a9fdc7946afc2"></a> `_make_mla_fake_tensors`：`cutlass.Int32`，`(sym_batch,)`，`assumed_align=16`。 [batch_mla.py 第 179 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_mla.py#L179)

<a id="args-563ed89eb949ff"></a> `_make_mla_fake_tensors`：`cutlass.Int8`，`(sym_workspace_size,)`，`assumed_align=32`。 [batch_mla.py 第 174 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_mla.py#L174)

<a id="args-89cc697b151016"></a> `_make_mla_fake_tensors`：`cutlass_out_dtype`，`(sym_batch, sym_seq_q, sym_heads, sym_latent)`，`stride_order=(3, 2, 1, 0)`，`assumed_align=16`。 [batch_mla.py 第 159 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_mla.py#L159)

<a id="args-7f5871d2237bbc"></a> `compile_w4a16_activation`：`cutlass_dtype`，`(rows * intermediate_size,)`，`assumed_align=16`。 [moe_w4a16_kernel.py 第 3527 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L3527)

<a id="args-50bccde40880fb"></a> `compile_w4a16_activation`：`cutlass_dtype`，`(rows * w13_shards * intermediate_size,)`，`assumed_align=16`。 [moe_w4a16_kernel.py 第 3522 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L3522)

<a id="args-b3c24c5605d446"></a> `compile_w4a16_fused_moe`：`cutlass.Float32`，`(max(fc1_cols * max_m_blocks * moe_block_size, 4 * 256 * moe_block_size * 256),)`，`assumed_align=16`。 [moe_w4a16_kernel.py 第 3411 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L3411)

[返回cute.runtime.make_fake_compact_tensor 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
