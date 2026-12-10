# PORTABLE · 内核配置如何取值（84）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-c0ebf65e3a988"></a> `KernelSparseTmaWarpSpecializedSm100`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L518)

<a id="rule-87095773085b6"></a> `KernelTmaWarpSpecializedBlockScaledSm100`。流水级数 `AccumulatorPipelineStageCount` 取 `AccumulatorPipelineStageCount_`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L473)

<a id="rule-9e947f0460a42"></a> `KernelTmaWarpSpecializedBlockScaledSm100`。流水级数 `AccumulatorPipelineStageCount` 取 `AccumulatorPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L473)

<a id="rule-e5455595b08a2"></a> `KernelTmaWarpSpecializedBlockScaledSm100`。流水级数 `AccumulatorPipelineStageCount` 取 `AccumulatorPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/dispatch_policy.hpp#L473)

<a id="rule-8a65d7e2a8e0b"></a> `KernelTmaWarpSpecializedBlockScaledSm100`。流水级数 `AccumulatorPipelineStageCount` 取 `AccumulatorPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L473)

<a id="rule-856f1d7c229aa"></a> `KernelTmaWarpSpecializedBlockScaledSm100`。流水级数 `AccumulatorPipelineStageCount` 取 `AccumulatorPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/dispatch_policy.hpp#L473)

<a id="rule-124f305020862"></a> `KernelTmaWarpSpecializedBlockScaledSm100`。流水级数 `AccumulatorPipelineStageCount` 取 `AccumulatorPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L473)

<a id="rule-61aa0b416f9e6"></a> `KernelTmaWarpSpecializedBlockScaledSm100`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L472)

<a id="rule-9f896d6cbedf9"></a> `KernelTmaWarpSpecializedBlockScaledSm100`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L472)

<a id="rule-d3cd3e6588741"></a> `KernelTmaWarpSpecializedBlockScaledSm100`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/dispatch_policy.hpp#L472)

<a id="rule-9122c308fdef2"></a> `KernelTmaWarpSpecializedBlockScaledSm100`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L472)

<a id="rule-f18a07c3b6feb"></a> `KernelTmaWarpSpecializedBlockScaledSm100`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/dispatch_policy.hpp#L472)

<a id="rule-91a254b194011"></a> `KernelTmaWarpSpecializedBlockScaledSm100`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L472)

<a id="rule-5809aee8c1246"></a> `KernelTmaWarpSpecializedBlockScaledSm103`。流水级数 `AccumulatorPipelineStageCount` 取 `AccumulatorPipelineStageCount_`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L500)

<a id="rule-dc1427f82dc0b"></a> `KernelTmaWarpSpecializedBlockScaledSm103`。流水级数 `AccumulatorPipelineStageCount` 取 `AccumulatorPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L500)

<a id="rule-d0e0e68ac6244"></a> `KernelTmaWarpSpecializedBlockScaledSm103`。流水级数 `AccumulatorPipelineStageCount` 取 `AccumulatorPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/dispatch_policy.hpp#L500)

<a id="rule-4df147d35d928"></a> `KernelTmaWarpSpecializedBlockScaledSm103`。流水级数 `AccumulatorPipelineStageCount` 取 `AccumulatorPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L500)

<a id="rule-0ec50ffbd996b"></a> `KernelTmaWarpSpecializedBlockScaledSm103`。流水级数 `AccumulatorPipelineStageCount` 取 `AccumulatorPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/dispatch_policy.hpp#L500)

<a id="rule-56ac39a48eb93"></a> `KernelTmaWarpSpecializedBlockScaledSm103`。流水级数 `AccumulatorPipelineStageCount` 取 `AccumulatorPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L500)

<a id="rule-a3cf9529cce73"></a> `KernelTmaWarpSpecializedBlockScaledSm103`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L499)

<a id="rule-08fa88fb72a61"></a> `KernelTmaWarpSpecializedBlockScaledSm103`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L499)

<a id="rule-c9b6631509448"></a> `KernelTmaWarpSpecializedBlockScaledSm103`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/dispatch_policy.hpp#L499)

<a id="rule-ea001294a9cb6"></a> `KernelTmaWarpSpecializedBlockScaledSm103`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L499)

