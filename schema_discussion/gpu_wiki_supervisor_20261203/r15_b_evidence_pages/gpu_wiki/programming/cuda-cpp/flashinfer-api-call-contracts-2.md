# flashinfer · 按真实参数检查库调用（2）

在固定调用者或测试中识别模板实参、参与者和数据对象，再选用相同的底层 API。

<a id="api-04bbbd5986897"></a> **`MoeGemmRunner`**。为 MoE 选择分组矩阵乘路径，expert 归属和每组有效行数仍由原输入决定。模板选择 `__nv_fp8_e4m3`, `__nv_fp4_e2m1`, `half`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/moe_gemm_kernels_fp8_fp4.cu#L21)

<a id="api-a10f7f3857c07"></a> **`MoeGemmRunner`**。为 MoE 选择分组矩阵乘路径，expert 归属和每组有效行数仍由原输入决定。模板选择 `__nv_fp8_e4m3`, `__nv_fp8_e4m3`, `__nv_bfloat16`, `__nv_bfloat16`, `true`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/moe_gemm_kernels_fp8_fp8.cu#L25)

<a id="api-0285b4d204b87"></a> **`MoeGemmRunner`**。为 MoE 选择分组矩阵乘路径，expert 归属和每组有效行数仍由原输入决定。模板选择 `__nv_fp8_e4m3`, `__nv_fp8_e4m3`, `__nv_bfloat16`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/moe_gemm_kernels_fp8_fp8.cu#L24)

<a id="api-8e3303c6bf0c7"></a> **`MoeGemmRunner`**。为 MoE 选择分组矩阵乘路径，expert 归属和每组有效行数仍由原输入决定。模板选择 `__nv_fp8_e4m3`, `__nv_fp8_e4m3`, `half`, `half`, `true`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/moe_gemm_kernels_fp8_fp8.cu#L22)

<a id="api-b7f6ea8985db8"></a> **`MoeGemmRunner`**。为 MoE 选择分组矩阵乘路径，expert 归属和每组有效行数仍由原输入决定。模板选择 `__nv_fp8_e4m3`, `__nv_fp8_e4m3`, `half`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/moe_gemm_kernels_fp8_fp8.cu#L21)

<a id="api-9860d17078e73"></a> **`MoeGemmRunner`**。为 MoE 选择分组矩阵乘路径，expert 归属和每组有效行数仍由原输入决定。模板选择 `__nv_fp8_e4m3`, `cutlass::uint4b_t`, `__nv_bfloat16`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/moe_gemm_kernels_fp8_uint4.cu#L23)

<a id="api-04ab2231d26c2"></a> **`MoeGemmRunner`**。为 MoE 选择分组矩阵乘路径，expert 归属和每组有效行数仍由原输入决定。模板选择 `__nv_fp8_e4m3`, `cutlass::uint4b_t`, `half`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/moe_gemm_kernels_fp8_uint4.cu#L21)

<a id="api-4d4776ec5ae49"></a> **`MoeGemmRunner`**。为 MoE 选择分组矩阵乘路径，expert 归属和每组有效行数仍由原输入决定。模板选择 `float`, `float`, `float`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/moe_gemm_kernels_fp32_fp32.cu#L20)

<a id="api-3b97354eeb999"></a> **`MoeGemmRunner`**。为 MoE 选择分组矩阵乘路径，expert 归属和每组有效行数仍由原输入决定。模板选择 `half`, `__nv_fp4_e2m1`, `half`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/moe_gemm_kernels_fp16_fp4.cu#L21)

<a id="api-cde903d4f8be4"></a> **`MoeGemmRunner`**。为 MoE 选择分组矩阵乘路径，expert 归属和每组有效行数仍由原输入决定。模板选择 `half`, `cutlass::uint4b_t`, `half`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/moe_gemm_kernels_fp16_uint4.cu#L20)

<a id="api-1777cfcd4e491"></a> **`MoeGemmRunner`**。为 MoE 选择分组矩阵乘路径，expert 归属和每组有效行数仍由原输入决定。模板选择 `half`, `half`, `half`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/moe_gemm_kernels_fp16_fp16.cu#L20)

<a id="api-cb569609ccaa4"></a> **`MoeGemmRunner`**。为 MoE 选择分组矩阵乘路径，expert 归属和每组有效行数仍由原输入决定。模板选择 `half`, `uint8_t`, `half`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/moe_gemm_kernels_fp16_uint8.cu#L20)

<a id="api-2bd7c9b59ff77"></a> **`Shape`**。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `int32_t`, `int32_t`, `cute::_1`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/launchers/moe_gemm_tma_ws_launcher.h#L33)

