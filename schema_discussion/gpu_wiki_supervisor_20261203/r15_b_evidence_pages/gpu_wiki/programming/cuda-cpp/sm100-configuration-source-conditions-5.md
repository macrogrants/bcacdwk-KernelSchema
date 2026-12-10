# SM100 · 内核配置如何取值（5）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-bc79778463a05"></a> `sm100_gemm_f32_f32_f32_simt_align1`。C 的对齐常量 `kAlignmentC` 取 `1`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f32_f32_f32_simt_align1.cu#L80)

<a id="rule-16b2be1371b81"></a> `sm100_gemm_f32_f32_f32_simt_align1`。C 的对齐常量 `kAlignmentC` 取 `1`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f32_f32_f32_simt_align1.cu#L143)

<a id="rule-64b50dbc4706e"></a> `sm100_gemm_f32_f32_f32_simt_align1`。C 的对齐常量 `kAlignmentC` 取 `1`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f32_f32_f32_simt_align1.cu#L212)

<a id="rule-e0058281656f9"></a> `sm100_gemm_f32_f32_f32_simt_align1`。C 的对齐常量 `kAlignmentC` 取 `1`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f32_f32_f32_simt_align1.cu#L275)

<a id="rule-5c1177d9db0a8"></a> `sm100_gemm_f32_f32_f32_simt_align1_bias_relu`。C 的对齐常量 `kAlignmentC` 取 `1`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f32_f32_f32_simt_align1_bias_relu.cu#L75)

<a id="rule-fe1eb4bfd4ea2"></a> `sm100_gemm_f32_f32_f32_simt_align1_bias_relu`。C 的对齐常量 `kAlignmentC` 取 `1`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f32_f32_f32_simt_align1_bias_relu.cu#L145)

<a id="rule-74daf8d972f32"></a> `sm100_gemm_f32_f32_f32_simt_align1_bias_relu`。C 的对齐常量 `kAlignmentC` 取 `1`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f32_f32_f32_simt_align1_bias_relu.cu#L215)

<a id="rule-bb85f255367cd"></a> `sm100_gemm_f32_f32_f32_simt_align1_bias_relu`。C 的对齐常量 `kAlignmentC` 取 `1`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f32_f32_f32_simt_align1_bias_relu.cu#L285)

<a id="rule-1260db6778c56"></a> `sm100_gemm_f32_f32_f32_simt_align1_bias_relu`。C 的对齐常量 `kAlignmentC` 取 `1`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f32_f32_f32_simt_align1_bias_relu.cu#L75)

<a id="rule-a98188c6ca40c"></a> `sm100_gemm_f32_f32_f32_simt_align1_bias_relu`。C 的对齐常量 `kAlignmentC` 取 `1`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f32_f32_f32_simt_align1_bias_relu.cu#L145)

<a id="rule-400ec280cd22c"></a> `sm100_gemm_f32_f32_f32_simt_align1_bias_relu`。C 的对齐常量 `kAlignmentC` 取 `1`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f32_f32_f32_simt_align1_bias_relu.cu#L215)

<a id="rule-97f2b318a20f8"></a> `sm100_gemm_f32_f32_f32_simt_align1_bias_relu`。C 的对齐常量 `kAlignmentC` 取 `1`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f32_f32_f32_simt_align1_bias_relu.cu#L285)

<a id="rule-170b38fd33fd5"></a> `sm100_gemm_f32_f32_f32_simt_align1_ptr_array`。C 的对齐常量 `kAlignmentC` 取 `1`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f32_f32_f32_simt_align1_ptr_array.cu#L80)

<a id="rule-871c1b48bcdca"></a> `sm100_gemm_f32_f32_f32_simt_align1_ptr_array`。C 的对齐常量 `kAlignmentC` 取 `1`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f32_f32_f32_simt_align1_ptr_array.cu#L145)

<a id="rule-90469bc7f6b8d"></a> `sm100_gemm_f32_f32_f32_simt_align1_ptr_array`。C 的对齐常量 `kAlignmentC` 取 `1`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f32_f32_f32_simt_align1_ptr_array.cu#L216)

