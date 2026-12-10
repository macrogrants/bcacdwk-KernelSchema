# SM80 · 内核配置如何取值（2）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-1672030d08dd5"></a> `DefaultMmaCore`。数量 `numElementsB` 取 `128 / sizeof_bits<ElementB>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2214)

<a id="rule-5599d9aabeecf"></a> `DefaultMmaCore`。数量 `numElementsB` 取 `128 / sizeof_bits<ElementB>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2371)

<a id="rule-607785473a5d8"></a> `DefaultMmaCore`。数量 `numElementsB` 取 `128 / sizeof_bits<ElementB>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2528)

<a id="rule-9321bac80e137"></a> `DefaultMmaCore`。数量 `numElementsB` 取 `128 / sizeof_bits<ElementB>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2059)

<a id="rule-dff31eebabf86"></a> `DefaultMmaCore`。数量 `numElementsB` 取 `128 / sizeof_bits<ElementB>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2214)

<a id="rule-a0955cdcb3f44"></a> `DefaultMmaCore`。数量 `numElementsB` 取 `128 / sizeof_bits<ElementB>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2371)

<a id="rule-048997705180e"></a> `DefaultMmaCore`。数量 `numElementsB` 取 `128 / sizeof_bits<ElementB>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2528)

<a id="rule-a261ecc565f0b"></a> `DefaultMmaCore`。数量 `numElementsB` 取 `128 / sizeof_bits<ElementB>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2059)

<a id="rule-5a7b16bc15686"></a> `DefaultMmaCore`。数量 `numElementsB` 取 `128 / sizeof_bits<ElementB>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2214)

<a id="rule-18966a0c367eb"></a> `DefaultMmaCore`。数量 `numElementsB` 取 `128 / sizeof_bits<ElementB>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2371)

<a id="rule-09200b013a040"></a> `DefaultMmaCore`。数量 `numElementsB` 取 `128 / sizeof_bits<ElementB>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2528)

<a id="rule-d42eb8528abe5"></a> `DefaultMmaCore`。线程布局 `ThreadTileM` 取 `WarpShape::kM / WarpNumThreadsM`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2020)

<a id="rule-fe82fc1e0f28b"></a> `DefaultMmaCore`。线程布局 `ThreadTileM` 取 `WarpShape::kM / WarpNumThreadsM`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2175)

<a id="rule-6ce7959d287ec"></a> `DefaultMmaCore`。线程布局 `ThreadTileM` 取 `WarpShape::kM / WarpNumThreadsM`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2332)

<a id="rule-9ea8608ea8be8"></a> `DefaultMmaCore`。线程布局 `ThreadTileM` 取 `WarpShape::kM / WarpNumThreadsM`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2489)

<a id="rule-aa0fc85a5f304"></a> `DefaultMmaCore`。线程布局 `ThreadTileM` 取 `WarpShape::kM / WarpNumThreadsM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2056)

<a id="rule-62e3dce5e0e66"></a> `DefaultMmaCore`。线程布局 `ThreadTileM` 取 `WarpShape::kM / WarpNumThreadsM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2211)

<a id="rule-48aee72b68cdb"></a> `DefaultMmaCore`。线程布局 `ThreadTileM` 取 `WarpShape::kM / WarpNumThreadsM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2368)

<a id="rule-33b799c3d0a95"></a> `DefaultMmaCore`。线程布局 `ThreadTileM` 取 `WarpShape::kM / WarpNumThreadsM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2525)

<a id="rule-4a9b586305648"></a> `DefaultMmaCore`。线程布局 `ThreadTileM` 取 `WarpShape::kM / WarpNumThreadsM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2055)

<a id="rule-4eb7ab5fbfb11"></a> `DefaultMmaCore`。线程布局 `ThreadTileM` 取 `WarpShape::kM / WarpNumThreadsM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2210)

<a id="rule-37dfd8a55f94a"></a> `DefaultMmaCore`。线程布局 `ThreadTileM` 取 `WarpShape::kM / WarpNumThreadsM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2367)

<a id="rule-05b6f411f96dc"></a> `DefaultMmaCore`。线程布局 `ThreadTileM` 取 `WarpShape::kM / WarpNumThreadsM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2524)

