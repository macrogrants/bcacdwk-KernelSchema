# SM90 · 输入与测试条件（16）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-8eaf10a922058"></a> `SM90_Device_Gemm_s8t_s8n_s8n_tensor_op_gmma_s32_tensor_broadcast / 128x128x128_2x2x1_ActReLU_Bin0Mul_Bin1Plus_UnaryHardSwish`。测试驱动 `test::gemm::device::TestAllTensorBroadcast<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_s8_s8_s8_tensor_op_s32_tensor_broadcast.cu#L103)

<a id="rule-e294b1176cec3"></a> `SM90_Device_Trmm_cf64n_cf64n_cf64t_ls_u_nu_tensor_op_f64_gaussian / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_cf64_cf64_cf64_tensor_op_f64_sm90.cu#L90)

<a id="rule-38734aff38c66"></a> `SM90_Device_Trmm_cf64h_cf64n_cf64t_ls_u_nu_tensor_op_f64 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_cf64_cf64_cf64_tensor_op_f64_sm90.cu#L131)

<a id="rule-d9df82b6bcf63"></a> `SM90_Device_Trmm_cf64n_cf64n_cf64t_ls_u_nu_tensor_op_f64_gaussian / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_cf64_cf64_cf64_tensor_op_f64_sm90.cu#L90)

<a id="rule-d0b3350f6675b"></a> `SM90_Device_Trmm_cf64h_cf64n_cf64t_ls_u_nu_tensor_op_f64 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_cf64_cf64_cf64_tensor_op_f64_sm90.cu#L131)

<a id="rule-040787e5f89c5"></a> `SM90_Device_Trmm_f64n_f64n_f64t_rs_l_nu_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_f64_f64_f64_tensor_op_f64_sm90.cu#L85)

<a id="rule-f23d64433b099"></a> `SM90_Device_Trmm_f64t_f64t_f64n_rs_l_nu_tensor_op_f64 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_f64_f64_f64_tensor_op_f64_sm90.cu#L121)

<a id="rule-84453e36046c0"></a> `SM90_Device_Trmm_f64n_f64n_f64t_rs_l_nu_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_f64_f64_f64_tensor_op_f64_sm90.cu#L85)

<a id="rule-bbfbc5520cf80"></a> `SM90_Device_Trmm_f64t_f64t_f64n_rs_l_nu_tensor_op_f64 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_f64_f64_f64_tensor_op_f64_sm90.cu#L121)

<a id="rule-c1a421cfffd81"></a> `SM90_Structured_Sparse_Gemm_Compressor_Device / f16_t`。测试要求 `testbed.run_auto()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/device/sm90_sparse_gemm_compressor_f16.cu#L69)

<a id="rule-78d2aa15ed230"></a> `SM90_Structured_Sparse_Gemm_Compressor_Device / f16_n`。测试要求 `testbed.run_auto()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/device/sm90_sparse_gemm_compressor_f16.cu#L92)

<a id="rule-28287c1abd0e6"></a> `SM90_Structured_Sparse_Gemm_Compressor_Device / f16_t`。测试要求 `testbed.run_auto()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm90_sparse_gemm_compressor_f16.cu#L69)

<a id="rule-42a2cd76cfa1b"></a> `SM90_Structured_Sparse_Gemm_Compressor_Device / f16_n`。测试要求 `testbed.run_auto()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm90_sparse_gemm_compressor_f16.cu#L92)

<a id="rule-0cb46c967b5cd"></a> `SM90_Structured_Sparse_Gemm_Compressor_Device / f32_t`。测试要求 `testbed.run_auto()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/device/sm90_sparse_gemm_compressor_f32.cu#L69)

<a id="rule-7a148e752758e"></a> `SM90_Structured_Sparse_Gemm_Compressor_Device / f32_n`。测试要求 `testbed.run_auto()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/device/sm90_sparse_gemm_compressor_f32.cu#L92)

<a id="rule-dfd04243ad2b9"></a> `SM90_Structured_Sparse_Gemm_Compressor_Device / f32_t`。测试要求 `testbed.run_auto()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm90_sparse_gemm_compressor_f32.cu#L69)

<a id="rule-11dcf73177a38"></a> `SM90_Structured_Sparse_Gemm_Compressor_Device / f32_n`。测试要求 `testbed.run_auto()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm90_sparse_gemm_compressor_f32.cu#L92)

