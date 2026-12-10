# PORTABLE gemm · 编译时的形状与类型条件（12）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## gemm_testbed_3x_ptr_array · `HostCollectiveEpilogue`

<a id="gate-cdb115dddc0e070f"></a> `InternalStrideC` 必须满足行或列主序条件。 [cutlass@f3fde583 第 1147 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1147)

<a id="gate-5dc20353a8e06e17"></a> `InternalStrideC` 必须满足行或列主序条件。 [cutlass@73c59c05 第 1147 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1147)

<a id="gate-0d458e2cddffd442"></a> `InternalStrideC` 必须满足行或列主序条件。 [cutlass@df18f5e4 第 1077 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1077)

<a id="gate-00ee1889697cbe3b"></a> `InternalStrideD` 必须满足行或列主序条件。 [cutlass@e8ecfad7 第 1149 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1149)

<a id="gate-99c5a207fa47efb4"></a> `InternalStrideD` 必须满足行或列主序条件。 [cutlass@f3fde583 第 1149 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1149)

<a id="gate-cdd255dec64c58c6"></a> `InternalStrideD` 必须满足行或列主序条件。 [cutlass@73c59c05 第 1149 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1149)

<a id="gate-03fd73699870bfce"></a> `InternalStrideD` 必须满足行或列主序条件。 [cutlass@df18f5e4 第 1079 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1079)

