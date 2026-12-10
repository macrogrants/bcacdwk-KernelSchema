# SM100 · 内核配置如何取值（83）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-f21424ccabab9"></a> `cutlass3x_sm100_sptensorop_spgemm_e4m3_e3m2_f32_f16_f16_256x256x256_0_tnt_align32_q_2sm`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。A 的对齐常量 `kAlignmentA` 取 `32`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f8_f6_f32_f16_f16_tn.cu#L279)

<a id="rule-f5a0f68b3d1c2"></a> `cutlass3x_sm100_sptensorop_spgemm_e4m3_e3m2_f32_f16_f16_256x256x256_0_tnt_align32_q_2sm`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。B 的对齐常量 `kAlignmentB` 取 `128`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f8_f6_f32_f16_f16_tn.cu#L280)

<a id="rule-d88c747a0158f"></a> `cutlass3x_sm100_sptensorop_spgemm_e4m3_e3m2_f32_f16_f16_256x256x256_0_tnt_align32_q_2sm`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。B 的对齐常量 `kAlignmentB` 取 `128`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f8_f6_f32_f16_f16_tn.cu#L280)

<a id="rule-5b9c6749b2499"></a> `cutlass3x_sm100_sptensorop_spgemm_e4m3_e3m2_f32_f16_f16_256x256x256_0_tnt_align32_q_2sm`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f8_f6_f32_f16_f16_tn.cu#L282)

<a id="rule-0f84aefb48293"></a> `cutlass3x_sm100_sptensorop_spgemm_e4m3_e3m2_f32_f16_f16_256x256x256_0_tnt_align32_q_2sm`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f8_f6_f32_f16_f16_tn.cu#L282)

<a id="rule-4ee1633fac6a7"></a> `cutlass3x_sm100_sptensorop_spgemm_e4m3_e3m2_f32_f16_f16_256x256x256_0_tnt_align32_q_2sm`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f8_f6_f32_f16_f16_tn.cu#L281)

<a id="rule-2aab0830c5c42"></a> `cutlass3x_sm100_sptensorop_spgemm_e4m3_e3m2_f32_f16_f16_256x256x256_0_tnt_align32_q_2sm`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f8_f6_f32_f16_f16_tn.cu#L281)

<a id="rule-a00ca4a550ad6"></a> `cutlass3x_sm100_sptensorop_spgemm_e4m3_e3m2_f32_void_f16_128x128x256_0_tnt_align32_q_1sm`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。A 的对齐常量 `kAlignmentA` 取 `32`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f8_f6_f32_f16_f16_tn.cu#L394)

<a id="rule-302b096266b77"></a> `cutlass3x_sm100_sptensorop_spgemm_e4m3_e3m2_f32_void_f16_128x128x256_0_tnt_align32_q_1sm`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。A 的对齐常量 `kAlignmentA` 取 `32`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f8_f6_f32_f16_f16_tn.cu#L394)

<a id="rule-1f8dea597e948"></a> `cutlass3x_sm100_sptensorop_spgemm_e4m3_e3m2_f32_void_f16_128x128x256_0_tnt_align32_q_1sm`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。B 的对齐常量 `kAlignmentB` 取 `128`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f8_f6_f32_f16_f16_tn.cu#L395)

<a id="rule-fd5af16eabc4e"></a> `cutlass3x_sm100_sptensorop_spgemm_e4m3_e3m2_f32_void_f16_128x128x256_0_tnt_align32_q_1sm`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。B 的对齐常量 `kAlignmentB` 取 `128`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f8_f6_f32_f16_f16_tn.cu#L395)

<a id="rule-2263ffecbaff1"></a> `cutlass3x_sm100_sptensorop_spgemm_e4m3_e3m2_f32_void_f16_128x128x256_0_tnt_align32_q_1sm`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f8_f6_f32_f16_f16_tn.cu#L397)

<a id="rule-571e18f24ab04"></a> `cutlass3x_sm100_sptensorop_spgemm_e4m3_e3m2_f32_void_f16_128x128x256_0_tnt_align32_q_1sm`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f8_f6_f32_f16_f16_tn.cu#L397)

