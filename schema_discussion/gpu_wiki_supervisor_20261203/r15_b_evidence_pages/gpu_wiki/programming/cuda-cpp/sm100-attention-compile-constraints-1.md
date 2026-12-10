# SM100 attention · 编译时的形状与类型条件（1）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## sm100_fmha_bwd_kernel_tma_warpspecialized · `Sm100FmhaBwdKernelTmaWarpSpecialized`

<a id="gate-65ede70089f66631"></a> `SharedStorageSize` 最大为 `cutlass::arch::sm100_smem_capacity_bytes`。 [KernelWiki@2777d18f 第 278 行](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/ping-pong-scheduling/full/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L278)

<a id="gate-c52bb30cff5a8c8a"></a> `SharedStorageSize` 最大为 `cutlass::arch::sm100_smem_capacity_bytes`。 [FlashMLA@9241ae3e 第 279 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L279)

<a id="gate-d0527b40296e18da"></a> `SharedStorageSize` 最大为 `cutlass::arch::sm100_smem_capacity_bytes`。 [cutlass@e8ecfad7 第 280 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L280)

<a id="gate-c95edf8e30e2c4f7"></a> `SharedStorageSize` 最大为 `cutlass::arch::sm100_smem_capacity_bytes`。 [cutlass@147f5673 第 280 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L280)

<a id="gate-9b9a61960afff7f1"></a> `SharedStorageSize` 最大为 `cutlass::arch::sm100_smem_capacity_bytes`。 [cutlass@71275920 第 280 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L280)

<a id="gate-fcdc4dc523da18c0"></a> `static_cast<int>(TmemAllocation::kTotal)` 最大为 `TmemAllocator::Sm100TmemCapacityColumns`。 [KernelWiki@2777d18f 第 81 行](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/ping-pong-scheduling/full/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L81)

<a id="gate-9e336bde1e0b325e"></a> `static_cast<int>(TmemAllocation::kTotal)` 最大为 `TmemAllocator::Sm100TmemCapacityColumns`。 [FlashMLA@9241ae3e 第 82 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L82)

<a id="gate-7539b7e43a69fcf5"></a> `static_cast<int>(TmemAllocation::kTotal)` 最大为 `TmemAllocator::Sm100TmemCapacityColumns`。 [cutlass@e8ecfad7 第 81 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L81)

<a id="gate-5a24ce3f88eba281"></a> `static_cast<int>(TmemAllocation::kTotal)` 最大为 `TmemAllocator::Sm100TmemCapacityColumns`。 [cutlass@147f5673 第 81 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L81)

<a id="gate-2377a10e1e69ab35"></a> `static_cast<int>(TmemAllocation::kTotal)` 最大为 `TmemAllocator::Sm100TmemCapacityColumns`。 [cutlass@71275920 第 81 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L81)

<a id="gate-e8031510467b21b2"></a> `TileShapeK`、`_128` 必须满足“类型相同”。 [KernelWiki@2777d18f 第 66 行](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/ping-pong-scheduling/full/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L66)

<a id="gate-7fd173cbce72eea3"></a> `TileShapeK`、`_128` 必须满足“类型相同”。 [FlashMLA@9241ae3e 第 67 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L67)

<a id="gate-3e2fb24b540dcd2d"></a> `TileShapeK`、`_128` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 66 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L66)

<a id="gate-a21769413ba362b1"></a> `TileShapeK`、`_128` 必须满足“类型相同”。 [cutlass@147f5673 第 66 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L66)

<a id="gate-d961fdde9bb02a4f"></a> `TileShapeK`、`_128` 必须满足“类型相同”。 [cutlass@71275920 第 66 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L66)

<a id="gate-5d19e6b2670d938c"></a> `TileShapeQ`、`_128` 必须满足“类型相同”。 [KernelWiki@2777d18f 第 64 行](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/ping-pong-scheduling/full/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L64)

<a id="gate-7f5436a1979e9474"></a> `TileShapeQ`、`_128` 必须满足“类型相同”。 [FlashMLA@9241ae3e 第 65 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L65)

<a id="gate-2e0f51c7f765a7b3"></a> `TileShapeQ`、`_128` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 64 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L64)