<a id="rule-61bc5a6de4284"></a> `DefaultMmaCore`。线程布局 `ThreadTileM` 取 `WarpShape::kM / WarpNumThreadsM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2055)

<a id="rule-c5dd3a033a61b"></a> `DefaultMmaCore`。线程布局 `ThreadTileM` 取 `WarpShape::kM / WarpNumThreadsM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2210)

<a id="rule-861dd92e14294"></a> `DefaultMmaCore`。线程布局 `ThreadTileM` 取 `WarpShape::kM / WarpNumThreadsM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2367)

<a id="rule-2ee644e54aecd"></a> `DefaultMmaCore`。线程布局 `ThreadTileM` 取 `WarpShape::kM / WarpNumThreadsM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2524)

<a id="rule-770f6ef13ee7f"></a> `DefaultMmaCore`。线程布局 `ThreadTileM` 取 `WarpShape::kM / WarpNumThreadsM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2055)

<a id="rule-9b78a06212e4f"></a> `DefaultMmaCore`。线程布局 `ThreadTileM` 取 `WarpShape::kM / WarpNumThreadsM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2210)

<a id="rule-446f4e50787c9"></a> `DefaultMmaCore`。线程布局 `ThreadTileM` 取 `WarpShape::kM / WarpNumThreadsM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2367)

<a id="rule-7df625582eaf5"></a> `DefaultMmaCore`。线程布局 `ThreadTileM` 取 `WarpShape::kM / WarpNumThreadsM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2524)

<a id="rule-009e736839d88"></a> `DefaultMmaCore`。线程布局 `ThreadTileN` 取 `WarpShape::kN / WarpNumThreadsN`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2021)

<a id="rule-e5f881843182d"></a> `DefaultMmaCore`。线程布局 `ThreadTileN` 取 `WarpShape::kN / WarpNumThreadsN`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2176)

<a id="rule-5961d2e57a82c"></a> `DefaultMmaCore`。线程布局 `ThreadTileN` 取 `WarpShape::kN / WarpNumThreadsN`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2333)

<a id="rule-032fc9f20126c"></a> `DefaultMmaCore`。线程布局 `ThreadTileN` 取 `WarpShape::kN / WarpNumThreadsN`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2490)

<a id="rule-5fbc48dfc86c7"></a> `DefaultMmaCore`。线程布局 `ThreadTileN` 取 `WarpShape::kN / WarpNumThreadsN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2057)

<a id="rule-0c0d2b68b1228"></a> `DefaultMmaCore`。线程布局 `ThreadTileN` 取 `WarpShape::kN / WarpNumThreadsN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2212)

<a id="rule-6fc1632f2d3e2"></a> `DefaultMmaCore`。线程布局 `ThreadTileN` 取 `WarpShape::kN / WarpNumThreadsN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2369)

<a id="rule-34e0a639d829e"></a> `DefaultMmaCore`。线程布局 `ThreadTileN` 取 `WarpShape::kN / WarpNumThreadsN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2526)

<a id="rule-c3bbb5260ba2e"></a> `DefaultMmaCore`。线程布局 `ThreadTileN` 取 `WarpShape::kN / WarpNumThreadsN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2056)

<a id="rule-cffa9b05acfcb"></a> `DefaultMmaCore`。线程布局 `ThreadTileN` 取 `WarpShape::kN / WarpNumThreadsN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2211)

<a id="rule-7fc45e6af6aa0"></a> `DefaultMmaCore`。线程布局 `ThreadTileN` 取 `WarpShape::kN / WarpNumThreadsN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2368)

<a id="rule-7f8464e117177"></a> `DefaultMmaCore`。线程布局 `ThreadTileN` 取 `WarpShape::kN / WarpNumThreadsN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2525)

<a id="rule-51bea29d786c8"></a> `DefaultMmaCore`。线程布局 `ThreadTileN` 取 `WarpShape::kN / WarpNumThreadsN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2056)

<a id="rule-9f92f2ef15425"></a> `DefaultMmaCore`。线程布局 `ThreadTileN` 取 `WarpShape::kN / WarpNumThreadsN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2211)

<a id="rule-2799ff14625ab"></a> `DefaultMmaCore`。线程布局 `ThreadTileN` 取 `WarpShape::kN / WarpNumThreadsN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2368)

<a id="rule-d20b4e3088856"></a> `DefaultMmaCore`。线程布局 `ThreadTileN` 取 `WarpShape::kN / WarpNumThreadsN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2525)

