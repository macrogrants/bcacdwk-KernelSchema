# HOPPER · 内核配置如何取值（1）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-008c278398cb0"></a> `113_hopper_gemm_fused_act`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/113_hopper_gemm_fused_act.cu#L94)

<a id="rule-1e790caae45de"></a> `113_hopper_gemm_fused_gated_act`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/113_hopper_gemm_fused_gated_act.cu#L98)

<a id="rule-344c1307e3419"></a> `113_hopper_grouped_gemm_fused_act`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/113_hopper_grouped_gemm_fused_act.cu#L98)

<a id="rule-ca27a91e1f8bf"></a> `113_hopper_grouped_gemm_fused_gated_act`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/113_hopper_grouped_gemm_fused_gated_act.cu#L103)

<a id="rule-e30cf86543975"></a> `48_hopper_warp_specialized_gemm`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/48_hopper_warp_specialized_gemm/48_hopper_warp_specialized_gemm.cu#L94)

<a id="rule-0fdedac587f2f"></a> `48_hopper_warp_specialized_gemm`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/48_hopper_warp_specialized_gemm/48_hopper_warp_specialized_gemm.cu#L94)

<a id="rule-a92405883d074"></a> `54_hopper_fp8_warp_specialized_gemm`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/54_hopper_fp8_warp_specialized_gemm/54_hopper_fp8_warp_specialized_gemm.cu#L100)

<a id="rule-a51c19059eaf6"></a> `54_hopper_fp8_warp_specialized_gemm`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/54_hopper_fp8_warp_specialized_gemm/54_hopper_fp8_warp_specialized_gemm.cu#L100)

<a id="rule-433350a399d3d"></a> `55_hopper_int4_bf16_gemm`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L125)

<a id="rule-3424d82023b30"></a> `55_hopper_int4_bf16_gemm`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L125)

<a id="rule-c8e199c444b75"></a> `55_hopper_int4_bf16_gemm`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L125)

<a id="rule-c8a330681b688"></a> `55_hopper_int4_bf16_gemm`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L145)

<a id="rule-33729483e2e38"></a> `55_hopper_int4_fp8_gemm`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L129)

<a id="rule-2cf3291139d03"></a> `55_hopper_int4_fp8_gemm`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L137)

<a id="rule-260f1e0d74888"></a> `55_hopper_int4_fp8_gemm`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L129)

<a id="rule-d87a693422099"></a> `55_hopper_int4_fp8_gemm`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L129)

<a id="rule-fb7aa7c4f2136"></a> `55_hopper_mixed_dtype_gemm`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/55_hopper_mixed_dtype_gemm/55_hopper_mixed_dtype_gemm.cu#L122)

<a id="rule-bcb628ae76f86"></a> `55_hopper_mixed_dtype_gemm`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_mixed_dtype_gemm.cu#L122)

<a id="rule-4062c52076748"></a> `55_hopper_mixed_dtype_gemm`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/55_hopper_mixed_dtype_gemm/55_hopper_mixed_dtype_gemm.cu#L122)

<a id="rule-b1bb0adccb211"></a> `56_hopper_ptr_array_batched_gemm`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/56_hopper_ptr_array_batched_gemm/56_hopper_ptr_array_batched_gemm.cu#L82)

<a id="rule-72e9184df7e3f"></a> `56_hopper_ptr_array_batched_gemm`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/56_hopper_ptr_array_batched_gemm/56_hopper_ptr_array_batched_gemm.cu#L82)

<a id="rule-b0fa4434d0bf2"></a> `56_hopper_ptr_array_batched_gemm`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/56_hopper_ptr_array_batched_gemm/56_hopper_ptr_array_batched_gemm.cu#L82)

<a id="rule-efdd533da8c2b"></a> `57_hopper_grouped_gemm`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/57_hopper_grouped_gemm/57_hopper_grouped_gemm.cu#L106)

<a id="rule-ced123203ca50"></a> `57_hopper_grouped_gemm`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/57_hopper_grouped_gemm/57_hopper_grouped_gemm.cu#L106)

<a id="rule-b16afbe2b0130"></a> `57_hopper_grouped_gemm`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/57_hopper_grouped_gemm/57_hopper_grouped_gemm.cu#L106)

<a id="rule-785f269a0f187"></a> `61_hopper_gemm_with_topk_and_softmax`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/61_hopper_gemm_with_topk_and_softmax/61_hopper_gemm_with_topk_and_softmax.cu#L100)

<a id="rule-df74eb771449b"></a> `61_hopper_gemm_with_topk_and_softmax`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/61_hopper_gemm_with_topk_and_softmax/61_hopper_gemm_with_topk_and_softmax.cu#L100)

<a id="rule-9c4081d463aed"></a> `62_hopper_sparse_gemm`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/62_hopper_sparse_gemm/62_hopper_sparse_gemm.cu#L78)

<a id="rule-8bbb0dae41fee"></a> `62_hopper_sparse_gemm`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/62_hopper_sparse_gemm/62_hopper_sparse_gemm.cu#L78)