<a id="gate-1ec6a5fa9cfd120f"></a> `rank(InternalStrideC{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 1144 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1144)

<a id="gate-64cfff47348afd08"></a> `rank(InternalStrideC{})` 必须等于 `3`。 [cutlass@f3fde583 第 1144 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1144)

<a id="gate-ae7adb0e7c092b24"></a> `rank(InternalStrideC{})` 必须等于 `3`。 [cutlass@73c59c05 第 1144 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1144)

<a id="gate-e10b84f4df96c781"></a> `rank(InternalStrideC{})` 必须等于 `3`。 [cutlass@df18f5e4 第 1074 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1074)

<a id="gate-3cee5f3659feea75"></a> `rank(InternalStrideD{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 1145 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1145)

<a id="gate-bf8f937777cad555"></a> `rank(InternalStrideD{})` 必须等于 `3`。 [cutlass@f3fde583 第 1145 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1145)

<a id="gate-e2f2bfde8e99b92f"></a> `rank(InternalStrideD{})` 必须等于 `3`。 [cutlass@73c59c05 第 1145 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1145)

<a id="gate-3f87ae838df57743"></a> `rank(InternalStrideD{})` 必须等于 `3`。 [cutlass@df18f5e4 第 1075 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1075)

## gemm_testbed_3x_ptr_array · `HostCollectiveEpilogue::initialize`

<a id="gate-49fb87c971a047e1"></a> 以下任选一项：（`IsGroupGemm` 必须为假）；（同时满足：（`IsGroupGemm` 必须为真）；（`IsAuxInEnabled` 必须为假））。 [cutlass@e8ecfad7 第 1385 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1385)

<a id="gate-beec14723eddd515"></a> 以下任选一项：（`IsGroupGemm` 必须为假）；（同时满足：（`IsGroupGemm` 必须为真）；（`IsAuxInEnabled` 必须为假））。 [cutlass@f3fde583 第 1385 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1385)

<a id="gate-f250c3d4f1caad8f"></a> 以下任选一项：（`IsGroupGemm` 必须为假）；（同时满足：（`IsGroupGemm` 必须为真）；（`IsAuxInEnabled` 必须为假））。 [cutlass@73c59c05 第 1385 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1385)

<a id="gate-28c53c2eb061e73c"></a> 以下任选一项：（`IsGroupGemm` 必须为假）；（同时满足：（`IsGroupGemm` 必须为真）；（`IsAuxInEnabled` 必须为假））。 [cutlass@df18f5e4 第 1315 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1315)

<a id="gate-f1c0611a55fb369a"></a> 以下任选一项：（`IsGroupGemm` 必须为假）；（同时满足：（`IsGroupGemm` 必须为真）；（`IsAuxOutEnabled` 必须为假））。 [cutlass@e8ecfad7 第 1398 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1398)

<a id="gate-7c906d6e93f825c2"></a> 以下任选一项：（`IsGroupGemm` 必须为假）；（同时满足：（`IsGroupGemm` 必须为真）；（`IsAuxOutEnabled` 必须为假））。 [cutlass@f3fde583 第 1398 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1398)

<a id="gate-b68d0e364b85c0ae"></a> 以下任选一项：（`IsGroupGemm` 必须为假）；（同时满足：（`IsGroupGemm` 必须为真）；（`IsAuxOutEnabled` 必须为假））。 [cutlass@73c59c05 第 1398 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1398)

<a id="gate-ad064462f592a593"></a> 以下任选一项：（`IsGroupGemm` 必须为假）；（同时满足：（`IsGroupGemm` 必须为真）；（`IsAuxOutEnabled` 必须为假））。 [cutlass@df18f5e4 第 1328 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1328)

## gemm_testbed_3x_ptr_array · `HostCollectiveMainloop`

<a id="gate-27291a26240fa72d"></a> `InternalStrideA` 必须满足行或列主序条件。 [cutlass@e8ecfad7 第 340 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L340)

<a id="gate-516341724de1b57b"></a> `InternalStrideA` 必须满足行或列主序条件。 [cutlass@e8ecfad7 第 592 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L592)

<a id="gate-b563dfc8c8609793"></a> `InternalStrideA` 必须满足行或列主序条件。 [cutlass@f3fde583 第 340 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L340)

<a id="gate-4cb752bbd60b045b"></a> `InternalStrideA` 必须满足行或列主序条件。 [cutlass@f3fde583 第 592 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L592)

<a id="gate-5c22620a6a3edc60"></a> `InternalStrideA` 必须满足行或列主序条件。 [cutlass@73c59c05 第 340 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L340)

<a id="gate-9905d54256ab087a"></a> `InternalStrideA` 必须满足行或列主序条件。 [cutlass@73c59c05 第 592 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L592)

<a id="gate-2202c6c6824b81bd"></a> `InternalStrideA` 必须满足行或列主序条件。 [cutlass@df18f5e4 第 346 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L346)

<a id="gate-2489997eefe645f9"></a> `InternalStrideA` 必须满足行或列主序条件。 [cutlass@df18f5e4 第 599 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L599)

<a id="gate-a5bf2c042fcfc1e3"></a> `InternalStrideB` 必须满足行或列主序条件。 [cutlass@e8ecfad7 第 342 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L342)

<a id="gate-b6eee4349d06b30e"></a> `InternalStrideB` 必须满足行或列主序条件。 [cutlass@e8ecfad7 第 594 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L594)

<a id="gate-b2ab0fe964c6131d"></a> `InternalStrideB` 必须满足行或列主序条件。 [cutlass@f3fde583 第 342 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L342)

<a id="gate-af968cae3bdfacec"></a> `InternalStrideB` 必须满足行或列主序条件。 [cutlass@f3fde583 第 594 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L594)

<a id="gate-47d5c74683c267de"></a> `InternalStrideB` 必须满足行或列主序条件。 [cutlass@73c59c05 第 342 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L342)

<a id="gate-5ea881dbd73ebc53"></a> `InternalStrideB` 必须满足行或列主序条件。 [cutlass@73c59c05 第 594 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L594)

<a id="gate-ae6aa40dbd7a98b3"></a> `InternalStrideB` 必须满足行或列主序条件。 [cutlass@df18f5e4 第 348 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L348)

<a id="gate-770768b75987c2ad"></a> `InternalStrideB` 必须满足行或列主序条件。 [cutlass@df18f5e4 第 601 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L601)

## gemm_testbed_3x_ptr_array_planar_complex · `Testbed3xPlanarComplex`

<a id="gate-4dde628a8dd5fc9c"></a> `StrideA` 必须满足行或列主序条件。 [cutlass@e8ecfad7 第 112 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_ptr_array_planar_complex.hpp#L112)

<a id="gate-bd669ad9380592c0"></a> `StrideB` 必须满足行或列主序条件。 [cutlass@e8ecfad7 第 114 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_ptr_array_planar_complex.hpp#L114)

<a id="gate-f1168e53c71c6da8"></a> `StrideC` 必须满足行或列主序条件。 [cutlass@e8ecfad7 第 116 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_ptr_array_planar_complex.hpp#L116)

<a id="gate-ede71dbad49493be"></a> `StrideD` 必须满足行或列主序条件。 [cutlass@e8ecfad7 第 118 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_ptr_array_planar_complex.hpp#L118)

<a id="gate-d2418396a7c1fc92"></a> `rank(StrideC{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 97 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_ptr_array_planar_complex.hpp#L97)

<a id="gate-afcba8f519e81d35"></a> `rank(StrideD{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 98 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_ptr_array_planar_complex.hpp#L98)

## gemv_batched_strided · `GemvBatchedStridedEpilogueScaling::operator()`

<a id="gate-d06923bd1ef40f88"></a> `FragmentCD::kElements` 必须等于 `FragmentAccumulator::kElements`。 [cute-gemm@37f3a01e 第 72 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/gemv_batched_strided.h#L72)

<a id="gate-92002e47b32af76d"></a> `FragmentCD::kElements` 必须等于 `FragmentAccumulator::kElements`。 [cutlass@e8ecfad7 第 72 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/gemv_batched_strided.h#L72)

<a id="gate-cf643dd95c57ddfa"></a> `FragmentCD::kElements` 必须等于 `FragmentAccumulator::kElements`。 [cutlass@f3fde583 第 72 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/gemv_batched_strided.h#L72)

<a id="gate-710e97e3e307bf28"></a> `FragmentCD::kElements` 必须等于 `FragmentAccumulator::kElements`。 [cutlass@df18f5e4 第 72 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/gemv_batched_strided.h#L72)

## gemv_blockscaled · `GemvBlockScaled`

<a id="gate-5692595b25ab98bc"></a> `cutlass::sizeof_bits<ElementSFA>::value` 必须等于 `8`。 [cutlass@e8ecfad7 第 122 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/gemv_blockscaled.h#L122)

<a id="gate-ef645c24ed596f80"></a> `cutlass::sizeof_bits<ElementSFA>::value` 必须等于 `8`。 [cutlass@f3fde583 第 122 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/gemv_blockscaled.h#L122)

<a id="gate-98f2f1ca0c6681b0"></a> `cutlass::sizeof_bits<ElementSFB>::value` 必须等于 `8`。 [cutlass@e8ecfad7 第 127 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/gemv_blockscaled.h#L127)

<a id="gate-92bc7a70da4aceab"></a> `cutlass::sizeof_bits<ElementSFB>::value` 必须等于 `8`。 [cutlass@f3fde583 第 127 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/gemv_blockscaled.h#L127)

<a id="gate-9828def96ea719d0"></a> `kDequantizeA` 必须等于 `true`。 [cutlass@e8ecfad7 第 155 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/gemv_blockscaled.h#L155)

<a id="gate-14c4281140f8c69d"></a> `kDequantizeA` 必须等于 `true`。 [cutlass@f3fde583 第 155 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/gemv_blockscaled.h#L155)

<a id="gate-82055ef5eb3033cc"></a> `kDequantizeB` 必须等于 `true`。 [cutlass@e8ecfad7 第 156 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/gemv_blockscaled.h#L156)

<a id="gate-16aeaef7bb1313f8"></a> `kDequantizeB` 必须等于 `true`。 [cutlass@f3fde583 第 156 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/gemv_blockscaled.h#L156)

<a id="gate-c65ee4c8cd519045"></a> `kElementsPerAccess` 必须等于 `32`。 [cutlass@e8ecfad7 第 146 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/gemv_blockscaled.h#L146)

<a id="gate-3d4123362e858bb6"></a> `kElementsPerAccess` 必须等于 `32`。 [cutlass@f3fde583 第 146 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/gemv_blockscaled.h#L146)

<a id="gate-a63b4003f489bdfa"></a> `kSFPerAccess` 必须等于 `2`。 [cutlass@e8ecfad7 第 147 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/gemv_blockscaled.h#L147)

<a id="gate-8c688c1fb2ee0232"></a> `kSFPerAccess` 必须等于 `2`。 [cutlass@f3fde583 第 147 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/gemv_blockscaled.h#L147)

<a id="gate-0b2f61c66a1c6547"></a> `kSFVecSize` 必须等于 `16`。 [cutlass@e8ecfad7 第 144 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/gemv_blockscaled.h#L144)

<a id="gate-0d058ab5b95dc703"></a> `kSFVecSize` 必须等于 `16`。 [cutlass@f3fde583 第 144 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/gemv_blockscaled.h#L144)

<a id="gate-5033b7f33c2b1731"></a> `kThreadCount` 必须等于 `EpilogueOutputOp::kThreadCount`。 [cutlass@e8ecfad7 第 189 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/gemv_blockscaled.h#L189)

<a id="gate-30aa6e7f5aacb2fb"></a> `kThreadCount` 必须等于 `EpilogueOutputOp::kThreadCount`。 [cutlass@f3fde583 第 189 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/gemv_blockscaled.h#L189)

<a id="gate-9e7c6ba159e2dff5"></a> `kThreadsPerCol` 必须等于 `EpilogueOutputOp::kThreadsPerCol`。 [cutlass@e8ecfad7 第 191 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/gemv_blockscaled.h#L191)

<a id="gate-b104c5f0b259f12d"></a> `kThreadsPerCol` 必须等于 `EpilogueOutputOp::kThreadsPerCol`。 [cutlass@f3fde583 第 191 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/gemv_blockscaled.h#L191)

<a id="gate-0d7ad671bfc1851f"></a> `kThreadsPerRow` 必须等于 `EpilogueOutputOp::kThreadsPerRow`。 [cutlass@e8ecfad7 第 190 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/gemv_blockscaled.h#L190)

<a id="gate-5285ebe459db8867"></a> `kThreadsPerRow` 必须等于 `EpilogueOutputOp::kThreadsPerRow`。 [cutlass@f3fde583 第 190 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/gemv_blockscaled.h#L190)

<a id="gate-3d39e4cfe4ecd147"></a> `sizeof_bits<FragmentA>::value` 必须等于 `128`。 [cutlass@e8ecfad7 第 166 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/gemv_blockscaled.h#L166)

<a id="gate-a4676ea36cf7bd17"></a> `sizeof_bits<FragmentA>::value` 必须等于 `128`。 [cutlass@f3fde583 第 166 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/gemv_blockscaled.h#L166)

<a id="gate-da98ed48dc0839cf"></a> `sizeof_bits<FragmentB>::value` 必须等于 `128`。 [cutlass@e8ecfad7 第 167 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/gemv_blockscaled.h#L167)

<a id="gate-736684ee043af532"></a> `sizeof_bits<FragmentB>::value` 必须等于 `128`。 [cutlass@f3fde583 第 167 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/gemv_blockscaled.h#L167)

## gett · `::Gemm3x`

<a id="gate-38dbca7264b3d743"></a> `rank(typename EpilogueParams::LayoutC{})` 必须等于 `rank(typename EpilogueParams::LayoutD{})`。 [cutlass@f3fde583 第 844 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/gett.hpp#L844)

<a id="gate-a8d68c9aa73f8e5d"></a> `rank(typename EpilogueParams::LayoutC{})` 必须等于 `rank(typename EpilogueParams::LayoutD{})`。 [cutlass@df18f5e4 第 842 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/util/include/cutlass/util/reference/host/gett.hpp#L842)

<a id="gate-978d739f8c31cdf8"></a> `rank(typename MainloopParams::LayoutA{})` 必须等于 `rank(typename EpilogueParams::LayoutC{})`。 [cutlass@f3fde583 第 845 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/gett.hpp#L845)

<a id="gate-a011072f946a36f0"></a> `rank(typename MainloopParams::LayoutA{})` 必须等于 `rank(typename EpilogueParams::LayoutC{})`。 [cutlass@df18f5e4 第 843 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/util/include/cutlass/util/reference/host/gett.hpp#L843)

<a id="gate-451039934205d1d7"></a> `rank(typename MainloopParams::LayoutA{})` 必须等于 `rank(typename MainloopParams::LayoutB{})`。 [cutlass@f3fde583 第 843 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/gett.hpp#L843)

<a id="gate-96bcf586e29b1869"></a> `rank(typename MainloopParams::LayoutA{})` 必须等于 `rank(typename MainloopParams::LayoutB{})`。 [cutlass@df18f5e4 第 841 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/util/include/cutlass/util/reference/host/gett.hpp#L841)

## gett · `::gett`

<a id="gate-5dc135e9a7144ce4"></a> `rank(ProblemShapeMNKL{})` 必须等于 `4`。 [cutlass@f3fde583 第 129 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/device/gett.hpp#L129)

## gett · `::gett_epilogue`

<a id="gate-f7a40de653505666"></a> `rank(typename EpilogueParams::LayoutC{})` 必须等于 `3`。 [cutlass@f3fde583 第 617 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/gett.hpp#L617)

<a id="gate-386bd9c224fc95d7"></a> `rank(typename EpilogueParams::LayoutC{})` 必须等于 `3`。 [cutlass@df18f5e4 第 617 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/util/include/cutlass/util/reference/host/gett.hpp#L617)

<a id="gate-cc0d56fd85d01886"></a> `rank(typename EpilogueParams::LayoutD{})` 必须等于 `3`。 [cutlass@f3fde583 第 618 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/gett.hpp#L618)

<a id="gate-137eabfbdacf820b"></a> `rank(typename EpilogueParams::LayoutD{})` 必须等于 `3`。 [cutlass@df18f5e4 第 618 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/util/include/cutlass/util/reference/host/gett.hpp#L618)

## gett · `::gett_kernel`

<a id="gate-41e51a0aba5332ba"></a> `ATensor::rank` 必须等于 `3`。 [cutlass@f3fde583 第 60 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/device/gett.hpp#L60)

<a id="gate-2a6074775186c454"></a> `BTensor::rank` 必须等于 `3`。 [cutlass@f3fde583 第 61 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/device/gett.hpp#L61)

<a id="gate-f49b7e27aed44910"></a> `CTensor::rank` 必须等于 `3`。 [cutlass@f3fde583 第 62 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/device/gett.hpp#L62)

<a id="gate-da9ea33e16464346"></a> `DTensor::rank` 必须等于 `3`。 [cutlass@f3fde583 第 59 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/device/gett.hpp#L59)

## gett · `::gett_mainloop`

<a id="gate-2b1dc2c53502c443"></a> `rank(typename MainloopParams::LayoutA{})` 必须等于 `3`。 [cutlass@f3fde583 第 525 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/gett.hpp#L525)

<a id="gate-a80b10322bdbc1ec"></a> `rank(typename MainloopParams::LayoutA{})` 必须等于 `3`。 [cutlass@df18f5e4 第 525 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/util/include/cutlass/util/reference/host/gett.hpp#L525)

<a id="gate-a2d7637d91d85024"></a> `rank(typename MainloopParams::LayoutB{})` 必须等于 `3`。 [cutlass@f3fde583 第 526 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/gett.hpp#L526)

<a id="gate-c3a6bbc3d0b1fa6e"></a> `rank(typename MainloopParams::LayoutB{})` 必须等于 `3`。 [cutlass@df18f5e4 第 526 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/util/include/cutlass/util/reference/host/gett.hpp#L526)

## group_array_problem_shape · `MoEProblemShape`

<a id="gate-22aa4a96d81b4eee"></a> `rank(UnderlyingProblemShape{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 88 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/group_array_problem_shape.hpp#L88)

<a id="gate-38aa37d6396d8d3a"></a> `rank(UnderlyingProblemShape{})` 必须等于 `3`。 [cutlass@71275920 第 88 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/group_array_problem_shape.hpp#L88)

## grouped_gemm_operation_3x · `GroupedGemmOperation3xBase`

<a id="gate-89d6af72790eb9aa"></a> A、B 必须同时由运行时选择数据类型，或同时由静态元素类型决定；只动态指定一侧会触发这条断言。 [cutlass@e8ecfad7 第 69 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/grouped_gemm_operation_3x.hpp#L69)

<a id="gate-ddff36e4c4657df9"></a> A、B 必须同时由运行时选择数据类型，或同时由静态元素类型决定；只动态指定一侧会触发这条断言。 [cutlass@f3fde583 第 69 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/grouped_gemm_operation_3x.hpp#L69)

<a id="gate-5e48c62a7c8014c8"></a> A、B 必须同时由运行时选择数据类型，或同时由静态元素类型决定；只动态指定一侧会触发这条断言。 [cutlass@147f5673 第 69 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/tools/library/src/grouped_gemm_operation_3x.hpp#L69)

<a id="gate-d41beb99d1421de0"></a> A、B 必须同时由运行时选择数据类型，或同时由静态元素类型决定；只动态指定一侧会触发这条断言。 [cutlass@71275920 第 69 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/grouped_gemm_operation_3x.hpp#L69)

## grouped_gemm_operation_3x · `GroupedGemmOperation3xBase::update_arguments_base`

<a id="gate-53a1580227ed26a8"></a> 当 `条件分支 (IsRuntimeDataType)` 生效时，`RuntimeDataTypeA`、`RuntimeDataTypeB` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 172 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/grouped_gemm_operation_3x.hpp#L172)

<a id="gate-019aa6f97b3a3be6"></a> 当 `条件分支 (IsRuntimeDataType)` 生效时，`RuntimeDataTypeA`、`RuntimeDataTypeB` 必须满足“类型相同”。 [cutlass@f3fde583 第 172 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/grouped_gemm_operation_3x.hpp#L172)

<a id="gate-1930e0383a57716f"></a> 当 `条件分支 (IsRuntimeDataType)` 生效时，`RuntimeDataTypeA`、`RuntimeDataTypeB` 必须满足“类型相同”。 [cutlass@147f5673 第 172 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/tools/library/src/grouped_gemm_operation_3x.hpp#L172)

<a id="gate-960027183148e769"></a> 当 `条件分支 (IsRuntimeDataType)` 生效时，`RuntimeDataTypeA`、`RuntimeDataTypeB` 必须满足“类型相同”。 [cutlass@71275920 第 172 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/grouped_gemm_operation_3x.hpp#L172)

## grouped_gemm_operation_3x · `MoeGroupedGemmOperation3xBase`

<a id="gate-b3dee4fb2b279a9f"></a> A、B 必须同时由运行时选择数据类型，或同时由静态元素类型决定；只动态指定一侧会触发这条断言。 [cutlass@e8ecfad7 第 898 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/grouped_gemm_operation_3x.hpp#L898)

<a id="gate-805557cd9772d043"></a> A、B 必须同时由运行时选择数据类型，或同时由静态元素类型决定；只动态指定一侧会触发这条断言。 [cutlass@147f5673 第 898 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/tools/library/src/grouped_gemm_operation_3x.hpp#L898)

<a id="gate-42f6e22532a83650"></a> A、B 必须同时由运行时选择数据类型，或同时由静态元素类型决定；只动态指定一侧会触发这条断言。 [cutlass@71275920 第 898 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/grouped_gemm_operation_3x.hpp#L898)

## grouped_gemm_operation_3x · `MoeGroupedGemmOperation3xBase::update_arguments_base`

<a id="gate-eb6fee6b86c70a7d"></a> 当 `条件分支 (IsRuntimeDataType)` 生效时，`RuntimeDataTypeA`、`RuntimeDataTypeB` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 951 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/grouped_gemm_operation_3x.hpp#L951)

<a id="gate-49d3e84bd9a8e873"></a> 当 `条件分支 (IsRuntimeDataType)` 生效时，`RuntimeDataTypeA`、`RuntimeDataTypeB` 必须满足“类型相同”。 [cutlass@147f5673 第 951 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/tools/library/src/grouped_gemm_operation_3x.hpp#L951)

<a id="gate-fc26d164e7d7f0a1"></a> 当 `条件分支 (IsRuntimeDataType)` 生效时，`RuntimeDataTypeA`、`RuntimeDataTypeB` 必须满足“类型相同”。 [cutlass@71275920 第 951 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/grouped_gemm_operation_3x.hpp#L951)

## grouped_gemm_operation_profiler · `::GroupedGemmOperationProfiler::initialize_workspace`

<a id="gate-6ad4320fb9886a37"></a> 当 `条件分支 (allocate_device_tensors)` 生效时，`void* 的字节数` 必须等于 `8`。 [cutlass@e8ecfad7 第 750 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/profiler/src/grouped_gemm_operation_profiler.cu#L750)

<a id="gate-f563b2e4742237b7"></a> 当 `条件分支 (allocate_device_tensors)` 生效时，`void* 的字节数` 必须等于 `8`。 [cutlass@f3fde583 第 729 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/profiler/src/grouped_gemm_operation_profiler.cu#L729)

[返回PORTABLE gemm 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
