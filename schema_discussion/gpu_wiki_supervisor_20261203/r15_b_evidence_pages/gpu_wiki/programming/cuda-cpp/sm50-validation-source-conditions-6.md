# SM50 · 输入与测试条件（6）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-666ccf8a99d44"></a> `SM50_device_dgemm_tn / 8x32x8_8x32x1_2x4_4x8_1x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_dgemm_tn_sm50.cu#L79)

<a id="rule-04cb342d5efd0"></a> `SM50_device_dgemm_tn / 16x32x8_16x32x1_4x4_4x8_1x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_dgemm_tn_sm50.cu#L109)

<a id="rule-a9a49938b80b5"></a> `SM50_device_dgemm_tn / 16x64x8_16x64x1_4x8_4x8_1x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_dgemm_tn_sm50.cu#L139)

<a id="rule-09cb6fd4198df"></a> `SM50_device_dgemm_tn / 32x32x8_32x32x1_8x4_4x8_1x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_dgemm_tn_sm50.cu#L169)

<a id="rule-3dad544dcc6be"></a> `SM50_device_dgemm_tn / 8x32x8_8x16x1_2x2_4x8_1x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_dgemm_tn_sm50.cu#L199)

<a id="rule-f3212448aac63"></a> `SM50_device_dgemm_tn / 8x64x8_8x32x1_2x4_4x8_1x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_dgemm_tn_sm50.cu#L229)

<a id="rule-3fbb4bde3e512"></a> `SM50_device_dgemm_tn / 16x32x8_16x16x1_4x2_4x8_1x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_dgemm_tn_sm50.cu#L259)

<a id="rule-7e5d4d0008206"></a> `SM50_device_dgemm_tn / 16x64x8_16x32x1_4x4_4x8_1x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_dgemm_tn_sm50.cu#L289)

<a id="rule-138bb153fa617"></a> `SM50_device_dgemm_tn / 16x128x8_16x64x1_4x8_4x8_1x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_dgemm_tn_sm50.cu#L319)

<a id="rule-268660d24b496"></a> `SM50_device_dgemm_tn / 32x32x8_32x16x1_4x4_8x4_1x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_dgemm_tn_sm50.cu#L349)

<a id="rule-b317e83868ee4"></a> `SM50_device_dgemm_tn / 32x64x8_32x32x1_8x4_4x8_1x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_dgemm_tn_sm50.cu#L379)

<a id="rule-766a378e6210e"></a> `SM50_device_dgemm_tn / 32x32x8_16x32x1_4x4_4x8_2x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_dgemm_tn_sm50.cu#L409)

<a id="rule-36f42028d44c8"></a> `SM50_device_dgemm_tn / 64x32x8_32x32x1_8x4_4x8_2x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_dgemm_tn_sm50.cu#L439)

<a id="rule-5d2ded615ae35"></a> `SM50_device_dgemm_tn / 16x32x8_8x16x1_2x2_4x8_2x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_dgemm_tn_sm50.cu#L469)

<a id="rule-8ab019d3625b9"></a> `SM50_device_dgemm_tn / 16x64x8_8x32x1_2x4_4x8_2x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_dgemm_tn_sm50.cu#L499)

<a id="rule-80633a8562761"></a> `SM50_device_dgemm_tn / 32x32x8_16x16x1_4x2_4x8_2x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_dgemm_tn_sm50.cu#L529)

<a id="rule-c25af7f403fae"></a> `SM50_device_dgemm_tn / 32x64x8_16x32x1_4x4_4x8_2x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_dgemm_tn_sm50.cu#L559)

<a id="rule-5e11963658446"></a> `SM50_device_dgemm_tn / 32x128x8_16x64x1_4x8_4x8_2x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_dgemm_tn_sm50.cu#L589)

<a id="rule-253bf90213f11"></a> `SM50_device_dgemm_tn / 64x32x8_32x16x1_4x4_8x4_2x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_dgemm_tn_sm50.cu#L619)