<a id="rule-4daf27d138fcd"></a> `SM90_Structured_Sparse_Gemm_Compressor_Device / f8_t`。测试要求 `testbed.run_auto()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/device/sm90_sparse_gemm_compressor_f8.cu#L69)

<a id="rule-54de967650143"></a> `SM90_Structured_Sparse_Gemm_Compressor_Device / f8_n`。测试要求 `testbed.run_auto()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/device/sm90_sparse_gemm_compressor_f8.cu#L92)

<a id="rule-e3e14aac1d4fe"></a> `SM90_Structured_Sparse_Gemm_Compressor_Device / f8_t`。测试要求 `testbed.run_auto()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm90_sparse_gemm_compressor_f8.cu#L69)

<a id="rule-0d34f7bf3d8f8"></a> `SM90_Structured_Sparse_Gemm_Compressor_Device / f8_n`。测试要求 `testbed.run_auto()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm90_sparse_gemm_compressor_f8.cu#L92)

<a id="rule-4f4e37bd6a395"></a> `::copy_vec_pred`。测试失败的条件是该谓词不成立：`cute::is_static_v<decltype(shape(dDst))>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L543)

<a id="rule-48b25bddb0a13"></a> `::copy_vec_pred`。测试失败的条件是该谓词不成立：`cute::is_static_v<decltype(shape(dDst))>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L512)

<a id="rule-43b902e787d49"></a> `::copy_vec_pred`。测试失败的条件是该谓词不成立：`cute::is_static_v<decltype(shape(dDst))>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L493)

<a id="rule-26359487f15a6"></a> `::copy_vec_pred`。测试失败的条件是该谓词不成立：`cute::is_static_v<decltype(shape(dDst))>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L543)

<a id="rule-46aa3db8b940f"></a> `::copy_vec_pred`。测试失败的条件是该谓词不成立：`cute::is_static_v<decltype(shape(dDst))>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L542)

<a id="rule-f54782781c791"></a> `::copy_vec_pred`。测试失败的条件是该谓词不成立：`cute::is_static_v<decltype(shape(dSrc))>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L542)

<a id="rule-c7d9d15a3d24e"></a> `::copy_vec_pred`。测试失败的条件是该谓词不成立：`cute::is_static_v<decltype(shape(dSrc))>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L511)

<a id="rule-e2630dcb4b571"></a> `::copy_vec_pred`。测试失败的条件是该谓词不成立：`cute::is_static_v<decltype(shape(dSrc))>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L492)

<a id="rule-f811b7e21a4c6"></a> `::copy_vec_pred`。测试失败的条件是该谓词不成立：`cute::is_static_v<decltype(shape(dSrc))>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L542)

<a id="rule-51ff1e8fb93b9"></a> `::copy_vec_pred`。测试失败的条件是该谓词不成立：`cute::is_static_v<decltype(shape(dSrc))>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L541)

<a id="rule-5c6ef9a6aa434"></a> `::copy_vec_pred`。测试失败的条件是该谓词不成立：`cute::size(dSrc) == cute::size(dDst`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L546)

<a id="rule-35e5da2768f16"></a> `::copy_vec_pred`。测试失败的条件是该谓词不成立：`cute::size(dSrc) == cute::size(dDst`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L515)

<a id="rule-5438c6586a723"></a> `::copy_vec_pred`。测试失败的条件是该谓词不成立：`cute::size(dSrc) == cute::size(dDst`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L496)

<a id="rule-997658994cdf1"></a> `::copy_vec_pred`。测试失败的条件是该谓词不成立：`cute::size(dSrc) == cute::size(dDst`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L546)

<a id="rule-89d61746eac70"></a> `::copy_vec_pred`。测试失败的条件是该谓词不成立：`cute::size(dSrc) == cute::size(dDst`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L545)

