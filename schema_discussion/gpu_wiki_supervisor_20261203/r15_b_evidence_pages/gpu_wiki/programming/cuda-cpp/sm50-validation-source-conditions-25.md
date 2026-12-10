# SM50 · 输入与测试条件（25）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-d44c39d2bf26a"></a> `SM50_device_qgemm_tn / 16x32x8_16x32x1_4x4_4x8_1x1`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_qgemm_tn_sm50.cu#L109)

<a id="rule-5a49f3c42171d"></a> `SM50_device_qgemm_tn / 8x32x8_8x16x1_2x2_4x8_1x2`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_qgemm_tn_sm50.cu#L139)

<a id="rule-3608c71b06b40"></a> `SM50_device_qgemm_tn / 8x64x8_8x32x1_2x4_4x8_1x2`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_qgemm_tn_sm50.cu#L169)

<a id="rule-f64c8520faf09"></a> `SM50_device_qgemm_tn / 16x32x8_16x16x1_4x2_4x8_1x2`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_qgemm_tn_sm50.cu#L199)

<a id="rule-b11e23e42e590"></a> `SM50_device_qgemm_tn / 16x64x8_16x32x1_4x4_4x8_1x2`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_qgemm_tn_sm50.cu#L229)

<a id="rule-473fe8e710561"></a> `SM50_device_qgemm_tn / 32x32x8_32x16x1_4x4_8x4_1x2`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_qgemm_tn_sm50.cu#L259)

<a id="rule-6682596957fce"></a> `SM50_device_qgemm_tn / 32x32x8_16x32x1_4x4_4x8_2x1`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_qgemm_tn_sm50.cu#L289)

<a id="rule-622ff7c956398"></a> `SM50_device_qgemm_tn / 16x32x8_8x16x1_2x2_4x8_2x2`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_qgemm_tn_sm50.cu#L319)

<a id="rule-cf4cc53a8a0b9"></a> `SM50_device_qgemm_tn / 16x64x8_8x32x1_2x4_4x8_2x2`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_qgemm_tn_sm50.cu#L349)

<a id="rule-68e936553cd02"></a> `SM50_device_qgemm_tn / 32x32x8_16x16x1_4x2_4x8_2x2`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_qgemm_tn_sm50.cu#L379)

<a id="rule-3dd2de64139cb"></a> `SM50_device_qgemm_tn / 32x64x8_16x32x1_4x4_4x8_2x2`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_qgemm_tn_sm50.cu#L409)

<a id="rule-f70d156920d1e"></a> `SM50_device_qgemm_tn / 64x32x8_32x16x1_4x4_8x4_2x2`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_qgemm_tn_sm50.cu#L439)

<a id="rule-4b2ce5d752bfe"></a> `SM50_device_qgemm_tn / 16x64x16_8x16x1_2x2_4x8_2x4`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_qgemm_tn_sm50.cu#L469)

<a id="rule-5d770958c660f"></a> `SM50_device_qgemm_tn / 32x32x8_16x8x1_2x2_8x4_2x4`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_qgemm_tn_sm50.cu#L499)

<a id="rule-bf83cd67a698c"></a> `SM50_device_qgemm_tn / 32x64x8_16x16x1_4x2_4x8_2x4`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_qgemm_tn_sm50.cu#L529)

<a id="rule-a8bb0a5288766"></a> `SM50_device_qgemm_tn / 32x128x8_16x32x1_4x4_4x8_2x4`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_qgemm_tn_sm50.cu#L559)

<a id="rule-51f68dac4ec99"></a> `SM50_device_qgemm_tn / 64x64x8_32x16x1_4x4_8x4_2x4`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_qgemm_tn_sm50.cu#L589)

<a id="rule-3000e8adaa31b"></a> `SM50_device_qgemm_tn / 32x32x8_8x16x1_2x2_4x8_4x2`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_qgemm_tn_sm50.cu#L619)

<a id="rule-3a406a000ae7f"></a> `SM50_device_qgemm_tn / 64x32x8_16x16x1_4x2_4x8_4x2`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_qgemm_tn_sm50.cu#L649)

