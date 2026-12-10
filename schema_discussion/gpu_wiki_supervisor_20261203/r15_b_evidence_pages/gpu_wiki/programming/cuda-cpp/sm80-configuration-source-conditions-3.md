# SM80 · 内核配置如何取值（3）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-a32deca02531f"></a> `DefaultMultistageMmaComplexCore`。坐标布局 `LaneLayout` 取 `ThreadTileM > 4 && ThreadTileN > 4 ? 2 : 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1420)

<a id="rule-ff55631b8999f"></a> `DefaultMultistageMmaComplexCore`。坐标布局 `LaneLayout` 取 `ThreadTileM > 4 && ThreadTileN > 4 ? 2 : 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1593)

<a id="rule-c8c93c6714b3b"></a> `DefaultMultistageMmaComplexCore`。坐标布局 `LaneLayout` 取 `ThreadTileM > 4 && ThreadTileN > 4 ? 2 : 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1763)

<a id="rule-db9a688fd021d"></a> `DefaultMultistageMmaComplexCore`。数量 `numElementsA` 取 `128 / sizeof_bits<ElementA>::value`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1254)

<a id="rule-82fd94035b95b"></a> `DefaultMultistageMmaComplexCore`。数量 `numElementsA` 取 `128 / sizeof_bits<ElementA>::value`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1421)

<a id="rule-66bac5da4acb7"></a> `DefaultMultistageMmaComplexCore`。数量 `numElementsA` 取 `128 / sizeof_bits<ElementA>::value`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1594)

<a id="rule-f313a4582721d"></a> `DefaultMultistageMmaComplexCore`。数量 `numElementsA` 取 `128 / sizeof_bits<ElementA>::value`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1764)

<a id="rule-1ef963cd8e639"></a> `DefaultMultistageMmaComplexCore`。数量 `numElementsA` 取 `128 / sizeof_bits<ElementA>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1254)

<a id="rule-120a1883b959b"></a> `DefaultMultistageMmaComplexCore`。数量 `numElementsA` 取 `128 / sizeof_bits<ElementA>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1421)

<a id="rule-4a3fa10c6edcf"></a> `DefaultMultistageMmaComplexCore`。数量 `numElementsA` 取 `128 / sizeof_bits<ElementA>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1594)

<a id="rule-65abb9bfa6b1f"></a> `DefaultMultistageMmaComplexCore`。数量 `numElementsA` 取 `128 / sizeof_bits<ElementA>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1764)

<a id="rule-9655a0e6e5a1e"></a> `DefaultMultistageMmaComplexCore`。数量 `numElementsA` 取 `128 / sizeof_bits<ElementA>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1254)

<a id="rule-95cdd0bab8c52"></a> `DefaultMultistageMmaComplexCore`。数量 `numElementsA` 取 `128 / sizeof_bits<ElementA>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1421)

<a id="rule-2aeda08cfe4ee"></a> `DefaultMultistageMmaComplexCore`。数量 `numElementsA` 取 `128 / sizeof_bits<ElementA>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1594)

<a id="rule-e2b07e30d391f"></a> `DefaultMultistageMmaComplexCore`。数量 `numElementsA` 取 `128 / sizeof_bits<ElementA>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1764)

<a id="rule-783a063cf9e6a"></a> `DefaultMultistageMmaComplexCore`。数量 `numElementsB` 取 `128 / sizeof_bits<ElementB>::value`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1255)

<a id="rule-339f3dcaae199"></a> `DefaultMultistageMmaComplexCore`。数量 `numElementsB` 取 `128 / sizeof_bits<ElementB>::value`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1422)

<a id="rule-f813ddb9da87e"></a> `DefaultMultistageMmaComplexCore`。数量 `numElementsB` 取 `128 / sizeof_bits<ElementB>::value`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1595)

<a id="rule-e704672ecc5a2"></a> `DefaultMultistageMmaComplexCore`。数量 `numElementsB` 取 `128 / sizeof_bits<ElementB>::value`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1765)