<a id="rule-591c914393e8b"></a> `::copy_vec_pred`。测试失败的条件是该谓词不成立：`cute::sizeof_bits_v<typename TensorSrc::element_type> == cute::sizeof_bits_v<typename TensorDst::element_type>,`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L544)

<a id="rule-4720c39926058"></a> `::copy_vec_pred`。测试失败的条件是该谓词不成立：`cute::sizeof_bits_v<typename TensorSrc::element_type> == cute::sizeof_bits_v<typename TensorDst::element_type>,`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L513)

<a id="rule-349580b0fb977"></a> `::copy_vec_pred`。测试失败的条件是该谓词不成立：`cute::sizeof_bits_v<typename TensorSrc::element_type> == cute::sizeof_bits_v<typename TensorDst::element_type>,`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L494)

<a id="rule-b7b0e81f9c34a"></a> `::copy_vec_pred`。测试失败的条件是该谓词不成立：`cute::sizeof_bits_v<typename TensorSrc::element_type> == cute::sizeof_bits_v<typename TensorDst::element_type>,`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L544)

<a id="rule-2afb3b0b295a8"></a> `::copy_vec_pred`。测试失败的条件是该谓词不成立：`cute::sizeof_bits_v<typename TensorSrc::element_type> == cute::sizeof_bits_v<typename TensorDst::element_type>,`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L543)

<a id="rule-782dd338d8ce5"></a> 入口要求 `w_high.dtype() == torch::kBFloat16` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/gemm/sm90/entry.cc#L90)

<a id="rule-6519c4076bbb7"></a> 入口要求 `w_high.is_contiguous()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/gemm/sm90/entry.cc#L86)

<a id="rule-d17c334dbe401"></a> 入口要求 `w_low.dtype() == torch::kBFloat16` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/gemm/sm90/entry.cc#L91)

<a id="rule-0643e2d49250d"></a> 入口要求 `w_low.is_contiguous()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/gemm/sm90/entry.cc#L87)

<a id="rule-4d9f895cbf03c"></a> 入口要求 `x.dtype() == torch::kBFloat16` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/gemm/sm90/entry.cc#L89)

<a id="rule-f1a24223442d8"></a> 入口要求 `x.is_contiguous()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/gemm/sm90/entry.cc#L85)

<a id="rule-d3df0a13b6b79"></a> 测试要求 `K % alignment_K == 0` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_f32_blockwise.cu#L147)

<a id="rule-6b6f393f0707e"></a> 测试要求 `K % alignment_K == 0` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_f32_blockwise.cu#L147)

<a id="rule-4aa26b9b497c2"></a> 测试要求 `K % size<2>(MmaTileShape{}) == 0` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_f32_blockwise.cu#L148)

<a id="rule-da65827cc6e57"></a> 测试要求 `K % size<2>(MmaTileShape{}) == 0` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_f32_blockwise.cu#L148)

<a id="rule-d4ec0e6def032"></a> 测试要求 `M % alignment_M == 0` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_f32_blockwise.cu#L145)

<a id="rule-3700b9673904f"></a> 测试要求 `M % alignment_M == 0` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_f32_blockwise.cu#L145)

<a id="rule-eeced6053b25c"></a> 测试要求 `N % alignment_N == 0` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_f32_blockwise.cu#L146)

<a id="rule-f421719320014"></a> 测试要求 `N % alignment_N == 0` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_f32_blockwise.cu#L146)

<a id="rule-2791eaa14341c"></a> 测试要求 `cudaDeviceSynchronize() == cudaSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_f32_blockwise.cu#L211)

<a id="rule-91ebf5060438e"></a> 测试要求 `cudaDeviceSynchronize() == cudaSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_f32_blockwise.cu#L211)

<a id="rule-6b70dc7313edf"></a> 测试要求 `gemm.can_implement(arguments) == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_f32_blockwise.cu#L208)

<a id="rule-69838acb02f4f"></a> 测试要求 `gemm.can_implement(arguments) == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_f32_blockwise.cu#L208)

<a id="rule-c1c139b9ef5ab"></a> 测试要求 `gemm.initialize(arguments, workspace.get()) == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_f32_blockwise.cu#L209)

