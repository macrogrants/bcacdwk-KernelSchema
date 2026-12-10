# SM90 · 专用类型的来源

固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。

<a id="read-8d26c748579ca1"></a> `Scheduler = cutlass::gemm::KernelTmaWarpSpecializedCooperative`。任务分发或静态调度 `Scheduler` 在此特化采用 `gemm::KernelTmaWarpSpecializedCooperative`。 [prefill_kernel_kda_fwd_sm90.cuh 第 94 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/prefill_kernel_kda_fwd_sm90.cuh#L94)

<a id="read-f8a3a5dd11301b"></a> `WEIGHT_LAYOUT = cutlass::layout::ColumnMajor`。`WEIGHT_LAYOUT` 在编译时由 `cutlass::layout` 的 `ColumnMajor` 决定，当前声明没有再固定布局或元素数。 [group_gemm_sm90.cuh 第 31 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm_sm90.cuh#L31)

<a id="read-614a227c50e554"></a> `WEIGHT_LAYOUT = cutlass::layout::RowMajor`。`WEIGHT_LAYOUT` 在编译时由 `cutlass::layout` 的 `RowMajor` 决定，当前声明没有再固定布局或元素数。 [group_gemm_sm90.cuh 第 34 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm_sm90.cuh#L34)

<a id="read-55e332018c9005"></a> `kStage = 2`。流水级 `kStage` 在此特化采用 `2`。 [smallm_bf16_dim128_static.cu 第 40 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_bf16_dim128_static.cu#L40)

<a id="read-a459ac6bca303d"></a> `kStage = 2`。流水级 `kStage` 在此特化采用 `2`。 [smallm_fp8_qpertoken_perhead_kvpertensor_dim128_dynamic.cu 第 56 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/dynamic/smallm_fp8_qpertoken_perhead_kvpertensor_dim128_dynamic.cu#L56)

<a id="read-bf8b76178c39de"></a> `kStage = 2`。流水级 `kStage` 在此特化采用 `2`。 [smallm_fp8_qkpertoken_perhead_vperhead_dim128_dynamic.cu 第 56 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/dynamic/smallm_fp8_qkpertoken_perhead_vperhead_dim128_dynamic.cu#L56)

<a id="read-97022582911b06"></a> `kStage = 4`。流水级 `kStage` 在此特化采用 `4`。 [smallm_fp8_qpertoken_perhead_kvpertensor_dim128_static.cu 第 57 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_fp8_qpertoken_perhead_kvpertensor_dim128_static.cu#L57)

<a id="read-a16e6f9998bf92"></a> `kStage = 4`。流水级 `kStage` 在此特化采用 `4`。 [smallm_fp8_qkpertoken_perhead_vperhead_dim128_static.cu 第 57 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_fp8_qkpertoken_perhead_vperhead_dim128_static.cu#L57)

[返回SM90 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)