<a id="rule-c365f230c053d"></a> `SM50_device_qgemm_tn / 64x64x8_16x32x1_4x4_4x8_4x2`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_qgemm_tn_sm50.cu#L679)

<a id="rule-0f6dbea47dfb6"></a> `SM50_device_qgemm_tn / 128x32x8_32x16x1_4x4_8x4_4x2`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_qgemm_tn_sm50.cu#L709)

<a id="rule-bb481cd06f6bb"></a> `SM50_device_qgemm_tn / 32x64x16_8x16x1_2x2_4x8_4x4`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_qgemm_tn_sm50.cu#L739)

<a id="rule-bf8249af221eb"></a> `SM50_device_qgemm_tn / 64x32x16_16x8x1_2x2_8x4_4x4`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_qgemm_tn_sm50.cu#L769)

<a id="rule-67440733c5e2f"></a> `SM50_device_qgemm_tn / 64x64x8_16x16x1_4x2_4x8_4x4`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_qgemm_tn_sm50.cu#L799)

<a id="rule-cdd35e569514a"></a> `SM50_device_qgemm_tn / 64x128x8_16x32x1_4x4_4x8_4x4`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_qgemm_tn_sm50.cu#L829)

<a id="rule-6052f210f05a2"></a> `SM50_device_qgemm_tn / 128x64x8_32x16x1_4x4_8x4_4x4`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_qgemm_tn_sm50.cu#L859)

<a id="rule-5e699fe6a5bbd"></a> `SM50_device_qgemm_tt / 8x32x8_8x32x1_2x4_4x8_1x1`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_qgemm_tt_sm50.cu#L79)

<a id="rule-20826885b4310"></a> `SM50_device_qgemm_tt / 16x32x8_16x32x1_4x4_4x8_1x1`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_qgemm_tt_sm50.cu#L109)

<a id="rule-6bc7ce30db837"></a> `SM50_device_qgemm_tt / 8x32x8_8x16x1_2x2_4x8_1x2`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_qgemm_tt_sm50.cu#L139)

<a id="rule-152ee7ea8e05c"></a> `SM50_device_qgemm_tt / 8x64x8_8x32x1_2x4_4x8_1x2`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_qgemm_tt_sm50.cu#L169)

<a id="rule-16612e6ed7e8d"></a> `SM50_device_qgemm_tt / 16x32x8_16x16x1_4x2_4x8_1x2`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_qgemm_tt_sm50.cu#L199)

<a id="rule-e1333314b27e7"></a> `SM50_device_qgemm_tt / 16x64x8_16x32x1_4x4_4x8_1x2`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_qgemm_tt_sm50.cu#L229)

<a id="rule-21de487eca61d"></a> `SM50_device_qgemm_tt / 32x32x8_32x16x1_4x4_8x4_1x2`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_qgemm_tt_sm50.cu#L259)

<a id="rule-e5cd592da9b11"></a> `SM50_device_qgemm_tt / 32x32x8_16x32x1_4x4_4x8_2x1`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_qgemm_tt_sm50.cu#L289)

<a id="rule-88276f49a54b6"></a> `SM50_device_qgemm_tt / 16x32x8_8x16x1_2x2_4x8_2x2`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_qgemm_tt_sm50.cu#L319)

<a id="rule-ac83b303f1eb7"></a> `SM50_device_qgemm_tt / 16x64x8_8x32x1_2x4_4x8_2x2`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_qgemm_tt_sm50.cu#L349)

<a id="rule-370a5f68cd545"></a> `SM50_device_qgemm_tt / 32x32x8_16x16x1_4x2_4x8_2x2`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_qgemm_tt_sm50.cu#L379)

<a id="rule-6242958be5c3d"></a> `SM50_device_qgemm_tt / 32x64x8_16x32x1_4x4_4x8_2x2`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_qgemm_tt_sm50.cu#L409)

<a id="rule-48480c4f3cb34"></a> `SM50_device_qgemm_tt / 64x32x8_32x16x1_4x4_8x4_2x2`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_qgemm_tt_sm50.cu#L439)

