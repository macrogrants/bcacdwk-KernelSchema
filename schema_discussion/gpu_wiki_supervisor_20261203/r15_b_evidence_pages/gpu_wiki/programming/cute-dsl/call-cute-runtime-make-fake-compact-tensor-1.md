# cute.runtime.make_fake_compact_tensor · 调用时的参数与作用域（1）

为编译构造紧凑布局类型的占位输入，运行时仍须满足该 dtype、shape 和对齐。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-acc093357d44cc"></a> `_compile_block_scaled_gemm`：`ab_cutlass_dtype`，`(sym_m, sym_k)`，`stride_order=(1, 0)`，`assumed_align=ab_assumed_align`。 [gemm_base.py 第 4533 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L4533)

<a id="args-a76403854ed28f"></a> `_compile_block_scaled_gemm`：`ab_cutlass_dtype`，`(sym_n, sym_k)`，`stride_order=(1, 0)`，`assumed_align=ab_assumed_align`。 [gemm_base.py 第 4539 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L4539)

<a id="args-f050261c0acc1d"></a> `_compile_block_scaled_gemm`：`c_cutlass_dtype`，`(sym_m, sym_n)`，`stride_order=(1, 0)`，`assumed_align=16`。 [gemm_base.py 第 4553 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L4553)

<a id="args-cd6ca3e5a85db3"></a> `_compile_block_scaled_gemm`：`c_cutlass_dtype`，`(sym_n, sym_m)`，`stride_order=(0, 1)`，`assumed_align=16`。 [gemm_base.py 第 4546 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L4546)

<a id="args-73e127345d6cdc"></a> `_compile_block_scaled_gemm`：`cutlass.Float32`，`(1,)`，`assumed_align=4`。 [gemm_base.py 第 4562 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L4562)

