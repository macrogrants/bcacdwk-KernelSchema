# PORTABLE · 目标分支（2）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-cfd74c56923a0"></a> `cudawrap`。此处的编译或版本选择条件为 `12010`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/cudawrap.h#L110)

<a id="rule-57d35edd5d21c"></a> `cudawrap`。此处的编译或版本选择条件为 `12010`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/misc/cudawrap.cc#L149)

<a id="rule-ccd9993628874"></a> `cudawrap`。此处的编译或版本选择条件为 `12010`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/misc/cudawrap.cc#L240)

<a id="rule-74148982fd334"></a> `gin_device_common`。此处的编译或版本选择条件为 `12020, 700`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/gin/gin_device_common.h#L25)

<a id="rule-5a55a873d9be4"></a> `doca_gpunetio_dev_verbs_common`。此处的编译或版本选择条件为 `12020`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gdaki/doca-gpunetio/include/device/doca_gpunetio_dev_verbs_common.cuh#L56)

<a id="rule-89d794aedb0da"></a> `gin_device_common`。此处的编译或版本选择条件为 `12080, 900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/gin/gin_device_common.h#L16)

<a id="rule-94e5ab3508943"></a> `doca_gpunetio_dev_verbs_common`。此处的编译或版本选择条件为 `12080, 900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gdaki/doca-gpunetio/include/device/doca_gpunetio_dev_verbs_common.cuh#L62)

<a id="rule-db6b1d857b79d"></a> `cutlass_type_conversion`。此处的编译或版本选择条件为 `12080`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/cutlass_type_conversion.h#L22)

<a id="rule-992893077d006"></a> `fp4Op`。此处的编译或版本选择条件为 `12080`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/thop/fp4Op.cpp#L23)

<a id="rule-3da6a6c966bb9"></a> `fp4Op`。此处的编译或版本选择条件为 `12080`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/thop/fp4Op.cpp#L359)

<a id="rule-f37941b8661c6"></a> `prefill`。此处的编译或版本选择条件为 `12080`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L23)

<a id="rule-15280225ae771"></a> `trtllm_allreduce_fusion`。此处的编译或版本选择条件为 `12080`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_allreduce_fusion.cuh#L6)

<a id="rule-c6f6465428754"></a> `trtllm_moe_allreduce_fusion`。此处的编译或版本选择条件为 `12080`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_moe_allreduce_fusion.cuh#L6)

<a id="rule-babd3eed37fc8"></a> `vec_dtypes`。此处的编译或版本选择条件为 `12080`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/vec_dtypes.cuh#L23)

<a id="rule-bfe0fde53846f"></a> `nvrtcc`。此处的编译或版本选择条件为 `12080`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/utils/nvidia/nvrtc/nvrtcc.cpp#L172)

<a id="rule-a8b9558a85822"></a> `rma_proxy`。此处的编译或版本选择条件为 `12080`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/rma/rma_proxy.cc#L54)

<a id="rule-55d860a3bc0ba"></a> `gin_host_gdaki`。此处的编译或版本选择条件为 `12080`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gdaki/gin_host_gdaki.cc#L103)

<a id="rule-467c221d92800"></a> `gin_host_gdaki`。此处的编译或版本选择条件为 `12080`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gdaki/gin_host_gdaki.cc#L141)

<a id="rule-b79ca2ffe828e"></a> `config`。此处的编译或版本选择条件为 `1210`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/config.h#L199)

<a id="rule-400e41934cb25"></a> `config`。此处的编译或版本选择条件为 `1210`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/config.h#L212)

<a id="rule-51fc37af16384"></a> `config`。此处的编译或版本选择条件为 `1210`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/config.h#L199)

<a id="rule-7d702de025061"></a> `config`。此处的编译或版本选择条件为 `1210`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/config.h#L212)

<a id="rule-8f1d8d9ed86be"></a> `reg_reconfig`。此处的编译或版本选择条件为 `12`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/reg_reconfig.h#L41)

<a id="rule-aab0ecd0b5265"></a> `reg_reconfig`。此处的编译或版本选择条件为 `12`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/reg_reconfig.h#L46)