<a id="rule-39729e7523bbb"></a> `SM50_device_qgemm_tt / 16x64x16_8x16x1_2x2_4x8_2x4`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_qgemm_tt_sm50.cu#L469)

<a id="rule-8645e9abd1ae7"></a> `SM50_device_qgemm_tt / 32x32x8_16x8x1_2x2_8x4_2x4`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_qgemm_tt_sm50.cu#L499)

<a id="rule-ba9cceaa2599d"></a> `SM50_device_qgemm_tt / 32x64x8_16x16x1_4x2_4x8_2x4`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_qgemm_tt_sm50.cu#L529)

<a id="rule-1b30f1aa84a34"></a> `SM50_device_qgemm_tt / 32x128x8_16x32x1_4x4_4x8_2x4`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_qgemm_tt_sm50.cu#L559)

<a id="rule-dfeebacc13ff1"></a> `SM50_device_qgemm_tt / 64x64x8_32x16x1_4x4_8x4_2x4`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_qgemm_tt_sm50.cu#L589)

<a id="rule-1ba5e17c1a0ca"></a> `SM50_device_qgemm_tt / 32x32x8_8x16x1_2x2_4x8_4x2`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_qgemm_tt_sm50.cu#L619)

<a id="rule-079798798ffdc"></a> `SM50_device_qgemm_tt / 64x32x8_16x16x1_4x2_4x8_4x2`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_qgemm_tt_sm50.cu#L649)

<a id="rule-2461c58069f79"></a> `SM50_device_qgemm_tt / 64x64x8_16x32x1_4x4_4x8_4x2`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_qgemm_tt_sm50.cu#L679)

<a id="rule-533c9b83eb263"></a> `SM50_device_qgemm_tt / 128x32x8_32x16x1_4x4_8x4_4x2`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_qgemm_tt_sm50.cu#L709)

<a id="rule-3d69a616d7b61"></a> `SM50_device_qgemm_tt / 32x64x16_8x16x1_2x2_4x8_4x4`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_qgemm_tt_sm50.cu#L739)

<a id="rule-29dbce44617ce"></a> `SM50_device_qgemm_tt / 64x32x16_16x8x1_2x2_8x4_4x4`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_qgemm_tt_sm50.cu#L769)

<a id="rule-02e908e02dba4"></a> `SM50_device_qgemm_tt / 64x64x8_16x16x1_4x2_4x8_4x4`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_qgemm_tt_sm50.cu#L799)

<a id="rule-f702806ec2612"></a> `SM50_device_qgemm_tt / 64x128x8_16x32x1_4x4_4x8_4x4`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_qgemm_tt_sm50.cu#L829)

<a id="rule-bc34d03e5c227"></a> `SM50_device_qgemm_tt / 128x64x8_32x16x1_4x4_8x4_4x4`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_qgemm_tt_sm50.cu#L859)

<a id="rule-baf15a0ad0d5f"></a> `SM50_device_qgemm_tt / 8x32x8_8x32x1_2x4_4x8_1x1`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_tt_sm50.cu#L79)

<a id="rule-7d1afde703c1f"></a> `SM50_device_qgemm_tt / 16x32x8_16x32x1_4x4_4x8_1x1`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_tt_sm50.cu#L109)

<a id="rule-11d007834b256"></a> `SM50_device_qgemm_tt / 8x32x8_8x16x1_2x2_4x8_1x2`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_tt_sm50.cu#L139)

<a id="rule-282a9cc56333f"></a> `SM50_device_qgemm_tt / 8x64x8_8x32x1_2x4_4x8_1x2`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_tt_sm50.cu#L169)

<a id="rule-987fc31213c1e"></a> `SM50_device_qgemm_tt / 16x32x8_16x16x1_4x2_4x8_1x2`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_tt_sm50.cu#L199)

<a id="rule-e5fc662c06a95"></a> `SM50_device_qgemm_tt / 16x64x8_16x32x1_4x4_4x8_1x2`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_tt_sm50.cu#L229)

