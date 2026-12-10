# SM50 · 输入与测试条件（9）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-37a012b7dc647"></a> `SM50_device_hgemm_nt / 128x256x8_32x64x1_8x8_4x8_4x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_nt_sm50.cu#L2119)

<a id="rule-bcbc373633889"></a> `SM50_device_hgemm_nt / 256x64x8_64x16x1_8x4_8x4_4x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_nt_sm50.cu#L2149)

<a id="rule-ba2803d1db602"></a> `SM50_device_hgemm_nt / 256x128x8_64x32x1_8x8_8x4_4x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_nt_sm50.cu#L2179)

<a id="rule-0cab88a1bc5c4"></a> `SM50_device_hgemm_nt / 8x32x8_8x32x1_2x4_4x8_1x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_nt_sm50.cu#L79)

<a id="rule-b723944b0b178"></a> `SM50_device_hgemm_nt / 16x32x8_16x32x1_4x4_4x8_1x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_nt_sm50.cu#L109)

<a id="rule-1b55937c4c3a7"></a> `SM50_device_hgemm_nt / 16x64x8_16x64x1_4x8_4x8_1x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_nt_sm50.cu#L139)

<a id="rule-660b1fb3d7bdd"></a> `SM50_device_hgemm_nt / 32x32x8_32x32x1_8x4_4x8_1x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_nt_sm50.cu#L169)

<a id="rule-0a15699acb470"></a> `SM50_device_hgemm_nt / 32x64x8_32x64x1_8x8_4x8_1x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_nt_sm50.cu#L199)

<a id="rule-39d81c479581e"></a> `SM50_device_hgemm_nt / 32x128x8_32x128x1_8x16_4x8_1x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_nt_sm50.cu#L229)

<a id="rule-ba126a0731d7b"></a> `SM50_device_hgemm_nt / 64x32x8_64x32x1_8x8_8x4_1x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_nt_sm50.cu#L259)

<a id="rule-273c4bd7d76c7"></a> `SM50_device_hgemm_nt / 64x64x8_64x64x1_16x8_4x8_1x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_nt_sm50.cu#L289)

<a id="rule-402cd5a5fa963"></a> `SM50_device_hgemm_nt / 128x32x8_128x32x1_16x8_8x4_1x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_nt_sm50.cu#L319)

<a id="rule-b449507549022"></a> `SM50_device_hgemm_nt / 8x32x8_8x16x1_2x2_4x8_1x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_nt_sm50.cu#L349)

<a id="rule-9f76f93dd43b5"></a> `SM50_device_hgemm_nt / 8x64x8_8x32x1_2x4_4x8_1x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_nt_sm50.cu#L379)

<a id="rule-8c964d88c395e"></a> `SM50_device_hgemm_nt / 16x32x8_16x16x1_4x2_4x8_1x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_nt_sm50.cu#L409)

<a id="rule-89a40154fb681"></a> `SM50_device_hgemm_nt / 16x64x8_16x32x1_4x4_4x8_1x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_nt_sm50.cu#L439)

<a id="rule-1820c1b9c353f"></a> `SM50_device_hgemm_nt / 16x128x8_16x64x1_4x8_4x8_1x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_nt_sm50.cu#L469)

<a id="rule-96dad36a3e0dc"></a> `SM50_device_hgemm_nt / 32x32x8_32x16x1_4x4_8x4_1x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_nt_sm50.cu#L499)

<a id="rule-f901cc1cf72ab"></a> `SM50_device_hgemm_nt / 32x64x8_32x32x1_8x4_4x8_1x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_nt_sm50.cu#L529)

<a id="rule-7f4329b2fcc26"></a> `SM50_device_hgemm_nt / 32x128x8_32x64x1_8x8_4x8_1x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_nt_sm50.cu#L559)

<a id="rule-c22f234ac9fbf"></a> `SM50_device_hgemm_nt / 32x256x8_32x128x1_8x16_4x8_1x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_nt_sm50.cu#L589)

<a id="rule-45de2a31058ba"></a> `SM50_device_hgemm_nt / 64x64x8_64x32x1_8x8_8x4_1x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_nt_sm50.cu#L619)

<a id="rule-75acef7f3cad8"></a> `SM50_device_hgemm_nt / 64x128x8_64x64x1_16x8_4x8_1x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_nt_sm50.cu#L649)

<a id="rule-59e235f588e6a"></a> `SM50_device_hgemm_nt / 32x32x8_16x32x1_4x4_4x8_2x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_nt_sm50.cu#L679)

<a id="rule-1413b13cc2cb5"></a> `SM50_device_hgemm_nt / 64x32x8_32x32x1_8x4_4x8_2x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_nt_sm50.cu#L709)