<a id="rule-4650af747aaf7"></a> `sm100_gemm_f32_f32_f32_simt_align1_ptr_array`。C 的对齐常量 `kAlignmentC` 取 `1`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f32_f32_f32_simt_align1_ptr_array.cu#L281)

<a id="rule-b09181101d7e3"></a> `sm100_gemm_f32_f32_f32_simt_align1_ptr_array`。C 的对齐常量 `kAlignmentC` 取 `1`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f32_f32_f32_simt_align1_ptr_array.cu#L80)

<a id="rule-714ebfd045017"></a> `sm100_gemm_f32_f32_f32_simt_align1_ptr_array`。C 的对齐常量 `kAlignmentC` 取 `1`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f32_f32_f32_simt_align1_ptr_array.cu#L145)

<a id="rule-cf5328785513d"></a> `sm100_gemm_f32_f32_f32_simt_align1_ptr_array`。C 的对齐常量 `kAlignmentC` 取 `1`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f32_f32_f32_simt_align1_ptr_array.cu#L216)

<a id="rule-4e566297d09b6"></a> `sm100_gemm_f32_f32_f32_simt_align1_ptr_array`。C 的对齐常量 `kAlignmentC` 取 `1`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f32_f32_f32_simt_align1_ptr_array.cu#L281)

<a id="rule-7ecf2841bbf4c"></a> `sm100_gemm_bf16_bf16_bf16_tensor_op_f32_ptr_array`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_bf16_bf16_bf16_tensor_op_f32_ptr_array.cu#L78)

<a id="rule-84e53a9f38035"></a> `sm100_gemm_bf16_bf16_bf16_tensor_op_f32_ptr_array`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_bf16_bf16_bf16_tensor_op_f32_ptr_array.cu#L136)

<a id="rule-a56f51e48f81a"></a> `sm100_gemm_bf16_bf16_bf16_tensor_op_f32_ptr_array`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_bf16_bf16_bf16_tensor_op_f32_ptr_array.cu#L194)

<a id="rule-a1cb227fb52a3"></a> `sm100_gemm_bf16_bf16_bf16_tensor_op_f32_ptr_array`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_bf16_bf16_bf16_tensor_op_f32_ptr_array.cu#L252)

<a id="rule-af30c7560e137"></a> `sm100_gemm_bf16_bf16_bf16_tensor_op_f32_ptr_array`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_bf16_bf16_bf16_tensor_op_f32_ptr_array.cu#L310)

<a id="rule-a2a800ff48fe9"></a> `sm100_gemm_bf16_bf16_bf16_tensor_op_f32_ptr_array`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_bf16_bf16_bf16_tensor_op_f32_ptr_array.cu#L78)

<a id="rule-efd8f65f904da"></a> `sm100_gemm_bf16_bf16_bf16_tensor_op_f32_ptr_array`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_bf16_bf16_bf16_tensor_op_f32_ptr_array.cu#L136)

<a id="rule-20755b928d9d2"></a> `sm100_gemm_bf16_bf16_bf16_tensor_op_f32_ptr_array`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_bf16_bf16_bf16_tensor_op_f32_ptr_array.cu#L194)

<a id="rule-cb55d24d84fdf"></a> `sm100_gemm_bf16_bf16_bf16_tensor_op_f32_ptr_array`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_bf16_bf16_bf16_tensor_op_f32_ptr_array.cu#L252)

<a id="rule-6e006b0a5f87d"></a> `sm100_gemm_bf16_bf16_bf16_tensor_op_f32_ptr_array`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_bf16_bf16_bf16_tensor_op_f32_ptr_array.cu#L310)

<a id="rule-9ada948d3f4ad"></a> `sm100_gemm_f16_f16_f16_tensor_op_f16_ptr_array`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f16_ptr_array.cu#L78)

<a id="rule-39bf77d48b6ee"></a> `sm100_gemm_f16_f16_f16_tensor_op_f16_ptr_array`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f16_ptr_array.cu#L136)

<a id="rule-51ed9acb4f884"></a> `sm100_gemm_f16_f16_f16_tensor_op_f16_ptr_array`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f16_ptr_array.cu#L194)

<a id="rule-fd3888ddbb3db"></a> `sm100_gemm_f16_f16_f16_tensor_op_f16_ptr_array`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f16_ptr_array.cu#L252)

