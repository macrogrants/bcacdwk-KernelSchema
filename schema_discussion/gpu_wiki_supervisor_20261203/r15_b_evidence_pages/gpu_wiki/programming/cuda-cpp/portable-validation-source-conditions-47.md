# PORTABLE · 输入与测试条件（47）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-43e9811bab8e9"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_splitk.h#L137)

<a id="rule-f6e45f9d83102"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_splitk.h#L145)

<a id="rule-5be849a7840b9"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_splitk.h#L137)

<a id="rule-37fddf54e9544"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_splitk.h#L145)

<a id="rule-0393d6bedc421"></a> 测试要求 `initialize_symmetric_tensor(tensor_A.host_view(), init_A, seed + 2019, cutlass::MantissaInBits<typename Symm::ElementA>::bits)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_symm_universal.h#L213)

<a id="rule-3639592e17eed"></a> 测试要求 `initialize_symmetric_tensor(tensor_A.host_view(), init_A, seed + 2019, cutlass::MantissaInBits<typename Symm::ElementA>::bits)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_symm_universal.h#L213)

<a id="rule-781a79a17623a"></a> 测试要求 `initialize_symmetric_tensor(tensor_A.host_view(), init_A, seed + 2019, cutlass::MantissaInBits<typename Symm::ElementA>::bits)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_symm_universal.h#L213)

<a id="rule-07613eba824af"></a> 测试要求 `initialize_tensor(tensor_B.host_view(), init_B, seed + 2018, cutlass::MantissaInBits<typename Symm::ElementB>::bits)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_symm_universal.h#L214)

<a id="rule-0d10bbe8e97fa"></a> 测试要求 `initialize_tensor(tensor_B.host_view(), init_B, seed + 2018, cutlass::MantissaInBits<typename Symm::ElementB>::bits)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_symm_universal.h#L214)

<a id="rule-93eb58777f228"></a> 测试要求 `initialize_tensor(tensor_B.host_view(), init_B, seed + 2018, cutlass::MantissaInBits<typename Symm::ElementB>::bits)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_symm_universal.h#L214)

<a id="rule-ef16ca611eafc"></a> 测试要求 `initialize_tensor(tensor_C.host_view(), init_C, seed + 2017, cutlass::MantissaInBits<typename Symm::ElementC>::bits)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_symm_universal.h#L215)

<a id="rule-7396f6a6e1c03"></a> 测试要求 `initialize_tensor(tensor_C.host_view(), init_C, seed + 2017, cutlass::MantissaInBits<typename Symm::ElementC>::bits)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_symm_universal.h#L215)

<a id="rule-b38fe591694f2"></a> 测试要求 `initialize_tensor(tensor_C.host_view(), init_C, seed + 2017, cutlass::MantissaInBits<typename Symm::ElementC>::bits)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_symm_universal.h#L215)

<a id="rule-89f1dc2baf36e"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_symm_universal.h#L398)

<a id="rule-eac9c9a65b76b"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_symm_universal.h#L406)

<a id="rule-ca54767eee0ff"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_symm_universal.h#L398)

<a id="rule-3006f5e534513"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_symm_universal.h#L406)

<a id="rule-0697de57d9b1d"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_symm_universal.h#L398)

<a id="rule-fa9168d8fb55f"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_symm_universal.h#L406)

<a id="rule-5c4363a3aa3c7"></a> 测试要求 `initialize_tensor(tensor_A.host_view(), init_A, seed + 2017, cutlass::MantissaInBits<typename Trmm::ElementA>::bits)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_trmm_universal.h#L257)

<a id="rule-d98292653e17a"></a> 测试要求 `initialize_tensor(tensor_A.host_view(), init_A, seed + 2017, cutlass::MantissaInBits<typename Trmm::ElementA>::bits)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_trmm_universal.h#L257)

<a id="rule-b8fc30f11b93a"></a> 测试要求 `initialize_tensor(tensor_A.host_view(), init_A, seed + 2017, cutlass::MantissaInBits<typename Trmm::ElementA>::bits)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_trmm_universal.h#L257)

