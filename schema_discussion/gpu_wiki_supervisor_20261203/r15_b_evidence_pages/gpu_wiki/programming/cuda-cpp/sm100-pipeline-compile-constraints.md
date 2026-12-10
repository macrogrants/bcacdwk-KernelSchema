# SM100 pipeline · 编译时的形状与类型条件

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## pipeline_mla · `PipelineTmaAsyncMla`

<a id="gate-ad12490ac16c5a2a"></a> 以下任选一项：（`InitBarriers`、`cute::true_type` 必须满足“类型相同”）；（`InitBarriers`、`cute::false_type` 必须满足“类型相同”）。 [FlashMLA@9241ae3e 第 141 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/common/pipeline_mla.hpp#L141)

<a id="gate-641f1cc8918a4e8e"></a> 以下任选一项：（`InitBarriers`、`cute::true_type` 必须满足“类型相同”）；（`InitBarriers`、`cute::false_type` 必须满足“类型相同”）。 [FlashMLA@9241ae3e 第 159 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/common/pipeline_mla.hpp#L159)

<a id="gate-f24bb01c67b80644"></a> 以下任选一项：（`InitMasks`、`cute::true_type` 必须满足“类型相同”）；（`InitMasks`、`cute::false_type` 必须满足“类型相同”）。 [FlashMLA@9241ae3e 第 146 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/common/pipeline_mla.hpp#L146)

<a id="gate-99c67f7c0d79cdeb"></a> 以下任选一项：（`InitMasks`、`cute::true_type` 必须满足“类型相同”）；（`InitMasks`、`cute::false_type` 必须满足“类型相同”）。 [FlashMLA@9241ae3e 第 164 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/common/pipeline_mla.hpp#L164)

## sm100_pipeline · `::consumer_release_2x1SM`

<a id="gate-e4ff6b7d839167cf"></a> `is_2sm_mma` 必须为真。 [cutlass@e8ecfad7 第 276 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/pipeline/sm100_pipeline.hpp#L276)

<a id="gate-4fff19813220c970"></a> `is_2sm_mma` 必须为真。 [hpc-ops@383b07ad 第 276 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/pipeline/sm100_pipeline.hpp#L276)

## sm100_pipeline · `::init_barriers`

<a id="gate-f1630666c150212b"></a> 当 `条件分支 (warp_idx == params.initializing_warp)` 生效时，以下任选一项：（`IsDynamicCluster` 必须为真）；（同时满足：（`cluster_shape 的 mode 0 长度 % atom_thr_shape 的 mode 0 长度` 必须等于 `0`）；（`cluster_shape 的 mode 1 长度 % atom_thr_shape 的 mode 1 长度` 必须等于 `0`））。 [cutlass@e8ecfad7 第 355 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/pipeline/sm100_pipeline.hpp#L355)

<a id="gate-79edf3179465bda8"></a> 当 `条件分支 (warp_idx == params.initializing_warp)` 生效时，以下任选一项：（`IsDynamicCluster` 必须为真）；（同时满足：（`cluster_shape 的 mode 0 长度 % atom_thr_shape 的 mode 0 长度` 必须等于 `0`）；（`cluster_shape 的 mode 1 长度 % atom_thr_shape 的 mode 1 长度` 必须等于 `0`））。 [hpc-ops@383b07ad 第 355 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/pipeline/sm100_pipeline.hpp#L355)

## sm100_pipeline · `::producer_commit_2x1SM`

<a id="gate-2a8b51758c1c4cde"></a> `is_2sm_mma` 必须为真。 [cutlass@e8ecfad7 第 896 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/pipeline/sm100_pipeline.hpp#L896)

<a id="gate-2161612a6160ed1f"></a> `is_2sm_mma` 必须为真。 [hpc-ops@383b07ad 第 884 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/pipeline/sm100_pipeline.hpp#L884)

## sm100_pipeline · `PipelineTmaSparseUmmaAsync::producer_try_acquire`

<a id="gate-88cfba1d1ccc6c68"></a> 以下任选一项：（`InitBarriers`、`cute::true_type` 必须满足“类型相同”）；（`InitBarriers`、`cute::false_type` 必须满足“类型相同”）。 [cutlass@e8ecfad7 第 1241 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/pipeline/sm100_pipeline.hpp#L1241)

<a id="gate-ce9c824b737a1a1f"></a> 以下任选一项：（`InitBarriers`、`cute::true_type` 必须满足“类型相同”）；（`InitBarriers`、`cute::false_type` 必须满足“类型相同”）。 [hpc-ops@383b07ad 第 1229 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/pipeline/sm100_pipeline.hpp#L1229)

<a id="gate-d6c6303c9ed2a700"></a> 以下任选一项：（`InitMasks`、`cute::true_type` 必须满足“类型相同”）；（`InitMasks`、`cute::false_type` 必须满足“类型相同”）。 [cutlass@e8ecfad7 第 1246 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/pipeline/sm100_pipeline.hpp#L1246)

<a id="gate-99f9d7b13f733b70"></a> 以下任选一项：（`InitMasks`、`cute::true_type` 必须满足“类型相同”）；（`InitMasks`、`cute::false_type` 必须满足“类型相同”）。 [hpc-ops@383b07ad 第 1234 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/pipeline/sm100_pipeline.hpp#L1234)

## sm100_pipeline · `PipelineTmaTransformAsync`

<a id="gate-e9c18bd36231c1f9"></a> 以下任选一项：（`InitBarriers`、`cute::true_type` 必须满足“类型相同”）；（`InitBarriers`、`cute::false_type` 必须满足“类型相同”）。 [cutlass@e8ecfad7 第 314 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/pipeline/sm100_pipeline.hpp#L314)

<a id="gate-5f0e2682dee9eb50"></a> 以下任选一项：（`InitBarriers`、`cute::true_type` 必须满足“类型相同”）；（`InitBarriers`、`cute::false_type` 必须满足“类型相同”）。 [cutlass@e8ecfad7 第 332 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/pipeline/sm100_pipeline.hpp#L332)

<a id="gate-c5f05d4a3b756450"></a> 以下任选一项：（`InitBarriers`、`cute::true_type` 必须满足“类型相同”）；（`InitBarriers`、`cute::false_type` 必须满足“类型相同”）。 [hpc-ops@383b07ad 第 314 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/pipeline/sm100_pipeline.hpp#L314)

<a id="gate-22eb7377d90a01a0"></a> 以下任选一项：（`InitBarriers`、`cute::true_type` 必须满足“类型相同”）；（`InitBarriers`、`cute::false_type` 必须满足“类型相同”）。 [hpc-ops@383b07ad 第 332 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/pipeline/sm100_pipeline.hpp#L332)

<a id="gate-d3042e4f29776325"></a> 以下任选一项：（`InitMasks`、`cute::true_type` 必须满足“类型相同”）；（`InitMasks`、`cute::false_type` 必须满足“类型相同”）。 [cutlass@e8ecfad7 第 319 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/pipeline/sm100_pipeline.hpp#L319)

<a id="gate-c7dca8c06eb09d85"></a> 以下任选一项：（`InitMasks`、`cute::true_type` 必须满足“类型相同”）；（`InitMasks`、`cute::false_type` 必须满足“类型相同”）。 [cutlass@e8ecfad7 第 337 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/pipeline/sm100_pipeline.hpp#L337)

<a id="gate-8c8b34acf31f9cf0"></a> 以下任选一项：（`InitMasks`、`cute::true_type` 必须满足“类型相同”）；（`InitMasks`、`cute::false_type` 必须满足“类型相同”）。 [hpc-ops@383b07ad 第 319 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/pipeline/sm100_pipeline.hpp#L319)

<a id="gate-88c71f4ff517c719"></a> 以下任选一项：（`InitMasks`、`cute::true_type` 必须满足“类型相同”）；（`InitMasks`、`cute::false_type` 必须满足“类型相同”）。 [hpc-ops@383b07ad 第 337 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/pipeline/sm100_pipeline.hpp#L337)

## sm100_pipeline · `PipelineTmaUmmaAsync`

<a id="gate-583c21f48710fa0f"></a> 以下任选一项：（`InitBarriers`、`cute::true_type` 必须满足“类型相同”）；（`InitBarriers`、`cute::false_type` 必须满足“类型相同”）。 [cutlass@e8ecfad7 第 629 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/pipeline/sm100_pipeline.hpp#L629)

<a id="gate-729c4f2725e26afe"></a> 以下任选一项：（`InitBarriers`、`cute::true_type` 必须满足“类型相同”）；（`InitBarriers`、`cute::false_type` 必须满足“类型相同”）。 [cutlass@e8ecfad7 第 647 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/pipeline/sm100_pipeline.hpp#L647)

<a id="gate-7ed2b790c258f554"></a> 以下任选一项：（`InitBarriers`、`cute::true_type` 必须满足“类型相同”）；（`InitBarriers`、`cute::false_type` 必须满足“类型相同”）。 [hpc-ops@383b07ad 第 629 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/pipeline/sm100_pipeline.hpp#L629)

<a id="gate-f3d6c7160bc728f6"></a> 以下任选一项：（`InitBarriers`、`cute::true_type` 必须满足“类型相同”）；（`InitBarriers`、`cute::false_type` 必须满足“类型相同”）。 [hpc-ops@383b07ad 第 647 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/pipeline/sm100_pipeline.hpp#L647)

<a id="gate-72989827428c7629"></a> 以下任选一项：（`InitMasks`、`cute::true_type` 必须满足“类型相同”）；（`InitMasks`、`cute::false_type` 必须满足“类型相同”）。 [cutlass@e8ecfad7 第 634 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/pipeline/sm100_pipeline.hpp#L634)

<a id="gate-60489537965764ac"></a> 以下任选一项：（`InitMasks`、`cute::true_type` 必须满足“类型相同”）；（`InitMasks`、`cute::false_type` 必须满足“类型相同”）。 [cutlass@e8ecfad7 第 652 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/pipeline/sm100_pipeline.hpp#L652)

<a id="gate-8ff00d5589b1387b"></a> 以下任选一项：（`InitMasks`、`cute::true_type` 必须满足“类型相同”）；（`InitMasks`、`cute::false_type` 必须满足“类型相同”）。 [hpc-ops@383b07ad 第 634 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/pipeline/sm100_pipeline.hpp#L634)

<a id="gate-1026d433c5028503"></a> 以下任选一项：（`InitMasks`、`cute::true_type` 必须满足“类型相同”）；（`InitMasks`、`cute::false_type` 必须满足“类型相同”）。 [hpc-ops@383b07ad 第 652 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/pipeline/sm100_pipeline.hpp#L652)

## sm100_pipeline · `PipelineUmmaAsync::producer_try_acquire`

<a id="gate-88da58dcd2d0fd3d"></a> 以下任选一项：（`InitMasks`、`cute::true_type` 必须满足“类型相同”）；（`InitMasks`、`cute::false_type` 必须满足“类型相同”）。 [cutlass@e8ecfad7 第 174 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/pipeline/sm100_pipeline.hpp#L174)

<a id="gate-a6c1570d52688bf1"></a> 以下任选一项：（`InitMasks`、`cute::true_type` 必须满足“类型相同”）；（`InitMasks`、`cute::false_type` 必须满足“类型相同”）。 [hpc-ops@383b07ad 第 174 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/pipeline/sm100_pipeline.hpp#L174)

## sm100_pipeline · `PipelineUmmaConsumerAsync::producer_try_acquire`

<a id="gate-181e8fd0f0e96ba3"></a> 以下任选一项：（`InitMasks`、`cute::true_type` 必须满足“类型相同”）；（`InitMasks`、`cute::false_type` 必须满足“类型相同”）。 [cutlass@e8ecfad7 第 804 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/pipeline/sm100_pipeline.hpp#L804)

<a id="gate-6d83c0700c93b80a"></a> 以下任选一项：（`InitMasks`、`cute::true_type` 必须满足“类型相同”）；（`InitMasks`、`cute::false_type` 必须满足“类型相同”）。 [hpc-ops@383b07ad 第 804 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/pipeline/sm100_pipeline.hpp#L804)

[返回SM100 pipeline 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-6d2fbf8d6)