<a id="api-f025fd699682c"></a> **`Shape`**。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `int32_t`, `int32_t`, `cute::_1`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/launchers/moe_gemm_tma_ws_launcher.h#L34)

<a id="api-8951f5300ccef"></a> **`Shape`**（`::get_cluster_shape`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `_1`, `_1`, `_1`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/cutlass_gemm_configs.h#L312)

<a id="api-a450dd266b747"></a> **`Shape`**（`::get_cluster_shape`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `_1`, `_2`, `_1`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/cutlass_gemm_configs.h#L316)

<a id="api-ad5d5dd7ea64e"></a> **`Shape`**（`::get_cluster_shape`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `_1`, `_8`, `_1`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/cutlass_gemm_configs.h#L320)

<a id="api-a4cbefb0c4a8e"></a> **`Shape`**（`::get_cluster_shape`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `_2`, `_1`, `_1`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/cutlass_gemm_configs.h#L314)

<a id="api-37853470f8996"></a> **`Shape`**（`::get_cluster_shape`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `_2`, `_2`, `_1`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/cutlass_gemm_configs.h#L318)

<a id="api-1efbeefb4e980"></a> **`Shape`**（`::get_cluster_shape`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `_4`, `_1`, `_1`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/cutlass_gemm_configs.h#L324)

<a id="api-50a12def1e693"></a> **`Shape`**（`::get_cluster_shape`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `_8`, `_1`, `_1`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/cutlass_gemm_configs.h#L322)

<a id="api-f1d68993f299e"></a> **`Shape`**（`::get_tile_shape`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `_128`, `_128`, `_128`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/cutlass_gemm_configs.h#L230)

<a id="api-c7b1e34c962b7"></a> **`Shape`**（`::get_tile_shape`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `_128`, `_128`, `_768`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/cutlass_gemm_configs.h#L234)

<a id="api-77a79e36d6c29"></a> **`Shape`**（`::get_tile_shape`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `_128`, `_16`, `_128`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/cutlass_gemm_configs.h#L224)

<a id="api-76435f95f1709"></a> **`Shape`**（`::get_tile_shape`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `_128`, `_192`, `_768`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/cutlass_gemm_configs.h#L236)

<a id="api-a77f8553248d2"></a> **`Shape`**（`::get_tile_shape`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `_128`, `_256`, `_128`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/cutlass_gemm_configs.h#L232)

<a id="api-7e674fbd1c476"></a> **`Shape`**（`::get_tile_shape`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `_128`, `_256`, `_768`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/cutlass_gemm_configs.h#L238)

<a id="api-2afb3e4be72e5"></a> **`Shape`**（`::get_tile_shape`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `_128`, `_32`, `_128`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/cutlass_gemm_configs.h#L226)

<a id="api-d3045fcd371cf"></a> **`Shape`**（`::get_tile_shape`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `_128`, `_64`, `_128`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/cutlass_gemm_configs.h#L228)

<a id="api-6918eff138b29"></a> **`Shape`**（`::get_tile_shape`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `_64`, `_128`, `_128`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/cutlass_gemm_configs.h#L218)

<a id="api-bd755a79953b3"></a> **`Shape`**（`::get_tile_shape`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `_64`, `_16`, `_128`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/cutlass_gemm_configs.h#L212)

<a id="api-cf99ca8e5e98f"></a> **`Shape`**（`::get_tile_shape`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `_64`, `_256`, `_128`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/cutlass_gemm_configs.h#L220)

<a id="api-11c76e900652f"></a> **`Shape`**（`::get_tile_shape`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `_64`, `_32`, `_128`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/cutlass_gemm_configs.h#L214)

<a id="api-2fa31b50720d5"></a> **`Shape`**（`::get_tile_shape`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `_64`, `_512`, `_128`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/cutlass_gemm_configs.h#L222)

<a id="api-454ea74829838"></a> **`Shape`**（`::get_tile_shape`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `_64`, `_64`, `_128`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/cutlass_gemm_configs.h#L216)

<a id="api-ada541fa97477"></a> **`alloc_tensor`**（`::alltoallDcpNativeOp`）。为本次算子申请给定形状、dtype 和放置位置的张量。实参 `tvm::ffi::Shape(po_shape)`, `partial_o.dtype()`, `partial_o.device()`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_dcp_alltoall.cu#L114)

<a id="api-0ac592698c7ea"></a> **`alloc_tensor`**（`::alltoallDcpNativeOp`）。为本次算子申请给定形状、dtype 和放置位置的张量。实参 `tvm::ffi::Shape(ss_shape)`, `softmax_stats.dtype()`, `softmax_stats.device()`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_dcp_alltoall.cu#L116)

