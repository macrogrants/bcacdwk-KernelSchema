# PORTABLE copy · 编译时的形状与类型条件（1）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## assign.copy.pass · `::test`

<a id="gate-da33299f033cf2d9"></a> `__compressed_box_choose<T>()` 必须等于 `__compressed_box_specialization::__empty_non_final`。 [cccl@87686768 第 64 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/assign.copy.pass.cpp#L64)

<a id="gate-f51d0a05da10259a"></a> `__compressed_box_choose<T>()` 必须等于 `__compressed_box_specialization::__empty_non_final`。 [cccl@87686768 第 83 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/assign.copy.pass.cpp#L83)

<a id="gate-76111504af62d3fa"></a> `__compressed_box_choose<T>()` 必须等于 `__compressed_box_specialization::__empty_non_final`。 [cccl@87686768 第 97 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/assign.copy.pass.cpp#L97)

<a id="gate-966b802fed9a8fa6"></a> `__compressed_box_choose<T>()` 必须等于 `__compressed_box_specialization::__empty_non_final`。 [cccl@87686768 第 125 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/assign.copy.pass.cpp#L125)

<a id="gate-01d952cf2dabccde"></a> `__compressed_box_choose<T>()` 必须等于 `__compressed_box_specialization::__empty_non_final`。 [cccl@87686768 第 132 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/assign.copy.pass.cpp#L132)

<a id="gate-24a23ca53c14e557"></a> `__compressed_box_choose<T>()` 必须等于 `__compressed_box_specialization::__empty_non_final`。 [cccl@87686768 第 175 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/assign.copy.pass.cpp#L175)

<a id="gate-3ecd68b3ad0c048e"></a> `__compressed_box_choose<T>()` 必须等于 `__compressed_box_specialization::__store_inline`。 [cccl@87686768 第 76 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/assign.copy.pass.cpp#L76)

<a id="gate-f442d55fcafdc07f"></a> `__compressed_box_choose<T>()` 必须等于 `__compressed_box_specialization::__store_inline`。 [cccl@87686768 第 90 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/assign.copy.pass.cpp#L90)

<a id="gate-b89770adf21e9b44"></a> `__compressed_box_choose<T>()` 必须等于 `__compressed_box_specialization::__store_inline`。 [cccl@87686768 第 104 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/assign.copy.pass.cpp#L104)

<a id="gate-d29b7cf57b56a70a"></a> `__compressed_box_choose<T>()` 必须等于 `__compressed_box_specialization::__store_inline`。 [cccl@87686768 第 111 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/assign.copy.pass.cpp#L111)

<a id="gate-564303dd38b75bc2"></a> `__compressed_box_choose<T>()` 必须等于 `__compressed_box_specialization::__store_inline`。 [cccl@87686768 第 118 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/assign.copy.pass.cpp#L118)

<a id="gate-0e879b4149e3e085"></a> `__compressed_box_choose<T>()` 必须等于 `__compressed_box_specialization::__store_inline`。 [cccl@87686768 第 168 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/assign.copy.pass.cpp#L168)

<a id="gate-52d0f1f339fc21e2"></a> `__compressed_box_choose<T>()` 必须等于 `__compressed_box_specialization::__with_engaged`。 [cccl@87686768 第 139 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/assign.copy.pass.cpp#L139)

<a id="gate-78a9ea7f155da4b0"></a> `__compressed_box_choose<T>()` 必须等于 `__compressed_box_specialization::__with_engaged`。 [cccl@87686768 第 146 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/assign.copy.pass.cpp#L146)

<a id="gate-26713ad5106e2855"></a> `__compressed_box_choose<T>()` 必须等于 `__compressed_box_specialization::__with_engaged`。 [cccl@87686768 第 153 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/assign.copy.pass.cpp#L153)

<a id="gate-f3406ae93aed2584"></a> `__compressed_box_choose<T>()` 必须等于 `__compressed_box_specialization::__with_engaged`。 [cccl@87686768 第 160 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/assign.copy.pass.cpp#L160)

<a id="gate-e3cfea4e342ceed0"></a> `__compressed_box_copy_assign_available<T>` 必须等于 `__smf_availability::__available`。 [cccl@87686768 第 84 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/assign.copy.pass.cpp#L84)

<a id="gate-5e16489441b88eab"></a> `__compressed_box_copy_assign_available<T>` 必须等于 `__smf_availability::__available`。 [cccl@87686768 第 91 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/assign.copy.pass.cpp#L91)

<a id="gate-6bd2783eb74824d5"></a> `__compressed_box_copy_assign_available<T>` 必须等于 `__smf_availability::__available`。 [cccl@87686768 第 98 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/assign.copy.pass.cpp#L98)

<a id="gate-8e767fcf83b72a7f"></a> `__compressed_box_copy_assign_available<T>` 必须等于 `__smf_availability::__available`。 [cccl@87686768 第 105 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/assign.copy.pass.cpp#L105)

<a id="gate-909c2e2a57ea0e2a"></a> `__compressed_box_copy_assign_available<T>` 必须等于 `__smf_availability::__available`。 [cccl@87686768 第 112 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/assign.copy.pass.cpp#L112)

<a id="gate-52ccecf4ecd67be2"></a> `__compressed_box_copy_assign_available<T>` 必须等于 `__smf_availability::__available`。 [cccl@87686768 第 119 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/assign.copy.pass.cpp#L119)

<a id="gate-90cd5e7f55a27409"></a> `__compressed_box_copy_assign_available<T>` 必须等于 `__smf_availability::__available`。 [cccl@87686768 第 126 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/assign.copy.pass.cpp#L126)

<a id="gate-7645e70d836d7d5d"></a> `__compressed_box_copy_assign_available<T>` 必须等于 `__smf_availability::__available`。 [cccl@87686768 第 133 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/assign.copy.pass.cpp#L133)

<a id="gate-e14433f3b2275e5b"></a> `__compressed_box_copy_assign_available<T>` 必须等于 `__smf_availability::__available`。 [cccl@87686768 第 140 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/assign.copy.pass.cpp#L140)

<a id="gate-1963de0c38d139a7"></a> `__compressed_box_copy_assign_available<T>` 必须等于 `__smf_availability::__available`。 [cccl@87686768 第 147 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/assign.copy.pass.cpp#L147)

<a id="gate-131f6a8aafcce59e"></a> `__compressed_box_copy_assign_available<T>` 必须等于 `__smf_availability::__available`。 [cccl@87686768 第 154 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/assign.copy.pass.cpp#L154)

<a id="gate-fab90177bdf103d9"></a> `__compressed_box_copy_assign_available<T>` 必须等于 `__smf_availability::__available`。 [cccl@87686768 第 161 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/assign.copy.pass.cpp#L161)

<a id="gate-14654fa97ea9b9a4"></a> `__compressed_box_copy_assign_available<T>` 必须等于 `__smf_availability::__deleted`。 [cccl@87686768 第 169 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/assign.copy.pass.cpp#L169)

<a id="gate-c28fe23b35b19fe6"></a> `__compressed_box_copy_assign_available<T>` 必须等于 `__smf_availability::__deleted`。 [cccl@87686768 第 176 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/assign.copy.pass.cpp#L176)

<a id="gate-04af6aa58d60d30f"></a> `__compressed_box_copy_assign_available<T>` 必须等于 `__smf_availability::__trivial`。 [cccl@87686768 第 65 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/assign.copy.pass.cpp#L65)

<a id="gate-b813744dfddaee3a"></a> `__compressed_box_copy_assign_available<T>` 必须等于 `__smf_availability::__trivial`。 [cccl@87686768 第 77 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/assign.copy.pass.cpp#L77)

<a id="gate-32aac6ae2fa376ed"></a> `cuda::std::is_nothrow_copy_assignable_v<box<T, int, int>>` 必须等于 `is_noexcept`。 [cccl@87686768 第 51 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/assign.copy.pass.cpp#L51)

<a id="gate-9a8ed71c701bd35e"></a> `cuda::std::is_nothrow_copy_assignable_v<box<T, int>>` 必须等于 `is_noexcept`。 [cccl@87686768 第 44 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/assign.copy.pass.cpp#L44)

<a id="gate-56d60545d93611f3"></a> `cuda::std::is_nothrow_copy_assignable_v<box<T>>` 必须等于 `is_noexcept`。 [cccl@87686768 第 37 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/assign.copy.pass.cpp#L37)

## cooperative_copy · `::cooperative_copy`

<a id="gate-3cef6e35692f39e6"></a> 以下任选一项：（`DstEngine` 必须满足全局存储条件）；（`DstEngine` 必须满足共享内存条件）。 [cutlass@e8ecfad7 第 134 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/cooperative_copy.hpp#L134)

<a id="gate-3382deb25615e03e"></a> 以下任选一项：（`DstEngine` 必须满足全局存储条件）；（`DstEngine` 必须满足共享内存条件）。 [cutlass@71275920 第 134 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/algorithm/cooperative_copy.hpp#L134)

<a id="gate-8d402b6f1ab89532"></a> 以下任选一项：（`SrcEngine` 必须满足全局存储条件）；（`SrcEngine` 必须满足共享内存条件）。 [cutlass@e8ecfad7 第 132 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/cooperative_copy.hpp#L132)

<a id="gate-d1f771053d5c95a5"></a> 以下任选一项：（`SrcEngine` 必须满足全局存储条件）；（`SrcEngine` 必须满足共享内存条件）。 [cutlass@71275920 第 132 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/algorithm/cooperative_copy.hpp#L132)

<a id="gate-660453a5ce8af3f0"></a> 当 `条件分支 (total_elem % NumThreads != 0)，条件分支 (common_elem > 1 && MaxVecBits > elem_bits)` 生效时，`vec_bits` 最小为 `8`。 [cutlass@e8ecfad7 第 199 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/cooperative_copy.hpp#L199)

<a id="gate-b4cfcb561ff27e0a"></a> 当 `条件分支 (total_elem % NumThreads != 0)，条件分支 (common_elem > 1 && MaxVecBits > elem_bits)` 生效时，`vec_bits` 最小为 `8`。 [cutlass@71275920 第 199 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/algorithm/cooperative_copy.hpp#L199)

<a id="gate-830a3d047752aa41"></a> 以下任选一项：（`MaxVecBits` 必须等于 `sizeof_bits_v<typename SrcEngine::value_type>`）；（`MaxVecBits` 必须等于 `8`）；（`MaxVecBits` 必须等于 `16`）；（`MaxVecBits` 必须等于 `32`）；（`MaxVecBits` 必须等于 `64`）；（`MaxVecBits` 必须等于 `128`）。 [cutlass@e8ecfad7 第 128 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/cooperative_copy.hpp#L128)

<a id="gate-4c0829228c6f5d71"></a> 以下任选一项：（`MaxVecBits` 必须等于 `sizeof_bits_v<typename SrcEngine::value_type>`）；（`MaxVecBits` 必须等于 `8`）；（`MaxVecBits` 必须等于 `16`）；（`MaxVecBits` 必须等于 `32`）；（`MaxVecBits` 必须等于 `64`）；（`MaxVecBits` 必须等于 `128`）。 [cutlass@71275920 第 128 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/algorithm/cooperative_copy.hpp#L128)

<a id="gate-ca71c40f71ea6046"></a> `typename SrcEngine::value_type`、`typename DstEngine::value_type` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 127 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/cooperative_copy.hpp#L127)

<a id="gate-542df8ff9c87bc0e"></a> `typename SrcEngine::value_type`、`typename DstEngine::value_type` 必须满足“类型相同”。 [cutlass@71275920 第 127 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/algorithm/cooperative_copy.hpp#L127)

<a id="gate-bd3098b6a3e738ba"></a> 同时满足：（`decltype(shape(src))` 必须满足编译期静态形状或布局条件）；（`decltype(shape(dst))` 必须满足编译期静态形状或布局条件）。 [cutlass@e8ecfad7 第 124 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/cooperative_copy.hpp#L124)

<a id="gate-92e6bb0205cc107b"></a> 同时满足：（`decltype(shape(src))` 必须满足编译期静态形状或布局条件）；（`decltype(shape(dst))` 必须满足编译期静态形状或布局条件）。 [cutlass@71275920 第 124 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/algorithm/cooperative_copy.hpp#L124)

<a id="gate-ddc333c2b6331698"></a> 当 `条件分支 (total_elem % NumThreads != 0)，前项的 else 分支` 生效时，`size(common_domain_src)` 必须等于 `Int<vec_elem*vec_thrs>{}`。 [cutlass@e8ecfad7 第 250 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/cooperative_copy.hpp#L250)

<a id="gate-78e5a7a9f3fb86aa"></a> 当 `条件分支 (total_elem % NumThreads != 0)，前项的 else 分支` 生效时，`size(common_domain_src)` 必须等于 `Int<vec_elem*vec_thrs>{}`。 [cutlass@71275920 第 250 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/algorithm/cooperative_copy.hpp#L250)

<a id="gate-285462bf3026e05a"></a> `size(src)` 必须等于 `size(dst)`。 [cutlass@e8ecfad7 第 125 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/cooperative_copy.hpp#L125)

<a id="gate-99c36cbc25fe2ed2"></a> `size(src)` 必须等于 `size(dst)`。 [cutlass@71275920 第 125 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/algorithm/cooperative_copy.hpp#L125)

<a id="gate-62387f27f02f0cff"></a> 当 `条件分支 (total_elem % NumThreads != 0)，条件分支 (common_elem > 1 && MaxVecBits > elem_bits)` 生效时，`vec_bits` 可被 `elem_bits` 整除。 [cutlass@e8ecfad7 第 198 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/cooperative_copy.hpp#L198)

<a id="gate-887394944a3b7b09"></a> 当 `条件分支 (total_elem % NumThreads != 0)，前项的 else 分支` 生效时，`vec_bits` 可被 `elem_bits` 整除。 [cutlass@e8ecfad7 第 233 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/cooperative_copy.hpp#L233)

<a id="gate-573594d17926d9ae"></a> 当 `条件分支 (total_elem % NumThreads != 0)，条件分支 (common_elem > 1 && MaxVecBits > elem_bits)` 生效时，`vec_bits` 可被 `elem_bits` 整除。 [cutlass@71275920 第 198 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/algorithm/cooperative_copy.hpp#L198)

<a id="gate-eab61af1553775b7"></a> 当 `条件分支 (total_elem % NumThreads != 0)，前项的 else 分支` 生效时，`vec_bits` 可被 `elem_bits` 整除。 [cutlass@71275920 第 233 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/algorithm/cooperative_copy.hpp#L233)

<a id="gate-6b4318266bb6b126"></a> 当 `条件分支 (total_elem % NumThreads != 0)，前项的 else 分支` 生效时，`vec_bits` 最小为 `8`。 [cutlass@e8ecfad7 第 234 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/cooperative_copy.hpp#L234)

<a id="gate-20b94b9666ef7b00"></a> 当 `条件分支 (total_elem % NumThreads != 0)，前项的 else 分支` 生效时，`vec_bits` 最小为 `8`。 [cutlass@71275920 第 234 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/algorithm/cooperative_copy.hpp#L234)

## cooperative_copy · `::test_cooperative_copy_default`

<a id="gate-650b1266331619c9"></a> 当 `条件分支 (MaxVecBits < cute::sizeof_bits_v<value_type>)，前项的 else 分支` 生效时，`(max_vec_bytes % T 的字节数)` 必须等于 `0`。 [cutlass@e8ecfad7 第 179 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_copy.cu#L179)

<a id="gate-8a97ee5ffd7e73f2"></a> 当 `条件分支 (MaxVecBits < cute::sizeof_bits_v<value_type>)，前项的 else 分支` 生效时，`(max_vec_bytes % T 的字节数)` 必须等于 `0`。 [cutlass@71275920 第 179 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/ampere/cooperative_copy.cu#L179)

<a id="gate-36eab7e2e80bc438"></a> `size(layout1)` 必须等于 `size(layout2)`。 [cutlass@e8ecfad7 第 162 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_copy.cu#L162)

<a id="gate-04199740f00ce2c4"></a> `size(layout1)` 必须等于 `size(layout2)`。 [cutlass@71275920 第 162 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/ampere/cooperative_copy.cu#L162)

## copy · `::__copy_bytes_impl`

<a id="gate-3add095310eead50"></a> 当 `编译分支 _CCCL_CTK_AT_LEAST(13, 0)` 生效时，`_SrcLayout`、`_DstLayout` 必须满足“类型相同”。 [cccl@87686768 第 116 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__algorithm/copy.h#L116)

## copy · `::copy`

<a id="gate-abe32afafc6da632"></a> 当 `条件分支 (SrcLayout::rank == 1)，前项的 else 分支，条件分支 (is_static<decltype(shape(src_v))>::value && is_static<decltype(shape(dst_v))>::value)` 生效时，`cosize<0,1>(dst_n.layout())` 必须等于 `Int<1>{}`。 [cutlass@e8ecfad7 第 212 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/copy.hpp#L212)

<a id="gate-952a615a6f44a3cf"></a> 当 `条件分支 (SrcLayout::rank == 1)，前项的 else 分支，条件分支 (is_static<decltype(shape(src_v))>::value && is_static<decltype(shape(dst_v))>::value)` 生效时，`cosize<0,1>(dst_n.layout())` 必须等于 `Int<1>{}`。 [cutlass@71275920 第 212 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/algorithm/copy.hpp#L212)

<a id="gate-faf05c87fe24911d"></a> 当 `条件分支 (SrcLayout::rank == 1)，前项的 else 分支，条件分支 (is_static<decltype(shape(src_v))>::value && is_static<decltype(shape(dst_v))>::value)` 生效时，`cosize<0,1>(src_n.layout())` 必须等于 `Int<1>{}`。 [cutlass@e8ecfad7 第 213 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/copy.hpp#L213)

<a id="gate-62d1d3ac3d3614c4"></a> 当 `条件分支 (SrcLayout::rank == 1)，前项的 else 分支，条件分支 (is_static<decltype(shape(src_v))>::value && is_static<decltype(shape(dst_v))>::value)` 生效时，`cosize<0,1>(src_n.layout())` 必须等于 `Int<1>{}`。 [cutlass@71275920 第 213 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/algorithm/copy.hpp#L213)

<a id="gate-52def9f64058aa65"></a> 当 `编译分支 defined(CUTE_COPY_ATOM_TMA_SM90_ENABLED)` 生效时，以下任选一项：（同时满足：（`SrcEngine` 必须满足全局存储条件）；（`DstEngine` 必须满足共享内存条件））；（同时满足：（`SrcEngine` 必须满足共享内存条件）；（`DstEngine` 必须满足全局存储条件））。 [cutlass@e8ecfad7 第 382 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/copy.hpp#L382)

<a id="gate-c1f362405c6433f8"></a> 当 `编译分支 defined(CUTE_COPY_ATOM_TMA_SM90_ENABLED)` 生效时，以下任选一项：（同时满足：（`SrcEngine` 必须满足全局存储条件）；（`DstEngine` 必须满足共享内存条件））；（同时满足：（`SrcEngine` 必须满足共享内存条件）；（`DstEngine` 必须满足全局存储条件））。 [cutlass@71275920 第 382 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/algorithm/copy.hpp#L382)

<a id="gate-ef2ac66ff359dcda"></a> 当 `条件分支 (SrcLayout::rank == 1)，前项的 else 分支，条件分支 (is_static<decltype(shape(src_v))>::value && is_static<decltype(shape(dst_v))>::value)` 生效时，`dst_n 的 mode 1,0 长度` 必须等于 `Int<1>{}`。 [cutlass@e8ecfad7 第 214 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/copy.hpp#L214)

<a id="gate-e80a83f80483b15d"></a> 当 `条件分支 (SrcLayout::rank == 1)，前项的 else 分支，条件分支 (is_static<decltype(shape(src_v))>::value && is_static<decltype(shape(dst_v))>::value)` 生效时，`dst_n 的 mode 1,0 长度` 必须等于 `Int<1>{}`。 [cutlass@71275920 第 214 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/algorithm/copy.hpp#L214)

<a id="gate-93cb69263c52a782"></a> 当 `条件分支 (SrcLayout::rank == 1)，前项的 else 分支，条件分支 (is_static<decltype(shape(src_v))>::value && is_static<decltype(shape(dst_v))>::value)` 生效时，`src_n 的 mode 1,0 长度` 必须等于 `Int<1>{}`。 [cutlass@e8ecfad7 第 215 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/copy.hpp#L215)

<a id="gate-8b312b8cc0976ac9"></a> 当 `条件分支 (SrcLayout::rank == 1)，前项的 else 分支，条件分支 (is_static<decltype(shape(src_v))>::value && is_static<decltype(shape(dst_v))>::value)` 生效时，`src_n 的 mode 1,0 长度` 必须等于 `Int<1>{}`。 [cutlass@71275920 第 215 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/algorithm/copy.hpp#L215)

<a id="gate-55d6c028d3a14c36"></a> `SrcLayout::rank` 必须等于 `DstLayout::rank`。 [cutlass@e8ecfad7 第 193 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/copy.hpp#L193)

<a id="gate-7fd13b61229d6829"></a> `SrcLayout::rank` 必须等于 `DstLayout::rank`。 [cutlass@71275920 第 193 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/algorithm/copy.hpp#L193)

<a id="gate-9c3cdb090622eff2"></a> 当 `条件分支 (is_constant<true, decltype(size(src) == size(dst))>::value)` 生效时，`cosize<0>(dst_n.layout())` 必须等于 `Int<1>{}`。 [cutlass@e8ecfad7 第 298 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/copy.hpp#L298)

<a id="gate-fd8b413d954f336a"></a> 当 `条件分支 (is_constant<true, decltype(size(src) == size(dst))>::value)` 生效时，`cosize<0>(dst_n.layout())` 必须等于 `Int<1>{}`。 [cutlass@71275920 第 298 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/algorithm/copy.hpp#L298)

<a id="gate-5302f5fe2cbad171"></a> 当 `条件分支 (is_constant<true, decltype(size(src) == size(dst))>::value)` 生效时，`cosize<0>(src_n.layout())` 必须等于 `Int<1>{}`。 [cutlass@e8ecfad7 第 299 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/copy.hpp#L299)

<a id="gate-fc06010cbc7ec4c7"></a> 当 `条件分支 (is_constant<true, decltype(size(src) == size(dst))>::value)` 生效时，`cosize<0>(src_n.layout())` 必须等于 `Int<1>{}`。 [cutlass@71275920 第 299 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/algorithm/copy.hpp#L299)

<a id="gate-33fb6d951abadc8a"></a> 当 `编译分支 defined(CUTE_COPY_ATOM_TMA_SM90_ENABLED)` 生效时，`SrcType`、`DstType` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 381 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/copy.hpp#L381)

<a id="gate-19e4f729c350da91"></a> 当 `编译分支 defined(CUTE_COPY_ATOM_TMA_SM90_ENABLED)` 生效时，`SrcType`、`DstType` 必须满足“类型相同”。 [cutlass@71275920 第 381 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/algorithm/copy.hpp#L381)

<a id="gate-8e7a8c71600824ef"></a> 进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 493 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/copy.hpp#L493)

<a id="gate-02dcdcecc9ae1bb2"></a> 进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@71275920 第 493 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/algorithm/copy.hpp#L493)

<a id="gate-1e8be30d3859c7f6"></a> `decltype(Int<common_elem>{} * sizeof_bits_v<typename DstEngine::value_type>)` 必须满足整型条件。 [cutlass@e8ecfad7 第 252 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/copy.hpp#L252)

<a id="gate-09d0e68ac89e3a7b"></a> `decltype(Int<common_elem>{} * sizeof_bits_v<typename DstEngine::value_type>)` 必须满足整型条件。 [cutlass@71275920 第 252 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/algorithm/copy.hpp#L252)

<a id="gate-bcb99b88ac02aeb7"></a> 当 `条件分支 (SrcLayout::rank == 1)，前项的 else 分支，条件分支 (is_static<decltype(shape(src_v))>::value && is_static<decltype(shape(dst_v))>::value)` 生效时，`shape<0>(dst_c)` 必须等于 `shape<0>(dst)`。 [cutlass@e8ecfad7 第 221 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/copy.hpp#L221)

<a id="gate-8f56f293bfed8c1e"></a> 当 `条件分支 (SrcLayout::rank == 1)，前项的 else 分支，条件分支 (is_static<decltype(shape(src_v))>::value && is_static<decltype(shape(dst_v))>::value)` 生效时，`shape<0>(dst_c)` 必须等于 `shape<0>(dst)`。 [cutlass@71275920 第 221 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/algorithm/copy.hpp#L221)

<a id="gate-f115f5a4b95e7288"></a> 当 `条件分支 (SrcLayout::rank == 1)，前项的 else 分支，条件分支 (is_static<decltype(shape(src_v))>::value && is_static<decltype(shape(dst_v))>::value)` 生效时，`shape<0>(src_c)` 必须等于 `shape<0>(src)`。 [cutlass@e8ecfad7 第 222 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/copy.hpp#L222)

<a id="gate-f0797e72ef08e89f"></a> 当 `条件分支 (SrcLayout::rank == 1)，前项的 else 分支，条件分支 (is_static<decltype(shape(src_v))>::value && is_static<decltype(shape(dst_v))>::value)` 生效时，`shape<0>(src_c)` 必须等于 `shape<0>(src)`。 [cutlass@71275920 第 222 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/algorithm/copy.hpp#L222)

<a id="gate-022e7e47a5ae1cab"></a> 当 `条件分支 (SrcLayout::rank == 1)，前项的 else 分支，条件分支 (is_static<decltype(shape(src_v))>::value && is_static<decltype(shape(dst_v))>::value)` 生效时，`src_c 的 mode 1 长度` 必须等于 `dst_c 的 mode 1 长度`。 [cutlass@e8ecfad7 第 220 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/copy.hpp#L220)

<a id="gate-e758981ca5b99e54"></a> 当 `条件分支 (SrcLayout::rank == 1)，前项的 else 分支，条件分支 (is_static<decltype(shape(src_v))>::value && is_static<decltype(shape(dst_v))>::value)` 生效时，`src_c 的 mode 1 长度` 必须等于 `dst_c 的 mode 1 长度`。 [cutlass@71275920 第 220 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/algorithm/copy.hpp#L220)

<a id="gate-767e0526f28f1c3a"></a> 当 `条件分支 (SrcLayout::rank == 1)，前项的 else 分支，条件分支 (is_static<decltype(shape(src_v))>::value && is_static<decltype(shape(dst_v))>::value)` 生效时，`src_n 的 mode 1 长度` 必须等于 `dst_n 的 mode 1 长度`。 [cutlass@e8ecfad7 第 211 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/copy.hpp#L211)

<a id="gate-6f86f7676d12af59"></a> 当 `条件分支 (SrcLayout::rank == 1)，前项的 else 分支，条件分支 (is_static<decltype(shape(src_v))>::value && is_static<decltype(shape(dst_v))>::value)` 生效时，`src_n 的 mode 1 长度` 必须等于 `dst_n 的 mode 1 长度`。 [cutlass@71275920 第 211 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/algorithm/copy.hpp#L211)

<a id="gate-b32d1f28144bb47d"></a> 当 `条件分支 (SrcLayout::rank == 1)，前项的 else 分支，条件分支 (is_static<decltype(shape(src_v))>::value && is_static<decltype(shape(dst_v))>::value)` 生效时，`src_v 的 mode 1 长度` 必须等于 `dst_v 的 mode 1 长度`。 [cutlass@e8ecfad7 第 203 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/copy.hpp#L203)

<a id="gate-ab41268ef349a03a"></a> 当 `条件分支 (SrcLayout::rank == 1)，前项的 else 分支，条件分支 (is_static<decltype(shape(src_v))>::value && is_static<decltype(shape(dst_v))>::value)` 生效时，`src_v 的 mode 1 长度` 必须等于 `dst_v 的 mode 1 长度`。 [cutlass@71275920 第 203 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/algorithm/copy.hpp#L203)

<a id="gate-60a105e5757aa983"></a> 当 `编译分支 defined(CUTE_COPY_ATOM_TMA_SM90_ENABLED)` 生效时，`vec_bits` 最小为 `128`。 [cutlass@e8ecfad7 第 394 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/copy.hpp#L394)

<a id="gate-b7cd4e44f4314733"></a> 当 `编译分支 defined(CUTE_COPY_ATOM_TMA_SM90_ENABLED)` 生效时，`vec_bits` 最小为 `128`。 [cutlass@71275920 第 394 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/algorithm/copy.hpp#L394)

## copy · `::copy_if`

<a id="gate-e5ebcaf437f9d7b9"></a> 当 `条件分支 (PrdLayout::rank == SrcLayout::rank - 1)，前项的 else 分支` 生效时，`SrcLayout::rank` 必须等于 `DstLayout::rank`。 [cutlass@e8ecfad7 第 84 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/copy.hpp#L84)

<a id="gate-c81a0a8197bdfaed"></a> 当 `条件分支 (PrdLayout::rank == SrcLayout::rank - 1)，前项的 else 分支` 生效时，`SrcLayout::rank` 必须等于 `DstLayout::rank`。 [cutlass@71275920 第 84 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/algorithm/copy.hpp#L84)

<a id="gate-9dc03aa8098f370b"></a> 当 `条件分支 (PrdLayout::rank == SrcLayout::rank - 1)，前项的 else 分支` 生效时，`SrcLayout::rank` 必须等于 `PrdLayout::rank`。 [cutlass@e8ecfad7 第 85 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/copy.hpp#L85)

<a id="gate-8798c8b207bbe2ee"></a> 当 `条件分支 (PrdLayout::rank == SrcLayout::rank - 1)，前项的 else 分支` 生效时，`SrcLayout::rank` 必须等于 `PrdLayout::rank`。 [cutlass@71275920 第 85 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/algorithm/copy.hpp#L85)

<a id="gate-46f49ed0d7cd28c2"></a> 进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 481 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/copy.hpp#L481)

<a id="gate-c9b32965e3a375a5"></a> 进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@71275920 第 481 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/algorithm/copy.hpp#L481)

## copy · `AutoVectorizingCopyWithAssumedAlignment`

<a id="gate-5a822d7edce7d046"></a> 以下任选一项：（`MaxVecBits` 必须等于 `8`）；（`MaxVecBits` 必须等于 `16`）；（`MaxVecBits` 必须等于 `32`）；（`MaxVecBits` 必须等于 `64`）；（`MaxVecBits` 必须等于 `128`）。 [cutlass@e8ecfad7 第 72 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy.hpp#L72)

<a id="gate-f56ade43f80635c4"></a> 以下任选一项：（`MaxVecBits` 必须等于 `8`）；（`MaxVecBits` 必须等于 `16`）；（`MaxVecBits` 必须等于 `32`）；（`MaxVecBits` 必须等于 `64`）；（`MaxVecBits` 必须等于 `128`）。 [cutlass@71275920 第 72 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/copy.hpp#L72)

## copy · `UniversalCopy`

<a id="gate-83fe83a5056f12bd"></a> `sizeof_bits_v<D>` 最小为 `8`。 [cutlass@e8ecfad7 第 53 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy.hpp#L53)

<a id="gate-0b87ad9351580810"></a> `sizeof_bits_v<D>` 最小为 `8`。 [cutlass@71275920 第 53 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/copy.hpp#L53)

<a id="gate-f8b1a9c653fd9121"></a> `sizeof_bits_v<S>` 最小为 `8`。 [cutlass@e8ecfad7 第 52 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy.hpp#L52)

<a id="gate-c1170f2a83270abf"></a> `sizeof_bits_v<S>` 最小为 `8`。 [cutlass@71275920 第 52 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/copy.hpp#L52)

## copy.pass · `::test_copy_constructor`

<a id="gate-e5bdb5789096aa8a"></a> `const C&`、`C` 必须满足“可转换到后者”。 [cccl@87686768 第 36 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/complex/complex.number/complex.members/constructors/copy.pass.cpp#L36)

<a id="gate-400d9e7752e34d23"></a> `cuda::std::is_trivially_copy_constructible_v<C>` 必须等于 `cuda::std::is_trivially_copy_constructible_v<T>`。 [cccl@87686768 第 30 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/complex/complex.number/complex.members/constructors/copy.pass.cpp#L30)

[返回PORTABLE copy 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
