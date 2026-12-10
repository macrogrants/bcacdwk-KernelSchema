# BLACKWELL · 内核配置如何取值（3）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-5d7d81b9c185e"></a> `78_blackwell_emulated_bf16x9_gemm`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/78_blackwell_emulated_bf16x9_gemm/78_blackwell_emulated_bf16x9_gemm.cu#L101)

<a id="rule-f81c48f96e68c"></a> `79a_blackwell_geforce_nvfp4_bf16_gemm`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/79_blackwell_geforce_gemm/79a_blackwell_geforce_nvfp4_bf16_gemm.cu#L114)

<a id="rule-51d72947e2139"></a> `79a_blackwell_geforce_nvfp4_bf16_gemm`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/79_blackwell_geforce_gemm/79a_blackwell_geforce_nvfp4_bf16_gemm.cu#L114)

<a id="rule-dc7b9bcb7e369"></a> `79b_blackwell_geforce_nvfp4_nvfp4_gemm`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/79_blackwell_geforce_gemm/79b_blackwell_geforce_nvfp4_nvfp4_gemm.cu#L115)

<a id="rule-ec07493043083"></a> `79b_blackwell_geforce_nvfp4_nvfp4_gemm`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/79_blackwell_geforce_gemm/79b_blackwell_geforce_nvfp4_nvfp4_gemm.cu#L115)

<a id="rule-889c023fbabfe"></a> `79c_blackwell_geforce_mixed_mxfp8_mxfp6_bf16_gemm`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/79_blackwell_geforce_gemm/79c_blackwell_geforce_mixed_mxfp8_mxfp6_bf16_gemm.cu#L114)

<a id="rule-84112d90ac819"></a> `79c_blackwell_geforce_mixed_mxfp8_mxfp6_bf16_gemm`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/79_blackwell_geforce_gemm/79c_blackwell_geforce_mixed_mxfp8_mxfp6_bf16_gemm.cu#L114)

<a id="rule-7720d74ea6945"></a> `79d_blackwell_geforce_nvfp4_grouped_gemm`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/79_blackwell_geforce_gemm/79d_blackwell_geforce_nvfp4_grouped_gemm.cu#L122)

<a id="rule-adb3d521909f1"></a> `79d_blackwell_geforce_nvfp4_grouped_gemm`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/79_blackwell_geforce_gemm/79d_blackwell_geforce_nvfp4_grouped_gemm.cu#L122)

<a id="rule-f6028f5b5db54"></a> `80a_blackwell_geforce_mxfp8_bf16_sparse_gemm`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/80_blackwell_geforce_sparse_gemm/80a_blackwell_geforce_mxfp8_bf16_sparse_gemm.cu#L99)

<a id="rule-2a17bcaf0aeed"></a> `80a_blackwell_geforce_mxfp8_bf16_sparse_gemm`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/80_blackwell_geforce_sparse_gemm/80a_blackwell_geforce_mxfp8_bf16_sparse_gemm.cu#L99)

<a id="rule-e296c302ec059"></a> `80b_blackwell_geforce_nvfp4_nvfp4_sparse_gemm`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/80_blackwell_geforce_sparse_gemm/80b_blackwell_geforce_nvfp4_nvfp4_sparse_gemm.cu#L99)

<a id="rule-8f59c773c3822"></a> `80b_blackwell_geforce_nvfp4_nvfp4_sparse_gemm`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/80_blackwell_geforce_sparse_gemm/80b_blackwell_geforce_nvfp4_nvfp4_sparse_gemm.cu#L99)

<a id="rule-7349aecbb9a51"></a> `81_blackwell_gemm_blockwise`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/81_blackwell_gemm_blockwise/81_blackwell_gemm_blockwise.cu#L86)

<a id="rule-c0eac708b243e"></a> `81_blackwell_gemm_blockwise`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/81_blackwell_gemm_blockwise/81_blackwell_gemm_blockwise.cu#L86)

<a id="rule-889500437939b"></a> `81_blackwell_gemm_groupwise`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/81_blackwell_gemm_blockwise/81_blackwell_gemm_groupwise.cu#L86)