<a id="gate-ef6afb4a5a2a29d8"></a> `TileShapeQ`、`_128` 必须满足“类型相同”。 [cutlass@147f5673 第 64 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L64)

<a id="gate-84e06d77027f155e"></a> `TileShapeQ`、`_128` 必须满足“类型相同”。 [cutlass@71275920 第 64 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L64)

## sm100_fmha_bwd_kernel_tma_warpspecialized · `Sm100FmhaBwdKernelTmaWarpSpecialized::RegisterAllocation`

<a id="gate-caad838a9b5450ec"></a> `kWarpgroup0 + 2 * kWarpgroup1 + kWarpgroup2` 最大为 `512`。 [KernelWiki@2777d18f 第 107 行](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/ping-pong-scheduling/full/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L107)

<a id="gate-16ed338aa9d53ba1"></a> `kWarpgroup0 + 2 * kWarpgroup1 + kWarpgroup2` 最大为 `512`。 [FlashMLA@9241ae3e 第 108 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L108)

<a id="gate-f53a3633dfee0319"></a> `kWarpgroup0 + 2 * kWarpgroup1 + kWarpgroup2` 最大为 `512`。 [cutlass@e8ecfad7 第 107 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L107)

<a id="gate-7be6ad5b220be2ff"></a> `kWarpgroup0 + 2 * kWarpgroup1 + kWarpgroup2` 最大为 `512`。 [cutlass@147f5673 第 107 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L107)

<a id="gate-fb7aef77ead6585d"></a> `kWarpgroup0 + 2 * kWarpgroup1 + kWarpgroup2` 最大为 `512`。 [cutlass@71275920 第 107 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L107)

## sm100_fmha_bwd_mla_kernel_tma_warpspecialized · `Sm100FmhaBwdMlaKernelTmaWarpSpecialized`

<a id="gate-dbcc3df749869514"></a> `SharedStorageSize` 最大为 `cutlass::arch::sm100_smem_capacity_bytes`。 [KernelWiki@2777d18f 第 285 行](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flash-attention-4/full/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L285)

<a id="gate-714b1ae996ba2f1d"></a> `SharedStorageSize` 最大为 `cutlass::arch::sm100_smem_capacity_bytes`。 [FlashMLA@9241ae3e 第 286 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L286)

<a id="gate-3b019a056aee0c8f"></a> `SharedStorageSize` 最大为 `cutlass::arch::sm100_smem_capacity_bytes`。 [cutlass@e8ecfad7 第 285 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L285)

<a id="gate-057223704914054b"></a> `SharedStorageSize` 最大为 `cutlass::arch::sm100_smem_capacity_bytes`。 [cutlass@147f5673 第 285 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L285)

<a id="gate-0b083253419fb3f0"></a> `SharedStorageSize` 最大为 `cutlass::arch::sm100_smem_capacity_bytes`。 [cutlass@71275920 第 285 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L285)

<a id="gate-c6bfdf2b96f8a539"></a> `TileShapeQ{}` 可被 `NumThreadsPerWarp` 整除。 [KernelWiki@2777d18f 第 93 行](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flash-attention-4/full/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L93)

<a id="gate-e25adc3c38534ec8"></a> `TileShapeQ{}` 可被 `NumThreadsPerWarp` 整除。 [FlashMLA@9241ae3e 第 94 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L94)

<a id="gate-bc711f62c31740a7"></a> `TileShapeQ{}` 可被 `NumThreadsPerWarp` 整除。 [cutlass@e8ecfad7 第 93 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L93)

<a id="gate-f6d230457e6d4226"></a> `TileShapeQ{}` 可被 `NumThreadsPerWarp` 整除。 [cutlass@147f5673 第 93 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L93)

<a id="gate-6d7c7a8e65d5b9af"></a> `TileShapeQ{}` 可被 `NumThreadsPerWarp` 整除。 [cutlass@71275920 第 93 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L93)

<a id="gate-43136f5beeb8dcb8"></a> `static_cast<int>(TmemAllocation::kTotal)` 最大为 `TmemAllocator::Sm100TmemCapacityColumns`。 [KernelWiki@2777d18f 第 79 行](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flash-attention-4/full/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L79)