<a id="rule-6e7a30a733103"></a> 测试要求 `initialize_tensor(tensor_B.host_view(), init_B, seed + 2019, cutlass::MantissaInBits<typename Trmm::ElementB>::bits)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_trmm_universal.h#L258)

<a id="rule-fe3fcf9011127"></a> 测试要求 `initialize_tensor(tensor_B.host_view(), init_B, seed + 2019, cutlass::MantissaInBits<typename Trmm::ElementB>::bits)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_trmm_universal.h#L258)

<a id="rule-ace169d76a548"></a> 测试要求 `initialize_tensor(tensor_B.host_view(), init_B, seed + 2019, cutlass::MantissaInBits<typename Trmm::ElementB>::bits)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_trmm_universal.h#L258)

<a id="rule-b3089c90a49e2"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_trmm_universal.h#L430)

<a id="rule-1c275b69df198"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_trmm_universal.h#L438)

<a id="rule-f4cfd2739671d"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_trmm_universal.h#L430)

<a id="rule-18f766df2b0c4"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_trmm_universal.h#L438)

<a id="rule-97a13e8dc73b0"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_trmm_universal.h#L430)

<a id="rule-0dc23ae0abd80"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_trmm_universal.h#L438)

<a id="rule-ff91d87deeae2"></a> 测试要求 `initialize_tensor(tensor_A.host_view(), init_A, seed + 2019)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_universal.h#L163)

<a id="rule-ed4efc9fc52f3"></a> 测试要求 `initialize_tensor(tensor_A.host_view(), init_A, seed + 2019)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_universal.h#L163)

<a id="rule-4ebfcf17ce5a5"></a> 测试要求 `initialize_tensor(tensor_A.host_view(), init_A, seed + 2019)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_universal.h#L163)

<a id="rule-f404eaa378522"></a> 测试要求 `initialize_tensor(tensor_B.host_view(), init_B, seed + 2018)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_universal.h#L164)

<a id="rule-0cc070c7cfdaf"></a> 测试要求 `initialize_tensor(tensor_B.host_view(), init_B, seed + 2018)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_universal.h#L164)

<a id="rule-f41dc4ae8b4e5"></a> 测试要求 `initialize_tensor(tensor_B.host_view(), init_B, seed + 2018)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_universal.h#L164)

<a id="rule-526df0d73bc14"></a> 测试要求 `initialize_tensor(tensor_C.host_view(), init_C, seed + 2017)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_universal.h#L165)

<a id="rule-9c28519f98382"></a> 测试要求 `initialize_tensor(tensor_C.host_view(), init_C, seed + 2017)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_universal.h#L165)

<a id="rule-9e9654a5aac9e"></a> 测试要求 `initialize_tensor(tensor_C.host_view(), init_C, seed + 2017)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_universal.h#L165)

<a id="rule-ff4a7b0a73230"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_universal.h#L368)

<a id="rule-e5a870848edc8"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_universal.h#L376)

<a id="rule-4b27f28bef754"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_universal.h#L368)

<a id="rule-4dacdec340418"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_universal.h#L376)

<a id="rule-a6ecb163967ba"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_universal.h#L368)

<a id="rule-5e60fdda39590"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_universal.h#L376)

<a id="rule-0dda0d9f7fc8c"></a> 测试要求 `underlying_testbed.initialize_tensor(tensor_Vector.host_view(), underlying_testbed.init_C, underlying_testbed.seed + 2020)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_with_absmax.h#L138)

<a id="rule-dcdfac376d07c"></a> 测试要求 `underlying_testbed.initialize_tensor(tensor_Vector.host_view(), underlying_testbed.init_C, underlying_testbed.seed + 2020)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_with_absmax.h#L138)

<a id="rule-38861ef4126fd"></a> 测试要求 `initialize_scale_factor(scale_A.host_view(), underlying_testbed.seed + 2021, scale_bits)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_with_absmax.h#L154)

<a id="rule-c11b340683c29"></a> 测试要求 `initialize_scale_factor(scale_A.host_view(), underlying_testbed.seed + 2021, scale_bits)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_with_absmax.h#L154)

