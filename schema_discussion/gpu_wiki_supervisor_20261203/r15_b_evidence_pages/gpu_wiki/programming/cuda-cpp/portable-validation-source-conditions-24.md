# PORTABLE · 输入与测试条件（24）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-4793372c64ff2"></a> 入口要求 `weight.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/entry.cc#L25)

<a id="rule-ffa140b88c2b6"></a> 入口要求 `weight.is_contiguous()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/entry.cc#L34)

<a id="rule-18d6a657f2057"></a> 入口要求 `weight.scalar_type() == at::kFloat8_e4m3fn` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/cp_async/entry.cc#L48)

<a id="rule-427bf08c13f81"></a> 入口要求 `x.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/entry.cc#L24)

<a id="rule-88fc51a91e0db"></a> 入口要求 `x.dtype() == torch::kFloat8_e4m3fn && weight.dtype() == torch::kFloat8_e4m3fn` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/entry.cc#L28)

<a id="rule-e6e208aa4784a"></a> 入口要求 `x.is_contiguous()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/entry.cc#L33)

<a id="rule-cbbc265f9184d"></a> 入口要求 `x.is_cuda() && weight.is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/cp_async/entry.cc#L45)

<a id="rule-1e0e4dbc46e1a"></a> 入口要求 `x.scalar_type() == at::kFloat8_e4m3fn` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/cp_async/entry.cc#L47)

<a id="rule-3a11ee46b35b8"></a> 入口要求 `y_scale.dtype() == torch::kFloat32` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/entry.cc#L32)

<a id="rule-ebb961ca26e27"></a> 入口要求 `y_scale.scalar_type() == at::kFloat` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/cp_async/entry.cc#L49)

<a id="rule-36323322d0fdc"></a> 入口要求 `row_indices.scalar_type() == at::kInt` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/cp_async/entry.cc#L101)

<a id="rule-eb244386bbb2d"></a> 入口要求 `seqlens.size(0) <= 512` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/cp_async/entry.cc#L102)

<a id="rule-2ff20456d9e06"></a> 入口要求 `weight.scalar_type() == at::kFloat8_e4m3fn` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/cp_async/entry.cc#L99)

<a id="rule-5b8c5d85eddfe"></a> 入口要求 `x.is_cuda() && weight.is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/cp_async/entry.cc#L96)

<a id="rule-c59d3c8f1325e"></a> 入口要求 `x.scalar_type() == at::kFloat8_e4m3fn` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/cp_async/entry.cc#L98)

<a id="rule-357e0743dd725"></a> 入口要求 `y_scale.scalar_type() == at::kFloat` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/cp_async/entry.cc#L100)

<a id="rule-a01c652b4964d"></a> 测试要求 `initialize_tensor(tensor_A.host_view(), init_A, seed + 2022)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x.hpp#L1074)

<a id="rule-7ebebe08d28f4"></a> 测试要求 `initialize_tensor(tensor_A.host_view(), init_A, seed + 2022)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x.hpp#L1411)

<a id="rule-67336501deb4b"></a> 测试要求 `initialize_tensor(tensor_A.host_view(), init_A, seed + 2022)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L1074)

<a id="rule-117057182a2ad"></a> 测试要求 `initialize_tensor(tensor_A.host_view(), init_A, seed + 2022)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L1411)

<a id="rule-f045aaf6d3288"></a> 测试要求 `initialize_tensor(tensor_A.host_view(), init_A, seed + 2022)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L1074)

<a id="rule-419398d209db2"></a> 测试要求 `initialize_tensor(tensor_A.host_view(), init_A, seed + 2022)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L1411)

<a id="rule-3d577c64c8a9c"></a> 测试要求 `initialize_tensor(tensor_A.host_view(), init_A, seed + 2022)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L1003)

<a id="rule-e8a81f50dfafe"></a> 测试要求 `initialize_tensor(tensor_B.host_view(), init_B, seed + 2021)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x.hpp#L1075)

<a id="rule-19f259f8dfd02"></a> 测试要求 `initialize_tensor(tensor_B.host_view(), init_B, seed + 2021)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x.hpp#L1412)