<a id="rule-7904531bc9798"></a> `reg_reconfig`。此处的编译或版本选择条件为 `12`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/reg_reconfig.h#L57)

<a id="rule-41ee4f5253450"></a> `reg_reconfig`。此处的编译或版本选择条件为 `12`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/reg_reconfig.h#L46)

<a id="rule-365d73a432276"></a> `reg_reconfig`。此处的编译或版本选择条件为 `12`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/reg_reconfig.h#L57)

<a id="rule-a741eb426cac9"></a> `CMakeLists`。此处的编译或版本选择条件为 `13.0`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/CMakeLists.txt#L189)

<a id="rule-051cb6551d237"></a> `CMakeLists`。此处的编译或版本选择条件为 `13.0`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/CMakeLists.txt#L198)

<a id="rule-fc01f28696115"></a> `CMakeLists`。此处的编译或版本选择条件为 `13.0`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/CMakeLists.txt#L205)

<a id="rule-2b5d2250cd380"></a> `CMakeLists`。此处的编译或版本选择条件为 `13.0`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/CMakeLists.txt#L769)

<a id="rule-99907dd8ba83b"></a> `CMakeLists`。此处的编译或版本选择条件为 `13.0`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/CMakeLists.txt#L179)

<a id="rule-9a6923f1761ac"></a> `CMakeLists`。此处的编译或版本选择条件为 `13.0`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/CMakeLists.txt#L188)

<a id="rule-91e9914f8ac75"></a> `CMakeLists`。此处的编译或版本选择条件为 `13.0`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/CMakeLists.txt#L195)

<a id="rule-6f6a0fb7ae6f6"></a> `CMakeLists`。此处的编译或版本选择条件为 `13.0`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/CMakeLists.txt#L755)

<a id="rule-06b96377290a2"></a> `CMakeLists`。此处的编译或版本选择条件为 `13.0`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/CMakeLists.txt#L187)

<a id="rule-3a7f24623378e"></a> `CMakeLists`。此处的编译或版本选择条件为 `13.0`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/CMakeLists.txt#L196)

<a id="rule-ffa6be954a868"></a> `CMakeLists`。此处的编译或版本选择条件为 `13.0`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/CMakeLists.txt#L203)

<a id="rule-c350fbfd2f9ef"></a> `CMakeLists`。此处的编译或版本选择条件为 `13.0`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/CMakeLists.txt#L767)

<a id="rule-39bf4d7335dbe"></a> `CMakeLists`。此处的编译或版本选择条件为 `13.0`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/CMakeLists.txt#L190)

<a id="rule-a6be162cf1d61"></a> `CMakeLists`。此处的编译或版本选择条件为 `13.0`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/CMakeLists.txt#L199)

<a id="rule-93b0c3a6cbff8"></a> `CMakeLists`。此处的编译或版本选择条件为 `13.0`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/CMakeLists.txt#L206)

<a id="rule-3be7296e41b77"></a> `CMakeLists`。此处的编译或版本选择条件为 `13.0`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/CMakeLists.txt#L770)

<a id="rule-540419ce18c74"></a> `CMakeLists`。此处的编译或版本选择条件为 `13.0`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/CMakeLists.txt#L189)

<a id="rule-1b9b51a340788"></a> `CMakeLists`。此处的编译或版本选择条件为 `13.0`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/CMakeLists.txt#L198)

<a id="rule-f4e4c1d6f3365"></a> `CMakeLists`。此处的编译或版本选择条件为 `13.0`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/CMakeLists.txt#L205)

<a id="rule-235a85a036787"></a> `CMakeLists`。此处的编译或版本选择条件为 `13.0`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/CMakeLists.txt#L765)

<a id="rule-f5ab67c86f743"></a> `CMakeLists`。此处的编译或版本选择条件为 `13.0`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/CMakeLists.txt#L189)

<a id="rule-e35aa7424fd9e"></a> `CMakeLists`。此处的编译或版本选择条件为 `13.0`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/CMakeLists.txt#L198)