<a id="rule-e6ed164f4c00f"></a> `KernelTmaWarpSpecializedBlockScaledSm103`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/dispatch_policy.hpp#L499)

<a id="rule-3377b45831a5b"></a> `KernelTmaWarpSpecializedBlockScaledSm103`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L499)

<a id="rule-6aa667ec28221"></a> `KernelTmaWarpSpecializedCooperative`。流水级数 `SchedulerPipelineStageCount` 取 `0`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L123)

<a id="rule-1f2feb46f8b9e"></a> `KernelTmaWarpSpecializedCooperative`。流水级数 `SchedulerPipelineStageCount` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L123)

<a id="rule-39c29be5beacb"></a> `KernelTmaWarpSpecializedCooperative`。流水级数 `SchedulerPipelineStageCount` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/dispatch_policy.hpp#L123)

<a id="rule-d864bce427623"></a> `KernelTmaWarpSpecializedCooperative`。流水级数 `SchedulerPipelineStageCount` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L123)

<a id="rule-1ee961779b97c"></a> `KernelTmaWarpSpecializedCooperative`。流水级数 `SchedulerPipelineStageCount` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/dispatch_policy.hpp#L123)

<a id="rule-386e01c455ada"></a> `KernelTmaWarpSpecializedCooperative`。流水级数 `SchedulerPipelineStageCount` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L123)

<a id="rule-a6832132b0152"></a> `KernelTmaWarpSpecializedCooperativeBlockScaledSm120`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L597)

<a id="rule-cd1a9707adce2"></a> `KernelTmaWarpSpecializedCooperativeBlockScaledSm120`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L597)

<a id="rule-c1e4a4d22adbc"></a> `KernelTmaWarpSpecializedCooperativeBlockScaledSm120`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/dispatch_policy.hpp#L597)

<a id="rule-0385046978e40"></a> `KernelTmaWarpSpecializedCooperativeBlockScaledSm120`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L597)

<a id="rule-fa08549da50d2"></a> `KernelTmaWarpSpecializedCooperativeBlockScaledSm120`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/dispatch_policy.hpp#L597)

<a id="rule-fb9e3fed7eabe"></a> `KernelTmaWarpSpecializedCooperativeBlockScaledSm120`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L597)

<a id="rule-c21dab270769c"></a> `KernelTmaWarpSpecializedCooperativeBlockwiseScalingSm120`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L642)

<a id="rule-ea55b4c1d58a4"></a> `KernelTmaWarpSpecializedCooperativeBlockwiseScalingSm120`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L642)

<a id="rule-24cd94f0ae4dd"></a> `KernelTmaWarpSpecializedCooperativeBlockwiseScalingSm120`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/dispatch_policy.hpp#L642)

<a id="rule-0dfbcee2e44ec"></a> `KernelTmaWarpSpecializedCooperativeBlockwiseScalingSm120`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L642)

<a id="rule-0c5549cab9ed3"></a> `KernelTmaWarpSpecializedCooperativeBlockwiseScalingSm120`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/dispatch_policy.hpp#L642)

<a id="rule-4ccb6f913fc0b"></a> `KernelTmaWarpSpecializedCooperativeBlockwiseScalingSm120`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L642)

<a id="rule-4107795a56c61"></a> `KernelTmaWarpSpecializedCooperativeSm120`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L586)

<a id="rule-ac536556de762"></a> `KernelTmaWarpSpecializedCooperativeSm120`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L586)

<a id="rule-2d82747087240"></a> `KernelTmaWarpSpecializedCooperativeSm120`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/dispatch_policy.hpp#L586)

<a id="rule-b2ae570bb5ea0"></a> `KernelTmaWarpSpecializedCooperativeSm120`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L586)

<a id="rule-840427b556641"></a> `KernelTmaWarpSpecializedCooperativeSm120`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/dispatch_policy.hpp#L586)

<a id="rule-2115f6b0304e0"></a> `KernelTmaWarpSpecializedCooperativeSm120`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L586)

<a id="rule-5a0fab90fef1c"></a> `KernelTmaWarpSpecializedCooperativeSparseBlockScaledSm120`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L635)

<a id="rule-72d9e7b1ceab4"></a> `KernelTmaWarpSpecializedCooperativeSparseBlockScaledSm120`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L635)