<a id="rule-a194aa76af258"></a> `DefaultMultistageMmaComplexCore`。数量 `numElementsB` 取 `128 / sizeof_bits<ElementB>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1255)

<a id="rule-46bd41d19f10d"></a> `DefaultMultistageMmaComplexCore`。数量 `numElementsB` 取 `128 / sizeof_bits<ElementB>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1422)

<a id="rule-8c6aa0aea0efb"></a> `DefaultMultistageMmaComplexCore`。数量 `numElementsB` 取 `128 / sizeof_bits<ElementB>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1595)

<a id="rule-627f74f279b58"></a> `DefaultMultistageMmaComplexCore`。数量 `numElementsB` 取 `128 / sizeof_bits<ElementB>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1765)

<a id="rule-1e97cd7b32e92"></a> `DefaultMultistageMmaComplexCore`。数量 `numElementsB` 取 `128 / sizeof_bits<ElementB>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1255)

<a id="rule-2c70ed7a877b2"></a> `DefaultMultistageMmaComplexCore`。数量 `numElementsB` 取 `128 / sizeof_bits<ElementB>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1422)

<a id="rule-bee853211c5a4"></a> `DefaultMultistageMmaComplexCore`。数量 `numElementsB` 取 `128 / sizeof_bits<ElementB>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1595)

<a id="rule-198b24f4db38c"></a> `DefaultMultistageMmaComplexCore`。数量 `numElementsB` 取 `128 / sizeof_bits<ElementB>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1765)

<a id="rule-430a52997e1d0"></a> `DefaultMultistageMmaComplexCore`。线程布局 `ThreadTileM` 取 `WarpShape::kM / WarpNumThreadsM`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1251)

<a id="rule-8fab51de271db"></a> `DefaultMultistageMmaComplexCore`。线程布局 `ThreadTileM` 取 `WarpShape::kM / WarpNumThreadsM`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1418)

<a id="rule-db3caae7cde4d"></a> `DefaultMultistageMmaComplexCore`。线程布局 `ThreadTileM` 取 `WarpShape::kM / WarpNumThreadsM`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1591)

<a id="rule-767624a7e850c"></a> `DefaultMultistageMmaComplexCore`。线程布局 `ThreadTileM` 取 `WarpShape::kM / WarpNumThreadsM`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1761)

<a id="rule-6e9e275f4b064"></a> `DefaultMultistageMmaComplexCore`。线程布局 `ThreadTileM` 取 `WarpShape::kM / WarpNumThreadsM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1251)

<a id="rule-0991801506c7b"></a> `DefaultMultistageMmaComplexCore`。线程布局 `ThreadTileM` 取 `WarpShape::kM / WarpNumThreadsM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1418)

<a id="rule-7af514dba97f8"></a> `DefaultMultistageMmaComplexCore`。线程布局 `ThreadTileM` 取 `WarpShape::kM / WarpNumThreadsM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1591)

<a id="rule-d224731024d05"></a> `DefaultMultistageMmaComplexCore`。线程布局 `ThreadTileM` 取 `WarpShape::kM / WarpNumThreadsM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1761)

<a id="rule-67939610a9ad5"></a> `DefaultMultistageMmaComplexCore`。线程布局 `ThreadTileM` 取 `WarpShape::kM / WarpNumThreadsM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1251)

<a id="rule-97fd09625538e"></a> `DefaultMultistageMmaComplexCore`。线程布局 `ThreadTileM` 取 `WarpShape::kM / WarpNumThreadsM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1418)

<a id="rule-ed3fcb2238a48"></a> `DefaultMultistageMmaComplexCore`。线程布局 `ThreadTileM` 取 `WarpShape::kM / WarpNumThreadsM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1591)

<a id="rule-caaade7b89141"></a> `DefaultMultistageMmaComplexCore`。线程布局 `ThreadTileM` 取 `WarpShape::kM / WarpNumThreadsM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1761)

<a id="rule-9210f5cb82dd7"></a> `DefaultMultistageMmaComplexCore`。线程布局 `ThreadTileN` 取 `WarpShape::kN / WarpNumThreadsN`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1252)

