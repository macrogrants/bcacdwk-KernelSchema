# PORTABLE gemm · 操作数、布局与 tile 的绑定（12）

从报错或反汇编对应的模板名查本实例。寄存器类型表示源接口，布局描述逻辑映射，静态配置与运行时实际选择各有不同的证据。

<a id="binding-80bdb456522b708f"></a> `Rank2K`。C 的存储布局采用 列主序。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [rank_2k.h，414 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/rank_2k.h#L414)

<a id="binding-56b7c7cb54fc3a1d"></a> `Rank2K`。C 的存储布局采用 列主序。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [rank_2k.h，414 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/rank_2k.h#L414)

<a id="binding-3fd378a08cac8b59"></a> `Rank2K`。C 的存储布局采用 列主序。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [rank_2k.h，414 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/rank_2k.h#L414)

<a id="binding-70547ea10f9dcdc3"></a> `RankK`。C 的存储布局采用 列主序。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [rank_k.h，381 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/rank_k.h#L381)

<a id="binding-8310f31191da16ec"></a> `RankK`。C 的存储布局采用 列主序。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [rank_k.h，381 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/rank_k.h#L381)

<a id="binding-985a84368669139f"></a> `RankK`。C 的存储布局采用 列主序。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [rank_k.h，381 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/rank_k.h#L381)

<a id="binding-9adf2531ee881afa"></a> `Symm`。C 的存储布局采用 列主序。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [symm.h，472 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/symm.h#L472)

<a id="binding-3e41ac531c3b4717"></a> `Symm`。C 的存储布局采用 列主序。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [symm.h，472 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/symm.h#L472)

<a id="binding-287660c7b20ed5fb"></a> `Symm`。C 的存储布局采用 列主序。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [symm.h，472 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/symm.h#L472)

<a id="binding-82dd8861a0a8812d"></a> `Trmm`。C 的存储布局采用 列主序。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [trmm.h，629 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/trmm.h#L629)

<a id="binding-c93fd1ae2934cf35"></a> `Trmm`。C 的存储布局采用 列主序。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [trmm.h，629 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/trmm.h#L629)

<a id="binding-67542e873cc29b99"></a> `Trmm`。C 的存储布局采用 列主序。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [trmm.h，629 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/trmm.h#L629)

<a id="binding-b8d56ce7669b9f9c"></a> `MainloopSm100ArrayTmaUmmaWarpSpecialized`。目标架构采用 SM100。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1175 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L1175)

<a id="binding-18619d96c98d0077"></a> `MainloopSm100ArrayTmaUmmaWarpSpecialized`。目标架构采用 SM100。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1175 行起](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L1175)

<a id="binding-72236b4b8231e3b8"></a> `MainloopSm100ArrayTmaUmmaWarpSpecialized`。目标架构采用 SM100。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1175 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L1175)

<a id="binding-4a72c951cc448ffd"></a> `MainloopSm100ArrayTmaUmmaWarpSpecializedBlockScaled`。目标架构采用 SM100。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1190 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L1190)

<a id="binding-c0702fb9b9961609"></a> `MainloopSm100ArrayTmaUmmaWarpSpecializedBlockScaled`。目标架构采用 SM100。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1220 行起](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L1220)

<a id="binding-3f0d93ffdee8818b"></a> `MainloopSm100ArrayTmaUmmaWarpSpecializedBlockScaled`。目标架构采用 SM100。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1220 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L1220)

<a id="binding-1ad121991d0ee849"></a> `MainloopSm100ArrayTmaUmmaWarpSpecializedBlockwiseScaling`。目标架构采用 SM100。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1038 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L1038)

<a id="binding-616228df6507cdf8"></a> `MainloopSm100ArrayTmaUmmaWarpSpecializedBlockwiseScaling`。目标架构采用 SM100。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1038 行起](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L1038)

<a id="binding-1730cd37856b5925"></a> `MainloopSm100ArrayTmaUmmaWarpSpecializedBlockwiseScaling`。目标架构采用 SM100。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1038 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L1038)

<a id="binding-45cc87e308d92321"></a> `MainloopSm100ArrayTmaUmmaWarpSpecializedFastF32`。目标架构采用 SM100。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1237 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L1237)

<a id="binding-072052332b26c7b6"></a> `MainloopSm100ArrayTmaUmmaWarpSpecializedFastF32`。目标架构采用 SM100。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1267 行起](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L1267)

<a id="binding-a5c6700938852c6c"></a> `MainloopSm100ArrayTmaUmmaWarpSpecializedFastF32`。目标架构采用 SM100。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1267 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L1267)

<a id="binding-5d4c3a4f7390163b"></a> `MainloopSm100RCGroupGemmTmaUmmaWarpSpecialized`。目标架构采用 SM100。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1190 行起](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L1190)

