# PORTABLE · 内核配置如何取值（79）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-9428deaff852c"></a> `GenerateSM90_Conv3x`。计数 `warp_count` 取 `[4, 1, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L10775)

<a id="rule-b6e3127726649"></a> `GenerateSM90_Conv3x`。计数 `warp_count` 取 `[4, 1, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L12437)

<a id="rule-0efd22ce58701"></a> `GenerateSM90_Conv3x`。计数 `warp_count` 取 `[4, 1, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L12134)

<a id="rule-b27fea5953d10"></a> `GenerateSM90_Conv3x`。计数 `warp_count` 取 `[4, 1, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L12404)

<a id="rule-373830e32f52b"></a> `GenerateSM90_Conv3x`。计数 `warp_count` 取 `[4, 1, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L9265)

<a id="rule-d7fb7e93f1ba9"></a> `GenerateSM90_Conv3x`。计数 `warp_count` 取 `[4, 1, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L12134)

<a id="rule-b41f0e9cc8280"></a> `GenerateSM90_Conv3x`。计数 `warp_count` 取 `[4, 1, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L12414)

<a id="rule-d52a5e2e8d506"></a> `GenerateSM90_Conv3x`。调度 `tile_schedulers` 取 `(TileSchedulerType.Default,)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L10784)

<a id="rule-6b67ef52a207b"></a> `GenerateSM90_Conv3x`。调度 `tile_schedulers` 取 `(TileSchedulerType.Default,)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L12446)

<a id="rule-24818563ac148"></a> `GenerateSM90_Conv3x`。调度 `tile_schedulers` 取 `(TileSchedulerType.Default,)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L12143)

<a id="rule-b011f3c221a0f"></a> `GenerateSM90_Conv3x`。调度 `tile_schedulers` 取 `(TileSchedulerType.Default,)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L12413)

<a id="rule-0366f205dc02e"></a> `GenerateSM90_Conv3x`。调度 `tile_schedulers` 取 `(TileSchedulerType.Default,)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L9274)

<a id="rule-651b0d4877a74"></a> `GenerateSM90_Conv3x`。调度 `tile_schedulers` 取 `(TileSchedulerType.Default,)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L12143)