<a id="rule-b262d81eed762"></a> `SM50_device_qgemm_tt / 32x32x8_32x16x1_4x4_8x4_1x2`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_tt_sm50.cu#L259)

<a id="rule-ff23a2154f443"></a> `SM50_device_qgemm_tt / 32x32x8_16x32x1_4x4_4x8_2x1`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_tt_sm50.cu#L289)

<a id="rule-56d9b600afd25"></a> `SM50_device_qgemm_tt / 16x32x8_8x16x1_2x2_4x8_2x2`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_tt_sm50.cu#L319)

<a id="rule-d75edf7713d31"></a> `SM50_device_qgemm_tt / 16x64x8_8x32x1_2x4_4x8_2x2`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_tt_sm50.cu#L349)

<a id="rule-66c0e07b69446"></a> `SM50_device_qgemm_tt / 32x32x8_16x16x1_4x2_4x8_2x2`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_tt_sm50.cu#L379)

<a id="rule-ccc5dc6aa4adf"></a> `SM50_device_qgemm_tt / 32x64x8_16x32x1_4x4_4x8_2x2`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_tt_sm50.cu#L409)

<a id="rule-c676f19f2566f"></a> `SM50_device_qgemm_tt / 64x32x8_32x16x1_4x4_8x4_2x2`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_tt_sm50.cu#L439)

<a id="rule-96a069f051c52"></a> `SM50_device_qgemm_tt / 16x64x16_8x16x1_2x2_4x8_2x4`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_tt_sm50.cu#L469)

<a id="rule-e6b77185daaa9"></a> `SM50_device_qgemm_tt / 32x32x8_16x8x1_2x2_8x4_2x4`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_tt_sm50.cu#L499)

<a id="rule-041619e9960e1"></a> `SM50_device_qgemm_tt / 32x64x8_16x16x1_4x2_4x8_2x4`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_tt_sm50.cu#L529)

<a id="rule-2a2489427b790"></a> `SM50_device_qgemm_tt / 32x128x8_16x32x1_4x4_4x8_2x4`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_tt_sm50.cu#L559)

<a id="rule-a1a0ef4e29fc2"></a> `SM50_device_qgemm_tt / 64x64x8_32x16x1_4x4_8x4_2x4`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_tt_sm50.cu#L589)

<a id="rule-36c9b3113ab29"></a> `SM50_device_qgemm_tt / 32x32x8_8x16x1_2x2_4x8_4x2`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_tt_sm50.cu#L619)

<a id="rule-96943224a1420"></a> `SM50_device_qgemm_tt / 64x32x8_16x16x1_4x2_4x8_4x2`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_tt_sm50.cu#L649)

<a id="rule-4b9fe16e572f4"></a> `SM50_device_qgemm_tt / 64x64x8_16x32x1_4x4_4x8_4x2`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_tt_sm50.cu#L679)

<a id="rule-18353b9c22cdb"></a> `SM50_device_qgemm_tt / 128x32x8_32x16x1_4x4_8x4_4x2`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_tt_sm50.cu#L709)

<a id="rule-300be794e5d08"></a> `SM50_device_qgemm_tt / 32x64x16_8x16x1_2x2_4x8_4x4`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_tt_sm50.cu#L739)

<a id="rule-752e1b38480cc"></a> `SM50_device_qgemm_tt / 64x32x16_16x8x1_2x2_8x4_4x4`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_tt_sm50.cu#L769)

<a id="rule-5771e30eb9839"></a> `SM50_device_qgemm_tt / 64x64x8_16x16x1_4x2_4x8_4x4`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_tt_sm50.cu#L799)

<a id="rule-2ec27468f2d6a"></a> `SM50_device_qgemm_tt / 64x128x8_16x32x1_4x4_4x8_4x4`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_tt_sm50.cu#L829)

<a id="rule-11629ff8816fc"></a> `SM50_device_qgemm_tt / 128x64x8_32x16x1_4x4_8x4_4x4`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_tt_sm50.cu#L859)

[返回SM50 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ba699996b)