<a id="rule-4b250deb0cf41"></a> 测试要求 `initialize_tensor(tensor_B.host_view(), init_B, seed + 2021)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L1075)

<a id="rule-e4ab322ce2d5d"></a> 测试要求 `initialize_tensor(tensor_B.host_view(), init_B, seed + 2021)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L1412)

<a id="rule-7f26a78f5a30a"></a> 测试要求 `initialize_tensor(tensor_B.host_view(), init_B, seed + 2021)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L1075)

<a id="rule-a943c49bded93"></a> 测试要求 `initialize_tensor(tensor_B.host_view(), init_B, seed + 2021)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L1412)

<a id="rule-820aa08cc8fda"></a> 测试要求 `initialize_tensor(tensor_B.host_view(), init_B, seed + 2021)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L1004)

<a id="rule-cb28a3df5635c"></a> 测试要求 `initialize_tensor(tensor_SFA.host_view(), init_A, seed + 2024)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x.hpp#L1099)

<a id="rule-61d8a438bb0c7"></a> 测试要求 `initialize_tensor(tensor_SFA.host_view(), init_A, seed + 2024)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x.hpp#L1482)

<a id="rule-b88d1943b6c37"></a> 测试要求 `initialize_tensor(tensor_SFA.host_view(), init_A, seed + 2024)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L1099)

<a id="rule-e45e38defb55a"></a> 测试要求 `initialize_tensor(tensor_SFA.host_view(), init_A, seed + 2024)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L1482)

<a id="rule-801ce7a270636"></a> 测试要求 `initialize_tensor(tensor_SFA.host_view(), init_A, seed + 2024)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L1099)

<a id="rule-fe5c1752fc010"></a> 测试要求 `initialize_tensor(tensor_SFA.host_view(), init_A, seed + 2024)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L1482)

<a id="rule-17eba4c181daa"></a> 测试要求 `initialize_tensor(tensor_SFA.host_view(), init_A, seed + 2024)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L1028)

<a id="rule-6c87f55844971"></a> 测试要求 `initialize_tensor(tensor_SFB.host_view(), init_B, seed + 2025)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x.hpp#L1100)

<a id="rule-b753831846164"></a> 测试要求 `initialize_tensor(tensor_SFB.host_view(), init_B, seed + 2025)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x.hpp#L1483)

<a id="rule-309ab35b19aa3"></a> 测试要求 `initialize_tensor(tensor_SFB.host_view(), init_B, seed + 2025)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L1100)

<a id="rule-b4011c7844914"></a> 测试要求 `initialize_tensor(tensor_SFB.host_view(), init_B, seed + 2025)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L1483)

<a id="rule-d70b8bf4f57e8"></a> 测试要求 `initialize_tensor(tensor_SFB.host_view(), init_B, seed + 2025)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L1100)

<a id="rule-8edbad53bfc0b"></a> 测试要求 `initialize_tensor(tensor_SFB.host_view(), init_B, seed + 2025)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L1483)

<a id="rule-692647d419684"></a> 测试要求 `initialize_tensor(tensor_SFB.host_view(), init_B, seed + 2025)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L1029)

<a id="rule-90204cace2bdf"></a> 测试要求 `initialize_tensor(tensors_A[i].host_view(), init_A, seed + 2022 + i)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L643)

<a id="rule-5e2db953a0b56"></a> 测试要求 `initialize_tensor(tensors_A[i].host_view(), init_A, seed + 2022 + i)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L649)

<a id="rule-b3b7ad9f74977"></a> 测试要求 `initialize_tensor(tensors_A[i].host_view(), init_A, seed + 2022 + i)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L643)