<a id="rule-d2e4e8d3c2f62"></a> `SM50_device_dgemm_tn / 64x64x8_32x32x1_8x4_4x8_2x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_dgemm_tn_sm50.cu#L649)

<a id="rule-3d7bb2173fdeb"></a> `SM50_device_dgemm_tn / 128x32x8_64x16x1_8x4_8x4_2x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_dgemm_tn_sm50.cu#L718)

<a id="rule-f56f03602b556"></a> `SM50_device_dgemm_tn / 32x32x8_16x8x1_2x2_8x4_2x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_dgemm_tn_sm50.cu#L748)

<a id="rule-0aa3056dcd16b"></a> `SM50_device_dgemm_tn / 32x64x8_16x16x1_4x2_4x8_2x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_dgemm_tn_sm50.cu#L778)

<a id="rule-4d0aa54c5ebee"></a> `SM50_device_dgemm_tn / 32x128x8_16x32x1_4x4_4x8_2x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_dgemm_tn_sm50.cu#L808)

<a id="rule-8d88dbba6eaf6"></a> `SM50_device_dgemm_tn / 64x64x8_32x16x1_4x4_8x4_2x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_dgemm_tn_sm50.cu#L838)

<a id="rule-d096ce50de21e"></a> `SM50_device_dgemm_tn / 32x32x8_8x16x1_2x2_4x8_4x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_dgemm_tn_sm50.cu#L868)

<a id="rule-d1ee86747ed61"></a> `SM50_device_dgemm_tn / 64x32x8_16x16x1_4x2_4x8_4x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_dgemm_tn_sm50.cu#L898)

<a id="rule-e1aa5fc8e27f5"></a> `SM50_device_dgemm_tn / 64x64x8_16x32x1_4x4_4x8_4x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_dgemm_tn_sm50.cu#L928)

<a id="rule-26e0034eb7736"></a> `SM50_device_dgemm_tn / 128x32x8_32x16x1_4x4_8x4_4x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_dgemm_tn_sm50.cu#L958)

<a id="rule-bb2c8624db727"></a> `SM50_device_dgemm_tn / 64x64x8_16x16x1_4x2_4x8_4x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_dgemm_tn_sm50.cu#L988)

<a id="rule-a25b70e628c36"></a> `SM50_device_dgemm_tt / 8x32x8_8x32x1_2x4_4x8_1x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_dgemm_tt_sm50.cu#L79)

<a id="rule-82a25327dad37"></a> `SM50_device_dgemm_tt / 16x32x8_16x32x1_4x4_4x8_1x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_dgemm_tt_sm50.cu#L109)

<a id="rule-eb3028fb2292a"></a> `SM50_device_dgemm_tt / 16x64x8_16x64x1_4x8_4x8_1x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_dgemm_tt_sm50.cu#L139)

<a id="rule-ac77acca03994"></a> `SM50_device_dgemm_tt / 32x32x8_32x32x1_8x4_4x8_1x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_dgemm_tt_sm50.cu#L169)

<a id="rule-92e9de7b21ded"></a> `SM50_device_dgemm_tt / 8x32x8_8x16x1_2x2_4x8_1x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_dgemm_tt_sm50.cu#L238)

<a id="rule-36396c379ff59"></a> `SM50_device_dgemm_tt / 8x64x8_8x32x1_2x4_4x8_1x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_dgemm_tt_sm50.cu#L268)

<a id="rule-6fd7b77764f59"></a> `SM50_device_dgemm_tt / 16x32x8_16x16x1_4x2_4x8_1x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_dgemm_tt_sm50.cu#L298)

<a id="rule-c24b71f0f9370"></a> `SM50_device_dgemm_tt / 16x64x8_16x32x1_4x4_4x8_1x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_dgemm_tt_sm50.cu#L328)

<a id="rule-63849bce66dc9"></a> `SM50_device_dgemm_tt / 16x128x8_16x64x1_4x8_4x8_1x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_dgemm_tt_sm50.cu#L358)

