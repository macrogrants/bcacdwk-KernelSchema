# SM50 · 输入与测试条件（11）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-0a6b8f9370ff4"></a> `SM50_device_hgemm_tn / 128x128x8_32x64x1_8x8_4x8_4x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L1729)

<a id="rule-d32715b456901"></a> `SM50_device_hgemm_tn / 256x32x8_64x16x1_8x4_8x4_4x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L1759)

<a id="rule-c761dfeee8a6c"></a> `SM50_device_hgemm_tn / 256x64x8_64x32x1_8x8_8x4_4x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L1789)

<a id="rule-80ec19f5e04cb"></a> `SM50_device_hgemm_tn / 256x128x8_64x64x1_16x8_4x8_4x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L1819)

<a id="rule-3fcc6deca5c8e"></a> `SM50_device_hgemm_tn / 32x64x16_8x16x1_2x2_4x8_4x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L1849)

<a id="rule-b4090223d580a"></a> `SM50_device_hgemm_tn / 32x128x16_8x32x1_2x4_4x8_4x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L1879)

<a id="rule-f56dcdf249119"></a> `SM50_device_hgemm_tn / 64x32x16_16x8x1_2x2_8x4_4x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L1909)

<a id="rule-3eaeb9fb83cd1"></a> `SM50_device_hgemm_tn / 64x64x8_16x16x1_4x2_4x8_4x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L1939)

<a id="rule-a06b54de53295"></a> `SM50_device_hgemm_tn / 64x128x8_16x32x1_4x4_4x8_4x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L1969)

<a id="rule-8fa28e30d7c82"></a> `SM50_device_hgemm_tn / 64x256x8_16x64x1_4x8_4x8_4x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L1999)

<a id="rule-fe05b494a8ba2"></a> `SM50_device_hgemm_tn / 128x32x16_32x8x1_4x2_8x4_4x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L2029)

<a id="rule-00656dbaeb1bc"></a> `SM50_device_hgemm_tn / 128x64x8_32x16x1_4x4_8x4_4x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L2059)

<a id="rule-6e018bedb5171"></a> `SM50_device_hgemm_tn / 128x128x8_32x32x1_8x4_4x8_4x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L2089)

<a id="rule-66ddce44a951d"></a> `SM50_device_hgemm_tn / 128x256x8_32x64x1_8x8_4x8_4x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L2119)

<a id="rule-858bcefe2e0c4"></a> `SM50_device_hgemm_tn / 256x64x8_64x16x1_8x4_8x4_4x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L2149)

<a id="rule-5870d330710d4"></a> `SM50_device_hgemm_tn / 256x128x8_64x32x1_8x8_8x4_4x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L2179)

<a id="rule-1db058ad9f8db"></a> `SM50_device_hgemm_tt / 8x32x8_8x32x1_2x4_4x8_1x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L79)

<a id="rule-92e7d217ce23b"></a> `SM50_device_hgemm_tt / 16x32x8_16x32x1_4x4_4x8_1x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L109)

<a id="rule-85e6efc2d9242"></a> `SM50_device_hgemm_tt / 16x64x8_16x64x1_4x8_4x8_1x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L139)

<a id="rule-9afde03c0a95a"></a> `SM50_device_hgemm_tt / 32x32x8_32x32x1_8x4_4x8_1x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L169)

<a id="rule-3d40ef4c14c77"></a> `SM50_device_hgemm_tt / 32x64x8_32x64x1_8x8_4x8_1x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L199)

<a id="rule-aeaaea6a7ce46"></a> `SM50_device_hgemm_tt / 32x128x8_32x128x1_8x16_4x8_1x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L229)

<a id="rule-776f2078d582b"></a> `SM50_device_hgemm_tt / 64x32x8_64x32x1_8x8_8x4_1x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L259)

<a id="rule-fdd5db1833b85"></a> `SM50_device_hgemm_tt / 64x64x8_64x64x1_16x8_4x8_1x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L289)

<a id="rule-08a4186fc49b6"></a> `SM50_device_hgemm_tt / 128x32x8_128x32x1_16x8_8x4_1x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L319)

