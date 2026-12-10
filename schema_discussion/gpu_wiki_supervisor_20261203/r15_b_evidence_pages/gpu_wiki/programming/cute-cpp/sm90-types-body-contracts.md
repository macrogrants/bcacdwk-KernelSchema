# SM90 · 类型如何绑定到实现

本页仅使用可回原固定对象的源码事实。先在本地构建找到相同模板和配置，随后检查输入范围与输出。

<a id="body-ed8b9f1fb1d0e8"></a> `SM90`。`Layout_K_INTER_SpAtom` 通过 `ComposedLayout` 用逻辑坐标计算实际偏移，模板实参按此版声明的顺序为 `Swizzle<0,4,3>`, `smem_sparse_ptr_flag_bits<S,sizeof_bits_v<Type>>`, `decltype(blocked_product(Layout<Shape<_1,Int<S>>>{}, Layout_K_INTER_Atom<Type>{}.layout_b()))`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma_sparse.hpp#L68)

<a id="body-b0ff7228d1ea29"></a> `SM90`。`Layout_K_INTER_SpAtom` 通过 `ComposedLayout` 用逻辑坐标计算实际偏移，模板实参按此版声明的顺序为 `Swizzle<0,4,3>`, `smem_sparse_ptr_flag_bits<S,sizeof_bits_v<Type>>`, `decltype(blocked_product(Layout<Shape<_1,Int<S>>>{}, Layout_K_INTER_Atom<Type>{}.layout_b()))`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma_sparse.hpp#L68)

<a id="body-c1620c83eb9908"></a> `SM90`。`Layout_K_SW128_SpAtom` 通过 `ComposedLayout` 用逻辑坐标计算实际偏移，模板实参按此版声明的顺序为 `Swizzle<3,4,3>`, `smem_sparse_ptr_flag_bits<S,sizeof_bits_v<Type>>`, `decltype(blocked_product(Layout<Shape<_1,Int<S>>>{}, Layout_K_SW128_Atom<Type>{}.layout_b()))`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma_sparse.hpp#L77)

<a id="body-20a8a249e0ed26"></a> `SM90`。`Layout_K_SW128_SpAtom` 通过 `ComposedLayout` 用逻辑坐标计算实际偏移，模板实参按此版声明的顺序为 `Swizzle<3,4,3>`, `smem_sparse_ptr_flag_bits<S,sizeof_bits_v<Type>>`, `decltype(blocked_product(Layout<Shape<_1,Int<S>>>{}, Layout_K_SW128_Atom<Type>{}.layout_b()))`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma_sparse.hpp#L77)

<a id="body-d81e3b145c3117"></a> `SM90`。`Layout_K_SW32_SpAtom` 通过 `ComposedLayout` 用逻辑坐标计算实际偏移，模板实参按此版声明的顺序为 `Swizzle<1,4,3>`, `smem_sparse_ptr_flag_bits<S,sizeof_bits_v<Type>>`, `decltype(blocked_product(Layout<Shape<_1,Int<S>>>{}, Layout_K_SW32_Atom<Type>{}.layout_b()))`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma_sparse.hpp#L71)

<a id="body-97f63894460d78"></a> `SM90`。`Layout_K_SW32_SpAtom` 通过 `ComposedLayout` 用逻辑坐标计算实际偏移，模板实参按此版声明的顺序为 `Swizzle<1,4,3>`, `smem_sparse_ptr_flag_bits<S,sizeof_bits_v<Type>>`, `decltype(blocked_product(Layout<Shape<_1,Int<S>>>{}, Layout_K_SW32_Atom<Type>{}.layout_b()))`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma_sparse.hpp#L71)

<a id="body-dfd1d17eb8f4d0"></a> `SM90`。`Layout_K_SW64_SpAtom` 通过 `ComposedLayout` 用逻辑坐标计算实际偏移，模板实参按此版声明的顺序为 `Swizzle<2,4,3>`, `smem_sparse_ptr_flag_bits<S,sizeof_bits_v<Type>>`, `decltype(blocked_product(Layout<Shape<_1,Int<S>>>{}, Layout_K_SW64_Atom<Type>{}.layout_b()))`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma_sparse.hpp#L74)

<a id="body-77616147a190eb"></a> `SM90`。`Layout_K_SW64_SpAtom` 通过 `ComposedLayout` 用逻辑坐标计算实际偏移，模板实参按此版声明的顺序为 `Swizzle<2,4,3>`, `smem_sparse_ptr_flag_bits<S,sizeof_bits_v<Type>>`, `decltype(blocked_product(Layout<Shape<_1,Int<S>>>{}, Layout_K_SW64_Atom<Type>{}.layout_b()))`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma_sparse.hpp#L74)

