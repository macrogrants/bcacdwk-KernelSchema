# 接口的参数、形状和实际转调（1）

先选与当前依赖相符的修订，再按参数和条件读本条。旧生成头、作者说明和实际运行分别记证。

<a id="source-d58f55df69c991"></a> `load_matrix(matrix_file)`：该函数显式返回 mat。 [main.py，50](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/benchmark/kvbench/main.py#L50)

<a id="source-7dd55659ac24dc"></a> 在本实现 `BlockLoadT`。绑定 cub::BlockLoad（剩余模板参数见原行）。 [index.rst，104](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/cub/index.rst#L104)

<a id="source-7f852c7352ee94"></a> 在本实现 `BlockStoreT`。绑定 cub::BlockStore（剩余模板参数见原行）。 [index.rst，106](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/cub/index.rst#L106)

<a id="source-e14ade06b95d77"></a> 在本实现 `restrict_aligned_accesor`。绑定 cuda::std::restrict_accessor（剩余模板参数见原行）。 [restrict_accessor.rst，75](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/mdspan/restrict_accessor.rst#L75)

<a id="source-57f53cdac8b27f"></a> 在本实现 `restrict_aligned_mdspan`。绑定 cuda::std::mdspan（剩余模板参数见原行）。 [restrict_accessor.rst，76](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/mdspan/restrict_accessor.rst#L76)

<a id="source-436b29a6f48f42"></a> `load_bgmv_moe_module()`：该函数显式返回 module。 [bgmv_moe.py，135](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/bgmv_moe.py#L135)

<a id="source-09def5c2070408"></a> `load(solution)`：该函数显式返回 fn。 [cpp.py，35](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/trace_apply/loaders/cpp.py#L35)

<a id="source-0a1df535fe7c1e"></a> 在本实现 `GmemLayoutA`。绑定 cutlass::layout::ColumnMajor（剩余模板参数见原行）。 [blackwell_functionality.md，410](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/blackwell_functionality.md#L410)

<a id="source-4eb329e1fa971c"></a> 在本实现 `GmemLayoutB`。绑定 cutlass::layout::RowMajor（剩余模板参数见原行）。 [blackwell_functionality.md，413](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/blackwell_functionality.md#L413)

<a id="source-a5ed2236797143"></a> 在本实现 `GmemLayoutC`。绑定 cutlass::layout::RowMajor（剩余模板参数见原行）。 [blackwell_functionality.md，455](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/blackwell_functionality.md#L455)

<a id="source-1b8aaca5976c31"></a> 在本实现 `GmemLayoutD`。绑定 cutlass::layout::RowMajor（剩余模板参数见原行）。 [blackwell_functionality.md，458](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/blackwell_functionality.md#L458)

<a id="source-67356b879dbdf8"></a> 在本实现 `GmemLayoutA`。绑定 cutlass::layout::ColumnMajor（剩余模板参数见原行）。 [blackwell_functionality.md，519](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/media/docs/cpp/blackwell_functionality.md#L519)

<a id="source-c03ba0d756a1b9"></a> 在本实现 `GmemLayoutA`。绑定 cutlass::layout::ColumnMajor（剩余模板参数见原行）。 [blackwell_functionality.md，519](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L519)

<a id="source-f502afa49ac92a"></a> 在本实现 `GmemLayoutA`。绑定 cutlass::layout::ColumnMajor（剩余模板参数见原行）。 [blackwell_functionality.md，519](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/blackwell_functionality.md#L519)

<a id="source-d84d0c035adab8"></a> 在本实现 `GmemLayoutB`。绑定 cutlass::layout::RowMajor（剩余模板参数见原行）。 [blackwell_functionality.md，522](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/media/docs/cpp/blackwell_functionality.md#L522)

<a id="source-3709775ca15c05"></a> 在本实现 `GmemLayoutB`。绑定 cutlass::layout::RowMajor（剩余模板参数见原行）。 [blackwell_functionality.md，522](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L522)

<a id="source-b50518841c6ff8"></a> 在本实现 `GmemLayoutB`。绑定 cutlass::layout::RowMajor（剩余模板参数见原行）。 [blackwell_functionality.md，522](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/blackwell_functionality.md#L522)

<a id="source-2d2f27508928b7"></a> 在本实现 `GmemLayoutC`。绑定 cutlass::layout::RowMajor（剩余模板参数见原行）。 [blackwell_functionality.md，564](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/media/docs/cpp/blackwell_functionality.md#L564)

<a id="source-90329b225d7b65"></a> 在本实现 `GmemLayoutC`。绑定 cutlass::layout::RowMajor（剩余模板参数见原行）。 [blackwell_functionality.md，564](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L564)

<a id="source-e46f807a3f759e"></a> 在本实现 `GmemLayoutC`。绑定 cutlass::layout::RowMajor（剩余模板参数见原行）。 [blackwell_functionality.md，564](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/blackwell_functionality.md#L564)

<a id="source-91dbd203fafbee"></a> 在本实现 `GmemLayoutD`。绑定 cutlass::layout::RowMajor（剩余模板参数见原行）。 [blackwell_functionality.md，567](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/media/docs/cpp/blackwell_functionality.md#L567)

<a id="source-1c7ba42fdf3aec"></a> 在本实现 `GmemLayoutD`。绑定 cutlass::layout::RowMajor（剩余模板参数见原行）。 [blackwell_functionality.md，567](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L567)

<a id="source-27b7de3389f913"></a> 在本实现 `GmemLayoutD`。绑定 cutlass::layout::RowMajor（剩余模板参数见原行）。 [blackwell_functionality.md，567](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/blackwell_functionality.md#L567)

<a id="source-0e6b71ff118760"></a> 在本实现 `LayoutA`。绑定 gemm::detail::StrideToLayoutTagA_t（剩余模板参数见原行）。 [cutlass_3x_backwards_compatibility.md，381](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/cutlass_3x_backwards_compatibility.md#L381)

<a id="source-01aa959f1a7378"></a> 在本实现 `LayoutA`。绑定 gemm::detail::StrideToLayoutTagA_t（剩余模板参数见原行）。 [cutlass_3x_backwards_compatibility.md，381](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/cutlass_3x_backwards_compatibility.md#L381)

<a id="source-1d56230016c28c"></a> 在本实现 `LayoutB`。绑定 gemm::detail::StrideToLayoutTagB_t（剩余模板参数见原行）。 [cutlass_3x_backwards_compatibility.md，382](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/cutlass_3x_backwards_compatibility.md#L382)

<a id="source-85f2468a282957"></a> 在本实现 `LayoutB`。绑定 gemm::detail::StrideToLayoutTagB_t（剩余模板参数见原行）。 [cutlass_3x_backwards_compatibility.md，382](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/cutlass_3x_backwards_compatibility.md#L382)

<a id="source-964e9f1fc39bac"></a> 在本实现 `LayoutC`。绑定 gemm::detail::StrideToLayoutTagC_t（剩余模板参数见原行）。 [cutlass_3x_backwards_compatibility.md，383](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/cutlass_3x_backwards_compatibility.md#L383)

<a id="source-284914a7c06984"></a> 在本实现 `LayoutC`。绑定 gemm::detail::StrideToLayoutTagC_t（剩余模板参数见原行）。 [cutlass_3x_backwards_compatibility.md，383](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/cutlass_3x_backwards_compatibility.md#L383)

<a id="source-52e7df399c9351"></a> 在本实现 `LayoutD`。绑定 gemm::detail::StrideToLayoutTagC_t（剩余模板参数见原行）。 [cutlass_3x_backwards_compatibility.md，384](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/cutlass_3x_backwards_compatibility.md#L384)

<a id="source-b7e076ae135f0a"></a> 在本实现 `LayoutD`。绑定 gemm::detail::StrideToLayoutTagC_t（剩余模板参数见原行）。 [cutlass_3x_backwards_compatibility.md，384](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/cutlass_3x_backwards_compatibility.md#L384)

<a id="source-c301764775e0fc"></a> 在本实现 `LayoutA`。绑定 cutlass::layout::ColumnMajorTensorOpMultiplicandCongruous（剩余模板参数见原行）。 [gemm_api.md，226](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/gemm_api.md#L226)

<a id="source-7259b4bf581a12"></a> 在本实现 `LayoutA`。绑定 cutlass::layout::ColumnMajorTensorOpMultiplicandCongruous（剩余模板参数见原行）。 [gemm_api.md，226](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/gemm_api.md#L226)

<a id="source-f634c4f81b3f75"></a> 在本实现 `LayoutB`。绑定 cutlass::layout::RowMajorTensorOpMultiplicandCongruous（剩余模板参数见原行）。 [gemm_api.md，229](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/gemm_api.md#L229)

<a id="source-e3c78e1b997c50"></a> 在本实现 `LayoutB`。绑定 cutlass::layout::RowMajorTensorOpMultiplicandCongruous（剩余模板参数见原行）。 [gemm_api.md，229](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/gemm_api.md#L229)

<a id="source-9fabdffbfe48ba"></a> 在本实现 `LayoutA`。绑定 cutlass::layout::RowMajor（剩余模板参数见原行）。 [quickstart.md，356](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/quickstart.md#L356)

<a id="source-8ca406c14c5de5"></a> 在本实现 `LayoutA`。绑定 cutlass::layout::RowMajor（剩余模板参数见原行）。 [quickstart.md，356](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/quickstart.md#L356)

<a id="source-e51b906a0d8f85"></a> 在本实现 `LayoutB`。绑定 cutlass::layout::ColumnMajor（剩余模板参数见原行）。 [quickstart.md，361](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/quickstart.md#L361)

<a id="source-d36b9a71da62ed"></a> 在本实现 `LayoutB`。绑定 cutlass::layout::ColumnMajor（剩余模板参数见原行）。 [quickstart.md，361](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/quickstart.md#L361)

<a id="source-4b3610a44ca791"></a> 在本实现 `LayoutC`。绑定 cutlass::layout::ColumnMajor（剩余模板参数见原行）。 [quickstart.md，366](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/quickstart.md#L366)

<a id="source-b517f221d0f670"></a> 在本实现 `LayoutC`。绑定 cutlass::layout::ColumnMajor（剩余模板参数见原行）。 [quickstart.md，366](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/quickstart.md#L366)

<a id="source-97afddaabd457c"></a> 在本实现 `StrideA`。绑定 Gemm::GemmKernel::StrideA（剩余模板参数见原行）。 [quickstart.md，423](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/quickstart.md#L423)

<a id="source-bef29d3f85159f"></a> 在本实现 `StrideA`。绑定 Gemm::GemmKernel::StrideA（剩余模板参数见原行）。 [quickstart.md，423](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/quickstart.md#L423)

<a id="source-178be816bb53aa"></a> 在本实现 `StrideB`。绑定 Gemm::GemmKernel::StrideB（剩余模板参数见原行）。 [quickstart.md，424](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/quickstart.md#L424)

<a id="source-b6704e67b6d878"></a> 在本实现 `StrideB`。绑定 Gemm::GemmKernel::StrideB（剩余模板参数见原行）。 [quickstart.md，424](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/quickstart.md#L424)

<a id="source-e1e75a8ab8de8e"></a> 在本实现 `StrideC`。绑定 Gemm::GemmKernel::StrideC（剩余模板参数见原行）。 [quickstart.md，425](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/quickstart.md#L425)

<a id="source-da997bf89cce7d"></a> 在本实现 `StrideC`。绑定 Gemm::GemmKernel::StrideC（剩余模板参数见原行）。 [quickstart.md，425](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/quickstart.md#L425)

<a id="source-8335fdfbfa6098"></a> 在本实现 `StrideD`。绑定 Gemm::GemmKernel::StrideD（剩余模板参数见原行）。 [quickstart.md，426](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/quickstart.md#L426)

<a id="source-86ba7a3eee5960"></a> 在本实现 `StrideD`。绑定 Gemm::GemmKernel::StrideD（剩余模板参数见原行）。 [quickstart.md，426](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/quickstart.md#L426)

<a id="source-7f603389df9a4f"></a> 在本实现 `LayoutA`。绑定 cutlass::layout::RowMajor（剩余模板参数见原行）。 [quickstart.md，668](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/quickstart.md#L668)

<a id="source-615e4f552baa11"></a> 在本实现 `LayoutA`。绑定 cutlass::layout::RowMajor（剩余模板参数见原行）。 [quickstart.md，668](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/quickstart.md#L668)

<a id="source-9ccc56b2a2bd52"></a> 在本实现 `LayoutB`。绑定 cutlass::layout::ColumnMajor（剩余模板参数见原行）。 [quickstart.md，669](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/quickstart.md#L669)

<a id="source-a9e093c602a060"></a> 在本实现 `LayoutB`。绑定 cutlass::layout::ColumnMajor（剩余模板参数见原行）。 [quickstart.md，669](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/quickstart.md#L669)

<a id="source-5f58d57ed9c509"></a> 在本实现 `LayoutC`。绑定 cutlass::layout::ColumnMajor（剩余模板参数见原行）。 [quickstart.md，670](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/quickstart.md#L670)

<a id="source-551f2f37414f6b"></a> 在本实现 `LayoutC`。绑定 cutlass::layout::ColumnMajor（剩余模板参数见原行）。 [quickstart.md，670](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/quickstart.md#L670)

<a id="source-6468df4c9e08e3"></a> 在本实现 `ALayout`。绑定 SM70_8x4_Col（剩余模板参数见原行）。 [0t_mma_atom.md，192](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/cute/0t_mma_atom.md#L192)

<a id="source-b5542ee69b1d6e"></a> 在本实现 `BLayout`。绑定 SM70_8x4_Col（剩余模板参数见原行）。 [0t_mma_atom.md，193](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/cute/0t_mma_atom.md#L193)

<a id="source-5cc689656758d8"></a> 在本实现 `CLayout`。绑定 SM70_8x8_32b（剩余模板参数见原行）。 [0t_mma_atom.md，194](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/cute/0t_mma_atom.md#L194)

<a id="source-3770930569be1d"></a> 在本实现 `CLayout`。绑定 Layout（剩余模板参数见原行）。 [0t_mma_atom.md，263](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/cute/0t_mma_atom.md#L263)

<a id="source-d8045ea33637dd"></a> 在本实现 `CLayout`。绑定 Layout（剩余模板参数见原行）。 [0t_mma_atom.md，288](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/cute/0t_mma_atom.md#L288)

<a id="source-101b4ff19a3922"></a> 在本实现 `CLayout`。绑定 Layout（剩余模板参数见原行）。 [0t_mma_atom.md，306](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/cute/0t_mma_atom.md#L306)

<a id="source-d10e1e252c21ae"></a> 在本实现 `CLayout`。绑定 Layout（剩余模板参数见原行）。 [0t_mma_atom.md，315](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/cute/0t_mma_atom.md#L315)

<a id="source-17d0eaa39c525a"></a> 在本实现 `ALayout`。绑定 Layout（剩余模板参数见原行）。 [0t_mma_atom.md，331](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/cute/0t_mma_atom.md#L331)

<a id="source-743ca94c4fbafc"></a> 在本实现 `BLayout`。绑定 Layout（剩余模板参数见原行）。 [0t_mma_atom.md，339](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/cute/0t_mma_atom.md#L339)

<a id="source-c418db0c9a99b7"></a> 在本实现 `ALayout`。绑定 Layout（剩余模板参数见原行）。 [0t_mma_atom.md，347](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/cute/0t_mma_atom.md#L347)

<a id="source-892ac957b61f70"></a> 在本实现 `BLayout`。绑定 Layout（剩余模板参数见原行）。 [0t_mma_atom.md，355](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/cute/0t_mma_atom.md#L355)

<a id="source-a4feed26d279e3"></a> 在本实现 `CLayout`。绑定 Layout（剩余模板参数见原行）。 [0t_mma_atom.md，396](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/cute/0t_mma_atom.md#L396)

<a id="source-e08f6e7294b0c1"></a> 在本实现 `CLayout`。绑定 Layout（剩余模板参数见原行）。 [0t_mma_atom.md，404](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/cute/0t_mma_atom.md#L404)

<a id="source-f5bea9758e3b76"></a> 在本实现 `CLayout`。绑定 Layout（剩余模板参数见原行）。 [0t_mma_atom.md，412](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/cute/0t_mma_atom.md#L412)

<a id="source-318b8ec4d93aa2"></a> 在本实现 `CLayout`。绑定 Layout（剩余模板参数见原行）。 [0t_mma_atom.md，420](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/cute/0t_mma_atom.md#L420)

<a id="source-46b371faa64887"></a> 在本实现 `CLayout`。绑定 Layout（剩余模板参数见原行）。 [0t_mma_atom.md，428](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/cute/0t_mma_atom.md#L428)

<a id="source-fe1ad00f0c33e4"></a> 在本实现 `ALayout`。绑定 Layout（剩余模板参数见原行）。 [0t_mma_atom.md，440](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/cute/0t_mma_atom.md#L440)

<a id="source-0a6f95c07c7117"></a> 在本实现 `LayoutA`。绑定 gemm::detail::StrideToLayoutTagA_t（剩余模板参数见原行）。 [cutlass_3x_backwards_compatibility.md，383](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/cutlass_3x_backwards_compatibility.md#L383)

<a id="source-a297e93f95fa9e"></a> 在本实现 `LayoutB`。绑定 gemm::detail::StrideToLayoutTagB_t（剩余模板参数见原行）。 [cutlass_3x_backwards_compatibility.md，384](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/cutlass_3x_backwards_compatibility.md#L384)

<a id="source-06d8124fdfbb5f"></a> 在本实现 `LayoutC`。绑定 gemm::detail::StrideToLayoutTagC_t（剩余模板参数见原行）。 [cutlass_3x_backwards_compatibility.md，385](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/cutlass_3x_backwards_compatibility.md#L385)

<a id="source-ed7ee7a6f199ec"></a> 在本实现 `LayoutD`。绑定 gemm::detail::StrideToLayoutTagC_t（剩余模板参数见原行）。 [cutlass_3x_backwards_compatibility.md，386](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/cutlass_3x_backwards_compatibility.md#L386)

<a id="source-66045d02f743d2"></a> 在本实现 `LayoutA`。绑定 cutlass::layout::ColumnMajorTensorOpMultiplicandCongruous（剩余模板参数见原行）。 [gemm_api.md，228](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/gemm_api.md#L228)

<a id="source-d3deceac1a116c"></a> 在本实现 `LayoutB`。绑定 cutlass::layout::RowMajorTensorOpMultiplicandCongruous（剩余模板参数见原行）。 [gemm_api.md，231](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/gemm_api.md#L231)

<a id="source-31aca2e68bc851"></a> 在本实现 `LayoutA`。绑定 cutlass::layout::RowMajor（剩余模板参数见原行）。 [quickstart.md，353](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/quickstart.md#L353)

<a id="source-2035d8f9359524"></a> 在本实现 `LayoutB`。绑定 cutlass::layout::ColumnMajor（剩余模板参数见原行）。 [quickstart.md，358](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/quickstart.md#L358)

<a id="source-83a88c531973cf"></a> 在本实现 `LayoutC`。绑定 cutlass::layout::ColumnMajor（剩余模板参数见原行）。 [quickstart.md，363](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/quickstart.md#L363)

<a id="source-31a7fe1ee3cfe3"></a> 在本实现 `StrideA`。绑定 Gemm::GemmKernel::StrideA（剩余模板参数见原行）。 [quickstart.md，420](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/quickstart.md#L420)

<a id="source-5a36fe1a35d986"></a> 在本实现 `StrideB`。绑定 Gemm::GemmKernel::StrideB（剩余模板参数见原行）。 [quickstart.md，421](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/quickstart.md#L421)

<a id="source-c2f189d761b0b1"></a> 在本实现 `StrideC`。绑定 Gemm::GemmKernel::StrideC（剩余模板参数见原行）。 [quickstart.md，422](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/quickstart.md#L422)

<a id="source-eb78b307e9757b"></a> 在本实现 `StrideD`。绑定 Gemm::GemmKernel::StrideD（剩余模板参数见原行）。 [quickstart.md，423](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/quickstart.md#L423)

[返回接口的参数、形状和实际转调（1）专题](launch-and-data-movement.md#copy) · [GPU Wiki 目录](../../README.md)
