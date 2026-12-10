# SM120 · 内核配置如何取值（17）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-3fd0b6493bd54"></a> `kernel_6`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。A 以元素计的对齐数等于 8 除以 `ElementA` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_epilogue_fusion.cu#L468)

<a id="rule-ba2dbd80ca6bf"></a> `kernel_6`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。A 以元素计的对齐数等于 8 除以 `ElementA` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_epilogue_fusion.cu#L468)

<a id="rule-edd8748164bbe"></a> `kernel_6`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L453)

<a id="rule-f9ddfd660ca4e"></a> `kernel_6`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L453)

<a id="rule-6b64f2eae271a"></a> `kernel_6`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f32_epilogue_fusion.cu#L433)

<a id="rule-ce1012e77b803"></a> `kernel_6`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f32_epilogue_fusion.cu#L433)

<a id="rule-b8c05b9caf21b"></a> `kernel_6`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_epilogue_fusion.cu#L469)

<a id="rule-5b057adf3d733"></a> `kernel_6`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_epilogue_fusion.cu#L469)

<a id="rule-5b5e130661f04"></a> `kernel_6`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L467)

<a id="rule-b3902d65e23b0"></a> `kernel_6`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L467)

<a id="rule-90c551e16c930"></a> `kernel_6`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L454)

<a id="rule-c3d3d10e5ae43"></a> `kernel_6`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L454)

<a id="rule-3e1d8974b161f"></a> `kernel_6`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f32_epilogue_fusion.cu#L434)

<a id="rule-f90aa10959c3d"></a> `kernel_6`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f32_epilogue_fusion.cu#L434)

<a id="rule-8ea331ffd8519"></a> `kernel_6`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_epilogue_fusion.cu#L470)

<a id="rule-dbb67f8766dee"></a> `kernel_6`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_epilogue_fusion.cu#L470)

<a id="rule-c135c16d1ab96"></a> `kernel_6`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L468)

<a id="rule-5a23c1dedd2dc"></a> `kernel_6`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L468)

<a id="rule-f93c633e62446"></a> `kernel_6`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L455)

<a id="rule-99f7d22df8049"></a> `kernel_6`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L455)

<a id="rule-85e99a37c9fb0"></a> `kernel_6`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f32_epilogue_fusion.cu#L435)

<a id="rule-3b6925a17ff78"></a> `kernel_6`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f32_epilogue_fusion.cu#L435)

<a id="rule-22c14f6eb81de"></a> `kernel_6`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_epilogue_fusion.cu#L471)

<a id="rule-efffc2b200723"></a> `kernel_6`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_epilogue_fusion.cu#L471)

<a id="rule-b081aaf0b9320"></a> `kernel_6`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L469)

<a id="rule-24195a80bd310"></a> `kernel_6`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L469)

<a id="rule-28347c0f72edd"></a> `nvfp4_attention_sm120`。线程布局 `CVT_FP4_ELTS_PER_THREAD` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nvfp4_attention_sm120/nvfp4_attention_sm120_quantize.cu#L73)

<a id="rule-1754a6c857194"></a> `nvfp4_attention_sm120_fwd`。分支 `sm_scale is None`。缩放项 `sm_scale` 取 `head_dim ** (-0.5) if softmax_scale is None else softmax_scale`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/nvfp4_attention_sm120.py#L369)

<a id="rule-1e06846e04565"></a> `quantize_kv_dsv3_2`。尺寸 `(d_nope, d_rope, tile_size, num_tiles)` 取 `(512, 64, 128, 4)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_sparse_mla_sm120.py#L111)

<a id="rule-1d2b7c32f82ae"></a> `quantize_kv_dsv3_2`。尺寸 `(d_nope, d_rope, tile_size, num_tiles)` 取 `(512, 64, 128, 4)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sparse_mla_sm120.py#L132)

<a id="rule-58f3e105539e4"></a> `quantize_kv_dsv3_2`。缩放项 `scale_bytes` 取 `num_tiles * 4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_sparse_mla_sm120.py#L112)

<a id="rule-70b4950da745d"></a> `quantize_kv_dsv3_2`。缩放项 `scale_bytes` 取 `num_tiles * 4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sparse_mla_sm120.py#L133)