<a id="rule-46698ff1ee7ee"></a> `SM50_device_dgemm_tt / 32x32x8_32x16x1_4x4_8x4_1x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_dgemm_tt_sm50.cu#L388)

<a id="rule-cdb10f6b0c6a2"></a> `SM50_device_dgemm_tt / 32x64x8_32x32x1_8x4_4x8_1x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_dgemm_tt_sm50.cu#L418)

<a id="rule-e257440e9fec3"></a> `SM50_device_dgemm_tt / 32x32x8_16x32x1_4x4_4x8_2x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_dgemm_tt_sm50.cu#L448)

<a id="rule-f0f55d30f0384"></a> `SM50_device_dgemm_tt / 64x32x8_32x32x1_8x4_4x8_2x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_dgemm_tt_sm50.cu#L478)

<a id="rule-48efe56ededf7"></a> `SM50_device_dgemm_tt / 16x32x8_8x16x1_2x2_4x8_2x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_dgemm_tt_sm50.cu#L508)

<a id="rule-b2e4722157b3e"></a> `SM50_device_dgemm_tt / 16x64x8_8x32x1_2x4_4x8_2x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_dgemm_tt_sm50.cu#L538)

<a id="rule-0e4c3a7a9d0f6"></a> `SM50_device_dgemm_tt / 32x32x8_16x16x1_4x2_4x8_2x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_dgemm_tt_sm50.cu#L568)

<a id="rule-f0712c1570823"></a> `SM50_device_dgemm_tt / 32x64x8_16x32x1_4x4_4x8_2x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_dgemm_tt_sm50.cu#L598)

<a id="rule-436409d4939b1"></a> `SM50_device_dgemm_tt / 32x128x8_16x64x1_4x8_4x8_2x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_dgemm_tt_sm50.cu#L628)

<a id="rule-b2a2af4e94468"></a> `SM50_device_dgemm_tt / 64x32x8_32x16x1_4x4_8x4_2x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_dgemm_tt_sm50.cu#L658)

<a id="rule-3e7259daa72b2"></a> `SM50_device_dgemm_tt / 64x64x8_32x32x1_8x4_4x8_2x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_dgemm_tt_sm50.cu#L688)

<a id="rule-2aa13c29d2e0b"></a> `SM50_device_dgemm_tt / 128x32x8_64x16x1_8x4_8x4_2x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_dgemm_tt_sm50.cu#L718)

<a id="rule-d06b3ae70c00f"></a> `SM50_device_dgemm_tt / 32x32x8_16x8x1_2x2_8x4_2x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_dgemm_tt_sm50.cu#L748)

<a id="rule-2638259baeb5d"></a> `SM50_device_dgemm_tt / 32x64x8_16x16x1_4x2_4x8_2x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_dgemm_tt_sm50.cu#L778)

<a id="rule-ba41cb34641f8"></a> `SM50_device_dgemm_tt / 32x128x8_16x32x1_4x4_4x8_2x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_dgemm_tt_sm50.cu#L808)

<a id="rule-68aac881cf157"></a> `SM50_device_dgemm_tt / 64x64x8_32x16x1_4x4_8x4_2x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_dgemm_tt_sm50.cu#L838)

<a id="rule-895c751b75a8e"></a> `SM50_device_dgemm_tt / 32x32x8_8x16x1_2x2_4x8_4x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_dgemm_tt_sm50.cu#L868)

<a id="rule-41bcc994779fe"></a> `SM50_device_dgemm_tt / 64x32x8_16x16x1_4x2_4x8_4x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_dgemm_tt_sm50.cu#L898)

<a id="rule-1a0d3543346a1"></a> `SM50_device_dgemm_tt / 64x64x8_16x32x1_4x4_4x8_4x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_dgemm_tt_sm50.cu#L928)

<a id="rule-4a4afcf20e5c1"></a> `SM50_device_dgemm_tt / 128x32x8_32x16x1_4x4_8x4_4x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_dgemm_tt_sm50.cu#L958)

