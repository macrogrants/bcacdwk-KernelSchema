# PORTABLE · 类型如何绑定到实现

本页仅使用可回原固定对象的源码事实。先在本地构建找到相同模板和配置，随后检查输入范围与输出。

<a id="body-7adec9d80086b1"></a> `DEngine`。`RegistersDst` 在编译时由 `CopyOp` 的 `DRegisters` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits.hpp#L119)

<a id="body-da753df7b66770"></a> `DEngine`。`RegistersDst` 在编译时由 `CopyOp` 的 `DRegisters` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/copy_traits.hpp#L128)

<a id="body-cf033ea076f116"></a> `DEngine`。`RegistersDst` 在编译时由 `CopyOp` 的 `DRegisters` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits.hpp#L119)

<a id="body-1b0f47df06eb97"></a> `DEngine`。`RegistersSrc` 在编译时由 `CopyOp` 的 `SRegisters` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits.hpp#L118)

<a id="body-56ead7af37c22c"></a> `DEngine`。`RegistersSrc` 在编译时由 `CopyOp` 的 `SRegisters` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/copy_traits.hpp#L127)

<a id="body-ca811ff160794b"></a> `DEngine`。`RegistersSrc` 在编译时由 `CopyOp` 的 `SRegisters` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits.hpp#L118)

<a id="body-f013243d900931"></a> `TiledMMA`。`AtomShape_MNK` 在编译时由 `MMA_Atom` 的 `Shape_MNK` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/mma_atom.hpp#L208)

<a id="body-5ed8fd964b0638"></a> `TiledMMA`。`AtomShape_MNK` 在编译时由 `MMA_Atom` 的 `Shape_MNK` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_atom.hpp#L214)

<a id="body-d8ee93f43738a7"></a> `TiledMMA`。`AtomShape_MNK` 在编译时由 `MMA_Atom` 的 `Shape_MNK` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_atom.hpp#L214)

<a id="body-05ccbd60980d2f"></a> `TiledMMA`。`AtomShape_MNK` 在编译时由 `MMA_Atom` 的 `Shape_MNK` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_atom.hpp#L213)

<a id="body-6ebe4c96d6a236"></a> `int2_t`。`int2_t` 在编译时由 `cutlass` 的 `int2b_t` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/numeric/int.hpp#L50)

<a id="body-1d565ef526058f"></a> `int4_t`。`int4_t` 在编译时由 `cutlass` 的 `int4b_t` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/numeric/int.hpp#L51)

<a id="body-2f1ea6207d22cf"></a> `type`。`type` 在编译时由 `cutlass` 的 `uint128_t` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/numeric/int.hpp#L96)

<a id="body-06329d4c1feb26"></a> `uint1_t`。`uint1_t` 在编译时由 `cutlass` 的 `uint1b_t` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/numeric/int.hpp#L78)

<a id="body-72727f378e4c85"></a> `uint2_t`。`uint2_t` 在编译时由 `cutlass` 的 `uint2b_t` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/numeric/int.hpp#L79)

<a id="body-a9841406e46bda"></a> `uint4_t`。`uint4_t` 在编译时由 `cutlass` 的 `uint4b_t` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/numeric/int.hpp#L80)

<a id="body-7b4eb1543f1a67"></a> `uint6_t`。`uint6_t` 在编译时由 `cutlass` 的 `uint6b_t` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/numeric/int.hpp#L81)

[返回PORTABLE 专题](../cuda-cpp/launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)
