# PORTABLE · 输入与测试条件（46）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-4bd2bd6668a28"></a> 测试要求 `runner.run()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_grouped_scheduler.h#L366)

<a id="rule-73cd693bc8d1a"></a> 测试要求 `baseline_runner.host_visited_problems` 等于 `runner.host_visited_problems`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_grouped_scheduler.h#L369)

<a id="rule-cf64415db5f52"></a> 测试要求 `baseline_runner.host_visited_problems` 等于 `runner.host_visited_problems`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_grouped_scheduler.h#L369)

<a id="rule-46c8568985f56"></a> 测试要求 `baseline_runner.host_visited_tiles` 等于 `runner.host_visited_tiles`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_grouped_scheduler.h#L370)

<a id="rule-9bcb466f951ca"></a> 测试要求 `baseline_runner.host_visited_tiles` 等于 `runner.host_visited_tiles`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_grouped_scheduler.h#L370)

<a id="rule-616343e931041"></a> 测试要求 `baseline_runner.run()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_grouped_scheduler.h#L395)

<a id="rule-c35031b829de0"></a> 测试要求 `baseline_runner.run()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_grouped_scheduler.h#L395)

<a id="rule-6fca7711a1d7f"></a> 测试要求 `runner.run(skip_tile_check)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_grouped_rank_2k_scheduler.h#L420)

<a id="rule-27d27f5bae14b"></a> 测试要求 `runner.run(skip_tile_check)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_grouped_rank_2k_scheduler.h#L420)

<a id="rule-74a13e5830e97"></a> 测试要求 `baseline_runner.host_visited_problems` 等于 `runner.host_visited_problems`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_grouped_rank_2k_scheduler.h#L423)

<a id="rule-3c97f9de5ab03"></a> 测试要求 `baseline_runner.host_visited_problems` 等于 `runner.host_visited_problems`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_grouped_rank_2k_scheduler.h#L423)

<a id="rule-49f461c462b0f"></a> 测试要求 `baseline_runner.host_visited_tiles` 等于 `runner.host_visited_tiles`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_grouped_rank_2k_scheduler.h#L424)

<a id="rule-0b3f667c1fc5a"></a> 测试要求 `baseline_runner.host_visited_tiles` 等于 `runner.host_visited_tiles`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_grouped_rank_2k_scheduler.h#L424)

<a id="rule-3d665ae875e40"></a> 测试要求 `baseline_runner.run(skip_tile_check)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_grouped_rank_2k_scheduler.h#L449)

<a id="rule-a19abacf62385"></a> 测试要求 `baseline_runner.run(skip_tile_check)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_grouped_rank_2k_scheduler.h#L449)

<a id="rule-dd43c26f94ed1"></a> 测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x.hpp#L2770)

<a id="rule-3d9394a71797e"></a> 测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L2770)

<a id="rule-bbb804132c051"></a> 测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L2770)

<a id="rule-e3bd716e49ea7"></a> 测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L2257)

<a id="rule-0979bc1b2ffeb"></a> 测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1961)

<a id="rule-574accf7edbc8"></a> 测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1885)

<a id="rule-6eb62b73f9023"></a> 测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1961)

<a id="rule-2fb68acea846e"></a> 测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1961)

<a id="rule-88e1d5f7b3f79"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x.hpp#L2864)

<a id="rule-10520bc17a956"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L2864)

<a id="rule-10b1de643616d"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L2862)

<a id="rule-0d603bb26dd1c"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L2351)

<a id="rule-ac71e4203421e"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L2116)

<a id="rule-dcdf6b9df2269"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L2042)

<a id="rule-2264ede31ae14"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L2118)

<a id="rule-bba7905426404"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L2118)

<a id="rule-be601794ffaf8"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x.hpp#L3041)

<a id="rule-776b12cfd426b"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L3041)

<a id="rule-b329b5326097a"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L3039)

<a id="rule-31126f6026d29"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L2528)