<a id="rule-5a05dfd2e99a4"></a> `cutlass3x_sm100_sptensorop_spgemm_e4m3_e3m2_f32_void_f16_128x128x256_0_tnt_align32_q_1sm`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f8_f6_f32_f16_f16_tn.cu#L396)

<a id="rule-485a36165e689"></a> `cutlass3x_sm100_sptensorop_spgemm_e4m3_e3m2_f32_void_f16_128x128x256_0_tnt_align32_q_1sm`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f8_f6_f32_f16_f16_tn.cu#L396)

<a id="rule-a0d3a0f71c595"></a> `cutlass3x_sm100_sptensorop_spgemm_e4m3_e3m2_f32_void_f16_128x256x256_0_tnt_align32_q_1sm`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。A 的对齐常量 `kAlignmentA` 取 `32`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f8_f6_f32_f16_f16_tn.cu#L464)

<a id="rule-1902086e0d8ee"></a> `cutlass3x_sm100_sptensorop_spgemm_e4m3_e3m2_f32_void_f16_128x256x256_0_tnt_align32_q_1sm`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。A 的对齐常量 `kAlignmentA` 取 `32`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f8_f6_f32_f16_f16_tn.cu#L464)

<a id="rule-407ba3155c8e9"></a> `cutlass3x_sm100_sptensorop_spgemm_e4m3_e3m2_f32_void_f16_128x256x256_0_tnt_align32_q_1sm`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。B 的对齐常量 `kAlignmentB` 取 `128`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f8_f6_f32_f16_f16_tn.cu#L465)

<a id="rule-d720182ff6961"></a> `cutlass3x_sm100_sptensorop_spgemm_e4m3_e3m2_f32_void_f16_128x256x256_0_tnt_align32_q_1sm`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。B 的对齐常量 `kAlignmentB` 取 `128`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f8_f6_f32_f16_f16_tn.cu#L465)

<a id="rule-1723e77bd4dbd"></a> `cutlass3x_sm100_sptensorop_spgemm_e4m3_e3m2_f32_void_f16_128x256x256_0_tnt_align32_q_1sm`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f8_f6_f32_f16_f16_tn.cu#L467)

<a id="rule-5623a0eb5bba0"></a> `cutlass3x_sm100_sptensorop_spgemm_e4m3_e3m2_f32_void_f16_128x256x256_0_tnt_align32_q_1sm`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f8_f6_f32_f16_f16_tn.cu#L467)

<a id="rule-009f335868907"></a> `cutlass3x_sm100_sptensorop_spgemm_e4m3_e3m2_f32_void_f16_128x256x256_0_tnt_align32_q_1sm`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f8_f6_f32_f16_f16_tn.cu#L466)

<a id="rule-457211346a970"></a> `cutlass3x_sm100_sptensorop_spgemm_e4m3_e3m2_f32_void_f16_128x256x256_0_tnt_align32_q_1sm`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f8_f6_f32_f16_f16_tn.cu#L466)

<a id="rule-9f1a0fff2aed4"></a> `cutlass3x_sm100_sptensorop_spgemm_e4m3_e3m2_f32_void_f16_256x128x256_0_tnt_align32_q_2sm`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。A 的对齐常量 `kAlignmentA` 取 `32`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f8_f6_f32_f16_f16_tn.cu#L534)

<a id="rule-28a059d690b40"></a> `cutlass3x_sm100_sptensorop_spgemm_e4m3_e3m2_f32_void_f16_256x128x256_0_tnt_align32_q_2sm`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。A 的对齐常量 `kAlignmentA` 取 `32`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f8_f6_f32_f16_f16_tn.cu#L534)

<a id="rule-41cfaeb783627"></a> `cutlass3x_sm100_sptensorop_spgemm_e4m3_e3m2_f32_void_f16_256x128x256_0_tnt_align32_q_2sm`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。B 的对齐常量 `kAlignmentB` 取 `128`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f8_f6_f32_f16_f16_tn.cu#L535)