<a id="rule-263668476990c"></a> `quantize_kv_dsv4`。块配置 `block_bytes` 取 `bs * bpt`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sparse_mla_sm120.py#L72)

<a id="rule-4dd7e415a6dfc"></a> `quantize_kv_dsv4`。尺寸 `(d_nope, d_rope, tile_size, num_tiles)` 取 `(448, 64, 64, 7)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sparse_mla_sm120.py#L64)

<a id="rule-e7e3313f096e5"></a> `quantize_kv_dsv4`。步幅 `data_stride` 取 `d_nope + d_rope * 2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sparse_mla_sm120.py#L65)

<a id="rule-c3a07b1d5ab29"></a> `quantize_kv_dsv4`。缩放项 `scale_bytes` 取 `num_tiles + 1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sparse_mla_sm120.py#L66)

<a id="rule-1755b18873aef"></a> `quantize_kv_dsv4`。缩放项 `scale_off` 取 `bs * data_stride + tok * scale_bytes + ti`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sparse_mla_sm120.py#L87)

<a id="rule-85ecc758850c6"></a> `quantize_kv_glm_nsa`。尺寸 `(d_nope, d_rope, tile_size, num_tiles)` 取 `(512, 64, 128, 4)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sparse_mla_sm120.py#L159)

<a id="rule-bf5623e694cfc"></a> `quantize_kv_glm_nsa`。缩放项 `scale_bytes` 取 `num_tiles * 4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sparse_mla_sm120.py#L160)

<a id="rule-a736d4c07446e"></a> `quantize_kv_model1`。尺寸 `(d_nope, d_rope, tile_size, num_tiles)` 取 `(448, 64, 64, 7)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_sparse_mla_sm120.py#L72)

<a id="rule-a36a12346fc89"></a> `quantize_kv_model1`。步幅 `data_stride` 取 `d_nope + d_rope * 2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_sparse_mla_sm120.py#L73)

<a id="rule-6e35d00f83e3e"></a> `quantize_kv_model1`。缩放项 `scale_bytes` 取 `num_tiles + 1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_sparse_mla_sm120.py#L74)

<a id="rule-a8357457d5bda"></a> `quantize_kv_model1`。缩放项 `scale_off` 取 `bs * data_stride + tok * scale_bytes + ti`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_sparse_mla_sm120.py#L92)

<a id="rule-a8fc1b966757b"></a> `test_sparse_mla_sm120_decode_dsv3_2`。块配置 `num_blocks` 取 `64`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sparse_mla_sm120.py#L565)

<a id="rule-51ec40ba819db"></a> `test_sparse_mla_sm120_decode_dsv3_2`。块配置 `page_block_size` 取 `64`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sparse_mla_sm120.py#L564)

<a id="rule-fe5b37ace5a38"></a> `test_sparse_mla_sm120_decode_dsv3_2`。缩放项 `sm_scale` 取 `d_qk ** (-0.5)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sparse_mla_sm120.py#L592)

<a id="rule-56f3ce66f78f0"></a> `test_sparse_mla_sm120_decode_dsv4`。块配置 `num_blocks` 取 `64`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sparse_mla_sm120.py#L315)

<a id="rule-02bc1d4cabe9c"></a> `test_sparse_mla_sm120_decode_dsv4`。块配置 `page_block_size` 取 `64`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sparse_mla_sm120.py#L314)

<a id="rule-de5cf5a186bb5"></a> `test_sparse_mla_sm120_decode_dsv4`。缩放项 `sm_scale` 取 `d_qk ** (-0.5)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sparse_mla_sm120.py#L342)

<a id="rule-e9cc786506c10"></a> `test_sparse_mla_sm120_decode_dsv4_dual_large_extra_topk`。块配置 `extra_num_blocks` 取 `(extra_topk + extra_pbs - 1) // extra_pbs`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sparse_mla_sm120.py#L491)

<a id="rule-2c5c24b6b13e4"></a> `test_sparse_mla_sm120_decode_dsv4_dual_large_extra_topk`。块配置 `main_num_blocks` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sparse_mla_sm120.py#L490)

