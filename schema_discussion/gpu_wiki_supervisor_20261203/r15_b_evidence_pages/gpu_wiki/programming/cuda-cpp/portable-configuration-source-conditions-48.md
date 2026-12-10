# PORTABLE · 内核配置如何取值（48）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-d9b6cd3bc3d69"></a> `DefaultMmaCore`。线程布局 `ThreadTileM` 取 `WarpShape::kM / WarpNumThreadsM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L198)

<a id="rule-4f64c9a73b8ec"></a> `DefaultMmaCore`。线程布局 `ThreadTileM` 取 `WarpShape::kM / WarpNumThreadsM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L360)

<a id="rule-f7b4db7ad9aa6"></a> `DefaultMmaCore`。线程布局 `ThreadTileM` 取 `WarpShape::kM / WarpNumThreadsM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L526)

<a id="rule-4201ea8603eba"></a> `DefaultMmaCore`。线程布局 `ThreadTileM` 取 `WarpShape::kM / WarpNumThreadsM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L691)

<a id="rule-b204b71484335"></a> `DefaultMmaCore`。线程布局 `ThreadTileM` 取 `WarpShape::kM / WarpNumThreadsM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1197)

<a id="rule-2a4417147d1f9"></a> `DefaultMmaCore`。线程布局 `ThreadTileM` 取 `WarpShape::kM / WarpNumThreadsM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1357)

<a id="rule-9a4a67000adb6"></a> `DefaultMmaCore`。线程布局 `ThreadTileM` 取 `WarpShape::kM / WarpNumThreadsM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1516)

<a id="rule-47fd64338464d"></a> `DefaultMmaCore`。线程布局 `ThreadTileM` 取 `WarpShape::kM / WarpNumThreadsM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1676)

<a id="rule-faa1dc051d071"></a> `DefaultMmaCore`。线程布局 `ThreadTileN` 取 `WarpShape::kN / WarpNumThreadsN`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L199)

<a id="rule-095e7aac60057"></a> `DefaultMmaCore`。线程布局 `ThreadTileN` 取 `WarpShape::kN / WarpNumThreadsN`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L361)

<a id="rule-e88ab2170f1b5"></a> `DefaultMmaCore`。线程布局 `ThreadTileN` 取 `WarpShape::kN / WarpNumThreadsN`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L527)

<a id="rule-b50ca89deaaa1"></a> `DefaultMmaCore`。线程布局 `ThreadTileN` 取 `WarpShape::kN / WarpNumThreadsN`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L692)

<a id="rule-2e7cb76d37f39"></a> `DefaultMmaCore`。线程布局 `ThreadTileN` 取 `WarpShape::kN / WarpNumThreadsN`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1198)

<a id="rule-cb0bf488f4d32"></a> `DefaultMmaCore`。线程布局 `ThreadTileN` 取 `WarpShape::kN / WarpNumThreadsN`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1358)

<a id="rule-1fdfdfe8ddc5c"></a> `DefaultMmaCore`。线程布局 `ThreadTileN` 取 `WarpShape::kN / WarpNumThreadsN`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1517)

<a id="rule-71e8f1e992204"></a> `DefaultMmaCore`。线程布局 `ThreadTileN` 取 `WarpShape::kN / WarpNumThreadsN`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1677)

<a id="rule-06d4ea73e63ab"></a> `DefaultMmaCore`。线程布局 `ThreadTileN` 取 `WarpShape::kN / WarpNumThreadsN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L199)

<a id="rule-40f764c365f72"></a> `DefaultMmaCore`。线程布局 `ThreadTileN` 取 `WarpShape::kN / WarpNumThreadsN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L361)

<a id="rule-8a7b9fa55de22"></a> `DefaultMmaCore`。线程布局 `ThreadTileN` 取 `WarpShape::kN / WarpNumThreadsN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L527)

<a id="rule-b8bf0fff642cd"></a> `DefaultMmaCore`。线程布局 `ThreadTileN` 取 `WarpShape::kN / WarpNumThreadsN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L692)

<a id="rule-fe601817a46b2"></a> `DefaultMmaCore`。线程布局 `ThreadTileN` 取 `WarpShape::kN / WarpNumThreadsN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1198)