<a id="rule-6a1015820b609"></a> `63_hopper_gemm_with_weight_prefetch`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/63_hopper_gemm_with_weight_prefetch/63_hopper_gemm_with_weight_prefetch.cu#L139)

<a id="rule-6c6a148eb368a"></a> `63_hopper_gemm_with_weight_prefetch`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/63_hopper_gemm_with_weight_prefetch/63_hopper_gemm_with_weight_prefetch.cu#L139)

<a id="rule-37d30e0b5b778"></a> `67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling.cu#L95)

<a id="rule-e3bbf9805a155"></a> `67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling.cu#L95)

<a id="rule-a89127fe137f0"></a> `67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling.cu#L95)

<a id="rule-93f8560264a50"></a> `67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L95)

<a id="rule-2073d3b911e86"></a> `67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L95)

<a id="rule-43d84f2f5e642"></a> `67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L96)

<a id="rule-29100ec79f250"></a> `67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L96)

<a id="rule-6d53207d43fe7"></a> `68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling.cu#L109)

<a id="rule-d773d9ba1c3f4"></a> `68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling.cu#L109)

<a id="rule-7f4b0db8ffe5b"></a> `68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling_with_sparse_groups`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling_with_sparse_groups.cu#L111)

<a id="rule-f2f7c1d0bcf10"></a> `68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling_with_sparse_groups`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling_with_sparse_groups.cu#L111)

<a id="rule-b3b804a8b3cf6"></a> `69_hopper_int4_bf16_grouped_gemm`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L105)

<a id="rule-201036dc52d1d"></a> `69_hopper_int4_bf16_grouped_gemm`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L105)

<a id="rule-34e2a8c5e057c"></a> `69_hopper_int4_bf16_grouped_gemm`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L105)

<a id="rule-503300381056e"></a> `69_hopper_int4_fp8_grouped_gemm`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_fp8_grouped_gemm.cu#L105)

<a id="rule-82db2a834fb0b"></a> `69_hopper_int4_fp8_grouped_gemm`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_fp8_grouped_gemm.cu#L105)

<a id="rule-be22399efd2f5"></a> `69_hopper_int4_fp8_grouped_gemm`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_fp8_grouped_gemm.cu#L105)

<a id="rule-353eeba963b86"></a> `69_hopper_mixed_dtype_grouped_gemm`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_mixed_dtype_grouped_gemm.cu#L102)

<a id="rule-f426db015e6e0"></a> `69_hopper_mixed_dtype_grouped_gemm`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_mixed_dtype_grouped_gemm.cu#L102)

<a id="rule-d694e3f7b84e2"></a> `69_hopper_mixed_dtype_grouped_gemm`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_mixed_dtype_grouped_gemm.cu#L102)

<a id="rule-f129e59c04c9d"></a> `113_hopper_gemm_fused_act`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/113_hopper_gemm_fused_act.cu#L99)

<a id="rule-cfd158cf9b08c"></a> `113_hopper_gemm_fused_gated_act`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/113_hopper_gemm_fused_gated_act.cu#L103)

<a id="rule-0087e790926c1"></a> `113_hopper_grouped_gemm_fused_act`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/113_hopper_grouped_gemm_fused_act.cu#L103)

<a id="rule-6e685ae8d3214"></a> `113_hopper_grouped_gemm_fused_gated_act`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/113_hopper_grouped_gemm_fused_gated_act.cu#L108)

<a id="rule-e11a00722bb81"></a> `48_hopper_warp_specialized_gemm`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/48_hopper_warp_specialized_gemm/48_hopper_warp_specialized_gemm.cu#L99)

<a id="rule-eba3ebd9af0f5"></a> `48_hopper_warp_specialized_gemm`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/48_hopper_warp_specialized_gemm/48_hopper_warp_specialized_gemm.cu#L99)

<a id="rule-c40da0f7980a0"></a> `54_hopper_fp8_warp_specialized_gemm`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/54_hopper_fp8_warp_specialized_gemm/54_hopper_fp8_warp_specialized_gemm.cu#L105)

<a id="rule-df8c0bcb010f2"></a> `54_hopper_fp8_warp_specialized_gemm`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/54_hopper_fp8_warp_specialized_gemm/54_hopper_fp8_warp_specialized_gemm.cu#L105)

<a id="rule-a8d3b1c337d5a"></a> `55_hopper_int4_bf16_gemm`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L130)

<a id="rule-90da20d89bf04"></a> `55_hopper_int4_bf16_gemm`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L130)

<a id="rule-2fee02f9ea1ab"></a> `55_hopper_int4_bf16_gemm`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L130)

<a id="rule-4d285d48aee10"></a> `55_hopper_int4_bf16_gemm`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L150)

<a id="rule-d64baeb83c707"></a> `55_hopper_int4_fp8_gemm`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L134)

<a id="rule-7c966405a7707"></a> `55_hopper_int4_fp8_gemm`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L142)

<a id="rule-a3a476da990b1"></a> `55_hopper_int4_fp8_gemm`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L134)

<a id="rule-e12aa6e056100"></a> `55_hopper_int4_fp8_gemm`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L134)

<a id="rule-4eefec9ee7e80"></a> `55_hopper_mixed_dtype_gemm`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/55_hopper_mixed_dtype_gemm/55_hopper_mixed_dtype_gemm.cu#L127)

<a id="rule-984dec0f9550c"></a> `55_hopper_mixed_dtype_gemm`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_mixed_dtype_gemm.cu#L127)

<a id="rule-cfc3b96822bae"></a> `55_hopper_mixed_dtype_gemm`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/55_hopper_mixed_dtype_gemm/55_hopper_mixed_dtype_gemm.cu#L127)

<a id="rule-312fe3512a12b"></a> `56_hopper_ptr_array_batched_gemm`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/56_hopper_ptr_array_batched_gemm/56_hopper_ptr_array_batched_gemm.cu#L87)

<a id="rule-07876cfa14621"></a> `56_hopper_ptr_array_batched_gemm`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/56_hopper_ptr_array_batched_gemm/56_hopper_ptr_array_batched_gemm.cu#L87)

<a id="rule-d29a19ff069cd"></a> `56_hopper_ptr_array_batched_gemm`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/56_hopper_ptr_array_batched_gemm/56_hopper_ptr_array_batched_gemm.cu#L87)

<a id="rule-4c8d36ec84789"></a> `57_hopper_grouped_gemm`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/57_hopper_grouped_gemm/57_hopper_grouped_gemm.cu#L110)

<a id="rule-9579b4d0fc444"></a> `57_hopper_grouped_gemm`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/57_hopper_grouped_gemm/57_hopper_grouped_gemm.cu#L110)

<a id="rule-9005052f364e5"></a> `57_hopper_grouped_gemm`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/57_hopper_grouped_gemm/57_hopper_grouped_gemm.cu#L110)

<a id="rule-7f88a0613ed7b"></a> `61_hopper_gemm_with_topk_and_softmax`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/61_hopper_gemm_with_topk_and_softmax/61_hopper_gemm_with_topk_and_softmax.cu#L105)

<a id="rule-98e41ae9e34b1"></a> `61_hopper_gemm_with_topk_and_softmax`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/61_hopper_gemm_with_topk_and_softmax/61_hopper_gemm_with_topk_and_softmax.cu#L105)

<a id="rule-63aaeae42e375"></a> `62_hopper_sparse_gemm`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/62_hopper_sparse_gemm/62_hopper_sparse_gemm.cu#L83)

<a id="rule-775fd5c4b48a5"></a> `62_hopper_sparse_gemm`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/62_hopper_sparse_gemm/62_hopper_sparse_gemm.cu#L83)

<a id="rule-97bcd6fb201b3"></a> `63_hopper_gemm_with_weight_prefetch`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/63_hopper_gemm_with_weight_prefetch/63_hopper_gemm_with_weight_prefetch.cu#L144)

<a id="rule-37de742106c2b"></a> `63_hopper_gemm_with_weight_prefetch`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/63_hopper_gemm_with_weight_prefetch/63_hopper_gemm_with_weight_prefetch.cu#L144)

<a id="rule-27c667d435fc0"></a> `67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling.cu#L100)

