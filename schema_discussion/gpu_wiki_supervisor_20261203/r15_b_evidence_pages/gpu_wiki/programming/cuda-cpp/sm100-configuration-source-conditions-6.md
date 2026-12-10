# SM100 · 内核配置如何取值（6）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-46eeb07b67803"></a> `sm100_gemm_f32_f32_f32_tensor_op_f32_group_gemm`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f32_f32_f32_tensor_op_f32_group_gemm.cu#L194)

<a id="rule-249721c919811"></a> `sm100_gemm_f32_f32_f32_tensor_op_f32_group_gemm`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f32_f32_f32_tensor_op_f32_group_gemm.cu#L252)

<a id="rule-6e8a454ecf509"></a> `sm100_gemm_f32_f32_f32_tensor_op_f32_group_gemm`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f32_f32_f32_tensor_op_f32_group_gemm.cu#L308)

<a id="rule-0cc63d33a01ca"></a> `sm100_gemm_f32_f32_f32_tensor_op_f32_group_gemm`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f32_f32_f32_tensor_op_f32_group_gemm.cu#L366)

<a id="rule-0d994c14d5819"></a> `sm100_gemm_f32_f32_f32_tensor_op_f32_group_gemm`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f32_f32_f32_tensor_op_f32_group_gemm.cu#L424)

<a id="rule-1bd15dd37d599"></a> `sm100_gemm_f32_f32_f32_tensor_op_f32_group_gemm`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f32_f32_f32_tensor_op_f32_group_gemm.cu#L482)

<a id="rule-902016f856e63"></a> `sm100_gemm_f32_f32_f32_tensor_op_f32_group_gemm`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f32_f32_f32_tensor_op_f32_group_gemm.cu#L540)

<a id="rule-c063e7cb8cd82"></a> `sm100_gemm_f32_f32_f32_tensor_op_f32_group_gemm`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f32_f32_f32_tensor_op_f32_group_gemm.cu#L78)

<a id="rule-f5969d8281c12"></a> `sm100_gemm_f32_f32_f32_tensor_op_f32_group_gemm`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f32_f32_f32_tensor_op_f32_group_gemm.cu#L136)

<a id="rule-7ee600d3891b5"></a> `sm100_gemm_f32_f32_f32_tensor_op_f32_group_gemm`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f32_f32_f32_tensor_op_f32_group_gemm.cu#L194)

<a id="rule-2bd1567127a22"></a> `sm100_gemm_f32_f32_f32_tensor_op_f32_group_gemm`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f32_f32_f32_tensor_op_f32_group_gemm.cu#L252)

<a id="rule-aa6e4e4d7b62b"></a> `sm100_gemm_f32_f32_f32_tensor_op_f32_group_gemm`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f32_f32_f32_tensor_op_f32_group_gemm.cu#L308)

<a id="rule-e33bf747917d8"></a> `sm100_gemm_f32_f32_f32_tensor_op_f32_group_gemm`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f32_f32_f32_tensor_op_f32_group_gemm.cu#L366)

<a id="rule-97056e879067b"></a> `sm100_gemm_f32_f32_f32_tensor_op_f32_group_gemm`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f32_f32_f32_tensor_op_f32_group_gemm.cu#L424)

<a id="rule-dca8926090788"></a> `sm100_gemm_f32_f32_f32_tensor_op_f32_group_gemm`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f32_f32_f32_tensor_op_f32_group_gemm.cu#L482)

<a id="rule-f22e6eb823bd1"></a> `sm100_gemm_f32_f32_f32_tensor_op_f32_group_gemm`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f32_f32_f32_tensor_op_f32_group_gemm.cu#L540)

<a id="rule-70fafd7db47bb"></a> `sm100_gemm_f32_f32_f32_tensor_op_f32_ptr_array`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f32_f32_f32_tensor_op_f32_ptr_array.cu#L78)

<a id="rule-58d34c389e44c"></a> `sm100_gemm_f32_f32_f32_tensor_op_f32_ptr_array`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f32_f32_f32_tensor_op_f32_ptr_array.cu#L136)

<a id="rule-00dcd8b17d019"></a> `sm100_gemm_f32_f32_f32_tensor_op_f32_ptr_array`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f32_f32_f32_tensor_op_f32_ptr_array.cu#L194)