<a id="rule-87edcd67becc8"></a> `SM50_device_hgemm_tt / 8x32x8_8x16x1_2x2_4x8_1x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L349)

<a id="rule-6438be8d83914"></a> `SM50_device_hgemm_tt / 8x64x8_8x32x1_2x4_4x8_1x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L379)

<a id="rule-31188886229db"></a> `SM50_device_hgemm_tt / 16x32x8_16x16x1_4x2_4x8_1x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L409)

<a id="rule-38e7efdec21ec"></a> `SM50_device_hgemm_tt / 16x64x8_16x32x1_4x4_4x8_1x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L439)

<a id="rule-993354f78cc22"></a> `SM50_device_hgemm_tt / 16x128x8_16x64x1_4x8_4x8_1x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L469)

<a id="rule-6a3be47c47aa2"></a> `SM50_device_hgemm_tt / 32x32x8_32x16x1_4x4_8x4_1x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L499)

<a id="rule-17af6e23aa4b3"></a> `SM50_device_hgemm_tt / 32x64x8_32x32x1_8x4_4x8_1x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L529)

<a id="rule-6b9789cab148a"></a> `SM50_device_hgemm_tt / 32x128x8_32x64x1_8x8_4x8_1x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L559)

<a id="rule-02dc4d6f77f52"></a> `SM50_device_hgemm_tt / 32x256x8_32x128x1_8x16_4x8_1x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L589)

<a id="rule-51fa17561c9a0"></a> `SM50_device_hgemm_tt / 64x64x8_64x32x1_8x8_8x4_1x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L619)

<a id="rule-ff1c0eebe3e77"></a> `SM50_device_hgemm_tt / 64x128x8_64x64x1_16x8_4x8_1x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L649)

<a id="rule-980c69d624393"></a> `SM50_device_hgemm_tt / 32x32x8_16x32x1_4x4_4x8_2x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L679)

<a id="rule-0ad03c454c9c5"></a> `SM50_device_hgemm_tt / 64x32x8_32x32x1_8x4_4x8_2x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L709)

<a id="rule-0cfb89ad001f8"></a> `SM50_device_hgemm_tt / 64x64x8_32x64x1_8x8_4x8_2x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L739)

<a id="rule-cc20107a98d0d"></a> `SM50_device_hgemm_tt / 128x32x8_64x32x1_8x8_8x4_2x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L769)

<a id="rule-623d6ca01edad"></a> `SM50_device_hgemm_tt / 128x64x8_64x64x1_16x8_4x8_2x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L799)

<a id="rule-55873ec8abdf7"></a> `SM50_device_hgemm_tt / 256x32x8_128x32x1_16x8_8x4_2x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L829)

<a id="rule-b25227e5d60a5"></a> `SM50_device_hgemm_tt / 16x32x8_8x16x1_2x2_4x8_2x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L859)

<a id="rule-134d9eb9190fe"></a> `SM50_device_hgemm_tt / 16x64x8_8x32x1_2x4_4x8_2x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L889)

<a id="rule-da5c265577763"></a> `SM50_device_hgemm_tt / 32x32x8_16x16x1_4x2_4x8_2x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L919)

<a id="rule-ce0fe45f930a7"></a> `SM50_device_hgemm_tt / 32x64x8_16x32x1_4x4_4x8_2x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L949)

<a id="rule-25c46fd3a4e63"></a> `SM50_device_hgemm_tt / 32x128x8_16x64x1_4x8_4x8_2x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L979)

<a id="rule-16fc908b542cc"></a> `SM50_device_hgemm_tt / 64x32x8_32x16x1_4x4_8x4_2x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1009)

<a id="rule-9cd62a7318463"></a> `SM50_device_hgemm_tt / 64x64x8_32x32x1_8x4_4x8_2x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1039)

