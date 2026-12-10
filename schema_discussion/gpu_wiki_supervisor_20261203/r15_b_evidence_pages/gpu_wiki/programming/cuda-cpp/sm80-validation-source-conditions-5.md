# SM80 · 输入与测试条件（5）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-aa45dcfb66dcb"></a> `SM80_Device_Gemm_f64t_f64n_f64n_simt_f64 / 128x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm80_gemm_f64_f64_f64_simt.cu#L110)

<a id="rule-e056359a473ce"></a> `SM80_Device_Gemm_f64t_f64t_f64n_simt_f64 / 128x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm80_gemm_f64_f64_f64_simt.cu#L131)

<a id="rule-5e2ed86691d75"></a> `SM80_Device_Gemm_f64n_f64t_f64n_tensor_op_f64 / 128x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm80_gemm_f64_f64_f64_tensor_op_f64.cu#L72)

<a id="rule-4dc9c7c83f0c2"></a> `SM80_Device_Gemm_f64t_f64n_f64n_tensor_op_f64 / 128x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm80_gemm_f64_f64_f64_tensor_op_f64.cu#L93)

<a id="rule-dc5d40a78c4cf"></a> `SM80_Device_Gemm_f64n_f64t_f64n_tensor_op_f64 / 128x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm80_gemm_f64_f64_f64_tensor_op_f64.cu#L72)

<a id="rule-d94e1f9e7600d"></a> `SM80_Device_Gemm_f64t_f64n_f64n_tensor_op_f64 / 128x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm80_gemm_f64_f64_f64_tensor_op_f64.cu#L93)

<a id="rule-72e39d2ed6a54"></a> `SM80_Device_Gemm_s8t_s8n_s32n_tensor_op_s32 / 128x128x32_64x64x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm80_gemm_s8_s8_s32_tensor_op.cu#L83)

<a id="rule-e71193374cd2c"></a> `SM80_Device_Gemm_s8t_s8n_s32n_tensor_op_s32 / 128x128x32_64x64x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm80_gemm_s8_s8_s32_tensor_op.cu#L83)

<a id="rule-588b9ffff20a1"></a> `SM80_Device_Gemm_tf32n_tf32n_f32n_tensor_op_f32 / 128x128x32_64x64x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm80_gemm_tf32_tf32_f32_tensor_op_f32.cu#L72)

<a id="rule-7fb4ac5ca4b5c"></a> `SM80_Device_Gemm_tf32n_tf32t_f32n_tensor_op_f32 / 128x128x32_64x64x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm80_gemm_tf32_tf32_f32_tensor_op_f32.cu#L92)

<a id="rule-6176bd1634755"></a> `SM80_Device_Gemm_tf32t_tf32n_f32n_tensor_op_f32 / 128x128x32_64x64x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm80_gemm_tf32_tf32_f32_tensor_op_f32.cu#L112)

<a id="rule-77257907c1ae3"></a> `SM80_Device_Gemm_tf32t_tf32t_f32n_tensor_op_f32 / 128x128x32_64x64x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm80_gemm_tf32_tf32_f32_tensor_op_f32.cu#L132)

<a id="rule-7298c2255256c"></a> `SM80_Device_Gemm_tf32n_tf32n_f32n_tensor_op_f32 / 128x128x32_64x64x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm80_gemm_tf32_tf32_f32_tensor_op_f32.cu#L72)

<a id="rule-79c8379e2abdf"></a> `SM80_Device_Gemm_tf32n_tf32t_f32n_tensor_op_f32 / 128x128x32_64x64x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm80_gemm_tf32_tf32_f32_tensor_op_f32.cu#L92)

<a id="rule-1b08fdbf87f27"></a> `SM80_Device_Gemm_tf32t_tf32n_f32n_tensor_op_f32 / 128x128x32_64x64x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm80_gemm_tf32_tf32_f32_tensor_op_f32.cu#L112)

