# PORTABLE · 读具名调用的输入（5）

固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。

<a id="read-8821a5373444af"></a> `left_inverse`。为给定 layout 构造左逆，在对应定义域内恢复坐标。实际传入 `tile2mma`。 为给定 layout 构造左逆，在对应定义域内恢复坐标。实际传入 `data_layout`。 为给定 layout 构造左逆，在对应定义域内恢复坐标。实际传入 `tile2data`。 [copy_atom.hpp 第 462 行等 3 处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/copy_atom.hpp#L462)

<a id="read-6d980fbc99ea2a"></a> `left_inverse`。为给定 layout 构造左逆，在对应定义域内恢复坐标。实际传入 `tile2mma`。 为给定 layout 构造左逆，在对应定义域内恢复坐标。实际传入 `data_layout`。 为给定 layout 构造左逆，在对应定义域内恢复坐标。实际传入 `tile2data`。 [copy_atom.hpp 第 479 行等 3 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_atom.hpp#L479)

<a id="read-87c8e41bb9e693"></a> `local_partition`。按线程映射和线程坐标选局部分片。实际传入 `gA, tA, tx`。 按线程映射和线程坐标选局部分片。实际传入 `gB, tB, tx`。 按线程映射和线程坐标选局部分片。实际传入 `cA, tA, tx`。 按线程映射和线程坐标选局部分片。实际传入 `sA, tA, tx`。 按线程映射和线程坐标选局部分片。实际传入 `sB, tB, tx`。 按线程映射和线程坐标选局部分片。实际传入 `cB, tB, tx`。 [mat_transpose_cute.cu 第 43 行等 9 处](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/mat_transpose_cute.cu#L43)

<a id="read-bec9d472dfee01"></a> `local_tile`。由 tile 形状和坐标选取整体 tensor 的子区域；逻辑边界仍应显式谓词化。实际传入 `Q, make_shape(_1{}, _1{}, Int<BlockQO>{}, Int<HeadDim>{}), make_coord(bx, by, bz, 0)`。 由 tile 形状和坐标选取整体 tensor 的子区域；逻辑边界仍应显式谓词化。实际传入 `O, make_shape(_1{}, _1{}, Int<BlockQO>{}, Int<HeadDim>{}), make_coord(bx, by, bz, 0)`。 由 tile 形状和坐标选取整体 tensor 的子区域；逻辑边界仍应显式谓词化。实际传入 `K, make_shape(_1{}, _1{}, Int<BlockKV>{}, Int<HeadDim>{}), make_coord(bx, by, _, 0)`。 由 tile 形状和坐标选取整体 tensor 的子区域；逻辑边界仍应显式谓词化。实际传入 `V, make_shape(_1{}, _1{}, Int<BlockKV>{}, Int<HeadDim>{}), make_coord(bx, by, _, 0)`。 [flash_attn_cute.cu 第 125 行等 4 处](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/cutlass/flash_attn_cute.cu#L125)

<a id="read-d106e5a557135e"></a> `local_tile`。由 tile 形状和坐标选取整体 tensor 的子区域；逻辑边界仍应显式谓词化。实际传入 `mA, make_shape(Int<BLK_M>{}, Int<BLK_N>{}), make_coord(bx, by)`。 由 tile 形状和坐标选取整体 tensor 的子区域；逻辑边界仍应显式谓词化。实际传入 `mB, make_shape(Int<BLK_N>{}, Int<BLK_M>{}), make_coord(by, bx)`。 由 tile 形状和坐标选取整体 tensor 的子区域；逻辑边界仍应显式谓词化。实际传入 `make_identity_tensor(mA.shape()), make_shape(Int<BLK_M>{}, Int<BLK_N>{}), make_coord(bx, by)`。 由 tile 形状和坐标选取整体 tensor 的子区域；逻辑边界仍应显式谓词化。实际传入 `make_identity_tensor(mB.shape()), make_shape(Int<BLK_N>{}, Int<BLK_M>{}), make_coord(by, bx)`。 [mat_transpose_cute.cu 第 35 行等 11 处](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/mat_transpose_cute.cu#L35)

<a id="read-89d022f09b50d2"></a> `local_tile`。由 tile 形状和坐标选取整体 tensor 的子区域；逻辑边界仍应显式谓词化。实际传入 `params.dst, block_shape, block_coord`。 [filter_format_transformer.hpp 第 179 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/kernel/filter_format_transformer.hpp#L179)

<a id="read-45454adae560bd"></a> `local_tile`。由 tile 形状和坐标选取整体 tensor 的子区域；逻辑边界仍应显式谓词化。实际传入 `params.dst, block_shape, block_coord`。 [filter_format_transformer.hpp 第 179 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/kernel/filter_format_transformer.hpp#L179)

<a id="read-026a36a8f1bdf7"></a> `local_tile`。由 tile 形状和坐标选取整体 tensor 的子区域；逻辑边界仍应显式谓词化。实际传入 `sV, make_tile(Int<16>{}, Int<32>{}), make_coord(_, _)`。 由 tile 形状和坐标选取整体 tensor 的子区域；逻辑边界仍应显式谓词化。实际传入 `sVt, make_tile(Int<16>{}, Int<32>{}), make_coord(_, _)`。 [test_trans_0189.cu 第 57 行等 2 处](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/utils/test_trans_0189.cu#L57)

<a id="read-d186827d4f47c8"></a> `logical_divide`。把原 mode 按给定 tiler 分解为 tile 内与剩余坐标。实际传入 `make_layout(shape(a)), b`。 [int_tuple.cpp 第 96 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/int_tuple.cpp#L96)

<a id="read-1bc9e543bbe88b"></a> `logical_divide`。把原 mode 按给定 tiler 分解为 tile 内与剩余坐标。实际传入 `make_layout(shape(a)), b`。 [int_tuple.cpp 第 96 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/int_tuple.cpp#L96)

<a id="read-53846b727bd20f"></a> `make_fragment_A`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `ATensor&& atensor`。 构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `partition_A(atensor)`。 [mma_atom.hpp 第 150 行等 2 处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/mma_atom.hpp#L150)

<a id="read-f03b2c7420150d"></a> `make_fragment_A`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `ATensor&& atensor`。 构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `partition_A(atensor)`。 [mma_atom.hpp 第 148 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_atom.hpp#L148)

<a id="read-534a330b886494"></a> `make_fragment_A`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `ATensor&& atensor`。 构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `partition_A(atensor)`。 [mma_atom.hpp 第 148 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_atom.hpp#L148)

<a id="read-7b00fff198bc53"></a> `make_fragment_A`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `ATensor&& atensor`。 构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `partition_A(atensor)`。 [mma_atom.hpp 第 148 行等 2 处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_atom.hpp#L148)

<a id="read-82c194076c855f"></a> `make_fragment_A`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `A`。 [gemm.hpp 第 485 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/gemm.hpp#L485)

<a id="read-5bc234db13e2df"></a> `make_fragment_A`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `A`。 [gemm.hpp 第 485 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/gemm.hpp#L485)

<a id="read-6d8b73447957a3"></a> `make_fragment_A`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `A`。 [gemm.hpp 第 484 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/algorithm/gemm.hpp#L484)

<a id="read-8afca411e7e607"></a> `make_fragment_B`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `BTensor&& btensor`。 构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `partition_B(btensor)`。 [mma_atom.hpp 第 172 行等 2 处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/mma_atom.hpp#L172)

<a id="read-8c6ebc66a55dd2"></a> `make_fragment_B`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `BTensor&& btensor`。 构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `partition_B(btensor)`。 [mma_atom.hpp 第 174 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_atom.hpp#L174)

<a id="read-9144a4b6aa2d0f"></a> `make_fragment_B`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `BTensor&& btensor`。 构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `partition_B(btensor)`。 [mma_atom.hpp 第 174 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_atom.hpp#L174)

<a id="read-7e337fd79fb93f"></a> `make_fragment_B`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `BTensor&& btensor`。 构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `partition_B(btensor)`。 [mma_atom.hpp 第 173 行等 2 处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_atom.hpp#L173)

<a id="read-0f09d52926cdeb"></a> `make_fragment_B`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `B`。 [gemm.hpp 第 486 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/gemm.hpp#L486)

<a id="read-ce8562c226b851"></a> `make_fragment_B`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `B`。 [gemm.hpp 第 486 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/gemm.hpp#L486)

<a id="read-61e1b202638de1"></a> `make_fragment_B`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `B`。 [gemm.hpp 第 485 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/algorithm/gemm.hpp#L485)

<a id="read-4deacbf6987a9d"></a> `make_fragment_C`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `CTensor&& ctensor`。 构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `partition_C(ctensor)`。 [mma_atom.hpp 第 134 行等 2 处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/mma_atom.hpp#L134)

<a id="read-63c1f043d9f16b"></a> `make_fragment_C`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `CTensor&& ctensor`。 构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `partition_C(ctensor)`。 [mma_atom.hpp 第 132 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_atom.hpp#L132)

<a id="read-d134a51acbb885"></a> `make_fragment_C`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `CTensor&& ctensor`。 构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `partition_C(ctensor)`。 [mma_atom.hpp 第 132 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_atom.hpp#L132)

<a id="read-f8affc6f4a13f3"></a> `make_fragment_C`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `CTensor&& ctensor`。 构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `partition_C(ctensor)`。 [mma_atom.hpp 第 132 行等 2 处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_atom.hpp#L132)

<a id="read-3392340a6792c7"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `ComposedLayout<Swizzle<B, M, S>, Offset, Layout> const& layout`。 按操作数分片的形状构造 fragment。实际传入 `layout.layout_b()`。 [swizzle_layout.hpp 第 122 行等 2 处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/swizzle_layout.hpp#L122)

<a id="read-c78618412b65ee"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `ComposedLayout<Swizzle<B, M, S>, Offset, Layout> const& layout`。 按操作数分片的形状构造 fragment。实际传入 `layout.layout_b()`。 [swizzle_layout.hpp 第 122 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/swizzle_layout.hpp#L122)

<a id="read-6357add2879eae"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `ComposedLayout<Swizzle<B, M, S>, Offset, Layout> const& layout`。 按操作数分片的形状构造 fragment。实际传入 `layout.layout_b()`。 [swizzle_layout.hpp 第 122 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/swizzle_layout.hpp#L122)

<a id="read-49a19545d68a99"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `ComposedLayout<Swizzle<B, M, S>, Offset, Layout> const& layout`。 按操作数分片的形状构造 fragment。实际传入 `layout.layout_b()`。 [swizzle_layout.hpp 第 118 行等 2 处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/swizzle_layout.hpp#L118)

<a id="read-04f9f39aab1ae2"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `Cos`。 按操作数分片的形状构造 fragment。实际传入 `Sin`。 按操作数分片的形状构造 fragment。实际传入 `S`。 按操作数分片的形状构造 fragment。实际传入 `S_fp32`。 按操作数分片的形状构造 fragment。实际传入 `rS(_, 0, 0)`。 [rotary.h 第 42 行等 9 处](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/rotary.h#L42)

<a id="read-3dc48fa00ba8d8"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `Layout const& layout`。 按操作数分片的形状构造 fragment。实际传入 `layout`。 按操作数分片的形状构造 fragment。实际传入 `Tensor<Engine, Layout> const& tensor`。 按操作数分片的形状构造 fragment。实际传入 `tensor.layout()`。模板选择 `NewT`。 按操作数分片的形状构造 fragment。实际传入 `tensor.layout()`。模板选择 `typename Engine::value_type`。 [tensor_impl.hpp 第 455 行等 6 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/tensor_impl.hpp#L455)

<a id="read-540c95da8321d7"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `Layout const& layout`。 按操作数分片的形状构造 fragment。实际传入 `layout`。 按操作数分片的形状构造 fragment。实际传入 `Tensor<Engine, Layout> const& tensor`。 按操作数分片的形状构造 fragment。实际传入 `tensor.layout()`。模板选择 `NewT`。 按操作数分片的形状构造 fragment。实际传入 `tensor.layout()`。模板选择 `typename Engine::value_type`。 [tensor_impl.hpp 第 455 行等 6 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/tensor_impl.hpp#L455)

<a id="read-e060777a48f1ba"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `Layout const& layout`。 按操作数分片的形状构造 fragment。实际传入 `layout`。 按操作数分片的形状构造 fragment。实际传入 `Tensor<Engine, Layout> const& tensor`。 按操作数分片的形状构造 fragment。实际传入 `tensor.layout()`。模板选择 `NewT`。 按操作数分片的形状构造 fragment。实际传入 `tensor.layout()`。模板选择 `typename Engine::value_type`。 [tensor_impl.hpp 第 453 行等 6 处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/tensor_impl.hpp#L453)

<a id="read-d48ab2dd5290d6"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `Layout const& layout`。 按操作数分片的形状构造 fragment。实际传入 `layout`。 按操作数分片的形状构造 fragment。实际传入 `Tensor<Engine, Layout> const& tensor`。 按操作数分片的形状构造 fragment。实际传入 `tensor.layout()`。模板选择 `NewT`。 按操作数分片的形状构造 fragment。实际传入 `tensor.layout()`。模板选择 `typename Engine::value_type`。 [tensor.hpp 第 426 行等 6 处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/tensor.hpp#L426)

<a id="read-d0497c717bc14d"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `Layout<Shape, Stride> const& layout`。 按操作数分片的形状构造 fragment。实际传入 `Shape const& shape`。 [layout.hpp 第 417 行等 2 处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/layout.hpp#L417)

<a id="read-93bff3d0094b36"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `Layout<Shape, Stride> const& layout`。 按操作数分片的形状构造 fragment。实际传入 `Shape const& shape`。 [layout.hpp 第 455 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/layout.hpp#L455)

<a id="read-362850cd899ce7"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `Layout<Shape, Stride> const& layout`。 按操作数分片的形状构造 fragment。实际传入 `Shape const& shape`。 [layout.hpp 第 455 行等 2 处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/layout.hpp#L455)

<a id="read-e2f5bdd5eebc97"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `Layout<Shape, Stride> const& layout`。 按操作数分片的形状构造 fragment。实际传入 `Shape const& shape`。 [layout.hpp 第 455 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/layout.hpp#L455)

<a id="read-8fc12b09c9e5b8"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `accum`。 [fp8_accumulation.hpp 第 87 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/fp8_accumulation.hpp#L87)

<a id="read-8c03ec6e8beeb7"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `accum`。 [fp8_accumulation.hpp 第 140 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/fp8_accumulation.hpp#L140)

<a id="read-85e405dd962c90"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `atensor`。模板选择 `FrgTypeA`。 按操作数分片的形状构造 fragment。实际传入 `btensor`。模板选择 `FrgTypeB`。 [mma_atom.hpp 第 163 行等 2 处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/mma_atom.hpp#L163)

<a id="read-4e30ee1cba8f88"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `atensor`。模板选择 `FrgTypeA`。 按操作数分片的形状构造 fragment。实际传入 `btensor`。模板选择 `FrgTypeB`。 [mma_atom.hpp 第 165 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_atom.hpp#L165)

<a id="read-296792cd2ec763"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `atensor`。模板选择 `FrgTypeA`。 按操作数分片的形状构造 fragment。实际传入 `btensor`。模板选择 `FrgTypeB`。 [mma_atom.hpp 第 165 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_atom.hpp#L165)

<a id="read-a336be8d9879f2"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `atensor`。模板选择 `FrgTypeA`。 按操作数分片的形状构造 fragment。实际传入 `btensor`。模板选择 `FrgTypeB`。 [mma_atom.hpp 第 164 行等 2 处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_atom.hpp#L164)

<a id="read-35f2235a1dab7e"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `prev_row_max`。 [flash_attn_cute.cu 第 270 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/cutlass/flash_attn_cute.cu#L270)

<a id="read-d17a83c05f3625"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `rP`。 [flash_fwd_kernel.h 第 351 行等 2 处](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L351)

<a id="read-854a8c4ff430d4"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `row_max`。 按操作数分片的形状构造 fragment。实际传入 `row_sum`。 [softmax.h 第 146 行等 2 处](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/softmax.h#L146)

<a id="read-5077933c072386"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `s2r_thr_copy.partition_D(sV_tile)`。 按操作数分片的形状构造 fragment。实际传入 `r2s_thr_copy.partition_S(sVt_tile)`。 [utils.cuh 第 504 行等 2 处](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/utils/utils.cuh#L504)

<a id="read-bd2c0c1d309198"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `std::declval<FragB>()`。模板选择 `b_view_t`。 [kernel_checkpointing_ssu_common.cuh 第 1394 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L1394)

<a id="read-cc9dbffd254970"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `tAsA`。 按操作数分片的形状构造 fragment。实际传入 `tBsB`。 [sgemm_2.cu 第 113 行等 2 处](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/cute/tutorial/sgemm_2.cu#L113)

<a id="read-6211a828263456"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `tAsA`。 按操作数分片的形状构造 fragment。实际传入 `tBsB`。 [sgemm_2.cu 第 113 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_2.cu#L113)

<a id="read-ea73e138c3a91a"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `tAsA`。 按操作数分片的形状构造 fragment。实际传入 `tBsB`。 [sgemm_2.cu 第 113 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_2.cu#L113)

<a id="read-3177b4c2abddfb"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `tCrC`。 按操作数分片的形状构造 fragment。实际传入 `tCrD`。模板选择 `InputTypeC`。 按操作数分片的形状构造 fragment。实际传入 `tCrA`。模板选择 `InputTypeA`。 按操作数分片的形状构造 fragment。实际传入 `tCrB`。模板选择 `InputTypeB`。 [cooperative_gemm.hpp 第 132 行等 4 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/cooperative_gemm.hpp#L132)

<a id="read-3af43d00192a6b"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `tCrC`。 按操作数分片的形状构造 fragment。实际传入 `tCrD`。模板选择 `InputTypeC`。 按操作数分片的形状构造 fragment。实际传入 `tCrA`。模板选择 `InputTypeA`。 按操作数分片的形状构造 fragment。实际传入 `tCrB`。模板选择 `InputTypeB`。 [cooperative_gemm.hpp 第 132 行等 4 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/cooperative_gemm.hpp#L132)

<a id="read-a0356e4601a285"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `tCsC`。 按操作数分片的形状构造 fragment。实际传入 `tCrC`。 按操作数分片的形状构造 fragment。实际传入 `tCsA`。 按操作数分片的形状构造 fragment。实际传入 `tCsB`。 [cooperative_gemm.hpp 第 128 行等 4 处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/algorithm/cooperative_gemm.hpp#L128)

<a id="read-f205decf13f041"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `tOpQ_gOpQ(_, _, _, 0)`。 按操作数分片的形状构造 fragment。实际传入 `tScale_gScale(_, _, _, 0)`。 按操作数分片的形状构造 fragment。实际传入 `tZero_gZero(_, _, _, 0)`。 按操作数分片的形状构造 fragment。实际传入 `tOpDq_gOpDq(_, _, _, 0)`。 按操作数分片的形状构造 fragment。实际传入 `rmem_op_dq`。模板选择 `ElementScale`。 按操作数分片的形状构造 fragment。实际传入 `rmem_zero`。模板选择 `ElementScale`。 [mixed_dtype_utils.hpp 第 102 行等 6 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L102)

<a id="read-fcdd058c7b35ed"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `tOpQ_gOpQ(_, _, _, 0)`。 按操作数分片的形状构造 fragment。实际传入 `tScale_gScale(_, _, _, 0)`。 按操作数分片的形状构造 fragment。实际传入 `tZero_gZero(_, _, _, 0)`。 按操作数分片的形状构造 fragment。实际传入 `tOpDq_gOpDq(_, _, _, 0)`。 按操作数分片的形状构造 fragment。实际传入 `rmem_op_dq`。模板选择 `ElementScale`。 按操作数分片的形状构造 fragment。实际传入 `rmem_zero`。模板选择 `ElementScale`。 [mixed_dtype_utils.hpp 第 100 行等 6 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L100)

<a id="read-1cda010912189c"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `tOpQ_gOpQ(_, _, _, 0)`。 按操作数分片的形状构造 fragment。实际传入 `tScale_gScale(_, _, _, 0)`。 按操作数分片的形状构造 fragment。实际传入 `tZero_gZero(_, _, _, 0)`。 按操作数分片的形状构造 fragment。实际传入 `tOpDq_gOpDq(_, _, _, 0)`。 按操作数分片的形状构造 fragment。实际传入 `rmem_op_dq`。模板选择 `ElementScale`。 按操作数分片的形状构造 fragment。实际传入 `rmem_zero`。模板选择 `ElementScale`。 [mixed_dtype_utils.hpp 第 108 行等 6 处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L108)

<a id="read-cd030474cb969e"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `tOpQ_gOpQ(_, _, _, 0)`。 按操作数分片的形状构造 fragment。实际传入 `tScale_gScale(_, _, _, 0)`。 按操作数分片的形状构造 fragment。实际传入 `tZero_gZero(_, _, _, 0)`。 按操作数分片的形状构造 fragment。实际传入 `tOpDq_gOpDq(_, _, _, 0)`。 按操作数分片的形状构造 fragment。实际传入 `rmem_op_dq`。模板选择 `ElementScale`。 按操作数分片的形状构造 fragment。实际传入 `rmem_zero`。模板选择 `ElementScale`。 [mixed_dtype_utils.hpp 第 101 行等 6 处](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L101)

<a id="read-a2787f0dd2ae99"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `tOpQ_gOpQ(_, _, _, 0)`。 按操作数分片的形状构造 fragment。实际传入 `tScale_gScale(_, _, _, 0)`。 按操作数分片的形状构造 fragment。实际传入 `tZero_gZero(_, _, _, 0)`。 按操作数分片的形状构造 fragment。实际传入 `tOpDq_gOpDq(_, _, _, 0)`。 按操作数分片的形状构造 fragment。实际传入 `rmem_op_dq`。模板选择 `ElementScale`。 按操作数分片的形状构造 fragment。实际传入 `rmem_zero`。模板选择 `ElementScale`。 [mixed_dtype_utils.hpp 第 101 行等 6 处](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L101)

<a id="read-24f11434c1ac1b"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `tdOgdO`。 按操作数分片的形状构造 fragment。实际传入 `tdOgO`。 按操作数分片的形状构造 fragment。实际传入 `lse`。 [flash_bwd_kernel.h 第 383 行等 3 处](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_kernel.h#L383)

<a id="read-5aac10daa365be"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `tdOgdO`。 按操作数分片的形状构造 fragment。实际传入 `tdOgO`。 按操作数分片的形状构造 fragment。实际传入 `tdQgdQaccum`。 按操作数分片的形状构造 fragment。实际传入 `tdKgdKaccum`。 按操作数分片的形状构造 fragment。实际传入 `tdVgdVaccum`。 [flash_bwd_preprocess_kernel.h 第 120 行等 7 处](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_preprocess_kernel.h#L120)

<a id="read-909819b34eddd7"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `thr_tile_D`。 [tiled_copy.cu 第 115 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/cute/tutorial/tiled_copy.cu#L115)

<a id="read-c1e19aa379e06a"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `thr_tile_D`。 [tiled_copy.cu 第 115 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/tiled_copy.cu#L115)

<a id="read-a4aa46934d7143"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `thr_tile_D`。 [filter_format_transformer.hpp 第 201 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/kernel/filter_format_transformer.hpp#L201)

<a id="read-0e702c97746709"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `thr_tile_D`。 [tiled_copy.cu 第 115 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/tiled_copy.cu#L115)

<a id="read-8ddead29a2d754"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `thr_tile_D`。 [filter_format_transformer.hpp 第 201 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/kernel/filter_format_transformer.hpp#L201)

<a id="read-cf0a99de9a9eb0"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `thr_tile_S`。 [tiled_copy_if.cu 第 124 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/tiled_copy_if.cu#L124)

<a id="read-070e4d116009d5"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `thr_tile_S`。 [tiled_copy_if.cu 第 124 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/tiled_copy_if.cu#L124)

<a id="read-b2d05e8232dbb4"></a> `make_identity_tensor`。生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `Shape const& shape`。 [tensor_impl.hpp 第 497 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/tensor_impl.hpp#L497)

<a id="read-93efa63e7fe096"></a> `make_identity_tensor`。生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `Shape const& shape`。 [tensor_impl.hpp 第 497 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/tensor_impl.hpp#L497)

<a id="read-f7f7da38f346b2"></a> `make_identity_tensor`。生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `Shape const& shape`。 [tensor_impl.hpp 第 495 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/tensor_impl.hpp#L495)

<a id="read-623732cc11b0b9"></a> `make_identity_tensor`。生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `Shape const& shape`。 [tensor.hpp 第 468 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/tensor.hpp#L468)

<a id="read-67cfba8728351e"></a> `make_identity_tensor`。生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `Shape<Int<kBlockM>, Int<kHeadDim>>{}`。 生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `Shape<Int<kBlockN>, Int<kHeadDim>>{}`。 [flash_bwd_preprocess_kernel.h 第 111 行等 3 处](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_preprocess_kernel.h#L111)

<a id="read-cfd82c38af853b"></a> `make_identity_tensor`。生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `gAtt.shape()`。 [kernels.cuh 第 412 行等 8 处](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/kernels.cuh#L412)

<a id="read-fcf9a42bf09283"></a> `make_identity_tensor`。生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `gC.shape()`。 [kernels.cuh 第 760 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/kernels.cuh#L760)

<a id="read-9e4d62227f475e"></a> `make_identity_tensor`。生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `gC.shape()`。 [stem_kernels.cuh 第 851 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/stem_kernels.cuh#L851)

<a id="read-d37d6a79c8656b"></a> `make_identity_tensor`。生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `mA.shape()`。 生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `mB.shape()`。 [mat_transpose_cute.cu 第 39 行等 3 处](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/mat_transpose_cute.cu#L39)

<a id="read-f01f548ec6c747"></a> `make_identity_tensor`。生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `mAux.shape()`。 生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `mCol.shape()`。 生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `mRow.shape()`。 生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `sRows_nm.shape()`。 生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `problem_shape`。 [visitor_store.hpp 第 169 行等 6 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/fusion/visitor_store.hpp#L169)

<a id="read-7dbb8e5abde3fc"></a> `make_identity_tensor`。生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `mAux.shape()`。 生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `mCol.shape()`。 生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `mRow.shape()`。 生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `sRows_nm.shape()`。 生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `problem_shape`。 [visitor_store.hpp 第 163 行等 6 处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/fusion/visitor_store.hpp#L163)

<a id="read-2b2e31882e86ff"></a> `make_identity_tensor`。生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `mAux.shape()`。 生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `mCol.shape()`。 生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `mRow.shape()`。 生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `sRows_nm.shape()`。 生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `problem_shape`。 [visitor_store.hpp 第 169 行等 6 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/fusion/visitor_store.hpp#L169)

<a id="read-81270cf768f971"></a> `make_identity_tensor`。生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `mAux.shape()`。 生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `mRow.shape()`。 生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `mCol.shape()`。 [visitor_load.hpp 第 301 行等 3 处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/fusion/visitor_load.hpp#L301)

<a id="read-1b99a6e72bc5a4"></a> `make_identity_tensor`。生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `mAux.shape()`。 生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `mRow.shape()`。 生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `mCol.shape()`。 [visitor_load.hpp 第 313 行等 3 处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/threadblock/fusion/visitor_load.hpp#L313)

<a id="read-8c3dab655ad5a6"></a> `make_identity_tensor`。生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `mAux.shape()`。 生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `mRow.shape()`。 生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `mCol.shape()`。 [visitor_load.hpp 第 313 行等 3 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/fusion/visitor_load.hpp#L313)

<a id="read-231a1cd9c5e1c9"></a> `make_identity_tensor`。生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `mAux.shape()`。 生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `mRow.shape()`。 生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `mCol.shape()`。 [visitor_load.hpp 第 313 行等 3 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/fusion/visitor_load.hpp#L313)

<a id="read-4647fe7e1e9c0f"></a> `make_identity_tensor`。生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `make_shape( cute::size<0>(sInput), cute::size<1>(sInput))`。 生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `cute::make_shape( cute::size<0>(typename KT::TileShape{}), cute::size<1>(typename KT::TileShape{}))`。 [fused_moe_kernel_routine.cuh 第 171 行等 4 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_routine.cuh#L171)

<a id="read-8e0b0de6b59cde"></a> `make_identity_tensor`。生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `make_shape(BLK_M, BLK_K)`。 生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `make_shape(BLK_N, BLK_K)`。 生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `make_shape(BLK_M, BLK_N)`。 [gemm.hpp 第 607 行等 3 处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/algorithm/gemm.hpp#L607)

[返回PORTABLE 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)