<a id="rule-3fb68e708f388"></a> `DefaultMmaCore`。线程布局 `ThreadTileN` 取 `WarpShape::kN / WarpNumThreadsN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1358)

<a id="rule-d18fb15d231d2"></a> `DefaultMmaCore`。线程布局 `ThreadTileN` 取 `WarpShape::kN / WarpNumThreadsN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1517)

<a id="rule-69cd76bcf6751"></a> `DefaultMmaCore`。线程布局 `ThreadTileN` 取 `WarpShape::kN / WarpNumThreadsN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1677)

<a id="rule-4eb39b51ea5c4"></a> `DefaultMmaCore`。线程布局 `ThreadTileN` 取 `WarpShape::kN / WarpNumThreadsN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L199)

<a id="rule-bbb6bb57eaa83"></a> `DefaultMmaCore`。线程布局 `ThreadTileN` 取 `WarpShape::kN / WarpNumThreadsN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L361)

<a id="rule-aba810bd4b7c2"></a> `DefaultMmaCore`。线程布局 `ThreadTileN` 取 `WarpShape::kN / WarpNumThreadsN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L527)

<a id="rule-c31eedfee5371"></a> `DefaultMmaCore`。线程布局 `ThreadTileN` 取 `WarpShape::kN / WarpNumThreadsN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L692)

<a id="rule-b35704209037e"></a> `DefaultMmaCore`。线程布局 `ThreadTileN` 取 `WarpShape::kN / WarpNumThreadsN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1198)

<a id="rule-051435d66cc94"></a> `DefaultMmaCore`。线程布局 `ThreadTileN` 取 `WarpShape::kN / WarpNumThreadsN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1358)

<a id="rule-69e3dd8334500"></a> `DefaultMmaCore`。线程布局 `ThreadTileN` 取 `WarpShape::kN / WarpNumThreadsN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1517)

<a id="rule-5c3acfd8f4308"></a> `DefaultMmaCore`。线程布局 `ThreadTileN` 取 `WarpShape::kN / WarpNumThreadsN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1677)

<a id="rule-08f6b25fa0b90"></a> `DefaultMmaCore`。线程数 `WarpNumThreadsM` 取 `detail::simt_get_warp_threads_m<WarpShape>()`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L196)

<a id="rule-41a1fc6c673a9"></a> `DefaultMmaCore`。线程数 `WarpNumThreadsM` 取 `detail::simt_get_warp_threads_m<WarpShape>()`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L358)

<a id="rule-c429aab734906"></a> `DefaultMmaCore`。线程数 `WarpNumThreadsM` 取 `detail::simt_get_warp_threads_m<WarpShape>()`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L524)

<a id="rule-e48446830121c"></a> `DefaultMmaCore`。线程数 `WarpNumThreadsM` 取 `detail::simt_get_warp_threads_m<WarpShape>()`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L689)

<a id="rule-423eccafb91b8"></a> `DefaultMmaCore`。线程数 `WarpNumThreadsM` 取 `detail::simt_get_warp_threads_m<WarpShape>()`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1195)

<a id="rule-0c271dd1d0266"></a> `DefaultMmaCore`。线程数 `WarpNumThreadsM` 取 `detail::simt_get_warp_threads_m<WarpShape>()`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1355)

<a id="rule-e674498a73cbe"></a> `DefaultMmaCore`。线程数 `WarpNumThreadsM` 取 `detail::simt_get_warp_threads_m<WarpShape>()`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1514)

<a id="rule-3da2d2ea72406"></a> `DefaultMmaCore`。线程数 `WarpNumThreadsM` 取 `detail::simt_get_warp_threads_m<WarpShape>()`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1674)

<a id="rule-6abf7f8c8d196"></a> `DefaultMmaCore`。线程数 `WarpNumThreadsM` 取 `detail::simt_get_warp_threads_m<WarpShape>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L196)