<a id="rule-f6e4d66dab5e7"></a> `SM50_device_hgemm_nt / 64x64x8_32x64x1_8x8_4x8_2x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_nt_sm50.cu#L739)

<a id="rule-9cc4ca3e688d2"></a> `SM50_device_hgemm_nt / 128x32x8_64x32x1_8x8_8x4_2x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_nt_sm50.cu#L769)

<a id="rule-22d84153f4b20"></a> `SM50_device_hgemm_nt / 128x64x8_64x64x1_16x8_4x8_2x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_nt_sm50.cu#L799)

<a id="rule-f44aa49c19ef5"></a> `SM50_device_hgemm_nt / 256x32x8_128x32x1_16x8_8x4_2x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_nt_sm50.cu#L829)

<a id="rule-2694fc3c5ff3c"></a> `SM50_device_hgemm_nt / 16x32x8_8x16x1_2x2_4x8_2x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_nt_sm50.cu#L859)

<a id="rule-6bd7aa9c21c2a"></a> `SM50_device_hgemm_nt / 16x64x8_8x32x1_2x4_4x8_2x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_nt_sm50.cu#L889)

<a id="rule-f3ba5980c7c56"></a> `SM50_device_hgemm_nt / 32x32x8_16x16x1_4x2_4x8_2x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_nt_sm50.cu#L919)

<a id="rule-6f1cb79b13040"></a> `SM50_device_hgemm_nt / 32x64x8_16x32x1_4x4_4x8_2x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_nt_sm50.cu#L949)

<a id="rule-ce4093e8ac5d3"></a> `SM50_device_hgemm_nt / 32x128x8_16x64x1_4x8_4x8_2x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_nt_sm50.cu#L979)

<a id="rule-a5c95ab93a175"></a> `SM50_device_hgemm_nt / 64x32x8_32x16x1_4x4_8x4_2x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_nt_sm50.cu#L1009)

<a id="rule-12b12229d5a65"></a> `SM50_device_hgemm_nt / 64x64x8_32x32x1_8x4_4x8_2x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_nt_sm50.cu#L1039)

<a id="rule-e9f95c2dbcae2"></a> `SM50_device_hgemm_nt / 64x128x8_32x64x1_8x8_4x8_2x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_nt_sm50.cu#L1069)

<a id="rule-94506d9305260"></a> `SM50_device_hgemm_nt / 64x256x8_32x128x1_8x16_4x8_2x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_nt_sm50.cu#L1099)

<a id="rule-2dee4b4dfe08e"></a> `SM50_device_hgemm_nt / 128x32x8_64x16x1_8x4_8x4_2x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_nt_sm50.cu#L1129)

<a id="rule-a08eaa587817a"></a> `SM50_device_hgemm_nt / 128x64x8_64x32x1_8x8_8x4_2x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_nt_sm50.cu#L1159)

<a id="rule-31724d149fe0e"></a> `SM50_device_hgemm_nt / 128x128x8_64x64x1_16x8_4x8_2x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_nt_sm50.cu#L1189)

<a id="rule-ec1465b45b372"></a> `SM50_device_hgemm_nt / 256x64x8_128x32x1_16x8_8x4_2x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_nt_sm50.cu#L1219)

<a id="rule-b2007b7454bd4"></a> `SM50_device_hgemm_nt / 16x64x16_8x16x1_2x2_4x8_2x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_nt_sm50.cu#L1249)

<a id="rule-3808e3fa282e4"></a> `SM50_device_hgemm_nt / 16x128x16_8x32x1_2x4_4x8_2x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_nt_sm50.cu#L1279)

<a id="rule-21634ebdefa00"></a> `SM50_device_hgemm_nt / 32x32x8_16x8x1_2x2_8x4_2x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_nt_sm50.cu#L1309)

<a id="rule-f858f2b92caf6"></a> `SM50_device_hgemm_nt / 32x64x8_16x16x1_4x2_4x8_2x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_nt_sm50.cu#L1339)

<a id="rule-58e0868483ba8"></a> `SM50_device_hgemm_nt / 32x128x8_16x32x1_4x4_4x8_2x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_nt_sm50.cu#L1369)

<a id="rule-89352a04c9170"></a> `SM50_device_hgemm_nt / 32x256x8_16x64x1_4x8_4x8_2x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_nt_sm50.cu#L1399)

<a id="rule-abe1b90bffd73"></a> `SM50_device_hgemm_nt / 64x64x8_32x16x1_4x4_8x4_2x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_nt_sm50.cu#L1429)

