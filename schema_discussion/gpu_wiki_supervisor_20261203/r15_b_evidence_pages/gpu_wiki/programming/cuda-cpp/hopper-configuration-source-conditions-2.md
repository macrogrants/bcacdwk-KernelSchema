# HOPPER · 内核配置如何取值（2）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-c17cbb6084407"></a> `69_hopper_mixed_dtype_grouped_gemm`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_mixed_dtype_grouped_gemm.cu#L107)

<a id="rule-3e12ced6f31de"></a> `69_hopper_mixed_dtype_grouped_gemm`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_mixed_dtype_grouped_gemm.cu#L107)

<a id="rule-4f1114dbe770d"></a> `113_hopper_gemm_fused_act`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/113_hopper_gemm_fused_act.cu#L104)

<a id="rule-aa8262ac152c1"></a> `113_hopper_gemm_fused_gated_act`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/113_hopper_gemm_fused_gated_act.cu#L108)

<a id="rule-b0adf96de9c46"></a> `113_hopper_grouped_gemm_fused_act`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/113_hopper_grouped_gemm_fused_act.cu#L108)

<a id="rule-302237b599dd0"></a> `113_hopper_grouped_gemm_fused_gated_act`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/113_hopper_grouped_gemm_fused_gated_act.cu#L113)

<a id="rule-b6c482bedb93d"></a> `48_hopper_warp_specialized_gemm`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/48_hopper_warp_specialized_gemm/48_hopper_warp_specialized_gemm.cu#L104)

<a id="rule-97b05cf3b6c5b"></a> `48_hopper_warp_specialized_gemm`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/48_hopper_warp_specialized_gemm/48_hopper_warp_specialized_gemm.cu#L104)

<a id="rule-d29a1affba0aa"></a> `54_hopper_fp8_warp_specialized_gemm`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/54_hopper_fp8_warp_specialized_gemm/54_hopper_fp8_warp_specialized_gemm.cu#L110)

<a id="rule-130cc993ae48d"></a> `54_hopper_fp8_warp_specialized_gemm`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/54_hopper_fp8_warp_specialized_gemm/54_hopper_fp8_warp_specialized_gemm.cu#L110)

<a id="rule-4a6833099f39f"></a> `55_hopper_int4_bf16_gemm`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L156)

<a id="rule-9dec0926b1c01"></a> `55_hopper_int4_bf16_gemm`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L156)

<a id="rule-ec28932b09834"></a> `55_hopper_int4_bf16_gemm`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L156)

<a id="rule-ea77685acb511"></a> `55_hopper_int4_bf16_gemm`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L184)

<a id="rule-400568bf7da70"></a> `55_hopper_int4_fp8_gemm`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L156)

<a id="rule-243f1d7790c1c"></a> `55_hopper_int4_fp8_gemm`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L164)

<a id="rule-884785435a483"></a> `55_hopper_int4_fp8_gemm`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L156)

<a id="rule-94e06ebf612a9"></a> `55_hopper_int4_fp8_gemm`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L156)

<a id="rule-1e11c31cfcef6"></a> `55_hopper_mixed_dtype_gemm`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/55_hopper_mixed_dtype_gemm/55_hopper_mixed_dtype_gemm.cu#L140)

<a id="rule-d57b9568ab820"></a> `55_hopper_mixed_dtype_gemm`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_mixed_dtype_gemm.cu#L140)

<a id="rule-e87bb5616999e"></a> `55_hopper_mixed_dtype_gemm`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/55_hopper_mixed_dtype_gemm/55_hopper_mixed_dtype_gemm.cu#L140)

<a id="rule-8ea0df9811870"></a> `56_hopper_ptr_array_batched_gemm`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/56_hopper_ptr_array_batched_gemm/56_hopper_ptr_array_batched_gemm.cu#L92)

<a id="rule-3b537a3664e73"></a> `56_hopper_ptr_array_batched_gemm`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/56_hopper_ptr_array_batched_gemm/56_hopper_ptr_array_batched_gemm.cu#L92)

<a id="rule-dc0b5f3893882"></a> `56_hopper_ptr_array_batched_gemm`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/56_hopper_ptr_array_batched_gemm/56_hopper_ptr_array_batched_gemm.cu#L92)