<a id="api-0c4bd8195aeb2"></a> **`alloc_tensor`**（`::runGemm`）。为本次算子申请给定形状、dtype 和放置位置的张量。实参 `{required_workspace_size}`, `DLDataType{kDLInt, 8, 1}`, `mat1.device()`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/bf16_gemm_cutlass.cu#L79)

<a id="api-b75945d3fb456"></a> **`alloc_tensor`**（`::runGemm`）。为本次算子申请给定形状、dtype 和放置位置的张量。实参 `{required_workspace_size}`, `DLDataType{kDLInt, 8, 1}`, `mat1.device()`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fp8_gemm_cutlass.cu#L79)

<a id="api-ede93f0777fb2"></a> **`alloc_tensor`**（`::trtllm_gemm`）。为本次算子申请给定形状、dtype 和放置位置的张量。实参 `{required_workspace_size}`, `dl_int8`, `a.device()`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_gemm_runner.cu#L340)

<a id="api-4c151c9ace1c4"></a> **`alloc_tensor`**（`Bf16MoeLauncher::prepare_moe`）。为本次算子申请给定形状、dtype 和放置位置的张量。实参 `{args->num_tokens, args->hidden_size}`, `dl_bfloat16`, `hidden_states.device()`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_fused_moe_kernel_launcher.cu#L805)

<a id="api-15926b88a01e2"></a> **`alloc_tensor`**（`Bf16MoeLauncher::prepare_moe`）。为本次算子申请给定形状、dtype 和放置位置的张量。实参 `{max_num_padded_tokens, args->hidden_size}`, `dl_bfloat16`, `hidden_states.device()`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_fused_moe_kernel_launcher.cu#L792)

<a id="api-7b5abb6dfadbd"></a> **`alloc_tensor`**（`Bf16MoeLauncher::prepare_moe`）。为本次算子申请给定形状、dtype 和放置位置的张量。实参 `{max_num_padded_tokens, args->intermediate_size}`, `dl_bfloat16`, `hidden_states.device()`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_fused_moe_kernel_launcher.cu#L788)

<a id="api-b19562867558e"></a> **`alloc_tensor`**（`Bf16MoeLauncher::prepare_moe`）。为本次算子申请给定形状、dtype 和放置位置的张量。实参 `{max_num_padded_tokens, args->intermediate_size}`, `dl_bfloat16`, `hidden_states.device()`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_fused_moe_kernel_launcher.cu#L790)

<a id="api-1f2bdb735df7a"></a> **`alloc_tensor`**（`Bf16MoeLauncher::prepare_routing`）。为本次算子申请给定形状、dtype 和放置位置的张量。实参 `{args->num_tokens, args->top_k}`, `ew_dtype`, `hidden_states.device()`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_fused_moe_kernel_launcher.cu#L759)

<a id="api-637eac5e4ecaf"></a> **`alloc_tensor`**（`FP4BlockScaleLauncher::prepare_moe`）。为本次算子申请给定形状、dtype 和放置位置的张量。实参 `{max_num_padded_tokens_gemm1, args->intermediate_size}`, `dl_bfloat16`, `hidden_states.device()`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_fused_moe_kernel_launcher.cu#L1908)

<a id="api-da09e503aea3d"></a> **`alloc_tensor`**（`FP4BlockScaleLauncher::prepare_moe`）。为本次算子申请给定形状、dtype 和放置位置的张量。实参 `{max_num_padded_tokens_gemm1, gemm1_output_hidden}`, `dl_uint8`, `hidden_states.device()`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_fused_moe_kernel_launcher.cu#L1910)

<a id="api-c00a184c5799b"></a> **`alloc_tensor`**（`FP4BlockScaleLauncher::prepare_moe`）。为本次算子申请给定形状、dtype 和放置位置的张量。实参 `{max_num_padded_tokens_gemm1, gemm1_output_hidden}`, `mDtypeAct == btg::Dtype::Bfloat16 ? dl_bfloat16 : dl_uint8`, `hidden_states.device()`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_fused_moe_kernel_launcher.cu#L1901)

<a id="api-734155dd3a777"></a> **`alloc_tensor`**（`FP4BlockScaleLauncher::prepare_moe`）。为本次算子申请给定形状、dtype 和放置位置的张量。实参 `{max_num_padded_tokens_gemm1}`, `dl_float32`, `hidden_states.device()`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_fused_moe_kernel_launcher.cu#L1913)

<a id="api-5dc285ef86bb4"></a> **`alloc_tensor`**（`FP4BlockScaleLauncher::prepare_moe`）。为本次算子申请给定形状、dtype 和放置位置的张量。实参 `{max_num_padded_tokens_gemm2, args->hidden_size}`, `dl_bfloat16`, `hidden_states.device()`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_fused_moe_kernel_launcher.cu#L1917)