<a id="rule-c9999166ca2ec"></a> `sm100_gemm_f16_f16_f16_tensor_op_f16_ptr_array`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f16_ptr_array.cu#L310)

<a id="rule-f8d08c54eeafc"></a> `sm100_gemm_f16_f16_f16_tensor_op_f16_ptr_array`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f16_ptr_array.cu#L78)

<a id="rule-0d1fac83402a5"></a> `sm100_gemm_f16_f16_f16_tensor_op_f16_ptr_array`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f16_ptr_array.cu#L136)

<a id="rule-d4e79fede3dd5"></a> `sm100_gemm_f16_f16_f16_tensor_op_f16_ptr_array`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f16_ptr_array.cu#L194)

<a id="rule-5c96bd6a24435"></a> `sm100_gemm_f16_f16_f16_tensor_op_f16_ptr_array`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f16_ptr_array.cu#L252)

<a id="rule-cc38f43be037a"></a> `sm100_gemm_f16_f16_f16_tensor_op_f16_ptr_array`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f16_ptr_array.cu#L310)

<a id="rule-89a134a8e4c0a"></a> `sm100_gemm_f16_f16_f16_tensor_op_f32_group_gemm`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f32_group_gemm.cu#L78)

<a id="rule-446f17325268b"></a> `sm100_gemm_f16_f16_f16_tensor_op_f32_group_gemm`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f32_group_gemm.cu#L136)

<a id="rule-4f46ed3cb2796"></a> `sm100_gemm_f16_f16_f16_tensor_op_f32_group_gemm`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f32_group_gemm.cu#L194)

<a id="rule-4209a939a4436"></a> `sm100_gemm_f16_f16_f16_tensor_op_f32_group_gemm`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f32_group_gemm.cu#L252)

<a id="rule-51a934532680b"></a> `sm100_gemm_f16_f16_f16_tensor_op_f32_group_gemm`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f32_group_gemm.cu#L307)

<a id="rule-d2c9e75e726e5"></a> `sm100_gemm_f16_f16_f16_tensor_op_f32_group_gemm`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f32_group_gemm.cu#L365)

<a id="rule-bfb1fcca0168e"></a> `sm100_gemm_f16_f16_f16_tensor_op_f32_group_gemm`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f32_group_gemm.cu#L423)

<a id="rule-2e13c55d571bd"></a> `sm100_gemm_f16_f16_f16_tensor_op_f32_group_gemm`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f32_group_gemm.cu#L481)

<a id="rule-82151235aa745"></a> `sm100_gemm_f16_f16_f16_tensor_op_f32_group_gemm`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f32_group_gemm.cu#L539)

<a id="rule-add8a4f48c2be"></a> `sm100_gemm_f16_f16_f16_tensor_op_f32_group_gemm`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f32_group_gemm.cu#L78)

<a id="rule-573c0e2ad4f6e"></a> `sm100_gemm_f16_f16_f16_tensor_op_f32_group_gemm`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f32_group_gemm.cu#L136)

<a id="rule-df1766ed01400"></a> `sm100_gemm_f16_f16_f16_tensor_op_f32_group_gemm`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f32_group_gemm.cu#L194)

<a id="rule-8b9887d2301a5"></a> `sm100_gemm_f16_f16_f16_tensor_op_f32_group_gemm`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f32_group_gemm.cu#L252)

<a id="rule-38e7f17bef02f"></a> `sm100_gemm_f16_f16_f16_tensor_op_f32_group_gemm`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f32_group_gemm.cu#L307)

<a id="rule-87825e196ee17"></a> `sm100_gemm_f16_f16_f16_tensor_op_f32_group_gemm`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f32_group_gemm.cu#L365)

<a id="rule-b7e30b8943416"></a> `sm100_gemm_f16_f16_f16_tensor_op_f32_group_gemm`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f32_group_gemm.cu#L423)

<a id="rule-6f92de102b1d1"></a> `sm100_gemm_f16_f16_f16_tensor_op_f32_group_gemm`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f32_group_gemm.cu#L481)