<a id="rule-698150e07522b"></a> `57_hopper_grouped_gemm`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/57_hopper_grouped_gemm/57_hopper_grouped_gemm.cu#L114)

<a id="rule-41e5c3c8d99bd"></a> `57_hopper_grouped_gemm`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/57_hopper_grouped_gemm/57_hopper_grouped_gemm.cu#L114)

<a id="rule-5454a39e914d2"></a> `57_hopper_grouped_gemm`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/57_hopper_grouped_gemm/57_hopper_grouped_gemm.cu#L114)

<a id="rule-9d6478f03929f"></a> `62_hopper_sparse_gemm`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/62_hopper_sparse_gemm/62_hopper_sparse_gemm.cu#L88)

<a id="rule-a4722eea61d49"></a> `62_hopper_sparse_gemm`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/62_hopper_sparse_gemm/62_hopper_sparse_gemm.cu#L88)

<a id="rule-533b299a7662d"></a> `63_hopper_gemm_with_weight_prefetch`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/63_hopper_gemm_with_weight_prefetch/63_hopper_gemm_with_weight_prefetch.cu#L149)

<a id="rule-8c2cc6c5c0604"></a> `63_hopper_gemm_with_weight_prefetch`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/63_hopper_gemm_with_weight_prefetch/63_hopper_gemm_with_weight_prefetch.cu#L149)

<a id="rule-9c8e73b2dd697"></a> `67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling.cu#L105)

<a id="rule-9b7437248fd26"></a> `67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling.cu#L105)

<a id="rule-d80fa6422dac4"></a> `67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling.cu#L105)

<a id="rule-6338745587985"></a> `67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L105)

<a id="rule-fb48976886b64"></a> `67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L105)

<a id="rule-49e1cd78db6c2"></a> `68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling.cu#L119)

