# SM90 primitives · 操作数、布局与 tile 的绑定

从报错或反汇编对应的模板名查本实例。寄存器类型表示源接口，布局描述逻辑映射，静态配置与运行时实际选择各有不同的证据。

<a id="binding-742973acdd0bd830"></a> `FlatBuilderKdaFwd`。tile 调度器采用 `kda::sm90::kernel::IndividualTileScheduler`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [builder_kda_fwd.hpp，73 行起](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/kernel/builder_kda_fwd.hpp#L73)

<a id="binding-6be68e244d4906e5"></a> `FlatKernelTmaWarpSpecializedKdaFwd`。目标架构采用 SM90；cluster 形状采用 `typename CollectiveMainloop::ClusterShape`；问题形状类型采用 `VarlenProblemShape`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [kernel_kda_fwd.hpp，65 行起](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/kernel/kernel_kda_fwd.hpp#L65-L144)

<a id="binding-78195a53b700f4c1"></a> `Sm90SsdBuilder`。tile 调度器采用 `ssd::kernel::PersistentTileScheduler`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm90_ssd_kernel_builder.hpp，111 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/kernel/sm90_ssd_kernel_builder.hpp#L111)

<a id="binding-471a6cb92f4716b7"></a> `SsdKernelTmaWarpSpecialized`。目标架构采用 SM90；cluster 形状采用 `typename CollectiveMainloop::ClusterShape`；问题形状类型采用 `tuple<int, int, int, int, int, int, int>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [sm90_ssd_kernel_tma_warpspecialized.hpp，57 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/kernel/sm90_ssd_kernel_tma_warpspecialized.hpp#L57-L140)

[返回SM90 primitives 专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-types-guide.md#category-28819e579)