<a id="args-fb3f62cc6e3fe7"></a> `_compile_mla_kernel`：`cutlass.Float32`，`params_shape`，`stride_order=stride_order`，`assumed_align=16`。 [batch_mla.py 第 324 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_mla.py#L324)

<a id="args-09abb08a4896f7"></a> `_get_compiled_decode_kernel`：`acc_dtype`，`(sym_batch, sym_prediction, num_qo_heads)`，`stride_order=(2, 1, 0)`，`assumed_align=16`。 [batch_decode.py 第 252 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_decode.py#L252)

<a id="args-e2c6843aac0948"></a> `_get_compiled_decode_kernel`：`acc_dtype`，`(sym_kv_splits, sym_batch, sym_prediction, num_qo_heads)`，`stride_order=(3, 2, 1, 0)`，`assumed_align=16`。 [batch_decode.py 第 275 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_decode.py#L275)

<a id="args-201f114bc5da14"></a> `_get_compiled_decode_kernel`：`acc_dtype`，`(sym_kv_splits, sym_batch, sym_prediction, num_qo_heads, head_dim)`，`stride_order=(4, 3, 2, 1, 0)`，`assumed_align=16`。 [batch_decode.py 第 269 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_decode.py#L269)

<a id="args-c7184c16a65511"></a> `_get_compiled_decode_kernel`：`in_dtype`，`(sym_batch, sym_prediction, num_qo_heads, head_dim)`，`stride_order=(3, 2, 1, 0)`，`assumed_align=16`。 [batch_decode.py 第 222 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_decode.py#L222)

<a id="args-c28b7d2853b25a"></a> `_get_compiled_decode_kernel`：`out_dtype`，`(sym_batch, sym_prediction, num_qo_heads, head_dim)`，`stride_order=(3, 2, 1, 0)`，`assumed_align=16`。 [batch_decode.py 第 243 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_decode.py#L243)

<a id="args-f69fab1cbf6d17"></a> `_get_compiled_fused_add_rmsnorm_kernel`：`dtype`，`(H,)`，`assumed_align=16`。 [fused_add_rmsnorm.py 第 918 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L918)

<a id="args-7d92b9d797319a"></a> `_get_compiled_fused_add_rmsnorm_kernel`：`dtype`，`(sym_m, H)`，`stride_order=(1, 0)`，`assumed_align=tensor_align`。 [fused_add_rmsnorm.py 第 902 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L902)

<a id="args-1fc0f6f43ab0aa"></a> `_get_compiled_fused_add_rmsnorm_quant_kernel`：`Float32`，`(1,)`，`assumed_align=4`。 [fused_add_rmsnorm.py 第 988 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L988)

<a id="args-d09e2ea45ad8ab"></a> `_get_compiled_fused_add_rmsnorm_quant_kernel`：`dtype`，`(H,)`，`assumed_align=16`。 [fused_add_rmsnorm.py 第 987 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L987)

<a id="args-7f0be1c76bad21"></a> `_get_compiled_fused_add_rmsnorm_quant_kernel`：`dtype`，`(sym_m, H)`，`stride_order=(1, 0)`，`assumed_align=in_align`。 [fused_add_rmsnorm.py 第 967 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L967)

<a id="args-d34f2dd39c07d5"></a> `_get_compiled_fused_add_rmsnorm_quant_kernel`：`out_dtype`，`(sym_m, H)`，`stride_order=(1, 0)`，`assumed_align=out_align`。 [fused_add_rmsnorm.py 第 964 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L964)

<a id="args-7b3247fb643d5b"></a> `_get_compiled_kernel`：`cutlass.Float32`，`(1,)`，`assumed_align=4`。 [rmsnorm_fp4quant.py 第 728 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/rmsnorm_fp4quant.py#L728)

<a id="args-95f9d6b966d64e"></a> `_get_compiled_kernel`：`cutlass.Uint8`，`(sym_m, hidden_size // 2)`，`stride_order=(1, 0)`，`assumed_align=128`。 [rmsnorm_fp4quant.py 第 702 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/rmsnorm_fp4quant.py#L702)

<a id="args-0bbcb5fcdd6c3f"></a> `_get_compiled_kernel`：`cutlass.Uint8`，`(sym_m, hidden_size // block_size)`，`stride_order=(1, 0)`，`assumed_align=128`。 [rmsnorm_fp4quant.py 第 717 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/rmsnorm_fp4quant.py#L717)

<a id="args-20f2ffc35696de"></a> `_get_compiled_kernel`：`cutlass.Uint8`，`(sym_swizzled_size,)`，`assumed_align=128`。 [rmsnorm_fp4quant.py 第 712 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/rmsnorm_fp4quant.py#L712)

<a id="args-e8c9a9d222bf63"></a> `_get_compiled_kernel`：`cutlass_dtype`，`(hidden_size,)`，`assumed_align=128`。 [rmsnorm_fp4quant.py 第 699 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/rmsnorm_fp4quant.py#L699)

<a id="args-eb124f9a303e61"></a> `_get_compiled_kernel`：`cutlass_dtype`，`(sym_m, hidden_size)`，`stride_order=(1, 0)`，`assumed_align=128`。 [rmsnorm_fp4quant.py 第 696 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/rmsnorm_fp4quant.py#L696)

<a id="args-0d3ca3202235a0"></a> `_get_compiled_kernel.make_fake`：`dtype`，`shape`，`assumed_align=32`，`stride_order=tuple(reversed(range(len(shape))))`。 [recurrent_kda.py 第 1636 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L1636)

<a id="args-63989e692d7d49"></a> `_get_compiled_kernel_mxfp4`：`cutlass.Uint8`，`(sym_m, K // 2)`，`stride_order=(1, 0)`，`assumed_align=16`。 [mxfp4_quantize.py 第 818 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp4_quantize.py#L818)

<a id="args-5a7dbdb061ba1c"></a> `_get_compiled_kernel_mxfp4`：`cutlass.Uint8`，`(sym_scale_size,)`，`assumed_align=16`。 [mxfp4_quantize.py 第 821 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp4_quantize.py#L821)

<a id="args-3ddcdd7ba11c2d"></a> `_get_compiled_kernel_mxfp4`：`cutlass_dtype`，`(sym_m, K)`，`stride_order=(1, 0)`，`assumed_align=16`。 [mxfp4_quantize.py 第 815 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp4_quantize.py#L815)

<a id="args-efae3e5f8cd680"></a> `_get_compiled_kernel_mxfp8_linear`：`cutlass.Uint8`，`(sym_m, K)`，`stride_order=(1, 0)`，`assumed_align=16`。 [mxfp8_quantize.py 第 766 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp8_quantize.py#L766)

<a id="args-1b6eb1d180700e"></a> `_get_compiled_kernel_mxfp8_linear`：`cutlass.Uint8`，`(sym_scale_size,)`，`assumed_align=16`。 [mxfp8_quantize.py 第 770 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp8_quantize.py#L770)

<a id="args-080342fc98975e"></a> `_get_compiled_kernel_mxfp8_linear`：`cutlass_dtype`，`(sym_m, K)`，`stride_order=(1, 0)`，`assumed_align=16`。 [mxfp8_quantize.py 第 763 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp8_quantize.py#L763)

<a id="args-44ec847fbc698a"></a> `_get_compiled_kernel_mxfp8_swizzled`：`cutlass.Uint8`，`(sym_m, K)`，`stride_order=(1, 0)`，`assumed_align=16`。 [mxfp8_quantize.py 第 819 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp8_quantize.py#L819)

<a id="args-5f5c0038a25dae"></a> `_get_compiled_kernel_mxfp8_swizzled`：`cutlass.Uint8`，`(sym_scale_size,)`，`assumed_align=16`。 [mxfp8_quantize.py 第 823 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp8_quantize.py#L823)

<a id="args-4932144a3da0a2"></a> `_get_compiled_kernel_mxfp8_swizzled`：`cutlass_dtype`，`(sym_m, K)`，`stride_order=(1, 0)`，`assumed_align=16`。 [mxfp8_quantize.py 第 816 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp8_quantize.py#L816)

<a id="args-2899b4433ff809"></a> `_get_compiled_kernel_nvfp4`：`cutlass.Float32`，`(1,)`，`assumed_align=4`。 [nvfp4_quantize.py 第 1373 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L1373)

<a id="args-8d1c1397f5d366"></a> `_get_compiled_kernel_nvfp4`：`cutlass.Uint8`，`(sym_m, K // 2)`，`stride_order=(1, 0)`，`assumed_align=16`。 [nvfp4_quantize.py 第 1367 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L1367)

<a id="args-3a00f2eef5397d"></a> `_get_compiled_kernel_nvfp4`：`cutlass.Uint8`，`(sym_scale_size,)`，`assumed_align=16`。 [nvfp4_quantize.py 第 1370 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L1370)

<a id="args-2c7a2d39479693"></a> `_get_compiled_kernel_nvfp4`：`cutlass_dtype`，`(sym_m, K)`，`stride_order=(1, 0)`，`assumed_align=16`。 [nvfp4_quantize.py 第 1364 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L1364)

<a id="args-edb62d0b8593d9"></a> `_get_compiled_kernel_nvfp4_per_token`：`cutlass.Float32`，`(1,)`，`assumed_align=4`。 [nvfp4_quantize.py 第 1457 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L1457)

<a id="args-2adcc702f07f1f"></a> `_get_compiled_kernel_nvfp4_per_token`：`cutlass.Float32`，`(sym_m,)`，`assumed_align=4`。 [nvfp4_quantize.py 第 1454 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L1454)

<a id="args-fbeb4caf65031f"></a> `_get_compiled_kernel_nvfp4_per_token`：`cutlass.Uint8`，`(sym_m, K // 2)`，`stride_order=(1, 0)`，`assumed_align=16`。 [nvfp4_quantize.py 第 1448 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L1448)

<a id="args-14bb8446ff7bfa"></a> `_get_compiled_kernel_nvfp4_per_token`：`cutlass.Uint8`，`(sym_scale_size,)`，`assumed_align=16`。 [nvfp4_quantize.py 第 1451 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L1451)

<a id="args-00eb3280b0b16d"></a> `_get_compiled_kernel_nvfp4_per_token`：`cutlass_dtype`，`(sym_m, K)`，`stride_order=(1, 0)`，`assumed_align=16`。 [nvfp4_quantize.py 第 1445 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L1445)

<a id="args-479f0b1b7367dc"></a> `_get_compiled_kernel_nvfp4_tma`：`cutlass.Float32`，`(1,)`，`assumed_align=4`。 [nvfp4_quantize.py 第 1544 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L1544)

<a id="args-bf6a79e8f1b1bb"></a> `_get_compiled_kernel_nvfp4_tma`：`cutlass.Uint8`，`(sym_m, K // 2)`，`stride_order=(1, 0)`，`assumed_align=16`。 [nvfp4_quantize.py 第 1537 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L1537)

<a id="args-e1a56cbb59255d"></a> `_get_compiled_kernel_nvfp4_tma`：`cutlass.Uint8`，`(sym_scale_size,)`，`assumed_align=16`。 [nvfp4_quantize.py 第 1541 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L1541)

<a id="args-d4a42a47a8d621"></a> `_get_compiled_kernel_nvfp4_tma`：`cutlass_dtype`，`(sym_padded_m, K)`，`stride_order=(1, 0)`，`assumed_align=16`。 [nvfp4_quantize.py 第 1534 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L1534)

<a id="args-fef41ad8b26cca"></a> `_get_compiled_layernorm_kernel`：`gamma_dtype`，`(H,)`，`assumed_align=16`。 [layernorm.py 第 285 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/layernorm.py#L285)

<a id="args-4afa21c80392a3"></a> `_get_compiled_mla_kernel`：`cutlass.Float32`，`(sym_batch, sym_seq_q, sym_heads)`，`stride_order=(2, 1, 0)`，`assumed_align=16`。 [mla_decode.py 第 252 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode.py#L252)

<a id="args-5641267214f762"></a> `_get_compiled_mla_kernel`：`cutlass.Int32`，`(sym_batch, sym_page_count)`，`stride_order=(1, 0)`，`assumed_align=16`。 [mla_decode.py 第 238 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode.py#L238)

<a id="args-4b1795fa17c46f"></a> `_get_compiled_mla_kernel`：`cutlass.Int32`，`(sym_batch,)`，`assumed_align=16`。 [mla_decode.py 第 269 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode.py#L269)

<a id="args-726800a7cf350c"></a> `_get_compiled_mla_kernel`：`cutlass.Int8`，`(sym_workspace_size,)`，`assumed_align=32`。 [mla_decode.py 第 263 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode.py#L263)

<a id="args-87bfc08b3c994c"></a> `_get_compiled_mla_kernel`：`cutlass_out_dtype`，`(sym_batch, sym_seq_q, sym_heads, sym_latent)`，`stride_order=(3, 2, 1, 0)`，`assumed_align=16`。 [mla_decode.py 第 245 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode.py#L245)

<a id="args-839024861648a7"></a> `_get_compiled_paged_decode_kernel`：`Int32`，`(sym_batch,)`，`assumed_align=16`。 [batch_decode.py 第 367 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_decode.py#L367)

<a id="args-0e2da22d8cea03"></a> `_get_compiled_paged_decode_kernel`：`Int32`，`(sym_total_logical_pages,)`，`assumed_align=16`。 [batch_decode.py 第 373 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_decode.py#L373)

<a id="args-e69ced4902062f"></a> `_get_compiled_paged_decode_kernel`：`acc_dtype`，`(sym_batch, sym_prediction, num_qo_heads)`，`stride_order=(2, 1, 0)`，`assumed_align=16`。 [batch_decode.py 第 410 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_decode.py#L410)

<a id="args-8de0f400af49b5"></a> `_get_compiled_paged_decode_kernel`：`acc_dtype`，`(sym_kv_splits, sym_batch, sym_prediction, num_qo_heads)`，`stride_order=(3, 2, 1, 0)`，`assumed_align=16`。 [batch_decode.py 第 433 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_decode.py#L433)

<a id="args-d22d560ff5e1ff"></a> `_get_compiled_paged_decode_kernel`：`acc_dtype`，`(sym_kv_splits, sym_batch, sym_prediction, num_qo_heads, head_dim)`，`stride_order=(4, 3, 2, 1, 0)`，`assumed_align=16`。 [batch_decode.py 第 427 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_decode.py#L427)

<a id="args-d086b3c4c64edf"></a> `_get_compiled_paged_decode_kernel`：`in_dtype`，`(sym_batch, sym_prediction, num_qo_heads, head_dim)`，`stride_order=(3, 2, 1, 0)`，`assumed_align=16`。 [batch_decode.py 第 395 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_decode.py#L395)

<a id="args-1cf10831014a34"></a> `_get_compiled_paged_decode_kernel`：`out_dtype`，`(sym_batch, sym_prediction, num_qo_heads, head_dim)`，`stride_order=(3, 2, 1, 0)`，`assumed_align=16`。 [batch_decode.py 第 401 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_decode.py#L401)

<a id="args-25f15687e5a11d"></a> `_get_compiled_prefill_kernel`：`Int32`，`(sym_batch_p1,)`，`assumed_align=16`。 [batch_prefill.py 第 108 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_prefill.py#L108)

<a id="args-e162bc2e45db10"></a> `_get_compiled_prefill_kernel`：`cutlass.Float32`，`params_shape`，`stride_order=stride_order`，`assumed_align=16`。 [batch_prefill.py 第 123 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_prefill.py#L123)

<a id="args-c9edf518f926fd"></a> `_get_compiled_prefill_kernel`：`in_dtype`，`(sym_s_k, num_kv_heads, head_dim)`，`stride_order=(2, 1, 0)`，`assumed_align=16`。 [batch_prefill.py 第 90 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_prefill.py#L90)

<a id="args-c46ec487c692c0"></a> `_get_compiled_prefill_kernel`：`in_dtype`，`(sym_s_q, num_qo_heads, head_dim)`，`stride_order=(2, 1, 0)`，`assumed_align=16`。 [batch_prefill.py 第 84 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_prefill.py#L84)

<a id="args-c11e121b6d1277"></a> `_get_compiled_prefill_kernel`：`out_dtype`，`(sym_s_q, num_qo_heads, head_dim)`，`stride_order=(2, 1, 0)`，`assumed_align=16`。 [batch_prefill.py 第 102 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_prefill.py#L102)

<a id="args-c4378326765fc7"></a> `_get_compiled_qk_rmsnorm_kernel`：`dtype`，`(head_dim,)`，`assumed_align=16`。 [rmsnorm.py 第 1194 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L1194)

[返回cute.runtime.make_fake_compact_tensor 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