<a id="api-d9416d8ac77a7"></a> **`alloc_tensor`**（`FP4BlockScaleLauncher::prepare_moe`）。为本次算子申请给定形状、dtype 和放置位置的张量。实参 `{sf_size}`, `dl_uint8`, `hidden_states.device()`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_fused_moe_kernel_launcher.cu#L1898)

<a id="api-6099ad5b49281"></a> **`alloc_tensor`**（`FP4BlockScaleLauncher::prepare_routing`）。为本次算子申请给定形状、dtype 和放置位置的张量。实参 `{1}`, `dl_int32`, `hidden_states.device()`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_fused_moe_kernel_launcher.cu#L1769)

<a id="api-218a8788c6a9e"></a> **`alloc_tensor`**（`FP4BlockScaleLauncher::prepare_routing`）。为本次算子申请给定形状、dtype 和放置位置的张量。实参 `{1}`, `dl_int32`, `hidden_states.device()`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_fused_moe_kernel_launcher.cu#L1783)

<a id="api-e07dd5c7ac3c4"></a> **`alloc_tensor`**（`FP4BlockScaleLauncher::prepare_routing`）。为本次算子申请给定形状、dtype 和放置位置的张量。实参 `{args->num_experts}`, `dl_int32`, `hidden_states.device()`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_fused_moe_kernel_launcher.cu#L1764)

<a id="api-c9cfa346d6f26"></a> **`alloc_tensor`**（`FP4BlockScaleLauncher::prepare_routing`）。为本次算子申请给定形状、dtype 和放置位置的张量。实参 `{args->num_tokens * args->top_k}`, `dl_int32`, `hidden_states.device()`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_fused_moe_kernel_launcher.cu#L1771)

<a id="api-8aea44640fe8b"></a> **`alloc_tensor`**（`FP4BlockScaleLauncher::prepare_routing`）。为本次算子申请给定形状、dtype 和放置位置的张量。实参 `{max_num_ctas}`, `dl_int32`, `hidden_states.device()`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_fused_moe_kernel_launcher.cu#L1781)

<a id="api-5454d8211b495"></a> **`alloc_tensor`**（`FP4BlockScaleLauncher::prepare_routing`）。为本次算子申请给定形状、dtype 和放置位置的张量。实参 `{max_num_ctas}`, `dl_int32`, `hidden_states.device()`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_fused_moe_kernel_launcher.cu#L1782)

<a id="api-dd3a7532ece61"></a> **`alloc_tensor`**（`FP4BlockScaleLauncher::prepare_routing`）。为本次算子申请给定形状、dtype 和放置位置的张量。实参 `{max_num_padded_tokens}`, `dl_int32`, `hidden_states.device()`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_fused_moe_kernel_launcher.cu#L1773)

<a id="api-07351898d59cf"></a> **`alloc_tensor`**（`FP4BlockScaleLauncher::prepare_routing`）。为本次算子申请给定形状、dtype 和放置位置的张量。实参 `{size_of_expert_count_histogram}`, `dl_int32`, `hidden_states.device()`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_fused_moe_kernel_launcher.cu#L1777)

<a id="api-3cbc751d6da24"></a> **`alloc_tensor`**（`Fp8BlockScaleLauncher::prepare_moe`）。为本次算子申请给定形状、dtype 和放置位置的张量。实参 `{args->intermediate_size / 128, max_num_padded_tokens_gemm1}`, `dl_float32`, `hidden_states.device()`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_fused_moe_kernel_launcher.cu#L1347)

<a id="api-3288194a5279c"></a> **`alloc_tensor`**（`Fp8BlockScaleLauncher::prepare_moe`）。为本次算子申请给定形状、dtype 和放置位置的张量。实参 `{args->num_tokens, args->hidden_size}`, `dl_bfloat16`, `hidden_states.device()`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_fused_moe_kernel_launcher.cu#L1366)

<a id="api-a578e8fbf2cd0"></a> **`alloc_tensor`**（`Fp8BlockScaleLauncher::prepare_moe`）。为本次算子申请给定形状、dtype 和放置位置的张量。实参 `{intermediate_size_factor * args->intermediate_size / 128, workspace.total_max_padded_tokens}`, `dl_float32`, `hidden_states.device()`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_fused_moe_kernel_launcher.cu#L1333)

<a id="api-5deadc63a37eb"></a> **`alloc_tensor`**（`Fp8BlockScaleLauncher::prepare_moe`）。为本次算子申请给定形状、dtype 和放置位置的张量。实参 `{max_num_padded_tokens_gemm1, args->intermediate_size}`, `dl_uint8`, `hidden_states.device()`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_fused_moe_kernel_launcher.cu#L1344)