<a id="rule-3cc7fe66f798b"></a> `SM50_device_dgemm_tt / 64x64x8_16x16x1_4x2_4x8_4x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_dgemm_tt_sm50.cu#L988)

<a id="rule-2fb124e1899ac"></a> `SM50_device_dgemm_tt / 8x32x8_8x32x1_2x4_4x8_1x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_dgemm_tt_sm50.cu#L79)

<a id="rule-aaa989ee1db30"></a> `SM50_device_dgemm_tt / 16x32x8_16x32x1_4x4_4x8_1x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_dgemm_tt_sm50.cu#L109)

<a id="rule-f391c183aadaa"></a> `SM50_device_dgemm_tt / 16x64x8_16x64x1_4x8_4x8_1x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_dgemm_tt_sm50.cu#L139)

<a id="rule-2904b88c1bcad"></a> `SM50_device_dgemm_tt / 32x32x8_32x32x1_8x4_4x8_1x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_dgemm_tt_sm50.cu#L169)

<a id="rule-02235312ce44d"></a> `SM50_device_dgemm_tt / 8x32x8_8x16x1_2x2_4x8_1x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_dgemm_tt_sm50.cu#L238)

<a id="rule-5aa7e7f766b18"></a> `SM50_device_dgemm_tt / 8x64x8_8x32x1_2x4_4x8_1x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_dgemm_tt_sm50.cu#L268)

<a id="rule-a47675a3be708"></a> `SM50_device_dgemm_tt / 16x32x8_16x16x1_4x2_4x8_1x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_dgemm_tt_sm50.cu#L298)

<a id="rule-21aad39d77662"></a> `SM50_device_dgemm_tt / 16x64x8_16x32x1_4x4_4x8_1x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_dgemm_tt_sm50.cu#L328)

<a id="rule-7ecc86d0d6a32"></a> `SM50_device_dgemm_tt / 16x128x8_16x64x1_4x8_4x8_1x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_dgemm_tt_sm50.cu#L358)

<a id="rule-9fabdc9097ac7"></a> `SM50_device_dgemm_tt / 32x32x8_32x16x1_4x4_8x4_1x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_dgemm_tt_sm50.cu#L388)

<a id="rule-72cbebef1173c"></a> `SM50_device_dgemm_tt / 32x64x8_32x32x1_8x4_4x8_1x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_dgemm_tt_sm50.cu#L418)

<a id="rule-0ca2d352d046a"></a> `SM50_device_dgemm_tt / 32x32x8_16x32x1_4x4_4x8_2x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_dgemm_tt_sm50.cu#L448)

<a id="rule-535fedc125612"></a> `SM50_device_dgemm_tt / 64x32x8_32x32x1_8x4_4x8_2x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_dgemm_tt_sm50.cu#L478)

<a id="rule-d56523e24e9c2"></a> `SM50_device_dgemm_tt / 16x32x8_8x16x1_2x2_4x8_2x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_dgemm_tt_sm50.cu#L508)

<a id="rule-aba2d2e427125"></a> `SM50_device_dgemm_tt / 16x64x8_8x32x1_2x4_4x8_2x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_dgemm_tt_sm50.cu#L538)

<a id="rule-9776986e0f525"></a> `SM50_device_dgemm_tt / 32x32x8_16x16x1_4x2_4x8_2x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_dgemm_tt_sm50.cu#L568)

<a id="rule-ebd85f9dfaf4c"></a> `SM50_device_dgemm_tt / 32x64x8_16x32x1_4x4_4x8_2x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_dgemm_tt_sm50.cu#L598)

<a id="rule-2473340abbb56"></a> `SM50_device_dgemm_tt / 32x128x8_16x64x1_4x8_4x8_2x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_dgemm_tt_sm50.cu#L628)

<a id="rule-ece69c06bb205"></a> `SM50_device_dgemm_tt / 64x32x8_32x16x1_4x4_8x4_2x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_dgemm_tt_sm50.cu#L658)

