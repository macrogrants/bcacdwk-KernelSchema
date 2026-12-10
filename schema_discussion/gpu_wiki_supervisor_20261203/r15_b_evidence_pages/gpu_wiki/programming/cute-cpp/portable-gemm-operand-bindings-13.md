# PORTABLE gemm · 操作数、布局与 tile 的绑定（13）

从报错或反汇编对应的模板名查本实例。寄存器类型表示源接口，布局描述逻辑映射，静态配置与运行时实际选择各有不同的证据。

<a id="binding-76c38718151c9dc0"></a> `MainloopSm120ArrayTmaWarpSpecializedBlockwiseScaling`。目标架构采用 SM120。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1577 行起](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/dispatch_policy.hpp#L1577)

<a id="binding-c3660b2967b127c6"></a> `MainloopSm120ArrayTmaWarpSpecializedBlockwiseScaling`。目标架构采用 SM120。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1448 行起](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L1448)

<a id="binding-c4afa1c1c595805a"></a> `MainloopSm120ArrayTmaWarpSpecializedBlockwiseScaling`。目标架构采用 SM120。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1579 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/dispatch_policy.hpp#L1579)

<a id="binding-78fd8aa91f444748"></a> `MainloopSm120ArrayTmaWarpSpecializedBlockwiseScaling`。目标架构采用 SM120。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1448 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L1448)

<a id="binding-0565236783f7e71e"></a> `MainloopSm120TmaWarpSpecialized`。目标架构采用 SM120。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1299 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L1299)

<a id="binding-4a49e954f920aff8"></a> `MainloopSm120TmaWarpSpecialized`。目标架构采用 SM120。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1457 行起](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/dispatch_policy.hpp#L1457)

<a id="binding-2945d3ddb2e2376f"></a> `MainloopSm120TmaWarpSpecialized`。目标架构采用 SM120。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1328 行起](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L1328)

<a id="binding-1ce0133140644b35"></a> `MainloopSm120TmaWarpSpecialized`。目标架构采用 SM120。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1459 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/dispatch_policy.hpp#L1459)

<a id="binding-07ff0191fb885fff"></a> `MainloopSm120TmaWarpSpecialized`。目标架构采用 SM120。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1328 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L1328)

<a id="binding-706586cce1a01e9d"></a> `MainloopSm120TmaWarpSpecializedBlockScaled`。目标架构采用 SM120。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1333 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L1333)

<a id="binding-696f0aa291806879"></a> `MainloopSm120TmaWarpSpecializedBlockScaled`。目标架构采用 SM120。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1491 行起](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/dispatch_policy.hpp#L1491)

<a id="binding-88f965ea478a6c14"></a> `MainloopSm120TmaWarpSpecializedBlockScaled`。目标架构采用 SM120。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1362 行起](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L1362)

<a id="binding-bb1579e9fc23874d"></a> `MainloopSm120TmaWarpSpecializedBlockScaled`。目标架构采用 SM120。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1493 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/dispatch_policy.hpp#L1493)

<a id="binding-554fda6fc94eb2a6"></a> `MainloopSm120TmaWarpSpecializedBlockScaled`。目标架构采用 SM120。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1362 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L1362)

<a id="binding-c54907e33ede2059"></a> `MainloopSm120TmaWarpSpecializedBlockwiseScaling`。目标架构采用 SM120。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1403 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L1403)

<a id="binding-92e7949f5e8eacaf"></a> `MainloopSm120TmaWarpSpecializedBlockwiseScaling`。目标架构采用 SM120。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1561 行起](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/dispatch_policy.hpp#L1561)

<a id="binding-b38c58ed94620ec0"></a> `MainloopSm120TmaWarpSpecializedBlockwiseScaling`。目标架构采用 SM120。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1432 行起](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L1432)

<a id="binding-666fe0bc0698ab0b"></a> `MainloopSm120TmaWarpSpecializedBlockwiseScaling`。目标架构采用 SM120。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1563 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/dispatch_policy.hpp#L1563)

<a id="binding-6826102ed14152fe"></a> `MainloopSm120TmaWarpSpecializedBlockwiseScaling`。目标架构采用 SM120。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1432 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L1432)