<a id="rule-6745f7acb17e2"></a> `DefaultMultistageMmaComplexCore`。线程布局 `ThreadTileN` 取 `WarpShape::kN / WarpNumThreadsN`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1419)

<a id="rule-657e66d1a8b73"></a> `DefaultMultistageMmaComplexCore`。线程布局 `ThreadTileN` 取 `WarpShape::kN / WarpNumThreadsN`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1592)

<a id="rule-b9b20fd63cdf8"></a> `DefaultMultistageMmaComplexCore`。线程布局 `ThreadTileN` 取 `WarpShape::kN / WarpNumThreadsN`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1762)

<a id="rule-934bf2a10730b"></a> `DefaultMultistageMmaComplexCore`。线程布局 `ThreadTileN` 取 `WarpShape::kN / WarpNumThreadsN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1252)

<a id="rule-fd9faa95b5887"></a> `DefaultMultistageMmaComplexCore`。线程布局 `ThreadTileN` 取 `WarpShape::kN / WarpNumThreadsN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1419)

<a id="rule-454a0b78be6a4"></a> `DefaultMultistageMmaComplexCore`。线程布局 `ThreadTileN` 取 `WarpShape::kN / WarpNumThreadsN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1592)

<a id="rule-b57b1e7a93c1a"></a> `DefaultMultistageMmaComplexCore`。线程布局 `ThreadTileN` 取 `WarpShape::kN / WarpNumThreadsN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1762)

<a id="rule-0a7b3774ddbbd"></a> `DefaultMultistageMmaComplexCore`。线程布局 `ThreadTileN` 取 `WarpShape::kN / WarpNumThreadsN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1252)

<a id="rule-ac9fe27ea9c15"></a> `DefaultMultistageMmaComplexCore`。线程布局 `ThreadTileN` 取 `WarpShape::kN / WarpNumThreadsN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1419)

<a id="rule-88b5854821c68"></a> `DefaultMultistageMmaComplexCore`。线程布局 `ThreadTileN` 取 `WarpShape::kN / WarpNumThreadsN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1592)

<a id="rule-1c11261bb32ba"></a> `DefaultMultistageMmaComplexCore`。线程布局 `ThreadTileN` 取 `WarpShape::kN / WarpNumThreadsN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1762)

<a id="rule-1ec1fcd743cb1"></a> `DefaultMultistageMmaComplexCore`。线程数 `WarpNumThreadsM` 取 `4`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1247)

<a id="rule-e9f83c8c6c92f"></a> `DefaultMultistageMmaComplexCore`。线程数 `WarpNumThreadsM` 取 `4`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1414)

<a id="rule-bcc7871d31c8e"></a> `DefaultMultistageMmaComplexCore`。线程数 `WarpNumThreadsM` 取 `4`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1587)

<a id="rule-0e54daec30436"></a> `DefaultMultistageMmaComplexCore`。线程数 `WarpNumThreadsM` 取 `4`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1757)

<a id="rule-e392057206034"></a> `DefaultMultistageMmaComplexCore`。线程数 `WarpNumThreadsM` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1247)

<a id="rule-8026a2195bec7"></a> `DefaultMultistageMmaComplexCore`。线程数 `WarpNumThreadsM` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1414)

<a id="rule-0866a9be2591b"></a> `DefaultMultistageMmaComplexCore`。线程数 `WarpNumThreadsM` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1587)

<a id="rule-ace47a19281a2"></a> `DefaultMultistageMmaComplexCore`。线程数 `WarpNumThreadsM` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1757)

<a id="rule-ae976812ac447"></a> `DefaultMultistageMmaComplexCore`。线程数 `WarpNumThreadsM` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1247)

<a id="rule-8988d541c8933"></a> `DefaultMultistageMmaComplexCore`。线程数 `WarpNumThreadsM` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1414)

<a id="rule-744d2d94d639b"></a> `DefaultMultistageMmaComplexCore`。线程数 `WarpNumThreadsM` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1587)

<a id="rule-8ee2400983c2d"></a> `DefaultMultistageMmaComplexCore`。线程数 `WarpNumThreadsM` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1757)