<a id="rule-19cbb60d7f971"></a> `GenerateSM90_Conv3x`。调度 `tile_schedulers` 取 `(TileSchedulerType.Default,)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L12423)

<a id="rule-7bb9f6ce69ce3"></a> `GenerateSM90_SparseTensorOp_fp8_WGMMA_gemm`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, 32], [LayoutType.ColumnMajor, 16], [LayoutType.ColumnMajor, 1]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L6063)

<a id="rule-42f4718bc3411"></a> `GenerateSM90_SparseTensorOp_fp8_WGMMA_gemm`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, 32], [LayoutType.ColumnMajor, 16], [LayoutType.ColumnMajor, 1]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L6080)

<a id="rule-fe1a4462bddb2"></a> `GenerateSM90_SparseTensorOp_fp8_WGMMA_gemm`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, 32], [LayoutType.ColumnMajor, 16], [LayoutType.ColumnMajor, 1]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L6080)

<a id="rule-dc8e14ee82778"></a> `GenerateSM90_SparseTensorOp_fp8_WGMMA_gemm`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, 32], [LayoutType.ColumnMajor, 16], [LayoutType.ColumnMajor, 1]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L6080)

<a id="rule-8c185b059715d"></a> `GenerateSM90_SparseTensorOp_fp8_WGMMA_gemm`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, 32], [LayoutType.ColumnMajor, 16], [LayoutType.ColumnMajor, 1]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L5983)

<a id="rule-7d7f5c2d3039b"></a> `GenerateSM90_SparseTensorOp_fp8_WGMMA_gemm`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, 32], [LayoutType.ColumnMajor, 16], [LayoutType.ColumnMajor, 1]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L6080)

<a id="rule-1bffcff921194"></a> `GenerateSM90_SparseTensorOp_fp8_WGMMA_gemm`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, 32], [LayoutType.ColumnMajor, 16], [LayoutType.ColumnMajor, 1]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L6080)

<a id="rule-7e461e8be8f1e"></a> `GenerateSM90_SparseTensorOp_int8_WGMMA_gemm`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, 32], [LayoutType.ColumnMajor, 16], [LayoutType.ColumnMajor, 16]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L5712)

<a id="rule-17c68877a3bec"></a> `GenerateSM90_SparseTensorOp_int8_WGMMA_gemm`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, 32], [LayoutType.ColumnMajor, 16], [LayoutType.ColumnMajor, 16]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L5712)

<a id="rule-0b920acbff628"></a> `GenerateSM90_SparseTensorOp_int8_WGMMA_gemm`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, 32], [LayoutType.ColumnMajor, 16], [LayoutType.ColumnMajor, 16]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L5712)

<a id="rule-9de68d610f245"></a> `GenerateSM90_SparseTensorOp_int8_WGMMA_gemm`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, 32], [LayoutType.ColumnMajor, 16], [LayoutType.ColumnMajor, 16]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L5712)

<a id="rule-119baf67f91f8"></a> `GenerateSM90_SparseTensorOp_int8_WGMMA_gemm`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, 32], [LayoutType.ColumnMajor, 16], [LayoutType.ColumnMajor, 16]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L5719)

<a id="rule-29a8fe15214a8"></a> `GenerateSM90_SparseTensorOp_int8_WGMMA_gemm`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, 32], [LayoutType.ColumnMajor, 16], [LayoutType.ColumnMajor, 16]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L5712)

<a id="rule-57caa27ae26fd"></a> `GenerateSM90_SparseTensorOp_int8_WGMMA_gemm`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, 32], [LayoutType.ColumnMajor, 16], [LayoutType.ColumnMajor, 16]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L5712)

<a id="rule-f1ee54b16e0c8"></a> `GenerateSM90_SparseTensorOp_tf32_WGMMA_gemm`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, 8], [LayoutType.ColumnMajor, 4], [LayoutType.ColumnMajor, 4]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L5553)

<a id="rule-86973b03d81af"></a> `GenerateSM90_SparseTensorOp_tf32_WGMMA_gemm`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, 8], [LayoutType.ColumnMajor, 4], [LayoutType.ColumnMajor, 4]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L5553)

<a id="rule-eceb49bf853b8"></a> `GenerateSM90_SparseTensorOp_tf32_WGMMA_gemm`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, 8], [LayoutType.ColumnMajor, 4], [LayoutType.ColumnMajor, 4]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L5553)

<a id="rule-c8922b28f8a71"></a> `GenerateSM90_SparseTensorOp_tf32_WGMMA_gemm`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, 8], [LayoutType.ColumnMajor, 4], [LayoutType.ColumnMajor, 4]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L5553)

<a id="rule-e9f4e22bcf620"></a> `GenerateSM90_SparseTensorOp_tf32_WGMMA_gemm`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, 8], [LayoutType.ColumnMajor, 4], [LayoutType.ColumnMajor, 4]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L5560)

<a id="rule-a5869f35a4c5e"></a> `GenerateSM90_SparseTensorOp_tf32_WGMMA_gemm`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, 8], [LayoutType.ColumnMajor, 4], [LayoutType.ColumnMajor, 4]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L5553)

<a id="rule-ea3c84be33e95"></a> `GenerateSM90_SparseTensorOp_tf32_WGMMA_gemm`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, 8], [LayoutType.ColumnMajor, 4], [LayoutType.ColumnMajor, 4]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L5553)

<a id="rule-95aaa8bfe9112"></a> `GenerateSM90_TensorOp_1684`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L6142)

<a id="rule-e90e499768268"></a> `GenerateSM90_TensorOp_1684`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L6159)

<a id="rule-5037a5113c11b"></a> `GenerateSM90_TensorOp_1684`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L6159)

<a id="rule-0291586d5dc3e"></a> `GenerateSM90_TensorOp_1684`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L6159)

<a id="rule-6f671f47c3962"></a> `GenerateSM90_TensorOp_1684`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L6062)

<a id="rule-5a883ce43e54a"></a> `GenerateSM90_TensorOp_1684`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L6159)

<a id="rule-1e77a1d05f728"></a> `GenerateSM90_TensorOp_1684`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L6159)

<a id="rule-fbd1f7862b366"></a> `GenerateSM90_TensorOp_1684_complex`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L6190)

<a id="rule-ce0945c0f877d"></a> `GenerateSM90_TensorOp_1684_complex`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L6207)

<a id="rule-f4927966188f3"></a> `GenerateSM90_TensorOp_1684_complex`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L6207)

<a id="rule-1bc76d2bf4c6d"></a> `GenerateSM90_TensorOp_1684_complex`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L6207)

<a id="rule-6eefd25828934"></a> `GenerateSM90_TensorOp_1684_complex`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L6110)

<a id="rule-da8855e7c7920"></a> `GenerateSM90_TensorOp_1684_complex`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L6207)

<a id="rule-5726ee4f650ef"></a> `GenerateSM90_TensorOp_1684_complex`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L6207)

<a id="rule-020c3e53fbd8e"></a> `GenerateSM90_TensorOp_1684_complex_gaussian`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L6247)

<a id="rule-703c30b540089"></a> `GenerateSM90_TensorOp_1684_complex_gaussian`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L6264)

<a id="rule-3a7d92e2d5f55"></a> `GenerateSM90_TensorOp_1684_complex_gaussian`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L6264)

<a id="rule-01f0fb0af423a"></a> `GenerateSM90_TensorOp_1684_complex_gaussian`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L6264)

<a id="rule-d56dc3c40dbd3"></a> `GenerateSM90_TensorOp_1684_complex_gaussian`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L6167)

<a id="rule-f12aab79504e6"></a> `GenerateSM90_TensorOp_1684_complex_gaussian`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L6264)

<a id="rule-f39de9dadb11b"></a> `GenerateSM90_TensorOp_1684_complex_gaussian`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L6264)

<a id="rule-aa559576abd49"></a> `GenerateSM90_TensorOp_1684_rank_k`。坐标布局 `layouts` 取 `[(LayoutType.ColumnMajor, LayoutType.ColumnMajor), (LayoutType.RowMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L6277)

<a id="rule-a16dccf5e19d9"></a> `GenerateSM90_TensorOp_1684_rank_k`。坐标布局 `layouts` 取 `[(LayoutType.ColumnMajor, LayoutType.ColumnMajor), (LayoutType.RowMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L6294)

<a id="rule-8ff779e57bad7"></a> `GenerateSM90_TensorOp_1684_rank_k`。坐标布局 `layouts` 取 `[(LayoutType.ColumnMajor, LayoutType.ColumnMajor), (LayoutType.RowMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L6294)

<a id="rule-ad66ad5e9cbc5"></a> `GenerateSM90_TensorOp_1684_rank_k`。坐标布局 `layouts` 取 `[(LayoutType.ColumnMajor, LayoutType.ColumnMajor), (LayoutType.RowMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L6294)

<a id="rule-2a54e31ab6106"></a> `GenerateSM90_TensorOp_1684_rank_k`。坐标布局 `layouts` 取 `[(LayoutType.ColumnMajor, LayoutType.ColumnMajor), (LayoutType.RowMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L6197)

<a id="rule-22d9bfa55f3d8"></a> `GenerateSM90_TensorOp_1684_rank_k`。坐标布局 `layouts` 取 `[(LayoutType.ColumnMajor, LayoutType.ColumnMajor), (LayoutType.RowMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L6294)

<a id="rule-583d7e75a7f10"></a> `GenerateSM90_TensorOp_1684_rank_k`。坐标布局 `layouts` 取 `[(LayoutType.ColumnMajor, LayoutType.ColumnMajor), (LayoutType.RowMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L6294)

<a id="rule-e8f83658856a2"></a> `GenerateSM90_TensorOp_1684_rank_k`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L6296)

<a id="rule-8c436e1c17535"></a> `GenerateSM90_TensorOp_1684_rank_k`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L6313)

<a id="rule-606bb8faca326"></a> `GenerateSM90_TensorOp_1684_rank_k`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L6313)

<a id="rule-12f0d9e5ed7cc"></a> `GenerateSM90_TensorOp_1684_rank_k`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L6313)