<a id="rule-a55012b0dfacc"></a> `SM50_device_hgemm_nt / 64x128x8_32x32x1_8x4_4x8_2x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_nt_sm50.cu#L1459)

<a id="rule-ab3b88ffda1ba"></a> `SM50_device_hgemm_nt / 64x256x8_32x64x1_8x8_4x8_2x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_nt_sm50.cu#L1489)

<a id="rule-4c16a95837a97"></a> `SM50_device_hgemm_nt / 128x128x8_64x32x1_8x8_8x4_2x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_nt_sm50.cu#L1519)

<a id="rule-128901d569d68"></a> `SM50_device_hgemm_nt / 128x256x8_64x64x1_16x8_4x8_2x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_nt_sm50.cu#L1549)

<a id="rule-eb74fe619a86d"></a> `SM50_device_hgemm_nt / 32x32x8_8x16x1_2x2_4x8_4x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_nt_sm50.cu#L1579)

<a id="rule-a95fa80a9ce97"></a> `SM50_device_hgemm_nt / 64x32x8_16x16x1_4x2_4x8_4x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_nt_sm50.cu#L1609)

<a id="rule-2c75b26fd0eb0"></a> `SM50_device_hgemm_nt / 64x64x8_16x32x1_4x4_4x8_4x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_nt_sm50.cu#L1639)

<a id="rule-1f78554292c51"></a> `SM50_device_hgemm_nt / 128x32x8_32x16x1_4x4_8x4_4x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_nt_sm50.cu#L1669)

<a id="rule-976ccb5376a63"></a> `SM50_device_hgemm_nt / 128x64x8_32x32x1_8x4_4x8_4x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_nt_sm50.cu#L1699)

<a id="rule-e21e0b1e3d463"></a> `SM50_device_hgemm_nt / 128x128x8_32x64x1_8x8_4x8_4x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_nt_sm50.cu#L1729)

<a id="rule-79ceafd08edb4"></a> `SM50_device_hgemm_nt / 256x32x8_64x16x1_8x4_8x4_4x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_nt_sm50.cu#L1759)

<a id="rule-299734c7e54e6"></a> `SM50_device_hgemm_nt / 256x64x8_64x32x1_8x8_8x4_4x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_nt_sm50.cu#L1789)

<a id="rule-f1f58be9cb7a4"></a> `SM50_device_hgemm_nt / 256x128x8_64x64x1_16x8_4x8_4x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_nt_sm50.cu#L1819)

<a id="rule-b5a9a28bc6726"></a> `SM50_device_hgemm_nt / 32x64x16_8x16x1_2x2_4x8_4x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_nt_sm50.cu#L1849)

<a id="rule-c25c416edb3b0"></a> `SM50_device_hgemm_nt / 32x128x16_8x32x1_2x4_4x8_4x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_nt_sm50.cu#L1879)

<a id="rule-788a5f3200c1e"></a> `SM50_device_hgemm_nt / 64x32x16_16x8x1_2x2_8x4_4x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_nt_sm50.cu#L1909)

<a id="rule-f404f5f861f75"></a> `SM50_device_hgemm_nt / 64x64x8_16x16x1_4x2_4x8_4x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_nt_sm50.cu#L1939)

<a id="rule-5ed3e3c678b32"></a> `SM50_device_hgemm_nt / 64x128x8_16x32x1_4x4_4x8_4x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_nt_sm50.cu#L1969)

<a id="rule-b1e76e5081512"></a> `SM50_device_hgemm_nt / 64x256x8_16x64x1_4x8_4x8_4x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_nt_sm50.cu#L1999)

<a id="rule-69b0c23b29d6a"></a> `SM50_device_hgemm_nt / 128x32x16_32x8x1_4x2_8x4_4x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_nt_sm50.cu#L2029)

<a id="rule-52cf6f0857ba1"></a> `SM50_device_hgemm_nt / 128x64x8_32x16x1_4x4_8x4_4x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_nt_sm50.cu#L2059)

<a id="rule-49cc8885c4483"></a> `SM50_device_hgemm_nt / 128x128x8_32x32x1_8x4_4x8_4x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_nt_sm50.cu#L2089)

<a id="rule-4c60d4f473728"></a> `SM50_device_hgemm_nt / 128x256x8_32x64x1_8x8_4x8_4x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_nt_sm50.cu#L2119)

<a id="rule-5b93e5cd0b27a"></a> `SM50_device_hgemm_nt / 256x64x8_64x16x1_8x4_8x4_4x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_nt_sm50.cu#L2149)

