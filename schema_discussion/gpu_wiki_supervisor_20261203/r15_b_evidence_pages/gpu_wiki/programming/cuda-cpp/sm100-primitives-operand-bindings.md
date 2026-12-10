# SM100 primitives · 操作数、布局与 tile 的绑定

从报错或反汇编对应的模板名查本实例。寄存器类型表示源接口，布局描述逻辑映射，静态配置与运行时实际选择各有不同的证据。

<a id="binding-d6455e77b8f77946"></a> `KdaChunkFwdIntraKernelSm100`。cluster 形状采用 1×1×1；tile 调度器采用 `typename Mainloop::TileScheduler`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [kda_fwd_intra_kernel_sm100.hpp，49 行起](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_intra_kernel_sm100.hpp#L49-L73)

<a id="binding-a282946c15c2a90c"></a> `KdaChunkFwdIntraMainloopSm100`。元素类型采用 `bfloat16_t`；tile 调度器采用 `StaticPersistentTileScheduler`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [kda_fwd_intra_mainloop_sm100.hpp，94 行起](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_intra_mainloop_sm100.hpp#L94-L174)

<a id="binding-c88073c5af5567ec"></a> `KdaChunkFwdRecompWUKernelSm100`。cluster 形状采用 1×1×1；tile 调度器采用 `typename Mainloop::TileScheduler`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [kda_fwd_recomp_w_u_kernel_sm100.hpp，35 行起](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_recomp_w_u_kernel_sm100.hpp#L35-L75)

<a id="binding-1747781591ac53c2"></a> `KdaChunkFwdRecompWUMainloopSm100`。cluster 形状采用 1×1×1；元素类型采用 `bfloat16_t`；tile 调度器采用 `StaticPersistentTileScheduler`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [kda_fwd_recomp_w_u_mainloop_sm100.hpp，60 行起](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_recomp_w_u_mainloop_sm100.hpp#L60-L121)

<a id="binding-3881d147b88f4364"></a> `Copy_Traits<SM100_TMA_2SM_LOAD_NOSPLIT, NumBitsPerTMA, AuxParams_>`。目标视图采用 `Layout<Shape<_1,NumBitsPerTMA>>`；参照视图采用 `SrcLayout`；源端视图采用 `Layout<Shape<_1,NumBitsPerTMA>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [tma_cta_group2_nosplit.cuh，187 行起](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/device/sm100/tma_cta_group2_nosplit.cuh#L187-L191)

<a id="binding-813f7e8160165caa"></a> `Copy_Traits<SM100_TMA_2SM_LOAD_NOSPLIT_OP, NumBitsPerTMA>`。目标视图采用 `Layout<Shape<_1,NumBitsPerTMA>>`；参照视图采用 `SrcLayout`；源端视图采用 `Layout<Shape<_1,NumBitsPerTMA>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [tma_cta_group2_nosplit.cuh，246 行起](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/device/sm100/tma_cta_group2_nosplit.cuh#L246-L250)

<a id="binding-37354690b5490621"></a> `Sm100SsdBuilder`。目标架构采用 SM100；cluster 形状采用 1×1×1；epilogue tile采用 `Shape<Int<128>, Int<32>>`；tile 调度器采用 `ssd::kernel::PersistentTileScheduler`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [sm100_ssd_kernel_builder.hpp，96 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/kernel/sm100_ssd_kernel_builder.hpp#L96-L254)

<a id="binding-e10baaa87eccd137"></a> `SsdKernelTmaWarpSpecialized`。目标架构采用 SM100；cluster 形状采用 `typename CollectiveMainloop::ClusterShape`；问题形状类型采用 `tuple<int, int, int, int, int, int, int>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [sm100_ssd_kernel_tma_warpspecialized.hpp，57 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/kernel/sm100_ssd_kernel_tma_warpspecialized.hpp#L57-L142)

[返回SM100 primitives 专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-types-guide.md#category-175f8a7c1)