<a id="rule-895176074c3de"></a> `DefaultMultistageMmaComplexCore`。线程数 `WarpNumThreadsN` 取 `8`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1248)

<a id="rule-84196aa2c58bc"></a> `DefaultMultistageMmaComplexCore`。线程数 `WarpNumThreadsN` 取 `8`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1415)

<a id="rule-a8ffd39b2329e"></a> `DefaultMultistageMmaComplexCore`。线程数 `WarpNumThreadsN` 取 `8`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1588)

<a id="rule-88c9ada53c212"></a> `DefaultMultistageMmaComplexCore`。线程数 `WarpNumThreadsN` 取 `8`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1758)

<a id="rule-510c629530537"></a> `DefaultMultistageMmaComplexCore`。线程数 `WarpNumThreadsN` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1248)

<a id="rule-17106bca507c7"></a> `DefaultMultistageMmaComplexCore`。线程数 `WarpNumThreadsN` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1415)

<a id="rule-2d88e9dc497d2"></a> `DefaultMultistageMmaComplexCore`。线程数 `WarpNumThreadsN` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1588)

<a id="rule-75ea6c73849f6"></a> `DefaultMultistageMmaComplexCore`。线程数 `WarpNumThreadsN` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1758)

<a id="rule-8f8a351723789"></a> `DefaultMultistageMmaComplexCore`。线程数 `WarpNumThreadsN` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1248)

<a id="rule-2fb9db9f4b494"></a> `DefaultMultistageMmaComplexCore`。线程数 `WarpNumThreadsN` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1415)

<a id="rule-9241692108b87"></a> `DefaultMultistageMmaComplexCore`。线程数 `WarpNumThreadsN` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1588)

<a id="rule-4eb495d89eb26"></a> `DefaultMultistageMmaComplexCore`。线程数 `WarpNumThreadsN` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1758)

<a id="rule-f98788a7c3cb2"></a> `FlashAttnBwdSm80`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_kernel_sm80.h#L54)

<a id="rule-38d7e0ce8efa3"></a> `FlashAttnBwdSm80`。线程数 `MaxThreadsPerBlock` 取 `CUTE_STATIC_V(size(TiledMmaSdP{}))`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_kernel_sm80.h#L53)

<a id="rule-8e6823f07eed1"></a> `FlashAttnBwdSm80`。线程数 `NumThreads` 取 `CUTE_STATIC_V(size(TiledMmaSdP{}))`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_kernel_sm80.h#L52)

<a id="rule-e6f0da2ace2b8"></a> `FlashAttnBwdSm80::operator()`。块配置 `kBlockM` 取 `get<0>(TileShape_MNK{})`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_kernel_sm80.h#L131)

<a id="rule-cfc80878419a8"></a> `FlashAttnBwdSm80::operator()`。块配置 `kBlockN` 取 `get<1>(TileShape_MNK{})`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_kernel_sm80.h#L132)

<a id="rule-c85f2eae40017"></a> `FlashAttnFwdSm80`。共享内存配置 `mainloop_smem_padding` 取 `mainloop_smem_padding_ < 0 ? 0 : mainloop_smem_padding_`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_kernel_sm80.h#L71)