<a id="rule-e4b93513b8da6"></a> `sm100_gemm_f32_f32_f32_tensor_op_f32_ptr_array`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f32_f32_f32_tensor_op_f32_ptr_array.cu#L252)

<a id="rule-a363056200402"></a> `sm100_gemm_f32_f32_f32_tensor_op_f32_ptr_array`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f32_f32_f32_tensor_op_f32_ptr_array.cu#L310)

<a id="rule-7d044ba20d414"></a> `sm100_gemm_f32_f32_f32_tensor_op_f32_ptr_array`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f32_f32_f32_tensor_op_f32_ptr_array.cu#L366)

<a id="rule-75c1415c25fda"></a> `sm100_gemm_f32_f32_f32_tensor_op_f32_ptr_array`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f32_f32_f32_tensor_op_f32_ptr_array.cu#L424)

<a id="rule-976ec2b63524c"></a> `sm100_gemm_f32_f32_f32_tensor_op_f32_ptr_array`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f32_f32_f32_tensor_op_f32_ptr_array.cu#L482)

<a id="rule-39095abd83b10"></a> `sm100_gemm_f32_f32_f32_tensor_op_f32_ptr_array`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f32_f32_f32_tensor_op_f32_ptr_array.cu#L540)

<a id="rule-52b01ab711671"></a> `sm100_gemm_f32_f32_f32_tensor_op_f32_ptr_array`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f32_f32_f32_tensor_op_f32_ptr_array.cu#L598)

<a id="rule-c484112f5b827"></a> `sm100_gemm_f32_f32_f32_tensor_op_f32_ptr_array`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f32_f32_f32_tensor_op_f32_ptr_array.cu#L78)

<a id="rule-d450603e70d14"></a> `sm100_gemm_f32_f32_f32_tensor_op_f32_ptr_array`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f32_f32_f32_tensor_op_f32_ptr_array.cu#L136)

<a id="rule-602dbbb28a6d6"></a> `sm100_gemm_f32_f32_f32_tensor_op_f32_ptr_array`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f32_f32_f32_tensor_op_f32_ptr_array.cu#L194)

<a id="rule-8d427d4ebcca4"></a> `sm100_gemm_f32_f32_f32_tensor_op_f32_ptr_array`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f32_f32_f32_tensor_op_f32_ptr_array.cu#L252)

<a id="rule-a951f17b114f3"></a> `sm100_gemm_f32_f32_f32_tensor_op_f32_ptr_array`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f32_f32_f32_tensor_op_f32_ptr_array.cu#L310)

<a id="rule-72eab454993af"></a> `sm100_gemm_f32_f32_f32_tensor_op_f32_ptr_array`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f32_f32_f32_tensor_op_f32_ptr_array.cu#L366)

<a id="rule-211b6c884fc3f"></a> `sm100_gemm_f32_f32_f32_tensor_op_f32_ptr_array`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f32_f32_f32_tensor_op_f32_ptr_array.cu#L424)

<a id="rule-0a2fac639f4d7"></a> `sm100_gemm_f32_f32_f32_tensor_op_f32_ptr_array`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f32_f32_f32_tensor_op_f32_ptr_array.cu#L482)

<a id="rule-237a8ec7f8fc9"></a> `sm100_gemm_f32_f32_f32_tensor_op_f32_ptr_array`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f32_f32_f32_tensor_op_f32_ptr_array.cu#L540)

<a id="rule-058f189ad9466"></a> `sm100_gemm_f32_f32_f32_tensor_op_f32_ptr_array`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f32_f32_f32_tensor_op_f32_ptr_array.cu#L598)

<a id="rule-d0d7ac5c16720"></a> `sm100_gemm_f32_f32_f32_simt_align1`。D 的对齐常量 `kAlignmentD` 取 `1`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f32_f32_f32_simt_align1.cu#L81)

<a id="rule-759866b48df23"></a> `sm100_gemm_f32_f32_f32_simt_align1`。D 的对齐常量 `kAlignmentD` 取 `1`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f32_f32_f32_simt_align1.cu#L144)

<a id="rule-1999ca2dc0688"></a> `sm100_gemm_f32_f32_f32_simt_align1`。D 的对齐常量 `kAlignmentD` 取 `1`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f32_f32_f32_simt_align1.cu#L213)

