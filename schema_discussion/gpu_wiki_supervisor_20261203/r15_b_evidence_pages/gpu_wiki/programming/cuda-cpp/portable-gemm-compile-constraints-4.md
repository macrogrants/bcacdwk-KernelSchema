# PORTABLE gemm · 编译时的形状与类型条件（4）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## cooperative_gemm_common · `::test_cooperative_gemm`

<a id="gate-aa0fd2307ae66e09"></a> `smem_a_layout 的 mode 1 长度` 必须等于 `smem_b_layout 的 mode 1 长度`。 [cutlass@e8ecfad7 第 398 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/cooperative_gemm_common.hpp#L398)

<a id="gate-5c1fb4e472a07da0"></a> `smem_a_layout 的 mode 1 长度` 必须等于 `smem_b_layout 的 mode 1 长度`。 [cutlass@f3fde583 第 398 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/cooperative_gemm_common.hpp#L398)

<a id="gate-c898fd26d51fd771"></a> `smem_a_layout 的 mode 1 长度` 必须等于 `smem_b_layout 的 mode 1 长度`。 [cutlass@df18f5e4 第 394 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/cooperative_gemm_common.hpp#L394)

<a id="gate-122bf2831d567310"></a> `typename fp64_tester<TA>::value_type`、`typename fp64_tester<TB>::value_type` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 389 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/cooperative_gemm_common.hpp#L389)

<a id="gate-186af60b4aad8e27"></a> `typename fp64_tester<TA>::value_type`、`typename fp64_tester<TB>::value_type` 必须满足“类型相同”。 [cutlass@f3fde583 第 389 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/cooperative_gemm_common.hpp#L389)

<a id="gate-56c7fcc67276c7bb"></a> `typename fp64_tester<TA>::value_type`、`typename fp64_tester<TB>::value_type` 必须满足“类型相同”。 [cutlass@df18f5e4 第 385 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/cooperative_gemm_common.hpp#L385)

<a id="gate-41ea68041ee807c4"></a> `typename fp64_tester<TB>::value_type`、`typename fp64_tester<TC>::value_type` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 390 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/cooperative_gemm_common.hpp#L390)

<a id="gate-766aa304c1d76ae7"></a> `typename fp64_tester<TB>::value_type`、`typename fp64_tester<TC>::value_type` 必须满足“类型相同”。 [cutlass@f3fde583 第 390 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/cooperative_gemm_common.hpp#L390)

<a id="gate-bdcf6eae8c9b0e72"></a> `typename fp64_tester<TB>::value_type`、`typename fp64_tester<TC>::value_type` 必须满足“类型相同”。 [cutlass@df18f5e4 第 386 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/cooperative_gemm_common.hpp#L386)

## cooperative_gemm_common · `::test_cooperative_gemm_rmem_c`

<a id="gate-18542ce9610657dd"></a> `size(gmem_a_layout)` 必须等于 `size(smem_a_layout)`。 [cutlass@e8ecfad7 第 525 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/cooperative_gemm_common.hpp#L525)

<a id="gate-835f3acc1f4d4fae"></a> `size(gmem_a_layout)` 必须等于 `size(smem_a_layout)`。 [cutlass@f3fde583 第 525 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/cooperative_gemm_common.hpp#L525)

<a id="gate-5a047a05ac8fd975"></a> `size(gmem_a_layout)` 必须等于 `size(smem_a_layout)`。 [cutlass@df18f5e4 第 520 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/cooperative_gemm_common.hpp#L520)

<a id="gate-92928f249213032e"></a> `size(gmem_b_layout)` 必须等于 `size(smem_b_layout)`。 [cutlass@e8ecfad7 第 526 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/cooperative_gemm_common.hpp#L526)

<a id="gate-f2bfa6ab650ca410"></a> `size(gmem_b_layout)` 必须等于 `size(smem_b_layout)`。 [cutlass@f3fde583 第 526 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/cooperative_gemm_common.hpp#L526)

<a id="gate-02a0c7cb7e9e3318"></a> `size(gmem_b_layout)` 必须等于 `size(smem_b_layout)`。 [cutlass@df18f5e4 第 521 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/cooperative_gemm_common.hpp#L521)

<a id="gate-15e7b88f20dd80f5"></a> `gmem_a_layout 的 mode 0 长度` 必须等于 `gmem_c_layout 的 mode 0 长度`。 [cutlass@e8ecfad7 第 519 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/cooperative_gemm_common.hpp#L519)

<a id="gate-dc6e24be27d09734"></a> `gmem_a_layout 的 mode 0 长度` 必须等于 `gmem_c_layout 的 mode 0 长度`。 [cutlass@f3fde583 第 519 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/cooperative_gemm_common.hpp#L519)

<a id="gate-212afa3b253fbb8e"></a> `gmem_a_layout 的 mode 0 长度` 必须等于 `gmem_c_layout 的 mode 0 长度`。 [cutlass@df18f5e4 第 514 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/cooperative_gemm_common.hpp#L514)

<a id="gate-690f784fdf7b2e90"></a> `gmem_b_layout 的 mode 0 长度` 必须等于 `gmem_c_layout 的 mode 1 长度`。 [cutlass@e8ecfad7 第 520 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/cooperative_gemm_common.hpp#L520)

<a id="gate-f1b59c38c55c1572"></a> `gmem_b_layout 的 mode 0 长度` 必须等于 `gmem_c_layout 的 mode 1 长度`。 [cutlass@f3fde583 第 520 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/cooperative_gemm_common.hpp#L520)

<a id="gate-f5596b8fe4205987"></a> `gmem_b_layout 的 mode 0 长度` 必须等于 `gmem_c_layout 的 mode 1 长度`。 [cutlass@df18f5e4 第 515 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/cooperative_gemm_common.hpp#L515)

<a id="gate-ed755ae097f4be3f"></a> `gmem_a_layout 的 mode 1 长度` 必须等于 `gmem_b_layout 的 mode 1 长度`。 [cutlass@e8ecfad7 第 521 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/cooperative_gemm_common.hpp#L521)

<a id="gate-8b27221d70c3c093"></a> `gmem_a_layout 的 mode 1 长度` 必须等于 `gmem_b_layout 的 mode 1 长度`。 [cutlass@f3fde583 第 521 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/cooperative_gemm_common.hpp#L521)

<a id="gate-4b72a3b984ade121"></a> `gmem_a_layout 的 mode 1 长度` 必须等于 `gmem_b_layout 的 mode 1 长度`。 [cutlass@df18f5e4 第 516 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/cooperative_gemm_common.hpp#L516)

<a id="gate-9d179a6d8491eed4"></a> `smem_a_layout 的 mode 1 长度` 必须等于 `smem_b_layout 的 mode 1 长度`。 [cutlass@e8ecfad7 第 523 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/cooperative_gemm_common.hpp#L523)

<a id="gate-3a31eb8ff64bc0df"></a> `smem_a_layout 的 mode 1 长度` 必须等于 `smem_b_layout 的 mode 1 长度`。 [cutlass@f3fde583 第 523 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/cooperative_gemm_common.hpp#L523)

<a id="gate-1407a28d5d14405d"></a> `smem_a_layout 的 mode 1 长度` 必须等于 `smem_b_layout 的 mode 1 长度`。 [cutlass@df18f5e4 第 518 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/cooperative_gemm_common.hpp#L518)

## copy · `::copy`

<a id="gate-17c000b2baa808d6"></a> 当 `条件分支 (SrcLayout::rank == 1)，前项的 else 分支，条件分支 (is_static<decltype(shape(src_v))>::value && is_static<decltype(shape(dst_v))>::value)` 生效时，`cosize<0,1>(dst_n.layout())` 必须等于 `Int<1>{}`。 [cutlass@f3fde583 第 212 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/copy.hpp#L212)

<a id="gate-c123a7cdac8bbbcd"></a> 当 `条件分支 (SrcLayout::rank == 1)，前项的 else 分支，条件分支 (is_static<decltype(shape(src_v))>::value && is_static<decltype(shape(dst_v))>::value)` 生效时，`cosize<0,1>(dst_n.layout())` 必须等于 `Int<1>{}`。 [cutlass@df18f5e4 第 197 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/algorithm/copy.hpp#L197)

<a id="gate-4fcbdda464a31535"></a> 当 `条件分支 (SrcLayout::rank == 1)，前项的 else 分支，条件分支 (is_static<decltype(shape(src_v))>::value && is_static<decltype(shape(dst_v))>::value)` 生效时，`cosize<0,1>(src_n.layout())` 必须等于 `Int<1>{}`。 [cutlass@f3fde583 第 213 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/copy.hpp#L213)

<a id="gate-51837ca43c97de13"></a> 当 `条件分支 (SrcLayout::rank == 1)，前项的 else 分支，条件分支 (is_static<decltype(shape(src_v))>::value && is_static<decltype(shape(dst_v))>::value)` 生效时，`cosize<0,1>(src_n.layout())` 必须等于 `Int<1>{}`。 [cutlass@df18f5e4 第 198 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/algorithm/copy.hpp#L198)

<a id="gate-66d8fa6f3ce6a9bd"></a> 当 `编译分支 defined(CUTE_COPY_ATOM_TMA_SM90_ENABLED)` 生效时，以下任选一项：（同时满足：（`SrcEngine` 必须满足全局存储条件）；（`DstEngine` 必须满足共享内存条件））；（同时满足：（`SrcEngine` 必须满足共享内存条件）；（`DstEngine` 必须满足全局存储条件））。 [cute-gemm@37f3a01e 第 350 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/algorithm/copy.hpp#L350)

<a id="gate-0122a8a7e482c1c0"></a> 当 `编译分支 defined(CUTE_COPY_ATOM_TMA_SM90_ENABLED)` 生效时，以下任选一项：（同时满足：（`SrcEngine` 必须满足全局存储条件）；（`DstEngine` 必须满足共享内存条件））；（同时满足：（`SrcEngine` 必须满足共享内存条件）；（`DstEngine` 必须满足全局存储条件））。 [cutlass@f3fde583 第 382 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/copy.hpp#L382)

<a id="gate-bc5fa856006e7960"></a> 当 `编译分支 defined(CUTE_COPY_ATOM_TMA_SM90_ENABLED)` 生效时，以下任选一项：（同时满足：（`SrcEngine` 必须满足全局存储条件）；（`DstEngine` 必须满足共享内存条件））；（同时满足：（`SrcEngine` 必须满足共享内存条件）；（`DstEngine` 必须满足全局存储条件））。 [cutlass@df18f5e4 第 351 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/algorithm/copy.hpp#L351)

<a id="gate-f163382823713c1f"></a> 当 `条件分支 (SrcLayout::rank == 1)，前项的 else 分支，条件分支 (is_static<decltype(shape(src_v))>::value && is_static<decltype(shape(dst_v))>::value)` 生效时，`dst_n 的 mode 1,0 长度` 必须等于 `Int<1>{}`。 [cutlass@f3fde583 第 214 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/copy.hpp#L214)

<a id="gate-b620ceb4c06d75b9"></a> 当 `条件分支 (SrcLayout::rank == 1)，前项的 else 分支，条件分支 (is_static<decltype(shape(src_v))>::value && is_static<decltype(shape(dst_v))>::value)` 生效时，`dst_n 的 mode 1,0 长度` 必须等于 `Int<1>{}`。 [cutlass@df18f5e4 第 199 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/algorithm/copy.hpp#L199)

<a id="gate-1a17ab9d3642564f"></a> 当 `条件分支 (SrcLayout::rank == 1)，前项的 else 分支，条件分支 (is_static<decltype(shape(src_v))>::value && is_static<decltype(shape(dst_v))>::value)` 生效时，`src_n 的 mode 1,0 长度` 必须等于 `Int<1>{}`。 [cutlass@f3fde583 第 215 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/copy.hpp#L215)

<a id="gate-5f3fc415de3ffdc7"></a> 当 `条件分支 (SrcLayout::rank == 1)，前项的 else 分支，条件分支 (is_static<decltype(shape(src_v))>::value && is_static<decltype(shape(dst_v))>::value)` 生效时，`src_n 的 mode 1,0 长度` 必须等于 `Int<1>{}`。 [cutlass@df18f5e4 第 200 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/algorithm/copy.hpp#L200)

<a id="gate-011dbd38d4bb74cd"></a> `SrcLayout::rank` 必须等于 `DstLayout::rank`。 [cutlass@f3fde583 第 193 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/copy.hpp#L193)

<a id="gate-6312b41851acbca6"></a> `SrcLayout::rank` 必须等于 `DstLayout::rank`。 [cutlass@df18f5e4 第 178 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/algorithm/copy.hpp#L178)

<a id="gate-8ac54b61ef554d17"></a> 当 `条件分支 (is_constant<true, decltype(size(src) == size(dst))>::value)` 生效时，`cosize<0>(dst_n.layout())` 必须等于 `Int<1>{}`。 [cutlass@f3fde583 第 298 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/copy.hpp#L298)

<a id="gate-dcbfe35faaab8721"></a> 当 `条件分支 (is_constant<true, decltype(size(src) == size(dst))>::value)` 生效时，`cosize<0>(dst_n.layout())` 必须等于 `Int<1>{}`。 [cutlass@df18f5e4 第 279 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/algorithm/copy.hpp#L279)

<a id="gate-55053837249628a9"></a> 当 `条件分支 (is_constant<true, decltype(size(src) == size(dst))>::value)` 生效时，`cosize<0>(src_n.layout())` 必须等于 `Int<1>{}`。 [cutlass@f3fde583 第 299 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/copy.hpp#L299)

<a id="gate-c7106b52fdc89855"></a> 当 `条件分支 (is_constant<true, decltype(size(src) == size(dst))>::value)` 生效时，`cosize<0>(src_n.layout())` 必须等于 `Int<1>{}`。 [cutlass@df18f5e4 第 280 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/algorithm/copy.hpp#L280)

<a id="gate-966ef9619c58f2db"></a> 当 `编译分支 defined(CUTE_COPY_ATOM_TMA_SM90_ENABLED)` 生效时，`SrcType`、`DstType` 必须满足“类型相同”。 [cutlass@f3fde583 第 381 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/copy.hpp#L381)

<a id="gate-60618a754426c76b"></a> 当 `编译分支 defined(CUTE_COPY_ATOM_TMA_SM90_ENABLED)` 生效时，`SrcType`、`DstType` 必须满足“类型相同”。 [cutlass@df18f5e4 第 350 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/algorithm/copy.hpp#L350)

<a id="gate-6b852d3ed3f3de2f"></a> 进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 493 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/copy.hpp#L493)

<a id="gate-a04f63136ddf2cde"></a> 进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@df18f5e4 第 462 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/algorithm/copy.hpp#L462)

<a id="gate-0d8ef685c9766878"></a> `decltype(Int<common_elem>{} * sizeof_bits_v<typename DstEngine::value_type>)` 必须满足整型条件。 [cutlass@f3fde583 第 252 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/copy.hpp#L252)

<a id="gate-2bf39ec204313fed"></a> `decltype(Int<common_elem>{} * sizeof_bits_v<typename SrcEngine::value_type>)` 必须满足整型条件。 [cutlass@df18f5e4 第 238 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/algorithm/copy.hpp#L238)

<a id="gate-074ec8b608a8aa17"></a> 当 `条件分支 (SrcLayout::rank == 1)，前项的 else 分支，条件分支 (is_static<decltype(shape(src_v))>::value && is_static<decltype(shape(dst_v))>::value)` 生效时，`shape<0>(dst_c)` 必须等于 `shape<0>(dst)`。 [cutlass@f3fde583 第 221 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/copy.hpp#L221)

<a id="gate-45f3c90377ff7fbb"></a> 当 `条件分支 (SrcLayout::rank == 1)，前项的 else 分支，条件分支 (is_static<decltype(shape(src_v))>::value && is_static<decltype(shape(dst_v))>::value)` 生效时，`shape<0>(dst_c)` 必须等于 `shape<0>(dst)`。 [cutlass@df18f5e4 第 206 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/algorithm/copy.hpp#L206)

<a id="gate-5d6c7d29ce32180c"></a> 当 `条件分支 (SrcLayout::rank == 1)，前项的 else 分支，条件分支 (is_static<decltype(shape(src_v))>::value && is_static<decltype(shape(dst_v))>::value)` 生效时，`shape<0>(src_c)` 必须等于 `shape<0>(src)`。 [cutlass@f3fde583 第 222 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/copy.hpp#L222)

<a id="gate-d7d923db320766fc"></a> 当 `条件分支 (SrcLayout::rank == 1)，前项的 else 分支，条件分支 (is_static<decltype(shape(src_v))>::value && is_static<decltype(shape(dst_v))>::value)` 生效时，`shape<0>(src_c)` 必须等于 `shape<0>(src)`。 [cutlass@df18f5e4 第 207 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/algorithm/copy.hpp#L207)

<a id="gate-a2663b3dc779e493"></a> 当 `条件分支 (SrcLayout::rank == 1)，前项的 else 分支，条件分支 (is_static<decltype(shape(src_v))>::value && is_static<decltype(shape(dst_v))>::value)` 生效时，`src_c 的 mode 1 长度` 必须等于 `dst_c 的 mode 1 长度`。 [cutlass@f3fde583 第 220 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/copy.hpp#L220)

<a id="gate-46048bf1dfa7bb34"></a> 当 `条件分支 (SrcLayout::rank == 1)，前项的 else 分支，条件分支 (is_static<decltype(shape(src_v))>::value && is_static<decltype(shape(dst_v))>::value)` 生效时，`src_c 的 mode 1 长度` 必须等于 `dst_c 的 mode 1 长度`。 [cutlass@df18f5e4 第 205 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/algorithm/copy.hpp#L205)

<a id="gate-191f79205ba92e78"></a> 当 `条件分支 (SrcLayout::rank == 1)，前项的 else 分支，条件分支 (is_static<decltype(shape(src_v))>::value && is_static<decltype(shape(dst_v))>::value)` 生效时，`src_n 的 mode 1 长度` 必须等于 `dst_n 的 mode 1 长度`。 [cutlass@f3fde583 第 211 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/copy.hpp#L211)

<a id="gate-7d8dc5e6ab190093"></a> 当 `条件分支 (SrcLayout::rank == 1)，前项的 else 分支，条件分支 (is_static<decltype(shape(src_v))>::value && is_static<decltype(shape(dst_v))>::value)` 生效时，`src_n 的 mode 1 长度` 必须等于 `dst_n 的 mode 1 长度`。 [cutlass@df18f5e4 第 196 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/algorithm/copy.hpp#L196)

<a id="gate-17c0b9f46d7fe465"></a> 当 `条件分支 (SrcLayout::rank == 1)，前项的 else 分支，条件分支 (is_static<decltype(shape(src_v))>::value && is_static<decltype(shape(dst_v))>::value)` 生效时，`src_v 的 mode 1 长度` 必须等于 `dst_v 的 mode 1 长度`。 [cutlass@f3fde583 第 203 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/copy.hpp#L203)

<a id="gate-d12b72d6617f93d4"></a> 当 `条件分支 (SrcLayout::rank == 1)，前项的 else 分支，条件分支 (is_static<decltype(shape(src_v))>::value && is_static<decltype(shape(dst_v))>::value)` 生效时，`src_v 的 mode 1 长度` 必须等于 `dst_v 的 mode 1 长度`。 [cutlass@df18f5e4 第 188 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/algorithm/copy.hpp#L188)

<a id="gate-1f0038da4c6a4e23"></a> 当 `编译分支 defined(CUTE_COPY_ATOM_TMA_SM90_ENABLED)` 生效时，`sizeof_bits<SrcType>::value` 必须等于 `sizeof_bits<DstType>::value`。 [cute-gemm@37f3a01e 第 349 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/algorithm/copy.hpp#L349)

<a id="gate-7e160de5118eb1f3"></a> 当 `编译分支 defined(CUTE_COPY_ATOM_TMA_SM90_ENABLED)` 生效时，`vec_bits` 最小为 `128`。 [cute-gemm@37f3a01e 第 362 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/algorithm/copy.hpp#L362)

<a id="gate-e0cb51a3e29e3486"></a> 当 `编译分支 defined(CUTE_COPY_ATOM_TMA_SM90_ENABLED)` 生效时，`vec_bits` 最小为 `128`。 [cutlass@f3fde583 第 394 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/copy.hpp#L394)

<a id="gate-b3c83f8caddcc5d1"></a> 当 `编译分支 defined(CUTE_COPY_ATOM_TMA_SM90_ENABLED)` 生效时，`vec_bits` 最小为 `128`。 [cutlass@df18f5e4 第 363 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/algorithm/copy.hpp#L363)

## copy · `::copy_if`

<a id="gate-e7849a3582bd8e7e"></a> `SrcLayout::rank` 必须等于 `DstLayout::rank`。 [cute-gemm@37f3a01e 第 167 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/algorithm/copy.hpp#L167)

<a id="gate-941823f0ad75d5ff"></a> 当 `条件分支 (PrdLayout::rank == SrcLayout::rank - 1)，前项的 else 分支` 生效时，`SrcLayout::rank` 必须等于 `DstLayout::rank`。 [cutlass@f3fde583 第 84 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/copy.hpp#L84)

<a id="gate-1614a0f08ffa7776"></a> `SrcLayout::rank` 必须等于 `DstLayout::rank`。 [cutlass@df18f5e4 第 80 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/algorithm/copy.hpp#L80)

<a id="gate-beac38b8885a97ef"></a> 当 `条件分支 (PrdLayout::rank == SrcLayout::rank - 1)，前项的 else 分支` 生效时，`SrcLayout::rank` 必须等于 `PrdLayout::rank`。 [cutlass@f3fde583 第 85 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/copy.hpp#L85)

<a id="gate-939c54ac31e4c2f9"></a> 进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 481 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/copy.hpp#L481)

<a id="gate-ed960d76f761bac0"></a> 进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@df18f5e4 第 450 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/algorithm/copy.hpp#L450)

## copy · `::copy_vec`

<a id="gate-7f40621b419e61f0"></a> 同时满足：（`sizeof_bits_v<VecType>` 最小为 `8`）；（`sizeof_bits_v<VecType>` 可被 `8` 整除）。 [cute-gemm@37f3a01e 第 200 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/algorithm/copy.hpp#L200)

## copy · `AutoVectorizingCopyWithAssumedAlignment`

<a id="gate-b9913c012e1bdbec"></a> 以下任选一项：（`MaxVecBits` 必须等于 `8`）；（`MaxVecBits` 必须等于 `16`）；（`MaxVecBits` 必须等于 `32`）；（`MaxVecBits` 必须等于 `64`）；（`MaxVecBits` 必须等于 `128`）。 [cute-gemm@37f3a01e 第 78 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/arch/copy.hpp#L78)

<a id="gate-7efd2778c05cc4c1"></a> 以下任选一项：（`MaxVecBits` 必须等于 `8`）；（`MaxVecBits` 必须等于 `16`）；（`MaxVecBits` 必须等于 `32`）；（`MaxVecBits` 必须等于 `64`）；（`MaxVecBits` 必须等于 `128`）。 [cutlass@f3fde583 第 72 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy.hpp#L72)

## copy · `UniversalCopy`

<a id="gate-e63cd5d79a5106ba"></a> `sizeof_bits_v<D>` 最小为 `8`。 [cutlass@f3fde583 第 53 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy.hpp#L53)

<a id="gate-991d0f93b0371a88"></a> `sizeof_bits_v<S>` 最小为 `8`。 [cutlass@f3fde583 第 52 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy.hpp#L52)

## copy_atom · `::call`

<a id="gate-830f3404adad0a59"></a> `DLayout::rank` 必须等于 `1`。 [cute-gemm@37f3a01e 第 101 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/copy_atom.hpp#L101)

<a id="gate-2e7be614fd8ec51b"></a> `DLayout::rank` 必须等于 `1`。 [cutlass@f3fde583 第 98 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_atom.hpp#L98)

<a id="gate-599dadce34ef5bd3"></a> `DLayout::rank` 必须等于 `1`。 [cutlass@f3fde583 第 139 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_atom.hpp#L139)

<a id="gate-942db184e95108b4"></a> `DLayout::rank` 必须等于 `1`。 [cutlass@df18f5e4 第 98 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_atom.hpp#L98)

<a id="gate-a5e9623dcc2da5b5"></a> `PLayout::rank` 必须等于 `1`。 [cutlass@f3fde583 第 137 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_atom.hpp#L137)

<a id="gate-c02fbea159d363f2"></a> `SLayout::rank` 必须等于 `1`。 [cute-gemm@37f3a01e 第 100 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/copy_atom.hpp#L100)

<a id="gate-86e96ac971fa329c"></a> `SLayout::rank` 必须等于 `1`。 [cutlass@f3fde583 第 97 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_atom.hpp#L97)

<a id="gate-ecda53f22feb1b02"></a> `SLayout::rank` 必须等于 `1`。 [cutlass@f3fde583 第 138 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_atom.hpp#L138)

<a id="gate-2c67731a88eecbeb"></a> `SLayout::rank` 必须等于 `1`。 [cutlass@df18f5e4 第 97 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_atom.hpp#L97)

<a id="gate-a308f911231ff74a"></a> 当 `条件分支 (is_constant<NumValSrc, decltype(size(src))>::value &#124;&#124; is_constant<NumValDst, decltype(size(dst))>::value)，前项的 else 分支，条件分支 (is_tuple<decltype(shape(src))>::value && is_tuple<decltype(shape(dst))>::value)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cute-gemm@37f3a01e 第 115 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/copy_atom.hpp#L115)

<a id="gate-a9a08fab0a79c1a8"></a> 当 `条件分支 (is_constant<NumValSrc, decltype(size(src))>::value &#124;&#124; is_constant<NumValDst, decltype(size(dst))>::value)，前项的 else 分支，条件分支 (is_tuple<decltype(shape(src))>::value && is_tuple<decltype(shape(dst))>::value)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 111 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_atom.hpp#L111)

<a id="gate-983c6da47f283a09"></a> 当 `条件分支 (is_constant<NumValSrc, decltype(size(src))>::value &#124;&#124; is_constant<NumValDst, decltype(size(dst))>::value)，前项的 else 分支，条件分支 (is_tuple<decltype(shape(prd))>::value && is_tuple<decltype(shape(src))>::value && is_tuple<decltype(shape(dst))>::value)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 159 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_atom.hpp#L159)

<a id="gate-215866ab5c6f31f7"></a> 当 `条件分支 (is_constant<NumValSrc, decltype(size(src))>::value &#124;&#124; is_constant<NumValDst, decltype(size(dst))>::value)，前项的 else 分支，条件分支 (is_tuple<decltype(shape(src))>::value && is_tuple<decltype(shape(dst))>::value)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@df18f5e4 第 111 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_atom.hpp#L111)

## copy_atom · `::make_cotiled_copy`

<a id="gate-c50a3e305ad4b8bd"></a> `coalesce(composition(data_layout, layout<1>(layout_tv_data)))` 必须等于 `coalesce(layout<1>(atom_tv_layout))`。 [cute-gemm@37f3a01e 第 525 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/copy_atom.hpp#L525)

<a id="gate-a57b9ce187cc3684"></a> `coalesce(composition(data_layout, layout<1>(layout_tv_data)))` 必须等于 `coalesce(layout<1>(atom_tv_layout))`。 [cutlass@df18f5e4 第 522 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_atom.hpp#L522)

<a id="gate-13f77cd21cf1dd9e"></a> `coalesce(composition(make_layout(data_layout, Layout<_1,_0>{}), layout<1>(layout_tv_data)))` 必须等于 `coalesce(layout<1>(atom_tv_layout))`。 [cutlass@f3fde583 第 543 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_atom.hpp#L543)

<a id="gate-4bd0f2fecd2acc21"></a> `AtomTVLayout` 必须满足编译期静态形状或布局条件。 [cute-gemm@37f3a01e 第 515 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/copy_atom.hpp#L515)

<a id="gate-8afb17deffe478ac"></a> `AtomTVLayout` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 532 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_atom.hpp#L532)

<a id="gate-ed3e2303939e3b6c"></a> `AtomTVLayout` 必须满足编译期静态形状或布局条件。 [cutlass@df18f5e4 第 512 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_atom.hpp#L512)

<a id="gate-75e80f8ea37f2b80"></a> `DataLayout` 必须满足编译期静态形状或布局条件。 [cute-gemm@37f3a01e 第 516 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/copy_atom.hpp#L516)

<a id="gate-cb25af7a38e385d5"></a> `DataLayout` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 533 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_atom.hpp#L533)

<a id="gate-48bdc120e1800295"></a> `DataLayout` 必须满足编译期静态形状或布局条件。 [cutlass@df18f5e4 第 513 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_atom.hpp#L513)

## copy_atom · `::make_tiled_copy_C_atom`

<a id="gate-314f2fecd5a7b9ee"></a> `copy_V` 最大为 `layoutC_TV 的 mode 1 长度`。 [cute-gemm@37f3a01e 第 442 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/copy_atom.hpp#L442)

<a id="gate-6f589fce024a7584"></a> `copy_V` 最大为 `layoutC_TV 的 mode 1 长度`。 [cutlass@f3fde583 第 459 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_atom.hpp#L459)

<a id="gate-a315f692056f7a57"></a> `copy_V` 最大为 `layoutC_TV 的 mode 1 长度`。 [cutlass@df18f5e4 第 439 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_atom.hpp#L439)

## copy_atom · `::print_latex_copy`

<a id="gate-523afe01e4137a2c"></a> `D 的秩` 必须等于 `Int<2>{}`。 [cute-gemm@37f3a01e 第 675 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/copy_atom.hpp#L675)

<a id="gate-59f5dd797e0ce8f1"></a> `D 的秩` 必须等于 `Int<2>{}`。 [cutlass@df18f5e4 第 658 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_atom.hpp#L658)

<a id="gate-f2897a50cc14c95f"></a> `S 的秩` 必须等于 `Int<2>{}`。 [cute-gemm@37f3a01e 第 674 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/copy_atom.hpp#L674)

<a id="gate-5c1c8490a6db69ce"></a> `S 的秩` 必须等于 `Int<2>{}`。 [cutlass@df18f5e4 第 657 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_atom.hpp#L657)

## copy_atom · `::tidfrg_D`

<a id="gate-8267c8a834e7739d"></a> `dtensor 的秩` 最小为 `rank(Tiler_MN{})`。 [cute-gemm@37f3a01e 第 197 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/copy_atom.hpp#L197)

<a id="gate-dfd13880a143a374"></a> `dtensor 的秩` 最小为 `rank(Tiler_MN{})`。 [cutlass@f3fde583 第 244 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_atom.hpp#L244)

<a id="gate-7dc614283be2d235"></a> `dtensor 的秩` 最小为 `rank(Tiler_MN{})`。 [cutlass@df18f5e4 第 194 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_atom.hpp#L194)

## copy_atom · `::tidfrg_S`

<a id="gate-9f3ae348ae2ee2eb"></a> `stensor 的秩` 最小为 `rank(Tiler_MN{})`。 [cute-gemm@37f3a01e 第 176 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/copy_atom.hpp#L176)

<a id="gate-6cd3e1f80ebd97c6"></a> `stensor 的秩` 最小为 `rank(Tiler_MN{})`。 [cutlass@f3fde583 第 223 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_atom.hpp#L223)

<a id="gate-c90b7176d6b6e126"></a> `stensor 的秩` 最小为 `rank(Tiler_MN{})`。 [cutlass@df18f5e4 第 173 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_atom.hpp#L173)

[返回PORTABLE gemm 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