<a id="rule-1cbecca369d62"></a> `FlashAttnFwdSm80`。块配置 `MinBlocksPerMultiprocessor` 取 `NumThreads == 128 ? 2 : 1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_kernel_sm80.h#L63)

<a id="rule-d6e2af64bd6db"></a> `FlashAttnFwdSm80`。线程数 `MaxThreadsPerBlock` 取 `CUTE_STATIC_V(size(TiledMma{}))`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_kernel_sm80.h#L62)

<a id="rule-65324662cea43"></a> `FlashAttnFwdSm80`。线程数 `NumProducerThreads` 取 `CollectiveMainloop::NumProducerThreads`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_kernel_sm80.h#L41)

<a id="rule-ee7a3553c0e02"></a> `FlashAttnFwdSm80`。线程数 `NumThreads` 取 `CUTE_STATIC_V(size(TiledMma{}))`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_kernel_sm80.h#L61)

<a id="rule-6916c69bcb8e6"></a> `FlashAttnFwdSm80::operator()`。块配置 `kBlockM` 取 `get<0>(TileShape_MNK{})`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_kernel_sm80.h#L150)

<a id="rule-34497d0c8a8a5"></a> `Sm80ScalarBroadcastImpl.__init__`。计数 `self.broadcast_count` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/backend/sm80_nodes.py#L99)

<a id="rule-5ac53eb5f8c05"></a> `Sm80ScalarBroadcastImpl.__init__`。计数 `self.broadcast_count` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/evt/backend/sm80_nodes.py#L99)

<a id="rule-6838546284d6b"></a> `Sm80ScalarBroadcastImpl.__init__`。计数 `self.broadcast_count` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/evt/backend/sm80_nodes.py#L99)

<a id="rule-9001be776e05d"></a> `TestEVTMixed.test_mixed_dag`。分支 `device_cc() == 80`。对齐要求 `alignments` 取 `[2, 4, 8]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/python/cutlass/evt/evt_mixed_sm80_90.py#L107)

<a id="rule-0d1005adaefc9"></a> `TestEVTMixed.test_mixed_dag`。分支 `device_cc() == 80`。对齐要求 `alignments` 取 `[2, 4, 8]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/python/cutlass/evt/evt_mixed_sm80_90.py#L62)

<a id="rule-59603e197aecd"></a> `TestEVTMixed.test_mixed_dag`。分支 `device_cc() == 80`。对齐要求 `alignments` 取 `[2, 4, 8]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/python/cutlass/evt/evt_mixed_sm80_90.py#L107)

<a id="rule-54c86a51cfe57"></a> `TestEVTMixed.test_mixed_dag`。分支 `非（device_cc() == 80）`。对齐要求 `alignments` 取 `[8]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/python/cutlass/evt/evt_mixed_sm80_90.py#L110)

<a id="rule-fa9b1a9f96676"></a> `TestEVTMixed.test_mixed_dag`。分支 `非（device_cc() == 80）`。对齐要求 `alignments` 取 `[8]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/python/cutlass/evt/evt_mixed_sm80_90.py#L65)

<a id="rule-6074728e286d3"></a> `TestEVTMixed.test_mixed_dag`。分支 `非（device_cc() == 80）`。对齐要求 `alignments` 取 `[8]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/python/cutlass/evt/evt_mixed_sm80_90.py#L110)

<a id="rule-d7f76435f872c"></a> `TestEVTMixed.test_mixed_dag_partition_k`。tile 配置 `tile_description` 取 `{'threadblock_shape': [128, 128, 64], 'warp_count': [2, 2, 2]}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/python/cutlass/evt/evt_mixed_sm80_90.py#L217)

<a id="rule-764c139ffa816"></a> `TestEVTMixed.test_mixed_dag_partition_k`。tile 配置 `tile_description` 取 `{'threadblock_shape': [128, 128, 64], 'warp_count': [2, 2, 2]}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/python/cutlass/evt/evt_mixed_sm80_90.py#L172)

<a id="rule-52d617dcba86b"></a> `TestEVTMixed.test_mixed_dag_partition_k`。tile 配置 `tile_description` 取 `{'threadblock_shape': [128, 128, 64], 'warp_count': [2, 2, 2]}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/python/cutlass/evt/evt_mixed_sm80_90.py#L217)

<a id="rule-762c2fed3b9e9"></a> `TestEVTMixed.test_mixed_dag_stream_k`。tile 配置 `tile_description` 取 `{'threadblock_shape': [128, 128, 32], 'warp_count': [2, 2, 1], 'stages': 3}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/python/cutlass/evt/evt_mixed_sm80_90.py#L238)

<a id="rule-0fae53d3d0b25"></a> `TestEVTMixed.test_mixed_dag_stream_k`。tile 配置 `tile_description` 取 `{'threadblock_shape': [128, 128, 32], 'warp_count': [2, 2, 1], 'stages': 3}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/python/cutlass/evt/evt_mixed_sm80_90.py#L193)

[返回SM80 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-4df04178c)
