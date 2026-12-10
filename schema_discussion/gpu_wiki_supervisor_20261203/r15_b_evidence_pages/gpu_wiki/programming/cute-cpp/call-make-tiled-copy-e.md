# make_tiled_copy_E · 调用时的参数与作用域

按 E 操作数或线程映射构造 tiled copy。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-2410df5cb444d2"></a> `ETensor`：copy atom为 `Copy_Atom<CArgs...> const& copy_atom`，目标分片/映射为 `TiledMMA<MArgs...>  const& mma`。 [sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp 第 736 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L736)

<a id="args-96b9e0976c56a7"></a> `FrgTensorC`：copy atom为 `copy_atom_E`，目标分片/映射为 `tiled_mma`。 [sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp 第 559 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L559)

[返回make_tiled_copy_E 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