<a id="binding-b1c65998687b4929"></a> `MainloopSm120TmaWarpSpecializedSparse`。目标架构采用 SM120。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1369 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L1369)

<a id="binding-3c927a326000b9e8"></a> `MainloopSm120TmaWarpSpecializedSparse`。目标架构采用 SM120。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1527 行起](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/dispatch_policy.hpp#L1527)

<a id="binding-dd151afba6f63f33"></a> `MainloopSm120TmaWarpSpecializedSparse`。目标架构采用 SM120。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1398 行起](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L1398)

<a id="binding-8b5f6fda939a2b09"></a> `MainloopSm120TmaWarpSpecializedSparse`。目标架构采用 SM120。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1529 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/dispatch_policy.hpp#L1529)

<a id="binding-80b6d965e4fc8e2c"></a> `MainloopSm120TmaWarpSpecializedSparse`。目标架构采用 SM120。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1398 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L1398)

<a id="binding-6eb323b608bf11aa"></a> `MainloopSm120TmaWarpSpecializedSparseBlockScaled`。目标架构采用 SM120。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1386 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L1386)

<a id="binding-0a94b9f896b7405a"></a> `MainloopSm120TmaWarpSpecializedSparseBlockScaled`。目标架构采用 SM120。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1544 行起](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/dispatch_policy.hpp#L1544)

<a id="binding-d97da0d429dfeaec"></a> `MainloopSm120TmaWarpSpecializedSparseBlockScaled`。目标架构采用 SM120。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1415 行起](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L1415)

<a id="binding-4ec3203419146aa5"></a> `MainloopSm120TmaWarpSpecializedSparseBlockScaled`。目标架构采用 SM120。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1546 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/dispatch_policy.hpp#L1546)

<a id="binding-a2b965e3f32b13e6"></a> `MainloopSm120TmaWarpSpecializedSparseBlockScaled`。目标架构采用 SM120。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，1415 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L1415)

<a id="binding-2422a6a076a081d8"></a> `MainloopSm70TwoStage`。目标架构采用 SM70；cluster 形状采用 1×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [dispatch_policy.hpp，182 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L182-L184)

<a id="binding-f56533d10a8fe19f"></a> `MainloopSm70TwoStage`。目标架构采用 SM70；cluster 形状采用 1×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [dispatch_policy.hpp，182 行起](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/dispatch_policy.hpp#L182-L184)

<a id="binding-09b2e79a4ca6e3c5"></a> `MainloopSm70TwoStage`。目标架构采用 SM70；cluster 形状采用 1×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [dispatch_policy.hpp，182 行起](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L182-L184)

<a id="binding-73d9e115df467af4"></a> `MainloopSm70TwoStage`。目标架构采用 SM70；cluster 形状采用 1×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [dispatch_policy.hpp，182 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/dispatch_policy.hpp#L182-L184)

<a id="binding-9b91f2c6032940ff"></a> `MainloopSm70TwoStage`。目标架构采用 SM70；cluster 形状采用 1×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [dispatch_policy.hpp，182 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L182-L184)

<a id="binding-af17cbe50fb60519"></a> `MainloopSm70TwoStageUnpredicated`。目标架构采用 SM70；cluster 形状采用 1×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [dispatch_policy.hpp，174 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L174-L176)

<a id="binding-974594c3898da1cc"></a> `MainloopSm70TwoStageUnpredicated`。目标架构采用 SM70；cluster 形状采用 1×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [dispatch_policy.hpp，174 行起](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/dispatch_policy.hpp#L174-L176)

<a id="binding-037888e7c9fc85cc"></a> `MainloopSm70TwoStageUnpredicated`。目标架构采用 SM70；cluster 形状采用 1×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [dispatch_policy.hpp，174 行起](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L174-L176)

<a id="binding-4de0af97a99173ac"></a> `MainloopSm70TwoStageUnpredicated`。目标架构采用 SM70；cluster 形状采用 1×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [dispatch_policy.hpp，174 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/dispatch_policy.hpp#L174-L176)

<a id="binding-d7f0c03c4295fb6e"></a> `MainloopSm70TwoStageUnpredicated`。目标架构采用 SM70；cluster 形状采用 1×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [dispatch_policy.hpp，174 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L174-L176)

<a id="binding-629b0dec7913cef6"></a> `MainloopSm80ArrayCpAsync`。目标架构采用 `conditional_t<(size(ClusterShape_{}) > 1), arch::Sm90, arch::Sm80>`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，214 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L214)

<a id="binding-0f34d1ddf6a031b8"></a> `MainloopSm80ArrayCpAsync`。目标架构采用 `conditional_t<(size(ClusterShape_{}) > 1), arch::Sm90, arch::Sm80>`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，214 行起](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/dispatch_policy.hpp#L214)

<a id="binding-80facd621022c1a6"></a> `MainloopSm80ArrayCpAsync`。目标架构采用 `conditional_t<(size(ClusterShape_{}) > 1), arch::Sm90, arch::Sm80>`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，214 行起](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L214)

<a id="binding-4dc374b07fe1ae28"></a> `MainloopSm80ArrayCpAsync`。目标架构采用 `conditional_t<(size(ClusterShape_{}) > 1), arch::Sm90, arch::Sm80>`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，214 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/dispatch_policy.hpp#L214)

<a id="binding-79bf7b99c4cfbe48"></a> `MainloopSm80ArrayCpAsync`。目标架构采用 `conditional_t<(size(ClusterShape_{}) > 1), arch::Sm90, arch::Sm80>`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，214 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L214)

<a id="binding-019a02851f016cd3"></a> `MainloopSm80CpAsync`。目标架构采用 `conditional_t<(size(ClusterShape_{}) > 1), arch::Sm90, arch::Sm80>`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，203 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L203)