<a id="rule-83f3cc7a7df44"></a> `81_blackwell_gemm_groupwise`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/81_blackwell_gemm_blockwise/81_blackwell_gemm_groupwise.cu#L86)

<a id="rule-665db4d63865d"></a> `81_blackwell_grouped_gemm_blockwise`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/81_blackwell_gemm_blockwise/81_blackwell_grouped_gemm_blockwise.cu#L88)

<a id="rule-042582061f61e"></a> `81_blackwell_grouped_gemm_blockwise`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/81_blackwell_gemm_blockwise/81_blackwell_grouped_gemm_blockwise.cu#L88)

<a id="rule-7b0a9403d18c4"></a> `81_blackwell_grouped_gemm_groupwise`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/81_blackwell_gemm_blockwise/81_blackwell_grouped_gemm_groupwise.cu#L88)

<a id="rule-490ac4d05241f"></a> `81_blackwell_grouped_gemm_groupwise`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/81_blackwell_gemm_blockwise/81_blackwell_grouped_gemm_groupwise.cu#L88)

<a id="rule-cc43620433b89"></a> `82_blackwell_distributed_gemm`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/82_blackwell_distributed_gemm/82_blackwell_distributed_gemm.cu#L168)

<a id="rule-5052206c99155"></a> `82_blackwell_distributed_gemm`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/82_blackwell_distributed_gemm/82_blackwell_distributed_gemm.cu#L168)

<a id="rule-4a351f6838482"></a> `82_blackwell_distributed_gemm`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/82_blackwell_distributed_gemm/82_blackwell_distributed_gemm.cu#L168)

<a id="rule-2301953c0a594"></a> `83_blackwell_sparse_gemm`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/83_blackwell_sparse_gemm/83_blackwell_sparse_gemm.cu#L109)

<a id="rule-bd45765f3581d"></a> `83_blackwell_sparse_gemm`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/83_blackwell_sparse_gemm/83_blackwell_sparse_gemm.cu#L109)

<a id="rule-999cdd1ae59ed"></a> `86_blackwell_mixed_dtype`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/86_blackwell_mixed_dtype_gemm/86_blackwell_mixed_dtype.cu#L96)

<a id="rule-4c6241e90b521"></a> `86_blackwell_mixed_dtype`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/86_blackwell_mixed_dtype_gemm/86_blackwell_mixed_dtype.cu#L96)

<a id="rule-4c939bede9546"></a> `86_blackwell_mixed_dtype`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/86_blackwell_mixed_dtype_gemm/86_blackwell_mixed_dtype.cu#L96)

<a id="rule-d5baca9734ffd"></a> `87a_blackwell_geforce_fp8_bf16_gemm_blockwise`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/87_blackwell_geforce_gemm_blockwise/87a_blackwell_geforce_fp8_bf16_gemm_blockwise.cu#L107)

<a id="rule-cb37efef6d4ea"></a> `87a_blackwell_geforce_fp8_bf16_gemm_blockwise`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/87_blackwell_geforce_gemm_blockwise/87a_blackwell_geforce_fp8_bf16_gemm_blockwise.cu#L107)

<a id="rule-7a9cc49b21c49"></a> `87b_blackwell_geforce_fp8_bf16_gemm_groupwise`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/87_blackwell_geforce_gemm_blockwise/87b_blackwell_geforce_fp8_bf16_gemm_groupwise.cu#L108)

<a id="rule-9947f3c4379e9"></a> `87b_blackwell_geforce_fp8_bf16_gemm_groupwise`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/87_blackwell_geforce_gemm_blockwise/87b_blackwell_geforce_fp8_bf16_gemm_groupwise.cu#L108)

<a id="rule-6c47aac3409ec"></a> `87c_blackwell_geforce_fp8_bf16_grouped_gemm_groupwise`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/87_blackwell_geforce_gemm_blockwise/87c_blackwell_geforce_fp8_bf16_grouped_gemm_groupwise.cu#L104)

<a id="rule-72cbdaf47c47b"></a> `87c_blackwell_geforce_fp8_bf16_grouped_gemm_groupwise`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/87_blackwell_geforce_gemm_blockwise/87c_blackwell_geforce_fp8_bf16_grouped_gemm_groupwise.cu#L104)