<a id="rule-7f6655c39517a"></a> `GenerateSM90_TensorOp_1684_rank_k`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L6216)

<a id="rule-cd0110dd42b29"></a> `GenerateSM90_TensorOp_1684_rank_k`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L6313)

<a id="rule-8b5f3c7a6790e"></a> `GenerateSM90_TensorOp_1684_rank_k`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L6313)

<a id="rule-bc7c4c21bc7aa"></a> `GenerateSM90_TensorOp_1684_rank_k_complex`。坐标布局 `layouts` 取 `[(LayoutType.ColumnMajor, LayoutType.ColumnMajor), (LayoutType.RowMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L6322)

<a id="rule-8ae5a4521bb71"></a> `GenerateSM90_TensorOp_1684_rank_k_complex`。坐标布局 `layouts` 取 `[(LayoutType.ColumnMajor, LayoutType.ColumnMajor), (LayoutType.RowMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L6339)

<a id="rule-bb2862983ce7e"></a> `GenerateSM90_TensorOp_1684_rank_k_complex`。坐标布局 `layouts` 取 `[(LayoutType.ColumnMajor, LayoutType.ColumnMajor), (LayoutType.RowMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L6339)

<a id="rule-35f7bf92325a5"></a> `GenerateSM90_TensorOp_1684_rank_k_complex`。坐标布局 `layouts` 取 `[(LayoutType.ColumnMajor, LayoutType.ColumnMajor), (LayoutType.RowMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L6339)

<a id="rule-6cb6354ee2d98"></a> `GenerateSM90_TensorOp_1684_rank_k_complex`。坐标布局 `layouts` 取 `[(LayoutType.ColumnMajor, LayoutType.ColumnMajor), (LayoutType.RowMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L6242)

<a id="rule-4f88a72462684"></a> `GenerateSM90_TensorOp_1684_rank_k_complex`。坐标布局 `layouts` 取 `[(LayoutType.ColumnMajor, LayoutType.ColumnMajor), (LayoutType.RowMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L6339)

<a id="rule-cf82fc92d91ee"></a> `GenerateSM90_TensorOp_1684_rank_k_complex`。坐标布局 `layouts` 取 `[(LayoutType.ColumnMajor, LayoutType.ColumnMajor), (LayoutType.RowMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L6339)

<a id="rule-c452dc747541a"></a> `GenerateSM90_TensorOp_1684_rank_k_complex`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L6341)

<a id="rule-74e26ea84fdd2"></a> `GenerateSM90_TensorOp_1684_rank_k_complex`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L6358)

<a id="rule-6a930bbdd8136"></a> `GenerateSM90_TensorOp_1684_rank_k_complex`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L6358)

<a id="rule-5056b4b2cf64d"></a> `GenerateSM90_TensorOp_1684_rank_k_complex`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L6358)

<a id="rule-ba86ab17509f8"></a> `GenerateSM90_TensorOp_1684_rank_k_complex`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L6261)

<a id="rule-f7ec49dafd529"></a> `GenerateSM90_TensorOp_1684_rank_k_complex`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L6358)

<a id="rule-b7460451ab28e"></a> `GenerateSM90_TensorOp_1684_rank_k_complex`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L6358)

<a id="rule-474f5dea5023e"></a> `GenerateSM90_TensorOp_1684_rank_k_complex_gaussian`。坐标布局 `layouts` 取 `[(LayoutType.ColumnMajor, LayoutType.ColumnMajor), (LayoutType.RowMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L6372)

<a id="rule-6a14459821864"></a> `GenerateSM90_TensorOp_1684_rank_k_complex_gaussian`。坐标布局 `layouts` 取 `[(LayoutType.ColumnMajor, LayoutType.ColumnMajor), (LayoutType.RowMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L6389)

<a id="rule-c9cc79a46a07f"></a> `GenerateSM90_TensorOp_1684_rank_k_complex_gaussian`。坐标布局 `layouts` 取 `[(LayoutType.ColumnMajor, LayoutType.ColumnMajor), (LayoutType.RowMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L6389)

<a id="rule-e20a0e2102499"></a> `GenerateSM90_TensorOp_1684_rank_k_complex_gaussian`。坐标布局 `layouts` 取 `[(LayoutType.ColumnMajor, LayoutType.ColumnMajor), (LayoutType.RowMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L6389)

<a id="rule-d05497c1fccdf"></a> `GenerateSM90_TensorOp_1684_rank_k_complex_gaussian`。坐标布局 `layouts` 取 `[(LayoutType.ColumnMajor, LayoutType.ColumnMajor), (LayoutType.RowMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L6292)

<a id="rule-d0ffd7d986e18"></a> `GenerateSM90_TensorOp_1684_rank_k_complex_gaussian`。坐标布局 `layouts` 取 `[(LayoutType.ColumnMajor, LayoutType.ColumnMajor), (LayoutType.RowMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L6389)

<a id="rule-1600fcd0c1ecd"></a> `GenerateSM90_TensorOp_1684_rank_k_complex_gaussian`。坐标布局 `layouts` 取 `[(LayoutType.ColumnMajor, LayoutType.ColumnMajor), (LayoutType.RowMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L6389)

<a id="rule-9d50d286690b5"></a> `GenerateSM90_TensorOp_1684_rank_k_complex_gaussian`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L6391)

<a id="rule-860f5a6314f1c"></a> `GenerateSM90_TensorOp_1684_rank_k_complex_gaussian`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L6408)

<a id="rule-7f411fb610862"></a> `GenerateSM90_TensorOp_1684_rank_k_complex_gaussian`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L6408)

<a id="rule-a2b1788c1403a"></a> `GenerateSM90_TensorOp_1684_rank_k_complex_gaussian`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L6408)

<a id="rule-63171f59594c4"></a> `GenerateSM90_TensorOp_1684_rank_k_complex_gaussian`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L6311)

<a id="rule-ebc9f991bcf00"></a> `GenerateSM90_TensorOp_1684_rank_k_complex_gaussian`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L6408)

<a id="rule-d07b03f0bb1c3"></a> `GenerateSM90_TensorOp_1684_rank_k_complex_gaussian`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L6408)

<a id="rule-0e73a3aa024d7"></a> `GenerateSM90_TensorOp_1684_symm`。坐标布局 `layouts` 取 `[(LayoutType.ColumnMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L6574)

<a id="rule-5df7cf9aecaae"></a> `GenerateSM90_TensorOp_1684_symm`。坐标布局 `layouts` 取 `[(LayoutType.ColumnMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L6591)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
