# SM120 · 内核配置如何取值（2）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-131c3a96b7f56"></a> `sm120_gemm_f4_f6_f32_tensor_op`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f6_f32_tensor_op.cu#L72)

<a id="rule-664e571e26989"></a> `sm120_gemm_f4_f6_f32_tensor_op`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f6_f32_tensor_op.cu#L123)

<a id="rule-7655e352323ec"></a> `sm120_gemm_f4_f6_f32_tensor_op_narrow_output`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f6_f32_tensor_op_narrow_output.cu#L74)

<a id="rule-10746b582f988"></a> `sm120_gemm_f4_f6_f32_tensor_op_narrow_output`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f6_f32_tensor_op_narrow_output.cu#L127)

<a id="rule-5779ba98c6e54"></a> `sm120_gemm_f4_f6_f32_tensor_op_narrow_output`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f6_f32_tensor_op_narrow_output.cu#L74)

<a id="rule-064ec5dd9bef9"></a> `sm120_gemm_f4_f6_f32_tensor_op_narrow_output`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f6_f32_tensor_op_narrow_output.cu#L127)

<a id="rule-d5f7810090e13"></a> `sm120_gemm_f4_f8_f16_tensor_op`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f8_f16_tensor_op.cu#L72)

<a id="rule-98c6bf4862fa2"></a> `sm120_gemm_f4_f8_f16_tensor_op`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f8_f16_tensor_op.cu#L123)

<a id="rule-26c273339dfbf"></a> `sm120_gemm_f4_f8_f16_tensor_op`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f8_f16_tensor_op.cu#L72)

<a id="rule-b1a7ed2345d04"></a> `sm120_gemm_f4_f8_f16_tensor_op`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f8_f16_tensor_op.cu#L123)

<a id="rule-9aecd0bdc17a5"></a> `sm120_gemm_f4_f8_f32_tensor_op`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f8_f32_tensor_op.cu#L72)

<a id="rule-97c911bc35c43"></a> `sm120_gemm_f4_f8_f32_tensor_op`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f8_f32_tensor_op.cu#L123)

<a id="rule-4d7a2ff715513"></a> `sm120_gemm_f4_f8_f32_tensor_op`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f8_f32_tensor_op.cu#L72)

<a id="rule-83f07ec50d001"></a> `sm120_gemm_f4_f8_f32_tensor_op`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f8_f32_tensor_op.cu#L123)

<a id="rule-12342813ea352"></a> `sm120_gemm_f6_f6_f16_tensor_op`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f6_f6_f16_tensor_op.cu#L72)

<a id="rule-6ff58e9c6adc0"></a> `sm120_gemm_f6_f6_f16_tensor_op`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f6_f6_f16_tensor_op.cu#L72)

<a id="rule-ef2780b05f06f"></a> `sm120_gemm_f6_f6_f32_tensor_op`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f6_f6_f32_tensor_op.cu#L72)

<a id="rule-237aa1b7d6a32"></a> `sm120_gemm_f6_f6_f32_tensor_op`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f6_f6_f32_tensor_op.cu#L72)

<a id="rule-c7086f7088138"></a> `sm120_gemm_f6_f8_f16_tensor_op`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f6_f8_f16_tensor_op.cu#L72)

<a id="rule-4970cff616c67"></a> `sm120_gemm_f6_f8_f16_tensor_op`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f6_f8_f16_tensor_op.cu#L123)

<a id="rule-1d4ebac2aa966"></a> `sm120_gemm_f6_f8_f16_tensor_op`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f6_f8_f16_tensor_op.cu#L72)

<a id="rule-88ecc50f5edd3"></a> `sm120_gemm_f6_f8_f16_tensor_op`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f6_f8_f16_tensor_op.cu#L123)

<a id="rule-0624bab744a6b"></a> `sm120_gemm_f6_f8_f32_tensor_op`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f6_f8_f32_tensor_op.cu#L72)

<a id="rule-f71880eb0bf85"></a> `sm120_gemm_f6_f8_f32_tensor_op`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f6_f8_f32_tensor_op.cu#L123)

<a id="rule-149551dd475c0"></a> `sm120_gemm_f6_f8_f32_tensor_op`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f6_f8_f32_tensor_op.cu#L72)