<a id="rule-bba07b2b73e5f"></a> 测试要求 `initialize_scale_factor(scale_B.host_view(), underlying_testbed.seed + 2022, scale_bits)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_with_absmax.h#L160)

<a id="rule-d3b4573c21079"></a> 测试要求 `initialize_scale_factor(scale_B.host_view(), underlying_testbed.seed + 2022, scale_bits)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_with_absmax.h#L160)

<a id="rule-80d93897d3262"></a> 测试要求 `initialize_scale_factor(scale_C.host_view(), underlying_testbed.seed + 2023, scale_bits)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_with_absmax.h#L166)

<a id="rule-9c52bac40767e"></a> 测试要求 `initialize_scale_factor(scale_C.host_view(), underlying_testbed.seed + 2023, scale_bits)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_with_absmax.h#L166)

<a id="rule-12edcddbd2ce4"></a> 测试要求 `initialize_scale_factor(scale_Aux.host_view(), underlying_testbed.seed + 2025, scale_bits)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_with_absmax.h#L188)

<a id="rule-61c383d8714df"></a> 测试要求 `initialize_scale_factor(scale_Aux.host_view(), underlying_testbed.seed + 2025, scale_bits)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_with_absmax.h#L188)

<a id="rule-a884656d7ce3e"></a> 测试要求 `initialize_scale_factor(scale_D.host_view(), underlying_testbed.seed + 2024, scale_bits)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_with_absmax.h#L172)

<a id="rule-cf4b74e2e3ffd"></a> 测试要求 `initialize_scale_factor(scale_D.host_view(), underlying_testbed.seed + 2024, scale_bits)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_with_absmax.h#L172)

<a id="rule-951234c944d3c"></a> 测试要求 `cuda_error == cudaSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_with_absmax.h#L505)

<a id="rule-7fedfb686f682"></a> 测试要求 `cuda_error == cudaSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_with_absmax.h#L505)

<a id="rule-a71d88cacc27d"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_with_absmax.h#L488)

<a id="rule-a3bb06e5fdbcf"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_with_absmax.h#L494)

<a id="rule-d415636b09202"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_with_absmax.h#L502)

<a id="rule-c5ff4c53c2e81"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_with_absmax.h#L488)

<a id="rule-aa52c4e81480d"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_with_absmax.h#L494)

<a id="rule-25a935d8b8ea8"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_with_absmax.h#L502)

<a id="rule-617c1fda220a0"></a> 测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/thread/testbed.h#L231)

<a id="rule-69247c5e0cd97"></a> 测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/thread/testbed.h#L231)

<a id="rule-4a020ecff64df"></a> 测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/thread/testbed.h#L119)

<a id="rule-75de50747b349"></a> 测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/thread/testbed.h#L119)

<a id="rule-04b02a5618311"></a> 测试要求 `int(ThreadMap::Delta::kCluster)` 等于 `map.delta.cluster`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L258)

<a id="rule-f450f8506facd"></a> 测试要求 `int(ThreadMap::Delta::kCluster)` 等于 `map.delta.cluster`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L258)

<a id="rule-6aa52bcf3da13"></a> 测试要求 `int(ThreadMap::Delta::kColumn)` 等于 `map.delta.column`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L261)

<a id="rule-be12970aba3fb"></a> 测试要求 `int(ThreadMap::Delta::kColumn)` 等于 `map.delta.column`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L261)

<a id="rule-0e95c5046b804"></a> 测试要求 `int(ThreadMap::Delta::kGroup)` 等于 `map.delta.group`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L259)

<a id="rule-b294ce4eab880"></a> 测试要求 `int(ThreadMap::Delta::kGroup)` 等于 `map.delta.group`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L259)

<a id="rule-409ebcbf96828"></a> 测试要求 `int(ThreadMap::Delta::kRow)` 等于 `map.delta.row`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L260)

