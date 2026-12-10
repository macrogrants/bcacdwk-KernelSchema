# BLACKWELL · 内核配置如何取值（1）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-d9b32b2619754"></a> `70_blackwell_fp16_gemm`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/70_blackwell_gemm/70_blackwell_fp16_gemm.cu#L96)

<a id="rule-ead17ba931735"></a> `70_blackwell_fp16_gemm`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/70_blackwell_gemm/70_blackwell_fp16_gemm.cu#L96)

<a id="rule-0d7f4326f4885"></a> `70_blackwell_fp16_gemm`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/70_blackwell_gemm/70_blackwell_fp16_gemm.cu#L96)

<a id="rule-1d47df75fa588"></a> `70_blackwell_fp8_gemm`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/70_blackwell_gemm/70_blackwell_fp8_gemm.cu#L103)

<a id="rule-974687c4c82b8"></a> `70_blackwell_fp8_gemm`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/70_blackwell_gemm/70_blackwell_fp8_gemm.cu#L103)

<a id="rule-269651fffdbd4"></a> `70_blackwell_fp8_gemm`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/70_blackwell_gemm/70_blackwell_fp8_gemm.cu#L103)

<a id="rule-564a7dbc85c3c"></a> `blackwell_gemm_preferred_cluster`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/73_blackwell_gemm_preferred_cluster/blackwell_gemm_preferred_cluster.cu#L112)

<a id="rule-7c52e62dce831"></a> `blackwell_gemm_preferred_cluster`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/73_blackwell_gemm_preferred_cluster/blackwell_gemm_preferred_cluster.cu#L112)

<a id="rule-b70baa4d11ff3"></a> `blackwell_gemm_preferred_cluster`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/73_blackwell_gemm_preferred_cluster/blackwell_gemm_preferred_cluster.cu#L112)

<a id="rule-64fcdccd9d788"></a> `blackwell_gemm_streamk`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/74_blackwell_gemm_streamk/blackwell_gemm_streamk.cu#L116)

<a id="rule-70eaf96e80d84"></a> `blackwell_gemm_streamk`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/74_blackwell_gemm_streamk/blackwell_gemm_streamk.cu#L116)

<a id="rule-76b7915bdceff"></a> `blackwell_gemm_streamk`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/74_blackwell_gemm_streamk/blackwell_gemm_streamk.cu#L116)

<a id="rule-819dce56ad87b"></a> `blackwell_gemm_streamk`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/74_blackwell_gemm_streamk/blackwell_gemm_streamk.cu#L116)

<a id="rule-56156ecb0eac5"></a> `75_blackwell_grouped_gemm`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm.cu#L106)

<a id="rule-402aff677e27f"></a> `75_blackwell_grouped_gemm`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm.cu#L106)

<a id="rule-05a70b6fac8d0"></a> `75_blackwell_grouped_gemm`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm.cu#L106)

<a id="rule-4a6f68fa52c0a"></a> `75_blackwell_grouped_gemm`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm.cu#L106)

<a id="rule-b04945ca356f4"></a> `75_blackwell_grouped_gemm`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm.cu#L106)

<a id="rule-dc191c9e51cbe"></a> `78_blackwell_emulated_bf16x9_gemm`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/78_blackwell_emulated_bf16x9_gemm/78_blackwell_emulated_bf16x9_gemm.cu#L91)

<a id="rule-961c97060f039"></a> `78_blackwell_emulated_bf16x9_gemm`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/78_blackwell_emulated_bf16x9_gemm/78_blackwell_emulated_bf16x9_gemm.cu#L91)

<a id="rule-a469658e9dc5c"></a> `78_blackwell_emulated_bf16x9_gemm`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/78_blackwell_emulated_bf16x9_gemm/78_blackwell_emulated_bf16x9_gemm.cu#L91)

<a id="rule-424a95f7b32b2"></a> `81_blackwell_gemm_blockwise`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/81_blackwell_gemm_blockwise/81_blackwell_gemm_blockwise.cu#L76)