<a id="rule-60317222c406e"></a> `68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling.cu#L119)

<a id="rule-0354304125169"></a> `68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling_with_sparse_groups`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling_with_sparse_groups.cu#L121)

<a id="rule-03a1147aabdb8"></a> `68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling_with_sparse_groups`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling_with_sparse_groups.cu#L121)

<a id="rule-cf9ebb6c73591"></a> `69_hopper_int4_bf16_grouped_gemm`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L137)

<a id="rule-124ae244f7a14"></a> `69_hopper_int4_bf16_grouped_gemm`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L137)

<a id="rule-5a92dc72c8980"></a> `69_hopper_int4_bf16_grouped_gemm`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L137)

<a id="rule-aa6882be1efb7"></a> `69_hopper_int4_fp8_grouped_gemm`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_fp8_grouped_gemm.cu#L133)

<a id="rule-538cf93879b92"></a> `69_hopper_int4_fp8_grouped_gemm`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_fp8_grouped_gemm.cu#L133)

<a id="rule-fafed8a9eac4f"></a> `69_hopper_int4_fp8_grouped_gemm`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_fp8_grouped_gemm.cu#L133)

<a id="rule-43599c0c87f28"></a> `69_hopper_mixed_dtype_grouped_gemm`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_mixed_dtype_grouped_gemm.cu#L120)

<a id="rule-33d76835b017c"></a> `69_hopper_mixed_dtype_grouped_gemm`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_mixed_dtype_grouped_gemm.cu#L120)

<a id="rule-3067ed4105c6e"></a> `69_hopper_mixed_dtype_grouped_gemm`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_mixed_dtype_grouped_gemm.cu#L120)

<a id="rule-26b977d306960"></a> `61_hopper_gemm_with_topk_and_softmax`。C 的对齐常量 `AlignmentC` 取 `1`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/61_hopper_gemm_with_topk_and_softmax/61_hopper_gemm_with_topk_and_softmax.cu#L110)

<a id="rule-1bfbbe9d0e38c"></a> `61_hopper_gemm_with_topk_and_softmax`。C 的对齐常量 `AlignmentC` 取 `1`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/61_hopper_gemm_with_topk_and_softmax/61_hopper_gemm_with_topk_and_softmax.cu#L110)

<a id="rule-ce243eea6bf33"></a> `67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling`。C 的对齐常量 `AlignmentC` 取 `1`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L106)

<a id="rule-477a38b58cd06"></a> `67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling`。C 的对齐常量 `AlignmentC` 取 `1`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L106)

<a id="rule-bfb94d3bbfa00"></a> `113_hopper_gemm_fused_act`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/113_hopper_gemm_fused_act.cu#L108)

<a id="rule-8a70486939016"></a> `113_hopper_gemm_fused_gated_act`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/113_hopper_gemm_fused_gated_act.cu#L112)

<a id="rule-bee1015fe56a4"></a> `113_hopper_grouped_gemm_fused_act`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/113_hopper_grouped_gemm_fused_act.cu#L113)

<a id="rule-3aa53f2fa4174"></a> `113_hopper_grouped_gemm_fused_gated_act`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/113_hopper_grouped_gemm_fused_gated_act.cu#L118)

<a id="rule-87d76ed7153f1"></a> `55_hopper_int4_bf16_gemm`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L161)

<a id="rule-5750c28431b33"></a> `55_hopper_int4_bf16_gemm`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L161)

<a id="rule-19cc3f49b0e94"></a> `55_hopper_int4_bf16_gemm`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L161)

<a id="rule-8a8f53a706f8c"></a> `55_hopper_int4_bf16_gemm`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L189)

<a id="rule-4c3534097ee76"></a> `55_hopper_int4_fp8_gemm`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L161)

<a id="rule-4d0f9feb8d165"></a> `55_hopper_int4_fp8_gemm`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L169)

<a id="rule-9063ed40bdb78"></a> `55_hopper_int4_fp8_gemm`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L161)

<a id="rule-c9de7172ed27c"></a> `55_hopper_int4_fp8_gemm`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L161)

<a id="rule-62dd944d57ec6"></a> `55_hopper_mixed_dtype_gemm`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/55_hopper_mixed_dtype_gemm/55_hopper_mixed_dtype_gemm.cu#L145)

<a id="rule-5d8d09fb25c8b"></a> `55_hopper_mixed_dtype_gemm`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_mixed_dtype_gemm.cu#L145)

<a id="rule-59ab7ddf4b8a0"></a> `55_hopper_mixed_dtype_gemm`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/55_hopper_mixed_dtype_gemm/55_hopper_mixed_dtype_gemm.cu#L145)

<a id="rule-82d3cd0f4859b"></a> `61_hopper_gemm_with_topk_and_softmax`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/61_hopper_gemm_with_topk_and_softmax/61_hopper_gemm_with_topk_and_softmax.cu#L115)

<a id="rule-dd9e61ac3eab9"></a> `61_hopper_gemm_with_topk_and_softmax`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/61_hopper_gemm_with_topk_and_softmax/61_hopper_gemm_with_topk_and_softmax.cu#L115)

<a id="rule-68142954bbcfd"></a> `67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L111)