<a id="gate-859362a2add7702b"></a> `static_cast<int>(TmemAllocation::kTotal)` 最大为 `TmemAllocator::Sm100TmemCapacityColumns`。 [FlashMLA@9241ae3e 第 80 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L80)

<a id="gate-99ccd48f710f0363"></a> `static_cast<int>(TmemAllocation::kTotal)` 最大为 `TmemAllocator::Sm100TmemCapacityColumns`。 [cutlass@e8ecfad7 第 79 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L79)

<a id="gate-907743c12ae9c990"></a> `static_cast<int>(TmemAllocation::kTotal)` 最大为 `TmemAllocator::Sm100TmemCapacityColumns`。 [cutlass@147f5673 第 79 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L79)

<a id="gate-cbad7d6e6f823148"></a> `static_cast<int>(TmemAllocation::kTotal)` 最大为 `TmemAllocator::Sm100TmemCapacityColumns`。 [cutlass@71275920 第 79 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L79)

## sm100_fmha_bwd_mla_kernel_tma_warpspecialized · `Sm100FmhaBwdMlaKernelTmaWarpSpecialized::RegisterAllocation`

<a id="gate-2e01edaf8033109f"></a> `kWarpgroup0 + 2 * kWarpgroup1 + kWarpgroup2` 最大为 `512`。 [KernelWiki@2777d18f 第 108 行](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flash-attention-4/full/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L108)

<a id="gate-b2de8e9960cfb269"></a> `kWarpgroup0 + 2 * kWarpgroup1 + kWarpgroup2` 最大为 `512`。 [FlashMLA@9241ae3e 第 109 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L109)

<a id="gate-dec888ea942cbead"></a> `kWarpgroup0 + 2 * kWarpgroup1 + kWarpgroup2` 最大为 `512`。 [cutlass@e8ecfad7 第 108 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L108)

<a id="gate-892c8d1444269efa"></a> `kWarpgroup0 + 2 * kWarpgroup1 + kWarpgroup2` 最大为 `512`。 [cutlass@147f5673 第 108 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L108)

<a id="gate-f05eed5771aea98f"></a> `kWarpgroup0 + 2 * kWarpgroup1 + kWarpgroup2` 最大为 `512`。 [cutlass@71275920 第 108 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L108)

## sm100_fmha_fwd_kernel_tma_warpspecialized · `Sm100FmhaFwdKernelTmaWarpspecialized`

<a id="gate-ece698473a07070c"></a> `NumWarpsEpilogue` 必须等于 `CollectiveEpilogue::NumWarpsEpilogue`。 [FlashMLA@9241ae3e 第 152 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L152)

<a id="gate-5638469329a7a365"></a> `NumWarpsEpilogue` 必须等于 `CollectiveEpilogue::NumWarpsEpilogue`。 [cutlass@e8ecfad7 第 151 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L151)

<a id="gate-6f25d9b56a5a30af"></a> `NumWarpsEpilogue` 必须等于 `CollectiveEpilogue::NumWarpsEpilogue`。 [cutlass@147f5673 第 151 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L151)

<a id="gate-609f3499c3d8dccb"></a> `NumWarpsEpilogue` 必须等于 `CollectiveEpilogue::NumWarpsEpilogue`。 [cutlass@71275920 第 151 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L151)

<a id="gate-e26065df687da5de"></a> `NumWarpsLoad` 必须等于 `CollectiveEpilogue::NumWarpsLoad`。 [FlashMLA@9241ae3e 第 153 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L153)

<a id="gate-cf69b90ea65fb0e8"></a> `NumWarpsLoad` 必须等于 `CollectiveEpilogue::NumWarpsLoad`。 [cutlass@e8ecfad7 第 152 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L152)

<a id="gate-81d6b78bc731a42d"></a> `NumWarpsLoad` 必须等于 `CollectiveEpilogue::NumWarpsLoad`。 [cutlass@147f5673 第 152 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L152)

<a id="gate-9be97a1d0a25aaba"></a> `NumWarpsLoad` 必须等于 `CollectiveEpilogue::NumWarpsLoad`。 [cutlass@71275920 第 152 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L152)