<a id="rule-5d5ce415caaa6"></a> `92_blackwell_moe_gemm_blockscaled_rcgrouped`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_blockscaled_rcgrouped.cu#L117)

<a id="rule-7ef0470a02973"></a> `92_blackwell_moe_gemm_blockscaled_rcgrouped`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_blockscaled_rcgrouped.cu#L117)

<a id="rule-8322ff035d7b3"></a> `92_blackwell_moe_gemm_rcgrouped`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_rcgrouped.cu#L116)

<a id="rule-ca8b00f0999fd"></a> `92_blackwell_moe_gemm_rcgrouped`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_rcgrouped.cu#L116)

<a id="rule-2b25d9df019c5"></a> `84a_blackwell_nvfp4_bf16_sparse_gemm`。C 的对齐常量 `AlignmentC` 取 `(16 * 8) / cutlass::sizeof_bits<ElementC>::value`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/84_blackwell_narrow_precision_sparse_gemm/84a_blackwell_nvfp4_bf16_sparse_gemm.cu#L118)

<a id="rule-714128e8acb29"></a> `84a_blackwell_nvfp4_bf16_sparse_gemm`。C 的对齐常量 `AlignmentC` 取 `(16 * 8) / cutlass::sizeof_bits<ElementC>::value`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/84_blackwell_narrow_precision_sparse_gemm/84a_blackwell_nvfp4_bf16_sparse_gemm.cu#L118)

<a id="rule-3efb4b6c5dbc1"></a> `84b_blackwell_mixed_mxfp8_bf16_sparse_gemm`。C 的对齐常量 `AlignmentC` 取 `(16 * 8) / cutlass::sizeof_bits<ElementC>::value`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/84_blackwell_narrow_precision_sparse_gemm/84b_blackwell_mixed_mxfp8_bf16_sparse_gemm.cu#L118)

<a id="rule-8018bbdff2825"></a> `84b_blackwell_mixed_mxfp8_bf16_sparse_gemm`。C 的对齐常量 `AlignmentC` 取 `(16 * 8) / cutlass::sizeof_bits<ElementC>::value`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/84_blackwell_narrow_precision_sparse_gemm/84b_blackwell_mixed_mxfp8_bf16_sparse_gemm.cu#L118)

<a id="rule-c7f99bead2e25"></a> `72a_blackwell_nvfp4_bf16_gemm`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/72_blackwell_narrow_precision_gemm/72a_blackwell_nvfp4_bf16_gemm.cu#L110)

<a id="rule-ccc916a936fcf"></a> `72a_blackwell_nvfp4_bf16_gemm`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/72_blackwell_narrow_precision_gemm/72a_blackwell_nvfp4_bf16_gemm.cu#L110)

<a id="rule-398348faffc23"></a> `72a_blackwell_nvfp4_bf16_gemm`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/72_blackwell_narrow_precision_gemm/72a_blackwell_nvfp4_bf16_gemm.cu#L110)

<a id="rule-1ad2b0e7cfef4"></a> `72b_blackwell_nvfp4_nvfp4_gemm`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/72_blackwell_narrow_precision_gemm/72b_blackwell_nvfp4_nvfp4_gemm.cu#L112)

<a id="rule-8e4e4bfbf5561"></a> `72b_blackwell_nvfp4_nvfp4_gemm`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/72_blackwell_narrow_precision_gemm/72b_blackwell_nvfp4_nvfp4_gemm.cu#L112)

<a id="rule-5077c5e3ff906"></a> `72b_blackwell_nvfp4_nvfp4_gemm`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/72_blackwell_narrow_precision_gemm/72b_blackwell_nvfp4_nvfp4_gemm.cu#L112)

<a id="rule-97db6b28630bf"></a> `72c_blackwell_mixed_mxfp8_bf16_gemm`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/72_blackwell_narrow_precision_gemm/72c_blackwell_mixed_mxfp8_bf16_gemm.cu#L111)

<a id="rule-a91824c6912fe"></a> `72c_blackwell_mixed_mxfp8_bf16_gemm`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/72_blackwell_narrow_precision_gemm/72c_blackwell_mixed_mxfp8_bf16_gemm.cu#L111)