<a id="rule-9dfc93236ccca"></a> `67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L111)

<a id="rule-de7f0f70e840f"></a> `69_hopper_int4_bf16_grouped_gemm`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L142)

<a id="rule-4bea79391e8db"></a> `69_hopper_int4_bf16_grouped_gemm`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L142)

<a id="rule-899e2a294a925"></a> `69_hopper_int4_bf16_grouped_gemm`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L142)

<a id="rule-999f568b5db3f"></a> `69_hopper_int4_fp8_grouped_gemm`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_fp8_grouped_gemm.cu#L138)

<a id="rule-a00f4c466640e"></a> `69_hopper_int4_fp8_grouped_gemm`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_fp8_grouped_gemm.cu#L138)

<a id="rule-dbfcd9a289339"></a> `69_hopper_int4_fp8_grouped_gemm`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_fp8_grouped_gemm.cu#L138)

<a id="rule-afc8d468ac58c"></a> `69_hopper_mixed_dtype_grouped_gemm`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_mixed_dtype_grouped_gemm.cu#L125)

<a id="rule-22571468edc5b"></a> `69_hopper_mixed_dtype_grouped_gemm`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_mixed_dtype_grouped_gemm.cu#L125)

<a id="rule-30251213e7f9c"></a> `69_hopper_mixed_dtype_grouped_gemm`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_mixed_dtype_grouped_gemm.cu#L125)

<a id="rule-05560b6458e65"></a> `54_hopper_fp8_warp_specialized_gemm`。D 的对齐常量 `AlignmentD` 取 `AlignmentC`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/54_hopper_fp8_warp_specialized_gemm/54_hopper_fp8_warp_specialized_gemm.cu#L115)

<a id="rule-ab44e109ef92d"></a> `54_hopper_fp8_warp_specialized_gemm`。D 的对齐常量 `AlignmentD` 取 `AlignmentC`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/54_hopper_fp8_warp_specialized_gemm/54_hopper_fp8_warp_specialized_gemm.cu#L115)

<a id="rule-a86779c5533a1"></a> `63_hopper_gemm_with_weight_prefetch`。D 的对齐常量 `AlignmentD` 取 `AlignmentC`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/63_hopper_gemm_with_weight_prefetch/63_hopper_gemm_with_weight_prefetch.cu#L154)

<a id="rule-45f1d638883a9"></a> `63_hopper_gemm_with_weight_prefetch`。D 的对齐常量 `AlignmentD` 取 `AlignmentC`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/63_hopper_gemm_with_weight_prefetch/63_hopper_gemm_with_weight_prefetch.cu#L154)

<a id="rule-7aa3484aa37f6"></a> `67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling`。D 的对齐常量 `AlignmentD` 取 `AlignmentC`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling.cu#L110)

<a id="rule-f1835903df10b"></a> `67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling`。D 的对齐常量 `AlignmentD` 取 `AlignmentC`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling.cu#L110)

<a id="rule-815b00b195a63"></a> `67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling`。D 的对齐常量 `AlignmentD` 取 `AlignmentC`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling.cu#L110)

<a id="rule-01877b8d02981"></a> `67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling`。D 的对齐常量 `AlignmentD` 取 `AlignmentC`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L110)

<a id="rule-9b64834d21d4d"></a> `67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling`。D 的对齐常量 `AlignmentD` 取 `AlignmentC`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L110)

<a id="rule-c9e365a447228"></a> `68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling`。D 的对齐常量 `AlignmentD` 取 `AlignmentC`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling.cu#L124)

<a id="rule-81f87cf5a8add"></a> `68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling`。D 的对齐常量 `AlignmentD` 取 `AlignmentC`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling.cu#L124)

<a id="rule-d7a54f89c7684"></a> `68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling_with_sparse_groups`。D 的对齐常量 `AlignmentD` 取 `AlignmentC`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling_with_sparse_groups.cu#L126)

<a id="rule-d90a78ad10e74"></a> `68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling_with_sparse_groups`。D 的对齐常量 `AlignmentD` 取 `AlignmentC`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling_with_sparse_groups.cu#L126)

<a id="rule-e478fc7a795d4"></a> `flash_fwd_launch_template`。MMA 组织 `MmaPV_is_RS` 取 `std::get<2>(kBlockMN_RS_IntraWGOverlap)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_launch_template.h#L44)

<a id="rule-cb444a71b9fa0"></a> `flash_fwd_launch_template`。cluster 配置 `ClusterM` 取 `Enable_cluster && Use_cluster ? 2 : 1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_launch_template.h#L218)

<a id="rule-ad27dd1cb0468"></a> `flash_fwd_launch_template`。cluster 配置 `Enable_cluster` 取 `Arch == 90 && (sizeof(T) == 2 ? (kHeadDim >= 128) : (kHeadDim == 192)) && !Is_causal && !Is_local && !Split && !PagedKVNonTMA && !Varlen`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_launch_template.h#L212)

<a id="rule-0edd29a9f0355"></a> `flash_fwd_launch_template`。warp 数 `kNWarps` 取 `std::get<2>(kBlockMN_kNWarps_Stages_RS)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_launch_template.h#L46)

<a id="rule-24ebecf91fe1b"></a> `55_hopper_int4_bf16_gemm`。几何形状 `TileShapeK` 取 `128 * 8 / sizeof_bits<MmaType>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L120)

<a id="rule-b1430a838c411"></a> `55_hopper_int4_bf16_gemm`。几何形状 `TileShapeK` 取 `128 * 8 / sizeof_bits<MmaType>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L120)

[返回HOPPER 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-c81fd6164)