## sm100_fmha_fwd_kernel_tma_warpspecialized · `Sm100FmhaFwdKernelTmaWarpspecialized::operator()`

<a id="gate-be66ec98e12e5791"></a> 当 `编译分支 defined(KERUTILS_ENABLE_SM100A)，条件分支 (role == WarpRole::Softmax0 &#124;&#124; role == WarpRole::Softmax1)，前项的 else 分支，条件分支 (role == WarpRole::Correction)，条件分支 (NumWarpsEpilogue == 0)` 生效时，`NumWarpsCorrection` 必须等于 `1`。 [FlashMLA@9241ae3e 第 512 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L512)

<a id="gate-f3e48724db38b391"></a> 当 `前项的 else 分支，条件分支 (role == WarpRole::Softmax0 &#124;&#124; role == WarpRole::Softmax1)，前项的 else 分支，条件分支 (role == WarpRole::Correction)，条件分支 (NumWarpsEpilogue == 0)` 生效时，`NumWarpsCorrection` 必须等于 `1`。 [cutlass@e8ecfad7 第 514 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L514)

<a id="gate-7280ad88f795ffe8"></a> 当 `条件分支 (role == WarpRole::Softmax0 &#124;&#124; role == WarpRole::Softmax1)，前项的 else 分支，条件分支 (role == WarpRole::Correction)，条件分支 (NumWarpsEpilogue == 0)` 生效时，`NumWarpsCorrection` 必须等于 `1`。 [flashinfer@0cb2bc9b 第 427 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L427)

<a id="gate-5424a724c850d48c"></a> 当 `编译分支 (! defined(CUTLASS_ARCH_MMA_SM100A_ENABLED) && ! defined(CUTLASS_ARCH_MMA_SM100F_ENABLED))，前项的 else 分支，条件分支 (role == WarpRole::Softmax0 &#124;&#124; role == WarpRole::Softmax1)，前项的 else 分支，条件分支 (role == WarpRole::Correction)，条件分支 (NumWarpsEpilogue == 0)` 生效时，`NumWarpsCorrection` 必须等于 `1`。 [cutlass@147f5673 第 513 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L513)

<a id="gate-58494e27391f1c8d"></a> 当 `编译分支 (! defined(CUTLASS_ARCH_MMA_SM100A_ENABLED) && ! defined(CUTLASS_ARCH_MMA_SM100F_ENABLED))，前项的 else 分支，条件分支 (role == WarpRole::Softmax0 &#124;&#124; role == WarpRole::Softmax1)，前项的 else 分支，条件分支 (role == WarpRole::Correction)，条件分支 (NumWarpsEpilogue == 0)` 生效时，`NumWarpsCorrection` 必须等于 `1`。 [cutlass@71275920 第 513 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L513)

<a id="gate-2e265b75bcb9ced8"></a> 当 `编译分支 defined(KERUTILS_ENABLE_SM100A)，条件分支 (role == WarpRole::Softmax0 &#124;&#124; role == WarpRole::Softmax1)，前项的 else 分支，条件分支 (role == WarpRole::Correction)，前项的 else 分支，条件分支 (role == WarpRole::MMA)，前项的 else 分支，条件分支 (role == WarpRole::Load)，前项的 else 分支，条件分支 (role == WarpRole::Epilogue)` 生效时，`NumWarpsEpilogue` 最大为 `1`。 [FlashMLA@9241ae3e 第 620 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L620)

<a id="gate-034cd2defe299bff"></a> 当 `前项的 else 分支，条件分支 (role == WarpRole::Softmax0 &#124;&#124; role == WarpRole::Softmax1)，前项的 else 分支，条件分支 (role == WarpRole::Correction)，前项的 else 分支，条件分支 (role == WarpRole::MMA)，前项的 else 分支，条件分支 (role == WarpRole::Load)，前项的 else 分支，条件分支 (role == WarpRole::Epilogue)` 生效时，`NumWarpsEpilogue` 最大为 `1`。 [cutlass@e8ecfad7 第 622 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L622)

