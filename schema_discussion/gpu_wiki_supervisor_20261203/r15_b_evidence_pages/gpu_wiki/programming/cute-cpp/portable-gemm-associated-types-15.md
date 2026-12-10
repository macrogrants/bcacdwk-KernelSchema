# PORTABLE gemm · 构建器与关联类型（15）

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-bccdd092245d4d"></a> **`Matrix<Element_, 1, 2>`**。

<a id="type-bccdd092245d4d-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/matrix.h#L76)

<a id="type-db6b27fb69934f"></a> **`Matrix<Element_, 1, 2>`**。

<a id="type-db6b27fb69934f-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/matrix.h#L76)

<a id="type-57ca896b0dfc35"></a> **`Matrix<Element_, 1, 3>`**。

<a id="type-57ca896b0dfc35-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/matrix.h#L633)

<a id="type-2109f3cabfa3b6"></a> **`Matrix<Element_, 1, 3>`**。

<a id="type-2109f3cabfa3b6-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/matrix.h#L633)

<a id="type-81f86978e406ee"></a> **`Matrix<Element_, 1, 3>`**。

<a id="type-81f86978e406ee-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/matrix.h#L633)

<a id="type-e4c237097b2955"></a> **`Matrix<Element_, 1, 4>`**。

<a id="type-e4c237097b2955-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/matrix.h#L1260)

<a id="type-ccbe303d078c88"></a> **`Matrix<Element_, 1, 4>`**。

<a id="type-ccbe303d078c88-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/matrix.h#L1260)

<a id="type-2d42d84dcdebd7"></a> **`Matrix<Element_, 1, 4>`**。

<a id="type-2d42d84dcdebd7-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/matrix.h#L1260)

<a id="type-1ebef07db879e1"></a> **`Matrix<Element_, 2, 1>`**。

<a id="type-1ebef07db879e1-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/matrix.h#L1939)

<a id="type-a91d49930c1e51"></a> **`Matrix<Element_, 2, 1>`**。

<a id="type-a91d49930c1e51-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/matrix.h#L1939)

<a id="type-d5e0bd8900513a"></a> **`Matrix<Element_, 2, 1>`**。

<a id="type-d5e0bd8900513a-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/matrix.h#L1939)

<a id="type-a34647d6d05669"></a> **`Matrix<Element_, 2, 2>`**。

<a id="type-a34647d6d05669-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/matrix.h#L2507)

<a id="type-d5dc35defd2354"></a> **`Matrix<Element_, 2, 2>`**。

<a id="type-d5dc35defd2354-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/matrix.h#L2507)

<a id="type-da9edee88f0530"></a> **`Matrix<Element_, 2, 2>`**。

<a id="type-da9edee88f0530-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/matrix.h#L2507)

<a id="type-705d8a15abbdc6"></a> **`Matrix<Element_, 2, 3>`**。

<a id="type-705d8a15abbdc6-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/matrix.h#L3294)

<a id="type-e32820de77e5ac"></a> **`Matrix<Element_, 2, 3>`**。

<a id="type-e32820de77e5ac-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/matrix.h#L3294)

<a id="type-85a3fa7725ac8d"></a> **`Matrix<Element_, 2, 3>`**。

<a id="type-85a3fa7725ac8d-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/matrix.h#L3294)

<a id="type-a4b590308ba411"></a> **`Matrix<Element_, 2, 4>`**。

<a id="type-a4b590308ba411-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/matrix.h#L4164)

<a id="type-ea869ba4e00265"></a> **`Matrix<Element_, 2, 4>`**。

<a id="type-ea869ba4e00265-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/matrix.h#L4164)

<a id="type-61689aba1687dc"></a> **`Matrix<Element_, 2, 4>`**。

<a id="type-61689aba1687dc-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/matrix.h#L4164)

<a id="type-9eb35a4b1c57b8"></a> **`Matrix<Element_, 3, 1>`**。

<a id="type-9eb35a4b1c57b8-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/matrix.h#L5170)

<a id="type-ac7a34471e1085"></a> **`Matrix<Element_, 3, 1>`**。

<a id="type-ac7a34471e1085-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/matrix.h#L5170)

<a id="type-f7754aa0c3fbe4"></a> **`Matrix<Element_, 3, 1>`**。

<a id="type-f7754aa0c3fbe4-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/matrix.h#L5170)

<a id="type-6e380a1d7f503e"></a> **`Matrix<Element_, 3, 2>`**。

<a id="type-6e380a1d7f503e-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/matrix.h#L5818)

<a id="type-8f4cf1ff3bb42d"></a> **`Matrix<Element_, 3, 2>`**。

<a id="type-8f4cf1ff3bb42d-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/matrix.h#L5818)

<a id="type-9d5e06c416795a"></a> **`Matrix<Element_, 3, 2>`**。

<a id="type-9d5e06c416795a-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/matrix.h#L5818)

<a id="type-64419f5994f14f"></a> **`Matrix<Element_, 3, 3>`**。

<a id="type-64419f5994f14f-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/matrix.h#L6703)

