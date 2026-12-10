# PORTABLE · 内核配置如何取值（117）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-5876bb0d90b81"></a> `parse_block`。分支 `UNAVAILABLE.search(value)`。块配置 `block[field]` 取 `None`。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/tools/build_hardware_records.py#L373)

<a id="rule-bdb686935ebe4"></a> `parse_moe_comm_args`。分支 `非（args.quant_dtype == 'nvfp4'）；非（args.quant_dtype == 'fp8'）；非（args.quant_dtype == 'fp8_block_scale'）`。缩放项 `args.scale_dtype` 取 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/moe_comm.py#L284)

<a id="rule-25ae0e419b3fc"></a> `parse_native_abba`。块配置 `block_runs` 取 `[]`。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/evaluation/native_abba.py#L302)

<a id="rule-365dffeb07f8a"></a> `parse_peak_compute`。缩放项 `scale` 取 `1000 if re.search('\\bp(?:flops&#124;ops)\\b', value, re.I) else 1`。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/tools/build_hardware_records.py#L315)

<a id="rule-2ff461b3264d2"></a> `parse_size`。缩放项 `scale` 取 `1`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/global_memory_coalescing.py#L1162)

<a id="rule-e40a208cb715e"></a> `parse_size`。分支 `s.endswith('kib')`。缩放项 `scale` 取 `1024`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/global_memory_coalescing.py#L1164)

<a id="rule-166e072638b6d"></a> `parse_size`。分支 `非（s.endswith('kib')）；s.endswith('kb') or s.endswith('k')`。缩放项 `scale` 取 `1024`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/global_memory_coalescing.py#L1167)

<a id="rule-50afae6715f19"></a> `parse_size`。分支 `非（s.endswith('kib')）；非（s.endswith('kb') or s.endswith('k')）；s.endswith('mib')`。缩放项 `scale` 取 `1024 ** 2`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/global_memory_coalescing.py#L1170)

<a id="rule-152d4f65ec22b"></a> `parse_size`。分支 `非（s.endswith('kib')）；非（s.endswith('kb') or s.endswith('k')）；非（s.endswith('mib')）；s.endswith('mb') or s.endswith('m')`。缩放项 `scale` 取 `1024 ** 2`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/global_memory_coalescing.py#L1173)

<a id="rule-cf2165b85c5da"></a> `parse_size`。分支 `非（s.endswith('kib')）；非（s.endswith('kb') or s.endswith('k')）；非（s.endswith('mib')）；非（s.endswith('mb') or s.endswith('m')）；s.endswith('gib')`。缩放项 `scale` 取 `1024 ** 3`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/global_memory_coalescing.py#L1176)

<a id="rule-625b812922bc3"></a> `parse_size`。分支 `非（s.endswith('kib')）；非（s.endswith('kb') or s.endswith('k')）；非（s.endswith('mib')）；非（s.endswith('mb') or s.endswith('m')）；非（s.endswith('gib')）；s.endswith('gb') or s.endswith('g')`。缩放项 `scale` 取 `1024 ** 3`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/global_memory_coalescing.py#L1179)

<a id="rule-b68e53fd601af"></a> `partial_warp_example`。线程数 `num_active_threads` 取 `20`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/examples/warp/reduce.py#L145)

<a id="rule-ea8494711bea5"></a> `per_tensor_fp8_quantize`。缩放项 `scale` 取 `finfo.max / amax`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/trace/templates/_init_helpers.py#L185)