<a id="body-7ced7c600603cd"></a> `SM90`。`Layout_MN_INTER_SpAtom` 通过 `ComposedLayout` 用逻辑坐标计算实际偏移，模板实参按此版声明的顺序为 `Swizzle<0,4,3>`, `smem_sparse_ptr_flag_bits<S,sizeof_bits_v<Type>>`, `decltype(blocked_product(Layout<Shape<_1,Int<S>>>{}, Layout_MN_INTER_Atom<Type>{}.layout_b()))`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma_sparse.hpp#L54)

<a id="body-58308fd9dad83d"></a> `SM90`。`Layout_MN_INTER_SpAtom` 通过 `ComposedLayout` 用逻辑坐标计算实际偏移，模板实参按此版声明的顺序为 `Swizzle<0,4,3>`, `smem_sparse_ptr_flag_bits<S,sizeof_bits_v<Type>>`, `decltype(blocked_product(Layout<Shape<_1,Int<S>>>{}, Layout_MN_INTER_Atom<Type>{}.layout_b()))`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma_sparse.hpp#L54)

<a id="body-445c9bf4e5c2fe"></a> `SM90`。`Layout_MN_SW128_SpAtom` 通过 `ComposedLayout` 用逻辑坐标计算实际偏移，模板实参按此版声明的顺序为 `Swizzle<3,4,3>`, `smem_sparse_ptr_flag_bits<S,sizeof_bits_v<Type>>`, `decltype(blocked_product(Layout<Shape<_1,Int<S>>>{}, Layout_MN_SW128_Atom<Type>{}.layout_b()))`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma_sparse.hpp#L63)

<a id="body-4ee56fc0e8213c"></a> `SM90`。`Layout_MN_SW128_SpAtom` 通过 `ComposedLayout` 用逻辑坐标计算实际偏移，模板实参按此版声明的顺序为 `Swizzle<3,4,3>`, `smem_sparse_ptr_flag_bits<S,sizeof_bits_v<Type>>`, `decltype(blocked_product(Layout<Shape<_1,Int<S>>>{}, Layout_MN_SW128_Atom<Type>{}.layout_b()))`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma_sparse.hpp#L63)

<a id="body-9eff90c6bc9648"></a> `SM90`。`Layout_MN_SW32_SpAtom` 通过 `ComposedLayout` 用逻辑坐标计算实际偏移，模板实参按此版声明的顺序为 `Swizzle<1,4,3>`, `smem_sparse_ptr_flag_bits<S,sizeof_bits_v<Type>>`, `decltype(blocked_product(Layout<Shape<_1,Int<S>>>{}, Layout_MN_SW32_Atom<Type>{}.layout_b()))`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma_sparse.hpp#L57)

<a id="body-e9a812e69ea225"></a> `SM90`。`Layout_MN_SW32_SpAtom` 通过 `ComposedLayout` 用逻辑坐标计算实际偏移，模板实参按此版声明的顺序为 `Swizzle<1,4,3>`, `smem_sparse_ptr_flag_bits<S,sizeof_bits_v<Type>>`, `decltype(blocked_product(Layout<Shape<_1,Int<S>>>{}, Layout_MN_SW32_Atom<Type>{}.layout_b()))`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma_sparse.hpp#L57)

<a id="body-4a614cce3b4806"></a> `SM90`。`Layout_MN_SW64_SpAtom` 通过 `ComposedLayout` 用逻辑坐标计算实际偏移，模板实参按此版声明的顺序为 `Swizzle<2,4,3>`, `smem_sparse_ptr_flag_bits<S,sizeof_bits_v<Type>>`, `decltype(blocked_product(Layout<Shape<_1,Int<S>>>{}, Layout_MN_SW64_Atom<Type>{}.layout_b()))`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma_sparse.hpp#L60)

<a id="body-aec8387b951cf0"></a> `SM90`。`Layout_MN_SW64_SpAtom` 通过 `ComposedLayout` 用逻辑坐标计算实际偏移，模板实参按此版声明的顺序为 `Swizzle<2,4,3>`, `smem_sparse_ptr_flag_bits<S,sizeof_bits_v<Type>>`, `decltype(blocked_product(Layout<Shape<_1,Int<S>>>{}, Layout_MN_SW64_Atom<Type>{}.layout_b()))`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma_sparse.hpp#L60)

[返回SM90 专题](../cuda-cpp/launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)