<a id="rule-6425d00b4a78e"></a> `SM50_device_hgemm_nt / 256x128x8_64x32x1_8x8_8x4_4x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_nt_sm50.cu#L2179)

<a id="rule-0fab3be1936f0"></a> `SM50_device_hgemm_tn / 8x32x8_8x32x1_2x4_4x8_1x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L79)

<a id="rule-0bded8e404482"></a> `SM50_device_hgemm_tn / 16x32x8_16x32x1_4x4_4x8_1x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L109)

<a id="rule-38136dfe649d4"></a> `SM50_device_hgemm_tn / 16x64x8_16x64x1_4x8_4x8_1x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L139)

<a id="rule-df3e1ff73d80d"></a> `SM50_device_hgemm_tn / 32x32x8_32x32x1_8x4_4x8_1x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L169)

<a id="rule-95c25443b33bb"></a> `SM50_device_hgemm_tn / 32x64x8_32x64x1_8x8_4x8_1x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L199)

<a id="rule-d4b2ae2ecc31d"></a> `SM50_device_hgemm_tn / 32x128x8_32x128x1_8x16_4x8_1x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L229)

<a id="rule-1f7c0ba4cb59c"></a> `SM50_device_hgemm_tn / 64x32x8_64x32x1_8x8_8x4_1x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L259)

<a id="rule-68b0efb061382"></a> `SM50_device_hgemm_tn / 64x64x8_64x64x1_16x8_4x8_1x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L289)

<a id="rule-7eb477d88d422"></a> `SM50_device_hgemm_tn / 128x32x8_128x32x1_16x8_8x4_1x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L319)

<a id="rule-ea74de1f8c539"></a> `SM50_device_hgemm_tn / 8x32x8_8x16x1_2x2_4x8_1x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L349)

<a id="rule-33eca35770f48"></a> `SM50_device_hgemm_tn / 8x64x8_8x32x1_2x4_4x8_1x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L379)

<a id="rule-fea51039aa6b2"></a> `SM50_device_hgemm_tn / 16x32x8_16x16x1_4x2_4x8_1x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L409)

<a id="rule-cf57f3a7580c0"></a> `SM50_device_hgemm_tn / 16x64x8_16x32x1_4x4_4x8_1x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L439)

<a id="rule-deb3c9143b5a7"></a> `SM50_device_hgemm_tn / 16x128x8_16x64x1_4x8_4x8_1x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L469)

<a id="rule-a3b74969bf260"></a> `SM50_device_hgemm_tn / 32x32x8_32x16x1_4x4_8x4_1x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L499)

<a id="rule-fb5461abb1189"></a> `SM50_device_hgemm_tn / 32x64x8_32x32x1_8x4_4x8_1x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L529)

<a id="rule-ddb0ec1382367"></a> `SM50_device_hgemm_tn / 32x128x8_32x64x1_8x8_4x8_1x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L559)

<a id="rule-38b9854c6fabb"></a> `SM50_device_hgemm_tn / 32x256x8_32x128x1_8x16_4x8_1x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L589)

<a id="rule-c51dccdb2a4c3"></a> `SM50_device_hgemm_tn / 64x64x8_64x32x1_8x8_8x4_1x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L619)

<a id="rule-e06a256d69b21"></a> `SM50_device_hgemm_tn / 64x128x8_64x64x1_16x8_4x8_1x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L649)

<a id="rule-e4e6b1b4d470e"></a> `SM50_device_hgemm_tn / 32x32x8_16x32x1_4x4_4x8_2x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L679)

<a id="rule-631fc58228118"></a> `SM50_device_hgemm_tn / 64x32x8_32x32x1_8x4_4x8_2x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L709)

<a id="rule-0495e59403b70"></a> `SM50_device_hgemm_tn / 64x64x8_32x64x1_8x8_4x8_2x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L739)

<a id="rule-bd6f69472b654"></a> `SM50_device_hgemm_tn / 128x32x8_64x32x1_8x8_8x4_2x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L769)

<a id="rule-6ed79629df0ac"></a> `SM50_device_hgemm_tn / 128x64x8_64x64x1_16x8_4x8_2x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L799)

<a id="rule-8aaf5e6e27c45"></a> `SM50_device_hgemm_tn / 256x32x8_128x32x1_16x8_8x4_2x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L829)

[返回SM50 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ba699996b)