<a id="rule-0d42c6fc33de2"></a> `sm100_gemm_f32_f32_f32_simt_align1`。D 的对齐常量 `kAlignmentD` 取 `1`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f32_f32_f32_simt_align1.cu#L276)

<a id="rule-712cee828159a"></a> `sm100_gemm_f32_f32_f32_simt_align1`。D 的对齐常量 `kAlignmentD` 取 `1`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f32_f32_f32_simt_align1.cu#L81)

<a id="rule-b8a3a3cfdc17f"></a> `sm100_gemm_f32_f32_f32_simt_align1`。D 的对齐常量 `kAlignmentD` 取 `1`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f32_f32_f32_simt_align1.cu#L144)

<a id="rule-df0df151943ba"></a> `sm100_gemm_f32_f32_f32_simt_align1`。D 的对齐常量 `kAlignmentD` 取 `1`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f32_f32_f32_simt_align1.cu#L213)

<a id="rule-13aaa9bdd4900"></a> `sm100_gemm_f32_f32_f32_simt_align1`。D 的对齐常量 `kAlignmentD` 取 `1`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f32_f32_f32_simt_align1.cu#L276)

<a id="rule-9e66df4079472"></a> `sm100_gemm_f32_f32_f32_simt_align1_bias_relu`。D 的对齐常量 `kAlignmentD` 取 `1`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f32_f32_f32_simt_align1_bias_relu.cu#L76)

<a id="rule-ddf04da29bfc3"></a> `sm100_gemm_f32_f32_f32_simt_align1_bias_relu`。D 的对齐常量 `kAlignmentD` 取 `1`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f32_f32_f32_simt_align1_bias_relu.cu#L146)

<a id="rule-0e640987ea96a"></a> `sm100_gemm_f32_f32_f32_simt_align1_bias_relu`。D 的对齐常量 `kAlignmentD` 取 `1`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f32_f32_f32_simt_align1_bias_relu.cu#L216)

<a id="rule-7a89adba13ac2"></a> `sm100_gemm_f32_f32_f32_simt_align1_bias_relu`。D 的对齐常量 `kAlignmentD` 取 `1`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f32_f32_f32_simt_align1_bias_relu.cu#L286)

<a id="rule-48e301ff2dc12"></a> `sm100_gemm_f32_f32_f32_simt_align1_bias_relu`。D 的对齐常量 `kAlignmentD` 取 `1`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f32_f32_f32_simt_align1_bias_relu.cu#L76)

<a id="rule-8ca885af28f3e"></a> `sm100_gemm_f32_f32_f32_simt_align1_bias_relu`。D 的对齐常量 `kAlignmentD` 取 `1`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f32_f32_f32_simt_align1_bias_relu.cu#L146)

<a id="rule-d982078b8501a"></a> `sm100_gemm_f32_f32_f32_simt_align1_bias_relu`。D 的对齐常量 `kAlignmentD` 取 `1`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f32_f32_f32_simt_align1_bias_relu.cu#L216)

<a id="rule-4467369c8afd6"></a> `sm100_gemm_f32_f32_f32_simt_align1_bias_relu`。D 的对齐常量 `kAlignmentD` 取 `1`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f32_f32_f32_simt_align1_bias_relu.cu#L286)

<a id="rule-bf5ef90560d64"></a> `sm100_gemm_f32_f32_f32_simt_align1_ptr_array`。D 的对齐常量 `kAlignmentD` 取 `1`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f32_f32_f32_simt_align1_ptr_array.cu#L81)

<a id="rule-6729ff2132126"></a> `sm100_gemm_f32_f32_f32_simt_align1_ptr_array`。D 的对齐常量 `kAlignmentD` 取 `1`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f32_f32_f32_simt_align1_ptr_array.cu#L146)

<a id="rule-904ecdb8bac9e"></a> `sm100_gemm_f32_f32_f32_simt_align1_ptr_array`。D 的对齐常量 `kAlignmentD` 取 `1`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f32_f32_f32_simt_align1_ptr_array.cu#L217)

<a id="rule-88d62a81cba57"></a> `sm100_gemm_f32_f32_f32_simt_align1_ptr_array`。D 的对齐常量 `kAlignmentD` 取 `1`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f32_f32_f32_simt_align1_ptr_array.cu#L282)

