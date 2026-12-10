# PORTABLE cub · 编译时的形状与类型条件（1）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## agent_batch_memcpy · `AgentBatchMemcpy::BatchMemcpyTLEVBuffers`

<a id="gate-2e9743de63612a0e"></a> `TLEV_BUFFERS_PER_THREAD` 最小为 `BUFFERS_PER_THREAD`。 [cccl@87686768 第 871 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_batch_memcpy.cuh#L871)

## agent_radix_sort_onesweep · `AgentRadixSortOnesweep`

<a id="gate-5765c31de38f5bac"></a> 以下任选一项：（`RANK_ALGORITHM` 必须等于 `RADIX_RANK_MATCH`）；（`RANK_ALGORITHM` 必须等于 `RADIX_RANK_MATCH_EARLY_COUNTS_ANY`）；（`RANK_ALGORITHM` 必须等于 `RADIX_RANK_MATCH_EARLY_COUNTS_ATOMIC_OR`）。 [cccl@87686768 第 167 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_radix_sort_onesweep.cuh#L167)

## arch_dispatch · `lowest_arch_resolver<ArchMult, ::cuda::std::integer_sequence<int, CudaArches...>, PolicySelector, Is...>`

<a id="gate-d33cebceada45262"></a> 当 `编译分支 _CCCL_STD_VER < 2020` 生效时，`sizeof...(CudaArches)` 必须等于 `sizeof...(Is)`。 [cccl@87686768 第 59 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/detail/arch_dispatch.cuh#L59)

## babelstream · `babelstream`

<a id="gate-c1c6022764a67f08"></a> `startA` 必须等于 `(startA + startB + startScalar * startC)`。 [cccl@87686768 第 47 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/transform/babelstream.cu#L47)

## block_load · `LoadInternal`

<a id="gate-97f07c55dc81e922"></a> `BlockThreads` 可被 `WARP_THREADS` 整除。 [cccl@87686768 第 1016 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/block_load.cuh#L1016)

<a id="gate-a81464b02d849444"></a> `BlockThreads` 可被 `WARP_THREADS` 整除。 [cccl@87686768 第 1058 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/block_load.cuh#L1058)

## block_load_to_shared · `BlockLoadToShared::SharedBufferSizeBytes`

<a id="gate-3dc29a0dae643d84"></a> `GmemAlign` 最小为 `int{alignof(T)}`。 [cccl@87686768 第 426 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/block_load_to_shared.cuh#L426)

## block_load_to_shared · `BlockLoadToShared::_CCCL_FORCEINLINE ::cuda::std::span<T> CopyAsync`

<a id="gate-8ff1937dc8c4ee55"></a> `GmemAlign` 最小为 `int{alignof(T)}`。 [cccl@87686768 第 293 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/block_load_to_shared.cuh#L293)

<a id="gate-45551cf9037eb073"></a> 当 `条件分支 (bulk_aligned)，前项的 else 分支` 生效时，`block_threads` 最小为 `2 * (minimum_align - 1)`。 [cccl@87686768 第 335 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/block_load_to_shared.cuh#L335)

## block_load_to_shared · `BlockLoadToShared::__elect_thread`

<a id="gate-4f235f23813e8d2a"></a> `block_threads` 可被 `cub::detail::warp_threads` 整除。 [cccl@87686768 第 111 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/block_load_to_shared.cuh#L111)

## block_radix_rank · `BlockRadixRank::RankKeys`

<a id="gate-5310fbd193881310"></a> `BLOCK_THREADS * KEYS_PER_THREAD` 最大为 `max_tile_size`。 [cccl@87686768 第 440 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/block_radix_rank.cuh#L440)

<a id="gate-1b1a10f59d15a365"></a> `BLOCK_THREADS * KEYS_PER_THREAD` 最大为 `max_tile_size`。 [cccl@87686768 第 521 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/block_radix_rank.cuh#L521)

## block_store · `StoreInternal`

<a id="gate-2af47b7543dae563"></a> `int(BLOCK_THREADS) % int(WARP_THREADS)` 必须等于 `0`。 [cccl@87686768 第 932 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/block_store.cuh#L932)

<a id="gate-694e4e26b09cfb5f"></a> `int(BLOCK_THREADS) % int(WARP_THREADS)` 必须等于 `0`。 [cccl@87686768 第 1012 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/block_store.cuh#L1012)

## catch2_large_array_sort_helper · `large_array_sort_helper::initialize_for_stable_pair_sort`

<a id="gate-6fc95562b96e679c"></a> `ValueType`、`cub::NullType` 必须不满足“类型相同”。 [cccl@87686768 第 227 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_large_array_sort_helper.cuh#L227)

## catch2_large_array_sort_helper · `large_array_sort_helper::verify_stable_pair_sort`

<a id="gate-9be9fc28a3d77e81"></a> `ValueType`、`cub::NullType` 必须不满足“类型相同”。 [cccl@87686768 第 345 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_large_array_sort_helper.cuh#L345)

## catch2_segmented_sort_helper · `catch2_segmented_sort_helper`

<a id="gate-781362c908a615ef"></a> `seed_val 的字节数` 必须等于 `8`。 [cccl@87686768 第 37 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_segmented_sort_helper.cuh#L37)

<a id="gate-3c87ccb4ac754557"></a> `xor_mask 的字节数` 必须等于 `8`。 [cccl@87686768 第 38 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_segmented_sort_helper.cuh#L38)

## catch2_test_block_load_to_shared · `::kernel_dyn_smem_dst`

<a id="gate-f1311433c93fe56d"></a> `alignof(input_t)` 最大为 `block_load2sh_t::template SharedBufferAlignBytes<char>()`。 [cccl@87686768 第 135 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_load_to_shared.cu#L135)

## catch2_test_device_bulk · `incrementer_t::operator()`

<a id="gate-91995286b321da06"></a> `T`、`OffsetT` 必须满足“类型相同”。 [cccl@87686768 第 30 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_bulk.cu#L30)

## catch2_test_device_for_each_in_extents · `LinearStore::operator()`

<a id="gate-9a106a347d2fca11"></a> `sizeof...(TArgs)` 必须等于 `Size`。 [cccl@87686768 第 68 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_for_each_in_extents.cu#L68)

## catch2_test_device_for_each_in_layout · `LinearStore::operator()`

<a id="gate-c9ed7959795cc3af"></a> `sizeof...(TArgs)` 必须等于 `Size`。 [cccl@87686768 第 86 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_for_each_in_layout.cu#L86)

## catch2_test_device_merge_no_unroll · `max_policy`

<a id="gate-2c97723d505d5b7c"></a> `agent_sm` 必须大于 `cub::detail::max_smem_per_block`。 [cccl@87686768 第 81 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_no_unroll.cu#L81)

<a id="gate-08812fcde7f75957"></a> `cuda::std::is_same_v<key_t, large_type_fallb>` 必须等于 `(fallback_sm <= cub::detail::max_smem_per_block)`。 [cccl@87686768 第 83 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_no_unroll.cu#L83)

## catch2_test_device_merge_sort · `index_to_expected_key_op`

<a id="gate-07aafa5b0faf4d35"></a> `UnsignedIntegralKeyT 的字节数` 必须小于 `std::size_t 的字节数`。 [cccl@87686768 第 145 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort.cu#L145)

## catch2_test_device_merge_sort · `index_to_key_value_op`

<a id="gate-972a54596274cf22"></a> `UnsignedIntegralKeyT 的字节数` 必须小于 `std::size_t 的字节数`。 [cccl@87686768 第 117 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort.cu#L117)

## catch2_test_device_scan_invalid · `::dangerous_bit_cast`

<a id="gate-68430080a9904c66"></a> `From 的字节数` 必须等于 `To 的字节数`。 [cccl@87686768 第 65 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_scan_invalid.cu#L65)

## catch2_test_device_scan_invalid · `segment`

<a id="gate-fc07dd97b35d5a7b"></a> `primitive_t 的字节数` 必须等于 `2 * segment_offset_t 的字节数`。 [cccl@87686768 第 40 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_scan_invalid.cu#L40)

## catch2_test_device_scan_noncommutative · `bicyclic_monoid_op`

<a id="gate-efe926f9ae4d631e"></a> `UnsignedIntegralT` 必须满足整型条件。 [cccl@87686768 第 34 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_scan_noncommutative.cu#L34)

## catch2_test_device_segmented_scan_noncommutative · `bicyclic_monoid_op`

<a id="gate-1eb4f05a9b19f861"></a> `UnsignedIntegralT` 必须满足整型条件。 [cccl@87686768 第 39 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_scan_noncommutative.cu#L39)

## catch2_test_device_segmented_scan_noncommutative · `populate_input`

<a id="gate-345b6c69529107df"></a> `UnsignedIntegralT` 必须满足整型条件。 [cccl@87686768 第 57 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_scan_noncommutative.cu#L57)

## catch2_test_device_topk_common · `set_bit_flag_for_write_op::operator()`

<a id="gate-1320996eb7a9364c"></a> `T` 必须满足整型条件。 [cccl@87686768 第 72 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_topk_common.cuh#L72)

## catch2_test_device_transform · `alignas`

<a id="gate-4f9eac851cbc1f60"></a> `alignof(huge_t)` 必须等于 `8`。 [cccl@87686768 第 175 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_transform.cu#L175)

## catch2_test_device_transform · `give_me_five`

<a id="gate-820527066521d89b"></a> `it_t::value_type` 必须满足void 类型条件。 [cccl@87686768 第 432 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_transform.cu#L432)

## catch2_test_env_launch_helper · `WRAPPED_API_NAME`

<a id="gate-4b3d08a122abba71"></a> `CUB_DETAIL_DEFAULT_KERNEL_LAUNCHER_FACTORY`、`stream_registry_factory_t` 必须满足“类型相同”。 [cccl@87686768 第 599 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_env_launch_helper.h#L599)

## catch2_test_fast_div_mod · `catch2_test_fast_div_mod`

<a id="gate-e42589623b1095b7"></a> `decltype(dividend / divisor)`、`decltype(div_mod(dividend).quotient)` 必须满足“类型相同”。 [cccl@87686768 第 35 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/internal/catch2_test_fast_div_mod.cu#L35)

## catch2_test_integer_utils · `::test_floating_point`

<a id="gate-d41f1eea5a4cd78f"></a> `T`、`decltype(result_valueA)` 必须满足“类型相同”。 [cccl@87686768 第 83 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/internal/catch2_test_integer_utils.cu#L83)

<a id="gate-f1d16466979d4d37"></a> `T`、`decltype(result_valueB)` 必须满足“类型相同”。 [cccl@87686768 第 84 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/internal/catch2_test_integer_utils.cu#L84)

<a id="gate-ab13cd4f3d486a64"></a> `int_valueA 的字节数` 必须等于 `T 的字节数`。 [cccl@87686768 第 78 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/internal/catch2_test_integer_utils.cu#L78)

<a id="gate-c354baff5d0f6521"></a> `int_valueB 的字节数` 必须等于 `T 的字节数`。 [cccl@87686768 第 79 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/internal/catch2_test_integer_utils.cu#L79)

## catch2_test_integer_utils · `::test_int_kernel`

<a id="gate-588f56bb4abbda13"></a> 当 `条件分支 (i < num_items)` 生效时，`cuda::std::is_signed_v<T>` 必须等于 `cuda::std::is_signed_v<decltype(high)>`。 [cccl@87686768 第 50 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/internal/catch2_test_integer_utils.cu#L50)

<a id="gate-3af1872d930aa965"></a> 当 `条件分支 (i < num_items)` 生效时，`cuda::std::is_signed_v<T>` 必须等于 `cuda::std::is_signed_v<decltype(low)>`。 [cccl@87686768 第 51 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/internal/catch2_test_integer_utils.cu#L51)

<a id="gate-19722801587b9114"></a> 当 `条件分支 (i < num_items)` 生效时，`cuda::std::is_signed_v<T>` 必须等于 `cuda::std::is_signed_v<decltype(result)>`。 [cccl@87686768 第 54 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/internal/catch2_test_integer_utils.cu#L54)

<a id="gate-7a25969656a97fd9"></a> 当 `条件分支 (i < num_items)` 生效时，`high 的字节数` 必须等于 `T 的字节数 / 2`。 [cccl@87686768 第 48 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/internal/catch2_test_integer_utils.cu#L48)

<a id="gate-7c84c9590bbbed49"></a> 当 `条件分支 (i < num_items)` 生效时，`low 的字节数` 必须等于 `T 的字节数 / 2`。 [cccl@87686768 第 49 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/internal/catch2_test_integer_utils.cu#L49)

<a id="gate-bbf01c8c5489a605"></a> 当 `条件分支 (i < num_items)` 生效时，`result 的字节数` 必须等于 `T 的字节数`。 [cccl@87686768 第 53 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/internal/catch2_test_integer_utils.cu#L53)

## catch2_test_iterator · `catch2_test_iterator`

<a id="gate-b56e291f9bd25347"></a> `cub::detail::it_value_t<cub::CacheModifiedOutputIterator<cub::STORE_DEFAULT, int>>` 必须满足void 类型条件。 [cccl@87686768 第 86 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_iterator.cu#L86)

## catch2_test_thread_scan_exclusive_partial · `catch2_test_thread_scan_exclusive_partial`

<a id="gate-0bc3508173d76758"></a> `max_size` 必须大于 `4`。 [cccl@87686768 第 140 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_thread_scan_exclusive_partial.cu#L140)

## catch2_test_thread_scan_inclusive_partial · `catch2_test_thread_scan_inclusive_partial`

<a id="gate-04dcb7b9a18ed1ce"></a> `max_size` 必须大于 `4`。 [cccl@87686768 第 140 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_thread_scan_inclusive_partial.cu#L140)

## choose_offset · `choose_offset::namespace`

<a id="gate-d4f3f8acf5371937"></a> 同时满足：（`NumItemsT` 必须满足整型条件）；（`::cuda::std::remove_cv_t<NumItemsT>`、`bool` 必须不满足“类型相同”）。 [cccl@87686768 第 38 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/detail/choose_offset.cuh#L38)

## choose_offset · `choose_signed_offset::namespace`

<a id="gate-bf4f25af633b0830"></a> 同时满足：（`NumItemsT` 必须满足整型条件）；（`::cuda::std::remove_cv_t<NumItemsT>`、`bool` 必须不满足“类型相同”）。 [cccl@87686768 第 85 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/detail/choose_offset.cuh#L85)

## choose_offset · `promote_small_offset::namespace`

<a id="gate-c2b2ee445f693835"></a> 同时满足：（`NumItemsT` 必须满足整型条件）；（`::cuda::std::remove_cv_t<NumItemsT>`、`bool` 必须不满足“类型相同”）。 [cccl@87686768 第 61 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/detail/choose_offset.cuh#L61)

## device_for · `DeviceFor::cudaError_t Bulk`

<a id="gate-dc396befc9cfac3c"></a> `ShapeT` 必须满足整型条件。 [cccl@87686768 第 194 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/device_for.cuh#L194)

<a id="gate-d788ee1f1fbfe85d"></a> `ShapeT` 必须满足整型条件。 [cccl@87686768 第 560 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/device_for.cuh#L560)

## device_radix_sort · `DeviceRadixSort`

<a id="gate-42a918063149a12d"></a> `decomposer_check_t::value` 必须为真。 [cccl@87686768 第 458 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/device_radix_sort.cuh#L458)

<a id="gate-e79ba768144d8009"></a> `decomposer_check_t::value` 必须为真。 [cccl@87686768 第 601 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/device_radix_sort.cuh#L601)

<a id="gate-6e22e96e7f99a635"></a> `decomposer_check_t::value` 必须为真。 [cccl@87686768 第 886 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/device_radix_sort.cuh#L886)

<a id="gate-f8bfdcba532842ef"></a> `decomposer_check_t::value` 必须为真。 [cccl@87686768 第 1035 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/device_radix_sort.cuh#L1035)

<a id="gate-42867a7785bb8b0d"></a> `decomposer_check_t::value` 必须为真。 [cccl@87686768 第 1331 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/device_radix_sort.cuh#L1331)

<a id="gate-336610bacddb0ce5"></a> `decomposer_check_t::value` 必须为真。 [cccl@87686768 第 1476 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/device_radix_sort.cuh#L1476)

<a id="gate-bd523ffb7ca8d753"></a> `decomposer_check_t::value` 必须为真。 [cccl@87686768 第 1762 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/device_radix_sort.cuh#L1762)

<a id="gate-e315e6f6c9f889bb"></a> `decomposer_check_t::value` 必须为真。 [cccl@87686768 第 1912 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/device_radix_sort.cuh#L1912)

<a id="gate-697a059981dda30f"></a> `decomposer_check_t::value` 必须为真。 [cccl@87686768 第 2182 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/device_radix_sort.cuh#L2182)

<a id="gate-40523fdefbdd767d"></a> `decomposer_check_t::value` 必须为真。 [cccl@87686768 第 2315 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/device_radix_sort.cuh#L2315)

<a id="gate-140378d52acb8d07"></a> `decomposer_check_t::value` 必须为真。 [cccl@87686768 第 2573 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/device_radix_sort.cuh#L2573)

<a id="gate-e7df956b9c04d7ad"></a> `decomposer_check_t::value` 必须为真。 [cccl@87686768 第 2711 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/device_radix_sort.cuh#L2711)

<a id="gate-17b88c5351100bd3"></a> `decomposer_check_t::value` 必须为真。 [cccl@87686768 第 2978 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/device_radix_sort.cuh#L2978)

<a id="gate-3dc470bab123dd57"></a> `decomposer_check_t::value` 必须为真。 [cccl@87686768 第 3109 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/device_radix_sort.cuh#L3109)

<a id="gate-ce11877214f75b8d"></a> `decomposer_check_t::value` 必须为真。 [cccl@87686768 第 3367 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/device_radix_sort.cuh#L3367)

<a id="gate-3c501e1e94b8e45a"></a> `decomposer_check_t::value` 必须为真。 [cccl@87686768 第 3506 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/device_radix_sort.cuh#L3506)

## device_scan · `DeviceScan::scan_impl_env`

<a id="gate-ba24dcefa9ad7f87"></a> 以下任选一项：（`is_determinism_required` 必须为假）；（`is_safe_integral_op` 必须为真）。 [cccl@87686768 第 183 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/device_scan.cuh#L183)

## device_segmented_scan · `::cudaError_t ExclusiveSegmentedScan`

<a id="gate-eaacc4d693225b21"></a> `integral_offset_check::value` 必须为真。 [cccl@87686768 第 462 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/device_segmented_scan.cuh#L462)

<a id="gate-bbae966c973a4925"></a> `integral_offset_check::value` 必须为真。 [cccl@87686768 第 600 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/device_segmented_scan.cuh#L600)

## device_segmented_scan · `::cudaError_t ExclusiveSegmentedSum`

<a id="gate-9128f7ecd113665f"></a> `integral_offset_check::value` 必须为真。 [cccl@87686768 第 182 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/device_segmented_scan.cuh#L182)

<a id="gate-0e3ecfbcc857a5e4"></a> `integral_offset_check::value` 必须为真。 [cccl@87686768 第 319 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/device_segmented_scan.cuh#L319)

## device_segmented_scan · `::cudaError_t InclusiveSegmentedScan`

<a id="gate-c41730cddfc27951"></a> `integral_offset_check::value` 必须为真。 [cccl@87686768 第 970 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/device_segmented_scan.cuh#L970)

<a id="gate-e0df16a3dffc054b"></a> `integral_offset_check::value` 必须为真。 [cccl@87686768 第 1109 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/device_segmented_scan.cuh#L1109)

## device_segmented_scan · `::cudaError_t InclusiveSegmentedScanInit`

<a id="gate-1c14ca6b2593bf85"></a> `InitValueT`、`NullType` 必须不满足“类型相同”。 [cccl@87686768 第 1246 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/device_segmented_scan.cuh#L1246)

<a id="gate-e093ce3a3163c9f0"></a> `InitValueT`、`NullType` 必须不满足“类型相同”。 [cccl@87686768 第 1388 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/device_segmented_scan.cuh#L1388)

<a id="gate-056663cfd9a47c67"></a> `integral_offset_check::value` 必须为真。 [cccl@87686768 第 1245 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/device_segmented_scan.cuh#L1245)

<a id="gate-c0487628562a4192"></a> `integral_offset_check::value` 必须为真。 [cccl@87686768 第 1387 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/device_segmented_scan.cuh#L1387)

## device_segmented_scan · `::cudaError_t InclusiveSegmentedSum`

<a id="gate-177a2890354df725"></a> `integral_offset_check::value` 必须为真。 [cccl@87686768 第 720 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/device_segmented_scan.cuh#L720)

<a id="gate-95389da05e5d135b"></a> `integral_offset_check::value` 必须为真。 [cccl@87686768 第 855 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/device_segmented_scan.cuh#L855)

## device_topk · `::cudaError_t dispatch_topk_hub`

<a id="gate-d5a70684d84cc199"></a> 同时满足：（`is_determinism_not_guaranteed` 必须为真）；（`is_output_order_unsorted` 必须为真）。 [cccl@87686768 第 77 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/device_topk.cuh#L77)

## device_transform · `DeviceTransform`

<a id="gate-0dc6906131ce1d43"></a> 当 `编译分支 _CCCL_DOXYGEN_INVOKED` 生效时，`::cuda::stream_ref`、`cudaStream_t` 必须不满足“可转换到后者”。 [cccl@87686768 第 192 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/device_transform.cuh#L192)

## dispatch_batch_memcpy · `DispatchBatchMemcpy::Invoke`

<a id="gate-23ba44ff42953a00"></a> `max_num_buffers_per_invocation` 最大为 `::cuda::std::numeric_limits<per_invocation_buffer_offset_t>::max()`。 [cccl@87686768 第 383 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_batch_memcpy.cuh#L383)

## dispatch_histogram · `DispatchHistogram`

<a id="gate-5833d7e600edca8e"></a> `NUM_ACTIVE_CHANNELS` 最大为 `NUM_CHANNELS`。 [cccl@87686768 第 451 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_histogram.cuh#L451)

<a id="gate-6e473551b89a48e5"></a> `NUM_CHANNELS` 最大为 `4`。 [cccl@87686768 第 450 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_histogram.cuh#L450)

## dispatch_merge · `::device_merge_kernel`

<a id="gate-04552d3872094ac5"></a> `::cuda::std::invoke_result_t<CompareOp`、`key_t, key_t>, bool` 必须满足“可转换到后者”。 [cccl@87686768 第 140 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_merge.cuh#L140)

## dispatch_segmented_scan · `dispatch_segmented_scan::namespace detail::segmented_scan`

<a id="gate-84a16e0160227f23"></a> 同时满足：（`OffsetT` 必须满足整型条件）；（`OffsetT 的字节数` 最小为 `4`）；（`OffsetT 的字节数` 最大为 `8`）。 [cccl@87686768 第 110 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_segmented_scan.cuh#L110)

## dispatch_topk · `DispatchTopK::namespace detail::topk`

<a id="gate-c0eed9804cca6b80"></a> 以下任选一项：（`OffsetT`、`::cuda::std::uint32_t` 必须满足“类型相同”）；（`OffsetT`、`unsigned long long` 必须满足“类型相同”）。 [cccl@87686768 第 236 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_topk.cuh#L236)

<a id="gate-376deae1170591a5"></a> 以下任选一项：（`OutOffsetT`、`::cuda::std::uint32_t` 必须满足“类型相同”）；（`OutOffsetT`、`unsigned long long` 必须满足“类型相同”）。 [cccl@87686768 第 241 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_topk.cuh#L241)

## dispatch_transform · `invoke_for_arch`

<a id="gate-b907bcd031c68b37"></a> 以下任选一项：（`Offset`、`::cuda::std::int32_t` 必须满足“类型相同”）；（`Offset`、`::cuda::std::int64_t` 必须满足“类型相同”）。 [cccl@87686768 第 559 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_transform.cuh#L559)

## kernel_batched_topk · `::device_segmented_topk_kernel`

<a id="gate-1c1ecafeb7982a2f"></a> `agent_t`、`void` 必须不满足“类型相同”。 [cccl@87686768 第 154 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/kernels/kernel_batched_topk.cuh#L154)

<a id="gate-9310e6020bac6205"></a> `agent_t::tile_size` 最小为 `params::static_max_value_v<SegmentSizeParameterT>`。 [cccl@87686768 第 157 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/kernels/kernel_batched_topk.cuh#L157)

<a id="gate-294044140c5d96bb"></a> `typename agent_t::TempStorage 的字节数` 最大为 `max_smem_per_block`。 [cccl@87686768 第 159 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/kernels/kernel_batched_topk.cuh#L159)

## kernel_histogram · `Transforms::ScaleTransform::namespace detail::histogram`

<a id="gate-12a5d8c67b6afcaa"></a> `CommonT`、`int` 必须满足“可转换到后者”。 [cccl@87686768 第 78 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/kernels/kernel_histogram.cuh#L78)

## kernel_transform · `::load_store_type`

<a id="gate-5854cf29024a6004"></a> 当 `条件分支 (Bytes == 1)，前项的 else 分支，条件分支 (Bytes == 2)，前项的 else 分支，条件分支 (Bytes == 4)，前项的 else 分支，条件分支 (Bytes == 8)，前项的 else 分支，条件分支 (Bytes == 16)，前项的 else 分支，条件分支 (Bytes == 32)，编译分支 _CCCL_CTK_BELOW(13, 0)` 生效时，`alignof(aligned32_t)` 必须等于 `32`。 [cccl@87686768 第 196 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/kernels/kernel_transform.cuh#L196)

<a id="gate-89fcaabd22052388"></a> 当 `条件分支 (Bytes == 1)，前项的 else 分支，条件分支 (Bytes == 2)，前项的 else 分支，条件分支 (Bytes == 4)，前项的 else 分支，条件分支 (Bytes == 8)，前项的 else 分支，条件分支 (Bytes == 16)` 生效时，`alignof(int4)` 必须等于 `16`。 [cccl@87686768 第 190 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/kernels/kernel_transform.cuh#L190)

## kernel_transform · `::transform_kernel`

<a id="gate-211018e3262c35ca"></a> 当 `条件分支 (policy.algorithm == Algorithm::prefetch)，前项的 else 分支，条件分支 (policy.algorithm == Algorithm::vectorized)` 生效时，`Predicate`、`always_true_predicate` 必须满足“类型相同”。 [cccl@87686768 第 1043 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/kernels/kernel_transform.cuh#L1043)

## kernel_transform · `::transform_kernel_ldgsts`

<a id="gate-53b981230788a999"></a> `ldgsts_size_and_align` 最大为 `16`。 [cccl@87686768 第 579 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/kernels/kernel_transform.cuh#L579)

## kernel_transform · `::transform_kernel_ublkcp`

<a id="gate-998b82c573e5d264"></a> `tile_padding` 最小为 `uint64_t 的字节数`。 [cccl@87686768 第 774 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/kernels/kernel_transform.cuh#L774)

## kernel_transform · `::transform_kernel_vectorized`

<a id="gate-a51bd43966b5690b"></a> `items_per_thread` 可被 `vec_size` 整除。 [cccl@87686768 第 258 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/kernels/kernel_transform.cuh#L258)

## non-commutative-bicyclic-monoid · `bicyclic_monoid_op`

<a id="gate-e128c6dfb0c94dd4"></a> `UnsignedIntegralT` 必须满足整型条件。 [cccl@87686768 第 77 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/scan/applications/P1/non-commutative-bicyclic-monoid.cu#L77)

## rabin-karp-second-fingerprinting · `ChunkToMat::operator()`

<a id="gate-684c8012f47ff65c"></a> `n_bits` 最小为 `1`。 [cccl@87686768 第 149 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/scan/applications/P1/rabin-karp-second-fingerprinting.cu#L149)

## rfa · `::namespace detail::rfa`

<a id="gate-31e19ba0d788d477"></a> `cub_rfa_max_jump` 最大为 `5`。 [cccl@87686768 第 34 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/detail/rfa.cuh#L34)

## segmented_params · `static_bounds_mixin::namespace detail::params`

<a id="gate-967e0cc69c6afdc7"></a> `Min` 最大为 `Max`。 [cccl@87686768 第 32 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/detail/segmented_params.cuh#L32)

## string · `string::string`

<a id="gate-0dfb332667e46e97"></a> `N` 必须等于 `(0 + ... + string_part_len<cuda::std::remove_cvref_t<Ts>>) +1`。 [cccl@87686768 第 52 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/detail/ptx-json/string.cuh#L52)

## test_fail · `::main`

<a id="gate-b94c91a0347e4a26"></a> 进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cccl@87686768 第 3 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/test_fail.cu#L3)

## test_nvtx_disabled · `test_nvtx_disabled`

<a id="gate-10a8b86de756d67c"></a> 进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cccl@87686768 第 1 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/test_nvtx_disabled.cu#L1)

[返回PORTABLE cub 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
