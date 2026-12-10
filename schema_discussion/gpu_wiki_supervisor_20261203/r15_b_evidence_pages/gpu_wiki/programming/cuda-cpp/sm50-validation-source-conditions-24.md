# SM50 · 输入与测试条件（24）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-c2c09299bf2bb"></a> `SM50_device_qgemm_nn / 16x64x8_8x32x1_2x4_4x8_2x2`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_nn_sm50.cu#L349)

<a id="rule-9dab34d9ed053"></a> `SM50_device_qgemm_nn / 32x32x8_16x16x1_4x2_4x8_2x2`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_nn_sm50.cu#L379)

<a id="rule-8d1dc194a3d6b"></a> `SM50_device_qgemm_nn / 32x64x8_16x32x1_4x4_4x8_2x2`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_nn_sm50.cu#L409)

<a id="rule-0311c510a7e7a"></a> `SM50_device_qgemm_nn / 64x32x8_32x16x1_4x4_8x4_2x2`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_nn_sm50.cu#L439)

<a id="rule-f1bf845f5b76e"></a> `SM50_device_qgemm_nn / 16x64x16_8x16x1_2x2_4x8_2x4`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_nn_sm50.cu#L469)

<a id="rule-21d0b80dadf3c"></a> `SM50_device_qgemm_nn / 32x32x8_16x8x1_2x2_8x4_2x4`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_nn_sm50.cu#L499)

<a id="rule-0f54179867d9f"></a> `SM50_device_qgemm_nn / 32x64x8_16x16x1_4x2_4x8_2x4`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_nn_sm50.cu#L529)

<a id="rule-fd50e3ddc7b84"></a> `SM50_device_qgemm_nn / 32x128x8_16x32x1_4x4_4x8_2x4`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_nn_sm50.cu#L559)

<a id="rule-2e91d745edae5"></a> `SM50_device_qgemm_nn / 64x64x8_32x16x1_4x4_8x4_2x4`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_nn_sm50.cu#L589)

<a id="rule-70b6c3538fd53"></a> `SM50_device_qgemm_nn / 32x32x8_8x16x1_2x2_4x8_4x2`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_nn_sm50.cu#L619)

<a id="rule-152a76ef87f92"></a> `SM50_device_qgemm_nn / 64x32x8_16x16x1_4x2_4x8_4x2`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_nn_sm50.cu#L649)

<a id="rule-403a74b99f941"></a> `SM50_device_qgemm_nn / 64x64x8_16x32x1_4x4_4x8_4x2`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_nn_sm50.cu#L679)

<a id="rule-e076657fb21c8"></a> `SM50_device_qgemm_nn / 128x32x8_32x16x1_4x4_8x4_4x2`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_nn_sm50.cu#L709)

<a id="rule-5653cc1ece3ae"></a> `SM50_device_qgemm_nn / 32x64x16_8x16x1_2x2_4x8_4x4`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_nn_sm50.cu#L739)

<a id="rule-fa78fcff7fc16"></a> `SM50_device_qgemm_nn / 64x32x16_16x8x1_2x2_8x4_4x4`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_nn_sm50.cu#L769)

<a id="rule-2c4a8d9b31771"></a> `SM50_device_qgemm_nn / 64x64x8_16x16x1_4x2_4x8_4x4`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_nn_sm50.cu#L799)

<a id="rule-c9577e6234aee"></a> `SM50_device_qgemm_nn / 64x128x8_16x32x1_4x4_4x8_4x4`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_nn_sm50.cu#L829)

<a id="rule-c5d8b6249535f"></a> `SM50_device_qgemm_nn / 128x64x8_32x16x1_4x4_8x4_4x4`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_nn_sm50.cu#L859)

<a id="rule-2ee7d8e5a2353"></a> `SM50_device_qgemm_nt / 8x32x8_8x32x1_2x4_4x8_1x1`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_nt_sm50.cu#L79)