<a id="rule-1b7c6771190a5"></a> `SM80_Device_Gemm_tf32t_tf32t_f32n_tensor_op_f32 / 128x128x32_64x64x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm80_gemm_tf32_tf32_f32_tensor_op_f32.cu#L132)

<a id="rule-dcde6bcd55433"></a> `SM80_Device_Gemm_f32at_f32an_f32t_simt_f32 / 128x128x8_32x64x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>( stride_factor_A, stride_factor_B, stride_factor_C )` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_sgemm_tn_sm80.cu#L173)

<a id="rule-e32da991867fe"></a> `SM80_Device_Gemm_f32at_f32an_f32t_simt_f32 / 128x128x8_32x64x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>( stride_factor_A, stride_factor_B, stride_factor_C )` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_sgemm_tn_sm80.cu#L173)

<a id="rule-098b96474eeb8"></a> `SM80_Device_Gemm_XOR_b1t_b1n_s32t_tensor_op_s32 / 128x256x1024_64x64x1024`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32t_tensor_op_s32_sm80.cu#L72)

<a id="rule-a0cf811d89fd1"></a> `SM80_Device_Gemm_XOR_b1t_b1n_s32t_tensor_op_s32 / 256x128x1024_64x64x1024`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32t_tensor_op_s32_sm80.cu#L92)

<a id="rule-d435afb582841"></a> `SM80_Device_Gemm_XOR_b1t_b1n_s32t_tensor_op_s32 / 128x128x1024_64x64x1024`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32t_tensor_op_s32_sm80.cu#L113)

<a id="rule-cf258eac22edc"></a> `SM80_Device_Gemm_XOR_b1t_b1n_s32t_tensor_op_s32 / 256x64x1024_64x64x1024`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32t_tensor_op_s32_sm80.cu#L133)

<a id="rule-e3c3faca94b06"></a> `SM80_Device_Gemm_XOR_b1t_b1n_s32t_tensor_op_s32 / 64x256x1024_64x64x1024`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32t_tensor_op_s32_sm80.cu#L153)

<a id="rule-ed8627bd9101a"></a> `SM80_Device_Gemm_XOR_b1t_b1n_s32t_tensor_op_s32 / 64x128x1024_32x64x1024`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32t_tensor_op_s32_sm80.cu#L173)

<a id="rule-d77a5e64b33a4"></a> `SM80_Device_Gemm_XOR_b1t_b1n_s32t_tensor_op_s32 / 128x64x1024_64x32x1024`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32t_tensor_op_s32_sm80.cu#L193)

<a id="rule-c2536086d8294"></a> `SM80_Device_Gemm_XOR_b1t_b1n_s32t_tensor_op_s32 / 64x64x1024_32x32x1024`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32t_tensor_op_s32_sm80.cu#L213)

<a id="rule-39f6bd92f281e"></a> `SM80_Device_Gemm_XOR_b1t_b1n_s32t_tensor_op_s32 / 128x256x512_64x64x512`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32t_tensor_op_s32_sm80.cu#L233)

<a id="rule-3c70a468dafb2"></a> `SM80_Device_Gemm_XOR_b1t_b1n_s32t_tensor_op_s32 / 256x128x512_64x64x512`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32t_tensor_op_s32_sm80.cu#L253)

<a id="rule-83ef9187b9233"></a> `SM80_Device_Gemm_XOR_b1t_b1n_s32t_tensor_op_s32 / 128x128x512_64x64x512`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32t_tensor_op_s32_sm80.cu#L273)

<a id="rule-7dfcdccc61c54"></a> `SM80_Device_Gemm_XOR_b1t_b1n_s32t_tensor_op_s32 / 256x64x512_64x64x512`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32t_tensor_op_s32_sm80.cu#L293)

<a id="rule-1f2027f2d8d6f"></a> `SM80_Device_Gemm_XOR_b1t_b1n_s32t_tensor_op_s32 / 64x256x512_64x64x512`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32t_tensor_op_s32_sm80.cu#L313)

<a id="rule-f5b770420e493"></a> `SM80_Device_Gemm_XOR_b1t_b1n_s32t_tensor_op_s32 / 64x128x512_32x64x512`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32t_tensor_op_s32_sm80.cu#L333)

<a id="rule-64f4da9947540"></a> `SM80_Device_Gemm_XOR_b1t_b1n_s32t_tensor_op_s32 / 128x64x512_64x32x512`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32t_tensor_op_s32_sm80.cu#L353)

<a id="rule-e18998421ca92"></a> `SM80_Device_Gemm_XOR_b1t_b1n_s32t_tensor_op_s32 / 64x64x512_32x32x512`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32t_tensor_op_s32_sm80.cu#L373)

<a id="rule-7be3951ef4341"></a> `SM80_Device_Gemm_XOR_b1t_b1n_s32t_tensor_op_s32 / 128x256x1024_64x64x1024`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32t_tensor_op_s32_sm80.cu#L72)

<a id="rule-c9b90f06fe8ae"></a> `SM80_Device_Gemm_XOR_b1t_b1n_s32t_tensor_op_s32 / 256x128x1024_64x64x1024`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32t_tensor_op_s32_sm80.cu#L92)

<a id="rule-08aacb6f4bd3c"></a> `SM80_Device_Gemm_XOR_b1t_b1n_s32t_tensor_op_s32 / 128x128x1024_64x64x1024`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32t_tensor_op_s32_sm80.cu#L113)

<a id="rule-858826b70a4c0"></a> `SM80_Device_Gemm_XOR_b1t_b1n_s32t_tensor_op_s32 / 256x64x1024_64x64x1024`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32t_tensor_op_s32_sm80.cu#L133)

<a id="rule-51d61398c7bd0"></a> `SM80_Device_Gemm_XOR_b1t_b1n_s32t_tensor_op_s32 / 64x256x1024_64x64x1024`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32t_tensor_op_s32_sm80.cu#L153)

<a id="rule-782fbe5a64f5a"></a> `SM80_Device_Gemm_XOR_b1t_b1n_s32t_tensor_op_s32 / 64x128x1024_32x64x1024`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32t_tensor_op_s32_sm80.cu#L173)

<a id="rule-b1e0bd631d6f7"></a> `SM80_Device_Gemm_XOR_b1t_b1n_s32t_tensor_op_s32 / 128x64x1024_64x32x1024`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32t_tensor_op_s32_sm80.cu#L193)

<a id="rule-168dfeaffd039"></a> `SM80_Device_Gemm_XOR_b1t_b1n_s32t_tensor_op_s32 / 64x64x1024_32x32x1024`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32t_tensor_op_s32_sm80.cu#L213)

<a id="rule-b2e618aeb7dfa"></a> `SM80_Device_Gemm_XOR_b1t_b1n_s32t_tensor_op_s32 / 128x256x512_64x64x512`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32t_tensor_op_s32_sm80.cu#L233)

<a id="rule-98f914217521a"></a> `SM80_Device_Gemm_XOR_b1t_b1n_s32t_tensor_op_s32 / 256x128x512_64x64x512`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32t_tensor_op_s32_sm80.cu#L253)

<a id="rule-5c56b81423b7c"></a> `SM80_Device_Gemm_XOR_b1t_b1n_s32t_tensor_op_s32 / 128x128x512_64x64x512`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32t_tensor_op_s32_sm80.cu#L273)

<a id="rule-52d0703b9b429"></a> `SM80_Device_Gemm_XOR_b1t_b1n_s32t_tensor_op_s32 / 256x64x512_64x64x512`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32t_tensor_op_s32_sm80.cu#L293)

<a id="rule-f67d3ce92afbd"></a> `SM80_Device_Gemm_XOR_b1t_b1n_s32t_tensor_op_s32 / 64x256x512_64x64x512`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32t_tensor_op_s32_sm80.cu#L313)

<a id="rule-cd90567288beb"></a> `SM80_Device_Gemm_XOR_b1t_b1n_s32t_tensor_op_s32 / 64x128x512_32x64x512`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32t_tensor_op_s32_sm80.cu#L333)

<a id="rule-475dc67bab5c4"></a> `SM80_Device_Gemm_XOR_b1t_b1n_s32t_tensor_op_s32 / 128x64x512_64x32x512`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32t_tensor_op_s32_sm80.cu#L353)

<a id="rule-be4be840541da"></a> `SM80_Device_Gemm_XOR_b1t_b1n_s32t_tensor_op_s32 / 64x64x512_32x32x512`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32t_tensor_op_s32_sm80.cu#L373)

<a id="rule-d76e0c2d73b66"></a> `SM80_Device_Gemm_bf16n_bf16n_f32t_tensor_op_f32 / 128x256x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_bf16n_bf16n_f32t_tensor_op_f32_sm80.cu#L69)