<a id="rule-2dd4017d8a3a9"></a> `KernelTmaWarpSpecializedCooperativeSparseBlockScaledSm120`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/dispatch_policy.hpp#L635)

<a id="rule-935aab71825c6"></a> `KernelTmaWarpSpecializedCooperativeSparseBlockScaledSm120`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L635)

<a id="rule-a2382a74d19ed"></a> `KernelTmaWarpSpecializedCooperativeSparseBlockScaledSm120`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/dispatch_policy.hpp#L635)

<a id="rule-dbe99bd7a1b0a"></a> `KernelTmaWarpSpecializedCooperativeSparseBlockScaledSm120`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L635)

<a id="rule-262b4bb09986b"></a> `KernelTmaWarpSpecializedCooperativeSparseSm120`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L629)

<a id="rule-4210df11c657c"></a> `KernelTmaWarpSpecializedCooperativeSparseSm120`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L629)

<a id="rule-d83b7b159e212"></a> `KernelTmaWarpSpecializedCooperativeSparseSm120`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/dispatch_policy.hpp#L629)

<a id="rule-83a13020aa606"></a> `KernelTmaWarpSpecializedCooperativeSparseSm120`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L629)

<a id="rule-72dc6371b2e67"></a> `KernelTmaWarpSpecializedCooperativeSparseSm120`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/dispatch_policy.hpp#L629)

<a id="rule-262e158c241fa"></a> `KernelTmaWarpSpecializedCooperativeSparseSm120`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L629)

<a id="rule-a261255a7243c"></a> `KernelTmaWarpSpecializedInputTransformSm100`。流水级数 `AccumulatorPipelineStageCount` 取 `AccumulatorPipelineStageCount_`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L539)

<a id="rule-e298a8fe09ed5"></a> `KernelTmaWarpSpecializedInputTransformSm100`。流水级数 `AccumulatorPipelineStageCount` 取 `AccumulatorPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L539)

<a id="rule-ac36f7a0751fd"></a> `KernelTmaWarpSpecializedInputTransformSm100`。流水级数 `AccumulatorPipelineStageCount` 取 `AccumulatorPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/dispatch_policy.hpp#L539)

<a id="rule-5cee9d4cb45b6"></a> `KernelTmaWarpSpecializedInputTransformSm100`。流水级数 `AccumulatorPipelineStageCount` 取 `AccumulatorPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L539)

<a id="rule-2c1a0bf88e5b2"></a> `KernelTmaWarpSpecializedInputTransformSm100`。流水级数 `AccumulatorPipelineStageCount` 取 `AccumulatorPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/dispatch_policy.hpp#L539)

<a id="rule-e34280bb90082"></a> `KernelTmaWarpSpecializedInputTransformSm100`。流水级数 `AccumulatorPipelineStageCount` 取 `AccumulatorPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L539)

<a id="rule-ecc037f2fcc9a"></a> `KernelTmaWarpSpecializedInputTransformSm100`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L538)

<a id="rule-3b378a309a2c0"></a> `KernelTmaWarpSpecializedInputTransformSm100`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L538)

<a id="rule-fe7c51ddfb29d"></a> `KernelTmaWarpSpecializedInputTransformSm100`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/dispatch_policy.hpp#L538)

<a id="rule-bc66157e89fa3"></a> `KernelTmaWarpSpecializedInputTransformSm100`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L538)

<a id="rule-15a6fc15ca019"></a> `KernelTmaWarpSpecializedInputTransformSm100`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/dispatch_policy.hpp#L538)

<a id="rule-36f68f8d481d3"></a> `KernelTmaWarpSpecializedInputTransformSm100`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L538)

<a id="rule-9093c854bd204"></a> `KernelTmaWarpSpecializedMixedInputTransformSm100`。流水级数 `AccumulatorPipelineStageCount` 取 `AccumulatorPipelineStageCount_`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L549)

<a id="rule-08e4c6fa83ce8"></a> `KernelTmaWarpSpecializedMixedInputTransformSm100`。流水级数 `AccumulatorPipelineStageCount` 取 `AccumulatorPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L549)