<a id="rule-685114b31cc4c"></a> `SM50_device_qgemm_nt / 16x32x8_16x32x1_4x4_4x8_1x1`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_nt_sm50.cu#L109)

<a id="rule-b03e945d6b0ff"></a> `SM50_device_qgemm_nt / 8x32x8_8x16x1_2x2_4x8_1x2`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_nt_sm50.cu#L139)

<a id="rule-c83b89a337134"></a> `SM50_device_qgemm_nt / 8x64x8_8x32x1_2x4_4x8_1x2`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_nt_sm50.cu#L169)

<a id="rule-0547de7e71662"></a> `SM50_device_qgemm_nt / 16x32x8_16x16x1_4x2_4x8_1x2`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_nt_sm50.cu#L199)

<a id="rule-594b1836be19d"></a> `SM50_device_qgemm_nt / 16x64x8_16x32x1_4x4_4x8_1x2`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_nt_sm50.cu#L229)

<a id="rule-c0fddbe360dbe"></a> `SM50_device_qgemm_nt / 32x32x8_32x16x1_4x4_8x4_1x2`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_nt_sm50.cu#L259)

<a id="rule-077010e6a7af2"></a> `SM50_device_qgemm_nt / 32x32x8_16x32x1_4x4_4x8_2x1`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_nt_sm50.cu#L289)

<a id="rule-2edef1f05cb4b"></a> `SM50_device_qgemm_nt / 16x32x8_8x16x1_2x2_4x8_2x2`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_nt_sm50.cu#L319)

<a id="rule-6eb556960a5c7"></a> `SM50_device_qgemm_nt / 16x64x8_8x32x1_2x4_4x8_2x2`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_nt_sm50.cu#L349)

<a id="rule-356fee0632b41"></a> `SM50_device_qgemm_nt / 32x32x8_16x16x1_4x2_4x8_2x2`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_nt_sm50.cu#L379)

<a id="rule-a903f6d8ce78a"></a> `SM50_device_qgemm_nt / 32x64x8_16x32x1_4x4_4x8_2x2`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_nt_sm50.cu#L409)

<a id="rule-06a740a1598b0"></a> `SM50_device_qgemm_nt / 64x32x8_32x16x1_4x4_8x4_2x2`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_nt_sm50.cu#L439)

<a id="rule-add6b7c045228"></a> `SM50_device_qgemm_nt / 16x64x16_8x16x1_2x2_4x8_2x4`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_nt_sm50.cu#L469)

<a id="rule-d7b2ebb6e2c1b"></a> `SM50_device_qgemm_nt / 32x32x8_16x8x1_2x2_8x4_2x4`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_nt_sm50.cu#L499)

<a id="rule-f63020e7e0788"></a> `SM50_device_qgemm_nt / 32x64x8_16x16x1_4x2_4x8_2x4`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_nt_sm50.cu#L529)

<a id="rule-f105394aeb735"></a> `SM50_device_qgemm_nt / 32x128x8_16x32x1_4x4_4x8_2x4`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_nt_sm50.cu#L559)

<a id="rule-149ec1c6e73d4"></a> `SM50_device_qgemm_nt / 64x64x8_32x16x1_4x4_8x4_2x4`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_nt_sm50.cu#L589)

<a id="rule-90d0cf1b28e0a"></a> `SM50_device_qgemm_nt / 32x32x8_8x16x1_2x2_4x8_4x2`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_nt_sm50.cu#L619)

<a id="rule-5719f00d8dddc"></a> `SM50_device_qgemm_nt / 64x32x8_16x16x1_4x2_4x8_4x2`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_nt_sm50.cu#L649)

<a id="rule-0fb4f674bcf59"></a> `SM50_device_qgemm_nt / 64x64x8_16x32x1_4x4_4x8_4x2`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_nt_sm50.cu#L679)

<a id="rule-36ec2b3113c28"></a> `SM50_device_qgemm_nt / 128x32x8_32x16x1_4x4_8x4_4x2`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_nt_sm50.cu#L709)