<a id="rule-01824c2b5419b"></a> `CMakeLists`。此处的编译或版本选择条件为 `13.0`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/CMakeLists.txt#L205)

<a id="rule-45ff143272fdd"></a> `CMakeLists`。此处的编译或版本选择条件为 `13.0`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/CMakeLists.txt#L765)

<a id="rule-ea3bffeadb8a7"></a> `customConfigs`。此处的编译或版本选择条件为 `13.0`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/customConfigs.cmake#L70)

<a id="rule-9f31d03cd693f"></a> `customConfigs`。此处的编译或版本选择条件为 `13.0`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/customConfigs.cmake#L70)

<a id="rule-5bcb26f15f2df"></a> `customConfigs`。此处的编译或版本选择条件为 `13.0`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/customConfigs.cmake#L69)

<a id="rule-16dd3f57ee8d5"></a> `uint128`。此处的编译或版本选择条件为 `1920`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/uint128.h#L57)

<a id="rule-4d5979fc04ba3"></a> `uint128`。此处的编译或版本选择条件为 `1920`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/uint128.h#L56)

<a id="rule-d647fc4cb59f4"></a> `uint128`。此处的编译或版本选择条件为 `1920`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/uint128.h#L56)

<a id="rule-e86ac45b80377"></a> `uint128`。此处的编译或版本选择条件为 `1920`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/uint128.h#L56)

<a id="rule-c96ec95e8c719"></a> `CMakeLists`。此处的编译或版本选择条件为 `35, 50, 60, 61, 70, 80, 90`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/CMakeLists.txt#L128)

<a id="rule-1f71a990884b9"></a> `CMakeLists`。此处的编译或版本选择条件为 `35, 50, 60, 61, 70, 80`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/CMakeLists.txt#L126)

<a id="rule-27ebfd02a1b9e"></a> `CMakeLists`。此处的编译或版本选择条件为 `35, 50, 60, 61, 70`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/CMakeLists.txt#L121)

<a id="rule-2be1b461f13bd"></a> `CMakeLists`。此处的编译或版本选择条件为 `35, 50, 60, 61, 70`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/CMakeLists.txt#L123)

<a id="rule-4a3c091b67868"></a> `CMakeLists`。此处的编译或版本选择条件为 `35, 50, 60, 61`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/CMakeLists.txt#L119)

<a id="rule-e4a6ef877642e"></a> `CMakeLists`。此处的编译或版本选择条件为 `50, 60, 61, 70, 80, 90, 100, 110, 120`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/CMakeLists.txt#L137)

<a id="rule-c730e3c9617ee"></a> `CMakeLists`。此处的编译或版本选择条件为 `50, 60, 61, 70, 80, 90, 100, 110, 120`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/CMakeLists.txt#L140)

<a id="rule-c1cd7f37f73d1"></a> `CMakeLists`。此处的编译或版本选择条件为 `50, 60, 61, 70, 80, 90, 100, 120`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/CMakeLists.txt#L134)

<a id="rule-71d75bb064353"></a> `CMakeLists`。此处的编译或版本选择条件为 `50, 60, 61, 70, 80, 90`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/CMakeLists.txt#L132)

<a id="rule-abfc2c9895e61"></a> `copy_red_global`。此处的编译或版本选择条件为 `700, 10`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/arch/copy_red_global.hpp#L40)

<a id="rule-30852a5ba9ee9"></a> `config`。此处的编译或版本选择条件为 `700`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/config.hpp#L73)

<a id="rule-f314b90b0d637"></a> `wmma`。此处的编译或版本选择条件为 `700`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/arch/wmma.h#L41)

<a id="rule-bc2a1b132b608"></a> `device_kernel`。此处的编译或版本选择条件为 `700`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/device_kernel.h#L43)

<a id="rule-4bdaf5c254959"></a> `concurrency_test`。此处的编译或版本选择条件为 `700`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cpp/concurrency_test.cu#L29)

<a id="rule-c4c0aff4b23cc"></a> `config`。此处的编译或版本选择条件为 `700`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/config.hpp#L73)