<a id="type-679a156312620f"></a> **`Matrix<Element_, 3, 3>`**。

<a id="type-679a156312620f-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/matrix.h#L6703)

<a id="type-cdb9bd119018a2"></a> **`Matrix<Element_, 3, 3>`**。

<a id="type-cdb9bd119018a2-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/matrix.h#L6703)

<a id="type-eb0589573dbbc4"></a> **`Matrix<Element_, 3, 4>`**。

<a id="type-eb0589573dbbc4-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/matrix.h#L7934)

<a id="type-4c8a9325788175"></a> **`Matrix<Element_, 3, 4>`**。

<a id="type-4c8a9325788175-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/matrix.h#L7934)

<a id="type-e459da10a30bfb"></a> **`Matrix<Element_, 3, 4>`**。

<a id="type-e459da10a30bfb-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/matrix.h#L7934)

<a id="type-1d4dcabfb13b0d"></a> **`Matrix<Element_, 4, 1>`**。

<a id="type-1d4dcabfb13b0d-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/matrix.h#L9246)

<a id="type-8e8be801a5c866"></a> **`Matrix<Element_, 4, 1>`**。

<a id="type-8e8be801a5c866-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/matrix.h#L9246)

<a id="type-2d95aa73abd79b"></a> **`Matrix<Element_, 4, 1>`**。

<a id="type-2d95aa73abd79b-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/matrix.h#L9246)

<a id="type-c1a08c8560ced5"></a> **`Matrix<Element_, 4, 2>`**。

<a id="type-c1a08c8560ced5-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/matrix.h#L9958)

<a id="type-7df98e834a0cde"></a> **`Matrix<Element_, 4, 2>`**。

<a id="type-7df98e834a0cde-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/matrix.h#L9958)

<a id="type-cc6b26fa5b2b52"></a> **`Matrix<Element_, 4, 2>`**。

<a id="type-cc6b26fa5b2b52-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/matrix.h#L9958)

<a id="type-c25031f6d8a365"></a> **`Matrix<Element_, 4, 3>`**。

<a id="type-c25031f6d8a365-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/matrix.h#L10998)

<a id="type-9c1c4b48558760"></a> **`Matrix<Element_, 4, 3>`**。

<a id="type-9c1c4b48558760-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/matrix.h#L10998)

<a id="type-e0ba5369be4013"></a> **`Matrix<Element_, 4, 3>`**。

<a id="type-e0ba5369be4013-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/matrix.h#L10998)

<a id="type-e4d688e29a1131"></a> **`Matrix<Element_, 4, 4>`**。

<a id="type-e4d688e29a1131-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/matrix.h#L12331)

<a id="type-09eb96aae8277e"></a> **`Matrix<Element_, 4, 4>`**。

<a id="type-09eb96aae8277e-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/matrix.h#L12331)

<a id="type-4f6924f54cca7a"></a> **`Matrix<Element_, 4, 4>`**。

<a id="type-4f6924f54cca7a-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/matrix.h#L12331)

<a id="type-5432b68293b479"></a> **`MixedGemmArchTraits`**。

<a id="type-5432b68293b479-0f6185"></a> 坐标到存储偏移的映射 `LayoutDetails` 在此特化采用 `LayoutDetailsB<TypeA, TypeB, arch::Sm75>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/default_fpA_intB_traits.h#L64)

<a id="type-5432b68293b479-3fe7fd"></a> 坐标到存储偏移的映射 `LayoutDetails` 在此特化采用 `LayoutDetailsB<TypeA, TypeB, arch::Sm80>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/default_fpA_intB_traits.h#L89)

<a id="type-5432b68293b479-14dd14"></a> 坐标到存储偏移的映射 `LayoutDetails` 在此特化采用 `LayoutDetailsB<TypeA, TypeB, arch::Sm89>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/default_fpA_intB_traits.h#L114)

<a id="type-bb4f846f19973d"></a> **`MmaBase`**。

<a id="type-bb4f846f19973d-148945"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `GemmShape<Shape::kM / WarpGemm::kM, Shape::kN / WarpGemm::kN, Shape::kK / WarpGemm::kK>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/mma_base.h#L111)

<a id="type-bb4f846f19973d-326b3e"></a> 张量引用将元素 `Operator::ElementA` 与实际布局 `Operator::LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/mma_base.h#L123)

<a id="type-bb4f846f19973d-f2deab"></a> 张量引用将元素 `Operator::ElementB` 与实际布局 `Operator::LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/mma_base.h#L126)

<a id="type-94e94dc0b5a9d5"></a> **`MmaBase`**。

<a id="type-94e94dc0b5a9d5-148945"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `GemmShape<Shape::kM / WarpGemm::kM, Shape::kN / WarpGemm::kN, Shape::kK / WarpGemm::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_base.h#L111)

<a id="type-94e94dc0b5a9d5-326b3e"></a> 张量引用将元素 `Operator::ElementA` 与实际布局 `Operator::LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_base.h#L123)

