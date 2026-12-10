# PORTABLE primitives · 编译时的形状与类型条件（23）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## type_list.pass · `Pair`



















## type_list.pass · `Template2`




































## types.pass · `::check_triviality`

<a id="gate-fd5a69216f98ac64"></a> `trv_cp_asgn<MDS>` 必须等于 `copy_assign`。 [cccl@87686768 第 61 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/types.pass.cpp#L61)


<a id="gate-f926c272591f4b42"></a> `trv_cp_asgn<MDS>` 必须等于 `copy_assign`。 [cccl@87686768 第 61 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/types.pass.cpp#L61)

<a id="gate-e285cf9d8d1e3f07"></a> `trv_cp_asgn<MDS>` 必须等于 `copy_assign`。 [cccl@87686768 第 61 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/types.pass.cpp#L61)

<a id="gate-07a2a53521747cf5"></a> `trv_cp_asgn<MDS>` 必须等于 `copy_assign`。 [cccl@87686768 第 61 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/types.pass.cpp#L61)

<a id="gate-e50251270c22ed7d"></a> `trv_cp_ctor<MDS>` 必须等于 `copy_ctor`。 [cccl@87686768 第 58 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/types.pass.cpp#L58)


<a id="gate-6920a05c1df169da"></a> `trv_cp_ctor<MDS>` 必须等于 `copy_ctor`。 [cccl@87686768 第 58 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/types.pass.cpp#L58)

<a id="gate-85b4f985ce9326b7"></a> `trv_cp_ctor<MDS>` 必须等于 `copy_ctor`。 [cccl@87686768 第 58 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/types.pass.cpp#L58)

<a id="gate-7f4e47aad1980c84"></a> `trv_cp_ctor<MDS>` 必须等于 `copy_ctor`。 [cccl@87686768 第 58 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/types.pass.cpp#L58)

<a id="gate-6375cea131127d39"></a> `trv_df_ctor<MDS>` 必须等于 `default_ctor`。 [cccl@87686768 第 57 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/types.pass.cpp#L57)


<a id="gate-1a3d7108b7941867"></a> `trv_df_ctor<MDS>` 必须等于 `default_ctor`。 [cccl@87686768 第 57 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/types.pass.cpp#L57)

<a id="gate-9772b9fc17a07597"></a> `trv_df_ctor<MDS>` 必须等于 `default_ctor`。 [cccl@87686768 第 57 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/types.pass.cpp#L57)

<a id="gate-12d089e1876e3058"></a> `trv_df_ctor<MDS>` 必须等于 `default_ctor`。 [cccl@87686768 第 57 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/types.pass.cpp#L57)

<a id="gate-a2e746ae0bb3d5ad"></a> `trv_dstruct<MDS>` 必须等于 `destr`。 [cccl@87686768 第 60 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/types.pass.cpp#L60)


<a id="gate-9aaca6ebebf304be"></a> `trv_dstruct<MDS>` 必须等于 `destr`。 [cccl@87686768 第 60 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/types.pass.cpp#L60)

<a id="gate-5ce88952c106af54"></a> `trv_dstruct<MDS>` 必须等于 `destr`。 [cccl@87686768 第 60 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/types.pass.cpp#L60)

<a id="gate-f57de070237e24ff"></a> `trv_dstruct<MDS>` 必须等于 `destr`。 [cccl@87686768 第 60 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/types.pass.cpp#L60)

<a id="gate-810100db5b2ed473"></a> `trv_mv_asgn<MDS>` 必须等于 `move_assign`。 [cccl@87686768 第 62 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/types.pass.cpp#L62)


<a id="gate-bb094a031d087283"></a> `trv_mv_asgn<MDS>` 必须等于 `move_assign`。 [cccl@87686768 第 62 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/types.pass.cpp#L62)

<a id="gate-6d594125c0a75624"></a> `trv_mv_asgn<MDS>` 必须等于 `move_assign`。 [cccl@87686768 第 62 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/types.pass.cpp#L62)

<a id="gate-75747ac39ea0d3e5"></a> `trv_mv_asgn<MDS>` 必须等于 `move_assign`。 [cccl@87686768 第 62 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/types.pass.cpp#L62)

<a id="gate-0fe133d96f57dc33"></a> `trv_mv_ctor<MDS>` 必须等于 `move_ctor`。 [cccl@87686768 第 59 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/types.pass.cpp#L59)


<a id="gate-c7daffd9519f242f"></a> `trv_mv_ctor<MDS>` 必须等于 `move_ctor`。 [cccl@87686768 第 59 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/types.pass.cpp#L59)

<a id="gate-2aa62affef578c10"></a> `trv_mv_ctor<MDS>` 必须等于 `move_ctor`。 [cccl@87686768 第 59 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/types.pass.cpp#L59)

<a id="gate-62f3910fc5eac037"></a> `trv_mv_ctor<MDS>` 必须等于 `move_ctor`。 [cccl@87686768 第 59 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/types.pass.cpp#L59)

## types.pass · `::test_mdspan_types`

<a id="gate-b87a119a9dd235b8"></a> `cuda::device_mdspan<T`、`E, L>, cuda::device_mdspan<T, E, L, cuda::std::default_accessor<T>>` 必须满足“类型相同”。 [cccl@87686768 第 86 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/types.pass.cpp#L86)

<a id="gate-4398195537c3b7d6"></a> `cuda::device_mdspan<T`、`E>, cuda::device_mdspan<T, E, cuda::std::layout_right, cuda::std::default_accessor<T>>` 必须满足“类型相同”。 [cccl@87686768 第 83 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/types.pass.cpp#L83)



<a id="gate-6fcdf593dbb8f690"></a> `cuda::managed_mdspan<T`、`E, L>, cuda::managed_mdspan<T, E, L, cuda::std::default_accessor<T>>` 必须满足“类型相同”。 [cccl@87686768 第 86 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/types.pass.cpp#L86)

<a id="gate-5d476de37fef6829"></a> `cuda::managed_mdspan<T`、`E>, cuda::managed_mdspan<T, E, cuda::std::layout_right, cuda::std::default_accessor<T>>` 必须满足“类型相同”。 [cccl@87686768 第 83 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/types.pass.cpp#L83)

<a id="gate-facbcc925696e6e8"></a> `cuda::restrict_mdspan<T`、`E, L>, cuda::restrict_mdspan<T, E, L, cuda::std::default_accessor<T>>` 必须满足“类型相同”。 [cccl@87686768 第 89 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/types.pass.cpp#L89)

<a id="gate-1fe3f4f6fc214c20"></a> `cuda::restrict_mdspan<T`、`E>, cuda::restrict_mdspan<T, E, cuda::std::layout_right, cuda::std::default_accessor<T>>` 必须满足“类型相同”。 [cccl@87686768 第 86 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/types.pass.cpp#L86)

<a id="gate-79a28eb6337a5a9b"></a> `cuda::shared_memory_mdspan<T`、`E, L>, cuda::shared_memory_mdspan<T, E, L, cuda::std::default_accessor<T>>` 必须满足“类型相同”。 [cccl@87686768 第 89 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/types.pass.cpp#L89)

<a id="gate-c5e316b29ce251a1"></a> `cuda::shared_memory_mdspan<T`、`E>, cuda::shared_memory_mdspan<T, E, cuda::std::layout_right, cuda::std::default_accessor<T>>` 必须满足“类型相同”。 [cccl@87686768 第 86 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/types.pass.cpp#L86)

<a id="gate-cd4e7a78777c830f"></a> `typename MDS::accessor_type`、`cuda::device_accessor<A>` 必须满足“类型相同”。 [cccl@87686768 第 72 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/types.pass.cpp#L72)


<a id="gate-924bf4c8f6b44d6a"></a> `typename MDS::accessor_type`、`cuda::managed_accessor<A>` 必须满足“类型相同”。 [cccl@87686768 第 72 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/types.pass.cpp#L72)

<a id="gate-6662c65b078277cc"></a> `typename MDS::accessor_type`、`cuda::restrict_accessor<A>` 必须满足“类型相同”。 [cccl@87686768 第 75 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/types.pass.cpp#L75)

<a id="gate-88c73c5539668841"></a> `typename MDS::accessor_type`、`cuda::shared_memory_accessor<A>` 必须满足“类型相同”。 [cccl@87686768 第 75 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/types.pass.cpp#L75)

<a id="gate-ffc32e5489ce4118"></a> `typename MDS::data_handle_type`、`handle_type` 必须满足“类型相同”。 [cccl@87686768 第 82 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/types.pass.cpp#L82)

<a id="gate-a36698d5c662119d"></a> `typename MDS::data_handle_type`、`handle_type` 必须满足“类型相同”。 [cccl@87686768 第 82 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/types.pass.cpp#L82)

<a id="gate-67bb79e90c8b90ea"></a> `typename MDS::data_handle_type`、`typename A::data_handle_type` 必须满足“类型相同”。 [cccl@87686768 第 79 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/types.pass.cpp#L79)


<a id="gate-c6d212ed204db147"></a> `typename MDS::data_handle_type`、`typename A::data_handle_type` 必须满足“类型相同”。 [cccl@87686768 第 79 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/types.pass.cpp#L79)

<a id="gate-76f842ad5022c6da"></a> `typename MDS::element_type`、`T` 必须满足“类型相同”。 [cccl@87686768 第 74 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/types.pass.cpp#L74)


<a id="gate-abfce6b8014c4323"></a> `typename MDS::element_type`、`T` 必须满足“类型相同”。 [cccl@87686768 第 74 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/types.pass.cpp#L74)

<a id="gate-9df32329a298ab05"></a> `typename MDS::element_type`、`T` 必须满足“类型相同”。 [cccl@87686768 第 77 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/types.pass.cpp#L77)

<a id="gate-a32d2e56280df5bf"></a> `typename MDS::element_type`、`T` 必须满足“类型相同”。 [cccl@87686768 第 77 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/types.pass.cpp#L77)

<a id="gate-6e6c08c43cc87e7f"></a> `typename MDS::extents_type`、`E` 必须满足“类型相同”。 [cccl@87686768 第 70 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/types.pass.cpp#L70)


[返回PORTABLE primitives 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