<a id="rule-b6606c1c4bbd6"></a> `DefaultMmaCore`。线程布局 `ThreadTileN` 取 `WarpShape::kN / WarpNumThreadsN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2056)

<a id="rule-af74ba942e2b1"></a> `DefaultMmaCore`。线程布局 `ThreadTileN` 取 `WarpShape::kN / WarpNumThreadsN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2211)

<a id="rule-3012e826917c3"></a> `DefaultMmaCore`。线程布局 `ThreadTileN` 取 `WarpShape::kN / WarpNumThreadsN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2368)

<a id="rule-e8087ba11ef6a"></a> `DefaultMmaCore`。线程布局 `ThreadTileN` 取 `WarpShape::kN / WarpNumThreadsN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2525)

<a id="rule-eb7ea53274b83"></a> `DefaultMmaCore`。线程数 `WarpNumThreadsM` 取 `4`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2016)

<a id="rule-1984d2f755702"></a> `DefaultMmaCore`。线程数 `WarpNumThreadsM` 取 `4`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2171)

<a id="rule-eb8e31ba93bd1"></a> `DefaultMmaCore`。线程数 `WarpNumThreadsM` 取 `4`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2328)

<a id="rule-39254192eec31"></a> `DefaultMmaCore`。线程数 `WarpNumThreadsM` 取 `4`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2485)

<a id="rule-e031389502bf6"></a> `DefaultMmaCore`。线程数 `WarpNumThreadsM` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2052)

<a id="rule-a42a5e1854e46"></a> `DefaultMmaCore`。线程数 `WarpNumThreadsM` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2207)

<a id="rule-4fdbf6c62d618"></a> `DefaultMmaCore`。线程数 `WarpNumThreadsM` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2364)

<a id="rule-0cd9c9a647d4a"></a> `DefaultMmaCore`。线程数 `WarpNumThreadsM` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2521)

<a id="rule-b4d9f74b934b9"></a> `DefaultMmaCore`。线程数 `WarpNumThreadsM` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2051)

<a id="rule-56d622d004115"></a> `DefaultMmaCore`。线程数 `WarpNumThreadsM` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2206)

<a id="rule-f4ac75dcbc2d5"></a> `DefaultMmaCore`。线程数 `WarpNumThreadsM` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2363)

<a id="rule-b2ccd67484299"></a> `DefaultMmaCore`。线程数 `WarpNumThreadsM` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2520)

<a id="rule-19d19a4a2f290"></a> `DefaultMmaCore`。线程数 `WarpNumThreadsM` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2051)

<a id="rule-4560a838eb314"></a> `DefaultMmaCore`。线程数 `WarpNumThreadsM` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2206)

<a id="rule-e27bba03dbd96"></a> `DefaultMmaCore`。线程数 `WarpNumThreadsM` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2363)

<a id="rule-cf538ddd0b4c8"></a> `DefaultMmaCore`。线程数 `WarpNumThreadsM` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2520)

<a id="rule-f1268d2e0fd69"></a> `DefaultMmaCore`。线程数 `WarpNumThreadsM` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2051)

<a id="rule-2ff4e7600861c"></a> `DefaultMmaCore`。线程数 `WarpNumThreadsM` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2206)

<a id="rule-613697f559883"></a> `DefaultMmaCore`。线程数 `WarpNumThreadsM` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2363)

<a id="rule-66748af7f8cc3"></a> `DefaultMmaCore`。线程数 `WarpNumThreadsM` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2520)

<a id="rule-92766b7f1a547"></a> `DefaultMmaCore`。线程数 `WarpNumThreadsN` 取 `8`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2017)

<a id="rule-52f1faa7127db"></a> `DefaultMmaCore`。线程数 `WarpNumThreadsN` 取 `8`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2172)

<a id="rule-b456e0ffe591f"></a> `DefaultMmaCore`。线程数 `WarpNumThreadsN` 取 `8`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2329)

<a id="rule-934c5f7fea016"></a> `DefaultMmaCore`。线程数 `WarpNumThreadsN` 取 `8`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2486)