<a id="rule-5b173f7350f88"></a> 测试要求 `initialize_tensor(tensors_A[i].host_view(), init_A, seed + 2022 + i)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L643)

<a id="rule-fb515ec554ab6"></a> 测试要求 `initialize_tensor(tensors_B[i].host_view(), init_B, seed + 2021 + i)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L644)

<a id="rule-f23b4bc0ee22a"></a> 测试要求 `initialize_tensor(tensors_B[i].host_view(), init_B, seed + 2021 + i)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L650)

<a id="rule-fe10ccaa33270"></a> 测试要求 `initialize_tensor(tensors_B[i].host_view(), init_B, seed + 2021 + i)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L644)

<a id="rule-bb0468f002d47"></a> 测试要求 `initialize_tensor(tensors_B[i].host_view(), init_B, seed + 2021 + i)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L644)

<a id="rule-e7154eae14703"></a> 测试要求 `initialize_tensor(tensors_SFA[i].host_view(), init_A, seed + 2024 + i)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L669)

<a id="rule-c0b15c2ebe752"></a> 测试要求 `initialize_tensor(tensors_SFA[i].host_view(), init_A, seed + 2024 + i)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L675)

<a id="rule-ff3970eea1f19"></a> 测试要求 `initialize_tensor(tensors_SFA[i].host_view(), init_A, seed + 2024 + i)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L669)

<a id="rule-de532ba0b081f"></a> 测试要求 `initialize_tensor(tensors_SFA[i].host_view(), init_A, seed + 2024 + i)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L669)

<a id="rule-dfb06f1f8bfca"></a> 测试要求 `initialize_tensor(tensors_SFB[i].host_view(), init_B, seed + 2025 + i)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L670)

<a id="rule-90828e0bee7c9"></a> 测试要求 `initialize_tensor(tensors_SFB[i].host_view(), init_B, seed + 2025 + i)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L676)

<a id="rule-d6b1f7ace72fc"></a> 测试要求 `initialize_tensor(tensors_SFB[i].host_view(), init_B, seed + 2025 + i)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L670)

<a id="rule-c06d7e75995bc"></a> 测试要求 `initialize_tensor(tensors_SFB[i].host_view(), init_B, seed + 2025 + i)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L670)

<a id="rule-0513a5e5f8efa"></a> 入口要求 `false` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/api/common.h#L46)

<a id="rule-aa999ddca8ff9"></a> 入口要求 `input.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/activation/entry.cc#L110)

<a id="rule-5cdd0f6795952"></a> 入口要求 `input.is_contiguous()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/activation/entry.cc#L107)

<a id="rule-25466fa745821"></a> 入口要求 `num_per_expert.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/activation/entry.cc#L111)

<a id="rule-25ed18be84280"></a> 入口要求 `num_per_expert.is_contiguous()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/activation/entry.cc#L108)

<a id="rule-1ad938e3e910b"></a> 入口要求 `input.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/activation/entry.cc#L61)

<a id="rule-72888f5db2023"></a> 入口要求 `input.is_contiguous()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/activation/entry.cc#L57)

<a id="rule-4d9b6295359b3"></a> 入口要求 `num_per_expert.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/activation/entry.cc#L63)

<a id="rule-46e4dfbee7197"></a> 入口要求 `num_per_expert.is_contiguous()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/activation/entry.cc#L59)

<a id="rule-1229298665dfc"></a> 入口要求 `scale.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/activation/entry.cc#L62)

