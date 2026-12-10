# SM100 · 内核配置如何取值（28）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-169f85021acaf"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L147)

<a id="rule-c144b49360256"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L147)

<a id="rule-04dd2adab3227"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L153)

<a id="rule-1361c4d0ff811"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L153)

<a id="rule-e2f66bbe111b5"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L153)

<a id="rule-74e2fe9c943db"></a> `GemmUniversal`。寄存器项 `AccumRegisterRequirement` 取 `200`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L153)

<a id="rule-abcc1e8253cba"></a> `GemmUniversal`。寄存器项 `AccumRegisterRequirement` 取 `200`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L152)

<a id="rule-d1c5d5431b7a4"></a> `GemmUniversal`。寄存器项 `AccumRegisterRequirement` 取 `200`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L153)

<a id="rule-26332196db88d"></a> `GemmUniversal`。寄存器项 `AccumRegisterRequirement` 取 `200`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L153)

<a id="rule-f46c089e40237"></a> `GemmUniversal`。寄存器项 `AccumRegisterRequirement` 取 `200`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L148)

<a id="rule-143c61411d6a7"></a> `GemmUniversal`。寄存器项 `AccumRegisterRequirement` 取 `200`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L148)

<a id="rule-8dbb780b8d9b5"></a> `GemmUniversal`。寄存器项 `AccumRegisterRequirement` 取 `200`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L148)

<a id="rule-b0f907afa352f"></a> `GemmUniversal`。寄存器项 `AccumRegisterRequirement` 取 `200`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L148)

<a id="rule-e47ed696bd167"></a> `GemmUniversal`。寄存器项 `AccumRegisterRequirement` 取 `232`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L179)

<a id="rule-3d3c670d26f96"></a> `GemmUniversal`。寄存器项 `AccumRegisterRequirement` 取 `232`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L179)

<a id="rule-4e9c5650ddeaf"></a> `GemmUniversal`。寄存器项 `AccumRegisterRequirement` 取 `232`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L179)

<a id="rule-c50f854cdaada"></a> `GemmUniversal`。寄存器项 `AccumRegisterRequirement` 取 `232`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L179)

<a id="rule-d4f146d670cc6"></a> `GemmUniversal`。寄存器项 `AccumRegisterRequirement` 取 `232`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L179)

<a id="rule-b6330498d9405"></a> `GemmUniversal`。寄存器项 `AccumRegisterRequirement` 取 `256`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L196)

<a id="rule-4ad0667c6be2a"></a> `GemmUniversal`。寄存器项 `AccumRegisterRequirement` 取 `256`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L185)

<a id="rule-b8a2084f027b7"></a> `GemmUniversal`。寄存器项 `AccumRegisterRequirement` 取 `256`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L196)

<a id="rule-196a31d4aebea"></a> `GemmUniversal`。寄存器项 `AccumRegisterRequirement` 取 `256`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L196)

<a id="rule-2f67454e8259e"></a> `GemmUniversal`。寄存器项 `AccumRegisterRequirement` 取 `256`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L196)

<a id="rule-0e9d8ac7e342f"></a> `GemmUniversal`。寄存器项 `AccumRegisterRequirement` 取 `256`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L196)

<a id="rule-e1906a254ebb0"></a> `GemmUniversal`。寄存器项 `AccumRegisterRequirement` 取 `256`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L185)

<a id="rule-d697ad1e60b18"></a> `GemmUniversal`。寄存器项 `AccumRegisterRequirement` 取 `256`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L185)

<a id="rule-a11e35df91b67"></a> `GemmUniversal`。寄存器项 `AccumRegisterRequirement` 取 `256`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L185)

<a id="rule-64b1760435c79"></a> `GemmUniversal`。寄存器项 `AccumRegisterRequirement` 取 `CollectiveMainloop::AccumRegisterRequirement`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L154)

<a id="rule-8f13a18a0cbd7"></a> `GemmUniversal`。寄存器项 `AccumRegisterRequirement` 取 `CollectiveMainloop::AccumRegisterRequirement`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L149)

<a id="rule-184a9172347d6"></a> `GemmUniversal`。寄存器项 `AccumRegisterRequirement` 取 `CollectiveMainloop::AccumRegisterRequirement`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L154)

<a id="rule-fdcaa5fc457db"></a> `GemmUniversal`。寄存器项 `AccumRegisterRequirement` 取 `CollectiveMainloop::AccumRegisterRequirement`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L149)

<a id="rule-b88183277f562"></a> `GemmUniversal`。寄存器项 `GenericRegisterRequirement` 取 `136`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L178)

<a id="rule-c7b14bba59819"></a> `GemmUniversal`。寄存器项 `GenericRegisterRequirement` 取 `136`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L178)

<a id="rule-af564e4fd602e"></a> `GemmUniversal`。寄存器项 `GenericRegisterRequirement` 取 `136`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L178)