<a id="rule-a80eebf258e9b"></a> `81_blackwell_gemm_blockwise`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/81_blackwell_gemm_blockwise/81_blackwell_gemm_blockwise.cu#L76)

<a id="rule-676546ac6d448"></a> `81_blackwell_gemm_groupwise`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/81_blackwell_gemm_blockwise/81_blackwell_gemm_groupwise.cu#L76)

<a id="rule-cd15e55234ce6"></a> `81_blackwell_gemm_groupwise`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/81_blackwell_gemm_blockwise/81_blackwell_gemm_groupwise.cu#L76)

<a id="rule-c322a78ffaa2c"></a> `81_blackwell_grouped_gemm_blockwise`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/81_blackwell_gemm_blockwise/81_blackwell_grouped_gemm_blockwise.cu#L78)

<a id="rule-545a4e73574dc"></a> `81_blackwell_grouped_gemm_blockwise`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/81_blackwell_gemm_blockwise/81_blackwell_grouped_gemm_blockwise.cu#L78)

<a id="rule-a4f2a2f2989e1"></a> `81_blackwell_grouped_gemm_groupwise`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/81_blackwell_gemm_blockwise/81_blackwell_grouped_gemm_groupwise.cu#L78)

<a id="rule-f114d36d14a93"></a> `81_blackwell_grouped_gemm_groupwise`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/81_blackwell_gemm_blockwise/81_blackwell_grouped_gemm_groupwise.cu#L78)

<a id="rule-eb55bc34a49b0"></a> `82_blackwell_distributed_gemm`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/82_blackwell_distributed_gemm/82_blackwell_distributed_gemm.cu#L158)

<a id="rule-c8c48b33c759f"></a> `82_blackwell_distributed_gemm`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/82_blackwell_distributed_gemm/82_blackwell_distributed_gemm.cu#L158)

<a id="rule-1bf4d0c9edea9"></a> `82_blackwell_distributed_gemm`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/82_blackwell_distributed_gemm/82_blackwell_distributed_gemm.cu#L158)

<a id="rule-7c82635342c13"></a> `83_blackwell_sparse_gemm`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/83_blackwell_sparse_gemm/83_blackwell_sparse_gemm.cu#L93)

<a id="rule-2bb97c5262fa0"></a> `83_blackwell_sparse_gemm`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/83_blackwell_sparse_gemm/83_blackwell_sparse_gemm.cu#L93)

<a id="rule-2f231053935cc"></a> `86_blackwell_mixed_dtype`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/86_blackwell_mixed_dtype_gemm/86_blackwell_mixed_dtype.cu#L79)

<a id="rule-302bc71f97121"></a> `86_blackwell_mixed_dtype`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/86_blackwell_mixed_dtype_gemm/86_blackwell_mixed_dtype.cu#L79)

<a id="rule-ee478bef52890"></a> `86_blackwell_mixed_dtype`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/86_blackwell_mixed_dtype_gemm/86_blackwell_mixed_dtype.cu#L79)

<a id="rule-b16c4656557d3"></a> `87a_blackwell_geforce_fp8_bf16_gemm_blockwise`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/87_blackwell_geforce_gemm_blockwise/87a_blackwell_geforce_fp8_bf16_gemm_blockwise.cu#L97)

<a id="rule-e0ec83a770b1b"></a> `87a_blackwell_geforce_fp8_bf16_gemm_blockwise`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/87_blackwell_geforce_gemm_blockwise/87a_blackwell_geforce_fp8_bf16_gemm_blockwise.cu#L97)

<a id="rule-4c71ea6b1b991"></a> `87b_blackwell_geforce_fp8_bf16_gemm_groupwise`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/87_blackwell_geforce_gemm_blockwise/87b_blackwell_geforce_fp8_bf16_gemm_groupwise.cu#L98)