<a id="binding-7b23df271093d9f7"></a> `MainloopSm80CpAsync`。目标架构采用 `conditional_t<(size(ClusterShape_{}) > 1), arch::Sm90, arch::Sm80>`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，203 行起](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/dispatch_policy.hpp#L203)

<a id="binding-41a329525dfb7f5f"></a> `MainloopSm80CpAsync`。目标架构采用 `conditional_t<(size(ClusterShape_{}) > 1), arch::Sm90, arch::Sm80>`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，203 行起](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L203)

<a id="binding-c54676523506e975"></a> `MainloopSm80CpAsync`。目标架构采用 `conditional_t<(size(ClusterShape_{}) > 1), arch::Sm90, arch::Sm80>`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，203 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/dispatch_policy.hpp#L203)

<a id="binding-2768022bd927426d"></a> `MainloopSm80CpAsync`。目标架构采用 `conditional_t<(size(ClusterShape_{}) > 1), arch::Sm90, arch::Sm80>`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，203 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L203)

<a id="binding-d25c7499bbf0b47b"></a> `MainloopSm80CpAsyncUnpredicated`。目标架构采用 SM80；cluster 形状采用 1×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [dispatch_policy.hpp，191 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L191-L193)

<a id="binding-652728e3849648e8"></a> `MainloopSm80CpAsyncUnpredicated`。目标架构采用 SM80；cluster 形状采用 1×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [dispatch_policy.hpp，191 行起](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/dispatch_policy.hpp#L191-L193)

<a id="binding-f8ee35edbbccfd1a"></a> `MainloopSm80CpAsyncUnpredicated`。目标架构采用 SM80；cluster 形状采用 1×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [dispatch_policy.hpp，191 行起](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L191-L193)

<a id="binding-afb2b0c968692da7"></a> `MainloopSm80CpAsyncUnpredicated`。目标架构采用 SM80；cluster 形状采用 1×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [dispatch_policy.hpp，191 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/dispatch_policy.hpp#L191-L193)

<a id="binding-ddedc09ed77b2558"></a> `MainloopSm80CpAsyncUnpredicated`。目标架构采用 SM80；cluster 形状采用 1×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [dispatch_policy.hpp，191 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L191-L193)

<a id="binding-d13c0b097fd46148"></a> `MainloopSm90ArrayTmaGmmaWarpSpecialized`。目标架构采用 SM90。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，351 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L351)

<a id="binding-be947702d4e28c8d"></a> `MainloopSm90ArrayTmaGmmaWarpSpecialized`。目标架构采用 SM90。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，351 行起](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/dispatch_policy.hpp#L351)

<a id="binding-4e6c0e1d249662a4"></a> `MainloopSm90ArrayTmaGmmaWarpSpecialized`。目标架构采用 SM90。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，351 行起](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L351)