<a id="rule-7cffcf8190bb6"></a> `GemmUniversal`。寄存器项 `GenericRegisterRequirement` 取 `136`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L178)

<a id="rule-3581ae01f69a4"></a> `GemmUniversal`。寄存器项 `GenericRegisterRequirement` 取 `136`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L178)

<a id="rule-304f92a8932ab"></a> `GemmUniversal`。寄存器项 `GenericRegisterRequirement` 取 `152`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L152)

<a id="rule-9cd3c52fc8c5a"></a> `GemmUniversal`。寄存器项 `GenericRegisterRequirement` 取 `152`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L151)

<a id="rule-56914178bae90"></a> `GemmUniversal`。寄存器项 `GenericRegisterRequirement` 取 `152`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L152)

<a id="rule-1b7c7c4f146d5"></a> `GemmUniversal`。寄存器项 `GenericRegisterRequirement` 取 `152`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L152)

<a id="rule-b80ea4421c316"></a> `GemmUniversal`。寄存器项 `GenericRegisterRequirement` 取 `152`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L147)

<a id="rule-f254e0503aa71"></a> `GemmUniversal`。寄存器项 `GenericRegisterRequirement` 取 `152`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L147)

<a id="rule-a10b57cd440e2"></a> `GemmUniversal`。寄存器项 `GenericRegisterRequirement` 取 `152`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L147)

<a id="rule-86fc1915e7b33"></a> `GemmUniversal`。寄存器项 `GenericRegisterRequirement` 取 `152`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L147)

<a id="rule-39237c565025c"></a> `GemmUniversal`。寄存器项 `GenericRegisterRequirement` 取 `48`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L195)

<a id="rule-3d9eeba79f556"></a> `GemmUniversal`。寄存器项 `GenericRegisterRequirement` 取 `48`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L184)

<a id="rule-32816ade4dc5c"></a> `GemmUniversal`。寄存器项 `GenericRegisterRequirement` 取 `48`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L195)

<a id="rule-fe39fed949fe6"></a> `GemmUniversal`。寄存器项 `GenericRegisterRequirement` 取 `48`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L195)

<a id="rule-3aff5833101e9"></a> `GemmUniversal`。寄存器项 `GenericRegisterRequirement` 取 `48`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L195)

<a id="rule-79e6ec2123a3d"></a> `GemmUniversal`。寄存器项 `GenericRegisterRequirement` 取 `48`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L195)

<a id="rule-917f08a8b0ae8"></a> `GemmUniversal`。寄存器项 `GenericRegisterRequirement` 取 `48`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L184)

<a id="rule-20d596e08e7e6"></a> `GemmUniversal`。寄存器项 `GenericRegisterRequirement` 取 `48`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L184)

<a id="rule-a92aa45ba8ddd"></a> `GemmUniversal`。寄存器项 `GenericRegisterRequirement` 取 `48`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L184)

<a id="rule-2a6cd7738775e"></a> `GemmUniversal`。寄存器项 `GenericRegisterRequirement` 取 `CollectiveMainloop::GenericRegisterRequirement`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L152)

<a id="rule-1d8a474b73042"></a> `GemmUniversal`。寄存器项 `GenericRegisterRequirement` 取 `CollectiveMainloop::GenericRegisterRequirement`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L147)

<a id="rule-307244f7ad66b"></a> `GemmUniversal`。寄存器项 `GenericRegisterRequirement` 取 `CollectiveMainloop::GenericRegisterRequirement`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L152)

<a id="rule-b55eb7a89bfd6"></a> `GemmUniversal`。寄存器项 `GenericRegisterRequirement` 取 `CollectiveMainloop::GenericRegisterRequirement`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L147)

<a id="rule-18aa689bccba1"></a> `GemmUniversal`。寄存器项 `TransformRegisterRequirement` 取 `CollectiveMainloop::TransformRegisterRequirement`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L153)

<a id="rule-55e1b502011c3"></a> `GemmUniversal`。寄存器项 `TransformRegisterRequirement` 取 `CollectiveMainloop::TransformRegisterRequirement`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L148)

<a id="rule-9e5231d68c8b6"></a> `GemmUniversal`。寄存器项 `TransformRegisterRequirement` 取 `CollectiveMainloop::TransformRegisterRequirement`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L153)

<a id="rule-536ffa863a20f"></a> `GemmUniversal`。寄存器项 `TransformRegisterRequirement` 取 `CollectiveMainloop::TransformRegisterRequirement`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L148)

<a id="rule-07b1097de8097"></a> `GemmUniversal`。对齐要求 `MinTensorMapWorkspaceAlignment` 取 `64`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L149)

<a id="rule-fe6549a84cf91"></a> `GemmUniversal`。对齐要求 `MinTensorMapWorkspaceAlignment` 取 `64`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L129)

<a id="rule-21e5b50833182"></a> `GemmUniversal`。对齐要求 `MinTensorMapWorkspaceAlignment` 取 `64`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L149)

