# PORTABLE · 专用类型的来源

固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。

<a id="read-42bc90bab98d43"></a> `ElementsPerAccessA = 1`。元素或操作数表示 `ElementsPerAccessA` 在此特化采用 `1`。 [default_fpA_intB_traits.h 第 45 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/default_fpA_intB_traits.h#L45)

<a id="read-13d9e3abf93292"></a> `ElementsPerAccessB = 1`。元素或操作数表示 `ElementsPerAccessB` 在此特化采用 `1`。 [default_fpA_intB_traits.h 第 46 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/default_fpA_intB_traits.h#L46)

<a id="read-84554b35a986f4"></a> `ElementsPerAccessC = 1`。元素或操作数表示 `ElementsPerAccessC` 在此特化采用 `1`。 [default_fpA_intB_traits.h 第 47 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/default_fpA_intB_traits.h#L47)

<a id="read-6e083c62297b88"></a> `Schedule = KernelImplicitTmaWarpSpecializedSm100`。任务分发或静态调度 `Schedule` 在此特化采用 `KernelImplicitTmaWarpSpecializedSm100`。 [dispatch_policy.hpp 第 112 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/dispatch_policy.hpp#L112)

<a id="read-c6c93a661942cd"></a> `Schedule = KernelMultistage`。任务分发或静态调度 `Schedule` 在此特化采用 `KernelMultistage`。 [dispatch_policy.hpp 第 175 行等 4 处](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L175)

<a id="read-e9638bee552527"></a> `Schedule = KernelMultistage`。任务分发或静态调度 `Schedule` 在此特化采用 `KernelMultistage`。 [dispatch_policy.hpp 第 175 行等 4 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L175)

<a id="read-7fe959aa3b3282"></a> `Schedule = KernelMultistage`。任务分发或静态调度 `Schedule` 在此特化采用 `KernelMultistage`。 [dispatch_policy.hpp 第 175 行等 4 处](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/dispatch_policy.hpp#L175)

<a id="read-f904da8cc8b0d4"></a> `Schedule = KernelMultistage`。任务分发或静态调度 `Schedule` 在此特化采用 `KernelMultistage`。 [dispatch_policy.hpp 第 175 行等 4 处](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L175)

<a id="read-ac1000b3e92517"></a> `Schedule = KernelMultistage`。任务分发或静态调度 `Schedule` 在此特化采用 `KernelMultistage`。 [dispatch_policy.hpp 第 175 行等 4 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/dispatch_policy.hpp#L175)

<a id="read-f70bd56081bae8"></a> `Schedule = KernelMultistage`。任务分发或静态调度 `Schedule` 在此特化采用 `KernelMultistage`。 [dispatch_policy.hpp 第 92 行等 4 处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L92)

<a id="read-471832baf9a7c4"></a> `Schedule = KernelMultistage`。任务分发或静态调度 `Schedule` 在此特化采用 `KernelMultistage`。 [dispatch_policy.hpp 第 175 行等 4 处](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L175)

<a id="read-a1243e1e18b139"></a> `Schedule = KernelPtrArrayMultistage`。任务分发或静态调度 `Schedule` 在此特化采用 `KernelPtrArrayMultistage`。 [dispatch_policy.hpp 第 215 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L215)

<a id="read-58c47f49481eab"></a> `Schedule = KernelPtrArrayMultistage`。任务分发或静态调度 `Schedule` 在此特化采用 `KernelPtrArrayMultistage`。 [dispatch_policy.hpp 第 215 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L215)

<a id="read-3d1a29b848307f"></a> `Schedule = KernelPtrArrayMultistage`。任务分发或静态调度 `Schedule` 在此特化采用 `KernelPtrArrayMultistage`。 [dispatch_policy.hpp 第 215 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/dispatch_policy.hpp#L215)

<a id="read-51fd507a21aa4b"></a> `Schedule = KernelPtrArrayMultistage`。任务分发或静态调度 `Schedule` 在此特化采用 `KernelPtrArrayMultistage`。 [dispatch_policy.hpp 第 215 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L215)

<a id="read-75304fbf2eff5e"></a> `Schedule = KernelPtrArrayMultistage`。任务分发或静态调度 `Schedule` 在此特化采用 `KernelPtrArrayMultistage`。 [dispatch_policy.hpp 第 215 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/dispatch_policy.hpp#L215)

<a id="read-9d0f68a9b83d27"></a> `Schedule = KernelPtrArrayMultistage`。任务分发或静态调度 `Schedule` 在此特化采用 `KernelPtrArrayMultistage`。 [dispatch_policy.hpp 第 215 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L215)

<a id="read-933f4c60199005"></a> `Schedule = KernelSchedule`。任务分发或静态调度 `Schedule` 在此特化采用 `KernelSchedule`。 [dispatch_policy.hpp 第 229 行等 8 处](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L229)

<a id="read-bde447fe4883f0"></a> `Schedule = KernelSchedule`。任务分发或静态调度 `Schedule` 在此特化采用 `KernelSchedule`。 [dispatch_policy.hpp 第 78 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/dispatch_policy.hpp#L78)

<a id="read-2873e58acd5ca7"></a> `Schedule = KernelSchedule`。任务分发或静态调度 `Schedule` 在此特化采用 `KernelSchedule`。 [dispatch_policy.hpp 第 229 行等 8 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L229)

<a id="read-88b41225ff473b"></a> `Schedule = KernelSchedule`。任务分发或静态调度 `Schedule` 在此特化采用 `KernelSchedule`。 [dispatch_policy.hpp 第 229 行等 8 处](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/dispatch_policy.hpp#L229)

<a id="read-d1a0b2736f1b1c"></a> `Schedule = KernelSchedule`。任务分发或静态调度 `Schedule` 在此特化采用 `KernelSchedule`。 [dispatch_policy.hpp 第 78 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/dispatch_policy.hpp#L78)

<a id="read-5eca179912c516"></a> `Schedule = KernelSchedule`。任务分发或静态调度 `Schedule` 在此特化采用 `KernelSchedule`。 [dispatch_policy.hpp 第 229 行等 8 处](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L229)

<a id="read-26e8a41e9ee9e0"></a> `Schedule = KernelSchedule`。任务分发或静态调度 `Schedule` 在此特化采用 `KernelSchedule`。 [dispatch_policy.hpp 第 229 行等 8 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/dispatch_policy.hpp#L229)

<a id="read-03ceb917735d57"></a> `Schedule = KernelSchedule`。任务分发或静态调度 `Schedule` 在此特化采用 `KernelSchedule`。 [dispatch_policy.hpp 第 78 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/dispatch_policy.hpp#L78)

<a id="read-e08f19f9eddbc0"></a> `Schedule = KernelSchedule`。任务分发或静态调度 `Schedule` 在此特化采用 `KernelSchedule`。 [dispatch_policy.hpp 第 132 行等 6 处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L132)

<a id="read-72ea2df5c688f2"></a> `Schedule = KernelSchedule`。任务分发或静态调度 `Schedule` 在此特化采用 `KernelSchedule`。 [dispatch_policy.hpp 第 78 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/dispatch_policy.hpp#L78)

<a id="read-b686d007dcd1ce"></a> `Schedule = KernelSchedule`。任务分发或静态调度 `Schedule` 在此特化采用 `KernelSchedule`。 [dispatch_policy.hpp 第 229 行等 8 处](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L229)

<a id="read-8559a79b417303"></a> `Schedule = KernelSchedule_`。任务分发或静态调度 `Schedule` 在此特化采用 `KernelSchedule_`。 [dispatch_policy.hpp 第 1433 行等 6 处](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L1433)

<a id="read-80325ba3237cd1"></a> `Schedule = KernelSchedule_`。任务分发或静态调度 `Schedule` 在此特化采用 `KernelSchedule_`。 [dispatch_policy.hpp 第 1297 行等 6 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L1297)

<a id="read-b88627165d78ab"></a> `Schedule = KernelSchedule_`。任务分发或静态调度 `Schedule` 在此特化采用 `KernelSchedule_`。 [dispatch_policy.hpp 第 1455 行等 6 处](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/dispatch_policy.hpp#L1455)

<a id="read-0f266dbe2a1eeb"></a> `Schedule = KernelSchedule_`。任务分发或静态调度 `Schedule` 在此特化采用 `KernelSchedule_`。 [dispatch_policy.hpp 第 1326 行等 6 处](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L1326)

<a id="read-16ba26269fa53f"></a> `Schedule = KernelSchedule_`。任务分发或静态调度 `Schedule` 在此特化采用 `KernelSchedule_`。 [dispatch_policy.hpp 第 1457 行等 6 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/dispatch_policy.hpp#L1457)

<a id="read-5163b9bd2f259c"></a> `Schedule = KernelSchedule_`。任务分发或静态调度 `Schedule` 在此特化采用 `KernelSchedule_`。 [dispatch_policy.hpp 第 1326 行等 6 处](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L1326)

<a id="read-c9b1145f1d494c"></a> `Schedule = KernelTma`。任务分发或静态调度 `Schedule` 在此特化采用 `KernelTma`。 [dispatch_policy.hpp 第 256 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L256)

<a id="read-e78ca019a22078"></a> `Schedule = KernelTma`。任务分发或静态调度 `Schedule` 在此特化采用 `KernelTma`。 [dispatch_policy.hpp 第 256 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L256)

<a id="read-6959aeb5d91e55"></a> `Schedule = KernelTma`。任务分发或静态调度 `Schedule` 在此特化采用 `KernelTma`。 [dispatch_policy.hpp 第 256 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/dispatch_policy.hpp#L256)

<a id="read-69545b70e471bc"></a> `Schedule = KernelTma`。任务分发或静态调度 `Schedule` 在此特化采用 `KernelTma`。 [dispatch_policy.hpp 第 256 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L256)

<a id="read-14d16a62dc4345"></a> `Schedule = KernelTma`。任务分发或静态调度 `Schedule` 在此特化采用 `KernelTma`。 [dispatch_policy.hpp 第 256 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/dispatch_policy.hpp#L256)

<a id="read-183c4d79111700"></a> `Schedule = KernelTma`。任务分发或静态调度 `Schedule` 在此特化采用 `KernelTma`。 [dispatch_policy.hpp 第 159 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L159)

<a id="read-1824bfdb8bd932"></a> `Schedule = KernelTma`。任务分发或静态调度 `Schedule` 在此特化采用 `KernelTma`。 [dispatch_policy.hpp 第 256 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L256)

[返回PORTABLE 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)