<a id="api-04c756ca709bd"></a> **`alloc_tensor`**（`Fp8BlockScaleLauncher::prepare_moe`）。为本次算子申请给定形状、dtype 和放置位置的张量。实参 `{max_num_padded_tokens_gemm1, gemm1_output_hidden}`, `dl_uint8`, `hidden_states.device()`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_fused_moe_kernel_launcher.cu#L1329)

<a id="api-292954f623717"></a> **`alloc_tensor`**（`Fp8BlockScaleLauncher::prepare_moe`）。为本次算子申请给定形状、dtype 和放置位置的张量。实参 `{max_num_padded_tokens_gemm2, args->hidden_size}`, `dl_bfloat16`, `hidden_states.device()`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_fused_moe_kernel_launcher.cu#L1351)

<a id="api-87e8c2e63744b"></a> **`alloc_tensor`**（`Fp8BlockScaleLauncher::prepare_moe`）。为本次算子申请给定形状、dtype 和放置位置的张量。实参 `{sf_size}`, `dl_uint8`, `hidden_states.device()`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_fused_moe_kernel_launcher.cu#L1340)

<a id="api-d452fad5bbf44"></a> **`alloc_tensor`**（`Fp8BlockScaleLauncher::prepare_routing`）。为本次算子申请给定形状、dtype 和放置位置的张量。实参 `{args->num_tokens, args->top_k}`, `ew_dtype`, `hidden_states.device()`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_fused_moe_kernel_launcher.cu#L1230)

<a id="api-eeb4ceaf89e51"></a> **`alloc_tensor`**（`Fp8PerTensorLauncher::prepare_moe`）。为本次算子申请给定形状、dtype 和放置位置的张量。实参 `{2 * args->intermediate_size / 128, max_num_padded_tokens_gemm1}`, `dl_float32`, `hidden_states.device()`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_fused_moe_kernel_launcher.cu#L982)

<a id="api-e0170de21711b"></a> **`alloc_tensor`**（`Fp8PerTensorLauncher::prepare_moe`）。为本次算子申请给定形状、dtype 和放置位置的张量。实参 `{args->intermediate_size / 128, max_num_padded_tokens_gemm1}`, `dl_float32`, `hidden_states.device()`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_fused_moe_kernel_launcher.cu#L988)

<a id="api-5870c4dec79aa"></a> **`alloc_tensor`**（`Fp8PerTensorLauncher::prepare_moe`）。为本次算子申请给定形状、dtype 和放置位置的张量。实参 `{args->num_tokens, args->hidden_size}`, `dl_bfloat16`, `hidden_states.device()`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_fused_moe_kernel_launcher.cu#L1004)

<a id="api-3a7cfc8240c3b"></a> **`alloc_tensor`**（`Fp8PerTensorLauncher::prepare_moe`）。为本次算子申请给定形状、dtype 和放置位置的张量。实参 `{max_num_padded_tokens_gemm1, 2 * args->intermediate_size}`, `dl_uint8`, `hidden_states.device()`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_fused_moe_kernel_launcher.cu#L979)

<a id="api-b071e6c489d17"></a> **`alloc_tensor`**（`Fp8PerTensorLauncher::prepare_moe`）。为本次算子申请给定形状、dtype 和放置位置的张量。实参 `{max_num_padded_tokens_gemm1, args->intermediate_size}`, `dl_uint8`, `hidden_states.device()`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_fused_moe_kernel_launcher.cu#L985)

<a id="api-d8ea535118c97"></a> **`alloc_tensor`**（`Fp8PerTensorLauncher::prepare_moe`）。为本次算子申请给定形状、dtype 和放置位置的张量。实参 `{max_num_padded_tokens_gemm2, args->hidden_size}`, `dl_bfloat16`, `hidden_states.device()`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_fused_moe_kernel_launcher.cu#L991)

<a id="api-4fbea706074fa"></a> **`alloc_tensor`**（`Fp8PerTensorLauncher::prepare_routing`）。为本次算子申请给定形状、dtype 和放置位置的张量。实参 `{args->num_tokens, args->top_k}`, `expert_weights_dtype`, `hidden_states.device()`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_fused_moe_kernel_launcher.cu#L926)

<a id="api-54a23ecb7b066"></a> **`alloc_tensor`**（`FusedMoeLauncher::prepare_moe_common`）。为本次算子申请给定形状、dtype 和放置位置的张量。实参 `{std::get<0>(workspace_sizes)}`, `dl_int8`, `hidden_states.device()`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_fused_moe_kernel_launcher.cu#L559)