<a id="rule-1ac4216fd2906"></a> `GemmUniversal`。对齐要求 `MinTensorMapWorkspaceAlignment` 取 `64`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L149)

<a id="rule-ced1fada638ed"></a> `GemmUniversal`。对齐要求 `MinTensorMapWorkspaceAlignment` 取 `64`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L149)

<a id="rule-1d99105f35cf5"></a> `GemmUniversal`。对齐要求 `MinTensorMapWorkspaceAlignment` 取 `64`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L144)

<a id="rule-9bacd6bdf2e11"></a> `GemmUniversal`。对齐要求 `MinTensorMapWorkspaceAlignment` 取 `64`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L149)

<a id="rule-653838c157472"></a> `GemmUniversal`。对齐要求 `MinTensorMapWorkspaceAlignment` 取 `64`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L129)

<a id="rule-7e54bea353b35"></a> `GemmUniversal`。对齐要求 `MinTensorMapWorkspaceAlignment` 取 `64`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L129)

<a id="rule-8530c569867c8"></a> `GemmUniversal`。对齐要求 `MinTensorMapWorkspaceAlignment` 取 `64`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L129)

<a id="rule-6129229121faa"></a> `GemmUniversal`。对齐要求 `MinTensorMapWorkspaceAlignment` 取 `64`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L129)

<a id="rule-c6b815c0036d7"></a> `GemmUniversal`。屏障 `NumFixupBarriers` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L175)

<a id="rule-65463ae0418ae"></a> `GemmUniversal`。屏障 `NumFixupBarriers` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L148)

<a id="rule-ab2072e1bbcf7"></a> `GemmUniversal`。屏障 `NumFixupBarriers` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L159)

<a id="rule-f4d86e49ac730"></a> `GemmUniversal`。屏障 `NumFixupBarriers` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L133)

<a id="rule-eda760b38c2bc"></a> `GemmUniversal`。屏障 `NumFixupBarriers` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L184)

<a id="rule-9cfd3e143bef0"></a> `GemmUniversal`。屏障 `NumFixupBarriers` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L154)

<a id="rule-a4b961b3eb2d8"></a> `GemmUniversal`。屏障 `NumFixupBarriers` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L141)

<a id="rule-34a10ffdf41d9"></a> `GemmUniversal`。屏障 `NumFixupBarriers` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L139)

<a id="rule-46ea5261fa43b"></a> `GemmUniversal`。屏障 `NumFixupBarriers` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L154)

<a id="rule-253856b858d7e"></a> `GemmUniversal`。屏障 `NumFixupBarriers` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L160)

<a id="rule-6af4045b1cfe7"></a> `GemmUniversal`。屏障 `NumFixupBarriers` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L158)

<a id="rule-4a9813fb804d5"></a> `GemmUniversal`。屏障 `NumFixupBarriers` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L175)

<a id="rule-0975b47ad3c52"></a> `GemmUniversal`。屏障 `NumFixupBarriers` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L175)

<a id="rule-dad96d9f12756"></a> `GemmUniversal`。屏障 `NumFixupBarriers` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L175)

<a id="rule-7e4bc84ed3023"></a> `GemmUniversal`。屏障 `NumFixupBarriers` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L158)

<a id="rule-f68d1bece0ace"></a> `GemmUniversal`。屏障 `NumFixupBarriers` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L175)

<a id="rule-5b232e5902aa4"></a> `GemmUniversal`。屏障 `NumFixupBarriers` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L148)

<a id="rule-57222ad184e15"></a> `GemmUniversal`。屏障 `NumFixupBarriers` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L148)

<a id="rule-57290e009ffb3"></a> `GemmUniversal`。屏障 `NumFixupBarriers` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L147)

<a id="rule-b4ea3caa45caf"></a> `GemmUniversal`。屏障 `NumFixupBarriers` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L148)

<a id="rule-52343b1842408"></a> `GemmUniversal`。屏障 `NumFixupBarriers` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L148)

<a id="rule-75292233e31d4"></a> `GemmUniversal`。屏障 `NumFixupBarriers` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L159)

<a id="rule-ff54989b66b99"></a> `GemmUniversal`。屏障 `NumFixupBarriers` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L159)

<a id="rule-a6529989792ec"></a> `GemmUniversal`。屏障 `NumFixupBarriers` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L159)

<a id="rule-ece083a5287e2"></a> `GemmUniversal`。屏障 `NumFixupBarriers` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L159)

<a id="rule-de9d3618f5fa3"></a> `GemmUniversal`。屏障 `NumFixupBarriers` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L133)

<a id="rule-f6c2ae85d8b7b"></a> `GemmUniversal`。屏障 `NumFixupBarriers` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L133)

<a id="rule-bc4f0459e1f3c"></a> `GemmUniversal`。屏障 `NumFixupBarriers` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L133)

[返回SM100 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-d9935fe34)