<a id="rule-3f61fd442446f"></a> `cutlass3x_sm100_sptensorop_spgemm_e4m3_e3m2_f32_void_f16_256x128x256_0_tnt_align32_q_2sm`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。B 的对齐常量 `kAlignmentB` 取 `128`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f8_f6_f32_f16_f16_tn.cu#L535)

<a id="rule-5a7176dd758d8"></a> `cutlass3x_sm100_sptensorop_spgemm_e4m3_e3m2_f32_void_f16_256x128x256_0_tnt_align32_q_2sm`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f8_f6_f32_f16_f16_tn.cu#L537)

<a id="rule-e52808ab57edb"></a> `cutlass3x_sm100_sptensorop_spgemm_e4m3_e3m2_f32_void_f16_256x128x256_0_tnt_align32_q_2sm`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f8_f6_f32_f16_f16_tn.cu#L537)

<a id="rule-59dda9de11878"></a> `cutlass3x_sm100_sptensorop_spgemm_e4m3_e3m2_f32_void_f16_256x128x256_0_tnt_align32_q_2sm`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f8_f6_f32_f16_f16_tn.cu#L536)

<a id="rule-6579336fa70f6"></a> `cutlass3x_sm100_sptensorop_spgemm_e4m3_e3m2_f32_void_f16_256x128x256_0_tnt_align32_q_2sm`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f8_f6_f32_f16_f16_tn.cu#L536)

<a id="rule-ca1f81330118c"></a> `cutlass3x_sm100_sptensorop_spgemm_e4m3_e3m2_f32_void_f16_256x256x256_0_tnt_align32_q_2sm`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。A 的对齐常量 `kAlignmentA` 取 `32`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f8_f6_f32_f16_f16_tn.cu#L604)

<a id="rule-0a67bc4e789b6"></a> `cutlass3x_sm100_sptensorop_spgemm_e4m3_e3m2_f32_void_f16_256x256x256_0_tnt_align32_q_2sm`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。A 的对齐常量 `kAlignmentA` 取 `32`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f8_f6_f32_f16_f16_tn.cu#L604)

<a id="rule-948dce2b279c9"></a> `cutlass3x_sm100_sptensorop_spgemm_e4m3_e3m2_f32_void_f16_256x256x256_0_tnt_align32_q_2sm`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。B 的对齐常量 `kAlignmentB` 取 `128`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f8_f6_f32_f16_f16_tn.cu#L605)

<a id="rule-ea6fde6de0cce"></a> `cutlass3x_sm100_sptensorop_spgemm_e4m3_e3m2_f32_void_f16_256x256x256_0_tnt_align32_q_2sm`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。B 的对齐常量 `kAlignmentB` 取 `128`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f8_f6_f32_f16_f16_tn.cu#L605)

<a id="rule-85e54a8143ced"></a> `cutlass3x_sm100_sptensorop_spgemm_e4m3_e3m2_f32_void_f16_256x256x256_0_tnt_align32_q_2sm`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f8_f6_f32_f16_f16_tn.cu#L607)

<a id="rule-1712430bbe7ec"></a> `cutlass3x_sm100_sptensorop_spgemm_e4m3_e3m2_f32_void_f16_256x256x256_0_tnt_align32_q_2sm`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f8_f6_f32_f16_f16_tn.cu#L607)

<a id="rule-3aa33a05439c7"></a> `cutlass3x_sm100_sptensorop_spgemm_e4m3_e3m2_f32_void_f16_256x256x256_0_tnt_align32_q_2sm`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f8_f6_f32_f16_f16_tn.cu#L606)

<a id="rule-94c3df47ca4d2"></a> `cutlass3x_sm100_sptensorop_spgemm_e4m3_e3m2_f32_void_f16_256x256x256_0_tnt_align32_q_2sm`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f8_f6_f32_f16_f16_tn.cu#L606)

<a id="rule-80ee655a9c7f3"></a> `float2x2`。线程数 `NUM_THREADS` 取 `128 + 128 + 128`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/sparse/fwd/head64/config.h#L36)