<a id="rule-098f74c98a235"></a> `SM50_device_qgemm_nt / 32x64x16_8x16x1_2x2_4x8_4x4`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_nt_sm50.cu#L739)

<a id="rule-87b18ff25fbd6"></a> `SM50_device_qgemm_nt / 64x32x16_16x8x1_2x2_8x4_4x4`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_nt_sm50.cu#L769)

<a id="rule-7401b985891fe"></a> `SM50_device_qgemm_nt / 64x64x8_16x16x1_4x2_4x8_4x4`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_nt_sm50.cu#L799)

<a id="rule-5ff12d0d5a145"></a> `SM50_device_qgemm_nt / 64x128x8_16x32x1_4x4_4x8_4x4`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_nt_sm50.cu#L829)

<a id="rule-d75c6df3505f9"></a> `SM50_device_qgemm_nt / 128x64x8_32x16x1_4x4_8x4_4x4`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_nt_sm50.cu#L859)

<a id="rule-4ba0e6d4e96d4"></a> `SM50_device_qgemm_nt / 8x32x8_8x32x1_2x4_4x8_1x1`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_qgemm_nt_sm50.cu#L79)

<a id="rule-d5b3c611988a3"></a> `SM50_device_qgemm_nt / 16x32x8_16x32x1_4x4_4x8_1x1`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_qgemm_nt_sm50.cu#L109)

<a id="rule-f528c078ec3be"></a> `SM50_device_qgemm_nt / 8x32x8_8x16x1_2x2_4x8_1x2`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_qgemm_nt_sm50.cu#L139)

<a id="rule-d2ccfe3d932e0"></a> `SM50_device_qgemm_nt / 8x64x8_8x32x1_2x4_4x8_1x2`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_qgemm_nt_sm50.cu#L169)

<a id="rule-22fede9001150"></a> `SM50_device_qgemm_nt / 16x32x8_16x16x1_4x2_4x8_1x2`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_qgemm_nt_sm50.cu#L199)

<a id="rule-b2fac3ce2f081"></a> `SM50_device_qgemm_nt / 16x64x8_16x32x1_4x4_4x8_1x2`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_qgemm_nt_sm50.cu#L229)

<a id="rule-591ba4083f190"></a> `SM50_device_qgemm_nt / 32x32x8_32x16x1_4x4_8x4_1x2`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_qgemm_nt_sm50.cu#L259)

<a id="rule-e3173ee5a53db"></a> `SM50_device_qgemm_nt / 32x32x8_16x32x1_4x4_4x8_2x1`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_qgemm_nt_sm50.cu#L289)

<a id="rule-55958d9cd094d"></a> `SM50_device_qgemm_nt / 16x32x8_8x16x1_2x2_4x8_2x2`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_qgemm_nt_sm50.cu#L319)

<a id="rule-cd5655a44c472"></a> `SM50_device_qgemm_nt / 16x64x8_8x32x1_2x4_4x8_2x2`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_qgemm_nt_sm50.cu#L349)

<a id="rule-7b0fed755048d"></a> `SM50_device_qgemm_nt / 32x32x8_16x16x1_4x2_4x8_2x2`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_qgemm_nt_sm50.cu#L379)

<a id="rule-c59c271715d56"></a> `SM50_device_qgemm_nt / 32x64x8_16x32x1_4x4_4x8_2x2`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_qgemm_nt_sm50.cu#L409)

<a id="rule-2a7dfb4d19a31"></a> `SM50_device_qgemm_nt / 64x32x8_32x16x1_4x4_8x4_2x2`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_qgemm_nt_sm50.cu#L439)

<a id="rule-b44913640cfcf"></a> `SM50_device_qgemm_nt / 16x64x16_8x16x1_2x2_4x8_2x4`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_qgemm_nt_sm50.cu#L469)

<a id="rule-b1210b56c7555"></a> `SM50_device_qgemm_nt / 32x32x8_16x8x1_2x2_8x4_2x4`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_qgemm_nt_sm50.cu#L499)