<a id="rule-7567856585658"></a> 入口要求 `scale.is_contiguous()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/activation/entry.cc#L58)

<a id="rule-b916f03cb2201"></a> 入口要求 `scale.numel() == 1` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/activation/entry.cc#L66)

<a id="rule-d2fc3c21ff2a1"></a> 入口要求 `dout.dtype() == q_dtype` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/csrc/flash_attn/flash_api.cpp#L809)

<a id="rule-544bbdb4e1274"></a> 入口要求 `dout.dtype() == q_dtype` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/flash_api.cpp#L812)

<a id="rule-c60527aeded15"></a> 入口要求 `dout.stride(-1) == 1` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/csrc/flash_attn/flash_api.cpp#L818)

<a id="rule-821da26f07706"></a> 入口要求 `dout.stride(-1) == 1` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/flash_api.cpp#L821)

<a id="rule-c55796aa8d0a2"></a> 入口要求 `is_sm8x_min` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/csrc/flash_attn/flash_api.cpp#L798)

<a id="rule-16b41f46ebf43"></a> 入口要求 `is_sm8x_min` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/flash_api.cpp#L801)

<a id="rule-bec91f91ab387"></a> 入口要求 `k.dtype() == q_dtype` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/csrc/flash_attn/flash_api.cpp#L806)

<a id="rule-596ed7092096e"></a> 入口要求 `k.dtype() == q_dtype` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/flash_api.cpp#L809)

<a id="rule-0fd3781d87a73"></a> 入口要求 `k.stride(-1) == 1` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/csrc/flash_attn/flash_api.cpp#L815)

<a id="rule-6ac804c755db3"></a> 入口要求 `k.stride(-1) == 1` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/flash_api.cpp#L818)

<a id="rule-0ca01be59f8d8"></a> 入口要求 `out.dtype() == q_dtype` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/csrc/flash_attn/flash_api.cpp#L808)

<a id="rule-4c366c53486db"></a> 入口要求 `out.dtype() == q_dtype` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/flash_api.cpp#L811)

<a id="rule-ed21d35540ca3"></a> 入口要求 `out.stride(-1) == 1` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/csrc/flash_attn/flash_api.cpp#L817)

<a id="rule-c81e7e438e7d7"></a> 入口要求 `out.stride(-1) == 1` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/flash_api.cpp#L820)

<a id="rule-d42ef2d77bf58"></a> 入口要求 `q.stride(-1) == 1` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/csrc/flash_attn/flash_api.cpp#L814)

<a id="rule-3357a0b7f2ae3"></a> 入口要求 `q.stride(-1) == 1` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/flash_api.cpp#L817)

<a id="rule-aa76d4aadcfe8"></a> 入口要求 `q_dtype == torch::kFloat16 &#124;&#124; q_dtype == torch::kBFloat16` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/csrc/flash_attn/flash_api.cpp#L804)

<a id="rule-a95ad92ed19f1"></a> 入口要求 `q_dtype == torch::kFloat16 &#124;&#124; q_dtype == torch::kBFloat16` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/flash_api.cpp#L807)

<a id="rule-405f64a65b7d1"></a> 入口要求 `v.dtype() == q_dtype` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/csrc/flash_attn/flash_api.cpp#L807)

<a id="rule-0151fa8b22f88"></a> 入口要求 `v.dtype() == q_dtype` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/flash_api.cpp#L810)

<a id="rule-c05d38c62d6bd"></a> 入口要求 `v.stride(-1) == 1` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/csrc/flash_attn/flash_api.cpp#L816)

<a id="rule-5c4fea2c9cdc9"></a> 入口要求 `v.stride(-1) == 1` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/flash_api.cpp#L819)

<a id="rule-5030d1371d833"></a> 入口要求 `dk.dtype() == q_dtype` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/csrc/flash_attn/flash_api.cpp#L861)

<a id="rule-fd1537992c64f"></a> 入口要求 `dk.dtype() == q_dtype` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/flash_api.cpp#L864)

<a id="rule-f15f12c939afe"></a> 入口要求 `dk.stride(-1) == 1` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/csrc/flash_attn/flash_api.cpp#L863)

<a id="rule-04884d954d126"></a> 入口要求 `dk.stride(-1) == 1` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/flash_api.cpp#L866)

<a id="rule-af2beb7156581"></a> 入口要求 `dq.dtype() == q_dtype` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/csrc/flash_attn/flash_api.cpp#L852)

<a id="rule-85812d9e64305"></a> 入口要求 `dq.dtype() == q_dtype` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/flash_api.cpp#L855)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ad8ee0625)