<a id="rule-ac54738f4d4b4"></a> `87b_blackwell_geforce_fp8_bf16_gemm_groupwise`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/87_blackwell_geforce_gemm_blockwise/87b_blackwell_geforce_fp8_bf16_gemm_groupwise.cu#L98)

<a id="rule-6ff2cd0bb286d"></a> `87c_blackwell_geforce_fp8_bf16_grouped_gemm_groupwise`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/87_blackwell_geforce_gemm_blockwise/87c_blackwell_geforce_fp8_bf16_grouped_gemm_groupwise.cu#L94)

<a id="rule-2d81656b8e62b"></a> `87c_blackwell_geforce_fp8_bf16_grouped_gemm_groupwise`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/87_blackwell_geforce_gemm_blockwise/87c_blackwell_geforce_fp8_bf16_grouped_gemm_groupwise.cu#L94)

<a id="rule-7e2bf4f74588c"></a> `92_blackwell_moe_gemm_rcgrouped`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_rcgrouped.cu#L108)

<a id="rule-b3a74067302e1"></a> `92_blackwell_moe_gemm_rcgrouped`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_rcgrouped.cu#L108)

<a id="rule-015bdf54576a2"></a> `76_blackwell_conv_dgrad`。A 的元素对齐 `AlignmentAct` 取 `128 / cutlass::sizeof_bits<ElementAct>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/76_blackwell_conv/76_blackwell_conv_dgrad.cu#L93)

<a id="rule-3ba80f3ec84d9"></a> `76_blackwell_conv_dgrad`。A 的元素对齐 `AlignmentAct` 取 `128 / cutlass::sizeof_bits<ElementAct>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/76_blackwell_conv/76_blackwell_conv_dgrad.cu#L93)

<a id="rule-94ab02cedadb8"></a> `76_blackwell_conv_dgrad`。A 的元素对齐 `AlignmentAct` 取 `128 / cutlass::sizeof_bits<ElementAct>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/76_blackwell_conv/76_blackwell_conv_dgrad.cu#L93)

<a id="rule-fd21110ec7d3e"></a> `76_blackwell_conv_fprop`。A 的元素对齐 `AlignmentAct` 取 `128 / cutlass::sizeof_bits<ElementAct>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/76_blackwell_conv/76_blackwell_conv_fprop.cu#L93)

<a id="rule-8f01911bad024"></a> `76_blackwell_conv_fprop`。A 的元素对齐 `AlignmentAct` 取 `128 / cutlass::sizeof_bits<ElementAct>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/76_blackwell_conv/76_blackwell_conv_fprop.cu#L93)

<a id="rule-a03d6a9c91449"></a> `76_blackwell_conv_fprop`。A 的元素对齐 `AlignmentAct` 取 `128 / cutlass::sizeof_bits<ElementAct>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/76_blackwell_conv/76_blackwell_conv_fprop.cu#L93)

<a id="rule-039fdadc58154"></a> `76_blackwell_conv_wgrad`。A 的元素对齐 `AlignmentAct` 取 `128 / cutlass::sizeof_bits<ElementAct>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/76_blackwell_conv/76_blackwell_conv_wgrad.cu#L93)

<a id="rule-14639eb04cd0b"></a> `76_blackwell_conv_wgrad`。A 的元素对齐 `AlignmentAct` 取 `128 / cutlass::sizeof_bits<ElementAct>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/76_blackwell_conv/76_blackwell_conv_wgrad.cu#L93)