<a id="rule-c6d88cc55604d"></a> `SM50_device_qgemm_nt / 32x64x8_16x16x1_4x2_4x8_2x4`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_qgemm_nt_sm50.cu#L529)

<a id="rule-87cfbbde6e067"></a> `SM50_device_qgemm_nt / 32x128x8_16x32x1_4x4_4x8_2x4`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_qgemm_nt_sm50.cu#L559)

<a id="rule-be276b7accc27"></a> `SM50_device_qgemm_nt / 64x64x8_32x16x1_4x4_8x4_2x4`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_qgemm_nt_sm50.cu#L589)

<a id="rule-da397477cb414"></a> `SM50_device_qgemm_nt / 32x32x8_8x16x1_2x2_4x8_4x2`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_qgemm_nt_sm50.cu#L619)

<a id="rule-2fb38093e7601"></a> `SM50_device_qgemm_nt / 64x32x8_16x16x1_4x2_4x8_4x2`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_qgemm_nt_sm50.cu#L649)

<a id="rule-ac6b18e089369"></a> `SM50_device_qgemm_nt / 64x64x8_16x32x1_4x4_4x8_4x2`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_qgemm_nt_sm50.cu#L679)

<a id="rule-9c5c51370a4da"></a> `SM50_device_qgemm_nt / 128x32x8_32x16x1_4x4_8x4_4x2`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_qgemm_nt_sm50.cu#L709)

<a id="rule-5b00c19334b99"></a> `SM50_device_qgemm_nt / 32x64x16_8x16x1_2x2_4x8_4x4`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_qgemm_nt_sm50.cu#L739)

<a id="rule-251a5690b244b"></a> `SM50_device_qgemm_nt / 64x32x16_16x8x1_2x2_8x4_4x4`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_qgemm_nt_sm50.cu#L769)

<a id="rule-f2a128a307d58"></a> `SM50_device_qgemm_nt / 64x64x8_16x16x1_4x2_4x8_4x4`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_qgemm_nt_sm50.cu#L799)

<a id="rule-94f809ca12b5a"></a> `SM50_device_qgemm_nt / 64x128x8_16x32x1_4x4_4x8_4x4`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_qgemm_nt_sm50.cu#L829)

<a id="rule-0abac8df29ef8"></a> `SM50_device_qgemm_nt / 128x64x8_32x16x1_4x4_8x4_4x4`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_qgemm_nt_sm50.cu#L859)

<a id="rule-deab452c4f28a"></a> `SM50_device_qgemm_tn / 8x32x8_8x32x1_2x4_4x8_1x1`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_tn_sm50.cu#L79)

<a id="rule-0154a34e8e5fd"></a> `SM50_device_qgemm_tn / 16x32x8_16x32x1_4x4_4x8_1x1`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_tn_sm50.cu#L109)

<a id="rule-75290291dbf8c"></a> `SM50_device_qgemm_tn / 8x32x8_8x16x1_2x2_4x8_1x2`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_tn_sm50.cu#L139)

<a id="rule-ba40ed7c5a7b3"></a> `SM50_device_qgemm_tn / 8x64x8_8x32x1_2x4_4x8_1x2`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_tn_sm50.cu#L169)

<a id="rule-c80b02371911c"></a> `SM50_device_qgemm_tn / 16x32x8_16x16x1_4x2_4x8_1x2`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_tn_sm50.cu#L199)

<a id="rule-3584a159ed7cc"></a> `SM50_device_qgemm_tn / 16x64x8_16x32x1_4x4_4x8_1x2`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_tn_sm50.cu#L229)

<a id="rule-2c9c54bb277a2"></a> `SM50_device_qgemm_tn / 32x32x8_32x16x1_4x4_8x4_1x2`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_tn_sm50.cu#L259)

<a id="rule-6664589dd7765"></a> `SM50_device_qgemm_tn / 32x32x8_16x32x1_4x4_4x8_2x1`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_tn_sm50.cu#L289)