<a id="rule-a5cc0ab1ca4b6"></a> `sm100_gemm_f32_f32_f32_simt_align1_ptr_array`。D 的对齐常量 `kAlignmentD` 取 `1`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f32_f32_f32_simt_align1_ptr_array.cu#L81)

<a id="rule-632b4775953fb"></a> `sm100_gemm_f32_f32_f32_simt_align1_ptr_array`。D 的对齐常量 `kAlignmentD` 取 `1`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f32_f32_f32_simt_align1_ptr_array.cu#L146)

<a id="rule-73e0c8f125fd5"></a> `sm100_gemm_f32_f32_f32_simt_align1_ptr_array`。D 的对齐常量 `kAlignmentD` 取 `1`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f32_f32_f32_simt_align1_ptr_array.cu#L217)

<a id="rule-6a3f13ef117ce"></a> `sm100_gemm_f32_f32_f32_simt_align1_ptr_array`。D 的对齐常量 `kAlignmentD` 取 `1`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f32_f32_f32_simt_align1_ptr_array.cu#L282)

<a id="rule-9aca27c5bc472"></a> `gemm_groupwise_sm100`。MMA 的 SM 参与数 `MMA_SM` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/gemm_groupwise_sm100.cu#L53)

<a id="rule-c429f48cf7731"></a> `group_gemm_fp8_groupwise_sm100`。MMA 的 SM 参与数 `MMA_SM` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/group_gemm_fp8_groupwise_sm100.cu#L25)

<a id="rule-e7002052458ec"></a> `group_gemm_mxfp4_groupwise_sm100`。MMA 的 SM 参与数 `MMA_SM` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/group_gemm_mxfp4_groupwise_sm100.cu#L25)

<a id="rule-a740dfb40b91e"></a> `gemm_groupwise_sm100`。MMA 的 SM 参与数 `MMA_SM` 取 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/gemm_groupwise_sm100.cu#L56)

<a id="rule-7a5463c24cf9d"></a> `group_gemm_fp8_groupwise_sm100`。MMA 的 SM 参与数 `MMA_SM` 取 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/group_gemm_fp8_groupwise_sm100.cu#L28)

<a id="rule-c26c9cd973860"></a> `group_gemm_mxfp4_groupwise_sm100`。MMA 的 SM 参与数 `MMA_SM` 取 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/group_gemm_mxfp4_groupwise_sm100.cu#L28)

<a id="rule-df82a034a0763"></a> `sm100_shapes`。cluster 配置 `SM100_CLUSTER_SHAPES_2SM` 取 `{tuple(DynamicClusterShape): 0, (2, 1, 1): 1, (2, 2, 1): 2, (4, 1, 1): 2, (2, 4, 1): 3, (4, 2, 1): 3, (8, 1, 1): 6, (4, 4, 1): 4}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/sm100_shapes.py#L67)

<a id="rule-2d38f5447f4d1"></a> `sm100_shapes`。cluster 配置 `SM100_CLUSTER_SHAPES_2SM` 取 `{tuple(DynamicClusterShape): 0, (2, 1, 1): 1, (2, 2, 1): 2, (4, 1, 1): 2, (2, 4, 1): 3, (4, 2, 1): 3, (8, 1, 1): 6, (4, 4, 1): 4}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/sm100_shapes.py#L67)