<a id="rule-08b91c0eb84f4"></a> `DefaultMmaCore`。线程数 `WarpNumThreadsN` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2053)

<a id="rule-dd15772c1422c"></a> `DefaultMmaCore`。线程数 `WarpNumThreadsN` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2208)

<a id="rule-f976e88fc4d78"></a> `DefaultMmaCore`。线程数 `WarpNumThreadsN` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2365)

<a id="rule-db2fa70e31097"></a> `DefaultMmaCore`。线程数 `WarpNumThreadsN` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2522)

<a id="rule-8a1c06ad10a5d"></a> `DefaultMmaCore`。线程数 `WarpNumThreadsN` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2052)

<a id="rule-24ef41ac558c5"></a> `DefaultMmaCore`。线程数 `WarpNumThreadsN` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2207)

<a id="rule-a45875a9df7e6"></a> `DefaultMmaCore`。线程数 `WarpNumThreadsN` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2364)

<a id="rule-06e9f5aae4de6"></a> `DefaultMmaCore`。线程数 `WarpNumThreadsN` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2521)

<a id="rule-bf83e70d9bde4"></a> `DefaultMmaCore`。线程数 `WarpNumThreadsN` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2052)

<a id="rule-9befc7dc8668d"></a> `DefaultMmaCore`。线程数 `WarpNumThreadsN` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2207)

<a id="rule-596b31e69d743"></a> `DefaultMmaCore`。线程数 `WarpNumThreadsN` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2364)

<a id="rule-ee5432ebb09ee"></a> `DefaultMmaCore`。线程数 `WarpNumThreadsN` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2521)

<a id="rule-577af187b81c3"></a> `DefaultMmaCore`。线程数 `WarpNumThreadsN` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2052)

<a id="rule-4ceb9834793b2"></a> `DefaultMmaCore`。线程数 `WarpNumThreadsN` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2207)

<a id="rule-5b6d245324bf7"></a> `DefaultMmaCore`。线程数 `WarpNumThreadsN` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2364)

<a id="rule-aa5ca612bd88d"></a> `DefaultMmaCore`。线程数 `WarpNumThreadsN` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2521)

<a id="rule-8d75461f7c43e"></a> `DefaultMultistageMmaComplexCore`。坐标布局 `LaneLayout` 取 `ThreadTileM > 4 && ThreadTileN > 4 ? 2 : 1`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1253)

<a id="rule-e93832dd01241"></a> `DefaultMultistageMmaComplexCore`。坐标布局 `LaneLayout` 取 `ThreadTileM > 4 && ThreadTileN > 4 ? 2 : 1`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1420)

<a id="rule-e70e2767a9fac"></a> `DefaultMultistageMmaComplexCore`。坐标布局 `LaneLayout` 取 `ThreadTileM > 4 && ThreadTileN > 4 ? 2 : 1`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1593)

<a id="rule-e802b329a4607"></a> `DefaultMultistageMmaComplexCore`。坐标布局 `LaneLayout` 取 `ThreadTileM > 4 && ThreadTileN > 4 ? 2 : 1`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1763)

<a id="rule-37f480750173e"></a> `DefaultMultistageMmaComplexCore`。坐标布局 `LaneLayout` 取 `ThreadTileM > 4 && ThreadTileN > 4 ? 2 : 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1253)

<a id="rule-9585e3211a588"></a> `DefaultMultistageMmaComplexCore`。坐标布局 `LaneLayout` 取 `ThreadTileM > 4 && ThreadTileN > 4 ? 2 : 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1420)

<a id="rule-3d8470dcc669f"></a> `DefaultMultistageMmaComplexCore`。坐标布局 `LaneLayout` 取 `ThreadTileM > 4 && ThreadTileN > 4 ? 2 : 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1593)

<a id="rule-b53f9301aeef8"></a> `DefaultMultistageMmaComplexCore`。坐标布局 `LaneLayout` 取 `ThreadTileM > 4 && ThreadTileN > 4 ? 2 : 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1763)

<a id="rule-7e97df301c740"></a> `DefaultMultistageMmaComplexCore`。坐标布局 `LaneLayout` 取 `ThreadTileM > 4 && ThreadTileN > 4 ? 2 : 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1253)

[返回SM80 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-4df04178c)