<a id="rule-d7a713ed598ba"></a> `sm120_gemm_f6_f8_f32_tensor_op`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f6_f8_f32_tensor_op.cu#L123)

<a id="rule-0b9702392d65d"></a> `cute_sm120_mxfp8_op`。B 的元素对齐 `kTmaAlignmentBytes` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/cute_sm120_mxfp8_op.cu#L79)

<a id="rule-a1e4d44a053f0"></a> `sm120_bs_gemm_mxf8_mxf4_f32_group_gemm_fusion`。B 的对齐常量 `AlignmentB` 取 `128`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_mxf8_mxf4_f32_group_gemm_fusion.cu#L83)

<a id="rule-2d0edbd09822e"></a> `sm120_bs_gemm_mxf8_mxf4_f32_group_gemm_fusion`。B 的对齐常量 `AlignmentB` 取 `128`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_mxf8_mxf4_f32_group_gemm_fusion.cu#L158)

<a id="rule-22e395828687c"></a> `sm120_bs_gemm_mxf8_mxf4_f32_group_gemm_fusion`。B 的对齐常量 `AlignmentB` 取 `128`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_mxf8_mxf4_f32_group_gemm_fusion.cu#L234)

<a id="rule-287f0dc964e40"></a> `sm120_bs_gemm_mxf8_mxf4_f32_group_gemm_fusion`。B 的对齐常量 `AlignmentB` 取 `128`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_mxf8_mxf4_f32_group_gemm_fusion.cu#L309)

<a id="rule-6f835c7b5db00"></a> `sm120_bs_gemm_mxf8_mxf4_f32_group_gemm_fusion`。B 的对齐常量 `AlignmentB` 取 `128`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_mxf8_mxf4_f32_group_gemm_fusion.cu#L83)

<a id="rule-50d146f225b8e"></a> `sm120_bs_gemm_mxf8_mxf4_f32_group_gemm_fusion`。B 的对齐常量 `AlignmentB` 取 `128`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_mxf8_mxf4_f32_group_gemm_fusion.cu#L158)

<a id="rule-cfd73b202e6a0"></a> `sm120_bs_gemm_mxf8_mxf4_f32_group_gemm_fusion`。B 的对齐常量 `AlignmentB` 取 `128`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_mxf8_mxf4_f32_group_gemm_fusion.cu#L234)

<a id="rule-1db634e39a9c7"></a> `sm120_bs_gemm_mxf8_mxf4_f32_group_gemm_fusion`。B 的对齐常量 `AlignmentB` 取 `128`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_mxf8_mxf4_f32_group_gemm_fusion.cu#L309)

<a id="rule-9d6512febf93e"></a> `sm120_bs_gemm_mxf8_mxf4_f32_group_gemm_fusion`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_mxf8_mxf4_f32_group_gemm_fusion.cu#L84)

<a id="rule-fddded05b007c"></a> `sm120_bs_gemm_mxf8_mxf4_f32_group_gemm_fusion`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_mxf8_mxf4_f32_group_gemm_fusion.cu#L159)

<a id="rule-91834b705ca4f"></a> `sm120_bs_gemm_mxf8_mxf4_f32_group_gemm_fusion`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_mxf8_mxf4_f32_group_gemm_fusion.cu#L235)

<a id="rule-94cb346d645fb"></a> `sm120_bs_gemm_mxf8_mxf4_f32_group_gemm_fusion`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_mxf8_mxf4_f32_group_gemm_fusion.cu#L310)

<a id="rule-b4f4c3add3807"></a> `sm120_bs_gemm_mxf8_mxf4_f32_group_gemm_fusion`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_mxf8_mxf4_f32_group_gemm_fusion.cu#L84)

<a id="rule-ae8cc1db25fe2"></a> `sm120_bs_gemm_mxf8_mxf4_f32_group_gemm_fusion`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_mxf8_mxf4_f32_group_gemm_fusion.cu#L159)

<a id="rule-660ba1bec1e24"></a> `sm120_bs_gemm_mxf8_mxf4_f32_group_gemm_fusion`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_mxf8_mxf4_f32_group_gemm_fusion.cu#L235)

<a id="rule-142c221f55ecf"></a> `sm120_bs_gemm_mxf8_mxf4_f32_group_gemm_fusion`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_mxf8_mxf4_f32_group_gemm_fusion.cu#L310)