<a id="rule-58a8bee6846c2"></a> `test_sparse_mla_sm120_decode_dsv4_dual_large_extra_topk`。缩放项 `sm_scale` 取 `d_qk ** (-0.5)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sparse_mla_sm120.py#L523)

<a id="rule-d0b3e8e1be5f7"></a> `test_sparse_mla_sm120_decode_dsv4_public_api`。块配置 `num_blocks` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sparse_mla_sm120.py#L434)

<a id="rule-9accdfb61a75f"></a> `test_sparse_mla_sm120_decode_dsv4_public_api`。块配置 `page_block_size` 取 `64`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sparse_mla_sm120.py#L433)

<a id="rule-72839b28bf445"></a> `test_sparse_mla_sm120_decode_dsv4_public_api`。缩放项 `sm_scale` 取 `d_qk ** (-0.5)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sparse_mla_sm120.py#L453)

<a id="rule-67dc86346b08a"></a> `test_sparse_mla_sm120_decode_dsv4_topk_length_truncation`。块配置 `num_blocks` 取 `64`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sparse_mla_sm120.py#L379)

<a id="rule-12f38d3eee067"></a> `test_sparse_mla_sm120_decode_dsv4_topk_length_truncation`。块配置 `page_block_size` 取 `64`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sparse_mla_sm120.py#L378)

<a id="rule-9c133c907f87b"></a> `test_sparse_mla_sm120_decode_dsv4_topk_length_truncation`。缩放项 `sm_scale` 取 `d_qk ** (-0.5)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sparse_mla_sm120.py#L400)

<a id="rule-3762588cd9862"></a> `test_sparse_mla_sm120_decode_glm_nsa_arbitrary_fp32`。块配置 `num_blocks` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sparse_mla_sm120.py#L793)

<a id="rule-8eb796ac53ef4"></a> `test_sparse_mla_sm120_decode_glm_nsa_arbitrary_fp32`。块配置 `page_block_size` 取 `64`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sparse_mla_sm120.py#L792)

<a id="rule-c47c73d8595db"></a> `test_sparse_mla_sm120_decode_glm_nsa_arbitrary_fp32`。缩放项 `sm_scale` 取 `d_qk ** (-0.5)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sparse_mla_sm120.py#L814)

<a id="rule-d739c4fd29a45"></a> `test_sparse_mla_sm120_prefill_dsv3_2`。块配置 `num_blocks` 取 `64`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sparse_mla_sm120.py#L734)

<a id="rule-1d91977ae728a"></a> `test_sparse_mla_sm120_prefill_dsv3_2`。块配置 `page_block_size` 取 `64`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sparse_mla_sm120.py#L733)

<a id="rule-f8a0e7647c646"></a> `test_sparse_mla_sm120_prefill_dsv3_2`。缩放项 `sm_scale` 取 `d_qk ** (-0.5)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sparse_mla_sm120.py#L761)

<a id="rule-7a378a276d1ec"></a> `test_sparse_mla_sm120_prefill_dsv4`。块配置 `num_blocks` 取 `64`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sparse_mla_sm120.py#L910)

<a id="rule-be9035458be08"></a> `test_sparse_mla_sm120_prefill_dsv4`。块配置 `page_block_size` 取 `64`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sparse_mla_sm120.py#L909)

<a id="rule-882605dc89019"></a> `test_sparse_mla_sm120_prefill_dsv4`。缩放项 `sm_scale` 取 `d_qk ** (-0.5)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sparse_mla_sm120.py#L937)

<a id="rule-df3cc700486eb"></a> `test_sparse_mla_sm120_prefill_dsv4_dual`。块配置 `main_num_blocks` 取 `64`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sparse_mla_sm120.py#L985)

<a id="rule-bd85b93a4abe5"></a> `test_sparse_mla_sm120_prefill_dsv4_dual`。缩放项 `sm_scale` 取 `d_qk ** (-0.5)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sparse_mla_sm120.py#L1023)

<a id="rule-abf45e38aee39"></a> `test_sparse_mla_sm120_prefill_dsv4_dual_accepts_singleton_s_q_indices`。块配置 `(main_num_blocks, extra_num_blocks)` 取 `(64, 64)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sparse_mla_sm120.py#L1065)