<a id="rule-6a92351ceca0f"></a> `72c_blackwell_mixed_mxfp8_bf16_gemm`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/72_blackwell_narrow_precision_gemm/72c_blackwell_mixed_mxfp8_bf16_gemm.cu#L111)

<a id="rule-0a613329867cb"></a> `75_blackwell_grouped_gemm_block_scaled`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L123)

<a id="rule-14e6b1af346f9"></a> `75_blackwell_grouped_gemm_block_scaled`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L123)

<a id="rule-c56e40fb018fa"></a> `75_blackwell_grouped_gemm_block_scaled`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L123)

<a id="rule-ccb89d793578b"></a> `75_blackwell_grouped_gemm_block_scaled`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L123)

<a id="rule-d90c59c016cb8"></a> `75_blackwell_grouped_gemm_block_scaled`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L123)

<a id="rule-f4311495ab93e"></a> `79a_blackwell_geforce_nvfp4_bf16_gemm`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/79_blackwell_geforce_gemm/79a_blackwell_geforce_nvfp4_bf16_gemm.cu#L113)

<a id="rule-c638e637ae257"></a> `79a_blackwell_geforce_nvfp4_bf16_gemm`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/79_blackwell_geforce_gemm/79a_blackwell_geforce_nvfp4_bf16_gemm.cu#L113)

<a id="rule-f95c243fc7d08"></a> `79b_blackwell_geforce_nvfp4_nvfp4_gemm`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/79_blackwell_geforce_gemm/79b_blackwell_geforce_nvfp4_nvfp4_gemm.cu#L114)

<a id="rule-7b8d36f8f6bfa"></a> `79b_blackwell_geforce_nvfp4_nvfp4_gemm`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/79_blackwell_geforce_gemm/79b_blackwell_geforce_nvfp4_nvfp4_gemm.cu#L114)

<a id="rule-dc8e6fe34fb27"></a> `79c_blackwell_geforce_mixed_mxfp8_mxfp6_bf16_gemm`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/79_blackwell_geforce_gemm/79c_blackwell_geforce_mixed_mxfp8_mxfp6_bf16_gemm.cu#L113)

<a id="rule-88c98184cb2b5"></a> `79c_blackwell_geforce_mixed_mxfp8_mxfp6_bf16_gemm`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/79_blackwell_geforce_gemm/79c_blackwell_geforce_mixed_mxfp8_mxfp6_bf16_gemm.cu#L113)

<a id="rule-6e590ee580faa"></a> `79d_blackwell_geforce_nvfp4_grouped_gemm`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/79_blackwell_geforce_gemm/79d_blackwell_geforce_nvfp4_grouped_gemm.cu#L123)

<a id="rule-1f8093c019641"></a> `79d_blackwell_geforce_nvfp4_grouped_gemm`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/79_blackwell_geforce_gemm/79d_blackwell_geforce_nvfp4_grouped_gemm.cu#L123)

<a id="rule-6a3e26403935e"></a> `80a_blackwell_geforce_mxfp8_bf16_sparse_gemm`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/80_blackwell_geforce_sparse_gemm/80a_blackwell_geforce_mxfp8_bf16_sparse_gemm.cu#L98)

<a id="rule-17338ab7378ed"></a> `80a_blackwell_geforce_mxfp8_bf16_sparse_gemm`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/80_blackwell_geforce_sparse_gemm/80a_blackwell_geforce_mxfp8_bf16_sparse_gemm.cu#L98)

<a id="rule-f8155afb008dd"></a> `80b_blackwell_geforce_nvfp4_nvfp4_sparse_gemm`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/80_blackwell_geforce_sparse_gemm/80b_blackwell_geforce_nvfp4_nvfp4_sparse_gemm.cu#L98)

<a id="rule-c2b8ee228d51c"></a> `80b_blackwell_geforce_nvfp4_nvfp4_sparse_gemm`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/80_blackwell_geforce_sparse_gemm/80b_blackwell_geforce_nvfp4_nvfp4_sparse_gemm.cu#L98)

<a id="rule-3357ee8900d03"></a> `82_blackwell_distributed_gemm`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/82_blackwell_distributed_gemm/82_blackwell_distributed_gemm.cu#L172)