<a id="rule-e1544097e98bf"></a> `sm100_gemm_f16_f16_f16_tensor_op_f32_group_gemm`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f32_group_gemm.cu#L539)

<a id="rule-87f22b66ee1ce"></a> `sm100_gemm_f16_f16_f16_tensor_op_f32_ptr_array`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f32_ptr_array.cu#L77)

<a id="rule-c56c46fdd2022"></a> `sm100_gemm_f16_f16_f16_tensor_op_f32_ptr_array`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f32_ptr_array.cu#L134)

<a id="rule-ad08f41b80ca1"></a> `sm100_gemm_f16_f16_f16_tensor_op_f32_ptr_array`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f32_ptr_array.cu#L192)

<a id="rule-9a60824fd9baf"></a> `sm100_gemm_f16_f16_f16_tensor_op_f32_ptr_array`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f32_ptr_array.cu#L250)

<a id="rule-3258392cae831"></a> `sm100_gemm_f16_f16_f16_tensor_op_f32_ptr_array`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f32_ptr_array.cu#L308)

<a id="rule-0a508b5285ccb"></a> `sm100_gemm_f16_f16_f16_tensor_op_f32_ptr_array`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f32_ptr_array.cu#L363)

<a id="rule-0be66ebd5dc40"></a> `sm100_gemm_f16_f16_f16_tensor_op_f32_ptr_array`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f32_ptr_array.cu#L421)

<a id="rule-c69a90fcc0fa7"></a> `sm100_gemm_f16_f16_f16_tensor_op_f32_ptr_array`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f32_ptr_array.cu#L479)

<a id="rule-938d38077d1ce"></a> `sm100_gemm_f16_f16_f16_tensor_op_f32_ptr_array`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f32_ptr_array.cu#L537)

<a id="rule-12f9ad8f4ba3f"></a> `sm100_gemm_f16_f16_f16_tensor_op_f32_ptr_array`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f32_ptr_array.cu#L595)

<a id="rule-d358786ae51dc"></a> `sm100_gemm_f16_f16_f16_tensor_op_f32_ptr_array`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f32_ptr_array.cu#L77)

<a id="rule-bc3d75ed52b40"></a> `sm100_gemm_f16_f16_f16_tensor_op_f32_ptr_array`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f32_ptr_array.cu#L134)

<a id="rule-f156503247f3f"></a> `sm100_gemm_f16_f16_f16_tensor_op_f32_ptr_array`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f32_ptr_array.cu#L192)

<a id="rule-3a60edda17ebe"></a> `sm100_gemm_f16_f16_f16_tensor_op_f32_ptr_array`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f32_ptr_array.cu#L250)

<a id="rule-fff8e0f1ecf52"></a> `sm100_gemm_f16_f16_f16_tensor_op_f32_ptr_array`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f32_ptr_array.cu#L308)

<a id="rule-ea0bf52406f3c"></a> `sm100_gemm_f16_f16_f16_tensor_op_f32_ptr_array`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f32_ptr_array.cu#L363)

<a id="rule-253cc666c5577"></a> `sm100_gemm_f16_f16_f16_tensor_op_f32_ptr_array`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f32_ptr_array.cu#L421)

<a id="rule-405a1589a909f"></a> `sm100_gemm_f16_f16_f16_tensor_op_f32_ptr_array`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f32_ptr_array.cu#L479)

<a id="rule-86f43a5d9fd3c"></a> `sm100_gemm_f16_f16_f16_tensor_op_f32_ptr_array`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f32_ptr_array.cu#L537)

<a id="rule-210c5b7cfb5aa"></a> `sm100_gemm_f16_f16_f16_tensor_op_f32_ptr_array`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f32_ptr_array.cu#L595)

<a id="rule-a46f3c2deb20a"></a> `sm100_gemm_f16_f16_f32_tensor_op_f32_ptr_array`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f16_f16_f32_tensor_op_f32_ptr_array.cu#L77)

<a id="rule-18f62a152e567"></a> `sm100_gemm_f16_f16_f32_tensor_op_f32_ptr_array`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f16_f16_f32_tensor_op_f32_ptr_array.cu#L134)

<a id="rule-72654687fedb0"></a> `sm100_gemm_f16_f16_f32_tensor_op_f32_ptr_array`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f16_f16_f32_tensor_op_f32_ptr_array.cu#L192)