<a id="api-828a4ffa84796"></a> **`alloc_tensor`**（`FusedMoeLauncher::prepare_moe_common`）。为本次算子申请给定形状、dtype 和放置位置的张量。实参 `{std::get<1>(workspace_sizes)}`, `dl_int8`, `hidden_states.device()`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_fused_moe_kernel_launcher.cu#L560)

<a id="api-3fc58203b154a"></a> **`alloc_tensor`**（`FusedMoeLauncher::prepare_routing_common`）。为本次算子申请给定形状、dtype 和放置位置的张量。实参 `{1}`, `dl_int32`, `hidden_states.device()`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_fused_moe_kernel_launcher.cu#L442)

<a id="api-7fddb9fffd95c"></a> **`alloc_tensor`**（`FusedMoeLauncher::prepare_routing_common`）。为本次算子申请给定形状、dtype 和放置位置的张量。实参 `{1}`, `dl_int32`, `hidden_states.device()`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_fused_moe_kernel_launcher.cu#L473)

<a id="api-3657bb0e0d1a2"></a> **`alloc_tensor`**（`FusedMoeLauncher::prepare_routing_common`）。为本次算子申请给定形状、dtype 和放置位置的张量。实参 `{args->num_experts}`, `dl_int32`, `hidden_states.device()`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_fused_moe_kernel_launcher.cu#L437)

<a id="api-88827a0bc7029"></a> **`alloc_tensor`**（`FusedMoeLauncher::prepare_routing_common`）。为本次算子申请给定形状、dtype 和放置位置的张量。实参 `{args->num_tokens * args->top_k}`, `dl_int32`, `hidden_states.device()`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_fused_moe_kernel_launcher.cu#L445)

<a id="api-9015364d0e533"></a> **`alloc_tensor`**（`FusedMoeLauncher::prepare_routing_common`）。为本次算子申请给定形状、dtype 和放置位置的张量。实参 `{args->num_tokens, args->top_k}`, `dl_int32`, `hidden_states.device()`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_fused_moe_kernel_launcher.cu#L456)

<a id="api-d69b273ece158"></a> **`alloc_tensor`**（`FusedMoeLauncher::prepare_routing_common`）。为本次算子申请给定形状、dtype 和放置位置的张量。实参 `{max_num_ctas}`, `dl_int32`, `hidden_states.device()`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_fused_moe_kernel_launcher.cu#L469)

<a id="api-ee409f21b14e9"></a> **`alloc_tensor`**（`FusedMoeLauncher::prepare_routing_common`）。为本次算子申请给定形状、dtype 和放置位置的张量。实参 `{max_num_ctas}`, `dl_int32`, `hidden_states.device()`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_fused_moe_kernel_launcher.cu#L471)

<a id="api-2b89c47a3217f"></a> **`alloc_tensor`**（`FusedMoeLauncher::prepare_routing_common`）。为本次算子申请给定形状、dtype 和放置位置的张量。实参 `{max_num_padded_tokens}`, `dl_int32`, `hidden_states.device()`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_fused_moe_kernel_launcher.cu#L448)

<a id="api-8ad4d34376b47"></a> **`alloc_tensor`**（`FusedMoeLauncher::prepare_routing_common`）。为本次算子申请给定形状、dtype 和放置位置的张量。实参 `{max_num_padded_tokens}`, `dl_int32`, `hidden_states.device()`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_fused_moe_kernel_launcher.cu#L452)

<a id="api-5278d4ab748e9"></a> **`alloc_tensor`**（`FusedMoeLauncher::prepare_routing_common`）。为本次算子申请给定形状、dtype 和放置位置的张量。实参 `{size_of_expert_count_histogram}`, `dl_int32`, `hidden_states.device()`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_fused_moe_kernel_launcher.cu#L461)

<a id="api-8d17e625906be"></a> **`alloc_tensor`**（`MxInt4BlockScaleLauncher::prepare_moe`）。为本次算子申请给定形状、dtype 和放置位置的张量。实参 `{max_num_padded_tokens_gemm1, gemm1_output_hidden}`, `dl_bfloat16`, `hidden_states.device()`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_fused_moe_kernel_launcher.cu#L1643)

<a id="api-41ddc55eb0e56"></a> **`alloc_tensor`**（`MxInt4BlockScaleLauncher::prepare_moe`）。为本次算子申请给定形状、dtype 和放置位置的张量。实参 `{max_num_padded_tokens_gemm2, args->hidden_size}`, `dl_bfloat16`, `hidden_states.device()`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_fused_moe_kernel_launcher.cu#L1647)