<a id="rule-d9b2f1c40d453"></a> 测试要求 `int(ThreadMap::Delta::kRow)` 等于 `map.delta.row`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L260)

<a id="rule-6562fbdb03b06"></a> 测试要求 `int(ThreadMap::Iterations::kCluster)` 等于 `map.iterations.cluster`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L263)

<a id="rule-4848559beee2c"></a> 测试要求 `int(ThreadMap::Iterations::kCluster)` 等于 `map.iterations.cluster`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L263)

<a id="rule-d84b92486f34a"></a> 测试要求 `int(ThreadMap::Iterations::kColumn)` 等于 `map.iterations.column`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L266)

<a id="rule-38ff46a7a9ea9"></a> 测试要求 `int(ThreadMap::Iterations::kColumn)` 等于 `map.iterations.column`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L266)

<a id="rule-e1ea5e651cfee"></a> 测试要求 `int(ThreadMap::Iterations::kGroup)` 等于 `map.iterations.group`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L264)

<a id="rule-7eb1b010f1577"></a> 测试要求 `int(ThreadMap::Iterations::kGroup)` 等于 `map.iterations.group`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L264)

<a id="rule-797b5cc6a537a"></a> 测试要求 `int(ThreadMap::Iterations::kRow)` 等于 `map.iterations.row`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L265)

<a id="rule-85de9d3d04a39"></a> 测试要求 `int(ThreadMap::Iterations::kRow)` 等于 `map.iterations.row`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L265)

<a id="rule-4ecb875619a55"></a> `TransformIterator.__init__`。断言要求 `value_type` 对象不同于 `None`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/compute/iterators/_transform.py#L93)

<a id="rule-7b9621680b5dc"></a> 测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/testbed.h#L903)

<a id="rule-602b456d46fd4"></a> 测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/testbed.h#L903)

<a id="rule-83f2169b59c05"></a> 测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/testbed.h#L1117)

<a id="rule-fff49af5670a2"></a> 测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/testbed.h#L1117)

<a id="rule-d9fa6cb6d135c"></a> `TritonBackend.__post_init__`。断言要求 `self.autotune_mode` 属于 `('fast', 'max')`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/functional.py#L201)

<a id="rule-01a6bad28cf51"></a> `TritonBackend.__post_init__`。分支 `self.persist_dkdv`。断言要求 `self.backward`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/functional.py#L210)

<a id="rule-04321618f8015"></a> `TritonBackend.__post_init__`。分支 `self.persist_dkdv`。断言要求 `self.enable_tma`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/functional.py#L211)

<a id="rule-882e96851df78"></a> `TritonBackend.__post_init__`。分支 `self.split_launch or self.preprocess_d_chunk or self.grad_kv_storage_dtype is not None or (self.grad_q_storage_dtype is not None)`。断言要求 `self.backward`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/functional.py#L213)

<a id="rule-109867348d237"></a> `TrtLlm_GemmLauncher.__repr__`。抛出 `ValueError` 的分支条件为 `(非（self.arch >= 90）) and (self.arch > 100)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/generate_kernels.py#L204)

<a id="rule-d46e204fb5bec"></a> `TrtllmGenDecodeModule._paged_run`。断言要求 `len(query.size())` 等于 `4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/decode.py#L2291)

<a id="rule-d12caf430e35a"></a> `TrtllmGenDecodeModule._paged_run`。分支 `isinstance(bmm1_scale, torch.Tensor)`。断言要求 `bmm1_scale.dtype` 等于 `torch.float32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/decode.py#L2286)

<a id="rule-519158383b8d5"></a> `TrtllmGenDecodeModule._paged_run`。分支 `isinstance(bmm2_scale, torch.Tensor)`。断言要求 `bmm2_scale.dtype` 等于 `torch.float32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/decode.py#L2289)

<a id="rule-719bad922aa4e"></a> `TupleEmitter.emit`。抛出 `ValueError` 的分支条件为 `(非（isinstance(py_tuple, int)）) and (非（isinstance(py_tuple, tuple)）)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/evt/ir/node.py#L65)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ad8ee0625)
