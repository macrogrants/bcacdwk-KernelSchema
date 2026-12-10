# SM100 gemm · 编译时的形状与类型条件（1）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## copy_traits_sm100 · `::copy_unpack`

<a id="gate-b57ec1e19dace583"></a> `coalesce(layout(dst))` 必须等于 `coalesce(upcast<sizeof_bits<DstType>::value>(typename Copy_Traits<CopyOp>::ValID{}))`。 [cutlass@f3fde583 第 438 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits_sm100.hpp#L438)

<a id="gate-49e55d4a502b54a3"></a> `coalesce(layout(src))` 必须等于 `coalesce(upcast<sizeof_bits<SrcType>::value>(typename Copy_Traits<CopyOp>::ValID{}))`。 [cutlass@f3fde583 第 387 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits_sm100.hpp#L387)

<a id="gate-db3be7843e79a298"></a> `TD` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 384 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits_sm100.hpp#L384)

<a id="gate-22455e271f4b2c6a"></a> `TS` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 427 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits_sm100.hpp#L427)

<a id="gate-4a2ce66bd1e14684"></a> `TS` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 3530 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits_sm100.hpp#L3530)

<a id="gate-c0c2b879549a8006"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 428 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits_sm100.hpp#L428)

<a id="gate-3637da9c7bcd262d"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 3531 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits_sm100.hpp#L3531)

<a id="gate-d2e7284306ca4069"></a> `TS` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 383 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits_sm100.hpp#L383)

<a id="gate-2d25236e4fa60965"></a> `size(rD)` 必须等于 `Int<RegNumDst>{}`。 [cutlass@f3fde583 第 396 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits_sm100.hpp#L396)

<a id="gate-9047be636a05cf92"></a> `size(rS)` 必须等于 `Int<RegNumSrc>{}`。 [cutlass@f3fde583 第 434 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits_sm100.hpp#L434)

## copy_traits_sm100 · `::make_tmem_copy`

<a id="gate-491640c34ad9d7ff"></a> `TEngine` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 291 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits_sm100.hpp#L291)

<a id="gate-4fcf572a7468a497"></a> `TEngine` 必须满足Tensor Memory条件。 [cutlass@df18f5e4 第 344 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm100.hpp#L344)

<a id="gate-5e3b51222fdee140"></a> `sizeof_bits_v<CopyT>` 必须等于 `sizeof_bits_v<T>`。 [cutlass@f3fde583 第 294 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits_sm100.hpp#L294)

<a id="gate-7b6a2404003b4098"></a> `sizeof_bits_v<CopyT>` 必须等于 `sizeof_bits_v<T>`。 [cutlass@df18f5e4 第 347 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm100.hpp#L347)

## copy_traits_sm100 · `::make_tmem_warp_partitioner`

<a id="gate-9a19ba2efeaed1b7"></a> `TEngine` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 330 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits_sm100.hpp#L330)

<a id="gate-ad9d29ae315be316"></a> `TEngine` 必须满足Tensor Memory条件。 [cutlass@df18f5e4 第 383 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm100.hpp#L383)

## copy_traits_sm100 · `::make_utccp_copy`

<a id="gate-35a1f2ddae689bae"></a> `TEngine` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 3782 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits_sm100.hpp#L3782)

<a id="gate-faf970bb8d2d9a86"></a> `TEngine` 必须满足Tensor Memory条件。 [cutlass@df18f5e4 第 3761 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm100.hpp#L3761)

## copy_traits_sm100 · `::op_repeater`

<a id="gate-75a6d1b37542ae00"></a> 当 `条件分支 (cute::is_same_v<CopyOp, SM100_TMEM_LOAD_16dp256b1x>)，前项的 else 分支，条件分支 (cute::is_same_v<CopyOp, SM100_TMEM_LOAD_16dp256b1x_16b>)，前项的 else 分支，条件分支 (cute::is_same_v<CopyOp, SM100_TMEM_LOAD_16dp128b1x>)，前项的 else 分支，条件分支 (cute::is_same_v<CopyOp, SM100_TMEM_LOAD_16dp128b1x_16b>)，前项的 else 分支，条件分支 (cute::is_same_v<CopyOp, SM100_TMEM_LOAD_16dp64b1x>)，前项的 else 分支，条件分支 (cute::is_same_v<CopyOp, SM100_TMEM_LOAD_16dp64b1x_16b>)，前项的 else 分支，条件分支 (cute::is_same_v<CopyOp, SM100_TMEM_LOAD_16dp32b1x>)，前项的 else 分支，条件分支 (cute::is_same_v<CopyOp, SM100_TMEM_LOAD_16dp32b1x_16b>)，前项的 else 分支，条件分支 (cute::is_same_v<CopyOp, SM100_TMEM_LOAD_32dp32b1x>)，前项的 else 分支，条件分支 (cute::is_same_v<CopyOp, SM100_TMEM_LOAD_32dp32b1x_16b>)，前项的 else 分支，条件分支 (cute::is_same_v<CopyOp, SM100_TMEM_STORE_16dp256b1x>)，前项的 else 分支，条件分支 (cute::is_same_v<CopyOp, SM100_TMEM_STORE_16dp256b1x_16b>)，前项的 else 分支，条件分支 (cute::is_same_v<CopyOp, SM100_TMEM_STORE_16dp128b1x>)，前项的 else 分支，条件分支 (cute::is_same_v<CopyOp, SM100_TMEM_STORE_16dp128b1x_16b>)，前项的 else 分支，条件分支 (cute::is_same_v<CopyOp, SM100_TMEM_STORE_16dp64b1x>)，前项的 else 分支，条件分支 (cute::is_same_v<CopyOp, SM100_TMEM_STORE_16dp64b1x_16b>)，前项的 else 分支，条件分支 (cute::is_same_v<CopyOp, SM100_TMEM_STORE_16dp32b1x>)，前项的 else 分支，条件分支 (cute::is_same_v<CopyOp, SM100_TMEM_STORE_16dp32b1x_16b>)，前项的 else 分支，条件分支 (cute::is_same_v<CopyOp, SM100_TMEM_STORE_32dp32b1x>)，前项的 else 分支，条件分支 (cute::is_same_v<CopyOp, SM100_TMEM_STORE_32dp32b1x_16b>)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 3268 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits_sm100.hpp#L3268)

<a id="gate-42a5d1780104b4fa"></a> 当 `条件分支 (cute::is_same_v<CopyOp, SM100_TMEM_LOAD_16dp256b1x>)，前项的 else 分支，条件分支 (cute::is_same_v<CopyOp, SM100_TMEM_LOAD_16dp256b1x_16b>)，前项的 else 分支，条件分支 (cute::is_same_v<CopyOp, SM100_TMEM_LOAD_16dp128b1x>)，前项的 else 分支，条件分支 (cute::is_same_v<CopyOp, SM100_TMEM_LOAD_16dp128b1x_16b>)，前项的 else 分支，条件分支 (cute::is_same_v<CopyOp, SM100_TMEM_LOAD_16dp64b1x>)，前项的 else 分支，条件分支 (cute::is_same_v<CopyOp, SM100_TMEM_LOAD_16dp64b1x_16b>)，前项的 else 分支，条件分支 (cute::is_same_v<CopyOp, SM100_TMEM_LOAD_16dp32b1x>)，前项的 else 分支，条件分支 (cute::is_same_v<CopyOp, SM100_TMEM_LOAD_16dp32b1x_16b>)，前项的 else 分支，条件分支 (cute::is_same_v<CopyOp, SM100_TMEM_LOAD_32dp32b1x>)，前项的 else 分支，条件分支 (cute::is_same_v<CopyOp, SM100_TMEM_LOAD_32dp32b1x_16b>)，前项的 else 分支，条件分支 (cute::is_same_v<CopyOp, SM100_TMEM_STORE_16dp256b1x>)，前项的 else 分支，条件分支 (cute::is_same_v<CopyOp, SM100_TMEM_STORE_16dp256b1x_16b>)，前项的 else 分支，条件分支 (cute::is_same_v<CopyOp, SM100_TMEM_STORE_16dp128b1x>)，前项的 else 分支，条件分支 (cute::is_same_v<CopyOp, SM100_TMEM_STORE_16dp128b1x_16b>)，前项的 else 分支，条件分支 (cute::is_same_v<CopyOp, SM100_TMEM_STORE_16dp64b1x>)，前项的 else 分支，条件分支 (cute::is_same_v<CopyOp, SM100_TMEM_STORE_16dp64b1x_16b>)，前项的 else 分支，条件分支 (cute::is_same_v<CopyOp, SM100_TMEM_STORE_16dp32b1x>)，前项的 else 分支，条件分支 (cute::is_same_v<CopyOp, SM100_TMEM_STORE_16dp32b1x_16b>)，前项的 else 分支，条件分支 (cute::is_same_v<CopyOp, SM100_TMEM_STORE_32dp32b1x>)，前项的 else 分支，条件分支 (cute::is_same_v<CopyOp, SM100_TMEM_STORE_32dp32b1x_16b>)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@df18f5e4 第 925 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm100.hpp#L925)

## copy_traits_sm100 · `::tmem_load_to_store`

<a id="gate-c6be299df4cb1ac1"></a> 当 `条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp256b1x>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp256b1x_16b>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp256b2x>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp256b2x_16b>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp256b4x>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp256b4x_16b>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp256b8x>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp256b8x_16b>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp256b16x>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp256b16x_16b>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp256b32x>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp256b32x_16b>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp128b1x>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp128b1x_16b>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp128b2x>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp128b2x_16b>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp128b4x>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp128b4x_16b>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp128b8x>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp128b8x_16b>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp128b16x>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp128b16x_16b>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp128b32x>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp128b32x_16b>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp128b64x>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp128b64x_16b>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp64b1x>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp64b1x_16b>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp64b2x>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp64b2x_16b>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp64b4x>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp64b4x_16b>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp64b8x>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp64b8x_16b>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp64b16x>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp64b16x_16b>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp64b32x>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp64b32x_16b>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp64b64x>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp64b64x_16b>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp64b128x>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp64b128x_16b>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp32b1x>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp32b1x_16b>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp32b2x>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp32b2x_16b>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp32b4x>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp32b4x_16b>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp32b8x>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp32b8x_16b>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp32b16x>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp32b16x_16b>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp32b32x>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp32b32x_16b>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp32b64x>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp32b64x_16b>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp32b128x>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp32b128x_16b>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_32dp32b1x>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_32dp32b1x_16b>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_32dp32b2x>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_32dp32b2x_16b>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_32dp32b4x>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_32dp32b4x_16b>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_32dp32b8x>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_32dp32b8x_16b>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_32dp32b16x>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_32dp32b16x_16b>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_32dp32b32x>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_32dp32b32x_16b>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_32dp32b64x>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_32dp32b64x_16b>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_32dp32b128x>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_32dp32b128x_16b>)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 3501 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits_sm100.hpp#L3501)

<a id="gate-bdf3cd248f32138d"></a> 当 `条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp256b1x>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp256b1x_16b>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp256b2x>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp256b2x_16b>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp256b4x>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp256b4x_16b>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp256b8x>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp256b8x_16b>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp256b16x>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp256b16x_16b>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp256b32x>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp256b32x_16b>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp128b1x>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp128b1x_16b>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp128b2x>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp128b2x_16b>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp128b4x>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp128b4x_16b>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp128b8x>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp128b8x_16b>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp128b16x>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp128b16x_16b>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp128b32x>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp128b32x_16b>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp128b64x>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp128b64x_16b>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp64b1x>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp64b1x_16b>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp64b2x>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp64b2x_16b>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp64b4x>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp64b4x_16b>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp64b8x>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp64b8x_16b>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp64b16x>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp64b16x_16b>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp64b32x>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp64b32x_16b>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp64b64x>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp64b64x_16b>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp64b128x>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp64b128x_16b>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp32b1x>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp32b1x_16b>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp32b2x>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp32b2x_16b>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp32b4x>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp32b4x_16b>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp32b8x>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp32b8x_16b>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp32b16x>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp32b16x_16b>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp32b32x>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp32b32x_16b>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp32b64x>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp32b64x_16b>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp32b128x>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_16dp32b128x_16b>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_32dp32b1x>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_32dp32b1x_16b>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_32dp32b2x>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_32dp32b2x_16b>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_32dp32b4x>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_32dp32b4x_16b>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_32dp32b8x>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_32dp32b8x_16b>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_32dp32b16x>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_32dp32b16x_16b>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_32dp32b32x>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_32dp32b32x_16b>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_32dp32b64x>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_32dp32b64x_16b>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_32dp32b128x>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM100_TMEM_LOAD_32dp32b128x_16b>)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@df18f5e4 第 1158 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm100.hpp#L1158)

## copy_traits_sm100 · `Copy_Traits<SM100_UTCCP_128dp128bit_1cta>::copy_unpack`

<a id="gate-94bd3480e1ab0a46"></a> `TS` 必须满足寄存器存储条件。 [cutlass@df18f5e4 第 3436 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm100.hpp#L3436)

<a id="gate-1a215ec8b5e51cb5"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@df18f5e4 第 3437 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm100.hpp#L3437)

## copy_traits_sm100 · `Copy_Traits<SM100_UTCCP_128dp128bit_2cta>::copy_unpack`

<a id="gate-880a57edf87dd87a"></a> `TS` 必须满足寄存器存储条件。 [cutlass@df18f5e4 第 3467 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm100.hpp#L3467)

<a id="gate-27b06d0989db7cf6"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@df18f5e4 第 3468 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm100.hpp#L3468)

## copy_traits_sm100 · `Copy_Traits<SM100_UTCCP_128dp256bit_1cta>::copy_unpack`

<a id="gate-4da159c2e6ce0ce3"></a> `TS` 必须满足寄存器存储条件。 [cutlass@df18f5e4 第 3373 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm100.hpp#L3373)

<a id="gate-94db1fcae603bfd5"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@df18f5e4 第 3374 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm100.hpp#L3374)

## copy_traits_sm100 · `Copy_Traits<SM100_UTCCP_128dp256bit_2cta>::copy_unpack`

<a id="gate-5fb3f96d70388602"></a> `TS` 必须满足寄存器存储条件。 [cutlass@df18f5e4 第 3404 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm100.hpp#L3404)

<a id="gate-d731e280fd247e20"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@df18f5e4 第 3405 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm100.hpp#L3405)

## copy_traits_sm100 · `Copy_Traits<SM100_UTCCP_2x64dp128bitlw0123_1cta>::copy_unpack`

<a id="gate-1de9c43378e81a8b"></a> `TS` 必须满足寄存器存储条件。 [cutlass@df18f5e4 第 3716 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm100.hpp#L3716)

<a id="gate-130893021ed70cbe"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@df18f5e4 第 3717 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm100.hpp#L3717)

## copy_traits_sm100 · `Copy_Traits<SM100_UTCCP_2x64dp128bitlw0123_2cta>::copy_unpack`

<a id="gate-7af3c585354240f4"></a> `TS` 必须满足寄存器存储条件。 [cutlass@df18f5e4 第 3748 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm100.hpp#L3748)

<a id="gate-7d052d7375ec12fe"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@df18f5e4 第 3749 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm100.hpp#L3749)

## copy_traits_sm100 · `Copy_Traits<SM100_UTCCP_2x64dp128bitlw0213_1cta>::copy_unpack`

<a id="gate-a0fdcb51722f4795"></a> `TS` 必须满足寄存器存储条件。 [cutlass@df18f5e4 第 3647 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm100.hpp#L3647)

<a id="gate-0bfea00b0bfce37b"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@df18f5e4 第 3648 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm100.hpp#L3648)

## copy_traits_sm100 · `Copy_Traits<SM100_UTCCP_2x64dp128bitlw0213_2cta>::copy_unpack`

<a id="gate-ba48f7f7ca356b99"></a> `TS` 必须满足寄存器存储条件。 [cutlass@df18f5e4 第 3679 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm100.hpp#L3679)

<a id="gate-2ee36819dafc89c3"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@df18f5e4 第 3680 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm100.hpp#L3680)

## copy_traits_sm100 · `Copy_Traits<SM100_UTCCP_4dp256bit_1cta>::copy_unpack`

<a id="gate-3f9d9ba77a6adb24"></a> `TS` 必须满足寄存器存储条件。 [cutlass@df18f5e4 第 3510 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm100.hpp#L3510)

<a id="gate-a6d0cbff9aaf5fb3"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@df18f5e4 第 3511 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm100.hpp#L3511)

## copy_traits_sm100 · `Copy_Traits<SM100_UTCCP_4dp256bit_2cta>::copy_unpack`

<a id="gate-4ffd038d76d0a68f"></a> `TS` 必须满足寄存器存储条件。 [cutlass@df18f5e4 第 3542 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm100.hpp#L3542)

<a id="gate-3d5497cf85e61bcc"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@df18f5e4 第 3543 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm100.hpp#L3543)

## copy_traits_sm100 · `Copy_Traits<SM100_UTCCP_4x32dp128bit_1cta>::copy_unpack`

<a id="gate-1355addd5b2ab765"></a> `TS` 必须满足寄存器存储条件。 [cutlass@df18f5e4 第 3579 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm100.hpp#L3579)

<a id="gate-194e312889d22d72"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@df18f5e4 第 3580 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm100.hpp#L3580)

## copy_traits_sm100 · `Copy_Traits<SM100_UTCCP_4x32dp128bit_2cta>::copy_unpack`

<a id="gate-dedca91414f61704"></a> `TS` 必须满足寄存器存储条件。 [cutlass@df18f5e4 第 3611 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm100.hpp#L3611)

<a id="gate-8996f6a352c6977a"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@df18f5e4 第 3612 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm100.hpp#L3612)

## copy_traits_sm100 · `TMEM_LOAD_Unpack::copy_unpack`

<a id="gate-1df4032d7bfaeec3"></a> `coalesce(layout(src))` 必须等于 `coalesce(upcast<sizeof_bits<SrcType>::value>(typename Copy_Traits<CopyOp>::ValID{}))`。 [cutlass@df18f5e4 第 257 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm100.hpp#L257)

<a id="gate-a5c7c1542d9361e7"></a> `TD` 必须满足寄存器存储条件。 [cutlass@df18f5e4 第 254 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm100.hpp#L254)

<a id="gate-8f1c60be499252dc"></a> `TS` 必须满足Tensor Memory条件。 [cutlass@df18f5e4 第 253 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm100.hpp#L253)

<a id="gate-d3fcb123b79df66a"></a> `size(rD)` 必须等于 `Int<RegNumDst>{}`。 [cutlass@df18f5e4 第 266 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm100.hpp#L266)

## copy_traits_sm100 · `TMEM_STORE_Unpack::copy_unpack`

<a id="gate-40cbd58a6b371a9f"></a> `coalesce(layout(dst))` 必须等于 `coalesce(upcast<sizeof_bits<DstType>::value>(typename Copy_Traits<CopyOp>::ValID{}))`。 [cutlass@df18f5e4 第 303 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm100.hpp#L303)

<a id="gate-12b07a6aa4ddcd19"></a> `TS` 必须满足寄存器存储条件。 [cutlass@df18f5e4 第 292 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm100.hpp#L292)

<a id="gate-4306a4f15c33605b"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@df18f5e4 第 293 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm100.hpp#L293)

<a id="gate-5a6cc0b2297ab433"></a> `size(rS)` 必须等于 `Int<RegNumSrc>{}`。 [cutlass@df18f5e4 第 299 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm100.hpp#L299)

## copy_traits_sm100_im2col · `::make_im2col_tma_atom_A_sm100`

<a id="gate-3cc359cbb2ed6e8e"></a> 当 `编译分支 !defined(__CUDACC_RTC__)，条件分支 (is_same_v<CopyOp, SM90_TMA_LOAD_IM2COL_MULTICAST> &#124;&#124; is_same_v<CopyOp, SM100_TMA_2SM_LOAD_IM2COL_MULTICAST>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM90_TMA_LOAD_IM2COL> &#124;&#124; is_same_v<CopyOp, SM90_TMA_STORE_IM2COL> &#124;&#124; is_same_v<CopyOp, SM100_TMA_2SM_LOAD_IM2COL>)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 420 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits_sm100_im2col.hpp#L420)

## copy_traits_sm100_im2col · `::make_im2col_tma_atom_B_sm100`

<a id="gate-4bd27f223b500896"></a> 当 `编译分支 !defined(__CUDACC_RTC__)，条件分支 (is_same_v<CopyOp, SM90_TMA_LOAD_IM2COL_MULTICAST> &#124;&#124; is_same_v<CopyOp, SM100_TMA_2SM_LOAD_IM2COL_MULTICAST>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM90_TMA_LOAD_IM2COL> &#124;&#124; is_same_v<CopyOp, SM90_TMA_STORE_IM2COL> &#124;&#124; is_same_v<CopyOp, SM100_TMA_2SM_LOAD_IM2COL>)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 478 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits_sm100_im2col.hpp#L478)

## copy_traits_sm100_im2col · `::make_im2col_tma_copy_A_sm100`

<a id="gate-1e65a64c59c81a6a"></a> 当 `编译分支 !defined(__CUDACC_RTC__)，条件分支 (is_same_v<CopyOp, SM90_TMA_LOAD_IM2COL_MULTICAST> &#124;&#124; is_same_v<CopyOp, SM100_TMA_2SM_LOAD_IM2COL_MULTICAST>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM90_TMA_LOAD_IM2COL> &#124;&#124; is_same_v<CopyOp, SM100_TMA_2SM_LOAD_IM2COL>)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 295 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits_sm100_im2col.hpp#L295)

## copy_traits_sm100_im2col · `::make_im2col_tma_copy_B_sm100`

<a id="gate-9e58e6c74f6691e0"></a> 当 `编译分支 !defined(__CUDACC_RTC__)，条件分支 (is_same_v<CopyOp, SM90_TMA_LOAD_IM2COL_MULTICAST> &#124;&#124; is_same_v<CopyOp, SM100_TMA_2SM_LOAD_IM2COL_MULTICAST>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM90_TMA_LOAD_IM2COL> &#124;&#124; is_same_v<CopyOp, SM100_TMA_2SM_LOAD_IM2COL>)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 353 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits_sm100_im2col.hpp#L353)

## copy_traits_sm100_tma · `::make_tma_atom_A_sm100`

<a id="gate-bdd6aeaea5e3a165"></a> 当 `编译分支 !defined(__CUDACC_RTC__)，条件分支 (is_same_v<CopyOp, SM90_TMA_LOAD_MULTICAST> &#124;&#124; is_same_v<CopyOp, SM100_TMA_2SM_LOAD_MULTICAST>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM90_TMA_LOAD> &#124;&#124; is_same_v<CopyOp, SM90_TMA_STORE> &#124;&#124; is_same_v<CopyOp, SM100_TMA_2SM_LOAD>)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 439 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits_sm100_tma.hpp#L439)

<a id="gate-c1cba3515e58ad96"></a> 当 `编译分支 !defined(__CUDACC_RTC__)，条件分支 (is_same_v<CopyOp, SM90_TMA_LOAD_MULTICAST> &#124;&#124; is_same_v<CopyOp, SM100_TMA_2SM_LOAD_MULTICAST>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM90_TMA_LOAD> &#124;&#124; is_same_v<CopyOp, SM90_TMA_STORE> &#124;&#124; is_same_v<CopyOp, SM100_TMA_2SM_LOAD>)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@df18f5e4 第 425 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm100_tma.hpp#L425)

## copy_traits_sm100_tma · `::make_tma_atom_B_sm100`

<a id="gate-85887beba80cc863"></a> 当 `编译分支 !defined(__CUDACC_RTC__)，条件分支 (is_same_v<CopyOp, SM90_TMA_LOAD_MULTICAST> &#124;&#124; is_same_v<CopyOp, SM100_TMA_2SM_LOAD_MULTICAST>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM90_TMA_LOAD> &#124;&#124; is_same_v<CopyOp, SM90_TMA_STORE> &#124;&#124; is_same_v<CopyOp, SM100_TMA_2SM_LOAD>)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 490 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits_sm100_tma.hpp#L490)

<a id="gate-cb1a197c92d1154d"></a> 当 `编译分支 !defined(__CUDACC_RTC__)，条件分支 (is_same_v<CopyOp, SM90_TMA_LOAD_MULTICAST> &#124;&#124; is_same_v<CopyOp, SM100_TMA_2SM_LOAD_MULTICAST>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM90_TMA_LOAD> &#124;&#124; is_same_v<CopyOp, SM90_TMA_STORE> &#124;&#124; is_same_v<CopyOp, SM100_TMA_2SM_LOAD>)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@df18f5e4 第 476 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm100_tma.hpp#L476)

## copy_traits_sm100_tma · `::make_tma_copy_A_sm100`

<a id="gate-fae3e8c584e2ddc3"></a> 当 `编译分支 !defined(__CUDACC_RTC__)，条件分支 (is_same_v<CopyOp, SM90_TMA_LOAD_MULTICAST> &#124;&#124; is_same_v<CopyOp, SM100_TMA_2SM_LOAD_MULTICAST>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM90_TMA_LOAD> &#124;&#124; is_same_v<CopyOp, SM90_TMA_STORE> &#124;&#124; is_same_v<CopyOp, SM100_TMA_2SM_LOAD>)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 300 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits_sm100_tma.hpp#L300)

<a id="gate-1d03d7f1349bb6a0"></a> 当 `编译分支 !defined(__CUDACC_RTC__)，条件分支 (is_same_v<CopyOp, SM90_TMA_LOAD_MULTICAST> &#124;&#124; is_same_v<CopyOp, SM100_TMA_2SM_LOAD_MULTICAST>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM90_TMA_LOAD> &#124;&#124; is_same_v<CopyOp, SM90_TMA_STORE> &#124;&#124; is_same_v<CopyOp, SM100_TMA_2SM_LOAD>)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@df18f5e4 第 286 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm100_tma.hpp#L286)

## copy_traits_sm100_tma · `::make_tma_copy_B_sm100`

<a id="gate-fbabd1a7a1feceb9"></a> 当 `编译分支 !defined(__CUDACC_RTC__)，条件分支 (is_same_v<CopyOp, SM90_TMA_LOAD_MULTICAST> &#124;&#124; is_same_v<CopyOp, SM100_TMA_2SM_LOAD_MULTICAST>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM90_TMA_LOAD> &#124;&#124; is_same_v<CopyOp, SM90_TMA_STORE> &#124;&#124; is_same_v<CopyOp, SM100_TMA_2SM_LOAD>)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 344 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits_sm100_tma.hpp#L344)

<a id="gate-b1a144f1f2d91c94"></a> 当 `编译分支 !defined(__CUDACC_RTC__)，条件分支 (is_same_v<CopyOp, SM90_TMA_LOAD_MULTICAST> &#124;&#124; is_same_v<CopyOp, SM100_TMA_2SM_LOAD_MULTICAST>)，前项的 else 分支，条件分支 (is_same_v<CopyOp, SM90_TMA_LOAD> &#124;&#124; is_same_v<CopyOp, SM90_TMA_STORE> &#124;&#124; is_same_v<CopyOp, SM100_TMA_2SM_LOAD>)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@df18f5e4 第 330 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm100_tma.hpp#L330)

## copy_traits_sm100_tma · `::make_tma_copy_C_sm100`

<a id="gate-8c2e8cb7912edeb8"></a> 当 `编译分支 !defined(__CUDACC_RTC__)` 生效时，以下任选一项：（`CopyOp`、`SM90_TMA_LOAD` 必须满足“类型相同”）；（`CopyOp`、`SM90_TMA_STORE` 必须满足“类型相同”）；（`CopyOp`、`SM100_TMA_2SM_LOAD` 必须满足“类型相同”）。 [cutlass@f3fde583 第 378 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits_sm100_tma.hpp#L378)

<a id="gate-d3a0890aaebb12a8"></a> 当 `编译分支 !defined(__CUDACC_RTC__)` 生效时，以下任选一项：（`CopyOp`、`SM90_TMA_LOAD` 必须满足“类型相同”）；（`CopyOp`、`SM90_TMA_STORE` 必须满足“类型相同”）；（`CopyOp`、`SM100_TMA_2SM_LOAD` 必须满足“类型相同”）。 [cutlass@df18f5e4 第 364 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm100_tma.hpp#L364)

## gemm · `MMA_Traits`

<a id="gate-a7b9f804fc5edfc1"></a> `TA` 必须满足寄存器存储条件。 [FlashMLA@9241ae3e 第 404 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/device/sm100/gemm.cuh#L404)

<a id="gate-e497d0f6958fdca5"></a> `TB` 必须满足寄存器存储条件。 [FlashMLA@9241ae3e 第 299 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/device/sm100/gemm.cuh#L299)

<a id="gate-7b7937c450d1289f"></a> `TB` 必须满足寄存器存储条件。 [FlashMLA@9241ae3e 第 405 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/device/sm100/gemm.cuh#L405)

<a id="gate-c89fd47792c9866d"></a> `TB` 必须满足寄存器存储条件。 [FlashMLA@9241ae3e 第 510 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/device/sm100/gemm.cuh#L510)

<a id="gate-d198410feb99e0b1"></a> `TA` 必须满足Tensor Memory条件。 [FlashMLA@9241ae3e 第 298 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/device/sm100/gemm.cuh#L298)

<a id="gate-7f62853353327dad"></a> `TA` 必须满足Tensor Memory条件。 [FlashMLA@9241ae3e 第 509 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/device/sm100/gemm.cuh#L509)

<a id="gate-57ceee0b6150aa52"></a> `TC` 必须满足Tensor Memory条件。 [FlashMLA@9241ae3e 第 300 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/device/sm100/gemm.cuh#L300)

<a id="gate-6bcf3f7eeb2c9672"></a> `TC` 必须满足Tensor Memory条件。 [FlashMLA@9241ae3e 第 406 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/device/sm100/gemm.cuh#L406)

<a id="gate-0ad2f896f96787f4"></a> `TC` 必须满足Tensor Memory条件。 [FlashMLA@9241ae3e 第 511 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/device/sm100/gemm.cuh#L511)

<a id="gate-f6b299f24a45cb51"></a> `TD` 必须满足Tensor Memory条件。 [FlashMLA@9241ae3e 第 297 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/device/sm100/gemm.cuh#L297)

<a id="gate-6cd432b5c9605a51"></a> `TD` 必须满足Tensor Memory条件。 [FlashMLA@9241ae3e 第 403 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/device/sm100/gemm.cuh#L403)

<a id="gate-3cc2b4749b1764e7"></a> `TD` 必须满足Tensor Memory条件。 [FlashMLA@9241ae3e 第 508 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/device/sm100/gemm.cuh#L508)

## gemm · `MMA_Traits<SM100_MMA_F16BF16_2x1SM_SS_NOELECT<a_type, b_type, c_type, M, N, a_major, b_major, a_neg, b_neg>>`

<a id="gate-a1dcf322d80bec2a"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `16`）。 [FlashMLA@9241ae3e 第 367 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/device/sm100/gemm.cuh#L367)

## gemm · `MMA_Traits<SM100_MMA_F16BF16_2x1SM_TS_NOELECT<a_type, b_type, c_type, M, N, a_major, b_major, a_neg, b_neg, c_sat>>`

<a id="gate-111336c18c54d752"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `16`）。 [FlashMLA@9241ae3e 第 261 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/device/sm100/gemm.cuh#L261)

## gemm · `MMA_Traits<SM100_MMA_F16BF16_SS_NOELECT<a_type, b_type, c_type, M, N, a_major, b_major, a_neg, b_neg>>`

<a id="gate-7da69de1a48d7867"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `16`）。 [FlashMLA@9241ae3e 第 574 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/device/sm100/gemm.cuh#L574)

## gemm · `MMA_Traits<SM100_MMA_F16BF16_SS_NOELECT<a_type, b_type, c_type, M, N, a_major, b_major, a_neg, b_neg>>::mma_unpack`

<a id="gate-7a985aadc4e4d801"></a> `TA` 必须满足寄存器存储条件。 [FlashMLA@9241ae3e 第 611 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/device/sm100/gemm.cuh#L611)

<a id="gate-620ef29907c7ede1"></a> `TB` 必须满足寄存器存储条件。 [FlashMLA@9241ae3e 第 612 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/device/sm100/gemm.cuh#L612)

<a id="gate-58d4b205738153f4"></a> `TC` 必须满足Tensor Memory条件。 [FlashMLA@9241ae3e 第 613 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/device/sm100/gemm.cuh#L613)

<a id="gate-0a57aacef92b3d2d"></a> `TD` 必须满足Tensor Memory条件。 [FlashMLA@9241ae3e 第 610 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/device/sm100/gemm.cuh#L610)

## gemm · `MMA_Traits<SM100_MMA_F16BF16_TS_NOELECT<a_type, b_type, c_type, M, N, a_major, b_major, a_neg, b_neg, c_sat>>`

<a id="gate-5973dbcef55192f6"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `16`）。 [FlashMLA@9241ae3e 第 472 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/device/sm100/gemm.cuh#L472)

## gemm · `MMA_Traits<SM100_MMA_F16BF16_WS_SS_NOELECT<a_type, b_type, c_type, M, N, a_major, b_major, a_neg, b_neg>>`

<a id="gate-435ebfbed977e9b7"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `16`）。 [FlashMLA@9241ae3e 第 154 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/device/sm100/gemm.cuh#L154)

## gemm · `MMA_Traits<SM100_MMA_F16BF16_WS_SS_NOELECT<a_type, b_type, c_type, M, N, a_major, b_major, a_neg, b_neg>>::mma_unpack`

<a id="gate-e957337b8065ca6f"></a> `TA` 必须满足寄存器存储条件。 [FlashMLA@9241ae3e 第 191 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/device/sm100/gemm.cuh#L191)

<a id="gate-36efce2f5ccd31be"></a> `TB` 必须满足寄存器存储条件。 [FlashMLA@9241ae3e 第 192 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/device/sm100/gemm.cuh#L192)

<a id="gate-6095c83c7135a483"></a> `TC` 必须满足Tensor Memory条件。 [FlashMLA@9241ae3e 第 193 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/device/sm100/gemm.cuh#L193)

<a id="gate-7827032c1b0ee94c"></a> `TD` 必须满足Tensor Memory条件。 [FlashMLA@9241ae3e 第 190 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/device/sm100/gemm.cuh#L190)

## gemm · `MMA_Traits<SM100_MMA_F16BF16_WS_TS_NOELECT<a_type, b_type, c_type, M, N, a_major, b_major, a_neg, b_neg>>`

<a id="gate-7d568530a661dbc0"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `16`）。 [FlashMLA@9241ae3e 第 57 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/device/sm100/gemm.cuh#L57)

## gemm · `MMA_Traits<SM100_MMA_F16BF16_WS_TS_NOELECT<a_type, b_type, c_type, M, N, a_major, b_major, a_neg, b_neg>>::mma_unpack`

<a id="gate-5f05419f7ac38e43"></a> `TB` 必须满足寄存器存储条件。 [FlashMLA@9241ae3e 第 95 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/device/sm100/gemm.cuh#L95)

<a id="gate-fd2c1ac30b310a6c"></a> `TA` 必须满足Tensor Memory条件。 [FlashMLA@9241ae3e 第 94 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/device/sm100/gemm.cuh#L94)

<a id="gate-43e79e8b2d41db47"></a> `TC` 必须满足Tensor Memory条件。 [FlashMLA@9241ae3e 第 96 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/device/sm100/gemm.cuh#L96)

<a id="gate-2d9faafedfe44588"></a> `TD` 必须满足Tensor Memory条件。 [FlashMLA@9241ae3e 第 93 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/device/sm100/gemm.cuh#L93)

## gemm · `SM100_MMA_F16BF16_2x1SM_SS_NOELECT`

<a id="gate-a10aea4beec6a017"></a> 同时满足：（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`）。 [FlashMLA@9241ae3e 第 323 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/device/sm100/gemm.cuh#L323)

<a id="gate-f64d455cce1f730c"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [FlashMLA@9241ae3e 第 322 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/device/sm100/gemm.cuh#L322)

## gemm · `SM100_MMA_F16BF16_2x1SM_TS_NOELECT`

<a id="gate-149f875701b240ef"></a> 同时满足：（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`）。 [FlashMLA@9241ae3e 第 214 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/device/sm100/gemm.cuh#L214)

<a id="gate-4181741307f2f56e"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [FlashMLA@9241ae3e 第 213 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/device/sm100/gemm.cuh#L213)

<a id="gate-c4c5d666031f0929"></a> `a_major` 必须等于 `UMMA::Major::K`。 [FlashMLA@9241ae3e 第 215 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/device/sm100/gemm.cuh#L215)

## gemm · `SM100_MMA_F16BF16_SS_NOELECT`

<a id="gate-7bf0fbfd0e9f327e"></a> 以下任选一项：（同时满足：（`M` 必须等于 `64`）；（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`））；（同时满足：（`M` 必须等于 `128`）；（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`））。 [FlashMLA@9241ae3e 第 532 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/device/sm100/gemm.cuh#L532)

<a id="gate-acb3883c1f39b5d0"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [FlashMLA@9241ae3e 第 531 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/device/sm100/gemm.cuh#L531)

## gemm · `SM100_MMA_F16BF16_TS_NOELECT`

<a id="gate-aac777fa058ce8de"></a> 以下任选一项：（同时满足：（`M` 必须等于 `64`）；（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`））；（同时满足：（`M` 必须等于 `128`）；（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`））。 [FlashMLA@9241ae3e 第 428 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/device/sm100/gemm.cuh#L428)

<a id="gate-deaae6370963c7e7"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [FlashMLA@9241ae3e 第 427 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/device/sm100/gemm.cuh#L427)

<a id="gate-bb5de1cce23dba48"></a> `a_major` 必须等于 `UMMA::Major::K`。 [FlashMLA@9241ae3e 第 432 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/device/sm100/gemm.cuh#L432)

## gemm · `SM100_MMA_F16BF16_WS_SS_NOELECT`

<a id="gate-bf111c856386469b"></a> 以下任选一项：（`M` 必须等于 `32`）；（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [FlashMLA@9241ae3e 第 115 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/device/sm100/gemm.cuh#L115)

<a id="gate-f3b323881ad3c665"></a> 以下任选一项：（`N` 必须等于 `64`）；（`N` 必须等于 `128`）；（`N` 必须等于 `256`）。 [FlashMLA@9241ae3e 第 116 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/device/sm100/gemm.cuh#L116)

[返回SM100 gemm 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-6d2fbf8d6)