<a id="api-80353ef57068c"></a> **`alloc_tensor`**（`MxInt4BlockScaleLauncher::prepare_routing`）。为本次算子申请给定形状、dtype 和放置位置的张量。实参 `{args->num_tokens, args->top_k}`, `ew_dtype`, `hidden_states.device()`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_fused_moe_kernel_launcher.cu#L1594)

<a id="api-f2c1eba8a494f"></a> **`cuTensorMapEncodeTiled`**（`::buildNdDescriptor`）。编码 tiled tensor map；维数、global 地址、strides、box、swizzle 与元素类型共同限定可用输入。实参 `&desc`, `tmaDataFormat`, `dim`, `gmemAddr`, `shapes.data()`, `stridesInBytes.data()`, `boxDim.data()`, `tileStrides.data()`, `CU_TENSOR_MAP_INTERLEAVE_NONE`, `swizzleType`, `CU_TENSOR_MAP_L2_PROMOTION_L2_128B`, `oobFill`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/create_tensor_map.cuh#L83)

<a id="api-0876d7a3bce4b"></a> **`cuTensorMapEncodeTiled`**（`::makeTensorMapForContiguousKVCache`）。编码 tiled tensor map；维数、global 地址、strides、box、swizzle 与元素类型共同限定可用输入。实参 `&tensorMap`, `dataType`, `4`, `const_cast<void*>(addr)`, `globalDims`, `globalStrides`, `boxDims`, `elemStrides`, `CU_TENSOR_MAP_INTERLEAVE_NONE`, `swizzle`, `CU_TENSOR_MAP_L2_PROMOTION_NONE`, `CU_TENSOR_MAP_FLOAT_OOB_FILL_NONE`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/tensorMap.cpp#L68)

<a id="api-d0ca24849cf89"></a> **`cuTensorMapEncodeTiled`**（`::makeTensorMapForPagedKVCache`）。编码 tiled tensor map；维数、global 地址、strides、box、swizzle 与元素类型共同限定可用输入。实参 `&tensorMap`, `dataType`, `4`, `const_cast<void*>(addr)`, `globalDims`, `globalStrides`, `boxDims`, `elemStrides`, `CU_TENSOR_MAP_INTERLEAVE_NONE`, `swizzle`, `CU_TENSOR_MAP_L2_PROMOTION_NONE`, `CU_TENSOR_MAP_FLOAT_OOB_FILL_NONE`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/tensorMap.cpp#L105)

<a id="api-ab4b7527050a5"></a> **`dispatchNVFP4xNVFP4GemmClusterShapeSm100`**（`::dispatchNVFP4xNVFP4GemmCTAShapeSm100`）。依据输入的 cluster 配置选择 SM100 NVFP4×NVFP4 的 launcher。模板选择 `T`, `cute::Int<128>`, `cute::Int<128>`, `cute::Int<256>`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template.h#L133)

<a id="api-dd36e58dd507d"></a> **`dispatchNVFP4xNVFP4GemmClusterShapeSm100`**（`::dispatchNVFP4xNVFP4GemmCTAShapeSm100`）。依据输入的 cluster 配置选择 SM100 NVFP4×NVFP4 的 launcher。模板选择 `T`, `cute::Int<128>`, `cute::Int<128>`, `cute::Int<256>`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L209)

<a id="api-42a82a839de2f"></a> **`dispatchNVFP4xNVFP4GemmClusterShapeSm100`**（`::dispatchNVFP4xNVFP4GemmCTAShapeSm100`）。依据输入的 cluster 配置选择 SM100 NVFP4×NVFP4 的 launcher。模板选择 `T`, `cute::Int<128>`, `cute::Int<128>`, `cute::Int<256>`；实参 `D`, `A`, `B`, `input_sf`, `weight_sf`, `global_sf`, `m`, `n`, `k`, `batch_count`, `gemmConfig`, `workspace`, `workspaceBytes`, `stream`, `occupancy`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template.h#L133)

<a id="api-f745e741b8284"></a> **`dispatchNVFP4xNVFP4GemmClusterShapeSm100`**（`::dispatchNVFP4xNVFP4GemmCTAShapeSm100`）。依据输入的 cluster 配置选择 SM100 NVFP4×NVFP4 的 launcher。模板选择 `T`, `cute::Int<128>`, `cute::Int<128>`, `cute::Int<256>`；实参 `D`, `A`, `B`, `input_sf`, `weight_sf`, `global_sf`, `m`, `n`, `k`, `batch_count`, `gemmConfig`, `workspace`, `workspaceBytes`, `stream`, `occupancy`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L209)