<a id="binding-51fbc97ca0b7037f"></a> `MainloopSm100RCGroupGemmTmaUmmaWarpSpecialized`。目标架构采用 SM100。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1190 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L1190)

<a id="binding-5376564c491cf282"></a> `MainloopSm100RCGroupGemmTmaUmmaWarpSpecializedBlockScaled`。目标架构采用 SM100。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1205 行起](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L1205)

<a id="binding-615343857488bb32"></a> `MainloopSm100RCGroupGemmTmaUmmaWarpSpecializedBlockScaled`。目标架构采用 SM100。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1205 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L1205)

<a id="binding-0fbc8125d0715dc7"></a> `MainloopSm100TmaUmmaWarpSpecialized`。目标架构采用 SM100。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1008 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L1008)

<a id="binding-c7a5965bd32d2acb"></a> `MainloopSm100TmaUmmaWarpSpecialized`。目标架构采用 SM100。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1008 行起](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L1008)

<a id="binding-d13f07b93ced2a49"></a> `MainloopSm100TmaUmmaWarpSpecialized`。目标架构采用 SM100。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1008 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L1008)

<a id="binding-ea2a786a9ec985f0"></a> `MainloopSm100TmaUmmaWarpSpecializedBlockScaled`。目标架构采用 SM100。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1053 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L1053)

<a id="binding-1b96837846a72544"></a> `MainloopSm100TmaUmmaWarpSpecializedBlockScaled`。目标架构采用 SM100。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1053 行起](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L1053)

<a id="binding-cf90112ad5f161e1"></a> `MainloopSm100TmaUmmaWarpSpecializedBlockScaled`。目标架构采用 SM100。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1053 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L1053)

<a id="binding-40371eac557f35ed"></a> `MainloopSm100TmaUmmaWarpSpecializedBlockScaledSparse`。目标架构采用 SM100。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1083 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L1083)

<a id="binding-c5dcc7057e0cacac"></a> `MainloopSm100TmaUmmaWarpSpecializedBlockScaledSparse`。目标架构采用 SM100。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1083 行起](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L1083)

<a id="binding-705201891486d4e4"></a> `MainloopSm100TmaUmmaWarpSpecializedBlockScaledSparse`。目标架构采用 SM100。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1083 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L1083)

<a id="binding-5385a56a0f884f8d"></a> `MainloopSm100TmaUmmaWarpSpecializedBlockwiseScaling`。目标架构采用 SM100。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1023 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L1023)

<a id="binding-8e625c6160fa6361"></a> `MainloopSm100TmaUmmaWarpSpecializedBlockwiseScaling`。目标架构采用 SM100。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1023 行起](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L1023)

<a id="binding-c951eae3ceb548e1"></a> `MainloopSm100TmaUmmaWarpSpecializedBlockwiseScaling`。目标架构采用 SM100。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1023 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L1023)

<a id="binding-0b2108d023c53999"></a> `MainloopSm100TmaUmmaWarpSpecializedFastF32`。目标架构采用 SM100。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1128 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L1128)

<a id="binding-2d7bf44910f42d6b"></a> `MainloopSm100TmaUmmaWarpSpecializedFastF32`。目标架构采用 SM100。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1128 行起](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L1128)

<a id="binding-b6df6ef3432dff4e"></a> `MainloopSm100TmaUmmaWarpSpecializedFastF32`。目标架构采用 SM100。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1128 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L1128)

<a id="binding-7cf8d112a65563de"></a> `MainloopSm100TmaUmmaWarpSpecializedMixedInput`。目标架构采用 SM100。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1157 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L1157)

<a id="binding-e6cc13cafca59321"></a> `MainloopSm100TmaUmmaWarpSpecializedMixedInput`。目标架构采用 SM100。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1157 行起](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L1157)

<a id="binding-fe25fb08528f0de6"></a> `MainloopSm100TmaUmmaWarpSpecializedMixedInput`。目标架构采用 SM100。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1157 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L1157)

<a id="binding-c2ba1a42d519c216"></a> `MainloopSm100TmaUmmaWarpSpecializedSparse`。目标架构采用 SM100。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1068 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L1068)

<a id="binding-896fa8df94ea405a"></a> `MainloopSm100TmaUmmaWarpSpecializedSparse`。目标架构采用 SM100。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1068 行起](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L1068)

<a id="binding-269e108d7de830e9"></a> `MainloopSm100TmaUmmaWarpSpecializedSparse`。目标架构采用 SM100。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1068 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L1068)

<a id="binding-a6b597e2818786d5"></a> `MainloopSm100UmmaCpAsyncWarpSpecialized`。目标架构采用 SM100。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，966 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L966)

<a id="binding-7aa203d88f02e620"></a> `MainloopSm100UmmaCpAsyncWarpSpecialized`。目标架构采用 SM100。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，966 行起](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L966)