<a id="rule-da03bf201b9f4"></a> `SM50_device_qgemm_tn / 16x32x8_8x16x1_2x2_4x8_2x2`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_tn_sm50.cu#L319)

<a id="rule-646561f901fb2"></a> `SM50_device_qgemm_tn / 16x64x8_8x32x1_2x4_4x8_2x2`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_tn_sm50.cu#L349)

<a id="rule-04642325c6f0b"></a> `SM50_device_qgemm_tn / 32x32x8_16x16x1_4x2_4x8_2x2`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_tn_sm50.cu#L379)

<a id="rule-6914f77019693"></a> `SM50_device_qgemm_tn / 32x64x8_16x32x1_4x4_4x8_2x2`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_tn_sm50.cu#L409)

<a id="rule-e0c6569d4242c"></a> `SM50_device_qgemm_tn / 64x32x8_32x16x1_4x4_8x4_2x2`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_tn_sm50.cu#L439)

<a id="rule-ff3d0a2e7b5b9"></a> `SM50_device_qgemm_tn / 16x64x16_8x16x1_2x2_4x8_2x4`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_tn_sm50.cu#L469)

<a id="rule-65dbf009d445f"></a> `SM50_device_qgemm_tn / 32x32x8_16x8x1_2x2_8x4_2x4`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_tn_sm50.cu#L499)

<a id="rule-2afce20e56a0e"></a> `SM50_device_qgemm_tn / 32x64x8_16x16x1_4x2_4x8_2x4`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_tn_sm50.cu#L529)

<a id="rule-aa6d94df2ba33"></a> `SM50_device_qgemm_tn / 32x128x8_16x32x1_4x4_4x8_2x4`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_tn_sm50.cu#L559)

<a id="rule-834bd5e5ea392"></a> `SM50_device_qgemm_tn / 64x64x8_32x16x1_4x4_8x4_2x4`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_tn_sm50.cu#L589)

<a id="rule-f451eeb46aa66"></a> `SM50_device_qgemm_tn / 32x32x8_8x16x1_2x2_4x8_4x2`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_tn_sm50.cu#L619)

<a id="rule-28b8e297de331"></a> `SM50_device_qgemm_tn / 64x32x8_16x16x1_4x2_4x8_4x2`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_tn_sm50.cu#L649)

<a id="rule-204745cf530d4"></a> `SM50_device_qgemm_tn / 64x64x8_16x32x1_4x4_4x8_4x2`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_tn_sm50.cu#L679)

<a id="rule-87227bae59890"></a> `SM50_device_qgemm_tn / 128x32x8_32x16x1_4x4_8x4_4x2`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_tn_sm50.cu#L709)

<a id="rule-a8c662167886d"></a> `SM50_device_qgemm_tn / 32x64x16_8x16x1_2x2_4x8_4x4`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_tn_sm50.cu#L739)

<a id="rule-28ad6923dc148"></a> `SM50_device_qgemm_tn / 64x32x16_16x8x1_2x2_8x4_4x4`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_tn_sm50.cu#L769)

<a id="rule-ee5a5b5a5b586"></a> `SM50_device_qgemm_tn / 64x64x8_16x16x1_4x2_4x8_4x4`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_tn_sm50.cu#L799)

<a id="rule-a6281fb870e9a"></a> `SM50_device_qgemm_tn / 64x128x8_16x32x1_4x4_4x8_4x4`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_tn_sm50.cu#L829)

<a id="rule-36f81475a0357"></a> `SM50_device_qgemm_tn / 128x64x8_32x16x1_4x4_8x4_4x4`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_qgemm_tn_sm50.cu#L859)

<a id="rule-ac744e4fbef87"></a> `SM50_device_qgemm_tn / 8x32x8_8x32x1_2x4_4x8_1x1`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_qgemm_tn_sm50.cu#L79)

[返回SM50 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ba699996b)