<a id="rule-71d8779c0613e"></a> `DefaultMmaCore`。线程数 `WarpNumThreadsM` 取 `detail::simt_get_warp_threads_m<WarpShape>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L358)

<a id="rule-79347b86d5f39"></a> `DefaultMmaCore`。线程数 `WarpNumThreadsM` 取 `detail::simt_get_warp_threads_m<WarpShape>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L524)

<a id="rule-8b4ff326f1597"></a> `DefaultMmaCore`。线程数 `WarpNumThreadsM` 取 `detail::simt_get_warp_threads_m<WarpShape>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L689)

<a id="rule-6796c76b3e0da"></a> `DefaultMmaCore`。线程数 `WarpNumThreadsM` 取 `detail::simt_get_warp_threads_m<WarpShape>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1195)

<a id="rule-546902cfbfafa"></a> `DefaultMmaCore`。线程数 `WarpNumThreadsM` 取 `detail::simt_get_warp_threads_m<WarpShape>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1355)

<a id="rule-c2bf45fe99eee"></a> `DefaultMmaCore`。线程数 `WarpNumThreadsM` 取 `detail::simt_get_warp_threads_m<WarpShape>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1514)

<a id="rule-2ba399fc64810"></a> `DefaultMmaCore`。线程数 `WarpNumThreadsM` 取 `detail::simt_get_warp_threads_m<WarpShape>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1674)

<a id="rule-e0ad286e01774"></a> `DefaultMmaCore`。线程数 `WarpNumThreadsM` 取 `detail::simt_get_warp_threads_m<WarpShape>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L196)

<a id="rule-0ddc415ef1a9e"></a> `DefaultMmaCore`。线程数 `WarpNumThreadsM` 取 `detail::simt_get_warp_threads_m<WarpShape>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L358)

<a id="rule-4afa23928b4eb"></a> `DefaultMmaCore`。线程数 `WarpNumThreadsM` 取 `detail::simt_get_warp_threads_m<WarpShape>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L524)

<a id="rule-9363091d41997"></a> `DefaultMmaCore`。线程数 `WarpNumThreadsM` 取 `detail::simt_get_warp_threads_m<WarpShape>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L689)

<a id="rule-fd0fe28013770"></a> `DefaultMmaCore`。线程数 `WarpNumThreadsM` 取 `detail::simt_get_warp_threads_m<WarpShape>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1195)

<a id="rule-d3530655b0d16"></a> `DefaultMmaCore`。线程数 `WarpNumThreadsM` 取 `detail::simt_get_warp_threads_m<WarpShape>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1355)

<a id="rule-e380f1bff7df6"></a> `DefaultMmaCore`。线程数 `WarpNumThreadsM` 取 `detail::simt_get_warp_threads_m<WarpShape>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1514)

<a id="rule-34671efd9ff88"></a> `DefaultMmaCore`。线程数 `WarpNumThreadsM` 取 `detail::simt_get_warp_threads_m<WarpShape>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1674)

<a id="rule-6cabc97959395"></a> `DefaultMmaCore`。线程数 `WarpNumThreadsN` 取 `kWarpSize / WarpNumThreadsM`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L197)

<a id="rule-6d52cd831b2d8"></a> `DefaultMmaCore`。线程数 `WarpNumThreadsN` 取 `kWarpSize / WarpNumThreadsM`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L359)

<a id="rule-c6d6c11d96392"></a> `DefaultMmaCore`。线程数 `WarpNumThreadsN` 取 `kWarpSize / WarpNumThreadsM`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L525)

<a id="rule-de620ab38ca2a"></a> `DefaultMmaCore`。线程数 `WarpNumThreadsN` 取 `kWarpSize / WarpNumThreadsM`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L690)

<a id="rule-fce8ac3f40ea0"></a> `DefaultMmaCore`。线程数 `WarpNumThreadsN` 取 `kWarpSize / WarpNumThreadsM`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1196)

<a id="rule-1dd0faf1aac4b"></a> `DefaultMmaCore`。线程数 `WarpNumThreadsN` 取 `kWarpSize / WarpNumThreadsM`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1356)

<a id="rule-d8b09396da3b1"></a> `DefaultMmaCore`。线程数 `WarpNumThreadsN` 取 `kWarpSize / WarpNumThreadsM`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1515)

<a id="rule-1675e24cae230"></a> `DefaultMmaCore`。线程数 `WarpNumThreadsN` 取 `kWarpSize / WarpNumThreadsM`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1675)

<a id="rule-e1878440b1c9a"></a> `DefaultMmaCore`。线程数 `WarpNumThreadsN` 取 `kWarpSize / WarpNumThreadsM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L197)