<a id="rule-5a2eb22bee999"></a> `SM80_Device_Gemm_bf16n_bf16n_f32t_tensor_op_f32 / 256x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_bf16n_bf16n_f32t_tensor_op_f32_sm80.cu#L88)

<a id="rule-edad3e2a32f25"></a> `SM80_Device_Gemm_bf16n_bf16n_f32t_tensor_op_f32 / 128x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_bf16n_bf16n_f32t_tensor_op_f32_sm80.cu#L107)

<a id="rule-f9a8bc43261bf"></a> `SM80_Device_Gemm_bf16n_bf16n_f32t_tensor_op_f32 / 256x64x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_bf16n_bf16n_f32t_tensor_op_f32_sm80.cu#L126)

<a id="rule-c367020bcc241"></a> `SM80_Device_Gemm_bf16n_bf16n_f32t_tensor_op_f32 / 64x256x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_bf16n_bf16n_f32t_tensor_op_f32_sm80.cu#L145)

<a id="rule-fb751e881c166"></a> `SM80_Device_Gemm_bf16n_bf16n_f32t_tensor_op_f32 / 64x128x64_32x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_bf16n_bf16n_f32t_tensor_op_f32_sm80.cu#L164)

<a id="rule-9c4dcb3341f03"></a> `SM80_Device_Gemm_bf16n_bf16n_f32t_tensor_op_f32 / 128x64x64_64x32x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_bf16n_bf16n_f32t_tensor_op_f32_sm80.cu#L183)