<a id="rule-80361a45ca27e"></a> `sm100_shapes`。cluster 配置 `SM100_CLUSTER_SHAPES_2SM` 取 `{tuple(DynamicClusterShape): 0, (2, 1, 1): 1, (2, 2, 1): 2, (4, 1, 1): 2, (2, 4, 1): 3, (4, 2, 1): 3, (8, 1, 1): 6, (4, 4, 1): 4}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/sm100_shapes.py#L67)

<a id="rule-7a8f9e6c05517"></a> `group_gemm_mxfp4_groupwise_sm100`。tile 配置 `TILE_K` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/group_gemm_mxfp4_groupwise_sm100.cu#L67)

<a id="rule-ff1141b70c004"></a> `group_gemm_mxfp4_groupwise_sm100`。tile 配置 `TILE_K` 取 `256`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/group_gemm_mxfp4_groupwise_sm100.cu#L70)

<a id="rule-32f0de56f2802"></a> `group_gemm_mxfp4_groupwise_sm100`。tile 配置 `TILE_M` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/group_gemm_mxfp4_groupwise_sm100.cu#L38)

<a id="rule-2bc59ca6d0c2f"></a> `group_gemm_mxfp4_groupwise_sm100`。tile 配置 `TILE_N` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/group_gemm_mxfp4_groupwise_sm100.cu#L51)

<a id="rule-6d39b1ac2902d"></a> `group_gemm_mxfp4_groupwise_sm100`。tile 配置 `TILE_N` 取 `192`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/group_gemm_mxfp4_groupwise_sm100.cu#L54)

<a id="rule-c8c71910cef81"></a> `group_gemm_mxfp4_groupwise_sm100`。tile 配置 `TILE_N` 取 `256`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/group_gemm_mxfp4_groupwise_sm100.cu#L57)

<a id="rule-f84c2670f40de"></a> `group_gemm_mxfp4_groupwise_sm100`。tile 配置 `TILE_N` 取 `64`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/group_gemm_mxfp4_groupwise_sm100.cu#L48)

<a id="rule-d1e7827e3e954"></a> `kda_fully_fused_sm100_wip`。warp 配置 `ENABLE_MMA_WARP_PRINT` 取 `False`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L79)

<a id="rule-dd9f7fbf6d2cf"></a> `sm100_shapes`。几何形状 `SM100_MMA_SHAPES_MXF4NVF4_DENSE_1SM` 取 `{(128, 64, 64): 1, (128, 128, 64): 0, (128, 192, 64): 1, (128, 256, 64): 0}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/sm100_shapes.py#L343)

<a id="rule-825b30994f8d6"></a> `sm100_shapes`。几何形状 `SM100_MMA_SHAPES_MXF4NVF4_DENSE_1SM` 取 `{(128, 64, 64): 1, (128, 128, 64): 0, (128, 192, 64): 1, (128, 256, 64): 0}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/sm100_shapes.py#L328)

<a id="rule-c8f3904922dd2"></a> `sm100_shapes`。几何形状 `SM100_MMA_SHAPES_MXF4NVF4_DENSE_1SM` 取 `{(128, 64, 64): 1, (128, 128, 64): 0, (128, 192, 64): 1, (128, 256, 64): 0}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/sm100_shapes.py#L343)

<a id="rule-858679aacc3b5"></a> `sm100_shapes`。几何形状 `SM100_MMA_SHAPES_MXF4NVF4_DENSE_2SM` 取 `{(256, 64, 64): 1, (256, 128, 64): 0, (256, 192, 64): 1, (256, 256, 64): 0}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/sm100_shapes.py#L357)

<a id="rule-49a8e2578c932"></a> `sm100_shapes`。几何形状 `SM100_MMA_SHAPES_MXF4NVF4_DENSE_2SM` 取 `{(256, 64, 64): 1, (256, 128, 64): 0, (256, 192, 64): 1, (256, 256, 64): 0}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/sm100_shapes.py#L335)

<a id="rule-b3e58a63bd4d2"></a> `sm100_shapes`。几何形状 `SM100_MMA_SHAPES_MXF4NVF4_DENSE_2SM` 取 `{(256, 64, 64): 1, (256, 128, 64): 0, (256, 192, 64): 1, (256, 256, 64): 0}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/sm100_shapes.py#L357)

<a id="rule-0b4ceb00c7505"></a> `sm100_shapes`。几何形状 `SM100_MMA_SHAPES_MXF4NVF4_SPARSE_1SM` 取 `{(128, 128, 64): 0, (128, 256, 64): 0}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/sm100_shapes.py#L351)

<a id="rule-6e93ea3886ac3"></a> `sm100_shapes`。几何形状 `SM100_MMA_SHAPES_MXF4NVF4_SPARSE_1SM` 取 `{(128, 128, 64): 0, (128, 256, 64): 0}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/sm100_shapes.py#L351)

<a id="rule-a7cbb3be6e3d1"></a> `sm100_shapes`。几何形状 `SM100_MMA_SHAPES_MXF4NVF4_SPARSE_2SM` 取 `{(256, 128, 64): 0, (256, 256, 64): 0}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/sm100_shapes.py#L367)