<a id="rule-215276eae4b00"></a> `sm100_gemm_f16_f16_f32_tensor_op_f32_ptr_array`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f16_f16_f32_tensor_op_f32_ptr_array.cu#L250)

<a id="rule-55e228912e3e3"></a> `sm100_gemm_f16_f16_f32_tensor_op_f32_ptr_array`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f16_f16_f32_tensor_op_f32_ptr_array.cu#L308)

<a id="rule-1577a3268e771"></a> `sm100_gemm_f16_f16_f32_tensor_op_f32_ptr_array`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f16_f16_f32_tensor_op_f32_ptr_array.cu#L363)

<a id="rule-4119518ff2b3f"></a> `sm100_gemm_f16_f16_f32_tensor_op_f32_ptr_array`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f16_f16_f32_tensor_op_f32_ptr_array.cu#L421)

<a id="rule-1cd40331ceee9"></a> `sm100_gemm_f16_f16_f32_tensor_op_f32_ptr_array`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f16_f16_f32_tensor_op_f32_ptr_array.cu#L479)

<a id="rule-71094805e8680"></a> `sm100_gemm_f16_f16_f32_tensor_op_f32_ptr_array`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f16_f16_f32_tensor_op_f32_ptr_array.cu#L537)

<a id="rule-5d18e14645fe0"></a> `sm100_gemm_f16_f16_f32_tensor_op_f32_ptr_array`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f16_f16_f32_tensor_op_f32_ptr_array.cu#L595)

<a id="rule-6757e1d2072ba"></a> `sm100_gemm_f16_f16_f32_tensor_op_f32_ptr_array`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f16_f16_f32_tensor_op_f32_ptr_array.cu#L77)

<a id="rule-b9364398f894e"></a> `sm100_gemm_f16_f16_f32_tensor_op_f32_ptr_array`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f16_f16_f32_tensor_op_f32_ptr_array.cu#L134)

<a id="rule-ae8e2fb0deff9"></a> `sm100_gemm_f16_f16_f32_tensor_op_f32_ptr_array`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f16_f16_f32_tensor_op_f32_ptr_array.cu#L192)

<a id="rule-18cc26bad6244"></a> `sm100_gemm_f16_f16_f32_tensor_op_f32_ptr_array`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f16_f16_f32_tensor_op_f32_ptr_array.cu#L250)

<a id="rule-7eb1812135d94"></a> `sm100_gemm_f16_f16_f32_tensor_op_f32_ptr_array`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f16_f16_f32_tensor_op_f32_ptr_array.cu#L308)

<a id="rule-64c3d247cac0a"></a> `sm100_gemm_f16_f16_f32_tensor_op_f32_ptr_array`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f16_f16_f32_tensor_op_f32_ptr_array.cu#L363)

<a id="rule-1fdd52b76ac52"></a> `sm100_gemm_f16_f16_f32_tensor_op_f32_ptr_array`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f16_f16_f32_tensor_op_f32_ptr_array.cu#L421)

<a id="rule-49d8ecf2b42cb"></a> `sm100_gemm_f16_f16_f32_tensor_op_f32_ptr_array`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f16_f16_f32_tensor_op_f32_ptr_array.cu#L479)

<a id="rule-6f696b026f38a"></a> `sm100_gemm_f16_f16_f32_tensor_op_f32_ptr_array`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f16_f16_f32_tensor_op_f32_ptr_array.cu#L537)

<a id="rule-8d7c0d8590254"></a> `sm100_gemm_f16_f16_f32_tensor_op_f32_ptr_array`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f16_f16_f32_tensor_op_f32_ptr_array.cu#L595)

<a id="rule-df0f20f3c82e8"></a> `sm100_gemm_f32_f32_f32_tensor_op_f32_group_gemm`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f32_f32_f32_tensor_op_f32_group_gemm.cu#L78)

<a id="rule-d2e44a786993d"></a> `sm100_gemm_f32_f32_f32_tensor_op_f32_group_gemm`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f32_f32_f32_tensor_op_f32_group_gemm.cu#L136)

[返回SM100 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-d9935fe34)