<a id="rule-257353326b8d5"></a> `76_blackwell_conv_wgrad`。A 的元素对齐 `AlignmentAct` 取 `128 / cutlass::sizeof_bits<ElementAct>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/76_blackwell_conv/76_blackwell_conv_wgrad.cu#L93)

<a id="rule-19153037dcfeb"></a> `72c_blackwell_mixed_mxfp8_bf16_gemm`。A 的对齐常量 `AlignmentA` 取 `16`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/72_blackwell_narrow_precision_gemm/72c_blackwell_mixed_mxfp8_bf16_gemm.cu#L99)

<a id="rule-2ea975a55766a"></a> `72c_blackwell_mixed_mxfp8_bf16_gemm`。A 的对齐常量 `AlignmentA` 取 `16`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/72_blackwell_narrow_precision_gemm/72c_blackwell_mixed_mxfp8_bf16_gemm.cu#L99)

<a id="rule-2cd6d530e69e2"></a> `72c_blackwell_mixed_mxfp8_bf16_gemm`。A 的对齐常量 `AlignmentA` 取 `16`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/72_blackwell_narrow_precision_gemm/72c_blackwell_mixed_mxfp8_bf16_gemm.cu#L99)

<a id="rule-1d04a66da76e9"></a> `79c_blackwell_geforce_mixed_mxfp8_mxfp6_bf16_gemm`。A 的对齐常量 `AlignmentA` 取 `16`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/79_blackwell_geforce_gemm/79c_blackwell_geforce_mixed_mxfp8_mxfp6_bf16_gemm.cu#L101)

<a id="rule-7c7529d83bf78"></a> `79c_blackwell_geforce_mixed_mxfp8_mxfp6_bf16_gemm`。A 的对齐常量 `AlignmentA` 取 `16`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/79_blackwell_geforce_gemm/79c_blackwell_geforce_mixed_mxfp8_mxfp6_bf16_gemm.cu#L101)

<a id="rule-098e2c9f22f14"></a> `92_blackwell_moe_gemm_blockscaled_rcgrouped`。A 的对齐常量 `AlignmentA` 取 `16`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_blockscaled_rcgrouped.cu#L107)

<a id="rule-fbb186811dcd4"></a> `92_blackwell_moe_gemm_blockscaled_rcgrouped`。A 的对齐常量 `AlignmentA` 取 `16`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_blockscaled_rcgrouped.cu#L107)

<a id="rule-3c52909727d26"></a> `72a_blackwell_nvfp4_bf16_gemm`。A 的对齐常量 `AlignmentA` 取 `32`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/72_blackwell_narrow_precision_gemm/72a_blackwell_nvfp4_bf16_gemm.cu#L98)

<a id="rule-4e2ea116dd100"></a> `72a_blackwell_nvfp4_bf16_gemm`。A 的对齐常量 `AlignmentA` 取 `32`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/72_blackwell_narrow_precision_gemm/72a_blackwell_nvfp4_bf16_gemm.cu#L98)

<a id="rule-05da59c493271"></a> `72a_blackwell_nvfp4_bf16_gemm`。A 的对齐常量 `AlignmentA` 取 `32`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/72_blackwell_narrow_precision_gemm/72a_blackwell_nvfp4_bf16_gemm.cu#L98)

<a id="rule-1e16fdeb21912"></a> `72b_blackwell_nvfp4_nvfp4_gemm`。A 的对齐常量 `AlignmentA` 取 `32`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/72_blackwell_narrow_precision_gemm/72b_blackwell_nvfp4_nvfp4_gemm.cu#L97)

<a id="rule-4abec5c775240"></a> `72b_blackwell_nvfp4_nvfp4_gemm`。A 的对齐常量 `AlignmentA` 取 `32`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/72_blackwell_narrow_precision_gemm/72b_blackwell_nvfp4_nvfp4_gemm.cu#L97)

<a id="rule-8df13c323e973"></a> `72b_blackwell_nvfp4_nvfp4_gemm`。A 的对齐常量 `AlignmentA` 取 `32`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/72_blackwell_narrow_precision_gemm/72b_blackwell_nvfp4_nvfp4_gemm.cu#L97)

<a id="rule-a46a7e37af8c0"></a> `75_blackwell_grouped_gemm_block_scaled`。A 的对齐常量 `AlignmentA` 取 `32`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L112)

<a id="rule-6af1ca5b73cc2"></a> `75_blackwell_grouped_gemm_block_scaled`。A 的对齐常量 `AlignmentA` 取 `32`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L112)

<a id="rule-1b6117be0bf00"></a> `75_blackwell_grouped_gemm_block_scaled`。A 的对齐常量 `AlignmentA` 取 `32`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L112)

<a id="rule-dc0e87a5e0ef3"></a> `75_blackwell_grouped_gemm_block_scaled`。A 的对齐常量 `AlignmentA` 取 `32`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L112)

<a id="rule-89260c00d2aac"></a> `75_blackwell_grouped_gemm_block_scaled`。A 的对齐常量 `AlignmentA` 取 `32`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L112)

<a id="rule-ebc18b9c9fe37"></a> `79a_blackwell_geforce_nvfp4_bf16_gemm`。A 的对齐常量 `AlignmentA` 取 `32`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/79_blackwell_geforce_gemm/79a_blackwell_geforce_nvfp4_bf16_gemm.cu#L101)

<a id="rule-2693dddab4456"></a> `79a_blackwell_geforce_nvfp4_bf16_gemm`。A 的对齐常量 `AlignmentA` 取 `32`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/79_blackwell_geforce_gemm/79a_blackwell_geforce_nvfp4_bf16_gemm.cu#L101)

<a id="rule-eded2d5fae183"></a> `79b_blackwell_geforce_nvfp4_nvfp4_gemm`。A 的对齐常量 `AlignmentA` 取 `32`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/79_blackwell_geforce_gemm/79b_blackwell_geforce_nvfp4_nvfp4_gemm.cu#L99)

<a id="rule-abd40c14a0d51"></a> `79b_blackwell_geforce_nvfp4_nvfp4_gemm`。A 的对齐常量 `AlignmentA` 取 `32`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/79_blackwell_geforce_gemm/79b_blackwell_geforce_nvfp4_nvfp4_gemm.cu#L99)

<a id="rule-7f61b1e115b28"></a> `79d_blackwell_geforce_nvfp4_grouped_gemm`。A 的对齐常量 `AlignmentA` 取 `32`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/79_blackwell_geforce_gemm/79d_blackwell_geforce_nvfp4_grouped_gemm.cu#L107)

<a id="rule-9b00d264b2218"></a> `79d_blackwell_geforce_nvfp4_grouped_gemm`。A 的对齐常量 `AlignmentA` 取 `32`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/79_blackwell_geforce_gemm/79d_blackwell_geforce_nvfp4_grouped_gemm.cu#L107)

<a id="rule-4ce93103ed6db"></a> `80a_blackwell_geforce_mxfp8_bf16_sparse_gemm`。A 的对齐常量 `AlignmentA` 取 `32`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/80_blackwell_geforce_sparse_gemm/80a_blackwell_geforce_mxfp8_bf16_sparse_gemm.cu#L88)

<a id="rule-8b68b4171f58b"></a> `80a_blackwell_geforce_mxfp8_bf16_sparse_gemm`。A 的对齐常量 `AlignmentA` 取 `32`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/80_blackwell_geforce_sparse_gemm/80a_blackwell_geforce_mxfp8_bf16_sparse_gemm.cu#L88)

<a id="rule-97bcc9a7dd25d"></a> `80b_blackwell_geforce_nvfp4_nvfp4_sparse_gemm`。A 的对齐常量 `AlignmentA` 取 `64`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/80_blackwell_geforce_sparse_gemm/80b_blackwell_geforce_nvfp4_nvfp4_sparse_gemm.cu#L88)

<a id="rule-dab8bb7ca4b01"></a> `80b_blackwell_geforce_nvfp4_nvfp4_sparse_gemm`。A 的对齐常量 `AlignmentA` 取 `64`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/80_blackwell_geforce_sparse_gemm/80b_blackwell_geforce_nvfp4_nvfp4_sparse_gemm.cu#L88)

<a id="rule-19dcedd3aa6c8"></a> `84a_blackwell_nvfp4_bf16_sparse_gemm`。A 的对齐常量 `AlignmentA` 取 `64`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/84_blackwell_narrow_precision_sparse_gemm/84a_blackwell_nvfp4_bf16_sparse_gemm.cu#L97)

<a id="rule-0857b281b986b"></a> `84a_blackwell_nvfp4_bf16_sparse_gemm`。A 的对齐常量 `AlignmentA` 取 `64`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/84_blackwell_narrow_precision_sparse_gemm/84a_blackwell_nvfp4_bf16_sparse_gemm.cu#L97)

<a id="rule-9d12cd0c2e009"></a> `84b_blackwell_mixed_mxfp8_bf16_sparse_gemm`。A 的对齐常量 `AlignmentA` 取 `64`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/84_blackwell_narrow_precision_sparse_gemm/84b_blackwell_mixed_mxfp8_bf16_sparse_gemm.cu#L97)

<a id="rule-fa5bb97f98f04"></a> `84b_blackwell_mixed_mxfp8_bf16_sparse_gemm`。A 的对齐常量 `AlignmentA` 取 `64`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/84_blackwell_narrow_precision_sparse_gemm/84b_blackwell_mixed_mxfp8_bf16_sparse_gemm.cu#L97)

<a id="rule-ced660ce80a3c"></a> `70_blackwell_fp16_gemm`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/70_blackwell_gemm/70_blackwell_fp16_gemm.cu#L101)

<a id="rule-c0f67da11a85a"></a> `70_blackwell_fp16_gemm`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/70_blackwell_gemm/70_blackwell_fp16_gemm.cu#L101)

<a id="rule-eb6ad21c7ad88"></a> `70_blackwell_fp16_gemm`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/70_blackwell_gemm/70_blackwell_fp16_gemm.cu#L101)

<a id="rule-46e13c77f7c63"></a> `70_blackwell_fp8_gemm`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/70_blackwell_gemm/70_blackwell_fp8_gemm.cu#L108)

<a id="rule-a71a313483b21"></a> `70_blackwell_fp8_gemm`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/70_blackwell_gemm/70_blackwell_fp8_gemm.cu#L108)

<a id="rule-97d2b2bf173d8"></a> `70_blackwell_fp8_gemm`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/70_blackwell_gemm/70_blackwell_fp8_gemm.cu#L108)

<a id="rule-c34f30b519ec1"></a> `blackwell_gemm_preferred_cluster`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/73_blackwell_gemm_preferred_cluster/blackwell_gemm_preferred_cluster.cu#L117)

<a id="rule-d2d4112d9ecfe"></a> `blackwell_gemm_preferred_cluster`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/73_blackwell_gemm_preferred_cluster/blackwell_gemm_preferred_cluster.cu#L117)

<a id="rule-e6babafebd81d"></a> `blackwell_gemm_preferred_cluster`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/73_blackwell_gemm_preferred_cluster/blackwell_gemm_preferred_cluster.cu#L117)

<a id="rule-c86c605ac1531"></a> `blackwell_gemm_streamk`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/74_blackwell_gemm_streamk/blackwell_gemm_streamk.cu#L121)

<a id="rule-49bf51c3b05dc"></a> `blackwell_gemm_streamk`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/74_blackwell_gemm_streamk/blackwell_gemm_streamk.cu#L121)

<a id="rule-280919ac9bafa"></a> `blackwell_gemm_streamk`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/74_blackwell_gemm_streamk/blackwell_gemm_streamk.cu#L121)

<a id="rule-1a9a37bd98dd3"></a> `blackwell_gemm_streamk`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/74_blackwell_gemm_streamk/blackwell_gemm_streamk.cu#L121)

<a id="rule-d229d2b490cde"></a> `75_blackwell_grouped_gemm`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm.cu#L110)

[返回BLACKWELL 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-2797aa103)