<a id="rule-9a9f8456a4cf5"></a> 测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_planar_complex.h#L244)

<a id="rule-8bf6aa50aced1"></a> 测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_planar_complex.h#L244)

<a id="rule-06ac51e5ce3a3"></a> 测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_planar_complex.h#L244)

<a id="rule-ffcf73e5e1f28"></a> 测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_planar_complex_testbed.h#L328)

<a id="rule-d4ac36ae8022f"></a> 测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_planar_complex_testbed.h#L328)

<a id="rule-c4a2593f72de6"></a> 测试要求 `result` 等于 `cudaSuccess`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_planar_complex_testbed.h#L301)

<a id="rule-c0e3a86c87776"></a> 测试要求 `result` 等于 `cudaSuccess`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_planar_complex_testbed.h#L301)

<a id="rule-eab47f2a82c35"></a> 测试要求 `status` 等于 `cutlass::Status::kSuccess`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_planar_complex.h#L212)

<a id="rule-530b2dd572ebb"></a> 测试要求 `status` 等于 `cutlass::Status::kSuccess`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_planar_complex.h#L212)

<a id="rule-036acd2e7020f"></a> 测试要求 `status` 等于 `cutlass::Status::kSuccess`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_planar_complex.h#L212)

<a id="rule-09e3c7c6b2cba"></a> 测试要求 `initialize_symmetric_tensor(tensor_C.host_view(), init_C, seed + 2017, cutlass::MantissaInBits<typename Rank2K::ElementC>::bits)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_rank2k_universal.h#L209)

<a id="rule-61c176f831fb7"></a> 测试要求 `initialize_symmetric_tensor(tensor_C.host_view(), init_C, seed + 2017, cutlass::MantissaInBits<typename Rank2K::ElementC>::bits)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_rank2k_universal.h#L209)

<a id="rule-01dfd222507b4"></a> 测试要求 `initialize_symmetric_tensor(tensor_C.host_view(), init_C, seed + 2017, cutlass::MantissaInBits<typename Rank2K::ElementC>::bits)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_rank2k_universal.h#L209)

<a id="rule-f1592312c2044"></a> 测试要求 `initialize_symmetric_tensor(tensor_C.host_view(), init_C, seed + 2017, cutlass::MantissaInBits<typename RankK::ElementC>::bits)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_rank_k_universal.h#L202)

<a id="rule-64903a1433277"></a> 测试要求 `initialize_symmetric_tensor(tensor_C.host_view(), init_C, seed + 2017, cutlass::MantissaInBits<typename RankK::ElementC>::bits)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_rank_k_universal.h#L202)

<a id="rule-c7dc8cdb0da84"></a> 测试要求 `initialize_symmetric_tensor(tensor_C.host_view(), init_C, seed + 2017, cutlass::MantissaInBits<typename RankK::ElementC>::bits)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_rank_k_universal.h#L202)

<a id="rule-5c0af89b993f1"></a> 测试要求 `initialize_tensor(tensor_A.host_view(), init_A, seed + 2019, cutlass::MantissaInBits<typename Rank2K::ElementA>::bits)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_rank2k_universal.h#L207)

<a id="rule-10b64c6a9b362"></a> 测试要求 `initialize_tensor(tensor_A.host_view(), init_A, seed + 2019, cutlass::MantissaInBits<typename Rank2K::ElementA>::bits)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_rank2k_universal.h#L207)

<a id="rule-0d3ee25fc319b"></a> 测试要求 `initialize_tensor(tensor_A.host_view(), init_A, seed + 2019, cutlass::MantissaInBits<typename Rank2K::ElementA>::bits)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_rank2k_universal.h#L207)

<a id="rule-1ef1e490fdfc8"></a> 测试要求 `initialize_tensor(tensor_A.host_view(), init_A, seed + 2019, cutlass::MantissaInBits<typename RankK::ElementA>::bits)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_rank_k_universal.h#L201)

