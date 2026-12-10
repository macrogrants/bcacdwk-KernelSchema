# make_tiled_copy_B_warpcontiguousN · 调用时的参数与作用域

按 B_warpcontiguousN 操作数或线程映射构造 tiled copy。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-637bfdcb350bb3"></a> `TiledMMA`：copy atom为 `Copy_Atom<Args...> const& copy_atom`，目标分片/映射为 `TiledMMA           const& tiled_mma`。 [flash_bwd_kernel.h 第 34 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_kernel.h#L34)

<a id="args-5e71cf66cf2b38"></a> `TiledMMA`：copy atom为 `typename Kernel_traits::SmemCopyAtom{}`，目标分片/映射为 `tiled_mma_sdp`。 模板参数 `MMA_N_SdP`。 [flash_bwd_kernel.h 第 248 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_kernel.h#L248)

[返回make_tiled_copy_B_warpcontiguousN 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