<a id="rule-25ebf0b3fc136"></a> `sm100_shapes`。几何形状 `SM100_MMA_SHAPES_MXF4NVF4_SPARSE_2SM` 取 `{(256, 128, 64): 0, (256, 256, 64): 0}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/sm100_shapes.py#L367)

<a id="rule-266620bbe8bf7"></a> `sm100_shapes`。几何形状 `SM100_MMA_SHAPES_MXF8F6F4_DENSE_1SM` 取 `{(128, 64, 32): 1, (128, 128, 32): 0, (128, 192, 32): 1, (128, 256, 32): 0}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/sm100_shapes.py#L310)

<a id="rule-3644041b902c6"></a> `sm100_shapes`。几何形状 `SM100_MMA_SHAPES_MXF8F6F4_DENSE_1SM` 取 `{(128, 64, 32): 1, (128, 128, 32): 0, (128, 192, 32): 1, (128, 256, 32): 0}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/sm100_shapes.py#L310)

<a id="rule-26763dc564310"></a> `sm100_shapes`。几何形状 `SM100_MMA_SHAPES_MXF8F6F4_DENSE_1SM` 取 `{(128, 64, 32): 1, (128, 128, 32): 0, (128, 192, 32): 1, (128, 256, 32): 0}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/sm100_shapes.py#L310)

<a id="rule-d37a51216042a"></a> `sm100_shapes`。几何形状 `SM100_MMA_SHAPES_MXF8F6F4_DENSE_2SM` 取 `{(256, 64, 32): 1, (256, 128, 32): 0, (256, 192, 32): 1, (256, 256, 32): 0}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/sm100_shapes.py#L324)

<a id="rule-e4d852eeeeca4"></a> `sm100_shapes`。几何形状 `SM100_MMA_SHAPES_MXF8F6F4_DENSE_2SM` 取 `{(256, 64, 32): 1, (256, 128, 32): 0, (256, 192, 32): 1, (256, 256, 32): 0}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/sm100_shapes.py#L318)

<a id="rule-01bed3ad9ac8d"></a> `sm100_shapes`。几何形状 `SM100_MMA_SHAPES_MXF8F6F4_DENSE_2SM` 取 `{(256, 64, 32): 1, (256, 128, 32): 0, (256, 192, 32): 1, (256, 256, 32): 0}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/sm100_shapes.py#L324)

<a id="rule-80c805b7a8208"></a> `sm100_shapes`。几何形状 `SM100_MMA_SHAPES_MXF8F6F4_SPARSE_1SM` 取 `{(128, 128, 32): 0, (128, 192, 32): 1, (128, 256, 32): 0}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/sm100_shapes.py#L318)

<a id="rule-0054343f5cc5f"></a> `sm100_shapes`。几何形状 `SM100_MMA_SHAPES_MXF8F6F4_SPARSE_1SM` 取 `{(128, 128, 32): 0, (128, 192, 32): 1, (128, 256, 32): 0}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/sm100_shapes.py#L318)

<a id="rule-b42ed78417b03"></a> `sm100_shapes`。几何形状 `SM100_MMA_SHAPES_MXF8F6F4_SPARSE_2SM` 取 `{(256, 128, 32): 0, (256, 192, 32): 1, (256, 256, 32): 0}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/sm100_shapes.py#L334)

<a id="rule-de50c144a4b73"></a> `sm100_shapes`。几何形状 `SM100_MMA_SHAPES_MXF8F6F4_SPARSE_2SM` 取 `{(256, 128, 32): 0, (256, 192, 32): 1, (256, 256, 32): 0}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/sm100_shapes.py#L334)

<a id="rule-9d0bc13973385"></a> `sm100_sp_gemm_f16_f16_f32_f32_f32_streamk`。对齐要求 `ALIGNMENT_C` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f16_f16_f32_f32_f32_streamk.cu#L62)

<a id="rule-93c831cd92c7d"></a> `sm100_sp_gemm_f16_f16_f32_f32_f32_streamk`。对齐要求 `ALIGNMENT_C` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f16_f16_f32_f32_f32_streamk.cu#L104)

<a id="rule-423e1a8acaab3"></a> `sm100_sp_gemm_f16_f16_f32_f32_f32_streamk`。对齐要求 `ALIGNMENT_C` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f16_f16_f32_f32_f32_streamk.cu#L147)

[返回SM100 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-d9935fe34)