<a id="rule-b3a67f0a48753"></a> `DefaultMmaCore`。线程数 `WarpNumThreadsN` 取 `kWarpSize / WarpNumThreadsM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L359)

<a id="rule-f6b22527a3c65"></a> `DefaultMmaCore`。线程数 `WarpNumThreadsN` 取 `kWarpSize / WarpNumThreadsM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L525)

<a id="rule-48e8dc688f618"></a> `DefaultMmaCore`。线程数 `WarpNumThreadsN` 取 `kWarpSize / WarpNumThreadsM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L690)

<a id="rule-88fbe2bb9cd61"></a> `DefaultMmaCore`。线程数 `WarpNumThreadsN` 取 `kWarpSize / WarpNumThreadsM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1196)

<a id="rule-18ee36717e0a2"></a> `DefaultMmaCore`。线程数 `WarpNumThreadsN` 取 `kWarpSize / WarpNumThreadsM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1356)

<a id="rule-6afa96d34b45d"></a> `DefaultMmaCore`。线程数 `WarpNumThreadsN` 取 `kWarpSize / WarpNumThreadsM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1515)

<a id="rule-c35b2896844d5"></a> `DefaultMmaCore`。线程数 `WarpNumThreadsN` 取 `kWarpSize / WarpNumThreadsM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1675)

<a id="rule-5b423fa857949"></a> `DefaultMmaCore`。线程数 `WarpNumThreadsN` 取 `kWarpSize / WarpNumThreadsM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L197)

<a id="rule-88802b0a0b1d4"></a> `DefaultMmaCore`。线程数 `WarpNumThreadsN` 取 `kWarpSize / WarpNumThreadsM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L359)

<a id="rule-6187b7cb4359f"></a> `DefaultMmaCore`。线程数 `WarpNumThreadsN` 取 `kWarpSize / WarpNumThreadsM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L525)

<a id="rule-716f8b02addde"></a> `DefaultMmaCore`。线程数 `WarpNumThreadsN` 取 `kWarpSize / WarpNumThreadsM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L690)

<a id="rule-95ec676648f19"></a> `DefaultMmaCore`。线程数 `WarpNumThreadsN` 取 `kWarpSize / WarpNumThreadsM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1196)

<a id="rule-89841e4e88bfa"></a> `DefaultMmaCore`。线程数 `WarpNumThreadsN` 取 `kWarpSize / WarpNumThreadsM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1356)

<a id="rule-dd1c88e1f7fc9"></a> `DefaultMmaCore`。线程数 `WarpNumThreadsN` 取 `kWarpSize / WarpNumThreadsM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1515)

<a id="rule-2b890d6a5522a"></a> `DefaultMmaCore`。线程数 `WarpNumThreadsN` 取 `kWarpSize / WarpNumThreadsM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1675)

<a id="rule-96cfc755c6611"></a> `DefaultMmaCoreWithAccessSize`。坐标布局 `LaneLayout` 取 `ThreadTileM > 4 && ThreadTileN > 4 ? 2 : 1`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_with_access_size.h#L289)

<a id="rule-83f6af8b374c9"></a> `DefaultMmaCoreWithAccessSize`。坐标布局 `LaneLayout` 取 `ThreadTileM > 4 && ThreadTileN > 4 ? 2 : 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_with_access_size.h#L289)

