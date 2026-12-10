# SM100 attention · 编译时的形状与类型条件（2）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## sm100_fmha_mla_tma_warpspecialized · `Sm100FmhaMlaKernelTmaWarpspecialized`

<a id="gate-0333039a41cbda75"></a> `static_cast<int>(TmemAllocation::kTotal)` 最大为 `TmemAllocator::Sm100TmemCapacityColumns`。 [cutlass@147f5673 第 223 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L223)

<a id="gate-99133290bdddaa08"></a> `static_cast<int>(TmemAllocation::kTotal)` 最大为 `TmemAllocator::Sm100TmemCapacityColumns`。 [cutlass@71275920 第 223 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L223)

<a id="gate-fa306b9f49c4661d"></a> `TransposeTensorStride`、`typename CollectiveMmaPV::StrideB` 必须满足“类型相同”。 [KernelWiki@2777d18f 第 137 行](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flashmla/full/sm100_fmha_mla_tma_warpspecialized.hpp#L137)

<a id="gate-09a4bacab9bfd29d"></a> `TransposeTensorStride`、`typename CollectiveMmaPV::StrideB` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 147 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L147)

<a id="gate-6972c8f35282adb4"></a> `TransposeTensorStride`、`typename CollectiveMmaPV::StrideB` 必须满足“类型相同”。 [flashinfer@0cb2bc9b 第 137 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L137)

<a id="gate-15054555680ed9ec"></a> `TransposeTensorStride`、`typename CollectiveMmaPV::StrideB` 必须满足“类型相同”。 [cutlass@147f5673 第 147 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L147)

<a id="gate-18b4407051a87d0f"></a> `TransposeTensorStride`、`typename CollectiveMmaPV::StrideB` 必须满足“类型相同”。 [cutlass@71275920 第 147 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L147)

