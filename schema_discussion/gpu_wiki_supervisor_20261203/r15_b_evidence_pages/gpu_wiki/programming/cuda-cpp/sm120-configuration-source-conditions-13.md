# SM120 · 内核配置如何取值（13）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-3a8c950d950bc"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。A 以元素计的对齐数等于 8 除以 `ElementA` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_mxf4_mxf4_f32_f32.cu#L75)

<a id="rule-a03fbac4946a7"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。A 以元素计的对齐数等于 8 除以 `ElementA` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_mxf6_mxf8_f32_f32.cu#L75)

<a id="rule-b6a67a6ed2996"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。A 以元素计的对齐数等于 8 除以 `ElementA` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_mxf6_mxf8_f32_f32.cu#L75)

<a id="rule-f4dcd130c3f91"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。A 以元素计的对齐数等于 8 除以 `ElementA` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_bf16.cu#L75)

<a id="rule-059c9d3d6a5ea"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。A 以元素计的对齐数等于 8 除以 `ElementA` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_bf16.cu#L75)

<a id="rule-7210043acea01"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。A 以元素计的对齐数等于 8 除以 `ElementA` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_bf16_epilogue_fusion.cu#L82)

<a id="rule-41bddd2041d67"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。A 以元素计的对齐数等于 8 除以 `ElementA` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_bf16_epilogue_fusion.cu#L82)

<a id="rule-f4f7ef3978a3d"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。A 以元素计的对齐数等于 8 除以 `ElementA` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_epilogue.cu#L77)

<a id="rule-829254132032e"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。A 以元素计的对齐数等于 8 除以 `ElementA` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_epilogue.cu#L77)

<a id="rule-de9f3d4a8485a"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。A 以元素计的对齐数等于 8 除以 `ElementA` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f16.cu#L75)

<a id="rule-2493c85b19d74"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。A 以元素计的对齐数等于 8 除以 `ElementA` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f16.cu#L75)

<a id="rule-6c0e91743eb10"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。A 以元素计的对齐数等于 8 除以 `ElementA` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f32.cu#L76)

<a id="rule-d5e2fd33f7f93"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。A 以元素计的对齐数等于 8 除以 `ElementA` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f32.cu#L76)

<a id="rule-3ae339b3ce57f"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。A 以元素计的对齐数等于 8 除以 `ElementA` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f32_epilogue_fusion.cu#L82)

<a id="rule-d76716f008c75"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。A 以元素计的对齐数等于 8 除以 `ElementA` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f32_epilogue_fusion.cu#L82)

<a id="rule-cd93292eb71b3"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。A 以元素计的对齐数等于 8 除以 `ElementA` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f32_narrow_output.cu#L76)

<a id="rule-a5a6191829d5a"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。A 以元素计的对齐数等于 8 除以 `ElementA` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f32_narrow_output.cu#L76)

<a id="rule-f6624eea9484e"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。A 以元素计的对齐数等于 8 除以 `ElementA` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f32_stream_k.cu#L75)

<a id="rule-181fc19da0d9f"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。A 以元素计的对齐数等于 8 除以 `ElementA` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f32_stream_k.cu#L75)

<a id="rule-5acf0040c931c"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。A 以元素计的对齐数等于 8 除以 `ElementA` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_epilogue_fusion.cu#L83)

<a id="rule-b0d2ed24134bc"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。A 以元素计的对齐数等于 8 除以 `ElementA` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_epilogue_fusion.cu#L83)

<a id="rule-2b21868fb52d1"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。A 的对齐常量 `AlignmentA` 取 `256`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op_f32_stream_k.cu#L74)

<a id="rule-28f4ee97d83cf"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。A 的对齐常量 `AlignmentA` 取 `256`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op_f32_stream_k.cu#L74)

<a id="rule-7ffbba48d98df"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。A 的对齐常量 `AlignmentA` 取 `256`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f8_f6_f32_tensor_op.cu#L74)

<a id="rule-5bc5f330f1341"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。A 的对齐常量 `AlignmentA` 取 `256`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f8_f6_f32_tensor_op.cu#L74)

<a id="rule-c766cb507b122"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。A 的对齐常量 `kAlignmentA` 取 `32`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f8t_f8n_f8t_tensor_op.cu#L75)

<a id="rule-db648ae37b3ac"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。A 的对齐常量 `kAlignmentA` 取 `32`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f8t_f8n_f8t_tensor_op.cu#L75)

<a id="rule-645b0c53c34c5"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op.cu#L75)

<a id="rule-418088763a5cc"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op.cu#L75)

<a id="rule-4d822d5103a12"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L85)

<a id="rule-75dd8abec9e01"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L85)

<a id="rule-93b4bcfcd0f6d"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4t_f4n_f4t_tensor_op.cu#L81)

<a id="rule-49ee704dc6863"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4t_f4n_f4t_tensor_op.cu#L81)

<a id="rule-2c5d772390c78"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f6_f4_f32_tensor_op.cu#L74)

<a id="rule-bf291360be1de"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f6_f4_f32_tensor_op.cu#L74)

<a id="rule-70bbce32a4a75"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_mxf4_mxf4_f32_f32.cu#L76)

<a id="rule-70718759e36cf"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_mxf4_mxf4_f32_f32.cu#L76)

<a id="rule-713c19085ae7d"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_mxf4_mxf4_f32_f32.cu#L76)

<a id="rule-853d78a478059"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_mxf6_mxf8_f32_f32.cu#L76)

<a id="rule-597695071e7b7"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_mxf6_mxf8_f32_f32.cu#L76)

<a id="rule-a50d5ab11cd58"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_bf16.cu#L76)

