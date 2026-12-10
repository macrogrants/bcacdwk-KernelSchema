# HOPPER · 读具名调用的输入（1）

固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。

<a id="read-9bcb5a1a44b526"></a> `coalesce`。在兼容形状/步长上合并 mode，保留原有坐标的实际地址。实际传入 `make_layout(get<0, 1>(l), get<2>(acc_layout))`。 [utils.h 第 164 行等 2 处](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/utils.h#L164)

<a id="read-14d64d83189465"></a> `composition`。将两个映射复合，先求内层坐标再应用外层布局。实际传入 `SmemLSESwizzle{}, Layout<Shape<Int<8>, Int<kBlockMSmem>>, Stride<Int<kBlockMSmem>, _1>>{}`。 [flash_fwd_combine_kernel.h 第 98 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_combine_kernel.h#L98)

<a id="read-facd30dd6b4ca6"></a> `composition`。将两个映射复合，先求内层坐标再应用外层布局。实际传入 `SmemLayoutDivideV{}, make_layout(FactoringShapeV{})`。 将两个映射复合，先求内层坐标再应用外层布局。实际传入 `SmemLayoutVt{}, make_ordered_layout(product_each(shape(SmemLayoutV{})), Step<_2, _1, _3>{})`。 将两个映射复合，先求内层坐标再应用外层布局。实际传入 `SmemLayoutDivideVt{}, make_layout(FactoringShapeVt{})`。 [kernel_traits.cuh 第 72 行等 3 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/kernel_traits.cuh#L72)

<a id="read-ae9f88d528ae21"></a> `composition`。将两个映射复合，先求内层坐标再应用外层布局。实际传入 `SmemLayoutdKVTMA{}, make_layout(make_shape(get<2>(TileShape_MNK{}), get<1>(TileShape_MNK{})), make_stride(decltype(get<1>(TileShape_MNK{})){}, _1{}))`。 将两个映射复合，先求内层坐标再应用外层布局。实际传入 `Swizzle<kSwizzle, 3, 3>{}, Layout<Shape<Int<8>, Int<kBlockKSmem>>, Stride<Int<kBlockKSmem>, _1>>{}`。 将两个映射复合，先求内层坐标再应用外层布局。实际传入 `SmemLayoutdKV{}, make_layout(make_shape(get<2>(TileShape_MNK{}), get<1>(TileShape_MNK{})), make_stride(decltype(get<1>(TileShape_MNK{})){}, _1{}))`。 [epilogue_bwd.hpp 第 55 行等 3 处](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_bwd.hpp#L55)

<a id="read-179579b1d463ba"></a> `composition`。将两个映射复合，先求内层坐标再应用外层布局。实际传入 `Swizzle<kSwizzle, 3, 3>{}, Layout<Shape<Int<8>, Int<kBlockKSmem>>, Stride<Int<kBlockKSmem>, _1>>{}`。 将两个映射复合，先求内层坐标再应用外层布局。实际传入 `SmemLayoutdQ{}, make_layout(make_shape(get<1>(TileShape_MK{}), get<0>(TileShape_MK{})), make_stride(Int<get<0>(TileShape_MK{})>{}, _1{}))`。 [flash_bwd_postprocess_kernel.h 第 69 行等 2 处](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_postprocess_kernel.h#L69)

<a id="read-ae3f7e34bca1bc"></a> `composition`。将两个映射复合，先求内层坐标再应用外层布局。实际传入 `Swizzle<kSwizzle, kSwizzleBase, kSwizzleBase>{}, Layout<Shape<_8, Int<kBlockKGmem>>, Stride<Int<kBlockKGmem>, _1>>{}`。 [epilogue_fwd.hpp 第 76 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_fwd.hpp#L76)

<a id="read-d94de28e21f046"></a> `composition`。将两个映射复合，先求内层坐标再应用外层布局。实际传入 `layout, make_tuple(_, _, make_layout(stages))`。 [fmha_common.hpp 第 178 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_common.hpp#L178)

<a id="read-452697d1e039fc"></a> `composition`。将两个映射复合，先求内层坐标再应用外层布局。实际传入 `layout, make_tuple(_, _, make_layout(stages))`。 [fmha_common.hpp 第 178 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_common.hpp#L178)

<a id="read-b1e290b0306c48"></a> `composition`。将两个映射复合，先求内层坐标再应用外层布局。实际传入 `layout, make_tuple(_, _, make_layout(stages))`。 [common.hpp 第 107 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/common.hpp#L107)

<a id="read-991ba1fac51942"></a> `composition`。将两个映射复合，先求内层坐标再应用外层布局。实际传入 `swizzle, Layout<Shape<_64, _64>, Stride<_64, _1>>{}`。 将两个映射复合，先求内层坐标再应用外层布局。实际传入 `swizzle, Layout<Shape<_64, _64>, Stride<_1, _64>>{}`。 将两个映射复合，先求内层坐标再应用外层布局。实际传入 `swizzle{}, Layout<Shape<_64, _64>, Stride<_64, _1>>{}`。 将两个映射复合，先求内层坐标再应用外层布局。实际传入 `swizzle{}, Layout<Shape<_64, _64>, Stride<_1, _64>>{}`。 [cooperative_gemm.cu 第 63 行等 4 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/cooperative_gemm.cu#L63)

<a id="read-501b358f55cafb"></a> `composition`。将两个映射复合，先求内层坐标再应用外层布局。实际传入 `swizzle, Layout<Shape<_64, _64>, Stride<_64, _1>>{}`。 将两个映射复合，先求内层坐标再应用外层布局。实际传入 `swizzle, Layout<Shape<_64, _64>, Stride<_1, _64>>{}`。 将两个映射复合，先求内层坐标再应用外层布局。实际传入 `swizzle{}, Layout<Shape<_64, _64>, Stride<_64, _1>>{}`。 将两个映射复合，先求内层坐标再应用外层布局。实际传入 `swizzle{}, Layout<Shape<_64, _64>, Stride<_1, _64>>{}`。 [cooperative_gemm.cu 第 63 行等 4 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/hopper/cooperative_gemm.cu#L63)

<a id="read-1c467fddf4c541"></a> `composition`。将两个映射复合，先求内层坐标再应用外层布局。实际传入 `swizzle, Layout<Shape<_64, _64>, Stride<_64, _1>>{}`。 将两个映射复合，先求内层坐标再应用外层布局。实际传入 `swizzle, Layout<Shape<_64, _64>, Stride<_1, _64>>{}`。 将两个映射复合，先求内层坐标再应用外层布局。实际传入 `swizzle{}, Layout<Shape<_64, _64>, Stride<_64, _1>>{}`。 将两个映射复合，先求内层坐标再应用外层布局。实际传入 `swizzle{}, Layout<Shape<_64, _64>, Stride<_1, _64>>{}`。 [cooperative_gemm.cu 第 63 行等 4 处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/hopper/cooperative_gemm.cu#L63)

<a id="read-763465faabfeaf"></a> `consumer_wait`。等当前 stage 的满屏障达到所需 phase。实际传入 `pipeline_k, smem_pipe_read_k`。 等当前 stage 的满屏障达到所需 phase。实际传入 `pipeline_v, smem_pipe_read_v`。 [mainloop_mma.cuh 第 74 行等 8 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/mainloop_mma.cuh#L74)

<a id="read-b93f615ee44296"></a> `consumer_wait`。等当前 stage 的满屏障达到所需 phase。实际传入 `pipeline_k, smem_pipe_read_k`。 等当前 stage 的满屏障达到所需 phase。实际传入 `pipeline_vt, smem_pipe_read_v`。 [mainloop_mma.cuh 第 72 行等 6 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/mainloop_mma.cuh#L72)

<a id="read-102a4cbcaa4449"></a> `consumer_wait`。等当前 stage 的满屏障达到所需 phase。实际传入 `pipeline_kv, smem_pipe_read_kv`。 等当前 stage 的满屏障达到所需 phase。实际传入 `pipeline_q, smem_pipe_read_q`。 [mla_hopper.cuh 第 958 行等 6 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/mla_hopper.cuh#L958)

<a id="read-ebfc533c1527dd"></a> `copy_if`。仅对谓词为真的逻辑位置搬运，边缘处理要与实际分片对齐。实际传入 `tiled_copy_O, predicate_fn, tOrOGroup, tOgOGroup`。 [epilogue.cuh 第 202 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/epilogue.cuh#L202)

<a id="read-d16456b8b9e8b2"></a> `copy_if`。仅对谓词为真的逻辑位置搬运，边缘处理要与实际分片对齐。实际传入 `tiled_copy_O, predicate_fn, tOsOGroup, tOgOGroup`。 仅对谓词为真的逻辑位置搬运，边缘处理要与实际分片对齐。实际传入 `tiled_copy_O, predicate_fn, tOrOGroup, tOgOGroup`。 [epilogue.cuh 第 51 行等 2 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/epilogue.cuh#L51)

<a id="read-6f52de46acf978"></a> `cosize`。从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `gmem_layout`。 [tma_store_testbed.hpp 第 160 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/hopper/tma_store_testbed.hpp#L160)

<a id="read-c171c11f51a214"></a> `cosize`。从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `gmem_layout`。 [tma_mcast_load_testbed.hpp 第 190 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/tma_mcast_load_testbed.hpp#L190)

<a id="read-af3a64d86df29a"></a> `cosize`。从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `gmem_layout`。 [bulk_store.cu 第 108 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/bulk_store.cu#L108)

<a id="read-fd09a8953898fb"></a> `cosize`。从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `gmem_layout`。 [tma_mcast_load_testbed.hpp 第 190 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/hopper/tma_mcast_load_testbed.hpp#L190)

<a id="read-b385221bdb5ecd"></a> `cosize`。从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `gmem_layout`。 [tma_load_testbed.hpp 第 174 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/hopper/tma_load_testbed.hpp#L174)

<a id="read-c218ca3a4dedcc"></a> `cosize`。从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `gmem_layout`。 [tma_store_testbed.hpp 第 160 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/tma_store_testbed.hpp#L160)

<a id="read-f4e686a3b18ff5"></a> `cosize`。从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `gmem_layout`。 [bulk_load.cu 第 126 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/hopper/bulk_load.cu#L126)

<a id="read-92a582f9dea4d7"></a> `cosize`。从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `gmem_layout`。 [tma_load_testbed.hpp 第 174 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/tma_load_testbed.hpp#L174)

<a id="read-770c25fcd155f9"></a> `cosize`。从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `gmem_layout`。 [bulk_store.cu 第 108 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/hopper/bulk_store.cu#L108)

<a id="read-b59070f16e80ef"></a> `cosize`。从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `gmem_layout`。 [tma_load_testbed.hpp 第 174 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/hopper/tma_load_testbed.hpp#L174)

<a id="read-fb14e88391e07b"></a> `cosize`。从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `gmem_layout`。 [bulk_load.cu 第 126 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/bulk_load.cu#L126)

<a id="read-1982d2e3e83675"></a> `cp_async_wait`。按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `kStages - 1`。 [flash_fwd_combine_kernel.h 第 336 行等 2 处](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_combine_kernel.h#L336)

<a id="read-d487044a33e9c2"></a> `elem_less`。逐分量比较逻辑坐标是否位于边界之内。实际传入 `crd, shape(mD_bcl)`。 [reference_ssd_cumsum.hpp 第 172 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/reference/reference_ssd_cumsum.hpp#L172)

<a id="read-a5337c9908026c"></a> `elem_less`。逐分量比较逻辑坐标是否位于边界之内。实际传入 `get<0>(s_coords), valid_qo_tile_size`。 [epilogue.cuh 第 49 行等 2 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/epilogue.cuh#L49)

<a id="read-97901f3faff944"></a> `elem_less`。逐分量比较逻辑坐标是否位于边界之内。实际传入 `get<0>(s_coords), valid_qo_tile_size`。 [epilogue.cuh 第 200 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/epilogue.cuh#L200)

<a id="read-c328be018ac664"></a> `elem_less`。逐分量比较逻辑坐标是否位于边界之内。实际传入 `tCcD(i), make_coord(get<0>(residue_mnk), get<1>(residue_mnk))`。 [scatter_epilogue.hpp 第 201 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/52_hopper_gather_scatter_fusion/scatter_epilogue.hpp#L201)

<a id="read-85e7aad43349df"></a> `elem_less`。逐分量比较逻辑坐标是否位于边界之内。实际传入 `tCcD(i), make_coord(get<0>(residue_mnk), get<1>(residue_mnk))`。 [scatter_epilogue.hpp 第 201 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/52_hopper_gather_scatter_fusion/scatter_epilogue.hpp#L201)

<a id="read-12854982635f80"></a> `flat_divide`。把 tile 内和 tile 间分解后展平 mode。实际传入 `mA, cta_tiler`。 把 tile 内和 tile 间分解后展平 mode。实际传入 `mB, cta_tiler`。 [tma_store_testbed.hpp 第 77 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/hopper/tma_store_testbed.hpp#L77)

<a id="read-37ca2aa9d05435"></a> `flat_divide`。把 tile 内和 tile 间分解后展平 mode。实际传入 `mA, cta_tiler`。 把 tile 内和 tile 间分解后展平 mode。实际传入 `mB, cta_tiler`。 [tma_load_testbed.hpp 第 80 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/hopper/tma_load_testbed.hpp#L80)

<a id="read-605e792b1f5267"></a> `flat_divide`。把 tile 内和 tile 间分解后展平 mode。实际传入 `mA, cta_tiler`。 把 tile 内和 tile 间分解后展平 mode。实际传入 `mB, cta_tiler`。 [tma_store_testbed.hpp 第 77 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/tma_store_testbed.hpp#L77)

<a id="read-681ed9db12fb9c"></a> `flat_divide`。把 tile 内和 tile 间分解后展平 mode。实际传入 `mA, cta_tiler`。 把 tile 内和 tile 间分解后展平 mode。实际传入 `mB, cta_tiler`。 [tma_load_testbed.hpp 第 80 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/tma_load_testbed.hpp#L80)

<a id="read-adbc257764e42c"></a> `flat_divide`。把 tile 内和 tile 间分解后展平 mode。实际传入 `mA, cta_tiler`。 把 tile 内和 tile 间分解后展平 mode。实际传入 `mB, cta_tiler`。 [tma_load_testbed.hpp 第 80 行等 2 处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/hopper/tma_load_testbed.hpp#L80)

<a id="read-d37ac3086c5d3b"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `acc_S`。模板选择 `ElementAccumulator`。 按操作数分片的形状构造 fragment。实际传入 `acc_DP`。模板选择 `Element`。 [fmha_collective_bwd_tma_warpspecialized.hpp 第 712 行等 4 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L712)

<a id="read-e380f77a6a66b4"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `acc_S`。模板选择 `ElementAccumulator`。 按操作数分片的形状构造 fragment。实际传入 `acc_DP`。模板选择 `Element`。 [fmha_collective_bwd_tma_warpspecialized.hpp 第 712 行等 4 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L712)

<a id="read-385e8e8de72d04"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `convert_c_layout_to_a_layout(acc.layout(), shape<1>(operand_layout_tv))`。模板选择 `Element`。 [fmha_common.hpp 第 183 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_common.hpp#L183)

<a id="read-009262b464d383"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `convert_c_layout_to_a_layout(acc.layout(), shape<1>(operand_layout_tv))`。模板选择 `Element`。 [fmha_common.hpp 第 183 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_common.hpp#L183)

<a id="read-e2d94b2b33fcf1"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `convert_c_layout_to_a_layout(acc.layout(), shape<1>(operand_layout_tv))`。模板选择 `Element`。 [common.hpp 第 112 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/common.hpp#L112)

<a id="read-0caddb9cbcb43f"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `convert_c_layout_to_a_layout(acc_qk.layout(), shape<1>(typename decltype(tiled_mma_pv)::LayoutA_TV{}))`。模板选择 `Element`。 按操作数分片的形状构造 fragment。实际传入 `layout_qk_input(_, _0{}, _0{})`。模板选择 `Element`。 [fmha_collective_tma.hpp 第 340 行等 3 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_tma.hpp#L340)

<a id="read-379e05f728ff88"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `convert_c_layout_to_a_layout(acc_qk.layout(), shape<1>(typename decltype(tiled_mma_pv)::LayoutA_TV{}))`。模板选择 `Element`。 按操作数分片的形状构造 fragment。实际传入 `layout_qk_input(_, _0{}, _0{})`。模板选择 `Element`。 [fmha_collective_tma.hpp 第 340 行等 3 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_collective_tma.hpp#L340)

<a id="read-6693f4aaf22fcb"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `row_max`。 [softmax.h 第 111 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/softmax.h#L111)

<a id="read-100eb3dc6f0337"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `row_max`。 [attention_updater.cuh 第 195 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/attention_updater.cuh#L195)

<a id="read-09f1ea91717c72"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `size<0>(layout_acc_mn(tiled_mma_pv, acc_pv.layout()))`。模板选择 `MaxType`。 按操作数分片的形状构造 fragment。实际传入 `s_max`。模板选择 `SumType`。 按操作数分片的形状构造 fragment。实际传入 `s_max`。 按操作数分片的形状构造 fragment。实际传入 `a_sum`。 [fmha_collective_softmax.hpp 第 55 行等 5 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_collective_softmax.hpp#L55)

<a id="read-594c854cab68ca"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `size<0>(layout_acc_mn(tiled_mma_pv, acc_pv.layout()))`。模板选择 `MaxType`。 按操作数分片的形状构造 fragment。实际传入 `s_max`。模板选择 `SumType`。 按操作数分片的形状构造 fragment。实际传入 `s_max`。 按操作数分片的形状构造 fragment。实际传入 `a_sum`。 [fmha_collective_softmax.hpp 第 55 行等 5 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_softmax.hpp#L55)

<a id="read-e680f903cc6255"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `tOgO`。 [epilogue.cuh 第 228 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/epilogue.cuh#L228)

<a id="read-c31391a57e7e40"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `tOgO`。 [epilogue.cuh 第 186 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/epilogue.cuh#L186)

<a id="read-b89fd568656891"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `tOgO`。 按操作数分片的形状构造 fragment。实际传入 `tOgdO`。 按操作数分片的形状构造 fragment。实际传入 `tdQgdQaccum`。 [flash_bwd_preprocess_kernel.h 第 183 行等 3 处](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_preprocess_kernel.h#L183)

<a id="read-f04a22a7ebf238"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `tOsO`。 按操作数分片的形状构造 fragment。实际传入 `tOgO`。 [epilogue_fwd.hpp 第 340 行等 2 处](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_fwd.hpp#L340)

<a id="read-97204e381ec042"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `tQsQ(_, m, k)`。 按操作数分片的形状构造 fragment。实际传入 `sQ_copy(_, row, col_idx_left)`。 按操作数分片的形状构造 fragment。实际传入 `rQ_left`。 按操作数分片的形状构造 fragment。实际传入 `tKsK(_, m, k)`。 按操作数分片的形状构造 fragment。实际传入 `sK_copy(_, row, col_idx_left)`。 按操作数分片的形状构造 fragment。实际传入 `rK_left`。 [rotary.h 第 296 行等 6 处](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/rotary.h#L296)

<a id="read-a2561a57debf81"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `tdKVgdV`。 按操作数分片的形状构造 fragment。实际传入 `tdKVgdK`。 [epilogue_bwd.hpp 第 242 行等 3 处](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_bwd.hpp#L242)

<a id="read-617dd47dc2ff01"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `tdQsdQ`。 [flash_bwd_postprocess_kernel.h 第 237 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_postprocess_kernel.h#L237)

<a id="read-0eb8f993407eb1"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `tensor`。模板选择 `float`。 [utils.h 第 645 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/utils.h#L645)

<a id="read-63cbcfe49d50f8"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `ts2rsLSE`。 按操作数分片的形状构造 fragment。实际传入 `tOrOpartial_layout`。模板选择 `ElementPartial`。 按操作数分片的形状构造 fragment。实际传入 `tOrOpartial`。模板选择 `float`。 [flash_fwd_combine_kernel.h 第 342 行等 3 处](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_combine_kernel.h#L342)

<a id="read-e538317c3feef3"></a> `make_identity_tensor`。生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `Shape<Int<!SwapAB ? kBlockM : kBlockN>, Int<!SwapAB ? kBlockN : kBlockM>>{}`。 [mask.h 第 57 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mask.h#L57)

<a id="read-e2cfb6c788b8c4"></a> `make_identity_tensor`。生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `Shape<Int<kBlockMN>, Int<kHeadDim / 2>>{}`。 生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `Shape<Int<kBlockMN>, Int<kHeadDim>>{}`。 [rotary.h 第 118 行等 9 处](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/rotary.h#L118)

<a id="read-1fe5be3c570385"></a> `make_identity_tensor`。生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `Shape<Int<kBlockN>, Int<kHeadDim>>{}`。 生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `Shape<Int<kBlockN>, Int<kHeadDimV>>{}`。 [paged_kv.h 第 63 行等 8 处](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/paged_kv.h#L63)

<a id="read-609a536f4c31f5"></a> `make_identity_tensor`。生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `TileShape_MK{}`。 [flash_bwd_preprocess_kernel.h 第 175 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_preprocess_kernel.h#L175)

<a id="read-35bb8dc65ef145"></a> `make_identity_tensor`。生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `TileShape_MK{}`。 [flash_bwd_postprocess_kernel.h 第 238 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_postprocess_kernel.h#L238)

<a id="read-254a5e64738688"></a> `make_identity_tensor`。生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `gK_tiled.shape()`。 生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `gV_tiled.shape()`。 [sparse_mainloop.cuh 第 243 行等 2 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/sparse_mainloop.cuh#L243)

<a id="read-581d2f23352786"></a> `make_identity_tensor`。生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `gO.shape()`。 生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `select<0, 1>(TileShape_PDV{})`。 [epilogue.cuh 第 31 行等 3 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/epilogue.cuh#L31)

<a id="read-f8c28d0089395e"></a> `make_identity_tensor`。生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `make_shape(1, 1)`。 [fmha_bwd_reference.hpp 第 76 行等 3 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/reference/fmha_bwd_reference.hpp#L76)

<a id="read-1a57170ffb30b1"></a> `make_identity_tensor`。生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `make_shape(1, 1)`。 [fmha_bwd_reference.hpp 第 76 行等 3 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/reference/fmha_bwd_reference.hpp#L76)

<a id="read-6f783d4a8bf53c"></a> `make_identity_tensor`。生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `make_shape(1, 1)`。 [fmha_reference.hpp 第 62 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/reference/fmha_reference.hpp#L62)

<a id="read-803d405e6e2b3a"></a> `make_identity_tensor`。生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `make_shape(1, 1)`。 [fmha_reference.hpp 第 62 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/reference/fmha_reference.hpp#L62)

<a id="read-91b78743f41c38"></a> `make_identity_tensor`。生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `make_shape(CTA_KV, HEAD_DIM)`。 [mainloop_sparse_load.cuh 第 240 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/mainloop_sparse_load.cuh#L240)

<a id="read-2b8e88db461b9d"></a> `make_identity_tensor`。生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `make_shape(size<0>(sLSE), size<1>(sLSE))`。 生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `TileShape_MK{}`。 [flash_fwd_combine_kernel.h 第 239 行等 2 处](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_combine_kernel.h#L239)

<a id="read-ff84f2f1c1450d"></a> `make_identity_tensor`。生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `make_shape(size<0>(sQ), size<1>(sQ))`。 生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `Shape<Int<kBlockM>, Int<kHeadDim>>{}`。 [pack_gqa.h 第 88 行等 4 处](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/pack_gqa.h#L88)

<a id="read-ce55a741b40c01"></a> `make_identity_tensor`。生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `make_shape(unwrap(shape<0>(gD)), unwrap(shape<1>(gD)))`。 [scatter_epilogue.hpp 第 194 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/52_hopper_gather_scatter_fusion/scatter_epilogue.hpp#L194)

<a id="read-d696d7d3e6be0c"></a> `make_identity_tensor`。生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `make_shape(unwrap(shape<0>(gD)), unwrap(shape<1>(gD)))`。 [scatter_epilogue.hpp 第 194 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/52_hopper_gather_scatter_fusion/scatter_epilogue.hpp#L194)

<a id="read-3d801b5ea96887"></a> `make_identity_tensor`。生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `select<0, 1>(TileShape_MNK_PV{})`。 [epilogue_fwd.hpp 第 284 行等 3 处](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_fwd.hpp#L284)

<a id="read-b5360951989939"></a> `make_identity_tensor`。生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `select<0, 1>(TileShape_QKD{})`。 [mainloop_mma.cuh 第 147 行等 4 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/mainloop_mma.cuh#L147)

<a id="read-6874dd43b8f644"></a> `make_identity_tensor`。生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `select<0, 1>(TileShape_QKD{})`。 [mainloop_mma.cuh 第 97 行等 3 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/mainloop_mma.cuh#L97)

<a id="read-a0016ca109508e"></a> `make_identity_tensor`。生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `select<0, 2>(TileShape_QKD{})`。 生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `gO.shape()`。 [epilogue.cuh 第 134 行等 2 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/epilogue.cuh#L134)

<a id="read-0a68d863af9c1e"></a> `make_identity_tensor`。生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `select<1, 2>(TileShape_MNK{})`。 [epilogue_bwd.hpp 第 244 行等 2 处](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_bwd.hpp#L244)

<a id="read-9e27cbcb1dce1b"></a> `make_identity_tensor`。生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `shape(mD_bcl)`。 [reference_ssd_cumsum.hpp 第 145 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/reference/reference_ssd_cumsum.hpp#L145)

<a id="read-4ca7ee744ecd94"></a> `make_identity_tensor`。生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `take<0, 2>(TileShapeNM{})`。 [fmha_collective_bwd_tma_warpspecialized.hpp 第 652 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L652)

<a id="read-b3e6929c501812"></a> `make_identity_tensor`。生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `take<0, 2>(TileShapeNM{})`。 [fmha_collective_bwd_tma_warpspecialized.hpp 第 652 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L652)

<a id="read-7f95f4c3c37eda"></a> `make_identity_tensor`。生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `take<0, 2>(TileShapeQK{})`。 [fmha_collective_tma.hpp 第 306 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_tma.hpp#L306)

<a id="read-b9eac51f65c29b"></a> `make_identity_tensor`。生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `take<0, 2>(TileShapeQK{})`。 [fmha_collective_tma_warpspecialized.hpp 第 382 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_tma_warpspecialized.hpp#L382)

<a id="read-3f8c9564ba6e06"></a> `make_identity_tensor`。生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `take<0, 2>(TileShapeQK{})`。 [fmha_collective_tma_warpspecialized.hpp 第 382 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_collective_tma_warpspecialized.hpp#L382)

<a id="read-89f55d415f6fde"></a> `make_identity_tensor`。生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `take<0, 2>(TileShapeQK{})`。 [fmha_collective_tma.hpp 第 306 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_collective_tma.hpp#L306)

<a id="read-42f0dd73dfbbb9"></a> `make_identity_tensor`。生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `take<0, 2>(tile_shape)`。 [fmha_epilogue.hpp 第 115 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_epilogue.hpp#L115)

<a id="read-5949b766fce26a"></a> `make_identity_tensor`。生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `take<0, 2>(tile_shape)`。 [fmha_epilogue.hpp 第 115 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_epilogue.hpp#L115)

<a id="read-6bfd1fa39a2e75"></a> `make_layout`。从 shape、stride 构造坐标到偏移的映射。实际传入 `128, GenColMajor{}`。 从 shape、stride 构造坐标到偏移的映射。实际传入 `384, GenColMajor{}`。 从 shape、stride 构造坐标到偏移的映射。实际传入 `make_shape(32,32), GenColMajor{}`。 从 shape、stride 构造坐标到偏移的映射。实际传入 `make_shape(32,32), make_stride(Int<1>{}, 1024)`。 从 shape、stride 构造坐标到偏移的映射。实际传入 `make_shape(32,32), GenRowMajor{}`。 从 shape、stride 构造坐标到偏移的映射。实际传入 `make_shape(32,32), make_stride(1024, Int<1>{})`。 从 shape、stride 构造坐标到偏移的映射。实际传入 `make_shape(2*uint32_t(size<0>(smem_layout)), 2*uint32_t(size<1>(smem_layout))), GenColMajor{}`。 从 shape、stride 构造坐标到偏移的映射。实际传入 `make_shape(2*uint32_t(size<0>(smem_layout)), 2*uint32_t(size<1>(smem_layout))), GenRowMajor{}`。 从 shape、stride 构造坐标到偏移的映射。实际传入 `make_shape(int(size<0>(smem_layout)), int(size<1>(smem_layout))), GenColMajor{}`。 从 shape、stride 构造坐标到偏移的映射。实际传入 `make_shape(int(size<0>(smem_layout)), int(size<1>(smem_layout))), GenRowMajor{}`。 从 shape、stride 构造坐标到偏移的映射。实际传入 `make_shape(128, 64, 5)`。 从 shape、stride 构造坐标到偏移的映射。实际传入 `Shape<_64, _32>{}`。 从 shape、stride 构造坐标到偏移的映射。实际传入 `make_shape(make_shape(80,40),make_shape(32,12))`。 从 shape、stride 构造坐标到偏移的映射。实际传入 `Shape<_128, _64>{}`。 从 shape、stride 构造坐标到偏移的映射。实际传入 `make_shape(make_shape(32,32,32),make_shape(32,12))`。 从 shape、stride 构造坐标到偏移的映射。实际传入 `Shape<_128, _32>{}`。 从 shape、stride 构造坐标到偏移的映射。实际传入 `make_shape(make_shape(32,3,2,2),make_shape(32,4,2))`。 从 shape、stride 构造坐标到偏移的映射。实际传入 `Shape<_32, _64>{}`。 从 shape、stride 构造坐标到偏移的映射。实际传入 `make_shape(make_shape(64,3,2,2),make_shape(32,4,2))`。 从 shape、stride 构造坐标到偏移的映射。实际传入 `Shape<_96, _64>{}`。 从 shape、stride 构造坐标到偏移的映射。实际传入 `make_shape(make_shape(64,3,2,3,2),make_shape(32,4,2,2))`。 从 shape、stride 构造坐标到偏移的映射。实际传入 `Shape<_32, _32>{}`。 从 shape、stride 构造坐标到偏移的映射。实际传入 `make_shape (  128, make_shape (_4{},  128)), make_stride( _4{}, make_stride(_1{},  512))`。 从 shape、stride 构造坐标到偏移的映射。实际传入 `make_shape (_32{}, make_shape (_4{},  _32{})), make_stride( _4{}, make_stride(_1{}, _128{}))`。 从 shape、stride 构造坐标到偏移的映射。实际传入 `make_shape (make_shape (_4{},   128),   128), make_stride(make_stride(_1{},   512),   _4{})`。 从 shape、stride 构造坐标到偏移的映射。实际传入 `make_shape (make_shape (_4{},  _32{}), _32{}), make_stride(make_stride(_1{}, _128{}),  _4{})`。 从 shape、stride 构造坐标到偏移的映射。实际传入 `make_shape (  128, make_shape (_32{},   4)), make_stride( _1{}, make_stride( _0{}, 128))`。 从 shape、stride 构造坐标到偏移的映射。实际传入 `make_shape (_64{}, make_shape (_32{}     )), make_stride( _1{}, make_stride( _0{}     ))`。 从 shape、stride 构造坐标到偏移的映射。实际传入 `make_shape (make_shape (_32{},_4{},     4), _32{}, make_shape (_4{},      4)), make_stride(make_stride(_16{},_4{},  2048),  _0{}, make_stride(_1{}, _512{}))`。 从 shape、stride 构造坐标到偏移的映射。实际传入 `make_shape (make_shape (_32{},_4{}       ), _32{}, make_shape (_4{}        )), make_stride(make_stride(_16{},_4{}       ),  _0{}, make_stride(_1{}        ))`。 从 shape、stride 构造坐标到偏移的映射。实际传入 `make_shape(64, 64)`。 [tma_load.cu 第 71 行等 31 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/tma_load.cu#L71)

[返回HOPPER 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)