<a id="rule-b0197fc87c1ce"></a> `sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion.cu#L83)

<a id="rule-6869d2f13a4c4"></a> `sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion.cu#L157)

<a id="rule-a74788d5ea833"></a> `sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion.cu#L232)

<a id="rule-962ae3d41dcbe"></a> `sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion.cu#L306)

<a id="rule-d5028f78954b4"></a> `sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion.cu#L83)

<a id="rule-13987f9db3fa3"></a> `sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion.cu#L155)

<a id="rule-3b5319ac0030b"></a> `sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion.cu#L228)

<a id="rule-76597e04cc09a"></a> `sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion.cu#L303)

<a id="rule-64ba4155aabf4"></a> `sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion.cu#L377)

<a id="rule-c05c46d2946ae"></a> `sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion.cu#L83)

<a id="rule-241967be02c1e"></a> `sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion.cu#L157)

<a id="rule-19d6d054487a0"></a> `sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion.cu#L232)

<a id="rule-d1ffe54136675"></a> `sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion.cu#L306)

<a id="rule-1fb1e4d7ef81c"></a> `sm120_gemm_f4_f4_f16_tensor_op`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f4_f16_tensor_op.cu#L175)

<a id="rule-c3912bbc82bcc"></a> `sm120_gemm_f4_f4_f16_tensor_op`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f4_f16_tensor_op.cu#L226)

<a id="rule-5067e4c984829"></a> `sm120_gemm_f4_f4_f16_tensor_op`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f4_f16_tensor_op.cu#L175)

<a id="rule-235983b24d813"></a> `sm120_gemm_f4_f4_f16_tensor_op`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f4_f16_tensor_op.cu#L226)

<a id="rule-52adcef770962"></a> `sm120_gemm_f4_f4_f32_tensor_op`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f4_f32_tensor_op.cu#L73)

<a id="rule-b5af3b48eb335"></a> `sm120_gemm_f4_f4_f32_tensor_op`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f4_f32_tensor_op.cu#L73)

<a id="rule-02e23feab05ca"></a> `sm120_gemm_f4_f6_f16_tensor_op`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f6_f16_tensor_op.cu#L73)

<a id="rule-c2f46188acfe5"></a> `sm120_gemm_f4_f6_f16_tensor_op`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f6_f16_tensor_op.cu#L124)

<a id="rule-cc51e65cb7c07"></a> `sm120_gemm_f4_f6_f16_tensor_op`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f6_f16_tensor_op.cu#L73)

<a id="rule-f25508488db80"></a> `sm120_gemm_f4_f6_f16_tensor_op`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f6_f16_tensor_op.cu#L124)

<a id="rule-837c17eb160ee"></a> `sm120_gemm_f4_f6_f16_tensor_op_narrow_output`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f6_f16_tensor_op_narrow_output.cu#L75)

<a id="rule-83affa7effc2a"></a> `sm120_gemm_f4_f6_f16_tensor_op_narrow_output`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f6_f16_tensor_op_narrow_output.cu#L128)

<a id="rule-ea974eddf7c41"></a> `sm120_gemm_f4_f6_f16_tensor_op_narrow_output`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f6_f16_tensor_op_narrow_output.cu#L75)

<a id="rule-782473c319c60"></a> `sm120_gemm_f4_f6_f16_tensor_op_narrow_output`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f6_f16_tensor_op_narrow_output.cu#L128)

<a id="rule-37e544dcdb070"></a> `sm120_gemm_f4_f6_f32_tensor_op`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f6_f32_tensor_op.cu#L73)

<a id="rule-c4c57e4950802"></a> `sm120_gemm_f4_f6_f32_tensor_op`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f6_f32_tensor_op.cu#L124)

<a id="rule-4ebfa5cd15a20"></a> `sm120_gemm_f4_f6_f32_tensor_op`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f6_f32_tensor_op.cu#L73)

<a id="rule-fc4755455f339"></a> `sm120_gemm_f4_f6_f32_tensor_op`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f6_f32_tensor_op.cu#L124)

<a id="rule-7364f6813cba2"></a> `sm120_gemm_f4_f6_f32_tensor_op_narrow_output`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f6_f32_tensor_op_narrow_output.cu#L75)

<a id="rule-d8f3eb039ad15"></a> `sm120_gemm_f4_f6_f32_tensor_op_narrow_output`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f6_f32_tensor_op_narrow_output.cu#L128)

<a id="rule-0ebcc8708cec0"></a> `sm120_gemm_f4_f6_f32_tensor_op_narrow_output`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f6_f32_tensor_op_narrow_output.cu#L75)

<a id="rule-c88bf072a45df"></a> `sm120_gemm_f4_f6_f32_tensor_op_narrow_output`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f6_f32_tensor_op_narrow_output.cu#L128)

<a id="rule-e139313bb2650"></a> `sm120_gemm_f4_f8_f16_tensor_op`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f8_f16_tensor_op.cu#L73)

<a id="rule-47ae528e44ce1"></a> `sm120_gemm_f4_f8_f16_tensor_op`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f8_f16_tensor_op.cu#L124)

<a id="rule-0a903e6516e9e"></a> `sm120_gemm_f4_f8_f16_tensor_op`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f8_f16_tensor_op.cu#L73)

<a id="rule-29ddc2bf700f5"></a> `sm120_gemm_f4_f8_f16_tensor_op`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f8_f16_tensor_op.cu#L124)

<a id="rule-2aa77a5da3a7d"></a> `sm120_gemm_f4_f8_f32_tensor_op`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f8_f32_tensor_op.cu#L73)

<a id="rule-42e0b06022721"></a> `sm120_gemm_f4_f8_f32_tensor_op`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f8_f32_tensor_op.cu#L124)

<a id="rule-a1f96aa6bce69"></a> `sm120_gemm_f4_f8_f32_tensor_op`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f8_f32_tensor_op.cu#L73)

<a id="rule-8efc389da9382"></a> `sm120_gemm_f4_f8_f32_tensor_op`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f8_f32_tensor_op.cu#L124)

<a id="rule-584d5b00b969b"></a> `sm120_gemm_f6_f6_f16_tensor_op`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f6_f6_f16_tensor_op.cu#L73)

<a id="rule-13dbeb0a9299e"></a> `sm120_gemm_f6_f6_f16_tensor_op`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f6_f6_f16_tensor_op.cu#L73)

<a id="rule-8e8202d18d8cf"></a> `sm120_gemm_f6_f6_f32_tensor_op`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f6_f6_f32_tensor_op.cu#L73)

<a id="rule-534687684a87e"></a> `sm120_gemm_f6_f6_f32_tensor_op`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f6_f6_f32_tensor_op.cu#L73)

<a id="rule-e62f7bfb339f1"></a> `sm120_gemm_f6_f8_f16_tensor_op`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f6_f8_f16_tensor_op.cu#L73)

<a id="rule-6c4a21882be9f"></a> `sm120_gemm_f6_f8_f16_tensor_op`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f6_f8_f16_tensor_op.cu#L124)

<a id="rule-ab243ca136722"></a> `sm120_gemm_f6_f8_f16_tensor_op`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f6_f8_f16_tensor_op.cu#L73)

<a id="rule-62e12599c3bd1"></a> `sm120_gemm_f6_f8_f16_tensor_op`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f6_f8_f16_tensor_op.cu#L124)

<a id="rule-e57e927733bb9"></a> `sm120_gemm_f6_f8_f32_tensor_op`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f6_f8_f32_tensor_op.cu#L73)

<a id="rule-16c8a35530683"></a> `sm120_gemm_f6_f8_f32_tensor_op`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f6_f8_f32_tensor_op.cu#L124)

<a id="rule-2f11c88e68ae5"></a> `sm120_gemm_f6_f8_f32_tensor_op`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f6_f8_f32_tensor_op.cu#L73)

<a id="rule-76c369ab07aba"></a> `sm120_gemm_f6_f8_f32_tensor_op`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f6_f8_f32_tensor_op.cu#L124)

<a id="rule-28621668ad76c"></a> `sm120_gemm_f8_f8_f16_tensor_op`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f8_f8_f16_tensor_op.cu#L72)

<a id="rule-30d495786d282"></a> `sm120_gemm_f8_f8_f16_tensor_op`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f8_f8_f16_tensor_op.cu#L72)

[返回SM120 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-261ba1053)