<a id="api-d7c9ece5dc38d"></a> **`dispatchNVFP4xNVFP4GemmClusterShapeSm100`**（`::dispatchNVFP4xNVFP4GemmCTAShapeSm100`）。依据输入的 cluster 配置选择 SM100 NVFP4×NVFP4 的 launcher。模板选择 `T`, `cute::Int<128>`, `cute::Int<256>`, `cute::Int<128>`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template.h#L127)

<a id="api-b538069c06f4b"></a> **`dispatchNVFP4xNVFP4GemmClusterShapeSm100`**（`::dispatchNVFP4xNVFP4GemmCTAShapeSm100`）。依据输入的 cluster 配置选择 SM100 NVFP4×NVFP4 的 launcher。模板选择 `T`, `cute::Int<128>`, `cute::Int<256>`, `cute::Int<128>`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L203)

<a id="api-53d3c65a038f7"></a> **`dispatchNVFP4xNVFP4GemmClusterShapeSm100`**（`::dispatchNVFP4xNVFP4GemmCTAShapeSm100`）。依据输入的 cluster 配置选择 SM100 NVFP4×NVFP4 的 launcher。模板选择 `T`, `cute::Int<128>`, `cute::Int<256>`, `cute::Int<128>`；实参 `D`, `A`, `B`, `input_sf`, `weight_sf`, `global_sf`, `m`, `n`, `k`, `batch_count`, `gemmConfig`, `workspace`, `workspaceBytes`, `stream`, `occupancy`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template.h#L127)

<a id="api-a958b2033fb3c"></a> **`dispatchNVFP4xNVFP4GemmClusterShapeSm100`**（`::dispatchNVFP4xNVFP4GemmCTAShapeSm100`）。依据输入的 cluster 配置选择 SM100 NVFP4×NVFP4 的 launcher。模板选择 `T`, `cute::Int<128>`, `cute::Int<256>`, `cute::Int<128>`；实参 `D`, `A`, `B`, `input_sf`, `weight_sf`, `global_sf`, `m`, `n`, `k`, `batch_count`, `gemmConfig`, `workspace`, `workspaceBytes`, `stream`, `occupancy`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L203)

<a id="api-ae94b376c670b"></a> **`dispatchNVFP4xNVFP4GemmClusterShapeSm100`**（`::dispatchNVFP4xNVFP4GemmCTAShapeSm100`）。依据输入的 cluster 配置选择 SM100 NVFP4×NVFP4 的 launcher。模板选择 `T`, `cute::Int<128>`, `cute::Int<256>`, `cute::Int<256>`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template.h#L139)

<a id="api-68f74e2098819"></a> **`dispatchNVFP4xNVFP4GemmClusterShapeSm100`**（`::dispatchNVFP4xNVFP4GemmCTAShapeSm100`）。依据输入的 cluster 配置选择 SM100 NVFP4×NVFP4 的 launcher。模板选择 `T`, `cute::Int<128>`, `cute::Int<256>`, `cute::Int<256>`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L215)

<a id="api-ab7eee1363203"></a> **`dispatchNVFP4xNVFP4GemmClusterShapeSm100`**（`::dispatchNVFP4xNVFP4GemmCTAShapeSm100`）。依据输入的 cluster 配置选择 SM100 NVFP4×NVFP4 的 launcher。模板选择 `T`, `cute::Int<128>`, `cute::Int<256>`, `cute::Int<256>`；实参 `D`, `A`, `B`, `input_sf`, `weight_sf`, `global_sf`, `m`, `n`, `k`, `batch_count`, `gemmConfig`, `workspace`, `workspaceBytes`, `stream`, `occupancy`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template.h#L139)

<a id="api-3a3a47d0cf445"></a> **`dispatchNVFP4xNVFP4GemmClusterShapeSm100`**（`::dispatchNVFP4xNVFP4GemmCTAShapeSm100`）。依据输入的 cluster 配置选择 SM100 NVFP4×NVFP4 的 launcher。模板选择 `T`, `cute::Int<128>`, `cute::Int<256>`, `cute::Int<256>`；实参 `D`, `A`, `B`, `input_sf`, `weight_sf`, `global_sf`, `m`, `n`, `k`, `batch_count`, `gemmConfig`, `workspace`, `workspaceBytes`, `stream`, `occupancy`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L215)

<a id="api-1c5330d085d9a"></a> **`dispatchNVFP4xNVFP4GemmClusterShapeSm100`**（`::dispatchNVFP4xNVFP4GemmCTAShapeSm100`）。依据输入的 cluster 配置选择 SM100 NVFP4×NVFP4 的 launcher。模板选择 `T`, `cute::Int<128>`, `cute::Int<64>`, `cute::Int<128>`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template.h#L121)

[返回flashinfer 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)
