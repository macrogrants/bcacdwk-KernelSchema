# PORTABLE · 输入与测试条件（64）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-a4e5cd50ec01b"></a> `test_block_load`。测试把 `'algorithm'` 轮换为 `['direct', 'striped', 'vectorize', 'transpose', 'warp_transpose', 'warp_transpose_timesliced']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_load.py#L21)

<a id="rule-820967d454649"></a> `test_block_load`。测试把 `'items_per_thread'` 轮换为 `[1, 3]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_load.py#L20)

<a id="rule-e872569db77aa"></a> `test_block_load`。测试把 `'threads_per_block'` 轮换为 `[32, 128, 256, (8, 16), (2, 4, 8)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_load.py#L19)

<a id="rule-24c3e64e2921f"></a> `test_block_merge_sort`。测试把 `'T'` 轮换为 `[types.int8, types.int16, types.uint32, types.uint64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_merge_sort.py#L19)

<a id="rule-ed1a29bc7f3cc"></a> `test_block_merge_sort`。测试把 `'items_per_thread'` 轮换为 `[1, 3]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_merge_sort.py#L21)

<a id="rule-a091e25606b78"></a> `test_block_merge_sort`。测试把 `'threads_per_block'` 轮换为 `[32, 128, 256, 1024, (8, 16), (2, 4, 8)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_merge_sort.py#L20)

<a id="rule-8014e45c1314b"></a> `test_block_merge_sort_descending`。测试把 `'T'` 轮换为 `[types.int8, types.int16, types.uint32, types.uint64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_merge_sort.py#L71)

<a id="rule-6e970613119ed"></a> `test_block_merge_sort_descending`。测试把 `'items_per_thread'` 轮换为 `[1, 3]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_merge_sort.py#L73)

<a id="rule-2fc1c8861dbd8"></a> `test_block_merge_sort_descending`。测试把 `'threads_per_block'` 轮换为 `[32, 128, 256, 1024, (8, 16), (2, 4, 8)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_merge_sort.py#L72)

<a id="rule-28160f20163dd"></a> `test_block_parallel`。测试把 `'dim'` 轮换为 `[1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/modules/test_block_parallel.py#L27)

<a id="rule-556e0c39af094"></a> `test_block_parallel`。测试把 `'dtype'` 轮换为 `[torch.float16] + ([torch.bfloat16] if is_sm8x else [])`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/modules/test_block_parallel.py#L21)

<a id="rule-30669f5017e4d"></a> `test_block_parallel`。测试把 `'sequence_parallel'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/modules/test_block_parallel.py#L25)

<a id="rule-2845d04d0be51"></a> `test_block_parallel`。测试把 `'world_size'` 轮换为 `[1, 2, 4, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/modules/test_block_parallel.py#L23)

<a id="rule-abd1f345373d1"></a> `test_block_radix_sort`。测试把 `'T'` 轮换为 `[types.int8, types.int16, types.uint32, types.uint64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_radix_sort.py#L67)

<a id="rule-7bfa374881fa3"></a> `test_block_radix_sort`。测试把 `'items_per_thread'` 轮换为 `[1, 3]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_radix_sort.py#L69)

<a id="rule-7c3baa12e5fbf"></a> `test_block_radix_sort`。测试把 `'threads_per_block'` 轮换为 `[32, 128, 256, 1024, (8, 16), (2, 4, 8)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_radix_sort.py#L68)

<a id="rule-86e91bbd42efa"></a> `test_block_radix_sort_descending`。测试把 `'T'` 轮换为 `[types.int8, types.int16, types.uint32, types.uint64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_radix_sort.py#L18)

<a id="rule-1a5b7332d5cbe"></a> `test_block_radix_sort_descending`。测试把 `'items_per_thread'` 轮换为 `[1, 3]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_radix_sort.py#L20)

<a id="rule-37e2c843bf928"></a> `test_block_radix_sort_descending`。测试把 `'threads_per_block'` 轮换为 `[32, 128, 256, 1024, (8, 16), (2, 4, 8)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_radix_sort.py#L19)

<a id="rule-9f57a74dc8abd"></a> `test_block_reduce_invalid_items_per_thread`。测试把 `'items_per_thread'` 轮换为 `[0, -1, -127]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_reduce.py#L587)

<a id="rule-4ab80160997b0"></a> `test_block_reduce_invalid_items_per_thread`。测试把 `'threads_per_block'` 轮换为 `[32, 64, 128, 256, 512, 1024, (4, 8), (2, 4, 8)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_reduce.py#L584)

<a id="rule-00cdceaaa27e4"></a> `test_block_reduction_array_global`。测试把 `'T'` 轮换为 `[types.uint32, types.uint64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_reduce.py#L315)

<a id="rule-0507e66da8b6a"></a> `test_block_reduction_array_global`。测试把 `'algorithm'` 轮换为 `['raking', 'raking_commutative_only', 'warp_reductions']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_reduce.py#L320)

<a id="rule-c38d4c60ba120"></a> `test_block_reduction_array_global`。测试把 `'items_per_thread'` 轮换为 `[1, 2, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_reduce.py#L319)

<a id="rule-68460a73202cf"></a> `test_block_reduction_array_global`。测试把 `'threads_per_block'` 轮换为 `[32, 64, 128, 256, 512, 1024, (4, 8), (2, 4, 8)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_reduce.py#L316)

<a id="rule-c08e6ddd929fd"></a> `test_block_reduction_array_local`。测试把 `'T'` 轮换为 `[types.uint32, types.uint64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_reduce.py#L253)

<a id="rule-24851ccd04af7"></a> `test_block_reduction_array_local`。测试把 `'algorithm'` 轮换为 `['raking', 'raking_commutative_only', 'warp_reductions']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_reduce.py#L258)

<a id="rule-f27a4d7a90b83"></a> `test_block_reduction_array_local`。测试把 `'items_per_thread'` 轮换为 `[1, 2, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_reduce.py#L257)

<a id="rule-f1d0c1ec037c4"></a> `test_block_reduction_array_local`。测试把 `'threads_per_block'` 轮换为 `[32, 64, 128, 256, 512, 1024, (4, 8), (2, 4, 8)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_reduce.py#L254)

<a id="rule-882bebe8f68e7"></a> `test_block_reduction_of_integral_type`。测试把 `'T'` 轮换为 `[types.uint32, types.uint64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_reduce.py#L152)

<a id="rule-64df45dfc5bb2"></a> `test_block_reduction_of_integral_type`。测试把 `'algorithm'` 轮换为 `['raking', 'raking_commutative_only', 'warp_reductions']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_reduce.py#L156)

<a id="rule-a133e59458c2d"></a> `test_block_reduction_of_integral_type`。测试把 `'threads_per_block'` 轮换为 `[32, 64, 128, 256, 512, 1024, (4, 8), (2, 4, 8)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_reduce.py#L153)

<a id="rule-10e9983f57adb"></a> `test_block_reduction_of_user_defined_type`。测试把 `'algorithm'` 轮换为 `['raking', 'raking_commutative_only', 'warp_reductions']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_reduce.py#L91)

<a id="rule-da755dfde0efa"></a> `test_block_reduction_of_user_defined_type`。测试把 `'threads_per_block'` 轮换为 `[32, 64, 128, 256, 512, 1024, (4, 8), (2, 4, 8)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_reduce.py#L88)

<a id="rule-ddff72b5f568b"></a> `test_block_reduction_of_user_defined_type_without_temp_storage`。测试把 `'algorithm'` 轮换为 `['raking', 'raking_commutative_only', 'warp_reductions']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_reduce.py#L28)

<a id="rule-7e50fc36f642f"></a> `test_block_reduction_of_user_defined_type_without_temp_storage`。测试把 `'threads_per_block'` 轮换为 `[32, 64, 128, 256, 512, 1024, (4, 8), (2, 4, 8)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_reduce.py#L25)

<a id="rule-6df14f8ac4248"></a> `test_block_reduction_valid`。测试把 `'T'` 轮换为 `[types.uint32, types.uint64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_reduce.py#L201)

<a id="rule-87f9446cff00d"></a> `test_block_reduction_valid`。测试把 `'algorithm'` 轮换为 `['raking', 'raking_commutative_only', 'warp_reductions']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_reduce.py#L205)

<a id="rule-b56e0dc77c0e3"></a> `test_block_reduction_valid`。测试把 `'threads_per_block'` 轮换为 `[32, 64, 128, 256, 512, 1024, (4, 8), (2, 4, 8)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_reduce.py#L202)

<a id="rule-040d0bc3115f5"></a> `test_block_scale_interleave`。测试把 `'device'` 轮换为 `CUDA_DEVICES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L229)

<a id="rule-291dbb00df1a3"></a> `test_block_scale_interleave`。测试把 `'seed'` 轮换为 `SEEDS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L228)

<a id="rule-a7c68b907c61b"></a> `test_block_scale_interleave`。测试把 `'shape'` 轮换为 `SHAPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L227)

<a id="rule-aa0c2f09512b2"></a> `test_block_scan_invariants`。测试把 `'mode'` 轮换为 `['inclusive', 'exclusive']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_scan.py#L577)

<a id="rule-b21d82fcfe51c"></a> `test_block_scan_known_ops`。测试把 `'T'` 轮换为 `[types.uint32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_scan.py#L746)

<a id="rule-5c448eb431bf1"></a> `test_block_scan_known_ops`。测试把 `'algorithm'` 轮换为 `['raking']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_scan.py#L749)

<a id="rule-590debec14bd7"></a> `test_block_scan_known_ops`。测试把 `'items_per_thread'` 轮换为 `[1, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_scan.py#L748)

<a id="rule-280f4a8b52875"></a> `test_block_scan_known_ops`。测试把 `'mode'` 轮换为 `['inclusive', 'exclusive']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_scan.py#L742)

<a id="rule-b61d43d795492"></a> `test_block_scan_known_ops`。测试把 `'scan_op'` 轮换为 `['max', 'min', 'multiplies', 'bit_and', 'bit_or', 'bit_xor']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_scan.py#L743)

<a id="rule-2428adaf497e5"></a> `test_block_scan_known_ops`。测试把 `'threads_per_block'` 轮换为 `[32, (4, 8, 8)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_scan.py#L747)

<a id="rule-1eaff9668b4a2"></a> `test_block_scan_sum_invalid_algorithm`。测试把 `'mode'` 轮换为 `['inclusive', 'exclusive']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_scan.py#L303)

<a id="rule-981250db30554"></a> `test_block_scan_sum_invalid_items_per_thread`。测试把 `'items_per_thread'` 轮换为 `[0, -1, -127]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_scan.py#L285)

<a id="rule-957e8fd9d1717"></a> `test_block_scan_sum_invalid_items_per_thread`。测试把 `'mode'` 轮换为 `['inclusive', 'exclusive']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_scan.py#L286)

<a id="rule-b0b5ac712af78"></a> `test_block_scan_sum_invalid_items_per_thread`。测试把 `'threads_per_block'` 轮换为 `[32, (8, 16), (2, 4, 8)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_scan.py#L284)

<a id="rule-79239880b9502"></a> `test_block_scan_user_defined_type`。测试把 `'algorithm'` 轮换为 `['raking']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_scan.py#L322)

<a id="rule-94bd1aedc63ff"></a> `test_block_scan_user_defined_type`。测试把 `'initial_value'` 轮换为 `[None, Complex(0, 0), Complex(1, 1)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_scan.py#L318)

<a id="rule-a9ca2053b2715"></a> `test_block_scan_user_defined_type`。测试把 `'items_per_thread'` 轮换为 `[1, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_scan.py#L320)

<a id="rule-ae8df57d1b04f"></a> `test_block_scan_user_defined_type`。测试把 `'mode'` 轮换为 `['inclusive', 'exclusive']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_scan.py#L321)

<a id="rule-bf3f860531ace"></a> `test_block_scan_user_defined_type`。测试把 `'threads_per_block'` 轮换为 `[32, (4, 16), (4, 8, 8)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_scan.py#L319)

<a id="rule-f457ab21349f7"></a> `test_block_scan_with_callable`。测试把 `'T'` 轮换为 `[types.uint32, types.float64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_scan.py#L478)

<a id="rule-892bf52fb928b"></a> `test_block_scan_with_callable`。测试把 `'algorithm'` 轮换为 `['raking']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_scan.py#L482)

<a id="rule-21a6934d2310f"></a> `test_block_scan_with_callable`。测试把 `'items_per_thread'` 轮换为 `[1, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_scan.py#L480)

<a id="rule-b3435e69eed7b"></a> `test_block_scan_with_callable`。测试把 `'mode'` 轮换为 `['inclusive', 'exclusive']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_scan.py#L481)

<a id="rule-df86a6b3269c0"></a> `test_block_scan_with_callable`。测试把 `'threads_per_block'` 轮换为 `[32, (4, 16), (4, 8, 8)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_scan.py#L479)

<a id="rule-19de35f0acdf7"></a> `test_block_scan_with_prefix_op_multi_items`。测试把 `'T'` 轮换为 `[types.int32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_scan.py#L652)

<a id="rule-0eceb91813e06"></a> `test_block_scan_with_prefix_op_multi_items`。测试把 `'initial_value'` 轮换为 `[-1, 0, 100]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_scan.py#L655)

<a id="rule-d87fee263a837"></a> `test_block_scan_with_prefix_op_multi_items`。测试把 `'items_per_thread'` 轮换为 `[2, 3]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_scan.py#L654)

<a id="rule-f05272eb4a25e"></a> `test_block_scan_with_prefix_op_multi_items`。测试把 `'mode'` 轮换为 `['inclusive', 'exclusive']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_scan.py#L656)

<a id="rule-6ffc0c19547d0"></a> `test_block_scan_with_prefix_op_multi_items`。测试把 `'threads_per_block'` 轮换为 `[32, 64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_scan.py#L653)

<a id="rule-d5b65f8307d10"></a> `test_block_sparse_attention`。测试把 `'C'` 轮换为 `[1, 4, 16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_block_sparse.py#L84)

<a id="rule-e749bcaefed79"></a> `test_block_sparse_attention`。测试把 `'M'` 轮换为 `[64, 128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_block_sparse.py#L85)

<a id="rule-e34fd1f0386ae"></a> `test_block_sparse_attention`。测试把 `'N'` 轮换为 `[64, 128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_block_sparse.py#L86)

<a id="rule-ea724c5e2e3f0"></a> `test_block_sparse_attention`。测试把 `'R'` 轮换为 `[1, 4, 16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_block_sparse.py#L83)

<a id="rule-4362a1ed50cfa"></a> `test_block_sparse_attention`。测试把 `'head_dim'` 轮换为 `[128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_block_sparse.py#L89)

<a id="rule-cf735674615f0"></a> `test_block_sparse_attention`。测试把 `'mask_inside_block'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_block_sparse.py#L90)

<a id="rule-e8117ec213520"></a> `test_block_sparse_attention`。测试把 `'num_kv_heads'` 轮换为 `[1, 4, 16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_block_sparse.py#L88)

<a id="rule-256cd64411692"></a> `test_block_sparse_attention`。测试把 `'num_qo_heads'` 轮换为 `[1, 4, 16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_block_sparse.py#L87)

<a id="rule-4a81d86671ef7"></a> `test_block_store`。测试把 `'T'` 轮换为 `[types.int8, types.int16, types.uint32, types.uint64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_store.py#L18)

<a id="rule-1b6a081149e6a"></a> `test_block_store`。测试把 `'algorithm'` 轮换为 `['direct', 'striped', 'vectorize', 'transpose', 'warp_transpose', 'warp_transpose_timesliced']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_store.py#L21)

<a id="rule-6775ea93669a8"></a> `test_block_store`。测试把 `'items_per_thread'` 轮换为 `[1, 3]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_store.py#L20)

<a id="rule-a3ef0fe6b067e"></a> `test_block_store`。测试把 `'threads_per_block'` 轮换为 `[32, 128, 256, (8, 16), (2, 4, 8)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_store.py#L19)

<a id="rule-4e12efe90c37c"></a> `test_block_sum`。测试把 `'T'` 轮换为 `[types.uint32, types.uint64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_reduce.py#L376)

<a id="rule-8fae3f003ca39"></a> `test_block_sum`。测试把 `'T'` 轮换为 `[types.uint32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_scan.py#L101)

<a id="rule-176e67419da85"></a> `test_block_sum`。测试把 `'algorithm'` 轮换为 `['raking', 'raking_commutative_only', 'warp_reductions']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_reduce.py#L380)

<a id="rule-e9fbfec47e438"></a> `test_block_sum`。测试把 `'algorithm'` 轮换为 `['raking']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_scan.py#L105)

<a id="rule-0d9c866cd904f"></a> `test_block_sum`。测试把 `'items_per_thread'` 轮换为 `[1, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_scan.py#L103)

<a id="rule-bb983dbca8bd3"></a> `test_block_sum`。测试把 `'mode'` 轮换为 `['inclusive', 'exclusive']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_scan.py#L104)

<a id="rule-40bed71be9459"></a> `test_block_sum`。测试把 `'threads_per_block'` 轮换为 `[32, (4, 16), (4, 8, 8)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_scan.py#L102)

<a id="rule-e6ea298784781"></a> `test_block_sum`。测试把 `'threads_per_block'` 轮换为 `[32, 64, 128, 256, 512, 1024, (4, 8), (2, 4, 8)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_reduce.py#L377)

<a id="rule-905dcd5ee71c3"></a> `test_block_sum_array_global`。测试把 `'T'` 轮换为 `[types.uint32, types.uint64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_reduce.py#L529)

<a id="rule-419034d026a0f"></a> `test_block_sum_array_global`。测试把 `'algorithm'` 轮换为 `['raking', 'raking_commutative_only', 'warp_reductions']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_reduce.py#L534)

<a id="rule-3dab5f84c0ef5"></a> `test_block_sum_array_global`。测试把 `'items_per_thread'` 轮换为 `[1, 2, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_reduce.py#L533)

<a id="rule-f403eeafa117c"></a> `test_block_sum_array_global`。测试把 `'threads_per_block'` 轮换为 `[32, 64, 128, 256, 512, 1024, (4, 8), (2, 4, 8)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_reduce.py#L530)

<a id="rule-bf0bb445264dc"></a> `test_block_sum_array_local`。测试把 `'T'` 轮换为 `[types.uint32, types.uint64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_reduce.py#L471)

<a id="rule-41590880e8d74"></a> `test_block_sum_array_local`。测试把 `'algorithm'` 轮换为 `['raking', 'raking_commutative_only', 'warp_reductions']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_reduce.py#L476)

<a id="rule-858aebdb9feff"></a> `test_block_sum_array_local`。测试把 `'items_per_thread'` 轮换为 `[1, 2, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_reduce.py#L475)

<a id="rule-10c4e4e90ae5c"></a> `test_block_sum_array_local`。测试把 `'threads_per_block'` 轮换为 `[32, 64, 128, 256, 512, 1024, (4, 8), (2, 4, 8)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_reduce.py#L472)

<a id="rule-38f5b85690ff0"></a> `test_block_sum_invalid_items_per_thread`。测试把 `'items_per_thread'` 轮换为 `[0, -1, -127]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_reduce.py#L604)

<a id="rule-cedc478e2785a"></a> `test_block_sum_invalid_items_per_thread`。测试把 `'threads_per_block'` 轮换为 `[32, 64, 128, 256, 512, 1024, (4, 8), (2, 4, 8)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_reduce.py#L601)

<a id="rule-fe611f880d7d4"></a> `test_block_sum_prefix_op`。测试把 `'algorithm'` 轮换为 `['raking']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_scan.py#L179)

<a id="rule-586d7ef0c6a67"></a> `test_block_sum_prefix_op`。测试把 `'items_per_thread'` 轮换为 `[1, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_scan.py#L177)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ad8ee0625)