<a id="gate-13277668bfa5a4eb"></a> `typename CollectiveMmaQK::AtomThrShapeMNK{}` 必须等于 `typename CollectiveMmaPV::AtomThrShapeMNK{}`。 [KernelWiki@2777d18f 第 142 行](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flashmla/full/sm100_fmha_mla_tma_warpspecialized.hpp#L142)

<a id="gate-bd50e48321f46b70"></a> `typename CollectiveMmaQK::AtomThrShapeMNK{}` 必须等于 `typename CollectiveMmaPV::AtomThrShapeMNK{}`。 [cutlass@e8ecfad7 第 152 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L152)

<a id="gate-2dc392cca846f90a"></a> `typename CollectiveMmaQK::AtomThrShapeMNK{}` 必须等于 `typename CollectiveMmaPV::AtomThrShapeMNK{}`。 [flashinfer@0cb2bc9b 第 142 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L142)

<a id="gate-e76bb88028389fa2"></a> `typename CollectiveMmaQK::AtomThrShapeMNK{}` 必须等于 `typename CollectiveMmaPV::AtomThrShapeMNK{}`。 [cutlass@147f5673 第 152 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L152)

<a id="gate-ec8590777441d78a"></a> `typename CollectiveMmaQK::AtomThrShapeMNK{}` 必须等于 `typename CollectiveMmaPV::AtomThrShapeMNK{}`。 [cutlass@71275920 第 152 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L152)

## sm100_fmha_mla_tma_warpspecialized · `Sm100FmhaMlaKernelTmaWarpspecialized::epilogue`

<a id="gate-2fe195951dfe690c"></a> `shape<1>(tOtO)` 必须等于 `_1{}`。 [KernelWiki@2777d18f 第 1703 行](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flashmla/full/sm100_fmha_mla_tma_warpspecialized.hpp#L1703)

<a id="gate-6919b3c21b5e24bf"></a> `shape<1>(tOtO)` 必须等于 `_1{}`。 [cutlass@e8ecfad7 第 1837 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1837)

<a id="gate-0fd413aa689a4e07"></a> `shape<1>(tOtO)` 必须等于 `_1{}`。 [flashinfer@0cb2bc9b 第 1703 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1703)

<a id="gate-3992bf4a3cee9022"></a> `shape<1>(tOtO)` 必须等于 `_1{}`。 [cutlass@147f5673 第 1836 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1836)

<a id="gate-fcdf156127b95905"></a> `shape<1>(tOtO)` 必须等于 `_1{}`。 [cutlass@71275920 第 1836 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1836)

<a id="gate-97c65af211b07d15"></a> `shape<2>(tOtO)` 必须等于 `_1{}`。 [KernelWiki@2777d18f 第 1704 行](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flashmla/full/sm100_fmha_mla_tma_warpspecialized.hpp#L1704)

<a id="gate-556f0bdfc9893dfc"></a> `shape<2>(tOtO)` 必须等于 `_1{}`。 [cutlass@e8ecfad7 第 1838 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1838)

<a id="gate-55123108c5047367"></a> `shape<2>(tOtO)` 必须等于 `_1{}`。 [flashinfer@0cb2bc9b 第 1704 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1704)

<a id="gate-8acae43893212494"></a> `shape<2>(tOtO)` 必须等于 `_1{}`。 [cutlass@147f5673 第 1837 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1837)

<a id="gate-81c1f9de3b77dd5d"></a> `shape<2>(tOtO)` 必须等于 `_1{}`。 [cutlass@71275920 第 1837 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1837)

## sm100_fmha_mla_tma_warpspecialized · `Sm100FmhaMlaKernelTmaWarpspecialized::epilogue_reduction`

<a id="gate-d1adecfba13c29af"></a> `shape<1>(tOtO)` 必须等于 `_1{}`。 [cutlass@e8ecfad7 第 2024 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L2024)

<a id="gate-6e8c66ba5b5ee2a4"></a> `shape<1>(tOtO)` 必须等于 `_1{}`。 [cutlass@147f5673 第 2023 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L2023)

<a id="gate-426f315eb2dc6c68"></a> `shape<1>(tOtO)` 必须等于 `_1{}`。 [cutlass@71275920 第 2023 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L2023)

<a id="gate-bf2bd66bdc27c53a"></a> `shape<2>(tOtO)` 必须等于 `_1{}`。 [cutlass@e8ecfad7 第 2025 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L2025)

<a id="gate-78c0e75c4e5d7b6a"></a> `shape<2>(tOtO)` 必须等于 `_1{}`。 [cutlass@147f5673 第 2024 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L2024)

<a id="gate-ca8ee1540d5f3306"></a> `shape<2>(tOtO)` 必须等于 `_1{}`。 [cutlass@71275920 第 2024 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L2024)

## sm100_fmha_mla_tma_warpspecialized · `Sm100FmhaMlaKernelTmaWarpspecialized::rescale`

<a id="gate-29eeb9481e22fc5e"></a> 当 `编译分支 B2B` 生效时，`shape<1>(tOtO)` 必须等于 `_1{}`。 [KernelWiki@2777d18f 第 1652 行](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flashmla/full/sm100_fmha_mla_tma_warpspecialized.hpp#L1652)

<a id="gate-866cc9dfb2723d8d"></a> `shape<1>(tOtO)` 必须等于 `_1{}`。 [cutlass@e8ecfad7 第 1781 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1781)

<a id="gate-2c3751bed8354c7c"></a> 当 `编译分支 B2B` 生效时，`shape<1>(tOtO)` 必须等于 `_1{}`。 [flashinfer@0cb2bc9b 第 1652 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1652)

<a id="gate-bc3529bd7e8ed8e2"></a> `shape<1>(tOtO)` 必须等于 `_1{}`。 [cutlass@147f5673 第 1780 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1780)

<a id="gate-6a234503ed7ad7e4"></a> `shape<1>(tOtO)` 必须等于 `_1{}`。 [cutlass@71275920 第 1780 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1780)

<a id="gate-b40ea2c70e822499"></a> 当 `编译分支 B2B` 生效时，`shape<2>(tOtO)` 必须等于 `_1{}`。 [KernelWiki@2777d18f 第 1653 行](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flashmla/full/sm100_fmha_mla_tma_warpspecialized.hpp#L1653)

<a id="gate-be431a7c81c56d1f"></a> `shape<2>(tOtO)` 必须等于 `_1{}`。 [cutlass@e8ecfad7 第 1782 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1782)

<a id="gate-02418ac1d8d32a8a"></a> 当 `编译分支 B2B` 生效时，`shape<2>(tOtO)` 必须等于 `_1{}`。 [flashinfer@0cb2bc9b 第 1653 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1653)

<a id="gate-c9dd14655d3cf907"></a> `shape<2>(tOtO)` 必须等于 `_1{}`。 [cutlass@147f5673 第 1781 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1781)

<a id="gate-36cfd35e1f8c5fc6"></a> `shape<2>(tOtO)` 必须等于 `_1{}`。 [cutlass@71275920 第 1781 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1781)

## sm100_fmha_mla_tma_warpspecialized · `Sm100FmhaMlaKernelTmaWarpspecialized::softmax`

<a id="gate-9213ad318de50865"></a> `ElementAcc`、`float` 必须满足“类型相同”。 [KernelWiki@2777d18f 第 1616 行](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flashmla/full/sm100_fmha_mla_tma_warpspecialized.hpp#L1616)

<a id="gate-8c2a9ff89ebf815e"></a> `ElementAcc`、`float` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 1742 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1742)

<a id="gate-696659083a82d2a2"></a> `ElementAcc`、`float` 必须满足“类型相同”。 [flashinfer@0cb2bc9b 第 1616 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1616)

<a id="gate-3037dd79ca894373"></a> `ElementAcc`、`float` 必须满足“类型相同”。 [cutlass@147f5673 第 1741 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1741)

<a id="gate-e936c7a04c3f2be7"></a> `ElementAcc`、`float` 必须满足“类型相同”。 [cutlass@71275920 第 1741 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1741)

<a id="gate-38e3b5b5150cff06"></a> `shape<1>(tStS)` 必须等于 `_1{}`。 [KernelWiki@2777d18f 第 1531 行](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flashmla/full/sm100_fmha_mla_tma_warpspecialized.hpp#L1531)

<a id="gate-4317e9edcd37026c"></a> `shape<1>(tStS)` 必须等于 `_1{}`。 [cutlass@e8ecfad7 第 1663 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1663)

<a id="gate-fb9ffff6ee7741c2"></a> `shape<1>(tStS)` 必须等于 `_1{}`。 [flashinfer@0cb2bc9b 第 1531 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1531)

<a id="gate-29dd18a92322bba9"></a> `shape<1>(tStS)` 必须等于 `_1{}`。 [cutlass@147f5673 第 1662 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1662)

<a id="gate-c06447d01e340437"></a> `shape<1>(tStS)` 必须等于 `_1{}`。 [cutlass@71275920 第 1662 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1662)

<a id="gate-82af825a46b18208"></a> `shape<2>(tStS)` 必须等于 `_1{}`。 [KernelWiki@2777d18f 第 1532 行](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flashmla/full/sm100_fmha_mla_tma_warpspecialized.hpp#L1532)

<a id="gate-153478701bbb4e31"></a> `shape<2>(tStS)` 必须等于 `_1{}`。 [cutlass@e8ecfad7 第 1664 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1664)

<a id="gate-2801d76efba07d37"></a> `shape<2>(tStS)` 必须等于 `_1{}`。 [flashinfer@0cb2bc9b 第 1532 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1532)

<a id="gate-a73cae3b5055716a"></a> `shape<2>(tStS)` 必须等于 `_1{}`。 [cutlass@147f5673 第 1663 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1663)

<a id="gate-c17e3676d16bec37"></a> `shape<2>(tStS)` 必须等于 `_1{}`。 [cutlass@71275920 第 1663 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1663)

<a id="gate-8a4aeb33298b711e"></a> `size(tTR_rAcc_float2) % size(sums)` 必须等于 `0`。 [KernelWiki@2777d18f 第 1619 行](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flashmla/full/sm100_fmha_mla_tma_warpspecialized.hpp#L1619)

<a id="gate-e6b2d3cbba06222a"></a> `size(tTR_rAcc_float2) % size(sums)` 必须等于 `0`。 [cutlass@e8ecfad7 第 1745 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1745)

<a id="gate-3c2c5c783beaf767"></a> `size(tTR_rAcc_float2) % size(sums)` 必须等于 `0`。 [flashinfer@0cb2bc9b 第 1619 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1619)

<a id="gate-d71d3fb58db90282"></a> `size(tTR_rAcc_float2) % size(sums)` 必须等于 `0`。 [cutlass@147f5673 第 1744 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1744)

<a id="gate-9fdd71fdf0dc2cb6"></a> `size(tTR_rAcc_float2) % size(sums)` 必须等于 `0`。 [cutlass@71275920 第 1744 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1744)

## sm100_mixed_dtype_blockwise_layout · `Sm100MixedInputBlockwiseScaleConfig::smem_atom_layout_scale`

<a id="gate-8debd6094cf7664f"></a> `CtaShape_MN_K` 必须满足编译期静态形状或布局条件。 [cutlass@71275920 第 69 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/detail/sm100_mixed_dtype_blockwise_layout.hpp#L69)

## sm100_pipeline · `::consumer_release_2x1SM`

<a id="gate-835daac3006e0814"></a> `is_2sm_mma` 必须为真。 [cutlass@71275920 第 276 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/pipeline/sm100_pipeline.hpp#L276)

## sm100_pipeline · `::init_barriers`

<a id="gate-7243ac1871baf2c3"></a> 当 `条件分支 (warp_idx == params.initializing_warp)` 生效时，以下任选一项：（`IsDynamicCluster` 必须为真）；（同时满足：（`cluster_shape 的 mode 0 长度 % atom_thr_shape 的 mode 0 长度` 必须等于 `0`）；（`cluster_shape 的 mode 1 长度 % atom_thr_shape 的 mode 1 长度` 必须等于 `0`））。 [cutlass@71275920 第 355 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/pipeline/sm100_pipeline.hpp#L355)

## sm100_pipeline · `::producer_commit_2x1SM`

<a id="gate-25c96d5fe46ec3b7"></a> `is_2sm_mma` 必须为真。 [cutlass@71275920 第 884 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/pipeline/sm100_pipeline.hpp#L884)

## sm100_pipeline · `PipelineTmaSparseUmmaAsync::producer_try_acquire`

<a id="gate-282d0cc6e9a4b593"></a> 以下任选一项：（`InitBarriers`、`cute::true_type` 必须满足“类型相同”）；（`InitBarriers`、`cute::false_type` 必须满足“类型相同”）。 [cutlass@71275920 第 1229 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/pipeline/sm100_pipeline.hpp#L1229)

<a id="gate-bd61fdebeecb6d73"></a> 以下任选一项：（`InitMasks`、`cute::true_type` 必须满足“类型相同”）；（`InitMasks`、`cute::false_type` 必须满足“类型相同”）。 [cutlass@71275920 第 1234 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/pipeline/sm100_pipeline.hpp#L1234)

## sm100_pipeline · `PipelineTmaTransformAsync`

<a id="gate-19c4c060412aeb6a"></a> 以下任选一项：（`InitBarriers`、`cute::true_type` 必须满足“类型相同”）；（`InitBarriers`、`cute::false_type` 必须满足“类型相同”）。 [cutlass@71275920 第 314 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/pipeline/sm100_pipeline.hpp#L314)

<a id="gate-de36a1cb6519e439"></a> 以下任选一项：（`InitBarriers`、`cute::true_type` 必须满足“类型相同”）；（`InitBarriers`、`cute::false_type` 必须满足“类型相同”）。 [cutlass@71275920 第 332 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/pipeline/sm100_pipeline.hpp#L332)

<a id="gate-78efffa4b2997349"></a> 以下任选一项：（`InitMasks`、`cute::true_type` 必须满足“类型相同”）；（`InitMasks`、`cute::false_type` 必须满足“类型相同”）。 [cutlass@71275920 第 319 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/pipeline/sm100_pipeline.hpp#L319)

<a id="gate-7ebf18cb71f9da5e"></a> 以下任选一项：（`InitMasks`、`cute::true_type` 必须满足“类型相同”）；（`InitMasks`、`cute::false_type` 必须满足“类型相同”）。 [cutlass@71275920 第 337 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/pipeline/sm100_pipeline.hpp#L337)

## sm100_pipeline · `PipelineTmaUmmaAsync`

<a id="gate-b19aabcb4110b74b"></a> 以下任选一项：（`InitBarriers`、`cute::true_type` 必须满足“类型相同”）；（`InitBarriers`、`cute::false_type` 必须满足“类型相同”）。 [cutlass@71275920 第 629 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/pipeline/sm100_pipeline.hpp#L629)

<a id="gate-2c46a787b7e657f2"></a> 以下任选一项：（`InitBarriers`、`cute::true_type` 必须满足“类型相同”）；（`InitBarriers`、`cute::false_type` 必须满足“类型相同”）。 [cutlass@71275920 第 647 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/pipeline/sm100_pipeline.hpp#L647)

<a id="gate-dd266d58d78e5c36"></a> 以下任选一项：（`InitMasks`、`cute::true_type` 必须满足“类型相同”）；（`InitMasks`、`cute::false_type` 必须满足“类型相同”）。 [cutlass@71275920 第 634 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/pipeline/sm100_pipeline.hpp#L634)

<a id="gate-3267fe76cf6c4e14"></a> 以下任选一项：（`InitMasks`、`cute::true_type` 必须满足“类型相同”）；（`InitMasks`、`cute::false_type` 必须满足“类型相同”）。 [cutlass@71275920 第 652 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/pipeline/sm100_pipeline.hpp#L652)

## sm100_pipeline · `PipelineUmmaAsync::producer_try_acquire`

<a id="gate-aaff9b0c4a9762c4"></a> 以下任选一项：（`InitMasks`、`cute::true_type` 必须满足“类型相同”）；（`InitMasks`、`cute::false_type` 必须满足“类型相同”）。 [cutlass@71275920 第 174 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/pipeline/sm100_pipeline.hpp#L174)

## sm100_pipeline · `PipelineUmmaConsumerAsync::producer_try_acquire`

<a id="gate-75af095223654227"></a> 以下任选一项：（`InitMasks`、`cute::true_type` 必须满足“类型相同”）；（`InitMasks`、`cute::false_type` 必须满足“类型相同”）。 [cutlass@71275920 第 804 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/pipeline/sm100_pipeline.hpp#L804)

[返回SM100 attention 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-6d2fbf8d6)