<a id="rule-cc83c37c7c576"></a> `config`。此处的编译或版本选择条件为 `700`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/config.hpp#L73)

<a id="rule-6eccc4c8ec7d4"></a> `config`。此处的编译或版本选择条件为 `700`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/config.hpp#L73)

<a id="rule-d5f3a6f1a1550"></a> `wmma`。此处的编译或版本选择条件为 `700`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/wmma.h#L41)

<a id="rule-05e34ce40ff44"></a> `wmma`。此处的编译或版本选择条件为 `700`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/wmma.h#L38)

<a id="rule-ce244aabf39cc"></a> `wmma`。此处的编译或版本选择条件为 `700`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/wmma.h#L38)

<a id="rule-6284493da463a"></a> `device_kernel`。此处的编译或版本选择条件为 `700`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/device_kernel.h#L46)

<a id="rule-29cfb916b7469"></a> `device_kernel`。此处的编译或版本选择条件为 `700`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/device_kernel.h#L47)

<a id="rule-39a22bccf1855"></a> `device_kernel`。此处的编译或版本选择条件为 `700`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/device_kernel.h#L47)

<a id="rule-815b0e0c4589b"></a> `common`。此处的编译或版本选择条件为 `700`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/common.cu#L15)

<a id="rule-dc590d1cbb68a"></a> `common`。此处的编译或版本选择条件为 `700`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/common.h#L19)

<a id="rule-bf0128dd15379"></a> `unpack`。此处的编译或版本选择条件为 `700`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/network/unpack/unpack.h#L22)

<a id="rule-6cea9dcd99155"></a> `reduce_scatter_gin`。此处的编译或版本选择条件为 `700`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/symmetric/reduce_scatter_gin.cuh#L141)

<a id="rule-6ba267ff89c6e"></a> `ll_a2a__funcs`。此处的编译或版本选择条件为 `700`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/ll_a2a__funcs.h#L53)

<a id="rule-031c5aef1343c"></a> `ll_a2a__funcs`。此处的编译或版本选择条件为 `700`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/ll_a2a__funcs.h#L82)

<a id="rule-0b812c1595ffa"></a> `ll_a2a__funcs`。此处的编译或版本选择条件为 `700`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/ll_a2a__funcs.h#L109)

<a id="rule-3d04c8647d5a6"></a> `ll_a2a__funcs`。此处的编译或版本选择条件为 `700`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/ll_a2a__funcs.h#L134)

<a id="rule-faea6ae324d5f"></a> `ll_a2a__funcs`。此处的编译或版本选择条件为 `700`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/ll_a2a__funcs.h#L180)

<a id="rule-6126913fd7dcc"></a> `wmma`。此处的编译或版本选择条件为 `720`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/arch/wmma.h#L48)

<a id="rule-ba698e1c88688"></a> `wmma`。此处的编译或版本选择条件为 `720`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/wmma.h#L48)

<a id="rule-6aa7e929f2c07"></a> `wmma`。此处的编译或版本选择条件为 `720`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/wmma.h#L45)

<a id="rule-75b48a33ba700"></a> `wmma`。此处的编译或版本选择条件为 `720`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/wmma.h#L45)

<a id="rule-393478d4da6b8"></a> `wmma`。此处的编译或版本选择条件为 `750`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/arch/wmma.h#L55)

<a id="rule-15165de71ffa6"></a> `wmma`。此处的编译或版本选择条件为 `750`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/wmma.h#L55)

<a id="rule-3bf8c60dad9ec"></a> `wmma`。此处的编译或版本选择条件为 `750`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/wmma.h#L52)

<a id="rule-a0c02ec63eced"></a> `wmma`。此处的编译或版本选择条件为 `750`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/wmma.h#L52)

<a id="rule-634db5b4139a8"></a> `mha`。此处的编译或版本选择条件为 `800, 870, 900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.cu#L109)

<a id="rule-5384f1236c46d"></a> `utils`。此处的编译或版本选择条件为 `800, 870`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/utils.cuh#L52)

[返回PORTABLE 专题](target-selection.md#target-evidence) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-target-evidence-guide.md#category-ad8ee0625)