<a id="rule-d0aef73291e99"></a> `KernelTmaWarpSpecializedMixedInputTransformSm100`。流水级数 `AccumulatorPipelineStageCount` 取 `AccumulatorPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/dispatch_policy.hpp#L549)

<a id="rule-4937ef133fd68"></a> `KernelTmaWarpSpecializedMixedInputTransformSm100`。流水级数 `AccumulatorPipelineStageCount` 取 `AccumulatorPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L549)

<a id="rule-41f9c54ab8e62"></a> `KernelTmaWarpSpecializedMixedInputTransformSm100`。流水级数 `AccumulatorPipelineStageCount` 取 `AccumulatorPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/dispatch_policy.hpp#L549)

<a id="rule-520bd72742070"></a> `KernelTmaWarpSpecializedMixedInputTransformSm100`。流水级数 `AccumulatorPipelineStageCount` 取 `AccumulatorPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L549)

<a id="rule-c13e00d5e0333"></a> `KernelTmaWarpSpecializedMixedInputTransformSm100`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L548)

<a id="rule-37167fc0203ba"></a> `KernelTmaWarpSpecializedMixedInputTransformSm100`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L548)

<a id="rule-98338a90552af"></a> `KernelTmaWarpSpecializedMixedInputTransformSm100`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/dispatch_policy.hpp#L548)

<a id="rule-15862bd6f0e9a"></a> `KernelTmaWarpSpecializedMixedInputTransformSm100`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L548)

<a id="rule-dc48de864363e"></a> `KernelTmaWarpSpecializedMixedInputTransformSm100`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/dispatch_policy.hpp#L548)

<a id="rule-d879b9db767a6"></a> `KernelTmaWarpSpecializedMixedInputTransformSm100`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L548)

<a id="rule-64155e37782c3"></a> `KernelTmaWarpSpecializedMmaTransformSm100`。流水级数 `AccumulatorPipelineStageCount` 取 `AccumulatorPipelineStageCount_`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L482)

<a id="rule-44bec4d9a20cf"></a> `KernelTmaWarpSpecializedMmaTransformSm100`。流水级数 `AccumulatorPipelineStageCount` 取 `AccumulatorPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L482)

<a id="rule-d91c366e1a58a"></a> `KernelTmaWarpSpecializedMmaTransformSm100`。流水级数 `AccumulatorPipelineStageCount` 取 `AccumulatorPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/dispatch_policy.hpp#L482)

<a id="rule-292f72edba695"></a> `KernelTmaWarpSpecializedMmaTransformSm100`。流水级数 `AccumulatorPipelineStageCount` 取 `AccumulatorPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L482)

<a id="rule-08a86a7b83cac"></a> `KernelTmaWarpSpecializedMmaTransformSm100`。流水级数 `AccumulatorPipelineStageCount` 取 `AccumulatorPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/dispatch_policy.hpp#L482)

<a id="rule-d066dbc7af5f2"></a> `KernelTmaWarpSpecializedMmaTransformSm100`。流水级数 `AccumulatorPipelineStageCount` 取 `AccumulatorPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L482)

<a id="rule-bdfe1e7a4c7eb"></a> `KernelTmaWarpSpecializedMmaTransformSm100`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L481)

<a id="rule-0fba7b65b7ee0"></a> `KernelTmaWarpSpecializedMmaTransformSm100`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L481)

<a id="rule-61acce8c6023b"></a> `KernelTmaWarpSpecializedMmaTransformSm100`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/dispatch_policy.hpp#L481)

<a id="rule-2c02b60b9c3b4"></a> `KernelTmaWarpSpecializedMmaTransformSm100`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L481)

<a id="rule-30ee1253feb38"></a> `KernelTmaWarpSpecializedMmaTransformSm100`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/dispatch_policy.hpp#L481)

<a id="rule-02e17f5db875d"></a> `KernelTmaWarpSpecializedMmaTransformSm100`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L481)

<a id="rule-6f63674849ed7"></a> `KernelTmaWarpSpecializedPingpong`。流水级数 `SchedulerPipelineStageCount` 取 `0`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L120)

<a id="rule-0684c67243cbc"></a> `KernelTmaWarpSpecializedPingpong`。流水级数 `SchedulerPipelineStageCount` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L120)

<a id="rule-56ace8c13e511"></a> `KernelTmaWarpSpecializedPingpong`。流水级数 `SchedulerPipelineStageCount` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/dispatch_policy.hpp#L120)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