<a id="rule-b0dac3074f6c1"></a> `test_sparse_mla_sm120_prefill_dsv4_dual_accepts_singleton_s_q_indices`。缩放项 `sm_scale` 取 `d_qk ** (-0.5)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sparse_mla_sm120.py#L1097)

<a id="rule-f5724e0ecfae9"></a> `test_sparse_mla_sm120_prefill_dsv4_dual_extra_topk_length_truncation`。块配置 `main_num_blocks` 取 `64`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sparse_mla_sm120.py#L1143)

<a id="rule-9fcb3fd730847"></a> `test_sparse_mla_sm120_prefill_dsv4_dual_extra_topk_length_truncation`。缩放项 `sm_scale` 取 `d_qk ** (-0.5)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sparse_mla_sm120.py#L1181)

<a id="rule-984182ca8b602"></a> `test_sparse_mla_sm120_prefill_dsv4_dual_runtime_extra_topk`。块配置 `main_num_blocks` 取 `64`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sparse_mla_sm120.py#L1349)

<a id="rule-698d48ffddcf7"></a> `test_sparse_mla_sm120_prefill_dsv4_dual_runtime_extra_topk`。缩放项 `sm_scale` 取 `d_qk ** (-0.5)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sparse_mla_sm120.py#L1386)

<a id="rule-357b07a52891b"></a> `test_sparse_mla_sm120_prefill_dsv4_dual_zero_main_topk`。块配置 `extra_num_blocks` 取 `(extra_topk + extra_pbs - 1) // extra_pbs + 8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sparse_mla_sm120.py#L1232)

<a id="rule-a411150fe2f13"></a> `test_sparse_mla_sm120_prefill_dsv4_dual_zero_main_topk`。块配置 `main_num_blocks` 取 `4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sparse_mla_sm120.py#L1230)

<a id="rule-1aabe22127665"></a> `test_sparse_mla_sm120_prefill_dsv4_dual_zero_main_topk`。缩放项 `sm_scale` 取 `d_qk ** (-0.5)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sparse_mla_sm120.py#L1267)

<a id="rule-fe5c3f7b9e541"></a> `test_sparse_mla_sm120_prefill_glm_nsa_arbitrary_fp32`。块配置 `num_blocks` 取 `64`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sparse_mla_sm120.py#L847)

<a id="rule-2ca5664fb7d01"></a> `test_sparse_mla_sm120_prefill_glm_nsa_arbitrary_fp32`。块配置 `page_block_size` 取 `64`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sparse_mla_sm120.py#L846)

<a id="rule-9da59df99bd80"></a> `test_sparse_mla_sm120_prefill_glm_nsa_arbitrary_fp32`。缩放项 `sm_scale` 取 `d_qk ** (-0.5)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sparse_mla_sm120.py#L868)

<a id="rule-c2b8409332909"></a> `test_sparse_mla_sm120_v32_prefill_public_api_accepts_hnd_view`。块配置 `num_blocks` 取 `64`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sparse_mla_sm120.py#L677)

<a id="rule-b9d128d0eb056"></a> `test_sparse_mla_sm120_v32_prefill_public_api_accepts_hnd_view`。块配置 `page_block_size` 取 `64`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sparse_mla_sm120.py#L676)

<a id="rule-07a9a2c24be19"></a> `test_sparse_mla_sm120_v32_prefill_public_api_accepts_hnd_view`。缩放项 `sm_scale` 取 `d_qk ** (-0.5)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sparse_mla_sm120.py#L697)

<a id="rule-d5e8e0553798e"></a> `test_sparse_mla_sm120_v32_public_api_accepts_hnd_view`。块配置 `num_blocks` 取 `4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sparse_mla_sm120.py#L628)

<a id="rule-4e2ea7d57e701"></a> `test_sparse_mla_sm120_v32_public_api_accepts_hnd_view`。块配置 `page_block_size` 取 `64`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sparse_mla_sm120.py#L627)

<a id="rule-7b17fee4d23c6"></a> `test_sparse_mla_sm120_v32_public_api_accepts_hnd_view`。缩放项 `sm_scale` 取 `d_qk ** (-0.5)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sparse_mla_sm120.py#L648)

<a id="rule-565eea6da7df5"></a> `torch_ext`。数据类型 `SF_DTYPE` 取 `dl_uint8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fp4_gemm_cutlass_sm120.cu#L80)

[返回SM120 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-261ba1053)