<a id="rule-4aa8585ebaba3"></a> `SM80_Device_Gemm_bf16n_bf16n_f32t_tensor_op_f32 / 64x64x64_32x32x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_bf16n_bf16n_f32t_tensor_op_f32_sm80.cu#L202)

<a id="rule-4da3dcd4da7fa"></a> `SM80_Device_Gemm_bf16n_bf16n_f32t_tensor_op_f32 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_bf16n_bf16n_f32t_tensor_op_f32_sm80.cu#L221)

<a id="rule-04752ead83d41"></a> `SM80_Device_Gemm_bf16n_bf16n_f32t_tensor_op_f32 / 256x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_bf16n_bf16n_f32t_tensor_op_f32_sm80.cu#L240)

<a id="rule-3a4a5bf1231c0"></a> `SM80_Device_Gemm_bf16n_bf16n_f32t_tensor_op_f32 / 128x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_bf16n_bf16n_f32t_tensor_op_f32_sm80.cu#L259)

<a id="rule-9dd53bccb9bbf"></a> `SM80_Device_Gemm_bf16n_bf16n_f32t_tensor_op_f32 / 256x64x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_bf16n_bf16n_f32t_tensor_op_f32_sm80.cu#L278)

<a id="rule-fed510e611fe7"></a> `SM80_Device_Gemm_bf16n_bf16n_f32t_tensor_op_f32 / 64x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_bf16n_bf16n_f32t_tensor_op_f32_sm80.cu#L297)

<a id="rule-d5f8b5312d3bb"></a> `SM80_Device_Gemm_bf16n_bf16n_f32t_tensor_op_f32 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_bf16n_bf16n_f32t_tensor_op_f32_sm80.cu#L316)

<a id="rule-54c8c743bda20"></a> `SM80_Device_Gemm_bf16n_bf16n_f32t_tensor_op_f32 / 128x64x32_64x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_bf16n_bf16n_f32t_tensor_op_f32_sm80.cu#L335)

