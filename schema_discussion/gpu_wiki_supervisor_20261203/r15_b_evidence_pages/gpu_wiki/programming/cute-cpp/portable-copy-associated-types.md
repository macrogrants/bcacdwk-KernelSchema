# PORTABLE copy · 构建器与关联类型

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-6c9e8b777e5662"></a> **`::main`**。

<a id="type-6c9e8b777e5662-dab975"></a> 拷贝操作或分片 `AtomicCopyT` 在此特化采用 `int64_t`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/test_device_batch_copy.cu#L383)

<a id="type-6c9e8b777e5662-4013e2"></a> 拷贝操作或分片 `AtomicCopyT` 在此特化采用 `cuda::std::tuple<int64_t, int32_t, int16_t, char, char>`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/test_device_batch_copy.cu#L402)

<a id="type-ca738cdcca0228"></a> **`Copy_Atom`**。

<a id="type-ca738cdcca0228-3490f8"></a> 坐标到存储偏移的映射 `BitLayoutSrc` 随 `Traits` 的关联类型 `SrcLayout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_atom.hpp#L59)

<a id="type-ca738cdcca0228-d79ee9"></a> 坐标到存储偏移的映射 `BitLayoutDst` 随 `Traits` 的关联类型 `DstLayout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_atom.hpp#L60)

<a id="type-ca738cdcca0228-2b0d54"></a> 坐标到存储偏移的映射 `BitLayoutRef` 随 `Traits` 的关联类型 `RefLayout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_atom.hpp#L61)

<a id="type-ca738cdcca0228-77f4f2"></a> 坐标到存储偏移的映射 `ValLayoutSrc` 在此特化采用 `decltype(recast_layout<uint1_t, ValType>(BitLayoutSrc{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_atom.hpp#L65)

<a id="type-ca738cdcca0228-b80be6"></a> 坐标到存储偏移的映射 `ValLayoutDst` 在此特化采用 `decltype(recast_layout<uint1_t, ValType>(BitLayoutDst{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_atom.hpp#L66)

<a id="type-ca738cdcca0228-5c5839"></a> 坐标到存储偏移的映射 `ValLayoutRef` 在此特化采用 `decltype(recast_layout<uint1_t, ValType>(BitLayoutRef{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_atom.hpp#L67)

<a id="type-b1547438d6feee"></a> **`Copy_Atom`**。

<a id="type-b1547438d6feee-3490f8"></a> 坐标到存储偏移的映射 `BitLayoutSrc` 随 `Traits` 的关联类型 `SrcLayout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_atom.hpp#L59)

<a id="type-b1547438d6feee-d79ee9"></a> 坐标到存储偏移的映射 `BitLayoutDst` 随 `Traits` 的关联类型 `DstLayout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_atom.hpp#L60)

<a id="type-b1547438d6feee-2b0d54"></a> 坐标到存储偏移的映射 `BitLayoutRef` 随 `Traits` 的关联类型 `RefLayout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_atom.hpp#L61)

<a id="type-b1547438d6feee-77f4f2"></a> 坐标到存储偏移的映射 `ValLayoutSrc` 在此特化采用 `decltype(recast_layout<uint1_t, ValType>(BitLayoutSrc{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_atom.hpp#L65)

<a id="type-b1547438d6feee-b80be6"></a> 坐标到存储偏移的映射 `ValLayoutDst` 在此特化采用 `decltype(recast_layout<uint1_t, ValType>(BitLayoutDst{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_atom.hpp#L66)

<a id="type-b1547438d6feee-5c5839"></a> 坐标到存储偏移的映射 `ValLayoutRef` 在此特化采用 `decltype(recast_layout<uint1_t, ValType>(BitLayoutRef{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_atom.hpp#L67)

<a id="type-024911aae542fe"></a> **`TensorCopyIf`**。

<a id="type-024911aae542fe-fda19e"></a> 张量引用将元素 `DstElement` 与实际布局 `DstLayout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_copy.h#L76)

<a id="type-024911aae542fe-74c41c"></a> 张量引用将元素 `SrcElement` 与实际布局 `SrcLayout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_copy.h#L77)

<a id="type-1137de79e4711c"></a> **`TiledCopy`**。

<a id="type-1137de79e4711c-b9d090"></a> 坐标到存储偏移的映射 `AtomLayoutSrc` 随 `Copy_Atom` 的关联类型 `ValLayoutSrc` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_atom.hpp#L192)

<a id="type-1137de79e4711c-7ca025"></a> 坐标到存储偏移的映射 `AtomLayoutDst` 随 `Copy_Atom` 的关联类型 `ValLayoutDst` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_atom.hpp#L193)

<a id="type-1137de79e4711c-110466"></a> 坐标到存储偏移的映射 `AtomLayoutRef` 随 `Copy_Atom` 的关联类型 `ValLayoutRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_atom.hpp#L194)

<a id="type-1137de79e4711c-5479f3"></a> tile 的表示 `Tiler_MN` 在此特化采用 `ShapeTiler_MN`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_atom.hpp#L200)

<a id="type-1137de79e4711c-f4fba6"></a> 坐标到存储偏移的映射 `TiledLayout_TV` 在此特化采用 `LayoutCopy_TV`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_atom.hpp#L201)

<a id="type-1137de79e4711c-6c938e"></a> tile 的表示 `TiledNumThr` 在此特化采用 `decltype(size<0>(TiledLayout_TV{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_atom.hpp#L202)

<a id="type-1137de79e4711c-000213"></a> tile 的表示 `TiledNumVal` 在此特化采用 `decltype(size<1>(TiledLayout_TV{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_atom.hpp#L203)

<a id="type-7b74737764b0f8"></a> **`TiledCopy`**。

<a id="type-7b74737764b0f8-b9d090"></a> 坐标到存储偏移的映射 `AtomLayoutSrc` 随 `Copy_Atom` 的关联类型 `ValLayoutSrc` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_atom.hpp#L192)

<a id="type-7b74737764b0f8-7ca025"></a> 坐标到存储偏移的映射 `AtomLayoutDst` 随 `Copy_Atom` 的关联类型 `ValLayoutDst` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_atom.hpp#L193)

<a id="type-7b74737764b0f8-110466"></a> 坐标到存储偏移的映射 `AtomLayoutRef` 随 `Copy_Atom` 的关联类型 `ValLayoutRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_atom.hpp#L194)

<a id="type-7b74737764b0f8-5479f3"></a> tile 的表示 `Tiler_MN` 在此特化采用 `ShapeTiler_MN`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_atom.hpp#L200)

<a id="type-7b74737764b0f8-f4fba6"></a> 坐标到存储偏移的映射 `TiledLayout_TV` 在此特化采用 `LayoutCopy_TV`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_atom.hpp#L201)

<a id="type-7b74737764b0f8-6c938e"></a> tile 的表示 `TiledNumThr` 在此特化采用 `decltype(size<0>(TiledLayout_TV{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_atom.hpp#L202)

<a id="type-7b74737764b0f8-000213"></a> tile 的表示 `TiledNumVal` 在此特化采用 `decltype(size<1>(TiledLayout_TV{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_atom.hpp#L203)

[返回PORTABLE copy 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-49de9f7ec)