<a id="gate-33c0f721444fbbbe"></a> 当 `条件分支 (role == WarpRole::Softmax0 &#124;&#124; role == WarpRole::Softmax1)，前项的 else 分支，条件分支 (role == WarpRole::Correction)，前项的 else 分支，条件分支 (role == WarpRole::MMA)，前项的 else 分支，条件分支 (role == WarpRole::Load)，前项的 else 分支，条件分支 (role == WarpRole::Epilogue)` 生效时，`NumWarpsEpilogue` 最大为 `1`。 [flashinfer@0cb2bc9b 第 518 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L518)

<a id="gate-a461853d1f4a8c10"></a> 当 `编译分支 (! defined(CUTLASS_ARCH_MMA_SM100A_ENABLED) && ! defined(CUTLASS_ARCH_MMA_SM100F_ENABLED))，前项的 else 分支，条件分支 (role == WarpRole::Softmax0 &#124;&#124; role == WarpRole::Softmax1)，前项的 else 分支，条件分支 (role == WarpRole::Correction)，前项的 else 分支，条件分支 (role == WarpRole::MMA)，前项的 else 分支，条件分支 (role == WarpRole::Load)，前项的 else 分支，条件分支 (role == WarpRole::Epilogue)` 生效时，`NumWarpsEpilogue` 最大为 `1`。 [cutlass@147f5673 第 621 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L621)

<a id="gate-806be9c90fa7f002"></a> 当 `编译分支 (! defined(CUTLASS_ARCH_MMA_SM100A_ENABLED) && ! defined(CUTLASS_ARCH_MMA_SM100F_ENABLED))，前项的 else 分支，条件分支 (role == WarpRole::Softmax0 &#124;&#124; role == WarpRole::Softmax1)，前项的 else 分支，条件分支 (role == WarpRole::Correction)，前项的 else 分支，条件分支 (role == WarpRole::MMA)，前项的 else 分支，条件分支 (role == WarpRole::Load)，前项的 else 分支，条件分支 (role == WarpRole::Epilogue)` 生效时，`NumWarpsEpilogue` 最大为 `1`。 [cutlass@71275920 第 621 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L621)

## sm100_fmha_fwd_mainloop_tma_warpspecialized · `Sm100FmhaFwdMainloopTmaWarpspecialized::correction_epilogue`

<a id="gate-68694508b3785ff2"></a> 当 `条件分支 (decltype(stage == _0{})::value)，前项的 else 分支` 生效时，`decltype(stage` 必须等于 `_1{})::value`。 [KernelWiki@2777d18f 第 773 行](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/warp-specialization/full/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L773)

## sm100_fmha_fwd_mainloop_tma_warpspecialized · `Sm100FmhaFwdMainloopTmaWarpspecialized::correction_rescale`

<a id="gate-32db8877e532b526"></a> `shape(tTMEM_STOREcO)` 必须等于 `shape(tTMEM_LOADcO)`。 [KernelWiki@2777d18f 第 860 行](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/warp-specialization/full/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L860)

## sm100_fmha_fwd_mainloop_tma_warpspecialized · `Sm100FmhaFwdMainloopTmaWarpspecialized::softmax_step`

<a id="gate-541be6bae196215c"></a> `tTMEM_STORErS_x4 的 mode 1 长度` 必须等于 `_1{}`。 [KernelWiki@2777d18f 第 633 行](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/warp-specialization/full/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L633)

<a id="gate-2ae1aa65230c156d"></a> `tTMEM_STORErS_x4 的 mode 2 长度` 最大为 `_2{}`。 [KernelWiki@2777d18f 第 632 行](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/warp-specialization/full/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L632)

## sm100_fmha_gen_kernel_warpspecialized · `Sm100FmhaGenKernelWarpspecialized::operator()`