<a id="rule-dfe80bf52f65d"></a> `67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling.cu#L100)

<a id="rule-dd882de3ef1f8"></a> `67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling.cu#L100)

<a id="rule-be007aa87d7c0"></a> `67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L100)

<a id="rule-90664a7adbe6a"></a> `67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L100)

<a id="rule-abd9efabf233f"></a> `67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L101)

<a id="rule-545c2e2bca453"></a> `67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L101)

<a id="rule-03f9862dc955e"></a> `68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling.cu#L114)

<a id="rule-94bf61b5f6119"></a> `68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling.cu#L114)

<a id="rule-9eaff71dc92ee"></a> `68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling_with_sparse_groups`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling_with_sparse_groups.cu#L116)

<a id="rule-e1519f29d5bec"></a> `68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling_with_sparse_groups`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling_with_sparse_groups.cu#L116)

<a id="rule-21b5542f96ea6"></a> `69_hopper_int4_bf16_grouped_gemm`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L110)

<a id="rule-7c00dac3d2c46"></a> `69_hopper_int4_bf16_grouped_gemm`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L110)

<a id="rule-0113d84dcecbe"></a> `69_hopper_int4_bf16_grouped_gemm`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L110)

<a id="rule-eeaa656c8387b"></a> `69_hopper_int4_fp8_grouped_gemm`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_fp8_grouped_gemm.cu#L110)

<a id="rule-7e695b20b4875"></a> `69_hopper_int4_fp8_grouped_gemm`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_fp8_grouped_gemm.cu#L110)

<a id="rule-01b534b58b3ac"></a> `69_hopper_int4_fp8_grouped_gemm`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_fp8_grouped_gemm.cu#L110)

<a id="rule-9c6c2c4631fe2"></a> `69_hopper_mixed_dtype_grouped_gemm`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_mixed_dtype_grouped_gemm.cu#L107)

[返回HOPPER 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-c81fd6164)