<a id="type-94e94dc0b5a9d5-f2deab"></a> 张量引用将元素 `Operator::ElementB` 与实际布局 `Operator::LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_base.h#L126)

<a id="type-bd7278255bc210"></a> **`MmaBase`**。

<a id="type-bd7278255bc210-148945"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `GemmShape<Shape::kM / WarpGemm::kM, Shape::kN / WarpGemm::kN, Shape::kK / WarpGemm::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_base.h#L111)

<a id="type-bd7278255bc210-326b3e"></a> 张量引用将元素 `Operator::ElementA` 与实际布局 `Operator::LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_base.h#L123)

<a id="type-bd7278255bc210-f2deab"></a> 张量引用将元素 `Operator::ElementB` 与实际布局 `Operator::LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_base.h#L126)

<a id="type-0eefb06810869f"></a> **`MmaBaseFromSharedMemory`**。

<a id="type-0eefb06810869f-fb5998"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `GemmShape< Shape::kM / WarpGemm::kM, Shape::kN / WarpGemm::kN, Shape::kK / WarpGemm::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L164)

<a id="type-0eefb06810869f-2975dd"></a> warp 分解 `WarpCount1` 在此特化采用 `WarpCount`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L168)

<a id="type-0eefb06810869f-270393"></a> 张量引用将元素 `Operator::ElementA` 与实际布局 `SmemLayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L183)

<a id="type-0eefb06810869f-f2deab"></a> 张量引用将元素 `Operator::ElementB` 与实际布局 `Operator::LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L186)

<a id="type-847a8f7fc7fcf6"></a> **`MmaBaseFromSharedMemory`**。

<a id="type-847a8f7fc7fcf6-fb5998"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `GemmShape< Shape::kM / WarpGemm::kM, Shape::kN / WarpGemm::kN, Shape::kK / WarpGemm::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L164)

<a id="type-847a8f7fc7fcf6-2975dd"></a> warp 分解 `WarpCount1` 在此特化采用 `WarpCount`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L168)

<a id="type-847a8f7fc7fcf6-270393"></a> 张量引用将元素 `Operator::ElementA` 与实际布局 `SmemLayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L183)

<a id="type-847a8f7fc7fcf6-f2deab"></a> 张量引用将元素 `Operator::ElementB` 与实际布局 `Operator::LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L186)

<a id="type-3c6249c8eb4e9b"></a> **`MmaBaseFromSharedMemory`**。

<a id="type-3c6249c8eb4e9b-fb5998"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `GemmShape< Shape::kM / WarpGemm::kM, Shape::kN / WarpGemm::kN, Shape::kK / WarpGemm::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L164)

<a id="type-3c6249c8eb4e9b-2975dd"></a> warp 分解 `WarpCount1` 在此特化采用 `WarpCount`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L168)

<a id="type-3c6249c8eb4e9b-270393"></a> 张量引用将元素 `Operator::ElementA` 与实际布局 `SmemLayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L183)

<a id="type-3c6249c8eb4e9b-f2deab"></a> 张量引用将元素 `Operator::ElementB` 与实际布局 `Operator::LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L186)

<a id="type-e099f794172640"></a> **`MmaBlas3Multistage::copy_tiles_and_advance`**。

<a id="type-e099f794172640-798172"></a> 每线程片段类型 `WarpLoadedFragmentA` 随 `Operator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/mma_blas3_multistage.h#L164)

<a id="type-e099f794172640-a04847"></a> 每线程片段类型 `WarpLoadedFragmentB` 随 `Operator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/mma_blas3_multistage.h#L165)

<a id="type-e099f794172640-3a0af0"></a> 每线程片段类型 `WarpTransformedFragmentA` 随 `Operator` 的关联类型 `TransformedFragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/mma_blas3_multistage.h#L166)

<a id="type-e099f794172640-e84ea5"></a> 每线程片段类型 `WarpTransformedFragmentB` 随 `Operator` 的关联类型 `TransformedFragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/mma_blas3_multistage.h#L167)

<a id="type-6a479ea6d8eeba"></a> **`MmaBlas3Multistage::copy_tiles_and_advance`**。

<a id="type-6a479ea6d8eeba-798172"></a> 每线程片段类型 `WarpLoadedFragmentA` 随 `Operator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_blas3_multistage.h#L164)

<a id="type-6a479ea6d8eeba-a04847"></a> 每线程片段类型 `WarpLoadedFragmentB` 随 `Operator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_blas3_multistage.h#L165)

<a id="type-6a479ea6d8eeba-3a0af0"></a> 每线程片段类型 `WarpTransformedFragmentA` 随 `Operator` 的关联类型 `TransformedFragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_blas3_multistage.h#L166)

<a id="type-6a479ea6d8eeba-e84ea5"></a> 每线程片段类型 `WarpTransformedFragmentB` 随 `Operator` 的关联类型 `TransformedFragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_blas3_multistage.h#L167)

<a id="type-a35e8e12cafe29"></a> **`MmaBlas3Multistage::copy_tiles_and_advance`**。

<a id="type-a35e8e12cafe29-798172"></a> 每线程片段类型 `WarpLoadedFragmentA` 随 `Operator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_blas3_multistage.h#L164)