<a id="gate-fa5dbda704ad6a3c"></a> 当 `前项的 else 分支，条件分支 (role == WarpRole::Softmax0 &#124;&#124; role == WarpRole::Softmax1)，前项的 else 分支，条件分支 (role == WarpRole::Correction)，条件分支 (NumWarpsEpilogue == 0)` 生效时，`NumWarpsCorrection` 必须等于 `1`。 [cutlass@e8ecfad7 第 478 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_gen_kernel_warpspecialized.hpp#L478)

<a id="gate-d483e09c5973964b"></a> 当 `条件分支 (role == WarpRole::Softmax0 &#124;&#124; role == WarpRole::Softmax1)，前项的 else 分支，条件分支 (role == WarpRole::Correction)，条件分支 (NumWarpsEpilogue == 0)` 生效时，`NumWarpsCorrection` 必须等于 `1`。 [flashinfer@0cb2bc9b 第 448 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/kernel/sm100_fmha_gen_kernel_warpspecialized.hpp#L448)

<a id="gate-ea747f0b6a1a5196"></a> 当 `编译分支 (! defined(CUTLASS_ARCH_MMA_SM100A_ENABLED) && ! defined(CUTLASS_ARCH_MMA_SM100F_ENABLED))，前项的 else 分支，条件分支 (role == WarpRole::Softmax0 &#124;&#124; role == WarpRole::Softmax1)，前项的 else 分支，条件分支 (role == WarpRole::Correction)，条件分支 (NumWarpsEpilogue == 0)` 生效时，`NumWarpsCorrection` 必须等于 `1`。 [cutlass@147f5673 第 477 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_gen_kernel_warpspecialized.hpp#L477)

<a id="gate-258547613d6e27f8"></a> 当 `编译分支 (! defined(CUTLASS_ARCH_MMA_SM100A_ENABLED) && ! defined(CUTLASS_ARCH_MMA_SM100F_ENABLED))，前项的 else 分支，条件分支 (role == WarpRole::Softmax0 &#124;&#124; role == WarpRole::Softmax1)，前项的 else 分支，条件分支 (role == WarpRole::Correction)，条件分支 (NumWarpsEpilogue == 0)` 生效时，`NumWarpsCorrection` 必须等于 `1`。 [cutlass@71275920 第 477 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_gen_kernel_warpspecialized.hpp#L477)

<a id="gate-8e04a8050dea6a3a"></a> 当 `前项的 else 分支，条件分支 (role == WarpRole::Softmax0 &#124;&#124; role == WarpRole::Softmax1)，前项的 else 分支，条件分支 (role == WarpRole::Correction)，前项的 else 分支，条件分支 (role == WarpRole::MMA)，前项的 else 分支，条件分支 (role == WarpRole::Load)，前项的 else 分支，条件分支 (role == WarpRole::Epilogue)` 生效时，`NumWarpsEpilogue` 最大为 `1`。 [cutlass@e8ecfad7 第 564 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_gen_kernel_warpspecialized.hpp#L564)

<a id="gate-572808952ad08027"></a> 当 `条件分支 (role == WarpRole::Softmax0 &#124;&#124; role == WarpRole::Softmax1)，前项的 else 分支，条件分支 (role == WarpRole::Correction)，前项的 else 分支，条件分支 (role == WarpRole::MMA)，前项的 else 分支，条件分支 (role == WarpRole::Load)，前项的 else 分支，条件分支 (role == WarpRole::Epilogue)` 生效时，`NumWarpsEpilogue` 最大为 `1`。 [flashinfer@0cb2bc9b 第 516 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/kernel/sm100_fmha_gen_kernel_warpspecialized.hpp#L516)

<a id="gate-6451a8766964d6c6"></a> 当 `编译分支 (! defined(CUTLASS_ARCH_MMA_SM100A_ENABLED) && ! defined(CUTLASS_ARCH_MMA_SM100F_ENABLED))，前项的 else 分支，条件分支 (role == WarpRole::Softmax0 &#124;&#124; role == WarpRole::Softmax1)，前项的 else 分支，条件分支 (role == WarpRole::Correction)，前项的 else 分支，条件分支 (role == WarpRole::MMA)，前项的 else 分支，条件分支 (role == WarpRole::Load)，前项的 else 分支，条件分支 (role == WarpRole::Epilogue)` 生效时，`NumWarpsEpilogue` 最大为 `1`。 [cutlass@147f5673 第 563 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_gen_kernel_warpspecialized.hpp#L563)

<a id="gate-696cb87f681cdedf"></a> 当 `编译分支 (! defined(CUTLASS_ARCH_MMA_SM100A_ENABLED) && ! defined(CUTLASS_ARCH_MMA_SM100F_ENABLED))，前项的 else 分支，条件分支 (role == WarpRole::Softmax0 &#124;&#124; role == WarpRole::Softmax1)，前项的 else 分支，条件分支 (role == WarpRole::Correction)，前项的 else 分支，条件分支 (role == WarpRole::MMA)，前项的 else 分支，条件分支 (role == WarpRole::Load)，前项的 else 分支，条件分支 (role == WarpRole::Epilogue)` 生效时，`NumWarpsEpilogue` 最大为 `1`。 [cutlass@71275920 第 563 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_gen_kernel_warpspecialized.hpp#L563)

## sm100_fmha_gen_kernel_warpspecialized · `Sm100FmhaGenKernelWarpspecialized::to_underlying_arguments`

<a id="gate-6058249aa40fdf94"></a> `get<0>(args.problem_shape)` 必须等于 `_1{}`。 [cutlass@e8ecfad7 第 207 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_gen_kernel_warpspecialized.hpp#L207)

<a id="gate-43ea024dab87b978"></a> `get<0>(args.problem_shape)` 必须等于 `_1{}`。 [flashinfer@0cb2bc9b 第 189 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/kernel/sm100_fmha_gen_kernel_warpspecialized.hpp#L189)

<a id="gate-b1c86cc9b91e7570"></a> `get<0>(args.problem_shape)` 必须等于 `_1{}`。 [cutlass@147f5673 第 207 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_gen_kernel_warpspecialized.hpp#L207)

<a id="gate-aa3f3b0d20a9af67"></a> `get<0>(args.problem_shape)` 必须等于 `_1{}`。 [cutlass@71275920 第 207 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_gen_kernel_warpspecialized.hpp#L207)

## sm100_fmha_mla_reduction · `Sm100FmhaMlaReductionKernel`

<a id="gate-83fad14769089934"></a> `kHeadDimLatent` 可被 `MaxThreadsPerBlock` 整除。 [cutlass@e8ecfad7 第 57 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_reduction.hpp#L57)

<a id="gate-eaae636178533a58"></a> `kHeadDimLatent` 可被 `MaxThreadsPerBlock` 整除。 [flashinfer@0cb2bc9b 第 50 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/kernel/sm100_fmha_mla_reduction.hpp#L50)

<a id="gate-17a19c7684c2875f"></a> `kHeadDimLatent` 可被 `MaxThreadsPerBlock` 整除。 [cutlass@71275920 第 57 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_reduction.hpp#L57)

## sm100_fmha_mla_tma_warpspecialized · `Sm100FmhaMlaKernelTmaWarpspecialized`

<a id="gate-ab9b0c2aad800791"></a> `SharedStorageSize` 最大为 `cutlass::arch::sm100_smem_capacity_bytes`。 [KernelWiki@2777d18f 第 247 行](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flashmla/full/sm100_fmha_mla_tma_warpspecialized.hpp#L247)

<a id="gate-d5b6981a03eceb36"></a> `SharedStorageSize` 最大为 `cutlass::arch::sm100_smem_capacity_bytes`。 [cutlass@e8ecfad7 第 247 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L247)

<a id="gate-7b11a881c6b55df1"></a> `SharedStorageSize` 最大为 `cutlass::arch::sm100_smem_capacity_bytes`。 [flashinfer@0cb2bc9b 第 247 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L247)

<a id="gate-b996992ae74f6172"></a> `SharedStorageSize` 最大为 `cutlass::arch::sm100_smem_capacity_bytes`。 [cutlass@147f5673 第 247 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L247)

<a id="gate-24de719666365132"></a> `SharedStorageSize` 最大为 `cutlass::arch::sm100_smem_capacity_bytes`。 [cutlass@71275920 第 247 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L247)

<a id="gate-d5c17277b03272f5"></a> `StagesQK` 必须等于 `StagesPV`。 [KernelWiki@2777d18f 第 194 行](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flashmla/full/sm100_fmha_mla_tma_warpspecialized.hpp#L194)

<a id="gate-2b3f5298019a9cd3"></a> `StagesQK` 必须等于 `StagesPV`。 [cutlass@e8ecfad7 第 195 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L195)

<a id="gate-f49935a84a93ca12"></a> `StagesQK` 必须等于 `StagesPV`。 [flashinfer@0cb2bc9b 第 194 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L194)

<a id="gate-dfb1c874bd8dbdb9"></a> `StagesQK` 必须等于 `StagesPV`。 [cutlass@147f5673 第 195 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L195)

<a id="gate-d3246da177c0900f"></a> `StagesQK` 必须等于 `StagesPV`。 [cutlass@71275920 第 195 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L195)

<a id="gate-0ca324fbad411668"></a> `TileShapeH{}` 必须等于 `128`。 [KernelWiki@2777d18f 第 86 行](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flashmla/full/sm100_fmha_mla_tma_warpspecialized.hpp#L86)

<a id="gate-c8897d3f210f6ec1"></a> `TileShapeH{}` 必须等于 `128`。 [cutlass@e8ecfad7 第 96 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L96)

<a id="gate-0d8df36cd84e381a"></a> `TileShapeH{}` 必须等于 `128`。 [flashinfer@0cb2bc9b 第 86 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L86)

<a id="gate-bdafc71a3d13d937"></a> `TileShapeH{}` 必须等于 `128`。 [cutlass@147f5673 第 96 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L96)

<a id="gate-5aff85aef5182cc3"></a> `TileShapeH{}` 必须等于 `128`。 [cutlass@71275920 第 96 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L96)

<a id="gate-a2c1ac9e1a335d81"></a> `TileShapeL{} % TileShapeR{}` 必须等于 `0`。 [KernelWiki@2777d18f 第 79 行](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flashmla/full/sm100_fmha_mla_tma_warpspecialized.hpp#L79)

<a id="gate-14390f5159e42dba"></a> `TileShapeL{} % TileShapeR{}` 必须等于 `0`。 [cutlass@e8ecfad7 第 90 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L90)

<a id="gate-24b6a1f11c965c0b"></a> `TileShapeL{} % TileShapeR{}` 必须等于 `0`。 [flashinfer@0cb2bc9b 第 79 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L79)

<a id="gate-d7fce8961cce7af5"></a> `TileShapeL{} % TileShapeR{}` 必须等于 `0`。 [cutlass@147f5673 第 90 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L90)

<a id="gate-844611ce3249e6b1"></a> `TileShapeL{} % TileShapeR{}` 必须等于 `0`。 [cutlass@71275920 第 90 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L90)

<a id="gate-348c9398649fef83"></a> `kBytesLoadKC` 必须等于 `kBytesLoadVC`。 [KernelWiki@2777d18f 第 193 行](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flashmla/full/sm100_fmha_mla_tma_warpspecialized.hpp#L193)

<a id="gate-043d8dd5fe953d3a"></a> `kBytesLoadKC` 必须等于 `kBytesLoadVC`。 [cutlass@e8ecfad7 第 194 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L194)

<a id="gate-4935398ba122bc5b"></a> `kBytesLoadKC` 必须等于 `kBytesLoadVC`。 [flashinfer@0cb2bc9b 第 193 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L193)

<a id="gate-ac41e2a3359a4fac"></a> `kBytesLoadKC` 必须等于 `kBytesLoadVC`。 [cutlass@147f5673 第 194 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L194)

<a id="gate-8ee42731648034a5"></a> `kBytesLoadKC` 必须等于 `kBytesLoadVC`。 [cutlass@71275920 第 194 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L194)

<a id="gate-cc2a60546f0d5f76"></a> `static_cast<int>(TmemAllocation::kTotal)` 最大为 `TmemAllocator::Sm100TmemCapacityColumns`。 [KernelWiki@2777d18f 第 225 行](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flashmla/full/sm100_fmha_mla_tma_warpspecialized.hpp#L225)

<a id="gate-6a80e36f7867a19b"></a> `static_cast<int>(TmemAllocation::kTotal)` 最大为 `TmemAllocator::Sm100TmemCapacityColumns`。 [cutlass@e8ecfad7 第 223 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L223)

<a id="gate-17c3687c17e000b4"></a> `static_cast<int>(TmemAllocation::kTotal)` 最大为 `TmemAllocator::Sm100TmemCapacityColumns`。 [flashinfer@0cb2bc9b 第 225 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L225)

[返回SM100 attention 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-6d2fbf8d6)