<a id="rule-393755ddac3bd"></a> `SM50_device_hgemm_tt / 64x128x8_32x64x1_8x8_4x8_2x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1069)

<a id="rule-b71046d7042a3"></a> `SM50_device_hgemm_tt / 64x256x8_32x128x1_8x16_4x8_2x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1099)

<a id="rule-06eab4887367c"></a> `SM50_device_hgemm_tt / 128x32x8_64x16x1_8x4_8x4_2x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1129)

<a id="rule-9ecb299cb59a7"></a> `SM50_device_hgemm_tt / 128x64x8_64x32x1_8x8_8x4_2x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1159)

<a id="rule-09f733efca660"></a> `SM50_device_hgemm_tt / 128x128x8_64x64x1_16x8_4x8_2x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1189)

<a id="rule-a8442583cc716"></a> `SM50_device_hgemm_tt / 256x64x8_128x32x1_16x8_8x4_2x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1219)

<a id="rule-9b0d1e1fab920"></a> `SM50_device_hgemm_tt / 16x64x16_8x16x1_2x2_4x8_2x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1249)

<a id="rule-e58c204c2540c"></a> `SM50_device_hgemm_tt / 16x128x16_8x32x1_2x4_4x8_2x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1279)

<a id="rule-1fc5b492486d4"></a> `SM50_device_hgemm_tt / 32x32x8_16x8x1_2x2_8x4_2x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1309)

<a id="rule-34905592ce861"></a> `SM50_device_hgemm_tt / 32x64x8_16x16x1_4x2_4x8_2x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1339)

<a id="rule-02fbeb52fa7c3"></a> `SM50_device_hgemm_tt / 32x128x8_16x32x1_4x4_4x8_2x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1369)

<a id="rule-cc9fac7332dd3"></a> `SM50_device_hgemm_tt / 32x256x8_16x64x1_4x8_4x8_2x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1399)

<a id="rule-9302b1fbfff76"></a> `SM50_device_hgemm_tt / 64x64x8_32x16x1_4x4_8x4_2x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1429)

<a id="rule-e74232f950928"></a> `SM50_device_hgemm_tt / 64x128x8_32x32x1_8x4_4x8_2x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1459)

<a id="rule-b00b39702cc79"></a> `SM50_device_hgemm_tt / 64x256x8_32x64x1_8x8_4x8_2x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1489)

<a id="rule-9a999cb3fe622"></a> `SM50_device_hgemm_tt / 128x128x8_64x32x1_8x8_8x4_2x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1519)

<a id="rule-eec11fee89e11"></a> `SM50_device_hgemm_tt / 128x256x8_64x64x1_16x8_4x8_2x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1549)

<a id="rule-ae61dec542a80"></a> `SM50_device_hgemm_tt / 32x32x8_8x16x1_2x2_4x8_4x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1579)

<a id="rule-8bbef13185bf1"></a> `SM50_device_hgemm_tt / 64x32x8_16x16x1_4x2_4x8_4x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1609)

<a id="rule-675c0a4b4f7c4"></a> `SM50_device_hgemm_tt / 64x64x8_16x32x1_4x4_4x8_4x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1639)

<a id="rule-54002fa4504b1"></a> `SM50_device_hgemm_tt / 128x32x8_32x16x1_4x4_8x4_4x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1669)

<a id="rule-4b9b15f100c61"></a> `SM50_device_hgemm_tt / 128x64x8_32x32x1_8x4_4x8_4x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1699)

<a id="rule-86a8e5b5b20b4"></a> `SM50_device_hgemm_tt / 128x128x8_32x64x1_8x8_4x8_4x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1729)

<a id="rule-c898f724d19e0"></a> `SM50_device_hgemm_tt / 256x32x8_64x16x1_8x4_8x4_4x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1759)

<a id="rule-60efd2defa52b"></a> `SM50_device_hgemm_tt / 256x64x8_64x32x1_8x8_8x4_4x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1789)

<a id="rule-fd7bc760a2d15"></a> `SM50_device_hgemm_tt / 256x128x8_64x64x1_16x8_4x8_4x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1819)