<a id="type-a35e8e12cafe29-a04847"></a> 每线程片段类型 `WarpLoadedFragmentB` 随 `Operator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_blas3_multistage.h#L165)

<a id="type-a35e8e12cafe29-3a0af0"></a> 每线程片段类型 `WarpTransformedFragmentA` 随 `Operator` 的关联类型 `TransformedFragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_blas3_multistage.h#L166)

<a id="type-a35e8e12cafe29-e84ea5"></a> 每线程片段类型 `WarpTransformedFragmentB` 随 `Operator` 的关联类型 `TransformedFragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_blas3_multistage.h#L167)

<a id="type-be620d1ddc7ab2"></a> **`MmaComplexTensorOp`**。

<a id="type-be620d1ddc7ab2-13677c"></a> 矩阵乘加路径 `ArchMmaOperator` 随 `Policy` 的关联类型 `Operator` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L324)

<a id="type-be620d1ddc7ab2-010af1"></a> 矩阵乘加路径 `MmaIterations` 在此特化采用 `MatrixShape< Shape::kM / ArchMmaOperator::Shape::kM, Shape::kN / ArchMmaOperator::Shape::kN >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L391)

<a id="type-be620d1ddc7ab2-a6a547"></a> 元素或操作数表示 `RealElementA` 在此特化采用 `float`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L584)

<a id="type-be620d1ddc7ab2-f009a9"></a> 元素或操作数表示 `RealElementB` 在此特化采用 `float`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L593)

<a id="type-be620d1ddc7ab2-ec7e40"></a> 元素或操作数表示 `RealElementC` 在此特化采用 `float`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L602)

<a id="type-be620d1ddc7ab2-73ecf4"></a> 元素或操作数表示 `RealElementA` 在此特化采用 `double`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L894)

<a id="type-be620d1ddc7ab2-faa9fe"></a> 元素或操作数表示 `RealElementB` 在此特化采用 `double`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L903)

<a id="type-be620d1ddc7ab2-ac849f"></a> 元素或操作数表示 `RealElementC` 在此特化采用 `double`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L912)

<a id="type-8768b213559b0e"></a> **`MmaComplexTensorOp`**。

<a id="type-8768b213559b0e-13677c"></a> 矩阵乘加路径 `ArchMmaOperator` 随 `Policy` 的关联类型 `Operator` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L324)

<a id="type-8768b213559b0e-010af1"></a> 矩阵乘加路径 `MmaIterations` 在此特化采用 `MatrixShape< Shape::kM / ArchMmaOperator::Shape::kM, Shape::kN / ArchMmaOperator::Shape::kN >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L391)

<a id="type-8768b213559b0e-a6a547"></a> 元素或操作数表示 `RealElementA` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L584)

<a id="type-8768b213559b0e-f009a9"></a> 元素或操作数表示 `RealElementB` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L593)

<a id="type-8768b213559b0e-ec7e40"></a> 元素或操作数表示 `RealElementC` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L602)

<a id="type-8768b213559b0e-73ecf4"></a> 元素或操作数表示 `RealElementA` 在此特化采用 `double`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L894)

<a id="type-8768b213559b0e-faa9fe"></a> 元素或操作数表示 `RealElementB` 在此特化采用 `double`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L903)

<a id="type-8768b213559b0e-ac849f"></a> 元素或操作数表示 `RealElementC` 在此特化采用 `double`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L912)

<a id="type-539639dc995bbc"></a> **`MmaComplexTensorOp`**。

<a id="type-539639dc995bbc-13677c"></a> 矩阵乘加路径 `ArchMmaOperator` 随 `Policy` 的关联类型 `Operator` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L324)

<a id="type-539639dc995bbc-010af1"></a> 矩阵乘加路径 `MmaIterations` 在此特化采用 `MatrixShape< Shape::kM / ArchMmaOperator::Shape::kM, Shape::kN / ArchMmaOperator::Shape::kN >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L391)

<a id="type-539639dc995bbc-a6a547"></a> 元素或操作数表示 `RealElementA` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L584)

<a id="type-539639dc995bbc-f009a9"></a> 元素或操作数表示 `RealElementB` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L593)

<a id="type-539639dc995bbc-ec7e40"></a> 元素或操作数表示 `RealElementC` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L602)

<a id="type-539639dc995bbc-73ecf4"></a> 元素或操作数表示 `RealElementA` 在此特化采用 `double`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L894)

<a id="type-539639dc995bbc-faa9fe"></a> 元素或操作数表示 `RealElementB` 在此特化采用 `double`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L903)

<a id="type-539639dc995bbc-ac849f"></a> 元素或操作数表示 `RealElementC` 在此特化采用 `double`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L912)

<a id="type-c58ea0d08b4298"></a> **`MmaComplexTensorOp`**。