<a id="rule-94d47dc04ab39"></a> `per_token_cast_back`。分支 `x_scales.dtype == torch.int`。缩放项 `x_scales` 取 `x_scales.view(dtype=torch.uint8).to(torch.int) << 23`。 [原条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/tests/utils.py#L84)

<a id="rule-efcdca2363bd9"></a> `performer_adapter<Performer, performer_side::initialize>`。分支 `编译分支 HETEROGENEOUS_HELPERS_H`。线程布局 `threadcount` 取 `threadcount_trait<Performer>::value`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/helpers.h#L654)

<a id="rule-cafcd6c1ad07c"></a> `performer_adapter<Performer, performer_side::validate>`。分支 `编译分支 HETEROGENEOUS_HELPERS_H`。线程布局 `threadcount` 取 `threadcount_trait<Performer>::value`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/helpers.h#L669)

<a id="rule-4ac94f8526f1c"></a> `policy_hub::DefaultPolicy::namespace detail::reduce_by_key`。线程布局 `nominal_4B_items_per_thread` 取 `6`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_reduce_by_key.cuh#L845)

<a id="rule-8ede613b8c9db"></a> `policy_hub::DefaultPolicy::namespace detail::rle`。线程布局 `nominal_4B_items_per_thread` 取 `15`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_run_length_encode.cuh#L582)

<a id="rule-95de0bde867b6"></a> `policy_hub::DefaultPolicy::namespace detail::rle`。线程布局 `nominal_4B_items_per_thread` 取 `6`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_run_length_encode.cuh#L289)

<a id="rule-8ec9d371edaa7"></a> `policy_hub::DefaultPolicy::namespace detail::scan_by_key`。线程布局 `nominal_4b_items_per_thread` 取 `9`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_scan_by_key.cuh#L912)

<a id="rule-7d0b99e95a65c"></a> `policy_hub::DefaultPolicy::namespace detail::select`。线程布局 `nominal_4B_items_per_thread` 取 `10`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_select_if.cuh#L1478)

<a id="rule-faf531dd9f603"></a> `policy_hub::DefaultPolicy::namespace detail::unique_by_key`。线程布局 `items_per_thread` 取 `Nominal4BItemsToItems<KeyT>(Nominal4bItemsPerThread)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_unique_by_key.cuh#L790)

<a id="rule-128561685f77d"></a> `policy_hub::DefaultTuning::namespace detail::topk`。线程布局 `nominal_4b_items_per_thread` 取 `4`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_topk.cuh#L60)

<a id="rule-03ac8ba80a2a4"></a> `policy_hub::OnesweepSmallKeyTunedPolicy::namespace detail::radix_sort`。tile 配置 `SINGLE_TILE_RADIX_BITS` 取 `(sizeof(KeyT) > 1) ? 6 : 5`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_radix_sort.cuh#L1634)

<a id="rule-b05d2b4924262"></a> `policy_hub::Policy1000::namespace detail::histogram`。计数 `pdl_trigger_next_launch_in_init_kernel_max_bin_count` 取 `2048`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_histogram.cuh#L261)

<a id="rule-864af50370a6c"></a> `policy_hub::Policy500`。线程布局 `nominal_4b_large_items_per_thread` 取 `16`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_reduce.cuh#L569)

<a id="rule-cebee29b0fdbd"></a> `policy_hub::Policy500`。线程布局 `nominal_4b_medium_items_per_thread` 取 `16`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_reduce.cuh#L568)

<a id="rule-1092cc5217e9e"></a> `policy_hub::Policy500`。线程布局 `nominal_4b_small_items_per_thread` 取 `16`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_reduce.cuh#L567)

<a id="rule-ed641302d80c7"></a> `policy_hub::Policy500`。线程数 `medium_threads_per_warp` 取 `32`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_reduce.cuh#L563)

<a id="rule-5a6054444ced3"></a> `policy_hub::Policy500`。线程数 `nominal_4b_large_threads_per_block` 取 `256`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_reduce.cuh#L565)

<a id="rule-f4c8d6446eb68"></a> `policy_hub::Policy500`。线程数 `small_threads_per_warp` 取 `1`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_reduce.cuh#L562)

<a id="rule-2db76a9f5e22f"></a> `policy_hub::Policy500::namespace`。线程布局 `items_per_thread` 取 `20`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_reduce.cuh#L255)

<a id="rule-2164f8bb425ab"></a> `policy_hub::Policy500::namespace`。线程布局 `items_per_thread` 取 `20`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_reduce.cuh#L472)

<a id="rule-825d735e6d655"></a> `policy_hub::Policy500::namespace`。线程数 `threads_per_block` 取 `256`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_reduce.cuh#L254)

<a id="rule-815ca10813ecc"></a> `policy_hub::Policy500::namespace`。线程数 `threads_per_block` 取 `256`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_reduce.cuh#L471)

<a id="rule-762deaf913d13"></a> `policy_hub::Policy500::namespace detail::radix_sort`。tile 配置 `SINGLE_TILE_RADIX_BITS` 取 `(sizeof(KeyT) > 1) ? 6 : 5`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_radix_sort.cuh#L1088)

<a id="rule-556013e359e79"></a> `policy_hub::Policy500::namespace detail::scan_by_key`。线程布局 `nominal_4b_items_per_thread` 取 `6`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_scan_by_key.cuh#L895)

<a id="rule-3b05409be57b7"></a> `policy_hub::Policy500::namespace detail::segmented_sort`。线程布局 `ITEMS_PER_MEDIUM_THREAD` 取 `Nominal4BItemsToItems<DominantT>(7)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_segmented_sort.cuh#L158)

<a id="rule-ae2b5f724e411"></a> `policy_hub::Policy500::namespace detail::segmented_sort`。线程布局 `ITEMS_PER_SMALL_THREAD` 取 `Nominal4BItemsToItems<DominantT>(7)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_segmented_sort.cuh#L157)

<a id="rule-d09cadc677c9d"></a> `policy_hub::Policy500::namespace detail::segmented_sort`。线程数 `BLOCK_THREADS` 取 `256`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_segmented_sort.cuh#L143)

<a id="rule-db435bdbd8030"></a> `policy_hub::Policy600::namespace`。线程布局 `items_per_thread` 取 `16`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_reduce.cuh#L283)

<a id="rule-cbd8f83b5081c"></a> `policy_hub::Policy600::namespace`。线程布局 `items_per_thread` 取 `16`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_reduce.cuh#L493)

<a id="rule-6113822a18825"></a> `policy_hub::Policy600::namespace`。线程数 `threads_per_block` 取 `256`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_reduce.cuh#L282)

<a id="rule-d9aa27a093661"></a> `policy_hub::Policy600::namespace`。线程数 `threads_per_block` 取 `256`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_reduce.cuh#L492)

<a id="rule-d2ac47b1ed6d8"></a> `policy_hub::Policy600::namespace detail::radix_sort`。tile 配置 `SINGLE_TILE_RADIX_BITS` 取 `(sizeof(KeyT) > 1) ? 6 : 5`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_radix_sort.cuh#L1180)

<a id="rule-706cf82bf6ac9"></a> `policy_hub::Policy600::namespace detail::segmented_sort`。线程布局 `ITEMS_PER_MEDIUM_THREAD` 取 `Nominal4BItemsToItems<DominantT>(9)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_segmented_sort.cuh#L191)

<a id="rule-c0a8f90291ba7"></a> `policy_hub::Policy600::namespace detail::segmented_sort`。线程布局 `ITEMS_PER_SMALL_THREAD` 取 `Nominal4BItemsToItems<DominantT>(9)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_segmented_sort.cuh#L190)

<a id="rule-c800b72d9cee5"></a> `policy_hub::Policy600::namespace detail::segmented_sort`。线程数 `BLOCK_THREADS` 取 `256`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_segmented_sort.cuh#L176)

<a id="rule-63a8cdc733cdb"></a> `policy_hub::Policy610::namespace detail::radix_sort`。tile 配置 `SINGLE_TILE_RADIX_BITS` 取 `(sizeof(KeyT) > 1) ? 6 : 5`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_radix_sort.cuh#L1273)

<a id="rule-b4f142312624a"></a> `policy_hub::Policy610::namespace detail::segmented_sort`。线程布局 `ITEMS_PER_MEDIUM_THREAD` 取 `Nominal4BItemsToItems<DominantT>(9)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_segmented_sort.cuh#L224)

<a id="rule-b58eba301c3ba"></a> `policy_hub::Policy610::namespace detail::segmented_sort`。线程布局 `ITEMS_PER_SMALL_THREAD` 取 `Nominal4BItemsToItems<DominantT>(9)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_segmented_sort.cuh#L223)

<a id="rule-1657e05417e7a"></a> `policy_hub::Policy610::namespace detail::segmented_sort`。线程数 `BLOCK_THREADS` 取 `256`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_segmented_sort.cuh#L209)

<a id="rule-be020d8064a81"></a> `policy_hub::Policy620::namespace detail::segmented_sort`。线程布局 `ITEMS_PER_MEDIUM_THREAD` 取 `Nominal4BItemsToItems<DominantT>(9)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_segmented_sort.cuh#L257)

<a id="rule-90a867a362edb"></a> `policy_hub::Policy620::namespace detail::segmented_sort`。线程布局 `ITEMS_PER_SMALL_THREAD` 取 `Nominal4BItemsToItems<DominantT>(9)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_segmented_sort.cuh#L256)

<a id="rule-057c29dafe96e"></a> `policy_hub::Policy620::namespace detail::segmented_sort`。线程数 `BLOCK_THREADS` 取 `256`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_segmented_sort.cuh#L242)

<a id="rule-9ab5cfd28bf58"></a> `policy_hub::Policy700::namespace detail::radix_sort`。tile 配置 `SINGLE_TILE_RADIX_BITS` 取 `(sizeof(KeyT) > 1) ? 6 : 5`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_radix_sort.cuh#L1440)

<a id="rule-7ba206967d073"></a> `policy_hub::Policy700::namespace detail::segmented_sort`。线程布局 `ITEMS_PER_MEDIUM_THREAD` 取 `Nominal4BItemsToItems<DominantT>(KEYS_ONLY ? 11 : 7)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_segmented_sort.cuh#L290)

<a id="rule-9584f94775a12"></a> `policy_hub::Policy700::namespace detail::segmented_sort`。线程布局 `ITEMS_PER_SMALL_THREAD` 取 `Nominal4BItemsToItems<DominantT>(7)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_segmented_sort.cuh#L289)

<a id="rule-82f78c5e958ff"></a> `policy_hub::Policy700::namespace detail::segmented_sort`。线程数 `BLOCK_THREADS` 取 `256`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_segmented_sort.cuh#L275)

<a id="rule-b9022759c5bbe"></a> `policy_hub::Policy800::namespace detail::radix_sort`。tile 配置 `SINGLE_TILE_RADIX_BITS` 取 `(sizeof(KeyT) > 1) ? 6 : 5`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_radix_sort.cuh#L1534)

<a id="rule-27b7f32541c93"></a> `policy_hub::Policy800::namespace detail::segmented_sort`。线程布局 `ITEMS_PER_MEDIUM_THREAD` 取 `Nominal4BItemsToItems<DominantT>(KEYS_ONLY ? 7 : 11)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_segmented_sort.cuh#L321)

<a id="rule-971d27909ae64"></a> `policy_hub::Policy800::namespace detail::segmented_sort`。线程布局 `ITEMS_PER_SMALL_THREAD` 取 `Nominal4BItemsToItems<DominantT>(9)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_segmented_sort.cuh#L320)

<a id="rule-0e636a1e1f3d5"></a> `policy_hub::Policy800::namespace detail::segmented_sort`。线程数 `BLOCK_THREADS` 取 `256`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_segmented_sort.cuh#L308)

<a id="rule-fd2f0f4741b4e"></a> `policy_hub::Policy860::namespace detail::segmented_sort`。线程布局 `ITEMS_PER_MEDIUM_THREAD` 取 `Nominal4BItemsToItems<DominantT>(LARGE_ITEMS ? 9 : 7)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_segmented_sort.cuh#L353)

<a id="rule-78d92fa97ad66"></a> `policy_hub::Policy860::namespace detail::segmented_sort`。线程布局 `ITEMS_PER_SMALL_THREAD` 取 `Nominal4BItemsToItems<DominantT>(LARGE_ITEMS ? 7 : 9)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_segmented_sort.cuh#L352)

<a id="rule-48a3c2d5878f7"></a> `policy_hub::Policy860::namespace detail::segmented_sort`。线程数 `BLOCK_THREADS` 取 `256`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_segmented_sort.cuh#L339)

<a id="rule-7e48ec863252f"></a> `policy_hub::Policy900::namespace detail::histogram`。计数 `pdl_trigger_next_launch_in_init_kernel_max_bin_count` 取 `2048`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_histogram.cuh#L236)

<a id="rule-ce5e433fdf5c0"></a> `policy_hub::namespace detail::batch_memcpy`。warp 配置 `WARP_LEVEL_THRESHOLD` 取 `128`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_batch_memcpy.cuh#L46)

<a id="rule-37fa3e3daf137"></a> `policy_hub::namespace detail::batch_memcpy`。块配置 `BLOCK_LEVEL_THRESHOLD` 取 `8 * 1024`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_batch_memcpy.cuh#L47)

<a id="rule-e81a4f213fb95"></a> `policy_hub::namespace detail::batch_memcpy`。线程布局 `BUFFERS_PER_THREAD` 取 `4U`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_batch_memcpy.cuh#L40)

<a id="rule-ed4ff457df9f0"></a> `policy_hub::namespace detail::batch_memcpy`。线程布局 `LARGE_BUFFER_BYTES_PER_THREAD` 取 `32U`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_batch_memcpy.cuh#L44)

<a id="rule-6dfaa10bf906d"></a> `policy_hub::namespace detail::batch_memcpy`。线程布局 `TLEV_BYTES_PER_THREAD` 取 `8U`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_batch_memcpy.cuh#L41)

<a id="rule-45bb8d12817c0"></a> `policy_hub::namespace detail::batch_memcpy`。线程数 `BLOCK_THREADS` 取 `128U`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_batch_memcpy.cuh#L39)

<a id="rule-0a40a57c00037"></a> `policy_hub::namespace detail::batch_memcpy`。线程数 `LARGE_BUFFER_BLOCK_THREADS` 取 `256U`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_batch_memcpy.cuh#L43)

<a id="rule-a75223a3645a1"></a> `policy_hub::namespace detail::histogram`。缩放项 `v_scale` 取 `(sizeof(SampleT) + sizeof(int) - 1) / sizeof(int)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_histogram.cuh#L200)

<a id="rule-8abd9bcfa44ca"></a> `policy_hub_t::policy_300_t::namespace detail::find`。线程布局 `items_per_thread` 取 `16`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_find.cuh#L32)

<a id="rule-373339eb358ed"></a> `policy_hub_t::policy_300_t::namespace detail::find`。线程数 `threads_per_block` 取 `128`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_find.cuh#L31)

<a id="rule-aa8c0d04231ec"></a> `policy_hub_t::policy_t`。线程布局 `items_per_thread` 取 `16`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_dispatcher.cu#L23)

<a id="rule-23e3cb898b66e"></a> `policy_hub_t::policy_t`。线程布局 `items_per_thread` 取 `TUNE_ITEMS_PER_THREAD`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/reduce/arg_extrema.cu#L25)

<a id="rule-6553af8ea8499"></a> `policy_hub_t::policy_t`。线程数 `threads_per_block` 取 `256`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_dispatcher.cu#L22)

<a id="rule-7ce7ed1c0ca59"></a> `policy_hub_t::policy_t`。线程数 `threads_per_block` 取 `TUNE_THREADS_PER_BLOCK`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/reduce/arg_extrema.cu#L24)

<a id="rule-7bedd770edc6e"></a> `policy_hub_t::policy_t`。分支 `编译分支 !TUNE_BASE`。线程布局 `items_per_thread` 取 `TUNE_ITEMS_PER_THREAD`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/segmented_topk/keys.cu#L29)

<a id="rule-d322acfc78adb"></a> `policy_hub_t::policy_t`。分支 `编译分支 !TUNE_BASE`。线程布局 `items_per_thread` 取 `cuda::std::max(1, (nominal_4b_items_per_thread * 4 / sizeof(KeyInT)))`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/topk/keys.cu#L28)

<a id="rule-267b1ca915a7d"></a> `policy_hub_t::policy_t`。分支 `编译分支 !TUNE_BASE`。线程布局 `items_per_thread` 取 `cuda::std::max(1, (nominal_4b_items_per_thread * 4 / sizeof(KeyInT)))`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/topk/pairs.cu#L29)

<a id="rule-db79bcd53ede6"></a> `policy_hub_t::policy_t`。分支 `编译分支 !TUNE_BASE`。线程布局 `nominal_4b_items_per_thread` 取 `TUNE_ITEMS_PER_THREAD`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/topk/keys.cu#L27)

<a id="rule-e00bb8af32439"></a> `policy_hub_t::policy_t`。分支 `编译分支 !TUNE_BASE`。线程布局 `nominal_4b_items_per_thread` 取 `TUNE_ITEMS_PER_THREAD`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/topk/pairs.cu#L27)

<a id="rule-a61ed26791c76"></a> `policy_hub_t::policy_t`。分支 `编译分支 !TUNE_BASE`。线程布局 `nominal_4b_large_items_per_thread` 取 `TUNE_L_NOMINAL_4B_ITEMS_PER_THREAD`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/segmented_reduce/base.cuh#L29)

<a id="rule-8bb388ddb6e9f"></a> `policy_hub_t::policy_t`。分支 `编译分支 !TUNE_BASE`。线程布局 `nominal_4b_medium_items_per_thread` 取 `TUNE_M_NOMINAL_4B_ITEMS_PER_THREAD`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/segmented_reduce/base.cuh#L28)

<a id="rule-d5f3c9213e638"></a> `policy_hub_t::policy_t`。分支 `编译分支 !TUNE_BASE`。线程布局 `nominal_4b_small_items_per_thread` 取 `TUNE_S_NOMINAL_4B_ITEMS_PER_THREAD`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/segmented_reduce/base.cuh#L27)

<a id="rule-d8c4953f123fb"></a> `policy_hub_t::policy_t`。分支 `编译分支 !TUNE_BASE`。线程数 `medium_threads_per_warp` 取 `TUNE_M_THREADS_PER_WARP`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/segmented_reduce/base.cuh#L23)

<a id="rule-62f233bca8315"></a> `policy_hub_t::policy_t`。分支 `编译分支 !TUNE_BASE`。线程数 `nominal_4b_large_threads_per_block` 取 `TUNE_L_NOMINAL_4B_THREADS_PER_BLOCK`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/segmented_reduce/base.cuh#L25)

<a id="rule-36763dec5ae95"></a> `policy_hub_t::policy_t`。分支 `编译分支 !TUNE_BASE`。线程数 `small_threads_per_warp` 取 `TUNE_S_THREADS_PER_WARP`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/segmented_reduce/base.cuh#L22)

<a id="rule-0010350782b78"></a> `policy_noblockload2smem_t::namespace detail::merge`。共享内存配置 `use_block_load_to_shared` 取 `false`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_merge.cuh#L34)

<a id="rule-efcc1d10025ad"></a> `policy_selector::make_onsweep_small_key_policy`。tile 配置 `single_tile_radix_bits` 取 `(key_size > 1) ? 6 : 5`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_radix_sort.cuh#L1785)

<a id="rule-f70286c4a5b9c"></a> `policy_selector::operator()`。tile 配置 `single_tile_radix_bits` 取 `(key_size > 1) ? 6 : 5`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_radix_sort.cuh#L2440)

<a id="rule-4569f9f4c32db"></a> `policy_selector::operator()`。线程布局 `items_per_thread` 取 `20`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_reduce.cuh#L388)

<a id="rule-5ca17c42f2707"></a> `policy_selector::operator()`。线程数 `threads_per_block` 取 `256`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_reduce.cuh#L387)

<a id="rule-564ddaba6257e"></a> `policy_selector::operator()`。分支 `条件分支 (arch >= ::cuda::arch_id::sm_60)`。tile 配置 `single_tile_radix_bits` 取 `(key_size > 1) ? 6 : 5`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_radix_sort.cuh#L2334)

<a id="rule-1bfd85f0a2939"></a> `policy_selector::operator()`。分支 `条件分支 (arch >= ::cuda::arch_id::sm_60)`。线程布局 `items_per_thread` 取 `16`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_reduce.cuh#L372)

<a id="rule-6b3ca2d8396b4"></a> `policy_selector::operator()`。分支 `条件分支 (arch >= ::cuda::arch_id::sm_60)`。线程数 `threads_per_block` 取 `256`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_reduce.cuh#L371)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