<a id="binding-46bc206fbb965ea0"></a> `MainloopSm100UmmaCpAsyncWarpSpecialized`。目标架构采用 SM100。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，966 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L966)

<a id="binding-4581ab92df1852b0"></a> `MainloopSm100UmmaMixedTmaCpAsyncWarpSpecialized`。目标架构采用 SM100。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，979 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L979)

<a id="binding-e9bf051d87ac80eb"></a> `MainloopSm100UmmaMixedTmaCpAsyncWarpSpecialized`。目标架构采用 SM100。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，979 行起](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L979)

<a id="binding-72423f1fe061a819"></a> `MainloopSm100UmmaMixedTmaCpAsyncWarpSpecialized`。目标架构采用 SM100。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，979 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L979)

<a id="binding-b7aaeb75ba7bfab4"></a> `MainloopSm100UmmaMixedTmaCpAsyncWarpSpecializedBlockScaled`。目标架构采用 SM100。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，993 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L993)

<a id="binding-5e80e1a7f04cae4d"></a> `MainloopSm100UmmaMixedTmaCpAsyncWarpSpecializedBlockScaled`。目标架构采用 SM100。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，993 行起](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L993)

<a id="binding-d610c9f878169a20"></a> `MainloopSm100UmmaMixedTmaCpAsyncWarpSpecializedBlockScaled`。目标架构采用 SM100。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，993 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L993)

<a id="binding-4c413a86f8aa80e0"></a> `MainloopSm103ArrayTmaUmmaWarpSpecializedBlockScaled`。目标架构采用 SM103。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1280 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L1280)

<a id="binding-ee31848ffd775c6e"></a> `MainloopSm103ArrayTmaUmmaWarpSpecializedBlockScaled`。目标架构采用 SM103。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1309 行起](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L1309)

<a id="binding-e6d9a90e821895ab"></a> `MainloopSm103ArrayTmaUmmaWarpSpecializedBlockScaled`。目标架构采用 SM103。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1309 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L1309)

<a id="binding-d785a0ac277b27ae"></a> `MainloopSm103TmaUmmaWarpSpecializedBlockScaled`。目标架构采用 SM103。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1258 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L1258)

<a id="binding-fc1e6b88a0b48f59"></a> `MainloopSm103TmaUmmaWarpSpecializedBlockScaled`。目标架构采用 SM103。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1287 行起](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L1287)

<a id="binding-59a6cc7897fc0a42"></a> `MainloopSm103TmaUmmaWarpSpecializedBlockScaled`。目标架构采用 SM103。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1287 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L1287)

<a id="binding-df7514821ad8097e"></a> `MainloopSm120ArrayTmaWarpSpecialized`。目标架构采用 SM120。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1313 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L1313)

<a id="binding-44d42353d6c74ff9"></a> `MainloopSm120ArrayTmaWarpSpecialized`。目标架构采用 SM120。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1471 行起](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/dispatch_policy.hpp#L1471)

<a id="binding-4c9a38a1b4d469ae"></a> `MainloopSm120ArrayTmaWarpSpecialized`。目标架构采用 SM120。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1342 行起](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L1342)

<a id="binding-92591dffca99c8f8"></a> `MainloopSm120ArrayTmaWarpSpecialized`。目标架构采用 SM120。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1473 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/dispatch_policy.hpp#L1473)

<a id="binding-785a89f945060c05"></a> `MainloopSm120ArrayTmaWarpSpecialized`。目标架构采用 SM120。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1342 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L1342)

<a id="binding-411182a233844cab"></a> `MainloopSm120ArrayTmaWarpSpecializedBlockScaled`。目标架构采用 SM120。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1348 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L1348)

<a id="binding-3c2b2dfd8d2ecb1a"></a> `MainloopSm120ArrayTmaWarpSpecializedBlockScaled`。目标架构采用 SM120。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1506 行起](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/dispatch_policy.hpp#L1506)

<a id="binding-41fdeabd06270bc1"></a> `MainloopSm120ArrayTmaWarpSpecializedBlockScaled`。目标架构采用 SM120。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1377 行起](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L1377)

<a id="binding-c915a43b8049d2c4"></a> `MainloopSm120ArrayTmaWarpSpecializedBlockScaled`。目标架构采用 SM120。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1508 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/dispatch_policy.hpp#L1508)

<a id="binding-1d4d8774de248f3b"></a> `MainloopSm120ArrayTmaWarpSpecializedBlockScaled`。目标架构采用 SM120。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1377 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L1377)

<a id="binding-9e535611a2222053"></a> `MainloopSm120ArrayTmaWarpSpecializedBlockwiseScaling`。目标架构采用 SM120。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1419 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L1419)

[返回PORTABLE gemm 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-1a18788cd)