<a id="type-c58ea0d08b4298-13677c"></a> 矩阵乘加路径 `ArchMmaOperator` 随 `Policy` 的关联类型 `Operator` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L324)

<a id="type-c58ea0d08b4298-010af1"></a> 矩阵乘加路径 `MmaIterations` 在此特化采用 `MatrixShape< Shape::kM / ArchMmaOperator::Shape::kM, Shape::kN / ArchMmaOperator::Shape::kN >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L391)

<a id="type-c58ea0d08b4298-a6a547"></a> 元素或操作数表示 `RealElementA` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L584)

<a id="type-c58ea0d08b4298-f009a9"></a> 元素或操作数表示 `RealElementB` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L593)

<a id="type-c58ea0d08b4298-ec7e40"></a> 元素或操作数表示 `RealElementC` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L602)

<a id="type-c58ea0d08b4298-73ecf4"></a> 元素或操作数表示 `RealElementA` 在此特化采用 `double`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L894)

<a id="type-c58ea0d08b4298-faa9fe"></a> 元素或操作数表示 `RealElementB` 在此特化采用 `double`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L903)

<a id="type-c58ea0d08b4298-ac849f"></a> 元素或操作数表示 `RealElementC` 在此特化采用 `double`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L912)

<a id="type-ea694662989eb5"></a> **`MmaComplexTensorOpFastF32`**。

<a id="type-ea694662989eb5-a6a547"></a> 元素或操作数表示 `RealElementA` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_complex_tensor_op_fast_f32.h#L343)

<a id="type-ea694662989eb5-f009a9"></a> 元素或操作数表示 `RealElementB` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_complex_tensor_op_fast_f32.h#L352)

<a id="type-ea694662989eb5-ec7e40"></a> 元素或操作数表示 `RealElementC` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_complex_tensor_op_fast_f32.h#L361)

<a id="type-ea694662989eb5-13677c"></a> 矩阵乘加路径 `ArchMmaOperator` 随 `Policy` 的关联类型 `Operator` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_complex_tensor_op_fast_f32.h#L373)

<a id="type-ea694662989eb5-010af1"></a> 矩阵乘加路径 `MmaIterations` 在此特化采用 `MatrixShape< Shape::kM / ArchMmaOperator::Shape::kM, Shape::kN / ArchMmaOperator::Shape::kN >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_complex_tensor_op_fast_f32.h#L473)

<a id="type-ea694662989eb5-df423c"></a> 矩阵乘加路径 `InstMmaOperandA` 随 `ArchMmaOperator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_complex_tensor_op_fast_f32.h#L495)

<a id="type-ea694662989eb5-ac4977"></a> 矩阵乘加路径 `InstMmaOperandB` 随 `ArchMmaOperator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_complex_tensor_op_fast_f32.h#L496)

<a id="type-ea694662989eb5-ebdbac"></a> 矩阵乘加路径 `MmaOperandC` 随 `ArchMmaOperator` 的关联类型 `FragmentC` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_complex_tensor_op_fast_f32.h#L497)

<a id="type-ad914d34676ced"></a> **`MmaComplexTensorOpFastF32`**。

<a id="type-ad914d34676ced-a6a547"></a> 元素或操作数表示 `RealElementA` 在此特化采用 `float`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_complex_tensor_op_fast_f32.h#L343)

<a id="type-ad914d34676ced-f009a9"></a> 元素或操作数表示 `RealElementB` 在此特化采用 `float`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_complex_tensor_op_fast_f32.h#L352)

<a id="type-ad914d34676ced-ec7e40"></a> 元素或操作数表示 `RealElementC` 在此特化采用 `float`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_complex_tensor_op_fast_f32.h#L361)

<a id="type-ad914d34676ced-13677c"></a> 矩阵乘加路径 `ArchMmaOperator` 随 `Policy` 的关联类型 `Operator` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_complex_tensor_op_fast_f32.h#L373)

<a id="type-ad914d34676ced-010af1"></a> 矩阵乘加路径 `MmaIterations` 在此特化采用 `MatrixShape< Shape::kM / ArchMmaOperator::Shape::kM, Shape::kN / ArchMmaOperator::Shape::kN >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_complex_tensor_op_fast_f32.h#L473)

<a id="type-ad914d34676ced-df423c"></a> 矩阵乘加路径 `InstMmaOperandA` 随 `ArchMmaOperator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_complex_tensor_op_fast_f32.h#L495)

