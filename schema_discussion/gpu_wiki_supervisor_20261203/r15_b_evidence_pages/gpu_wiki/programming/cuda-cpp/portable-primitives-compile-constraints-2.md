# PORTABLE primitives · 编译时的形状与类型条件（2）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## arch_traits.c2h · `::compare_static_and_dynamic`

<a id="gate-bf346e0a677b6326"></a> `static_traits.gpu_overlap` 必须等于 `dynamic_traits.gpu_overlap`。 [cccl@87686768 第 96 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_traits.c2h.cu#L96)

<a id="gate-b8e0c35f4babcf95"></a> `static_traits.local_l1_cache_supported` 必须等于 `dynamic_traits.local_l1_cache_supported`。 [cccl@87686768 第 101 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_traits.c2h.cu#L101)

<a id="gate-8e52992b3ad8f90a"></a> `static_traits.max_block_dim_x` 必须等于 `dynamic_traits.max_block_dim_x`。 [cccl@87686768 第 85 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_traits.c2h.cu#L85)

<a id="gate-0f839189a36721f4"></a> `static_traits.max_block_dim_y` 必须等于 `dynamic_traits.max_block_dim_y`。 [cccl@87686768 第 86 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_traits.c2h.cu#L86)

<a id="gate-c01c50143efd1fce"></a> `static_traits.max_block_dim_z` 必须等于 `dynamic_traits.max_block_dim_z`。 [cccl@87686768 第 87 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_traits.c2h.cu#L87)

<a id="gate-cf4535fd2c99b4fd"></a> `static_traits.max_blocks_per_multiprocessor` 必须等于 `dynamic_traits.max_blocks_per_multiprocessor`。 [cccl@87686768 第 111 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_traits.c2h.cu#L111)

<a id="gate-9a0b30ce11d88ed5"></a> `static_traits.max_grid_dim_x` 必须等于 `dynamic_traits.max_grid_dim_x`。 [cccl@87686768 第 88 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_traits.c2h.cu#L88)

<a id="gate-750bd1895345ad10"></a> `static_traits.max_grid_dim_y` 必须等于 `dynamic_traits.max_grid_dim_y`。 [cccl@87686768 第 89 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_traits.c2h.cu#L89)

<a id="gate-f9bd2d8e0259bbca"></a> `static_traits.max_grid_dim_z` 必须等于 `dynamic_traits.max_grid_dim_z`。 [cccl@87686768 第 90 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_traits.c2h.cu#L90)

<a id="gate-a906f10acf4b8cad"></a> `static_traits.max_registers_per_block` 必须等于 `dynamic_traits.max_registers_per_block`。 [cccl@87686768 第 102 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_traits.c2h.cu#L102)

<a id="gate-bcf03a93e84f7bae"></a> `static_traits.max_registers_per_multiprocessor` 必须等于 `dynamic_traits.max_registers_per_multiprocessor`。 [cccl@87686768 第 103 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_traits.c2h.cu#L103)

<a id="gate-6f61fcc1ea516509"></a> `static_traits.max_resident_grids` 必须等于 `dynamic_traits.max_resident_grids`。 [cccl@87686768 第 94 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_traits.c2h.cu#L94)

<a id="gate-27435d9b42ff832a"></a> `static_traits.max_shared_memory_per_block` 必须等于 `dynamic_traits.max_shared_memory_per_block`。 [cccl@87686768 第 95 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_traits.c2h.cu#L95)

<a id="gate-cfbe656b0ad4ddcf"></a> `static_traits.max_shared_memory_per_block_optin` 必须等于 `dynamic_traits.max_shared_memory_per_block_optin`。 [cccl@87686768 第 115 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_traits.c2h.cu#L115)

<a id="gate-17e861e00e244567"></a> `static_traits.max_shared_memory_per_multiprocessor` 必须等于 `dynamic_traits.max_shared_memory_per_multiprocessor`。 [cccl@87686768 第 109 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_traits.c2h.cu#L109)

<a id="gate-cfba1c9fa61cd664"></a> `static_traits.max_threads_per_block` 必须等于 `dynamic_traits.max_threads_per_block`。 [cccl@87686768 第 84 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_traits.c2h.cu#L84)

<a id="gate-e14fa8d788ab8b18"></a> `static_traits.max_threads_per_multiprocessor` 必须等于 `dynamic_traits.max_threads_per_multiprocessor`。 [cccl@87686768 第 113 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_traits.c2h.cu#L113)

<a id="gate-9a6dc042390f3416"></a> `static_traits.max_warps_per_multiprocessor` 必须等于 `dynamic_traits.max_warps_per_multiprocessor`。 [cccl@87686768 第 112 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_traits.c2h.cu#L112)

<a id="gate-1b51d02f076c7165"></a> `static_traits.redux_intrinisic` 必须等于 `dynamic_traits.redux_intrinisic`。 [cccl@87686768 第 117 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_traits.c2h.cu#L117)

<a id="gate-d5a2c728a0528ff3"></a> `static_traits.reserved_shared_memory_per_block` 必须等于 `dynamic_traits.reserved_shared_memory_per_block`。 [cccl@87686768 第 114 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_traits.c2h.cu#L114)

<a id="gate-2725ee848e44697a"></a> `static_traits.stream_priorities_supported` 必须等于 `dynamic_traits.stream_priorities_supported`。 [cccl@87686768 第 99 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_traits.c2h.cu#L99)

<a id="gate-340eed8efa9377bc"></a> `static_traits.tma_supported` 必须等于 `dynamic_traits.tma_supported`。 [cccl@87686768 第 120 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_traits.c2h.cu#L120)

<a id="gate-2b9778718f2bbe0b"></a> `static_traits.total_constant_memory` 必须等于 `dynamic_traits.total_constant_memory`。 [cccl@87686768 第 93 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_traits.c2h.cu#L93)

<a id="gate-87e58081f31e7af3"></a> `static_traits.warp_size` 必须等于 `dynamic_traits.warp_size`。 [cccl@87686768 第 92 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_traits.c2h.cu#L92)

## arithmetic_tuple · `::ArithmeticTuple<T...> operator+`

<a id="gate-a4700a00207c2d76"></a> `u` 必须等于 `0`。 [cutlass@e8ecfad7 第 158 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/numeric/arithmetic_tuple.hpp#L158)

<a id="gate-c95a50b2cde61679"></a> `u` 必须等于 `0`。 [cutlass@147f5673 第 158 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/numeric/arithmetic_tuple.hpp#L158)

## arithmetic_tuple · `::ArithmeticTuple<T...> operator-`

<a id="gate-33c679ffd2b38994"></a> `u` 必须等于 `0`。 [cutlass@e8ecfad7 第 174 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/numeric/arithmetic_tuple.hpp#L174)

<a id="gate-63e38b60f441896a"></a> `u` 必须等于 `0`。 [cutlass@147f5673 第 174 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/numeric/arithmetic_tuple.hpp#L174)

## arithmetic_tuple · `::ArithmeticTuple<U...> operator+`

<a id="gate-cd459a0a31fdd465"></a> `t` 必须等于 `0`。 [cutlass@e8ecfad7 第 150 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/numeric/arithmetic_tuple.hpp#L150)

<a id="gate-c7bb28ec0f381bc1"></a> `t` 必须等于 `0`。 [cutlass@147f5673 第 150 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/numeric/arithmetic_tuple.hpp#L150)

## arithmetic_tuple · `::ArithmeticTuple<U...> operator-`

<a id="gate-5367be52cffc3430"></a> `t` 必须等于 `0`。 [cutlass@e8ecfad7 第 166 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/numeric/arithmetic_tuple.hpp#L166)

<a id="gate-5602459cbcc34d3e"></a> `t` 必须等于 `0`。 [cutlass@147f5673 第 166 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/numeric/arithmetic_tuple.hpp#L166)

## arithmetic_tuple · `::operator+`

<a id="gate-bfb87904c9af3eae"></a> 当 `条件分支 (sizeof...(Ms) == 0)，前项的 else 分支` 生效时，`t` 必须等于 `0`。 [cutlass@e8ecfad7 第 440 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/numeric/arithmetic_tuple.hpp#L440)

<a id="gate-ac12eddcbbdd25d2"></a> 当 `条件分支 (sizeof...(Ms) == 0)，前项的 else 分支` 生效时，`t` 必须等于 `0`。 [cutlass@147f5673 第 440 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/numeric/arithmetic_tuple.hpp#L440)

<a id="gate-e091aef467e38d7d"></a> 当 `条件分支 (sizeof...(Ns) == 0)，前项的 else 分支` 生效时，`u` 必须等于 `0`。 [cutlass@e8ecfad7 第 453 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/numeric/arithmetic_tuple.hpp#L453)

<a id="gate-4217abf78fd56f79"></a> 当 `条件分支 (sizeof...(Ns) == 0)，前项的 else 分支` 生效时，`u` 必须等于 `0`。 [cutlass@147f5673 第 453 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/numeric/arithmetic_tuple.hpp#L453)

## array · `::get`

<a id="gate-0565064c019e4de2"></a> `I` 必须小于 `N`。 [cutlass@e8ecfad7 第 408 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/container/array.hpp#L408)

<a id="gate-91c4ad28cf16d0a9"></a> `I` 必须小于 `N`。 [cutlass@e8ecfad7 第 416 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/container/array.hpp#L416)

<a id="gate-251e17ea72838629"></a> `I` 必须小于 `N`。 [cutlass@e8ecfad7 第 424 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/container/array.hpp#L424)

<a id="gate-a8829d6a2b25a176"></a> `I` 必须小于 `N`。 [cutlass@147f5673 第 408 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/container/array.hpp#L408)

<a id="gate-4f61da2f7e60116b"></a> `I` 必须小于 `N`。 [cutlass@147f5673 第 416 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/container/array.hpp#L416)

<a id="gate-681dd1dda6e61ac6"></a> `I` 必须小于 `N`。 [cutlass@147f5673 第 424 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/container/array.hpp#L424)

## array_subbyte · `::get`

<a id="gate-7c0496ce28964802"></a> `I` 必须小于 `N`。 [cutlass@e8ecfad7 第 572 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/container/array_subbyte.hpp#L572)

<a id="gate-0a13cd2db4542968"></a> `I` 必须小于 `N`。 [cutlass@e8ecfad7 第 580 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/container/array_subbyte.hpp#L580)

<a id="gate-d94d6609a8cb3b69"></a> `I` 必须小于 `N`。 [cutlass@e8ecfad7 第 588 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/container/array_subbyte.hpp#L588)

<a id="gate-c5acf8fbaf5e158c"></a> `I` 必须小于 `N`。 [cutlass@147f5673 第 572 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/container/array_subbyte.hpp#L572)

<a id="gate-32bc2ab027bb81a7"></a> `I` 必须小于 `N`。 [cutlass@147f5673 第 580 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/container/array_subbyte.hpp#L580)

<a id="gate-7709d08ba20bfcd2"></a> `I` 必须小于 `N`。 [cutlass@147f5673 第 588 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/container/array_subbyte.hpp#L588)

## array_subbyte · `array_subbyte`

<a id="gate-7917a5064e46ea4d"></a> `sizeof_bits_v<storage_type>` 可被 `8` 整除。 [cutlass@e8ecfad7 第 404 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/container/array_subbyte.hpp#L404)

<a id="gate-8fe7bbd8b0ce665d"></a> `sizeof_bits_v<storage_type>` 可被 `8` 整除。 [cutlass@147f5673 第 404 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/container/array_subbyte.hpp#L404)

## array_subbyte · `subbyte_iterator`

<a id="gate-8290cd6678ac1d11"></a> `sizeof_bits_v<element_type>` 最大为 `sizeof_bits_v<storage_type>`。 [cutlass@e8ecfad7 第 227 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/container/array_subbyte.hpp#L227)

<a id="gate-7603ecff308f2d4e"></a> `sizeof_bits_v<element_type>` 最大为 `sizeof_bits_v<storage_type>`。 [cutlass@147f5673 第 227 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/container/array_subbyte.hpp#L227)

<a id="gate-840eec68cfb6d627"></a> `sizeof_bits_v<storage_type>` 可被 `8` 整除。 [cutlass@e8ecfad7 第 225 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/container/array_subbyte.hpp#L225)

<a id="gate-71ed20f4e53d687c"></a> `sizeof_bits_v<storage_type>` 可被 `8` 整除。 [cutlass@147f5673 第 225 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/container/array_subbyte.hpp#L225)

## array_subbyte · `subbyte_reference`

<a id="gate-74c73c1fd8a3fe3b"></a> `sizeof_bits_v<element_type>` 最大为 `sizeof_bits_v<storage_type>`。 [cutlass@e8ecfad7 第 75 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/container/array_subbyte.hpp#L75)

<a id="gate-0d420b8c5628bce8"></a> `sizeof_bits_v<element_type>` 最大为 `sizeof_bits_v<storage_type>`。 [cutlass@147f5673 第 75 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/container/array_subbyte.hpp#L75)

<a id="gate-0f8c32f53d228e1c"></a> `sizeof_bits_v<storage_type>` 可被 `8` 整除。 [cutlass@e8ecfad7 第 73 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/container/array_subbyte.hpp#L73)

<a id="gate-af779ccfe163ffe2"></a> `sizeof_bits_v<storage_type>` 可被 `8` 整除。 [cutlass@147f5673 第 73 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/container/array_subbyte.hpp#L73)

## array_subbyte · `subbyte_reference::enable_if_t<!is_const_v<T_>, subbyte_reference&> operator=`

<a id="gate-195c99d8f5b058fb"></a> `T_`、`element_type` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 128 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/container/array_subbyte.hpp#L128)

<a id="gate-6e45ad8b0b10c59d"></a> `T_`、`element_type` 必须满足“类型相同”。 [cutlass@147f5673 第 128 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/container/array_subbyte.hpp#L128)

## assign.move.pass · `::test`

<a id="gate-69109214f7504a92"></a> `__compressed_box_choose<T>()` 必须等于 `__compressed_box_specialization::__empty_non_final`。 [cccl@87686768 第 64 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/assign.move.pass.cpp#L64)

<a id="gate-329117d8f37e768f"></a> `__compressed_box_choose<T>()` 必须等于 `__compressed_box_specialization::__empty_non_final`。 [cccl@87686768 第 83 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/assign.move.pass.cpp#L83)

<a id="gate-59689c54044f6b86"></a> `__compressed_box_choose<T>()` 必须等于 `__compressed_box_specialization::__empty_non_final`。 [cccl@87686768 第 97 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/assign.move.pass.cpp#L97)

<a id="gate-aa6e20fda9733ea1"></a> `__compressed_box_choose<T>()` 必须等于 `__compressed_box_specialization::__empty_non_final`。 [cccl@87686768 第 118 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/assign.move.pass.cpp#L118)

<a id="gate-c114585c0dad1933"></a> `__compressed_box_choose<T>()` 必须等于 `__compressed_box_specialization::__store_inline`。 [cccl@87686768 第 76 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/assign.move.pass.cpp#L76)

<a id="gate-0cbe952028f97a7d"></a> `__compressed_box_choose<T>()` 必须等于 `__compressed_box_specialization::__store_inline`。 [cccl@87686768 第 90 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/assign.move.pass.cpp#L90)

<a id="gate-e6ba913fc3feff1f"></a> `__compressed_box_choose<T>()` 必须等于 `__compressed_box_specialization::__store_inline`。 [cccl@87686768 第 104 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/assign.move.pass.cpp#L104)

<a id="gate-60ec72ca916c1c34"></a> `__compressed_box_choose<T>()` 必须等于 `__compressed_box_specialization::__store_inline`。 [cccl@87686768 第 111 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/assign.move.pass.cpp#L111)

<a id="gate-7fd9157d1194c6c4"></a> `__compressed_box_choose<T>()` 必须等于 `__compressed_box_specialization::__store_inline`。 [cccl@87686768 第 132 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/assign.move.pass.cpp#L132)

<a id="gate-ceaad3bbc69a2368"></a> `__compressed_box_choose<T>()` 必须等于 `__compressed_box_specialization::__with_engaged`。 [cccl@87686768 第 125 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/assign.move.pass.cpp#L125)

<a id="gate-8638909638a70474"></a> `__compressed_box_choose<T>()` 必须等于 `__compressed_box_specialization::__with_engaged`。 [cccl@87686768 第 139 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/assign.move.pass.cpp#L139)

<a id="gate-1a449c5cdab0a416"></a> `__compressed_box_choose<T>()` 必须等于 `__compressed_box_specialization::__with_engaged`。 [cccl@87686768 第 146 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/assign.move.pass.cpp#L146)

<a id="gate-cfb2295118330f6d"></a> `__compressed_box_choose<T>()` 必须等于 `__compressed_box_specialization::__with_engaged`。 [cccl@87686768 第 153 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/assign.move.pass.cpp#L153)

<a id="gate-6f6bad87b51dce82"></a> `__compressed_box_move_assign_available<T>` 必须等于 `__smf_availability::__available`。 [cccl@87686768 第 84 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/assign.move.pass.cpp#L84)

<a id="gate-5f484c2e2419d1df"></a> `__compressed_box_move_assign_available<T>` 必须等于 `__smf_availability::__available`。 [cccl@87686768 第 91 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/assign.move.pass.cpp#L91)

<a id="gate-c7b8b245066a7d85"></a> `__compressed_box_move_assign_available<T>` 必须等于 `__smf_availability::__available`。 [cccl@87686768 第 98 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/assign.move.pass.cpp#L98)

<a id="gate-1f70641d74b4fa14"></a> `__compressed_box_move_assign_available<T>` 必须等于 `__smf_availability::__available`。 [cccl@87686768 第 105 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/assign.move.pass.cpp#L105)

<a id="gate-5459ec632f8e3302"></a> `__compressed_box_move_assign_available<T>` 必须等于 `__smf_availability::__available`。 [cccl@87686768 第 112 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/assign.move.pass.cpp#L112)

<a id="gate-16a1a0e93845688c"></a> `__compressed_box_move_assign_available<T>` 必须等于 `__smf_availability::__available`。 [cccl@87686768 第 119 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/assign.move.pass.cpp#L119)

<a id="gate-ae83fcd632ef9ce0"></a> `__compressed_box_move_assign_available<T>` 必须等于 `__smf_availability::__available`。 [cccl@87686768 第 126 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/assign.move.pass.cpp#L126)

<a id="gate-6bcb5fc86a758563"></a> `__compressed_box_move_assign_available<T>` 必须等于 `__smf_availability::__available`。 [cccl@87686768 第 133 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/assign.move.pass.cpp#L133)

<a id="gate-22f5ff5d782ca0a3"></a> `__compressed_box_move_assign_available<T>` 必须等于 `__smf_availability::__available`。 [cccl@87686768 第 140 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/assign.move.pass.cpp#L140)

<a id="gate-c9663b46ec2eccec"></a> `__compressed_box_move_assign_available<T>` 必须等于 `__smf_availability::__available`。 [cccl@87686768 第 147 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/assign.move.pass.cpp#L147)

<a id="gate-420f69acc350f9b6"></a> `__compressed_box_move_assign_available<T>` 必须等于 `__smf_availability::__available`。 [cccl@87686768 第 154 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/assign.move.pass.cpp#L154)

<a id="gate-a25d8fc5882b88d0"></a> `__compressed_box_move_assign_available<T>` 必须等于 `__smf_availability::__trivial`。 [cccl@87686768 第 65 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/assign.move.pass.cpp#L65)

<a id="gate-105ea325419d7787"></a> `__compressed_box_move_assign_available<T>` 必须等于 `__smf_availability::__trivial`。 [cccl@87686768 第 77 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/assign.move.pass.cpp#L77)

<a id="gate-9d2d21bd7c143353"></a> `cuda::std::is_nothrow_move_assignable_v<box<T, int, int>>` 必须等于 `is_noexcept`。 [cccl@87686768 第 51 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/assign.move.pass.cpp#L51)

<a id="gate-73bb53345e551c84"></a> `cuda::std::is_nothrow_move_assignable_v<box<T, int>>` 必须等于 `is_noexcept`。 [cccl@87686768 第 44 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/assign.move.pass.cpp#L44)

<a id="gate-075a99af2fe6ae1a"></a> `cuda::std::is_nothrow_move_assignable_v<box<T>>` 必须等于 `is_noexcept`。 [cccl@87686768 第 37 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/assign.move.pass.cpp#L37)

## assign.pass · `::mixin_accessor`

<a id="gate-2b8ca8f9669a8abd"></a> `noexcept(checked_accessor<T>(acc))` 必须不同于 `cuda::std::is_same<T, const double>::value`。 [cccl@87686768 第 110 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/assign.pass.cpp#L110)

<a id="gate-bce49f226b09f543"></a> `noexcept(checked_accessor<T>(acc))` 必须不同于 `cuda::std::is_same<T, const double>::value`。 [cccl@87686768 第 127 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/assign.pass.cpp#L127)



<a id="gate-75fee0adbd6bffae"></a> `noexcept(checked_accessor<T>(acc))` 必须不同于 `cuda::std::is_same<T, const double>::value`。 [cccl@87686768 第 110 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/assign.pass.cpp#L110)

<a id="gate-85def77a9c848afd"></a> `noexcept(checked_accessor<T>(acc))` 必须不同于 `cuda::std::is_same<T, const double>::value`。 [cccl@87686768 第 127 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/assign.pass.cpp#L127)

## assign.pass · `::test_mdspan_types`

<a id="gate-37cb703c4aef398f"></a> `cuda::std::is_trivially_assignable<MDS, const MDS&>::value` 必须等于 `((!cuda::std::is_class<H>::value &#124;&#124; cuda::std::is_trivially_assignable<H, const H&>::value) && cuda::std::is_trivially_assignable<M, const M&>::value && cuda::std::is_trivially_assignable<A, const A&>::value)`。 [cccl@87686768 第 60 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/assign.pass.cpp#L60)


<a id="gate-a1e2c3f58d738b72"></a> `cuda::std::is_trivially_assignable<MDS, const MDS&>::value` 必须等于 `((!cuda::std::is_class<H>::value &#124;&#124; cuda::std::is_trivially_assignable<H, const H&>::value) && cuda::std::is_trivially_assignable<M, const M&>::value && cuda::std::is_trivially_assignable<A, const A&>::value)`。 [cccl@87686768 第 60 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/assign.pass.cpp#L60)

<a id="gate-c2489752a04e641d"></a> `cuda::std::is_trivially_assignable<MDS, const MDS&>::value` 必须等于 `((!cuda::std::is_class<H>::value &#124;&#124; cuda::std::is_trivially_assignable<H, const H&>::value) && cuda::std::is_trivially_assignable<M, const M&>::value && cuda::std::is_trivially_assignable<A, const A&>::value)`。 [cccl@87686768 第 40 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/assign.pass.cpp#L40)

<a id="gate-618050a92d87bead"></a> `cuda::std::is_trivially_assignable_v<MDS, const MDS&>` 必须等于 `((!cuda::std::is_class_v<H> &#124;&#124; cuda::std::is_trivially_assignable_v<H, const H&>) && cuda::std::is_trivially_assignable_v<M, const M&> && cuda::std::is_trivially_assignable_v<A, const A&>)`。 [cccl@87686768 第 41 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/assign.pass.cpp#L41)

## async_prereq · `event_impl`

<a id="gate-2f102a9092b0c0c6"></a> `event_vector 的字节数` 必须等于 `120`。 [cccl@87686768 第 66 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/async_prereq.cuh#L66)

## async_prereq · `event_list::merge`

<a id="gate-af243bffdb5a0b48"></a> `sizeof...(events)` 必须大于 `0`。 [cccl@87686768 第 312 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/async_prereq.cuh#L312)

## atrex_timeline · `alignas`

<a id="gate-8721a48a672800ac"></a> 当 `编译分支 ATREX_TIMELINE_CUH_` 生效时，`TraceBufferHeader 的字节数` 必须等于 `64`。 [.@e09aea9a 第 63 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/skills/autonomous-gpu-kernel-timeline/backends/cuda_backend/atrex_timeline.cuh#L63)

<a id="gate-66f2f87bac03b384"></a> 当 `编译分支 ATREX_TIMELINE_CUH_` 生效时，`TraceRecord 的字节数` 必须等于 `16`。 [.@e09aea9a 第 62 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/skills/autonomous-gpu-kernel-timeline/backends/cuda_backend/atrex_timeline.cuh#L62)

## atrex_timeline · `ifndef ATREX_TIMELINE_CUH_`

<a id="gate-996f37d426b8557f"></a> 当 `编译分支 ATREX_TIMELINE_CUH_` 生效时，同时满足：（`u8 的字节数` 必须等于 `1`）；（`u16 的字节数` 必须等于 `2`）；（`u32 的字节数` 必须等于 `4`）；（`u64 的字节数` 必须等于 `8`）。 [.@e09aea9a 第 18 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/skills/autonomous-gpu-kernel-timeline/backends/cuda_backend/atrex_timeline.cuh#L18)

## backend_ctx · `backend_ctx::backend_ctx`

<a id="gate-e88471b4d9183424"></a> `*this 的字节数` 必须等于 `backend_ctx_untyped 的字节数`。 [cccl@87686768 第 934 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/backend_ctx.cuh#L934)

## backend_ctx · `backend_ctx::self`

<a id="gate-10f075abcd02df85"></a> `backend_ctx<Engine>`、`Engine` 必须满足“为后者的基类”。 [cccl@87686768 第 1131 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/backend_ctx.cuh#L1131)

## barrier · `NamedBarrierManager`

<a id="gate-1e4090b78e8b7174"></a> `MaxNumNamedBarriers + Offset` 最大为 `arch::NamedBarrier::HardwareMaxNumNamedBarriers`。 [cutlass@e8ecfad7 第 232 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/barrier.h#L232)

<a id="gate-7320a01cc9b221ea"></a> `MaxNumNamedBarriers` 最大为 `arch::NamedBarrier::HardwareMaxNumNamedBarriers`。 [cutlass@e8ecfad7 第 231 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/barrier.h#L231)

## barriers · `MBarrier::mha::conditional_t<scope == Scope::CTA, ArrivalToken, void> arrive`

<a id="gate-5e98b440f6c69680"></a> 当 `编译分支 !USE_CUSTOM_BARRIER，前项的 else 分支，编译分支 __CUDA_ARCH__ >= 900，条件分支 (scope == Scope::CTA)，前项的 else 分支` 生效时，`scope` 必须等于 `Scope::CGA`。 [flashinfer@0cb2bc9b 第 89 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/barriers.cuh#L89)

[返回PORTABLE primitives 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