<a id="rule-b331385f46292"></a> `SM80_Device_Gemm_bf16n_bf16n_f32t_tensor_op_f32 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_bf16n_bf16n_f32t_tensor_op_f32_sm80.cu#L354)

<a id="rule-08814cd697467"></a> `SM80_Device_Gemm_bf16n_bf16n_f32t_tensor_op_f32 / 128x256x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_bf16n_bf16n_f32t_tensor_op_f32_sm80.cu#L69)

<a id="rule-438bd815cb53f"></a> `SM80_Device_Gemm_bf16n_bf16n_f32t_tensor_op_f32 / 256x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_bf16n_bf16n_f32t_tensor_op_f32_sm80.cu#L88)

<a id="rule-5c222830f73d2"></a> `SM80_Device_Gemm_bf16n_bf16n_f32t_tensor_op_f32 / 128x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_bf16n_bf16n_f32t_tensor_op_f32_sm80.cu#L107)

<a id="rule-43ddbe74699b3"></a> `SM80_Device_Gemm_bf16n_bf16n_f32t_tensor_op_f32 / 256x64x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_bf16n_bf16n_f32t_tensor_op_f32_sm80.cu#L126)

<a id="rule-dc35044f82f7f"></a> `SM80_Device_Gemm_bf16n_bf16n_f32t_tensor_op_f32 / 64x256x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_bf16n_bf16n_f32t_tensor_op_f32_sm80.cu#L145)

<a id="rule-82599a90d5ad8"></a> `SM80_Device_Gemm_bf16n_bf16n_f32t_tensor_op_f32 / 64x128x64_32x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_bf16n_bf16n_f32t_tensor_op_f32_sm80.cu#L164)

<a id="rule-88ff1858e90b4"></a> `SM80_Device_Gemm_bf16n_bf16n_f32t_tensor_op_f32 / 128x64x64_64x32x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_bf16n_bf16n_f32t_tensor_op_f32_sm80.cu#L183)

<a id="rule-8fc0c140ff19b"></a> `SM80_Device_Gemm_bf16n_bf16n_f32t_tensor_op_f32 / 64x64x64_32x32x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_bf16n_bf16n_f32t_tensor_op_f32_sm80.cu#L202)

<a id="rule-f90951c28c6ab"></a> `SM80_Device_Gemm_bf16n_bf16n_f32t_tensor_op_f32 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_bf16n_bf16n_f32t_tensor_op_f32_sm80.cu#L221)

<a id="rule-cbaa862d5db94"></a> `SM80_Device_Gemm_bf16n_bf16n_f32t_tensor_op_f32 / 256x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_bf16n_bf16n_f32t_tensor_op_f32_sm80.cu#L240)

<a id="rule-f64138898086f"></a> `SM80_Device_Gemm_bf16n_bf16n_f32t_tensor_op_f32 / 128x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_bf16n_bf16n_f32t_tensor_op_f32_sm80.cu#L259)

<a id="rule-1ad8ab7170fa0"></a> `SM80_Device_Gemm_bf16n_bf16n_f32t_tensor_op_f32 / 256x64x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_bf16n_bf16n_f32t_tensor_op_f32_sm80.cu#L278)

<a id="rule-0a6d51c46ae9e"></a> `SM80_Device_Gemm_bf16n_bf16n_f32t_tensor_op_f32 / 64x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_bf16n_bf16n_f32t_tensor_op_f32_sm80.cu#L297)

<a id="rule-86ae121cb0f30"></a> `SM80_Device_Gemm_bf16n_bf16n_f32t_tensor_op_f32 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_bf16n_bf16n_f32t_tensor_op_f32_sm80.cu#L316)

<a id="rule-91a8e8e52a28a"></a> `SM80_Device_Gemm_bf16n_bf16n_f32t_tensor_op_f32 / 128x64x32_64x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_bf16n_bf16n_f32t_tensor_op_f32_sm80.cu#L335)

