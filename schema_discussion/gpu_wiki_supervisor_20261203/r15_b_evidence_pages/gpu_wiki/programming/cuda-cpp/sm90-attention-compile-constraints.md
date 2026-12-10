# SM90 attention · 编译时的形状与类型条件

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## flash_bwd_kernel_sm90 · `FlashAttnBwdSm90`

<a id="gate-5e140e33fc19595f"></a> `ArchTag::kMinComputeCapability` 最小为 `90`。 [flash-attention@6f644f9e 第 51 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_kernel_sm90.h#L51)

<a id="gate-fa90270cfb0b2f06"></a> `CollectiveMainloop_::Varlen` 必须等于 `CollectiveEpilogue_::Varlen`。 [flash-attention@6f644f9e 第 32 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_kernel_sm90.h#L32)

<a id="gate-ecbfd0e6bfafc97b"></a> 以下任选一项：（`NumMmaWarpGroups` 必须等于 `2`）；（`NumMmaWarpGroups` 必须等于 `3`）。 [flash-attention@6f644f9e 第 61 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_kernel_sm90.h#L61)

## flash_fwd_kernel_sm90 · `FlashAttnFwdSm90`

<a id="gate-f6d2b55ca888d16d"></a> `ArchTag::kMinComputeCapability` 最小为 `90`。 [flash-attention@6f644f9e 第 68 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_kernel_sm90.h#L68)

<a id="gate-4e426ee510640a52"></a> `CollectiveMainloop::LargeHeadDimV` 必须等于 `CollectiveEpilogue::LargeHeadDimV`。 [flash-attention@6f644f9e 第 52 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_kernel_sm90.h#L52)

<a id="gate-68be6f8e0259bb43"></a> `CollectiveMainloop::Varlen` 必须等于 `CollectiveEpilogue::Varlen`。 [flash-attention@6f644f9e 第 37 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_kernel_sm90.h#L37)

<a id="gate-2c6e148eb8255703"></a> 以下任选一项：（`NumMmaWarpGroups` 必须等于 `1`）；（`NumMmaWarpGroups` 必须等于 `2`）；（`NumMmaWarpGroups` 必须等于 `3`）。 [flash-attention@6f644f9e 第 78 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_kernel_sm90.h#L78)

## flash_fwd_kernel_sm90 · `FlashAttnFwdSm90::operator()`

<a id="gate-091c2bdaf9d27a90"></a> 当 `条件分支 (!Transpose_V)` 生效时，`PipelineParamsK`、`PipelineParamsV` 必须满足“类型相同”。 [flash-attention@6f644f9e 第 251 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_kernel_sm90.h#L251)

<a id="gate-85ad58c79ccc6273"></a> `PipelineParamsK`、`PipelineParamsVt` 必须满足“类型相同”。 [flash-attention@6f644f9e 第 232 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_kernel_sm90.h#L232)

## prefill_sm90 · `::BatchFP8PrefillWithPagedKVCacheDispatched`

<a id="gate-dcfadf7c24527198"></a> 当 `编译分支 FLASHINFER_ATTENTION_HOPPER_FP8_PREFILL_SM90_CUH_` 生效时，以下任选一项：（`HEAD_DIM` 必须等于 `64`）；（`HEAD_DIM` 必须等于 `128`）；（`HEAD_DIM` 必须等于 `256`）。 [flashinfer@0cb2bc9b 第 438 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/prefill_sm90.cuh#L438)

## prefill_sm90 · `::BatchFP8PrefillWithRaggedKVCacheDispatched`

<a id="gate-7811b84cb666d763"></a> 当 `编译分支 FLASHINFER_ATTENTION_HOPPER_FP8_PREFILL_SM90_CUH_` 生效时，以下任选一项：（`HEAD_DIM` 必须等于 `64`）；（`HEAD_DIM` 必须等于 `128`）；（`HEAD_DIM` 必须等于 `256`）。 [flashinfer@0cb2bc9b 第 558 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/prefill_sm90.cuh#L558)

## prefill_sm90 · `::BatchPrefillWithPagedKVCacheDispatched`

<a id="gate-602e2e2d20651116"></a> 当 `编译分支 FLASHINFER_ATTENTION_HOPPER_PREFILL_SM90_CUH_` 生效时，以下任选一项：（`HEAD_DIM_VO` 必须等于 `64`）；（`HEAD_DIM_VO` 必须等于 `128`）；（`HEAD_DIM_VO` 必须等于 `256`）。 [flashinfer@0cb2bc9b 第 572 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/prefill_sm90.cuh#L572)

## prefill_sm90 · `::BatchPrefillWithRaggedKVCacheDispatched`

<a id="gate-df369b3e6a60c9c3"></a> 当 `编译分支 FLASHINFER_ATTENTION_HOPPER_PREFILL_SM90_CUH_` 生效时，以下任选一项：（`HEAD_DIM_VO` 必须等于 `64`）；（`HEAD_DIM_VO` 必须等于 `128`）；（`HEAD_DIM_VO` 必须等于 `256`）。 [flashinfer@0cb2bc9b 第 551 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/prefill_sm90.cuh#L551)

## prefill_sm90 · `::SingleFP8PrefillWithKVCacheDispatched`

<a id="gate-d557bcac94224e90"></a> 当 `编译分支 FLASHINFER_ATTENTION_HOPPER_FP8_PREFILL_SM90_CUH_` 生效时，以下任选一项：（`HEAD_DIM` 必须等于 `64`）；（`HEAD_DIM` 必须等于 `128`）；（`HEAD_DIM` 必须等于 `256`）。 [flashinfer@0cb2bc9b 第 396 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/prefill_sm90.cuh#L396)

<a id="gate-f0f321f165af1837"></a> 当 `编译分支 FLASHINFER_ATTENTION_HOPPER_FP8_PREFILL_SM90_CUH_` 生效时，`cutlass::sizeof_bits_v<typename Params::DTypeKV>` 必须等于 `8`。 [flashinfer@0cb2bc9b 第 395 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/prefill_sm90.cuh#L395)

<a id="gate-6df1524a2e35317e"></a> 当 `编译分支 FLASHINFER_ATTENTION_HOPPER_FP8_PREFILL_SM90_CUH_` 生效时，`cutlass::sizeof_bits_v<typename Params::DTypeQ>` 必须等于 `8`。 [flashinfer@0cb2bc9b 第 394 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/prefill_sm90.cuh#L394)

## prefill_sm90 · `::SinglePrefillWithKVCacheDispatched`

<a id="gate-1dab1f36cefea2c9"></a> 当 `编译分支 FLASHINFER_ATTENTION_HOPPER_PREFILL_SM90_CUH_` 生效时，以下任选一项：（`HEAD_DIM_VO` 必须等于 `64`）；（`HEAD_DIM_VO` 必须等于 `128`）；（`HEAD_DIM_VO` 必须等于 `256`）。 [flashinfer@0cb2bc9b 第 530 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/prefill_sm90.cuh#L530)

## prefill_sm90 · `::getCTATileSize`

<a id="gate-40b698337ae716be"></a> 当 `编译分支 FLASHINFER_ATTENTION_HOPPER_PREFILL_SM90_CUH_，条件分支 (HEAD_DIM_QK == HEAD_DIM_VO)，前项的 else 分支` 生效时，同时满足：（`HEAD_DIM_QK` 必须等于 `192`）；（`HEAD_DIM_VO` 必须等于 `128`）。 [flashinfer@0cb2bc9b 第 522 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/prefill_sm90.cuh#L522)

## sm90_pipeline · `PipelineTmaAsync`

<a id="gate-8dc1cdb6c4153b65"></a> 以下任选一项：（`InitBarriers`、`cute::true_type` 必须满足“类型相同”）；（`InitBarriers`、`cute::false_type` 必须满足“类型相同”）。 [cutlass@71275920 第 337 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/pipeline/sm90_pipeline.hpp#L337)

<a id="gate-e9013b7bd4eb2301"></a> 以下任选一项：（`InitMasks`、`cute::true_type` 必须满足“类型相同”）；（`InitMasks`、`cute::false_type` 必须满足“类型相同”）。 [cutlass@71275920 第 338 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/pipeline/sm90_pipeline.hpp#L338)

## sm90_pipeline · `PipelineTmaStore`

<a id="gate-0c7bbb297d441b64"></a> `Stages_` 必须大于 `0`。 [cutlass@71275920 第 658 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/pipeline/sm90_pipeline.hpp#L658)

<a id="gate-0e1beec4bd21dd9d"></a> `UnacquiredStages_` 最小为 `0`。 [cutlass@71275920 第 659 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/pipeline/sm90_pipeline.hpp#L659)

## sm90_pipeline · `ThisTemplateParameterExistsOnlyForDependentFalse`

<a id="gate-c23ba9d1ab3bcb3c"></a> 进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@71275920 第 733 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/pipeline/sm90_pipeline.hpp#L733)

## sm90_pipeline · `ThreadCategory`

<a id="gate-0683ad21bdbdb6c2"></a> 以下任选一项：（`InitBarriers`、`cute::true_type` 必须满足“类型相同”）；（`InitBarriers`、`cute::false_type` 必须满足“类型相同”）。 [cutlass@71275920 第 827 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/pipeline/sm90_pipeline.hpp#L827)

<a id="gate-4758c7655dc68db5"></a> 以下任选一项：（`InitBarriers`、`cute::true_type` 必须满足“类型相同”）；（`InitBarriers`、`cute::false_type` 必须满足“类型相同”）。 [cutlass@71275920 第 1067 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/pipeline/sm90_pipeline.hpp#L1067)

## sm90_pipeline_no_cluster · `PipelineTmaAsyncNoCluster`

<a id="gate-e3b7bf8c9fc2a1da"></a> 以下任选一项：（`InitBarriers`、`cute::true_type` 必须满足“类型相同”）；（`InitBarriers`、`cute::false_type` 必须满足“类型相同”）。 [flash-attention@6f644f9e 第 60 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/sm90_pipeline_no_cluster.hpp#L60)

<a id="gate-f5e83c32b4fc099d"></a> 以下任选一项：（`InitMasks`、`cute::true_type` 必须满足“类型相同”）；（`InitMasks`、`cute::false_type` 必须满足“类型相同”）。 [flash-attention@6f644f9e 第 61 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/sm90_pipeline_no_cluster.hpp#L61)

## smallm_fp8_qkpertoken_perhead_vperhead_dim128_static · `::launch_smallm_fp8_qkpertoken_perhead_vperhead_dim128_static_splitk_kernel`

<a id="gate-4aaf5a9a99cb37a3"></a> `kStage` 可被 `kWarpGroupN` 整除。 [hpc-ops@383b07ad 第 60 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_fp8_qkpertoken_perhead_vperhead_dim128_static.cu#L60)

## smallm_fp8_qpertoken_perhead_kvpertensor_dim128_static · `::launch_smallm_fp8_qpertoken_perhead_kvpertensor_dim128_static_splitk_kernel`

<a id="gate-1998ec00be95f1db"></a> `kStage` 可被 `kWarpGroupN` 整除。 [hpc-ops@383b07ad 第 60 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_fp8_qpertoken_perhead_kvpertensor_dim128_static.cu#L60)

[返回SM90 attention 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-8315e9053)