<a id="type-ad914d34676ced-ac4977"></a> 矩阵乘加路径 `InstMmaOperandB` 随 `ArchMmaOperator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_complex_tensor_op_fast_f32.h#L496)

<a id="type-ad914d34676ced-ebdbac"></a> 矩阵乘加路径 `MmaOperandC` 随 `ArchMmaOperator` 的关联类型 `FragmentC` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_complex_tensor_op_fast_f32.h#L497)

<a id="type-e0a95384474ee8"></a> **`MmaComplexTensorOpFastF32`**。

<a id="type-e0a95384474ee8-a6a547"></a> 元素或操作数表示 `RealElementA` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/warp/mma_complex_tensor_op_fast_f32.h#L343)

<a id="type-e0a95384474ee8-f009a9"></a> 元素或操作数表示 `RealElementB` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/warp/mma_complex_tensor_op_fast_f32.h#L352)

<a id="type-e0a95384474ee8-ec7e40"></a> 元素或操作数表示 `RealElementC` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/warp/mma_complex_tensor_op_fast_f32.h#L361)

<a id="type-e0a95384474ee8-13677c"></a> 矩阵乘加路径 `ArchMmaOperator` 随 `Policy` 的关联类型 `Operator` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/warp/mma_complex_tensor_op_fast_f32.h#L373)

<a id="type-e0a95384474ee8-010af1"></a> 矩阵乘加路径 `MmaIterations` 在此特化采用 `MatrixShape< Shape::kM / ArchMmaOperator::Shape::kM, Shape::kN / ArchMmaOperator::Shape::kN >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/warp/mma_complex_tensor_op_fast_f32.h#L473)

<a id="type-e0a95384474ee8-df423c"></a> 矩阵乘加路径 `InstMmaOperandA` 随 `ArchMmaOperator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/warp/mma_complex_tensor_op_fast_f32.h#L495)

<a id="type-e0a95384474ee8-ac4977"></a> 矩阵乘加路径 `InstMmaOperandB` 随 `ArchMmaOperator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/warp/mma_complex_tensor_op_fast_f32.h#L496)

<a id="type-e0a95384474ee8-ebdbac"></a> 矩阵乘加路径 `MmaOperandC` 随 `ArchMmaOperator` 的关联类型 `FragmentC` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/warp/mma_complex_tensor_op_fast_f32.h#L497)

<a id="type-5898c3fb3f9592"></a> **`MmaComplexTensorOpFastF32`**。

<a id="type-5898c3fb3f9592-a6a547"></a> 元素或操作数表示 `RealElementA` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_complex_tensor_op_fast_f32.h#L343)

<a id="type-5898c3fb3f9592-f009a9"></a> 元素或操作数表示 `RealElementB` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_complex_tensor_op_fast_f32.h#L352)

<a id="type-5898c3fb3f9592-ec7e40"></a> 元素或操作数表示 `RealElementC` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_complex_tensor_op_fast_f32.h#L361)

<a id="type-5898c3fb3f9592-13677c"></a> 矩阵乘加路径 `ArchMmaOperator` 随 `Policy` 的关联类型 `Operator` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_complex_tensor_op_fast_f32.h#L373)

<a id="type-5898c3fb3f9592-010af1"></a> 矩阵乘加路径 `MmaIterations` 在此特化采用 `MatrixShape< Shape::kM / ArchMmaOperator::Shape::kM, Shape::kN / ArchMmaOperator::Shape::kN >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_complex_tensor_op_fast_f32.h#L473)

<a id="type-5898c3fb3f9592-df423c"></a> 矩阵乘加路径 `InstMmaOperandA` 随 `ArchMmaOperator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_complex_tensor_op_fast_f32.h#L495)

<a id="type-5898c3fb3f9592-ac4977"></a> 矩阵乘加路径 `InstMmaOperandB` 随 `ArchMmaOperator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_complex_tensor_op_fast_f32.h#L496)

<a id="type-5898c3fb3f9592-ebdbac"></a> 矩阵乘加路径 `MmaOperandC` 随 `ArchMmaOperator` 的关联类型 `FragmentC` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_complex_tensor_op_fast_f32.h#L497)

<a id="type-d9c20e0d0cea01"></a> **`MmaFpropFusionBase`**。

<a id="type-d9c20e0d0cea01-4b2bdb"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape<Shape::kM / WarpGemm::kM, Shape::kN / WarpGemm::kN, Shape::kK / WarpGemm::kK>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/implicit_gemm_fprop_fusion_multistage.h#L122)

<a id="type-d9c20e0d0cea01-326b3e"></a> 张量引用将元素 `Operator::ElementA` 与实际布局 `Operator::LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/implicit_gemm_fprop_fusion_multistage.h#L134)

<a id="type-d9c20e0d0cea01-af0ec8"></a> 张量引用将元素 `ElementScaleBias` 与实际布局 `LayoutScaleBias` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/implicit_gemm_fprop_fusion_multistage.h#L137)

<a id="type-d9c20e0d0cea01-f2deab"></a> 张量引用将元素 `Operator::ElementB` 与实际布局 `Operator::LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/implicit_gemm_fprop_fusion_multistage.h#L140)

<a id="type-039dbeccfe9f5b"></a> **`MmaFpropFusionBase`**。

<a id="type-039dbeccfe9f5b-4b2bdb"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape<Shape::kM / WarpGemm::kM, Shape::kN / WarpGemm::kN, Shape::kK / WarpGemm::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/implicit_gemm_fprop_fusion_multistage.h#L122)

<a id="type-039dbeccfe9f5b-326b3e"></a> 张量引用将元素 `Operator::ElementA` 与实际布局 `Operator::LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/implicit_gemm_fprop_fusion_multistage.h#L134)