<a id="rule-2c48635120efe"></a> `SM50_device_hgemm_tt / 32x64x16_8x16x1_2x2_4x8_4x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1849)

<a id="rule-9f6f004029f58"></a> `SM50_device_hgemm_tt / 32x128x16_8x32x1_2x4_4x8_4x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1879)

<a id="rule-631664efef869"></a> `SM50_device_hgemm_tt / 64x32x16_16x8x1_2x2_8x4_4x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1909)

<a id="rule-8d0943867c2b3"></a> `SM50_device_hgemm_tt / 64x64x8_16x16x1_4x2_4x8_4x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1939)

<a id="rule-3ccdbf3d2e6be"></a> `SM50_device_hgemm_tt / 64x128x8_16x32x1_4x4_4x8_4x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1969)

<a id="rule-edcd9b8319e2a"></a> `SM50_device_hgemm_tt / 64x256x8_16x64x1_4x8_4x8_4x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1999)

<a id="rule-517609937465b"></a> `SM50_device_hgemm_tt / 128x32x16_32x8x1_4x2_8x4_4x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L2029)

<a id="rule-66f39b7ec073a"></a> `SM50_device_hgemm_tt / 128x64x8_32x16x1_4x4_8x4_4x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L2059)

<a id="rule-ba97a4ad47ed9"></a> `SM50_device_hgemm_tt / 128x128x8_32x32x1_8x4_4x8_4x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L2089)

<a id="rule-aeba0c960dbff"></a> `SM50_device_hgemm_tt / 128x256x8_32x64x1_8x8_4x8_4x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L2119)

<a id="rule-bcf32e3e926e8"></a> `SM50_device_hgemm_tt / 256x64x8_64x16x1_8x4_8x4_4x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L2149)

<a id="rule-cec5fd23a2950"></a> `SM50_device_hgemm_tt / 256x128x8_64x32x1_8x8_8x4_4x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L2179)

<a id="rule-b92752febd60e"></a> `SM50_device_hgemm_tt / 8x32x8_8x32x1_2x4_4x8_1x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L79)

<a id="rule-fc6ae4c675e36"></a> `SM50_device_hgemm_tt / 16x32x8_16x32x1_4x4_4x8_1x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L109)

<a id="rule-3c20c3d9154d6"></a> `SM50_device_hgemm_tt / 16x64x8_16x64x1_4x8_4x8_1x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L139)

<a id="rule-b73f499f3f6d8"></a> `SM50_device_hgemm_tt / 32x32x8_32x32x1_8x4_4x8_1x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L169)

<a id="rule-df7faa8a9a888"></a> `SM50_device_hgemm_tt / 32x64x8_32x64x1_8x8_4x8_1x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L199)

<a id="rule-3abc5b5acff3e"></a> `SM50_device_hgemm_tt / 32x128x8_32x128x1_8x16_4x8_1x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L229)

<a id="rule-084fda2f6650c"></a> `SM50_device_hgemm_tt / 64x32x8_64x32x1_8x8_8x4_1x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L259)

<a id="rule-d038bd5a166e3"></a> `SM50_device_hgemm_tt / 64x64x8_64x64x1_16x8_4x8_1x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L289)

<a id="rule-f37ecdb71caee"></a> `SM50_device_hgemm_tt / 128x32x8_128x32x1_16x8_8x4_1x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L319)

<a id="rule-d214a5ffdf9a6"></a> `SM50_device_hgemm_tt / 8x32x8_8x16x1_2x2_4x8_1x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L349)

<a id="rule-061c05c7ad732"></a> `SM50_device_hgemm_tt / 8x64x8_8x32x1_2x4_4x8_1x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L379)

<a id="rule-799e39f28ce0c"></a> `SM50_device_hgemm_tt / 16x32x8_16x16x1_4x2_4x8_1x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L409)

<a id="rule-2b75a8ef3bf22"></a> `SM50_device_hgemm_tt / 16x64x8_16x32x1_4x4_4x8_1x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L439)

[返回SM50 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ba699996b)
