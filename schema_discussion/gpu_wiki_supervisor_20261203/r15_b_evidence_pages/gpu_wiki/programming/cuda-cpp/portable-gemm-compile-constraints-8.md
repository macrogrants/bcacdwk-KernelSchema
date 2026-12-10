# PORTABLE gemm · 编译时的形状与类型条件（8）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## dist_gemm_base_schedule · `BaseSchedule`

<a id="gate-6bb25ee26e465a6e"></a> 同时满足：（`TP` 必须满足编译期静态形状或布局条件）；（`TP` 必须满足整型条件）；（`rank(TP{})` 必须等于 `1`）；（`depth(TP{})` 必须等于 `0`）。 [cutlass@f3fde583 第 84 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/experimental/distributed/schedules/dist_gemm_base_schedule.hpp#L84)

<a id="gate-8eaf3d7ab072977e"></a> `rank(IterationMappingK_{})` 必须等于 `2`。 [cutlass@e8ecfad7 第 98 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/experimental/distributed/schedules/dist_gemm_base_schedule.hpp#L98)

<a id="gate-04e63a7d1e9ae882"></a> `rank(IterationMappingK_{})` 必须等于 `2`。 [cutlass@f3fde583 第 98 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/experimental/distributed/schedules/dist_gemm_base_schedule.hpp#L98)

<a id="gate-5364f6d488eff6a5"></a> `rank(IterationMappingL_{})` 必须等于 `2`。 [cutlass@e8ecfad7 第 100 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/experimental/distributed/schedules/dist_gemm_base_schedule.hpp#L100)

<a id="gate-e7ca792d69b52e84"></a> `rank(IterationMappingL_{})` 必须等于 `2`。 [cutlass@f3fde583 第 100 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/experimental/distributed/schedules/dist_gemm_base_schedule.hpp#L100)

<a id="gate-77aeeee29d4937ff"></a> `rank(IterationMappingM_{})` 必须等于 `2`。 [cutlass@e8ecfad7 第 94 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/experimental/distributed/schedules/dist_gemm_base_schedule.hpp#L94)

<a id="gate-2ecf9c75c5f6e4d5"></a> `rank(IterationMappingM_{})` 必须等于 `2`。 [cutlass@f3fde583 第 94 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/experimental/distributed/schedules/dist_gemm_base_schedule.hpp#L94)

<a id="gate-b3a62f7b9675b471"></a> `rank(IterationMappingN_{})` 必须等于 `2`。 [cutlass@e8ecfad7 第 96 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/experimental/distributed/schedules/dist_gemm_base_schedule.hpp#L96)

<a id="gate-98670fabc3cb45fa"></a> `rank(IterationMappingN_{})` 必须等于 `2`。 [cutlass@f3fde583 第 96 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/experimental/distributed/schedules/dist_gemm_base_schedule.hpp#L96)

<a id="gate-5e630657b5baebc7"></a> `rank(IterationTiler_{})` 必须等于 `4`。 [cutlass@e8ecfad7 第 89 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/experimental/distributed/schedules/dist_gemm_base_schedule.hpp#L89)

<a id="gate-537210857d2b5b7e"></a> `rank(IterationTiler_{})` 必须等于 `4`。 [cutlass@f3fde583 第 89 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/experimental/distributed/schedules/dist_gemm_base_schedule.hpp#L89)

<a id="gate-db7bca80282904fe"></a> `rank(PeerDeviceMapping_{})` 必须等于 `2`。 [cutlass@e8ecfad7 第 91 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/experimental/distributed/schedules/dist_gemm_base_schedule.hpp#L91)

<a id="gate-d45dd4712b3e4470"></a> `rank(PeerDeviceMapping_{})` 必须等于 `2`。 [cutlass@f3fde583 第 91 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/experimental/distributed/schedules/dist_gemm_base_schedule.hpp#L91)

<a id="gate-3a95bb2caf61992d"></a> `rank(ProcessorTiler_{})` 必须等于 `4`。 [cutlass@e8ecfad7 第 88 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/experimental/distributed/schedules/dist_gemm_base_schedule.hpp#L88)

<a id="gate-0cf043d1855b8534"></a> `rank(ProcessorTiler_{})` 必须等于 `4`。 [cutlass@f3fde583 第 88 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/experimental/distributed/schedules/dist_gemm_base_schedule.hpp#L88)

## dist_gemm_base_schedule · `BaseSchedule::get_device_tiler_a`

<a id="gate-b0b84415958e6213"></a> `NumBuffersA` 必须等于 `0`。 [cutlass@e8ecfad7 第 232 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/experimental/distributed/schedules/dist_gemm_base_schedule.hpp#L232)

<a id="gate-eba48f0e3ee2abe1"></a> `NumBuffersA` 必须等于 `0`。 [cutlass@f3fde583 第 232 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/experimental/distributed/schedules/dist_gemm_base_schedule.hpp#L232)

## dist_gemm_base_schedule · `BaseSchedule::get_device_tiler_b`

<a id="gate-8255684e08934a6b"></a> `NumBuffersB` 必须等于 `0`。 [cutlass@e8ecfad7 第 240 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/experimental/distributed/schedules/dist_gemm_base_schedule.hpp#L240)

<a id="gate-5f64e769976334be"></a> `NumBuffersB` 必须等于 `0`。 [cutlass@f3fde583 第 240 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/experimental/distributed/schedules/dist_gemm_base_schedule.hpp#L240)

## dist_gemm_base_schedule · `BaseSchedule::get_device_tiler_c`

<a id="gate-707af819d753141f"></a> 同时满足：（`NumBuffersC` 必须等于 `0`）；（`NumBuffersD` 必须等于 `0`）。 [cutlass@e8ecfad7 第 248 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/experimental/distributed/schedules/dist_gemm_base_schedule.hpp#L248)

<a id="gate-bccef0dd8a0d20ea"></a> 同时满足：（`NumBuffersC` 必须等于 `0`）；（`NumBuffersD` 必须等于 `0`）。 [cutlass@f3fde583 第 248 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/experimental/distributed/schedules/dist_gemm_base_schedule.hpp#L248)

## dist_gemm_base_schedule · `BaseSchedule::get_device_tiler_d`

<a id="gate-a9963a4350bdc63e"></a> 同时满足：（`NumBuffersC` 必须等于 `0`）；（`NumBuffersD` 必须等于 `0`）。 [cutlass@e8ecfad7 第 256 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/experimental/distributed/schedules/dist_gemm_base_schedule.hpp#L256)

<a id="gate-38384d554be1fdba"></a> 同时满足：（`NumBuffersC` 必须等于 `0`）；（`NumBuffersD` 必须等于 `0`）。 [cutlass@f3fde583 第 256 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/experimental/distributed/schedules/dist_gemm_base_schedule.hpp#L256)

## dist_gemm_base_schedule · `BaseSchedule::get_tensor_A`

<a id="gate-34b4d677081103ce"></a> `original_tensor 的秩` 必须等于 `3`。 [cutlass@e8ecfad7 第 316 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/experimental/distributed/schedules/dist_gemm_base_schedule.hpp#L316)

<a id="gate-6f5e1ef9e01bc5e6"></a> `original_tensor 的秩` 必须等于 `3`。 [cutlass@f3fde583 第 316 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/experimental/distributed/schedules/dist_gemm_base_schedule.hpp#L316)

## dist_gemm_base_schedule · `BaseSchedule::get_tensor_B`

<a id="gate-a14a8fa8b0991c6b"></a> `original_tensor 的秩` 必须等于 `3`。 [cutlass@e8ecfad7 第 343 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/experimental/distributed/schedules/dist_gemm_base_schedule.hpp#L343)

<a id="gate-67b83cd71a15b30c"></a> `original_tensor 的秩` 必须等于 `3`。 [cutlass@f3fde583 第 343 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/experimental/distributed/schedules/dist_gemm_base_schedule.hpp#L343)

## dist_gemm_base_schedule · `BaseSchedule::get_tensor_C`

<a id="gate-701b7e192626f54b"></a> 当 `条件分支 (not BufferedOutput)，前项的 else 分支` 生效时，`RemoteC` 必须为真。 [cutlass@e8ecfad7 第 385 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/experimental/distributed/schedules/dist_gemm_base_schedule.hpp#L385)

<a id="gate-2a39c940eeeb8364"></a> 当 `条件分支 (not BufferedOutput)，前项的 else 分支` 生效时，`RemoteC` 必须为真。 [cutlass@f3fde583 第 385 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/experimental/distributed/schedules/dist_gemm_base_schedule.hpp#L385)

<a id="gate-3fbd257363f99fdb"></a> `original_tensor 的秩` 必须等于 `3`。 [cutlass@e8ecfad7 第 370 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/experimental/distributed/schedules/dist_gemm_base_schedule.hpp#L370)

<a id="gate-931bf8eb5a2d15a6"></a> `original_tensor 的秩` 必须等于 `3`。 [cutlass@f3fde583 第 370 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/experimental/distributed/schedules/dist_gemm_base_schedule.hpp#L370)

## dist_gemm_base_schedule · `BaseSchedule::get_tensor_D`

<a id="gate-2e68124a570b04b2"></a> 当 `条件分支 (not BufferedOutput)，前项的 else 分支` 生效时，`RemoteC` 必须为真。 [cutlass@e8ecfad7 第 415 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/experimental/distributed/schedules/dist_gemm_base_schedule.hpp#L415)

<a id="gate-ff3f4961ddaae449"></a> 当 `条件分支 (not BufferedOutput)，前项的 else 分支` 生效时，`RemoteC` 必须为真。 [cutlass@f3fde583 第 415 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/experimental/distributed/schedules/dist_gemm_base_schedule.hpp#L415)

<a id="gate-f581df7c05f89084"></a> `original_tensor 的秩` 必须等于 `3`。 [cutlass@e8ecfad7 第 400 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/experimental/distributed/schedules/dist_gemm_base_schedule.hpp#L400)

<a id="gate-5862d7687be67e41"></a> `original_tensor 的秩` 必须等于 `3`。 [cutlass@f3fde583 第 400 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/experimental/distributed/schedules/dist_gemm_base_schedule.hpp#L400)

## dist_gemm_kernel_wrapper · `DistributedGemmKernelWrapper`

<a id="gate-cb0f6ae39e47f167"></a> `BaseKernel::ArchTag::kMinComputeCapability` 必须等于 `90`。 [cutlass@df18f5e4 第 85 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/experimental/distributed/kernel/dist_gemm_kernel_wrapper.hpp#L85)

## dq_mma_base · `DqMmaBase`

<a id="gate-44170acfc57561e9"></a> `kWarpGemmIterations` 可被 `kNumKIterationsPerWarpBLoad` 整除。 [flashinfer@0cb2bc9b 第 98 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/dq_mma_base.h#L98)

<a id="gate-571b6b09375191b2"></a> `DequantOp` 必须不同于 `WeightOnlyQuantOp::UNDEFINED`。 [flashinfer@0cb2bc9b 第 68 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/dq_mma_base.h#L68)

## dq_mma_multistage_finegrained · `::copy_scales_and_advance`

<a id="gate-ceee1a2e27e222b1"></a> 以下任选一项：（`RequiresTileInterleave` 必须为假）；（同时满足：（`RequiresTileInterleave` 必须为真）；（`Shape::kK` 必须等于 `LayoutDetailsForB::ThreadblockK`））。 [flashinfer@0cb2bc9b 第 179 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/dq_mma_multistage_finegrained.h#L179)

<a id="gate-b08f919afe6485f3"></a> `Base::SharedStorage::ShapeScale::kColumn` 必须等于 `Shape::kN`。 [flashinfer@0cb2bc9b 第 142 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/dq_mma_multistage_finegrained.h#L142)

<a id="gate-de6cba514238d054"></a> `Base::SharedStorage::ShapeScale::kRow` 必须等于 `Stages`。 [flashinfer@0cb2bc9b 第 141 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/dq_mma_multistage_finegrained.h#L141)

<a id="gate-1cbfe772d2c375d2"></a> `IteratorScale::Shape::kRow` 必须等于 `1`。 [flashinfer@0cb2bc9b 第 243 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/dq_mma_multistage_finegrained.h#L243)

<a id="gate-cd77876bc85d2c27"></a> 当 `条件分支 (iterator_scale.group_size_ == 64)，前项的 else 分支，条件分支 (iterator_scale.group_size_ == 128)，条件分支 (Shape::kK == 128)，前项的 else 分支，条件分支 (Shape::kK == 64)，前项的 else 分支` 生效时，`Shape::kK` 必须等于 `0`。 [flashinfer@0cb2bc9b 第 276 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/dq_mma_multistage_finegrained.h#L276)

## dq_mma_multistage_finegrained · `::operator()`

<a id="gate-2067211111c37726"></a> `ConversionVectorWidth` 必须等于 `FragmentOperandB::kElements`。 [flashinfer@0cb2bc9b 第 560 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/dq_mma_multistage_finegrained.h#L560)

## dq_mma_multistage_finegrained · `Detail::copy_scales_and_advance`

<a id="gate-852918bf97b45c85"></a> `Base::kWarpGemmIterations` 必须大于 `1`。 [flashinfer@0cb2bc9b 第 146 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/dq_mma_multistage_finegrained.h#L146)

## dq_mma_multistage_percol · `::copy_tiles_and_advance`

<a id="gate-024364c5f7b1e950"></a> 以下任选一项：（`RequiresTileInterleave` 必须为假）；（同时满足：（`RequiresTileInterleave` 必须为真）；（`Shape::kK` 必须等于 `LayoutDetailsForB::ThreadblockK`））。 [flashinfer@0cb2bc9b 第 180 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/dq_mma_multistage_percol.h#L180)

## dq_mma_multistage_percol · `::operator()`

<a id="gate-6a0a2868c4ae0d07"></a> `ConversionVectorWidth` 必须等于 `FragmentOperandB::kElements`。 [flashinfer@0cb2bc9b 第 519 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/dq_mma_multistage_percol.h#L519)

## dq_mma_multistage_percol · `Detail::copy_tiles_and_advance`

<a id="gate-98fece2a218a2e12"></a> `Base::kWarpGemmIterations` 必须大于 `1`。 [flashinfer@0cb2bc9b 第 147 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/dq_mma_multistage_percol.h#L147)

## dq_mma_pipelined_finegrained · `::copy_scales_and_advance`

<a id="gate-6714be9e5c557194"></a> 以下任选一项：（`RequiresTileInterleave` 必须为假）；（同时满足：（`RequiresTileInterleave` 必须为真）；（`Shape::kK` 必须等于 `LayoutDetailsForB::ThreadblockK`））。 [flashinfer@0cb2bc9b 第 157 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/dq_mma_pipelined_finegrained.h#L157)

<a id="gate-882df84605980e37"></a> `Base::kStages` 必须等于 `2`。 [flashinfer@0cb2bc9b 第 138 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/dq_mma_pipelined_finegrained.h#L138)

<a id="gate-4ecba19afc67e453"></a> `Base::SharedStorage::ShapeScale::kColumn` 必须等于 `Shape::kN`。 [flashinfer@0cb2bc9b 第 141 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/dq_mma_pipelined_finegrained.h#L141)

<a id="gate-fc75a2246c7f619d"></a> `Base::SharedStorage::ShapeScale::kRow` 必须等于 `Base::kStages`。 [flashinfer@0cb2bc9b 第 140 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/dq_mma_pipelined_finegrained.h#L140)

<a id="gate-d5dfcd57f1ec18d3"></a> 当 `条件分支 (iterator_scale.group_size_ == 64)，前项的 else 分支，条件分支 (iterator_scale.group_size_ == 128)，条件分支 (Shape::kK == 128)，前项的 else 分支，条件分支 (Shape::kK == 64)，前项的 else 分支` 生效时，`Shape::kK` 必须等于 `0`。 [flashinfer@0cb2bc9b 第 269 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/dq_mma_pipelined_finegrained.h#L269)

## dq_mma_pipelined_percol · `::operator()`

<a id="gate-f7078fbd6f09b5a9"></a> 以下任选一项：（`RequiresTileInterleave` 必须为假）；（同时满足：（`RequiresTileInterleave` 必须为真）；（`Shape::kK` 必须等于 `LayoutDetailsForB::ThreadblockK`））。 [flashinfer@0cb2bc9b 第 151 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/dq_mma_pipelined_percol.h#L151)

<a id="gate-1ee2533d6f6c6f50"></a> `Base::kStages` 必须等于 `2`。 [flashinfer@0cb2bc9b 第 138 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/dq_mma_pipelined_percol.h#L138)

## dsv3_router_gemm · `::generic_router_gemm_op`

<a id="gate-e8cea6bd8b757424"></a> `kHiddenDim` 可被 `1024` 整除。 [flashinfer@0cb2bc9b 第 63 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/dsv3_router_gemm.cu#L63)

## dual_gemm · `DualGemm`

<a id="gate-3ef91fde26b4067c"></a> 以下任选一项：（`kSplitKSerial` 必须为假）；（同时满足：（`kStoreD0` 必须为真）；（`kStoreD1` 必须为真））。 [cutlass@e8ecfad7 第 101 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/45_dual_gemm/kernel/dual_gemm.h#L101)

<a id="gate-cf6d3cea3f14f96d"></a> 以下任选一项：（`kSplitKSerial` 必须为假）；（同时满足：（`kStoreD0` 必须为真）；（`kStoreD1` 必须为真））。 [cutlass@f3fde583 第 101 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/45_dual_gemm/kernel/dual_gemm.h#L101)

<a id="gate-64d91be3150300db"></a> `ArchTag::kMinComputeCapability` 最小为 `80`。 [cutlass@e8ecfad7 第 157 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/45_dual_gemm/device/dual_gemm.h#L157)

<a id="gate-ff3117432ecce0e1"></a> `ArchTag::kMinComputeCapability` 最小为 `80`。 [cutlass@f3fde583 第 157 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/45_dual_gemm/device/dual_gemm.h#L157)

<a id="gate-5a7a7bcfd280848c"></a> `kStages` 最小为 `3`。 [cutlass@e8ecfad7 第 158 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/45_dual_gemm/device/dual_gemm.h#L158)

<a id="gate-8b787d5dd5f85736"></a> `kStages` 最小为 `3`。 [cutlass@f3fde583 第 158 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/45_dual_gemm/device/dual_gemm.h#L158)

## dual_mma_base · `DualMmaBase`

<a id="gate-45be3eb6881b62d0"></a> `(kWarpGemmIterations % 2)` 必须等于 `0`。 [cutlass@e8ecfad7 第 112 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/45_dual_gemm/threadblock/dual_mma_base.h#L112)

<a id="gate-afaf9119ebadd11f"></a> `(kWarpGemmIterations % 2)` 必须等于 `0`。 [cutlass@f3fde583 第 112 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/45_dual_gemm/threadblock/dual_mma_base.h#L112)

<a id="gate-799bd1eeefb71104"></a> `kWarpGemmIterations` 必须大于 `1`。 [cutlass@e8ecfad7 第 108 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/45_dual_gemm/threadblock/dual_mma_base.h#L108)

<a id="gate-7855c77fcb64d063"></a> `kWarpGemmIterations` 必须大于 `1`。 [cutlass@f3fde583 第 108 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/45_dual_gemm/threadblock/dual_mma_base.h#L108)

## ell_mma_multistage · `EllMmaMultistage::Detail`

<a id="gate-c8ecff4c30a164af"></a> `Base::kWarpGemmIterations` 必须大于 `1`。 [cute-gemm@37f3a01e 第 137 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/ell_mma_multistage.h#L137)

<a id="gate-650ae4b8ed667134"></a> `Base::kWarpGemmIterations` 必须大于 `1`。 [cutlass@e8ecfad7 第 137 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/ell_mma_multistage.h#L137)

<a id="gate-1f85aa04b328faef"></a> `Base::kWarpGemmIterations` 必须大于 `1`。 [cutlass@f3fde583 第 137 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/ell_mma_multistage.h#L137)

## ell_mma_pipelined · `EllMmaPipelined::operator()`

<a id="gate-b249cd4b4c9b097c"></a> `Base::kStages` 必须等于 `2`。 [cute-gemm@37f3a01e 第 137 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/ell_mma_pipelined.h#L137)

<a id="gate-42541d9a854e065c"></a> `Base::kStages` 必须等于 `2`。 [cutlass@e8ecfad7 第 137 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/ell_mma_pipelined.h#L137)

<a id="gate-dc902c3f853fd88f"></a> `Base::kStages` 必须等于 `2`。 [cutlass@f3fde583 第 137 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/ell_mma_pipelined.h#L137)

## ell_predicated_tile_iterator · `EllPredicatedTileIterator`

<a id="gate-6d155862e99893a0"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cute-gemm@37f3a01e 第 934 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/ell_predicated_tile_iterator.h#L934)

<a id="gate-ce19ee3dfd16c17b"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cute-gemm@37f3a01e 第 1136 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/ell_predicated_tile_iterator.h#L1136)

<a id="gate-91b05627b0574a1b"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@f3fde583 第 934 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/ell_predicated_tile_iterator.h#L934)

<a id="gate-3dec13c8e15cc44d"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@f3fde583 第 1136 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/ell_predicated_tile_iterator.h#L1136)

<a id="gate-0f8b9911e5db56ef"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@df18f5e4 第 934 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/threadblock/ell_predicated_tile_iterator.h#L934)

<a id="gate-51d2bc26e64dec7b"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@df18f5e4 第 1136 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/threadblock/ell_predicated_tile_iterator.h#L1136)

## ell_predicated_tile_iterator · `EllPredicatedTileIterator<Shape_, Element_, layout::ColumnMajor, AdvanceRank, ThreadMap_, AccessSize>`

<a id="gate-13cc21c6025700de"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cute-gemm@37f3a01e 第 480 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/ell_predicated_tile_iterator.h#L480)

<a id="gate-27a3efdca38080fa"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@f3fde583 第 480 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/ell_predicated_tile_iterator.h#L480)

<a id="gate-878b8ba1613c29ba"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@df18f5e4 第 480 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/threadblock/ell_predicated_tile_iterator.h#L480)

## ell_predicated_tile_iterator · `EllPredicatedTileIterator<Shape_, Element_, layout::PitchLinear, AdvanceRank, ThreadMap_, AccessSize>`

<a id="gate-4c46eee5fa042555"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cute-gemm@37f3a01e 第 152 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/ell_predicated_tile_iterator.h#L152)

<a id="gate-2495d57ba2055f48"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@f3fde583 第 152 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/ell_predicated_tile_iterator.h#L152)

<a id="gate-bd1bad0c15c11f8d"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@df18f5e4 第 152 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/threadblock/ell_predicated_tile_iterator.h#L152)

## ell_predicated_tile_iterator · `EllPredicatedTileIterator<Shape_, Element_, layout::RowMajor, AdvanceRank, ThreadMap_, AccessSize>`

<a id="gate-bb8e146231f359bd"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cute-gemm@37f3a01e 第 708 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/ell_predicated_tile_iterator.h#L708)

<a id="gate-9bfaba9c1e05c26d"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@f3fde583 第 708 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/ell_predicated_tile_iterator.h#L708)

<a id="gate-2dcf6df93e195244"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@df18f5e4 第 708 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/threadblock/ell_predicated_tile_iterator.h#L708)

## fast_math · `::Coord<Rank> CoordinateDecomposition`

<a id="gate-69015a63e164c606"></a> `Rank` 必须大于 `0`。 [cute-gemm@37f3a01e 第 615 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/fast_math.h#L615)

<a id="gate-e7ac68ea1891d81b"></a> `Rank` 必须大于 `0`。 [cute-gemm@37f3a01e 第 637 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/fast_math.h#L637)

<a id="gate-88ee0f7159a51aa5"></a> `Rank` 必须大于 `0`。 [cutlass@f3fde583 第 628 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/fast_math.h#L628)

<a id="gate-63ae90cb6f7093f9"></a> `Rank` 必须大于 `0`。 [cutlass@f3fde583 第 650 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/fast_math.h#L650)

<a id="gate-2a1cbda8daa35712"></a> `Rank` 必须大于 `0`。 [cutlass@df18f5e4 第 615 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/fast_math.h#L615)

<a id="gate-9cbf022ccf59451a"></a> `Rank` 必须大于 `0`。 [cutlass@df18f5e4 第 637 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/fast_math.h#L637)

## fast_math · `::Coord<Rank> CoordinateDecompositionLittleEndian`

<a id="gate-24e47d4ff8e0517d"></a> `Rank` 必须大于 `0`。 [cute-gemm@37f3a01e 第 658 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/fast_math.h#L658)

<a id="gate-343890ac5caa1a97"></a> `Rank` 必须大于 `0`。 [cute-gemm@37f3a01e 第 680 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/fast_math.h#L680)

<a id="gate-9386fb5b870c64d9"></a> `Rank` 必须大于 `0`。 [cutlass@f3fde583 第 671 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/fast_math.h#L671)

<a id="gate-cd88261298036e73"></a> `Rank` 必须大于 `0`。 [cutlass@f3fde583 第 693 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/fast_math.h#L693)

<a id="gate-55106ba7247d51dc"></a> `Rank` 必须大于 `0`。 [cutlass@df18f5e4 第 658 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/fast_math.h#L658)

<a id="gate-ec012a232b0d68a7"></a> `Rank` 必须大于 `0`。 [cutlass@df18f5e4 第 680 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/fast_math.h#L680)

## fast_math · `divide_assert`

<a id="gate-aaa1a027c12fdc7b"></a> `Dividend` 可被 `Divisor` 整除。 [cute-gemm@37f3a01e 第 145 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/fast_math.h#L145)

<a id="gate-42f7cbd3c3a985b3"></a> `Dividend` 可被 `Divisor` 整除。 [cutlass@f3fde583 第 140 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/fast_math.h#L140)

<a id="gate-8bf92b185ba55184"></a> `Dividend` 可被 `Divisor` 整除。 [cutlass@df18f5e4 第 141 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/fast_math.h#L141)

## filter_format_transformer · `ConvFilterFormatTransformer`

<a id="gate-d9c943417bd13d15"></a> 同时满足：（`AlignmentBytes` 必须大于 `0`）；（`AlignmentBytes % static_cast<int>(Element 的字节数)` 必须等于 `0`）。 [cutlass@f3fde583 第 72 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/kernel/filter_format_transformer.hpp#L72)

<a id="gate-501135e3ec922e7e"></a> 以下任选一项：（`DstFormat` 必须等于 `FilterFormat::CTRSK`）；（`DstFormat` 必须等于 `FilterFormat::KTRSC`）。 [cutlass@f3fde583 第 71 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/kernel/filter_format_transformer.hpp#L71)

<a id="gate-faa464a88aea6d6c"></a> `SrcFormat` 必须等于 `FilterFormat::CKTRS`。 [cutlass@f3fde583 第 70 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/kernel/filter_format_transformer.hpp#L70)

## float8 · `mx_float8_t`

<a id="gate-6a83ce9870fb7180"></a> 以下任选一项：（`F8Type`、`cutlass::float_e5m2_t` 必须满足“类型相同”）；（`F8Type`、`cutlass::float_e4m3_t` 必须满足“类型相同”）；（`F8Type`、`type_erased_dynamic_float8_t` 必须满足“类型相同”）。 [cutlass@f3fde583 第 1307 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/float8.h#L1307)

<a id="gate-8b0060f16ee23062"></a> 以下任选一项：（`F8Type`、`cutlass::float_e5m2_t` 必须满足“类型相同”）；（`F8Type`、`cutlass::float_e4m3_t` 必须满足“类型相同”）；（`F8Type`、`type_erased_dynamic_float8_t` 必须满足“类型相同”）。 [cutlass@df18f5e4 第 1300 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/float8.h#L1300)

## float_subbyte · `mx_float4_t`

<a id="gate-9196165f6f68936b"></a> 以下任选一项：（`F4Type`、`cutlass::float_e2m1_t` 必须满足“类型相同”）；（`F4Type`、`type_erased_dynamic_float4_t` 必须满足“类型相同”）。 [cutlass@f3fde583 第 496 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/float_subbyte.h#L496)

<a id="gate-ff2253bc3178141f"></a> 以下任选一项：（`F4Type`、`cutlass::float_e2m1_t` 必须满足“类型相同”）；（`F4Type`、`type_erased_dynamic_float4_t` 必须满足“类型相同”）。 [cutlass@df18f5e4 第 487 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/float_subbyte.h#L487)

## float_subbyte · `mx_float6_t`

<a id="gate-5b57a905c614c69e"></a> 以下任选一项：（`F6Type`、`cutlass::float_e2m3_t` 必须满足“类型相同”）；（`F6Type`、`cutlass::float_e3m2_t` 必须满足“类型相同”）；（`F6Type`、`type_erased_dynamic_float6_t` 必须满足“类型相同”）。 [cutlass@f3fde583 第 483 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/float_subbyte.h#L483)

[返回PORTABLE gemm 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