<a id="rule-7267e8e987ab5"></a> `82_blackwell_distributed_gemm`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/82_blackwell_distributed_gemm/82_blackwell_distributed_gemm.cu#L172)

<a id="rule-a310387d5aac2"></a> `82_blackwell_distributed_gemm`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/82_blackwell_distributed_gemm/82_blackwell_distributed_gemm.cu#L172)

<a id="rule-05a69a91ade64"></a> `83_blackwell_sparse_gemm`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/83_blackwell_sparse_gemm/83_blackwell_sparse_gemm.cu#L108)

<a id="rule-6ac35b89e5f5f"></a> `83_blackwell_sparse_gemm`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/83_blackwell_sparse_gemm/83_blackwell_sparse_gemm.cu#L108)

<a id="rule-6d24dbf6ea29a"></a> `86_blackwell_mixed_dtype`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/86_blackwell_mixed_dtype_gemm/86_blackwell_mixed_dtype.cu#L101)

<a id="rule-34e8d2144c988"></a> `86_blackwell_mixed_dtype`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/86_blackwell_mixed_dtype_gemm/86_blackwell_mixed_dtype.cu#L101)

<a id="rule-b8a2384822323"></a> `86_blackwell_mixed_dtype`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/86_blackwell_mixed_dtype_gemm/86_blackwell_mixed_dtype.cu#L101)

<a id="rule-9d2893a4e1708"></a> `92_blackwell_moe_gemm_blockscaled_rcgrouped`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_blockscaled_rcgrouped.cu#L118)

<a id="rule-ed63829eacb6b"></a> `92_blackwell_moe_gemm_blockscaled_rcgrouped`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_blockscaled_rcgrouped.cu#L118)

<a id="rule-419acd2606aa0"></a> `84a_blackwell_nvfp4_bf16_sparse_gemm`。D 的对齐常量 `AlignmentD` 取 `(16 * 8) / cutlass::sizeof_bits<ElementD>::value`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/84_blackwell_narrow_precision_sparse_gemm/84a_blackwell_nvfp4_bf16_sparse_gemm.cu#L117)

<a id="rule-3fbc2a5ebe621"></a> `84a_blackwell_nvfp4_bf16_sparse_gemm`。D 的对齐常量 `AlignmentD` 取 `(16 * 8) / cutlass::sizeof_bits<ElementD>::value`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/84_blackwell_narrow_precision_sparse_gemm/84a_blackwell_nvfp4_bf16_sparse_gemm.cu#L117)

<a id="rule-27571532f6ee4"></a> `84b_blackwell_mixed_mxfp8_bf16_sparse_gemm`。D 的对齐常量 `AlignmentD` 取 `(16 * 8) / cutlass::sizeof_bits<ElementD>::value`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/84_blackwell_narrow_precision_sparse_gemm/84b_blackwell_mixed_mxfp8_bf16_sparse_gemm.cu#L117)

<a id="rule-1c0b005d3e105"></a> `84b_blackwell_mixed_mxfp8_bf16_sparse_gemm`。D 的对齐常量 `AlignmentD` 取 `(16 * 8) / cutlass::sizeof_bits<ElementD>::value`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/84_blackwell_narrow_precision_sparse_gemm/84b_blackwell_mixed_mxfp8_bf16_sparse_gemm.cu#L117)

<a id="rule-63ff66ff335ba"></a> `70_blackwell_fp8_gemm`。D 的对齐常量 `AlignmentD` 取 `AlignmentC`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/70_blackwell_gemm/70_blackwell_fp8_gemm.cu#L117)

<a id="rule-715c947df8697"></a> `70_blackwell_fp8_gemm`。D 的对齐常量 `AlignmentD` 取 `AlignmentC`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/70_blackwell_gemm/70_blackwell_fp8_gemm.cu#L117)

<a id="rule-fd0fdbe109a7a"></a> `70_blackwell_fp8_gemm`。D 的对齐常量 `AlignmentD` 取 `AlignmentC`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/70_blackwell_gemm/70_blackwell_fp8_gemm.cu#L117)

<a id="rule-5f33d13d78e83"></a> `81_blackwell_gemm_blockwise`。D 的对齐常量 `AlignmentD` 取 `AlignmentC`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/81_blackwell_gemm_blockwise/81_blackwell_gemm_blockwise.cu#L90)