<a id="rule-fcbe502d60a41"></a> `main`。数据类型 `(dtype, device)` 取 `(torch.bfloat16, 'cuda')`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L3140)

<a id="rule-91620c6edd72a"></a> `main`。数据类型 `(dtype, device)` 取 `(torch.bfloat16, 'cuda')`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L1891)

<a id="rule-b57a4e81e7561"></a> `main`。缩放项 `scale` 取 `1.0 / D ** 0.5`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L3293)

<a id="rule-4c17cae4d93a3"></a> `main`。分支 `args.scale is None`。缩放项 `args.scale` 取 `args.K ** (-0.5)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L3130)

<a id="rule-4c9ef912d6fc6"></a> `main`。分支 `args.scale is None`。缩放项 `args.scale` 取 `args.K ** (-0.5)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L1883)

<a id="rule-1e2a4bd8e737d"></a> `mma_ws_ss_m64n128_call`。缩放项 `scale` 取 `0 if not is_accum else 1`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L247)

<a id="rule-fe2fa2a24b775"></a> `mma_ws_ss_m64n128_call`。缩放项 `scale` 取 `1`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L254)

<a id="rule-cd97a8a21d112"></a> `mma_ws_ss_m64n128_k_k_call`。缩放项 `scale` 取 `0 if not is_accum else 1`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L270)

<a id="rule-d915744650820"></a> `mma_ws_ss_m64n128_k_k_call`。缩放项 `scale` 取 `1`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L277)

<a id="rule-e792b3dba90fe"></a> `mma_ws_ss_m64n128_mn_mn_call`。缩放项 `scale` 取 `0 if not is_accum else 1`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L293)

<a id="rule-285f78895c5e7"></a> `mma_ws_ss_m64n128_mn_mn_call`。缩放项 `scale` 取 `1`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L300)

<a id="rule-11ce8587db3ca"></a> `mma_ws_ss_m64n64_k_k_call`。缩放项 `scale` 取 `0 if not is_accum else 1`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L316)

<a id="rule-9ede875aad50f"></a> `mma_ws_ss_m64n64_k_k_call`。缩放项 `scale` 取 `1`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L323)

<a id="rule-8fac7b3e71fe6"></a> `mma_ws_ss_m64n64_mn_mn_call`。缩放项 `scale` 取 `0 if not is_accum else 1`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L339)

<a id="rule-f54c618b86310"></a> `mma_ws_ss_m64n64_mn_mn_call`。缩放项 `scale` 取 `1`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L346)

<a id="rule-2d5e3a3daba29"></a> `sdpa`。分支 `softmax_scale is None`。缩放项 `softmax_scale` 取 `query.shape[-1] ** (-0.5)`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/tests/test_fmha_sm100.py#L38)

<a id="rule-665dca5578185"></a> `test_blockscaled_mxfp8_varlen_k`。cluster 配置 `cluster_shape_mn` 取 `(1, 1)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_gemm_sm100_blockscaled.py#L777)

<a id="rule-07524f3bc31af"></a> `test_blockscaled_mxfp8_varlen_k`。tile 配置 `mma_tiler_mn` 取 `(128, 128)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_gemm_sm100_blockscaled.py#L776)

<a id="rule-bdba17ad3e14b"></a> `test_blockscaled_mxfp8_varlen_m_nonaligned`。cluster 配置 `cluster_shape_mn` 取 `(1, 1)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_gemm_sm100_blockscaled.py#L712)

<a id="rule-2f0667667dc71"></a> `test_blockscaled_mxfp8_varlen_m_nonaligned`。tile 配置 `mma_tiler_mn` 取 `(128, 128)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_gemm_sm100_blockscaled.py#L711)

<a id="rule-b598f56808558"></a> `test_blockscaled_mxfp8_varlen_m_nonaligned`。步幅 `expected_b_stride0` 取 `1 if b_major == 'n' else k`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_gemm_sm100_blockscaled.py#L726)