<a id="type-039dbeccfe9f5b-af0ec8"></a> 张量引用将元素 `ElementScaleBias` 与实际布局 `LayoutScaleBias` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/implicit_gemm_fprop_fusion_multistage.h#L137)

<a id="type-039dbeccfe9f5b-f2deab"></a> 张量引用将元素 `Operator::ElementB` 与实际布局 `Operator::LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/implicit_gemm_fprop_fusion_multistage.h#L140)

<a id="type-470e417b47d93d"></a> **`MmaFpropFusionBase`**。

<a id="type-470e417b47d93d-4b2bdb"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape<Shape::kM / WarpGemm::kM, Shape::kN / WarpGemm::kN, Shape::kK / WarpGemm::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/implicit_gemm_fprop_fusion_multistage.h#L122)

<a id="type-470e417b47d93d-326b3e"></a> 张量引用将元素 `Operator::ElementA` 与实际布局 `Operator::LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/implicit_gemm_fprop_fusion_multistage.h#L134)

<a id="type-470e417b47d93d-af0ec8"></a> 张量引用将元素 `ElementScaleBias` 与实际布局 `LayoutScaleBias` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/implicit_gemm_fprop_fusion_multistage.h#L137)

<a id="type-470e417b47d93d-f2deab"></a> 张量引用将元素 `Operator::ElementB` 与实际布局 `Operator::LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/implicit_gemm_fprop_fusion_multistage.h#L140)

<a id="type-c91a261ec815d2"></a> **`MmaFpropFusionBase::ImplicitGemmFpropFusionMultistage::copy_tiles_and_advance`**。

<a id="type-c91a261ec815d2-798172"></a> 每线程片段类型 `WarpLoadedFragmentA` 随 `Operator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/implicit_gemm_fprop_fusion_multistage.h#L382)

<a id="type-c91a261ec815d2-a04847"></a> 每线程片段类型 `WarpLoadedFragmentB` 随 `Operator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/implicit_gemm_fprop_fusion_multistage.h#L383)

<a id="type-c91a261ec815d2-376fd9"></a> 每线程片段类型 `WarpLoadedFragmentScaleBias` 随 `WarpIteratorScaleBias` 的关联类型 `Fragment` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/implicit_gemm_fprop_fusion_multistage.h#L384)

<a id="type-c91a261ec815d2-3a0af0"></a> 每线程片段类型 `WarpTransformedFragmentA` 随 `Operator` 的关联类型 `TransformedFragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/implicit_gemm_fprop_fusion_multistage.h#L387)

<a id="type-c91a261ec815d2-e84ea5"></a> 每线程片段类型 `WarpTransformedFragmentB` 随 `Operator` 的关联类型 `TransformedFragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/implicit_gemm_fprop_fusion_multistage.h#L388)

<a id="type-7f11ec981df93c"></a> **`MmaFpropFusionBase::ImplicitGemmFpropFusionMultistage::copy_tiles_and_advance`**。

<a id="type-7f11ec981df93c-798172"></a> 每线程片段类型 `WarpLoadedFragmentA` 随 `Operator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/implicit_gemm_fprop_fusion_multistage.h#L382)

<a id="type-7f11ec981df93c-a04847"></a> 每线程片段类型 `WarpLoadedFragmentB` 随 `Operator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/implicit_gemm_fprop_fusion_multistage.h#L383)

<a id="type-7f11ec981df93c-376fd9"></a> 每线程片段类型 `WarpLoadedFragmentScaleBias` 随 `WarpIteratorScaleBias` 的关联类型 `Fragment` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/implicit_gemm_fprop_fusion_multistage.h#L384)

<a id="type-7f11ec981df93c-3a0af0"></a> 每线程片段类型 `WarpTransformedFragmentA` 随 `Operator` 的关联类型 `TransformedFragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/implicit_gemm_fprop_fusion_multistage.h#L387)

<a id="type-7f11ec981df93c-e84ea5"></a> 每线程片段类型 `WarpTransformedFragmentB` 随 `Operator` 的关联类型 `TransformedFragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/implicit_gemm_fprop_fusion_multistage.h#L388)

<a id="type-736a4db00aa3ec"></a> **`MmaFpropFusionBase::ImplicitGemmFpropFusionMultistage::copy_tiles_and_advance`**。

<a id="type-736a4db00aa3ec-798172"></a> 每线程片段类型 `WarpLoadedFragmentA` 随 `Operator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/implicit_gemm_fprop_fusion_multistage.h#L382)

<a id="type-736a4db00aa3ec-a04847"></a> 每线程片段类型 `WarpLoadedFragmentB` 随 `Operator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/implicit_gemm_fprop_fusion_multistage.h#L383)

<a id="type-736a4db00aa3ec-376fd9"></a> 每线程片段类型 `WarpLoadedFragmentScaleBias` 随 `WarpIteratorScaleBias` 的关联类型 `Fragment` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/implicit_gemm_fprop_fusion_multistage.h#L384)

<a id="type-736a4db00aa3ec-3a0af0"></a> 每线程片段类型 `WarpTransformedFragmentA` 随 `Operator` 的关联类型 `TransformedFragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/implicit_gemm_fprop_fusion_multistage.h#L387)