<a id="rule-aedad65f01118"></a> 测试要求 `initialize_tensor(tensor_A.host_view(), init_A, seed + 2019, cutlass::MantissaInBits<typename RankK::ElementA>::bits)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_rank_k_universal.h#L201)

<a id="rule-9f1ebab6cfccd"></a> 测试要求 `initialize_tensor(tensor_A.host_view(), init_A, seed + 2019, cutlass::MantissaInBits<typename RankK::ElementA>::bits)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_rank_k_universal.h#L201)

<a id="rule-f1e5ab14ae071"></a> 测试要求 `initialize_tensor(tensor_B.host_view(), init_B, seed + 2018, cutlass::MantissaInBits<typename Rank2K::ElementB>::bits)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_rank2k_universal.h#L208)

<a id="rule-a4ba6d679e5e5"></a> 测试要求 `initialize_tensor(tensor_B.host_view(), init_B, seed + 2018, cutlass::MantissaInBits<typename Rank2K::ElementB>::bits)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_rank2k_universal.h#L208)

<a id="rule-ca626ceff68cc"></a> 测试要求 `initialize_tensor(tensor_B.host_view(), init_B, seed + 2018, cutlass::MantissaInBits<typename Rank2K::ElementB>::bits)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_rank2k_universal.h#L208)

<a id="rule-7f78ef3d42a40"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_rank2k_universal.h#L365)

<a id="rule-8870beeb7421e"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_rank2k_universal.h#L373)

<a id="rule-98a51fd1f6f0b"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_rank2k_universal.h#L366)

<a id="rule-04cd38a59e63c"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_rank2k_universal.h#L374)

<a id="rule-a974fabb74c5b"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_rank2k_universal.h#L365)

<a id="rule-0d1c9deae00be"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_rank2k_universal.h#L373)

<a id="rule-74ac9c19d9553"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_rank_k_universal.h#L350)

<a id="rule-30e9a851b4bed"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_rank_k_universal.h#L358)

<a id="rule-cb1b0bf513d02"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_rank_k_universal.h#L350)

<a id="rule-1cc6dbf755cc2"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_rank_k_universal.h#L358)

<a id="rule-043bbe6c96a50"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_rank_k_universal.h#L350)

<a id="rule-5d74b19a0d8b9"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_rank_k_universal.h#L358)

<a id="rule-84ee2c0421c90"></a> 测试要求 `WarpFragmentA::kElements == ref.value` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_sanity.h#L192)

<a id="rule-7ae2090f7e535"></a> 测试要求 `WarpFragmentA::kElements == ref.value` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_sanity.h#L192)

<a id="rule-15f7a31f9dea5"></a> 测试要求 `WarpFragmentB::kElements == ref.value` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_sanity.h#L193)

<a id="rule-49973717af4e9"></a> 测试要求 `WarpFragmentB::kElements == ref.value` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_sanity.h#L193)

<a id="rule-b1e3f9e5b36f8"></a> 测试要求 `WarpFragmentC::kElements == ref.value` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_sanity.h#L194)

<a id="rule-d29abc8d89e44"></a> 测试要求 `WarpFragmentC::kElements == ref.value` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_sanity.h#L194)

<a id="rule-e2529c23631ec"></a> 测试要求 `initialize_tensor(datas.tensor_A.host_view(), init_A, seed + 1)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/testbed_sparse_gemm_compressor.hpp#L301)

<a id="rule-78959b29071f6"></a> 测试要求 `initialize_tensor(datas.tensor_A.host_view(), init_A, seed + 1)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/transform/device/testbed_sparse_gemm_compressor.hpp#L301)

<a id="rule-fc5c60d84ca58"></a> 测试要求 `initialize_tensor(datas.tensor_A.host_view(), init_A, seed + 1)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/transform/device/testbed_sparse_gemm_compressor.hpp#L301)

