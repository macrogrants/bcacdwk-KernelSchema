# SM75 gemm · 编译时的形状与类型条件

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## copy_sm75 · `::copy_ldsm`

<a id="gate-a828c4e336d5c35b"></a> 当 `条件分支 (sizeof(T) == 4)，前项的 else 分支，条件分支 (sizeof(T) == 8)，前项的 else 分支，条件分支 (sizeof(T) == 16)，前项的 else 分支` 生效时，以下任选一项：（`T 的字节数` 必须等于 `4`）；（`T 的字节数` 必须等于 `8`）；（`T 的字节数` 必须等于 `16`）。 [cute-gemm@37f3a01e 第 209 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/arch/copy_sm75.hpp#L209)

<a id="gate-310cf4fb368c84a2"></a> 当 `条件分支 (sizeof(T) == 4)，前项的 else 分支，条件分支 (sizeof(T) == 8)，前项的 else 分支，条件分支 (sizeof(T) == 16)，前项的 else 分支` 生效时，以下任选一项：（`T 的字节数` 必须等于 `4`）；（`T 的字节数` 必须等于 `8`）；（`T 的字节数` 必须等于 `16`）。 [cutlass@f3fde583 第 242 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm75.hpp#L242)

<a id="gate-10e6bae440a8a455"></a> 当 `条件分支 (sizeof(T) == 4)，前项的 else 分支，条件分支 (sizeof(T) == 8)，前项的 else 分支，条件分支 (sizeof(T) == 16)，前项的 else 分支` 生效时，以下任选一项：（`T 的字节数` 必须等于 `4`）；（`T 的字节数` 必须等于 `8`）；（`T 的字节数` 必须等于 `16`）。 [cutlass@df18f5e4 第 209 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm75.hpp#L209)

## copy_sm75 · `::copy_ldsm_trans`

<a id="gate-5cc380f7c0c71353"></a> 当 `条件分支 (sizeof(T) == 4)，前项的 else 分支，条件分支 (sizeof(T) == 8)，前项的 else 分支，条件分支 (sizeof(T) == 16)，前项的 else 分支` 生效时，以下任选一项：（`T 的字节数` 必须等于 `4`）；（`T 的字节数` 必须等于 `8`）；（`T 的字节数` 必须等于 `16`）。 [cute-gemm@37f3a01e 第 232 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/arch/copy_sm75.hpp#L232)

<a id="gate-f4b421cd4958648a"></a> 当 `条件分支 (sizeof(T) == 4)，前项的 else 分支，条件分支 (sizeof(T) == 8)，前项的 else 分支，条件分支 (sizeof(T) == 16)，前项的 else 分支` 生效时，以下任选一项：（`T 的字节数` 必须等于 `4`）；（`T 的字节数` 必须等于 `8`）；（`T 的字节数` 必须等于 `16`）。 [cutlass@f3fde583 第 265 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm75.hpp#L265)

<a id="gate-4a6a758c764a306e"></a> 当 `条件分支 (sizeof(T) == 4)，前项的 else 分支，条件分支 (sizeof(T) == 8)，前项的 else 分支，条件分支 (sizeof(T) == 16)，前项的 else 分支` 生效时，以下任选一项：（`T 的字节数` 必须等于 `4`）；（`T 的字节数` 必须等于 `8`）；（`T 的字节数` 必须等于 `16`）。 [cutlass@df18f5e4 第 232 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm75.hpp#L232)

## default_mma_core_sm75 · `DefaultMmaCore`

<a id="gate-f45254c74670839f"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cute-gemm@37f3a01e 第 110 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm75.h#L110)

<a id="gate-87bf2865f46a1cb9"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cute-gemm@37f3a01e 第 246 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm75.h#L246)

<a id="gate-cc031d5f7ea0f60c"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cute-gemm@37f3a01e 第 392 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm75.h#L392)

<a id="gate-1dfca6c09be4d07a"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cute-gemm@37f3a01e 第 531 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm75.h#L531)

<a id="gate-096ba5100ddfa10c"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cute-gemm@37f3a01e 第 651 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm75.h#L651)

<a id="gate-21c5c781ef017323"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cute-gemm@37f3a01e 第 779 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm75.h#L779)

<a id="gate-8c67a9464d463c0e"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cute-gemm@37f3a01e 第 918 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm75.h#L918)

<a id="gate-56a0be9bbeac98fb"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cute-gemm@37f3a01e 第 1049 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm75.h#L1049)

<a id="gate-083dd3995c767ceb"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cute-gemm@37f3a01e 第 1186 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm75.h#L1186)

<a id="gate-7641ba21abaea070"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@e8ecfad7 第 110 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm75.h#L110)

<a id="gate-4f7d511a12b22a72"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@e8ecfad7 第 264 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm75.h#L264)

<a id="gate-0534db7e91b6fd43"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@e8ecfad7 第 410 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm75.h#L410)

<a id="gate-3c8de10de3cb580c"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@e8ecfad7 第 559 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm75.h#L559)

<a id="gate-b122725f0f58f6d9"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@e8ecfad7 第 687 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm75.h#L687)

<a id="gate-0c1e187093d53ece"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@e8ecfad7 第 815 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm75.h#L815)

<a id="gate-6bbab066209227c4"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@e8ecfad7 第 954 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm75.h#L954)

<a id="gate-32538a2e8bafcd72"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@e8ecfad7 第 1085 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm75.h#L1085)

<a id="gate-283b818d659471ff"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@e8ecfad7 第 1222 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm75.h#L1222)

<a id="gate-ca147f985a21c33b"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@f3fde583 第 110 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm75.h#L110)

<a id="gate-2becf113e6494f71"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@f3fde583 第 264 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm75.h#L264)

<a id="gate-617c694dbc989e54"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@f3fde583 第 410 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm75.h#L410)

<a id="gate-3441218d5eccb4d5"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@f3fde583 第 559 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm75.h#L559)

<a id="gate-b9785def22b9cfa6"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@f3fde583 第 687 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm75.h#L687)

<a id="gate-f1b57f06a08e5d35"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@f3fde583 第 815 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm75.h#L815)

<a id="gate-5c17450095195fbd"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@f3fde583 第 954 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm75.h#L954)

<a id="gate-4c0efa35d7212333"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@f3fde583 第 1085 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm75.h#L1085)

<a id="gate-d5ae0c711dd93a1a"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@f3fde583 第 1222 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm75.h#L1222)

[返回SM75 gemm 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-813dcaf13)