<a id="rule-16d6841e10a25"></a> `SM50_device_dgemm_tt / 64x64x8_32x32x1_8x4_4x8_2x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_dgemm_tt_sm50.cu#L688)

<a id="rule-d62729a51725f"></a> `SM50_device_dgemm_tt / 128x32x8_64x16x1_8x4_8x4_2x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_dgemm_tt_sm50.cu#L718)

<a id="rule-90a6733bf7d23"></a> `SM50_device_dgemm_tt / 32x32x8_16x8x1_2x2_8x4_2x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_dgemm_tt_sm50.cu#L748)

<a id="rule-faf5ddb7cef77"></a> `SM50_device_dgemm_tt / 32x64x8_16x16x1_4x2_4x8_2x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_dgemm_tt_sm50.cu#L778)

<a id="rule-64b692216d14f"></a> `SM50_device_dgemm_tt / 32x128x8_16x32x1_4x4_4x8_2x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_dgemm_tt_sm50.cu#L808)

<a id="rule-4a03dab50ea92"></a> `SM50_device_dgemm_tt / 64x64x8_32x16x1_4x4_8x4_2x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_dgemm_tt_sm50.cu#L838)

<a id="rule-d1a7a829aa8af"></a> `SM50_device_dgemm_tt / 32x32x8_8x16x1_2x2_4x8_4x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_dgemm_tt_sm50.cu#L868)

<a id="rule-4ee967a75d319"></a> `SM50_device_dgemm_tt / 64x32x8_16x16x1_4x2_4x8_4x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_dgemm_tt_sm50.cu#L898)

<a id="rule-cf85492305266"></a> `SM50_device_dgemm_tt / 64x64x8_16x32x1_4x4_4x8_4x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_dgemm_tt_sm50.cu#L928)

<a id="rule-f866bdb224305"></a> `SM50_device_dgemm_tt / 128x32x8_32x16x1_4x4_8x4_4x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_dgemm_tt_sm50.cu#L958)

<a id="rule-9cbc6cc2405cc"></a> `SM50_device_dgemm_tt / 64x64x8_16x16x1_4x2_4x8_4x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_dgemm_tt_sm50.cu#L988)

<a id="rule-2dbab513c52b7"></a> `SM50_device_hgemm_nn / 8x32x8_8x32x1_2x4_4x8_1x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_nn_sm50.cu#L79)

<a id="rule-8318c15f7c97d"></a> `SM50_device_hgemm_nn / 16x32x8_16x32x1_4x4_4x8_1x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_nn_sm50.cu#L109)

<a id="rule-3ea809f8336a0"></a> `SM50_device_hgemm_nn / 16x64x8_16x64x1_4x8_4x8_1x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_nn_sm50.cu#L139)

<a id="rule-f462fb9064d9d"></a> `SM50_device_hgemm_nn / 32x32x8_32x32x1_8x4_4x8_1x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_nn_sm50.cu#L169)

<a id="rule-c46a9676500f9"></a> `SM50_device_hgemm_nn / 32x64x8_32x64x1_8x8_4x8_1x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_nn_sm50.cu#L199)

<a id="rule-0caa13c88c9e1"></a> `SM50_device_hgemm_nn / 32x128x8_32x128x1_8x16_4x8_1x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_nn_sm50.cu#L229)

<a id="rule-de7aa417fea57"></a> `SM50_device_hgemm_nn / 64x32x8_64x32x1_8x8_8x4_1x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_nn_sm50.cu#L259)

<a id="rule-c137dc9314f37"></a> `SM50_device_hgemm_nn / 64x64x8_64x64x1_16x8_4x8_1x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_nn_sm50.cu#L289)

<a id="rule-e152e00087eb5"></a> `SM50_device_hgemm_nn / 128x32x8_128x32x1_16x8_8x4_1x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_nn_sm50.cu#L319)

<a id="rule-8f022a65f3584"></a> `SM50_device_hgemm_nn / 8x32x8_8x16x1_2x2_4x8_1x2`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_nn_sm50.cu#L349)

[返回SM50 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ba699996b)