<a id="rule-fab9a5743c01a"></a> `81_blackwell_gemm_blockwise`。D 的对齐常量 `AlignmentD` 取 `AlignmentC`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/81_blackwell_gemm_blockwise/81_blackwell_gemm_blockwise.cu#L90)

<a id="rule-eb61de65456ae"></a> `81_blackwell_gemm_groupwise`。D 的对齐常量 `AlignmentD` 取 `AlignmentC`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/81_blackwell_gemm_blockwise/81_blackwell_gemm_groupwise.cu#L90)

<a id="rule-6e0688783d79c"></a> `81_blackwell_gemm_groupwise`。D 的对齐常量 `AlignmentD` 取 `AlignmentC`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/81_blackwell_gemm_blockwise/81_blackwell_gemm_groupwise.cu#L90)

<a id="rule-48dc7c3be99bb"></a> `81_blackwell_grouped_gemm_blockwise`。D 的对齐常量 `AlignmentD` 取 `AlignmentC`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/81_blackwell_gemm_blockwise/81_blackwell_grouped_gemm_blockwise.cu#L92)

<a id="rule-72f6a62499f2c"></a> `81_blackwell_grouped_gemm_blockwise`。D 的对齐常量 `AlignmentD` 取 `AlignmentC`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/81_blackwell_gemm_blockwise/81_blackwell_grouped_gemm_blockwise.cu#L92)

<a id="rule-41a0e14b15956"></a> `81_blackwell_grouped_gemm_groupwise`。D 的对齐常量 `AlignmentD` 取 `AlignmentC`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/81_blackwell_gemm_blockwise/81_blackwell_grouped_gemm_groupwise.cu#L92)

<a id="rule-b118820f59a2c"></a> `81_blackwell_grouped_gemm_groupwise`。D 的对齐常量 `AlignmentD` 取 `AlignmentC`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/81_blackwell_gemm_blockwise/81_blackwell_grouped_gemm_groupwise.cu#L92)

<a id="rule-1c9bdcf44c2c7"></a> `87a_blackwell_geforce_fp8_bf16_gemm_blockwise`。D 的对齐常量 `AlignmentD` 取 `AlignmentC`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/87_blackwell_geforce_gemm_blockwise/87a_blackwell_geforce_fp8_bf16_gemm_blockwise.cu#L111)

<a id="rule-95a7984f4037e"></a> `87a_blackwell_geforce_fp8_bf16_gemm_blockwise`。D 的对齐常量 `AlignmentD` 取 `AlignmentC`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/87_blackwell_geforce_gemm_blockwise/87a_blackwell_geforce_fp8_bf16_gemm_blockwise.cu#L111)

<a id="rule-a68cb2e434a99"></a> `87b_blackwell_geforce_fp8_bf16_gemm_groupwise`。D 的对齐常量 `AlignmentD` 取 `AlignmentC`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/87_blackwell_geforce_gemm_blockwise/87b_blackwell_geforce_fp8_bf16_gemm_groupwise.cu#L112)

<a id="rule-98362e2d6a49d"></a> `87b_blackwell_geforce_fp8_bf16_gemm_groupwise`。D 的对齐常量 `AlignmentD` 取 `AlignmentC`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/87_blackwell_geforce_gemm_blockwise/87b_blackwell_geforce_fp8_bf16_gemm_groupwise.cu#L112)

<a id="rule-d8c28db34d391"></a> `87c_blackwell_geforce_fp8_bf16_grouped_gemm_groupwise`。D 的对齐常量 `AlignmentD` 取 `AlignmentC`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/87_blackwell_geforce_gemm_blockwise/87c_blackwell_geforce_fp8_bf16_grouped_gemm_groupwise.cu#L108)

<a id="rule-372cf2fbd1896"></a> `87c_blackwell_geforce_fp8_bf16_grouped_gemm_groupwise`。D 的对齐常量 `AlignmentD` 取 `AlignmentC`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/87_blackwell_geforce_gemm_blockwise/87c_blackwell_geforce_fp8_bf16_grouped_gemm_groupwise.cu#L108)

[返回BLACKWELL 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-2797aa103)