<a id="rule-3c4bd0cef4910"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_bf16.cu#L76)

<a id="rule-12e4a969e2cd8"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_bf16_epilogue_fusion.cu#L83)

<a id="rule-369f7131c9fd1"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_bf16_epilogue_fusion.cu#L83)

<a id="rule-05455e418106d"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_epilogue.cu#L78)

<a id="rule-6238ee493fa42"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_epilogue.cu#L78)

<a id="rule-65b787f38e106"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f16.cu#L76)

<a id="rule-e1fca93ecfb37"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f16.cu#L76)

<a id="rule-ef6830c59f5a5"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f32.cu#L77)

<a id="rule-e1a8c25155348"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f32.cu#L77)

<a id="rule-4fdc3e4eb4f26"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f32_epilogue_fusion.cu#L83)

<a id="rule-ba414daef601c"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f32_epilogue_fusion.cu#L83)

<a id="rule-9eac84c914706"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f32_narrow_output.cu#L77)

<a id="rule-6b9070c01884e"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f32_narrow_output.cu#L77)

<a id="rule-5260b1200c165"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f32_stream_k.cu#L76)

<a id="rule-92d58e45506d4"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f32_stream_k.cu#L76)

<a id="rule-edabdd6f19b98"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_epilogue_fusion.cu#L84)

<a id="rule-81c18962b7838"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_epilogue_fusion.cu#L84)

<a id="rule-8c98c7d454bc5"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f16_tensor_op.cu#L75)

<a id="rule-6f86ad16e598e"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f16_tensor_op.cu#L75)

<a id="rule-f8b319c74d0a2"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f32_tensor_op.cu#L74)

<a id="rule-45c96e780e1f0"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f32_tensor_op.cu#L74)

<a id="rule-a98364ceaf3ae"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L82)

<a id="rule-dada89c986a52"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L82)

<a id="rule-debb1fb9bf6a4"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f32_tensor_op_f32_stream_k.cu#L74)

<a id="rule-aa50087a2f5d6"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f32_tensor_op_f32_stream_k.cu#L74)

<a id="rule-aa18c9260d40a"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f6_f4_f16_tensor_op.cu#L75)

<a id="rule-d7d32713dbeb8"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f6_f4_f16_tensor_op.cu#L75)

<a id="rule-b00146af3a328"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f6_f4_f32_tensor_op.cu#L74)

<a id="rule-47d6ea5d82322"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f6_f4_f32_tensor_op.cu#L74)

<a id="rule-20059752a4c5d"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f8_f6_f16_tensor_op.cu#L75)

<a id="rule-8d58e07da9ee9"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f8_f6_f16_tensor_op.cu#L75)

<a id="rule-f814751e0d7b9"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f8_f6_f32_tensor_op.cu#L74)

<a id="rule-c9afd7a747f22"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f8_f6_f32_tensor_op.cu#L74)

<a id="rule-e3bc8ebb0ad39"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。B 的对齐常量 `AlignmentB` 取 `128`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op_f32_stream_k.cu#L75)

<a id="rule-e976ae0763249"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。B 的对齐常量 `AlignmentB` 取 `128`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op_f32_stream_k.cu#L75)

<a id="rule-ec1b537a79bf2"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。B 的对齐常量 `AlignmentB` 取 `128`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f8_f6_f32_tensor_op.cu#L75)

<a id="rule-485a39b99b333"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。B 的对齐常量 `AlignmentB` 取 `128`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f8_f6_f32_tensor_op.cu#L75)

<a id="rule-b32909054fe5b"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。B 的对齐常量 `kAlignmentB` 取 `16`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f8t_f8n_f8t_tensor_op.cu#L76)

<a id="rule-586c96d8b745d"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。B 的对齐常量 `kAlignmentB` 取 `16`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f8t_f8n_f8t_tensor_op.cu#L76)

<a id="rule-65070cc6a1154"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op.cu#L76)

<a id="rule-a4350d29383e2"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op.cu#L76)

<a id="rule-52104beea9bc5"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L86)

<a id="rule-b07c693ca4a5b"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L86)

<a id="rule-d79580c5abf3f"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op_f32_stream_k.cu#L76)

<a id="rule-6a679dbb11d5c"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op_f32_stream_k.cu#L76)

<a id="rule-e384cb4a08832"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4t_f4n_f4t_tensor_op.cu#L82)

<a id="rule-8d5d5eb2eb76d"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4t_f4n_f4t_tensor_op.cu#L82)

<a id="rule-b028eca4c0d2f"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f6_f4_f32_tensor_op.cu#L75)

<a id="rule-0e8fc481f4bee"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f6_f4_f32_tensor_op.cu#L75)

<a id="rule-919866133ff27"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f8_f6_f32_tensor_op.cu#L76)

<a id="rule-e82dc749fa3c3"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f8_f6_f32_tensor_op.cu#L76)

<a id="rule-e3d3926fdb101"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_mxf4_mxf4_f32_f32.cu#L77)

<a id="rule-56ebd3a3f1f77"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_mxf4_mxf4_f32_f32.cu#L77)

<a id="rule-5a5a7b77f6b56"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_mxf4_mxf4_f32_f32.cu#L77)

<a id="rule-964bfccdaa025"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_mxf6_mxf8_f32_f32.cu#L77)

<a id="rule-9f33a3075afdc"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_mxf6_mxf8_f32_f32.cu#L77)

<a id="rule-85ee6de03a3ce"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_bf16.cu#L77)

<a id="rule-c7533add4640d"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_bf16.cu#L77)

<a id="rule-64c3915c7b432"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_bf16_epilogue_fusion.cu#L84)

[返回SM120 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-261ba1053)