<a id="rule-9686fbcfc4c1d"></a> 测试要求 `gemm.initialize(arguments, workspace.get()) == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_f32_blockwise.cu#L209)

<a id="rule-6c834323fd2de"></a> 测试要求 `gemm.run() == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_f32_blockwise.cu#L210)

<a id="rule-ee5dec616d6af"></a> 测试要求 `gemm.run() == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_f32_blockwise.cu#L210)

<a id="rule-8a0eff6bab64f"></a> `::store`。测试失败的条件是该谓词不成立：`epi_tile_m % mma_tile_m == 0`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L753)

<a id="rule-26907ccc53538"></a> `::store`。测试失败的条件是该谓词不成立：`epi_tile_m % mma_tile_m == 0`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L671)

<a id="rule-7f03aa48f6c75"></a> `::store`。测试失败的条件是该谓词不成立：`epi_tile_m % mma_tile_m == 0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L789)

<a id="rule-11c1acd7d1928"></a> `::store`。测试失败的条件是该谓词不成立：`epi_tile_m % mma_tile_m == 0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L753)

<a id="rule-7384781b46ceb"></a> `::store`。测试失败的条件是该谓词不成立：`epi_tile_m % mma_tile_m == 0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L760)

<a id="rule-b4b57ee9c21a3"></a> `::store`。测试失败的条件是该谓词不成立：`epi_tile_m % mma_tile_m == 0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L671)

<a id="rule-1247aeb09d0f6"></a> `::store`。测试失败的条件是该谓词不成立：`epi_tile_m % mma_tile_m == 0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L671)

<a id="rule-6b5fb1defa570"></a> `::store`。测试失败的条件是该谓词不成立：`epi_tile_m % mma_tile_m == 0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L671)

<a id="rule-3b656abf86d14"></a> `::store`。测试失败的条件是该谓词不成立：`epi_tile_m % mma_tile_m == 0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L670)

<a id="rule-98ebd1cb78122"></a> `::store`。测试失败的条件是该谓词不成立：`mma_tile_m == epi_tile_m`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L599)

<a id="rule-7e13a62b58a39"></a> `::store`。测试失败的条件是该谓词不成立：`mma_tile_n % epi_tile_n == 0`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L600)

<a id="rule-82940dad72099"></a> `::store`。测试失败的条件是该谓词不成立：`mma_tile_n % epi_tile_n == 0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L762)

<a id="rule-b0ec9966adbe4"></a> `::store`。测试失败的条件是该谓词不成立：`mma_tile_n % epi_tile_n == 0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L672)

<a id="rule-c810c2b11a3d0"></a> `::store`。测试失败的条件是该谓词不成立：`size<0>(tRS_rAcc) % FragmentSize == 0`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L719)

<a id="rule-b5cbc63108d0a"></a> `::store`。测试失败的条件是该谓词不成立：`size<0>(tRS_rAcc) % FragmentSize == 0`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L564)

<a id="rule-ab1c13e39bf34"></a> `::store`。测试失败的条件是该谓词不成立：`size<0>(tRS_rAcc) % FragmentSize == 0`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L626)

<a id="rule-524b6e45a8f3b"></a> `::store`。测试失败的条件是该谓词不成立：`size<0>(tRS_rAcc) % FragmentSize == 0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L755)

<a id="rule-d5e7fcd1bf44f"></a> `::store`。测试失败的条件是该谓词不成立：`size<0>(tRS_rAcc) % FragmentSize == 0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L719)

<a id="rule-6b2b5f44fba0a"></a> `::store`。测试失败的条件是该谓词不成立：`size<0>(tRS_rAcc) % FragmentSize == 0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L726)

<a id="rule-77ad12ef87442"></a> `::store`。测试失败的条件是该谓词不成立：`size<0>(tRS_rAcc) % FragmentSize == 0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L626)

<a id="rule-9a2bd0ba4e727"></a> `::store`。测试失败的条件是该谓词不成立：`size<0>(tRS_rAcc) % FragmentSize == 0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L626)

<a id="rule-4f06a9ce9b7df"></a> `::store`。测试失败的条件是该谓词不成立：`size<0>(tRS_rAcc) % FragmentSize == 0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L626)