<a id="rule-8ddfb0818b37e"></a> `test_flash_attention`。缩放项 `softmax_scale` 取 `(d + 100) ** (-0.5)`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/tests/test_fmha_sm100.py#L77)

<a id="rule-1b02894523cce"></a> `test_mxfp8_interface`。几何形状 `shape_A` 取 `(L, M, K) if batched else (M, K)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_gemm_sm100_blockscaled.py#L583)

<a id="rule-0e6da5f806d9a"></a> `test_mxfp8_interface`。几何形状 `shape_W` 取 `(L, N, K) if batched else (N, K)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_gemm_sm100_blockscaled.py#L585)

<a id="rule-11989c857d20c"></a> `tmem_e_frg::make`。MMA 组织 `M_MMA` 取 `decltype(size<0,0>(tmem_shape))::value`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L602)

<a id="rule-8d615785c9a59"></a> `tmem_e_frg::make`。MMA 组织 `M_MMA` 取 `decltype(size<0,0>(tmem_shape))::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L606)

<a id="rule-140f8c429ddf4"></a> `tmem_e_frg::make`。MMA 组织 `M_MMA` 取 `decltype(size<0,0>(tmem_shape))::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L602)

<a id="rule-b2fcbf0ce7b42"></a> `tmem_e_frg::make`。MMA 组织 `M_MMA` 取 `decltype(size<0,0>(tmem_shape))::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L602)

<a id="rule-b361ea82010ab"></a> `tmem_e_frg::make`。MMA 组织 `M_MMA` 取 `decltype(size<0,0>(tmem_shape))::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L569)

<a id="rule-d1c87c4a0608a"></a> `tmem_e_frg::make`。MMA 组织 `N_MMA` 取 `decltype(size<0,1>(tmem_shape))::value`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L603)

<a id="rule-5dd03d8aa3d1b"></a> `tmem_e_frg::make`。MMA 组织 `N_MMA` 取 `decltype(size<0,1>(tmem_shape))::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L607)

<a id="rule-ef64a52ffe19a"></a> `tmem_e_frg::make`。MMA 组织 `N_MMA` 取 `decltype(size<0,1>(tmem_shape))::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L603)

<a id="rule-0ad9c49770988"></a> `tmem_e_frg::make`。MMA 组织 `N_MMA` 取 `decltype(size<0,1>(tmem_shape))::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L603)

<a id="rule-a891fe8a4141b"></a> `tmem_e_frg::make`。MMA 组织 `N_MMA` 取 `decltype(size<0,1>(tmem_shape))::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L570)

<a id="rule-0a3358ac13916"></a> `tmem_e_frg_ws::make`。MMA 组织 `M_MMA` 取 `decltype(size<0,0>(tmem_shape))::value`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L680)

<a id="rule-aa44ec7e6cf23"></a> `tmem_e_frg_ws::make`。MMA 组织 `M_MMA` 取 `decltype(size<0,0>(tmem_shape))::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L684)

<a id="rule-058972658fa97"></a> `tmem_e_frg_ws::make`。MMA 组织 `M_MMA` 取 `decltype(size<0,0>(tmem_shape))::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L680)

<a id="rule-16c447e075e9d"></a> `tmem_e_frg_ws::make`。MMA 组织 `M_MMA` 取 `decltype(size<0,0>(tmem_shape))::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L680)

<a id="rule-f13da7c477309"></a> `tmem_e_frg_ws::make`。MMA 组织 `M_MMA` 取 `decltype(size<0,0>(tmem_shape))::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L647)

<a id="rule-fe069986d1330"></a> `tmem_e_frg_ws::make`。MMA 组织 `N_MMA` 取 `decltype(size<0,1>(tmem_shape))::value`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L681)

<a id="rule-44e1ce36c8225"></a> `tmem_e_frg_ws::make`。MMA 组织 `N_MMA` 取 `decltype(size<0,1>(tmem_shape))::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L685)

<a id="rule-6a433e17b918b"></a> `tmem_e_frg_ws::make`。MMA 组织 `N_MMA` 取 `decltype(size<0,1>(tmem_shape))::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L681)