<a id="rule-48ab1ef4d21a2"></a> 测试要求 `initialize_tensor(datas.tensor_A.host_view(), init_A, seed + 1)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/device/testbed_sparse_gemm_compressor.hpp#L295)

<a id="rule-872d7fd6c61ec"></a> 测试要求 `initialize_tensor(datas.tensor_A_Comp.host_view(), init_A_Comp, seed + 4)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/testbed_sparse_gemm_compressor.hpp#L304)

<a id="rule-2a78131e7605b"></a> 测试要求 `initialize_tensor(datas.tensor_A_Comp.host_view(), init_A_Comp, seed + 4)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/transform/device/testbed_sparse_gemm_compressor.hpp#L304)

<a id="rule-394596aca7439"></a> 测试要求 `initialize_tensor(datas.tensor_A_Comp.host_view(), init_A_Comp, seed + 4)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/transform/device/testbed_sparse_gemm_compressor.hpp#L304)

<a id="rule-da4b8cd7cd11c"></a> 测试要求 `initialize_tensor(datas.tensor_A_Comp.host_view(), init_A_Comp, seed + 4)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/device/testbed_sparse_gemm_compressor.hpp#L298)

<a id="rule-0c7b3eba7fe49"></a> 测试要求 `initialize_tensor(datas.tensor_A_Comp_ref.host_view(), init_A_Comp, seed + 5)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/testbed_sparse_gemm_compressor.hpp#L305)

<a id="rule-4781e60789398"></a> 测试要求 `initialize_tensor(datas.tensor_A_Comp_ref.host_view(), init_A_Comp, seed + 5)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/transform/device/testbed_sparse_gemm_compressor.hpp#L305)

<a id="rule-83dd3043551db"></a> 测试要求 `initialize_tensor(datas.tensor_A_Comp_ref.host_view(), init_A_Comp, seed + 5)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/transform/device/testbed_sparse_gemm_compressor.hpp#L305)

<a id="rule-7bd45dfa41138"></a> 测试要求 `initialize_tensor(datas.tensor_A_Comp_ref.host_view(), init_A_Comp, seed + 5)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/device/testbed_sparse_gemm_compressor.hpp#L299)

<a id="rule-312e25a970399"></a> 测试要求 `initialize_tensor(datas.tensor_E.host_view(), init_E, seed + 2)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/testbed_sparse_gemm_compressor.hpp#L302)

<a id="rule-156d937de6466"></a> 测试要求 `initialize_tensor(datas.tensor_E.host_view(), init_E, seed + 2)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/transform/device/testbed_sparse_gemm_compressor.hpp#L302)

<a id="rule-ddfe6f46a53d8"></a> 测试要求 `initialize_tensor(datas.tensor_E.host_view(), init_E, seed + 2)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/transform/device/testbed_sparse_gemm_compressor.hpp#L302)

<a id="rule-439028f592355"></a> 测试要求 `initialize_tensor(datas.tensor_E.host_view(), init_E, seed + 2)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/device/testbed_sparse_gemm_compressor.hpp#L296)

<a id="rule-7e110bdc1886f"></a> 测试要求 `initialize_tensor(datas.tensor_E_ref.host_view(), init_E, seed + 3)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/testbed_sparse_gemm_compressor.hpp#L303)

<a id="rule-814ef654d040c"></a> 测试要求 `initialize_tensor(datas.tensor_E_ref.host_view(), init_E, seed + 3)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/transform/device/testbed_sparse_gemm_compressor.hpp#L303)

<a id="rule-5213fdf59291d"></a> 测试要求 `initialize_tensor(datas.tensor_E_ref.host_view(), init_E, seed + 3)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/transform/device/testbed_sparse_gemm_compressor.hpp#L303)

<a id="rule-b5ea0efcbabc3"></a> 测试要求 `initialize_tensor(datas.tensor_E_ref.host_view(), init_E, seed + 3)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/device/testbed_sparse_gemm_compressor.hpp#L297)

<a id="rule-8d8c7a709555b"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_splitk.h#L137)

<a id="rule-09e52b2a08eaf"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_splitk.h#L145)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ad8ee0625)