<a id="type-736a4db00aa3ec-e84ea5"></a> 每线程片段类型 `WarpTransformedFragmentB` 随 `Operator` 的关联类型 `TransformedFragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/implicit_gemm_fprop_fusion_multistage.h#L388)

<a id="type-46a5eb53f3b658"></a> **`MmaFpropFusionBase::SharedStorage`**。

<a id="type-46a5eb53f3b658-33239f"></a> 缩放表示 `ShapeScaleBias` 在此特化采用 `MatrixShape<1 + Policy::SmemPaddingA::kRow, 2 * Shape::kK * kStages + Policy::SmemPaddingA::kColumn>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/implicit_gemm_fprop_fusion_multistage.h#L166)

<a id="type-679488164caace"></a> **`MmaFpropFusionBase::SharedStorage`**。

<a id="type-679488164caace-33239f"></a> 缩放表示 `ShapeScaleBias` 在此特化采用 `MatrixShape<1 + Policy::SmemPaddingA::kRow, 2 * Shape::kK * kStages + Policy::SmemPaddingA::kColumn>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/implicit_gemm_fprop_fusion_multistage.h#L166)

<a id="type-e6cab6c965d098"></a> **`MmaFpropFusionBase::SharedStorage`**。

<a id="type-e6cab6c965d098-33239f"></a> 缩放表示 `ShapeScaleBias` 在此特化采用 `MatrixShape<1 + Policy::SmemPaddingA::kRow, 2 * Shape::kK * kStages + Policy::SmemPaddingA::kColumn>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/implicit_gemm_fprop_fusion_multistage.h#L166)

<a id="type-a3a62e8ba9ba0c"></a> **`MmaGaussianComplexTensorOp`**。

<a id="type-a3a62e8ba9ba0c-13677c"></a> 矩阵乘加路径 `ArchMmaOperator` 随 `Policy` 的关联类型 `Operator` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_gaussian_complex_tensor_op.h#L156)

<a id="type-a3a62e8ba9ba0c-010af1"></a> 矩阵乘加路径 `MmaIterations` 在此特化采用 `MatrixShape< Shape::kM / ArchMmaOperator::Shape::kM, Shape::kN / ArchMmaOperator::Shape::kN >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_gaussian_complex_tensor_op.h#L224)

<a id="type-617471ce3c84b3"></a> **`MmaGaussianComplexTensorOp`**。

<a id="type-617471ce3c84b3-13677c"></a> 矩阵乘加路径 `ArchMmaOperator` 随 `Policy` 的关联类型 `Operator` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_gaussian_complex_tensor_op.h#L156)

<a id="type-617471ce3c84b3-010af1"></a> 矩阵乘加路径 `MmaIterations` 在此特化采用 `MatrixShape< Shape::kM / ArchMmaOperator::Shape::kM, Shape::kN / ArchMmaOperator::Shape::kN >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_gaussian_complex_tensor_op.h#L224)

<a id="type-04ad4db41d1cc2"></a> **`MmaGaussianComplexTensorOp`**。

<a id="type-04ad4db41d1cc2-13677c"></a> 矩阵乘加路径 `ArchMmaOperator` 随 `Policy` 的关联类型 `Operator` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_gaussian_complex_tensor_op.h#L156)

<a id="type-04ad4db41d1cc2-010af1"></a> 矩阵乘加路径 `MmaIterations` 在此特化采用 `MatrixShape< Shape::kM / ArchMmaOperator::Shape::kM, Shape::kN / ArchMmaOperator::Shape::kN >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_gaussian_complex_tensor_op.h#L224)

<a id="type-4a3b4cd98b4ed0"></a> **`MmaMainloopFusionBase`**。

<a id="type-4a3b4cd98b4ed0-4b2bdb"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape<Shape::kM / WarpGemm::kM, Shape::kN / WarpGemm::kN, Shape::kK / WarpGemm::kK>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/mma_layernorm_mainloop_fusion_multistage.h#L108)

<a id="type-4a3b4cd98b4ed0-326b3e"></a> 张量引用将元素 `Operator::ElementA` 与实际布局 `Operator::LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/mma_layernorm_mainloop_fusion_multistage.h#L120)

<a id="type-4a3b4cd98b4ed0-af0ec8"></a> 张量引用将元素 `ElementScaleBias` 与实际布局 `LayoutScaleBias` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/mma_layernorm_mainloop_fusion_multistage.h#L123)

<a id="type-4a3b4cd98b4ed0-f2deab"></a> 张量引用将元素 `Operator::ElementB` 与实际布局 `Operator::LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/mma_layernorm_mainloop_fusion_multistage.h#L126)

[返回PORTABLE gemm 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-49de9f7ec)