<a id="rule-bba104fa5ed5c"></a> `tmem_e_frg_ws::make`。MMA 组织 `N_MMA` 取 `decltype(size<0,1>(tmem_shape))::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L681)

<a id="rule-053d7de85daab"></a> `tmem_e_frg_ws::make`。MMA 组织 `N_MMA` 取 `decltype(size<0,1>(tmem_shape))::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L648)

<a id="rule-ad96261390c53"></a> `tmem_frg::make`。MMA 组织 `M_MMA` 取 `decltype(size<0,0>(tmem_shape))::value`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L487)

<a id="rule-e948cff4d08c4"></a> `tmem_frg::make`。MMA 组织 `M_MMA` 取 `decltype(size<0,0>(tmem_shape))::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L491)

<a id="rule-10f2e944f8ded"></a> `tmem_frg::make`。MMA 组织 `M_MMA` 取 `decltype(size<0,0>(tmem_shape))::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L487)

<a id="rule-2316e27a87bc1"></a> `tmem_frg::make`。MMA 组织 `M_MMA` 取 `decltype(size<0,0>(tmem_shape))::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L487)

<a id="rule-de338993d0ddc"></a> `tmem_frg::make`。MMA 组织 `M_MMA` 取 `decltype(size<0,0>(tmem_shape))::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L454)

<a id="rule-ad75c69d11baf"></a> `tmem_frg::make`。MMA 组织 `N_MMA` 取 `decltype(size<0,1>(tmem_shape))::value`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L488)

<a id="rule-c3ff5ec2c4a2e"></a> `tmem_frg::make`。MMA 组织 `N_MMA` 取 `decltype(size<0,1>(tmem_shape))::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L492)

<a id="rule-bf83a4810d140"></a> `tmem_frg::make`。MMA 组织 `N_MMA` 取 `decltype(size<0,1>(tmem_shape))::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L488)

<a id="rule-67bae5e8e5b07"></a> `tmem_frg::make`。MMA 组织 `N_MMA` 取 `decltype(size<0,1>(tmem_shape))::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L488)

<a id="rule-ecce5123cc1b9"></a> `tmem_frg::make`。MMA 组织 `N_MMA` 取 `decltype(size<0,1>(tmem_shape))::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L455)

<a id="rule-5db3128fa4c3e"></a> `tmem_frg::make`。分支 `条件分支 (N_SM == 1)，条件分支 (M_MMA == 64)`。步幅 `tile_stride` 取 `TmemAlloc == UMMA::TmemAllocMode::Interleaved ? 1 : 2`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L510)

<a id="rule-bc0f51ac8756f"></a> `tmem_frg::make`。分支 `条件分支 (N_SM == 1)，条件分支 (M_MMA == 64)`。步幅 `tile_stride` 取 `TmemAlloc == UMMA::TmemAllocMode::Interleaved ? 1 : 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L514)

<a id="rule-07f4b3d4c298a"></a> `tmem_frg::make`。分支 `条件分支 (N_SM == 1)，条件分支 (M_MMA == 64)`。步幅 `tile_stride` 取 `TmemAlloc == UMMA::TmemAllocMode::Interleaved ? 1 : 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L510)

<a id="rule-25ade0d7aefe0"></a> `tmem_frg::make`。分支 `条件分支 (N_SM == 1)，条件分支 (M_MMA == 64)`。步幅 `tile_stride` 取 `TmemAlloc == UMMA::TmemAllocMode::Interleaved ? 1 : 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L510)

<a id="rule-4adac13a0d9b3"></a> `tmem_frg::make`。分支 `条件分支 (N_SM == 1)，条件分支 (M_MMA == 64)`。步幅 `tile_stride` 取 `TmemAlloc == UMMA::TmemAllocMode::Interleaved ? 1 : 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L477)

<a id="rule-27a3ee8686f07"></a> `tmem_frg_ws::make`。MMA 组织 `M_MMA` 取 `decltype(size<0,0>(tmem_shape))::value`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L902)

[返回SM100 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-d9935fe34)