<a id="rule-5dfabca67c062"></a> `::store`。测试失败的条件是该谓词不成立：`size<0>(tRS_rAcc) % FragmentSize == 0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L625)

<a id="rule-5f173e1d046d7"></a> `::store`。分支 `条件分支 (epi_tile_m * epi_tile_n > mma_tile_m * mma_tile_n)`。测试失败的条件是该谓词不成立：`epi_tile_n % mma_tile_n == 0`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L757)

<a id="rule-c83eb783c2cb6"></a> `::store`。分支 `条件分支 (epi_tile_m * epi_tile_n > mma_tile_m * mma_tile_n)`。测试失败的条件是该谓词不成立：`epi_tile_n % mma_tile_n == 0`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L675)

<a id="rule-244901ea46330"></a> `::store`。分支 `条件分支 (epi_tile_m * epi_tile_n > mma_tile_m * mma_tile_n)`。测试失败的条件是该谓词不成立：`epi_tile_n % mma_tile_n == 0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L757)

<a id="rule-0a95e16e9a4aa"></a> `::store`。分支 `条件分支 (epi_tile_m * epi_tile_n > mma_tile_m * mma_tile_n)`。测试失败的条件是该谓词不成立：`epi_tile_n % mma_tile_n == 0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L675)

<a id="rule-a702b5497bb18"></a> `::store`。分支 `条件分支 (epi_tile_m * epi_tile_n > mma_tile_m * mma_tile_n)`。测试失败的条件是该谓词不成立：`epi_tile_n % mma_tile_n == 0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L675)

<a id="rule-c78f39c0f8d49"></a> `::store`。分支 `条件分支 (epi_tile_m * epi_tile_n > mma_tile_m * mma_tile_n)`。测试失败的条件是该谓词不成立：`epi_tile_n % mma_tile_n == 0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L675)

<a id="rule-779305f52921e"></a> `::store`。分支 `条件分支 (epi_tile_m * epi_tile_n > mma_tile_m * mma_tile_n)，前项的 else 分支`。测试失败的条件是该谓词不成立：`mma_tile_n % epi_tile_n == 0`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L760)

<a id="rule-556e83133006b"></a> `::store`。分支 `条件分支 (epi_tile_m * epi_tile_n > mma_tile_m * mma_tile_n)，前项的 else 分支`。测试失败的条件是该谓词不成立：`mma_tile_n % epi_tile_n == 0`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L678)

<a id="rule-34cab34d32868"></a> `::store`。分支 `条件分支 (epi_tile_m * epi_tile_n > mma_tile_m * mma_tile_n)，前项的 else 分支`。测试失败的条件是该谓词不成立：`mma_tile_n % epi_tile_n == 0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L760)

<a id="rule-adaba05f5c83b"></a> `::store`。分支 `条件分支 (epi_tile_m * epi_tile_n > mma_tile_m * mma_tile_n)，前项的 else 分支`。测试失败的条件是该谓词不成立：`mma_tile_n % epi_tile_n == 0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L678)

<a id="rule-5c0712e9dd10d"></a> `::store`。分支 `条件分支 (epi_tile_m * epi_tile_n > mma_tile_m * mma_tile_n)，前项的 else 分支`。测试失败的条件是该谓词不成立：`mma_tile_n % epi_tile_n == 0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L678)

<a id="rule-03f0949c8a31d"></a> `::store`。分支 `条件分支 (epi_tile_m * epi_tile_n > mma_tile_m * mma_tile_n)，前项的 else 分支`。测试失败的条件是该谓词不成立：`mma_tile_n % epi_tile_n == 0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L678)

<a id="rule-b9cbd3663da80"></a> `::store`。分支 `条件分支 (epi_tile_n > mma_tile_n)`。测试失败的条件是该谓词不成立：`epi_tile_n % mma_tile_n == 0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L793)

<a id="rule-466bae2ae0ee0"></a> `::store`。分支 `条件分支 (epi_tile_n > mma_tile_n)，前项的 else 分支`。测试失败的条件是该谓词不成立：`mma_tile_n % epi_tile_n == 0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L796)

[返回SM90 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-907c823e8)