<a id="rule-d6f5e7fdf390d"></a> `DefaultMmaCoreWithAccessSize`。坐标布局 `LaneLayout` 取 `ThreadTileM > 4 && ThreadTileN > 4 ? 2 : 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_with_access_size.h#L289)

<a id="rule-151c3188817cb"></a> `DefaultMmaCoreWithAccessSize`。数量 `numElementsA` 取 `128 / sizeof_bits<ElementA>::value`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_with_access_size.h#L290)

<a id="rule-cba7306d5f74e"></a> `DefaultMmaCoreWithAccessSize`。数量 `numElementsA` 取 `128 / sizeof_bits<ElementA>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_with_access_size.h#L290)

<a id="rule-d16435c636dab"></a> `DefaultMmaCoreWithAccessSize`。数量 `numElementsA` 取 `128 / sizeof_bits<ElementA>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_with_access_size.h#L290)

<a id="rule-eaedc0ab4280a"></a> `DefaultMmaCoreWithAccessSize`。数量 `numElementsB` 取 `128 / sizeof_bits<ElementB>::value`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_with_access_size.h#L291)

<a id="rule-258c920ecfdd9"></a> `DefaultMmaCoreWithAccessSize`。数量 `numElementsB` 取 `128 / sizeof_bits<ElementB>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_with_access_size.h#L291)

<a id="rule-e471ca9591c46"></a> `DefaultMmaCoreWithAccessSize`。数量 `numElementsB` 取 `128 / sizeof_bits<ElementB>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_with_access_size.h#L291)

<a id="rule-0d61ebbd365aa"></a> `DefaultMmaCoreWithAccessSize`。线程布局 `ThreadTileM` 取 `WarpShape::kM / WarpNumThreadsM`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_with_access_size.h#L285)

<a id="rule-66a6979601e5f"></a> `DefaultMmaCoreWithAccessSize`。线程布局 `ThreadTileM` 取 `WarpShape::kM / WarpNumThreadsM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_with_access_size.h#L285)

<a id="rule-ed2ddd80b5759"></a> `DefaultMmaCoreWithAccessSize`。线程布局 `ThreadTileM` 取 `WarpShape::kM / WarpNumThreadsM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_with_access_size.h#L285)

<a id="rule-886e38a0fbf2f"></a> `DefaultMmaCoreWithAccessSize`。线程布局 `ThreadTileN` 取 `WarpShape::kN / WarpNumThreadsN`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_with_access_size.h#L286)

<a id="rule-de8077bdbed0d"></a> `DefaultMmaCoreWithAccessSize`。线程布局 `ThreadTileN` 取 `WarpShape::kN / WarpNumThreadsN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_with_access_size.h#L286)

<a id="rule-45a0ba89517ef"></a> `DefaultMmaCoreWithAccessSize`。线程布局 `ThreadTileN` 取 `WarpShape::kN / WarpNumThreadsN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_with_access_size.h#L286)

<a id="rule-3f9f480d57729"></a> `DefaultMmaCoreWithAccessSize`。线程数 `WarpNumThreadsM` 取 `detail::simt_get_warp_threads_m<WarpShape>()`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_with_access_size.h#L283)

<a id="rule-59fe5044520f8"></a> `DefaultMmaCoreWithAccessSize`。线程数 `WarpNumThreadsM` 取 `detail::simt_get_warp_threads_m<WarpShape>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_with_access_size.h#L283)

<a id="rule-34174384239dd"></a> `DefaultMmaCoreWithAccessSize`。线程数 `WarpNumThreadsM` 取 `detail::simt_get_warp_threads_m<WarpShape>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_with_access_size.h#L283)

<a id="rule-1696926805165"></a> `DefaultMmaCoreWithAccessSize`。线程数 `WarpNumThreadsN` 取 `kWarpSize / WarpNumThreadsM`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_with_access_size.h#L284)

<a id="rule-bc2ff4e9a9f8a"></a> `DefaultMmaCoreWithAccessSize`。线程数 `WarpNumThreadsN` 取 `kWarpSize / WarpNumThreadsM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_with_access_size.h#L284)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