<a id="binding-fab07d3f4ffd356f"></a> `MainloopSm90ArrayTmaGmmaWarpSpecialized`。目标架构采用 SM90。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，351 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/dispatch_policy.hpp#L351)

<a id="binding-d37df89680fd2510"></a> `MainloopSm90ArrayTmaGmmaWarpSpecialized`。目标架构采用 SM90。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，351 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L351)

<a id="binding-ca3ce7f9f7dd62b4"></a> `MainloopSm90ArrayTmaGmmaWarpSpecializedMixedInput`。目标架构采用 SM90。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，406 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L406)

<a id="binding-8cf942b748fda560"></a> `MainloopSm90ArrayTmaGmmaWarpSpecializedMixedInput`。目标架构采用 SM90。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，406 行起](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/dispatch_policy.hpp#L406)

<a id="binding-3db85ad310fe3038"></a> `MainloopSm90ArrayTmaGmmaWarpSpecializedMixedInput`。目标架构采用 SM90。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，406 行起](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L406)

<a id="binding-82b2253cb90bfbbf"></a> `MainloopSm90ArrayTmaGmmaWarpSpecializedMixedInput`。目标架构采用 SM90。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，406 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/dispatch_policy.hpp#L406)

<a id="binding-9467db6df7aa5e8e"></a> `MainloopSm90ArrayTmaGmmaWarpSpecializedMixedInput`。目标架构采用 SM90。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，406 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L406)

<a id="binding-5a8dd82b6ead060c"></a> `MainloopSm90CpAsyncGmmaRmemAWarpSpecialized`。目标架构采用 SM90。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，241 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L241)

<a id="binding-e16e185fff588e22"></a> `MainloopSm90CpAsyncGmmaRmemAWarpSpecialized`。目标架构采用 SM90。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，241 行起](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/dispatch_policy.hpp#L241)

<a id="binding-fcae129cc9e77d5e"></a> `MainloopSm90CpAsyncGmmaRmemAWarpSpecialized`。目标架构采用 SM90。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，241 行起](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L241)

<a id="binding-054fda6833257173"></a> `MainloopSm90CpAsyncGmmaRmemAWarpSpecialized`。目标架构采用 SM90。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，241 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/dispatch_policy.hpp#L241)

<a id="binding-2e6a9b928eab5311"></a> `MainloopSm90CpAsyncGmmaRmemAWarpSpecialized`。目标架构采用 SM90。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，241 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L241)

<a id="binding-00cffa1b37a426a7"></a> `MainloopSm90CpAsyncGmmaWarpSpecialized`。目标架构采用 SM90。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，228 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L228)

<a id="binding-8be431969abae753"></a> `MainloopSm90CpAsyncGmmaWarpSpecialized`。目标架构采用 SM90。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，228 行起](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/dispatch_policy.hpp#L228)

<a id="binding-9458ad9a34aec65c"></a> `MainloopSm90CpAsyncGmmaWarpSpecialized`。目标架构采用 SM90。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，228 行起](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L228)

<a id="binding-0951b7f7a3dd644e"></a> `MainloopSm90CpAsyncGmmaWarpSpecialized`。目标架构采用 SM90。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，228 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/dispatch_policy.hpp#L228)

<a id="binding-0ad03b17767e3cbf"></a> `MainloopSm90CpAsyncGmmaWarpSpecialized`。目标架构采用 SM90。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，228 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L228)

<a id="binding-f8124e22fda58cf2"></a> `MainloopSm90TmaGmma`。目标架构采用 SM90。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [dispatch_policy.hpp，255 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L255)

[返回PORTABLE gemm 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-1a18788cd)