<a id="rule-ddf995e9d8f12"></a> `SM80_Device_Gemm_bf16n_bf16n_f32t_tensor_op_f32 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_bf16n_bf16n_f32t_tensor_op_f32_sm80.cu#L354)

<a id="rule-1e18a477aa0d0"></a> `SM80_Device_Gemm_f16n_f16n_f16t_tensor_op_f32 / 128x256x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f16t_tensor_op_f32_sm80.cu#L68)

<a id="rule-0ae90a776030b"></a> `SM80_Device_Gemm_f16n_f16n_f16t_tensor_op_f32 / 256x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f16t_tensor_op_f32_sm80.cu#L87)

<a id="rule-8f6f7416273d1"></a> `SM80_Device_Gemm_f16n_f16n_f16t_tensor_op_f32 / 128x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f16t_tensor_op_f32_sm80.cu#L105)

<a id="rule-28ad7edef6510"></a> `SM80_Device_Gemm_f16n_f16n_f16t_tensor_op_f32 / 256x64x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f16t_tensor_op_f32_sm80.cu#L123)

<a id="rule-ab5c287d448c6"></a> `SM80_Device_Gemm_f16n_f16n_f16t_tensor_op_f32 / 64x256x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f16t_tensor_op_f32_sm80.cu#L141)

<a id="rule-09aeef2a3a139"></a> `SM80_Device_Gemm_f16n_f16n_f16t_tensor_op_f32 / 64x128x64_32x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f16t_tensor_op_f32_sm80.cu#L159)

<a id="rule-3bb12658f3fe0"></a> `SM80_Device_Gemm_f16n_f16n_f16t_tensor_op_f32 / 128x64x64_64x32x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f16t_tensor_op_f32_sm80.cu#L177)

<a id="rule-b3cebb048d8a6"></a> `SM80_Device_Gemm_f16n_f16n_f16t_tensor_op_f32 / 64x64x64_32x32x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f16t_tensor_op_f32_sm80.cu#L195)

<a id="rule-ac3fe99d1fbe1"></a> `SM80_Device_Gemm_f16n_f16n_f16t_tensor_op_f32 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f16t_tensor_op_f32_sm80.cu#L213)

<a id="rule-25b607fe94ad6"></a> `SM80_Device_Gemm_f16n_f16n_f16t_tensor_op_f32 / 256x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f16t_tensor_op_f32_sm80.cu#L231)

<a id="rule-de6941cd9eaee"></a> `SM80_Device_Gemm_f16n_f16n_f16t_tensor_op_f32 / 128x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f16t_tensor_op_f32_sm80.cu#L249)

<a id="rule-adf9c2fb3d0f0"></a> `SM80_Device_Gemm_f16n_f16n_f16t_tensor_op_f32 / 256x64x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f16t_tensor_op_f32_sm80.cu#L267)

<a id="rule-e430e1db6d52a"></a> `SM80_Device_Gemm_f16n_f16n_f16t_tensor_op_f32 / 64x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f16t_tensor_op_f32_sm80.cu#L285)

<a id="rule-3658a6d4d7c1a"></a> `SM80_Device_Gemm_f16n_f16n_f16t_tensor_op_f32 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f16t_tensor_op_f32_sm80.cu#L303)

<a id="rule-31e499184426c"></a> `SM80_Device_Gemm_f16n_f16n_f16t_tensor_op_f32 / 128x64x32_64x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f16t_tensor_op_f32_sm80.cu#L321)

<a id="rule-a4237bce8582a"></a> `SM80_Device_Gemm_f16n_f16n_f16t_tensor_op_f32 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f16t_tensor_op_f32_sm80.cu#L339)

<a id="rule-4eb9f114fcccc"></a> `SM80_Device_Gemm_f16n_f16n_f16t_tensor_op_f32 / 128x256x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f16t_tensor_op_f32_sm80.cu#L68)

<a id="rule-167a36c68dbff"></a> `SM80_Device_Gemm_f16n_f16n_f16t_tensor_op_f32 / 256x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f16t_tensor_op_f32_sm80.cu#L87)

[返回SM80 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-4df04178c)
