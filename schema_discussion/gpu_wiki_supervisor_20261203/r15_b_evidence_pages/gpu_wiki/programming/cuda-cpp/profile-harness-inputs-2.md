# 已有采集脚本怎样选择测量范围（2）

复用已有作者配方时先核脚本真正读取的参数；程序参数、独立测量结果与一份可导入报告各保留其本身的证据。

<a id="method-96a36b25653b05"></a> 本版程序给出的调用/采集参数：A/B 表示 `--ab_dtype Float16`；累加表示 `--acc_dtype Float32`；MMA tile 的 M/N `--mma_tiler_mn 256,128`；cluster 的 M/N `--cluster_shape_mn 2,1`；问题的 M、N、K、L `--mnkl 8192,8192,8192,1`；预热迭代数 `--warmup_iterations 1`；计时迭代次数 `--iterations 10`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/examples/python/CuTeDSL/blackwell/dense_gemm_persistent_prefetch.py#L118)

<a id="method-2dc543bcfc7e33"></a> 本版程序给出的调用/采集参数：A/B 表示 `--ab_dtype Float16`；累加表示 `--acc_dtype Float32`；MMA tile 的 M/N `--mma_tiler_mn 256,128`；cluster 的 M/N `--cluster_shape_mn 2,1`；问题的 M、N、K、L `--mnkl 8192,8192,8192,1`；预热迭代数 `--warmup_iterations 1`；计时迭代次数 `--iterations 10`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/python/CuTeDSL/blackwell/dense_gemm_persistent_prefetch.py#L118)

<a id="method-396c2615948eeb"></a> 本版程序给出的调用/采集参数：A/B 表示 `--ab_dtype Float16`；累加表示 `--acc_dtype Float32`；MMA tile 的 M/N `--mma_tiler_mn 256,128`；cluster 的 M/N `--cluster_shape_mn 2,1`；问题的 M、N、K、L `--mnkl 8192,8192,8192,1`；预热迭代数 `--warmup_iterations 1`；计时迭代次数 `--iterations 10`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/python/CuTeDSL/blackwell/dense_gemm_persistent_prefetch.py#L118)

<a id="method-e8c6d3209fb99e"></a> 本版程序给出的调用/采集参数：A/B 表示 `--ab_dtype Float16`；累加表示 `--acc_dtype Float32`；MMA tile 的 M/N `--mma_tiler_mn 256,128`；cluster 的 M/N `--cluster_shape_mn 2,1`；问题的 M、N、K、L `--mnkl 8192,8192,8192,1`；预热迭代数 `--warmup_iterations 1`；计时迭代次数 `--iterations 10`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/examples/python/CuTeDSL/blackwell/dense_gemm_persistent_prefetch.py#L118)

<a id="method-564557a2bc21ba"></a> 本版程序给出的调用/采集参数：A/B 表示 `--ab_dtype Float16`；累加表示 `--acc_dtype Float32`；MMA tile 的 M/N `--mma_tiler_mn 256,128`；cluster 的 M/N `--cluster_shape_mn 2,1`；问题的 M、N、K、L `--mnkl 8192,8192,8192,1`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/python/CuTeDSL/blackwell/dense_gemm_software_pipeline.py#L89)

<a id="method-4e3139cf48637f"></a> 本版程序给出的调用/采集参数：A/B 表示 `--ab_dtype Float16`；累加表示 `--acc_dtype Float32`；MMA tile 的 M/N `--mma_tiler_mn 256,128`；cluster 的 M/N `--cluster_shape_mn 2,1`；问题的 M、N、K、L `--mnkl 8192,8192,8192,1`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/examples/python/CuTeDSL/blackwell/dense_gemm_software_pipeline.py#L86)

<a id="method-43b179f16c2483"></a> 本版程序给出的调用/采集参数：A/B 表示 `--ab_dtype Float16`；累加表示 `--acc_dtype Float32`；MMA tile 的 M/N `--mma_tiler_mn 256,128`；cluster 的 M/N `--cluster_shape_mn 2,1`；问题的 M、N、K、L `--mnkl 8192,8192,8192,1`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/examples/python/CuTeDSL/blackwell/dense_gemm_software_pipeline.py#L86)

<a id="method-2d50360d92f9e1"></a> 本版程序给出的调用/采集参数：A/B 表示 `--ab_dtype Float16`；累加表示 `--acc_dtype Float32`；MMA tile 的 M/N `--mma_tiler_mn 256,128`；cluster 的 M/N `--cluster_shape_mn 2,1`；问题的 M、N、K、L `--mnkl 8192,8192,8192,1`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/python/CuTeDSL/blackwell/dense_gemm_software_pipeline.py#L89)

<a id="method-2ba4ac1c28dea5"></a> 本版程序给出的调用/采集参数：A/B 表示 `--ab_dtype Float16`；累加表示 `--acc_dtype Float32`；MMA tile 的 M/N `--mma_tiler_mn 256,128`；cluster 的 M/N `--cluster_shape_mn 2,1`；问题的 M、N、K、L `--mnkl 8192,8192,8192,1`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/python/CuTeDSL/blackwell/dense_gemm_software_pipeline.py#L88)

<a id="method-b90948808c9702"></a> 本版程序给出的调用/采集参数：A/B 表示 `--ab_dtype Float16`；累加表示 `--acc_dtype Float32`；MMA tile 的 M/N `--mma_tiler_mn 256,128`；cluster 的 M/N `--cluster_shape_mn 2,1`；问题的 M、N、K、L `--mnkl 8192,8192,8192,1`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/NVIDIA/cutlass/blob/b2dd65dc864e09688245b316ac46c4a6cd07e15c/examples/python/CuTeDSL/blackwell/dense_gemm_software_pipeline.py#L88)

<a id="method-305c3d7331180b"></a> 本版程序给出的调用/采集参数：A/B 表示 `--ab_dtype Float16`；累加表示 `--acc_dtype Float32`；MMA tile 的 M/N `--mma_tiler_mn 128,128`；cluster 的 M/N `--cluster_shape_mn 2,1`；问题的 M、N、K、L `--mnkl 8192,8192,8192,1`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/examples/python/CuTeDSL/blackwell/epilogue/activation_custom_epilogue_dense_gemm.py#L114)

<a id="method-9af0a917a602a2"></a> 本版程序给出的调用/采集参数：A/B 表示 `--ab_dtype Float16`；累加表示 `--acc_dtype Float32`；MMA tile 的 M/N `--mma_tiler_mn 128,128`；cluster 的 M/N `--cluster_shape_mn 2,1`；问题的 M、N、K、L `--mnkl 8192,8192,8192,1`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/examples/python/CuTeDSL/blackwell/epilogue/custom_epilogue_dense_gemm.py#L97)

<a id="method-2d15329972dd84"></a> 本版程序给出的调用/采集参数：A/B 表示 `--ab_dtype Float16`；累加表示 `--acc_dtype Float32`；MMA tile 的 M/N `--mma_tiler_mn 256,128`；cluster 的 M/N `--cluster_shape_mn 2,1`；问题的 M、N、K、L `--mnkl 8192,8192,8192,1`；预热迭代数 `--warmup_iterations 1`；计时迭代次数 `--iterations 10`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/examples/python/CuTeDSL/blackwell/epilogue/synthetic_custom_epilogue_dense_gemm.py#L86)

<a id="method-1d378c358bb172"></a> 本版程序给出的调用/采集参数：MMA tile 的 M/N `--mma_tiler_mn 128,128`；计时迭代次数 `--iterations 10`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/NVIDIA/cutlass/blob/b2dd65dc864e09688245b316ac46c4a6cd07e15c/examples/python/CuTeDSL/blackwell/fmha.py#L78)

<a id="method-aeb22e3dfda73b"></a> 本版程序给出的调用/采集参数：MMA tile 的 M/N `--mma_tiler_mn 128,128`；计时迭代次数 `--iterations 10`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/python/CuTeDSL/blackwell/fmha.py#L78)

<a id="method-3c3d9417cd5b1e"></a> 本版程序给出的调用/采集参数：MMA tile 的 M/N `--mma_tiler_mn 128,128`；计时迭代次数 `--iterations 10`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/examples/python/CuTeDSL/blackwell/fmha.py#L83)

<a id="method-b615eae22991a4"></a> 本版程序给出的调用/采集参数：MMA tile 的 M/N `--mma_tiler_mn 128,128`；计时迭代次数 `--iterations 10`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/examples/python/CuTeDSL/blackwell/fmha.py#L83)

<a id="method-3c2ad686999707"></a> 本版程序给出的调用/采集参数：MMA tile 的 M/N `--mma_tiler_mn 128,128`；计时迭代次数 `--iterations 10`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/python/CuTeDSL/blackwell/fmha.py#L85)

<a id="method-de93dd45b1a72b"></a> 本版程序给出的调用/采集参数：MMA tile 的 M/N `--mma_tiler_mn 128,128`；计时迭代次数 `--iterations 10`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/NVIDIA/cutlass/blob/982748aa7356fa838c2ea4994ddcb0b2a4b4cefa/examples/python/CuTeDSL/blackwell/fmha.py#L83)

<a id="method-c9d71eebc2cefe"></a> 本版程序给出的调用/采集参数：MMA tile 的 M/N `--mma_tiler_mn 128,128`；计时迭代次数 `--iterations 10`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/python/CuTeDSL/blackwell/fmha.py#L85)

<a id="method-3e18a11fc81bf7"></a> 本版程序给出的调用/采集参数：A/B 表示 `--ab_dtype Float4E2M1FN`；MMA tile 的 M/N `--mma_tiler_mn 128,128`；cluster 的 M/N `--cluster_shape_mn 1,1`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/examples/python/CuTeDSL/blackwell/grouped_blockscaled_gemm.py#L76)

<a id="method-8144a1fc3853fa"></a> 本版程序给出的调用/采集参数：A/B 表示 `--ab_dtype Float4E2M1FN`；MMA tile 的 M/N `--mma_tiler_mn 128,128`；cluster 的 M/N `--cluster_shape_mn 1,1`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/examples/python/CuTeDSL/blackwell/grouped_blockscaled_gemm.py#L76)

<a id="method-b33a2bd06dfa8f"></a> 本版程序给出的调用/采集参数：A/B 表示 `--ab_dtype Float4E2M1FN`；MMA tile 的 M/N `--mma_tiler_mn 128,128`；cluster 的 M/N `--cluster_shape_mn 1,1`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/python/CuTeDSL/blackwell/grouped_blockscaled_gemm.py#L76)

<a id="method-d720a457c6309b"></a> 本版程序给出的调用/采集参数：A/B 表示 `--ab_dtype Float4E2M1FN`；MMA tile 的 M/N `--mma_tiler_mn 128,128`；cluster 的 M/N `--cluster_shape_mn 1,1`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/python/CuTeDSL/blackwell/grouped_blockscaled_gemm.py#L76)

<a id="method-632c5e7bc8027a"></a> 本版程序给出的调用/采集参数：A/B 表示 `--ab_dtype Float16`；累加表示 `--acc_dtype Float32`；MMA tile 的 M/N `--mma_tiler_mn 128,64`；cluster 的 M/N `--cluster_shape_mn 1,1`；预热迭代数 `--warmup_iterations 1`；计时迭代次数 `--iterations 10`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/NVIDIA/cutlass/blob/b2dd65dc864e09688245b316ac46c4a6cd07e15c/examples/python/CuTeDSL/blackwell/grouped_gemm.py#L70)

<a id="method-fb62384eb38532"></a> 本版程序给出的调用/采集参数：A/B 表示 `--ab_dtype Float16`；累加表示 `--acc_dtype Float32`；MMA tile 的 M/N `--mma_tiler_mn 128,64`；cluster 的 M/N `--cluster_shape_mn 1,1`；预热迭代数 `--warmup_iterations 1`；计时迭代次数 `--iterations 10`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/examples/python/CuTeDSL/blackwell/grouped_gemm.py#L72)

<a id="method-f91e9fa7bcfffb"></a> 本版程序给出的调用/采集参数：A/B 表示 `--ab_dtype Float16`；累加表示 `--acc_dtype Float32`；MMA tile 的 M/N `--mma_tiler_mn 128,64`；cluster 的 M/N `--cluster_shape_mn 1,1`；预热迭代数 `--warmup_iterations 1`；计时迭代次数 `--iterations 10`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/python/CuTeDSL/blackwell/grouped_gemm.py#L72)

<a id="method-b494b92d033715"></a> 本版程序给出的调用/采集参数：A/B 表示 `--ab_dtype Float16`；累加表示 `--acc_dtype Float32`；MMA tile 的 M/N `--mma_tiler_mn 128,64`；cluster 的 M/N `--cluster_shape_mn 1,1`；预热迭代数 `--warmup_iterations 1`；计时迭代次数 `--iterations 10`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/python/CuTeDSL/blackwell/grouped_gemm.py#L70)

<a id="method-602012e828c661"></a> 本版程序给出的调用/采集参数：A/B 表示 `--ab_dtype Float16`；累加表示 `--acc_dtype Float32`；MMA tile 的 M/N `--mma_tiler_mn 128,64`；cluster 的 M/N `--cluster_shape_mn 1,1`；预热迭代数 `--warmup_iterations 1`；计时迭代次数 `--iterations 10`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/python/CuTeDSL/blackwell/grouped_gemm.py#L72)

<a id="method-9c7ef56aaed620"></a> 本版程序给出的调用/采集参数：A/B 表示 `--ab_dtype Float16`；累加表示 `--acc_dtype Float32`；MMA tile 的 M/N `--mma_tiler_mn 128,64`；cluster 的 M/N `--cluster_shape_mn 1,1`；预热迭代数 `--warmup_iterations 1`；计时迭代次数 `--iterations 10`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/examples/python/CuTeDSL/blackwell/grouped_gemm.py#L72)

<a id="method-45c3b97a618026"></a> 本版程序给出的调用/采集参数：累加表示 `--acc_dtype Float32`；cluster 的 M/N `--cluster_shape_mn 1,1`；问题的 M、N、K、L `--mnkl 256,512,8192,1`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/python/CuTeDSL/blackwell/grouped_mixed_input_gemm.py#L132)

<a id="method-2e8622db263a3d"></a> 本版程序给出的调用/采集参数：累加表示 `--acc_dtype Float32`；cluster 的 M/N `--cluster_shape_mn 1,1`；问题的 M、N、K、L `--mnkl 256,512,8192,1`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/python/CuTeDSL/blackwell/grouped_mixed_input_gemm.py#L132)

<a id="method-e811a61ecad3b3"></a> 本版程序给出的调用/采集参数：累加表示 `--acc_dtype Float32`；cluster 的 M/N `--cluster_shape_mn 1,1`；问题的 M、N、K、L `--mnkl 256,512,8192,1`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/python/CuTeDSL/blackwell/mixed_input_gemm.py#L113)

<a id="method-d1e8393835bbf0"></a> 本版程序给出的调用/采集参数：累加表示 `--acc_dtype Float32`；cluster 的 M/N `--cluster_shape_mn 1,1`；问题的 M、N、K、L `--mnkl 256,512,8192,1`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/python/CuTeDSL/blackwell/mixed_input_gemm.py#L113)

<a id="method-36700d1ec89dc1"></a> 本版程序给出的调用/采集参数：累加表示 `--acc_dtype Float32`；cluster 的 M/N `--cluster_shape_mn 1,1`；问题的 M、N、K、L `--mnkl 256,512,8192,1`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/examples/python/CuTeDSL/blackwell/mixed_input_gemm/grouped_mixed_input_gemm.py#L137)

<a id="method-3d5929064396bb"></a> 本版程序给出的调用/采集参数：累加表示 `--acc_dtype Float32`；cluster 的 M/N `--cluster_shape_mn 1,1`；问题的 M、N、K、L `--mnkl 256,512,8192,1`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/examples/python/CuTeDSL/blackwell/mixed_input_gemm/grouped_mixed_input_gemm.py#L137)

<a id="method-c425911bfcab64"></a> 本版程序给出的调用/采集参数：累加表示 `--acc_dtype Float32`；cluster 的 M/N `--cluster_shape_mn 1,1`；问题的 M、N、K、L `--mnkl 4096,8,8192,32`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/examples/python/CuTeDSL/blackwell/mixed_input_gemm/grouped_mixed_input_gemm_acc_scale.py#L88)

<a id="method-6192d08d1c8ea8"></a> 本版程序给出的调用/采集参数：累加表示 `--acc_dtype Float32`；cluster 的 M/N `--cluster_shape_mn 1,1`；问题的 M、N、K、L `--mnkl 4096,8,8192,32`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/examples/python/CuTeDSL/blackwell/mixed_input_gemm/grouped_mixed_input_gemm_acc_scale.py#L88)

<a id="method-78778af3c703d5"></a> 本版程序给出的调用/采集参数：累加表示 `--acc_dtype Float32`；cluster 的 M/N `--cluster_shape_mn 1,1`；问题的 M、N、K、L `--mnkl 256,512,8192,1`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/examples/python/CuTeDSL/blackwell/mixed_input_gemm/mixed_input_gemm.py#L121)

<a id="method-aa97af925f0b19"></a> 本版程序给出的调用/采集参数：累加表示 `--acc_dtype Float32`；cluster 的 M/N `--cluster_shape_mn 1,1`；问题的 M、N、K、L `--mnkl 256,512,8192,1`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/examples/python/CuTeDSL/blackwell/mixed_input_gemm/mixed_input_gemm.py#L121)

<a id="method-9789f86e665fdc"></a> 本版程序给出的调用/采集参数：batch 大小 `--batch_size 4`；累加表示 `--acc_dtype Float32`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/python/CuTeDSL/blackwell/mla.py#L89)

<a id="method-3811440c0d4ca9"></a> 本版程序给出的调用/采集参数：batch 大小 `--batch_size 4`；累加表示 `--acc_dtype Float32`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/python/CuTeDSL/blackwell/mla.py#L89)

<a id="method-8d61df5a81860f"></a> 本版程序给出的调用/采集参数：batch 大小 `--batch_size 4`；累加表示 `--acc_dtype Float32`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/examples/python/CuTeDSL/blackwell/mla/mla_decode_fp16.py#L105)

<a id="method-a5a4334b73c3f0"></a> 本版程序给出的调用/采集参数：batch 大小 `--batch_size 4`；累加表示 `--acc_dtype Float32`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/examples/python/CuTeDSL/blackwell/mla/mla_decode_fp16.py#L105)

<a id="method-838bb2380272e9"></a> 本版程序给出的调用/采集参数：batch 大小 `--batch_size 4`；累加表示 `--acc_dtype Float32`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/examples/python/CuTeDSL/blackwell/mla/mla_decode_fp8.py#L105)

<a id="method-912fd8da68f239"></a> 本版程序给出的调用/采集参数：batch 大小 `--batch_size 4`；累加表示 `--acc_dtype Float32`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/examples/python/CuTeDSL/blackwell/mla/mla_decode_fp8.py#L105)

<a id="method-bdf1eb7a4b7df9"></a> 本版程序给出的调用/采集参数：输入表示 `--dtype BFloat16`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/python/CuTeDSL/blackwell/rmsnorm.py#L93)

<a id="method-891640f73d1e02"></a> 本版程序给出的调用/采集参数：问题的 M、N、K、L `--mnkl 4096,4096,6144,1`；A/B 表示 `--ab_dtype Float4E2M1FN`；MMA tile 的 M/N `--mma_tiler_mn 256,256`；cluster 的 M/N `--cluster_shape_mn 2,4`；预热迭代数 `--warmup_iterations 1`；计时迭代次数 `--iterations 10`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/examples/python/CuTeDSL/blackwell/sm103_dense_blockscaled_gemm_persistent.py#L96)

<a id="method-5302b271608ae5"></a> 本版程序给出的调用/采集参数：问题的 M、N、K、L `--mnkl 4096,4096,6144,1`；A/B 表示 `--ab_dtype Float4E2M1FN`；MMA tile 的 M/N `--mma_tiler_mn 256,256`；cluster 的 M/N `--cluster_shape_mn 2,4`；预热迭代数 `--warmup_iterations 1`；计时迭代次数 `--iterations 10`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/examples/python/CuTeDSL/blackwell/sm103_dense_blockscaled_gemm_persistent.py#L96)

<a id="method-65f1943a90abad"></a> 本版程序给出的调用/采集参数：问题的 M、N、K、L `--mnkl 8192,8192,8192,1`；累加表示 `--acc_dtype Float32`；A 的主轴 `--a_major k`；B 的主轴 `--b_major k`；C 的主轴 `--c_major n`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/python/CuTeDSL/blackwell_geforce/dense_gemm.py#L80)

<a id="method-148edff3153e42"></a> 本版程序给出的调用/采集参数：问题的 M、N、K、L `--mnkl 8192,8192,8192,1`；累加表示 `--acc_dtype Float32`；A 的主轴 `--a_major k`；B 的主轴 `--b_major k`；C 的主轴 `--c_major n`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/python/CuTeDSL/blackwell_geforce/dense_gemm.py#L80)

<a id="method-d93fd5724e8393"></a> 本版程序给出的调用/采集参数：问题的 M、N、K、L `--mnkl 8192,8192,8192,1`；累加表示 `--acc_dtype Float32`；A 的主轴 `--a_major k`；B 的主轴 `--b_major k`；C 的主轴 `--c_major n`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/examples/python/CuTeDSL/blackwell_geforce/dense_gemm.py#L78)

<a id="method-2aa4d08203412e"></a> 本版程序给出的调用/采集参数：输入表示 `--dtype Float16`；head dimension `--head_dim 128`；batch 大小 `--batch_size 1`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/python/CuTeDSL/cute/ampere/kernel/attention/flash_attention_v2.py#L78)

<a id="method-00d4955e895027"></a> 本版程序给出的调用/采集参数：A 的主轴 `--a_major m`；B 的主轴 `--b_major n`；C 的主轴 `--c_major n`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/python/CuTeDSL/cute/ampere/kernel/dense_gemm/sgemm.py#L72)

<a id="method-0d8c48bf0c41bf"></a> 本版程序给出的调用/采集参数：问题的 M、N、K、L `--mnkl 8192,8192,8192,1`；A/B 表示 `--ab_dtype Float16`；累加表示 `--acc_dtype Float32`；A 的主轴 `--a_major m`；B 的主轴 `--b_major n`；C 的主轴 `--c_major n`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/NVIDIA/cutlass/blob/39b352fa9341cd39e5e0fa90721e6f09c751c8ff/examples/python/CuTeDSL/cute/ampere/kernel/dense_gemm/tensorop_gemm.py#L76)

<a id="method-821162d90e234b"></a> 本版程序给出的调用/采集参数：问题的 M、N、K、L `--mnkl 8192,8192,8192,1`；A/B 表示 `--ab_dtype Float16`；累加表示 `--acc_dtype Float32`；A 的主轴 `--a_major m`；B 的主轴 `--b_major n`；C 的主轴 `--c_major n`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/python/CuTeDSL/cute/ampere/kernel/dense_gemm/tensorop_gemm.py#L76)

<a id="method-5d3ac1e62f3bed"></a> 本版程序给出的调用/采集参数：计时迭代次数 `--iterations 1000`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/python/CuTeDSL/cute/ampere/kernel/elementwise/elementwise_add.py#L123)

<a id="method-cf038e5cb70fb7"></a> 本版程序给出的调用/采集参数：A/B 表示 `--ab_dtype Float16`；累加表示 `--acc_dtype Float32`；MMA tile 的 M/N `--mma_tiler_mn 128,128`；cluster 的 M/N `--cluster_shape_mn 2,1`；问题的 M、N、K、L `--mnkl 8192,8192,8192,1`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/python/CuTeDSL/cute/blackwell/efc/activation_custom_epilogue_dense_gemm.py#L114)

<a id="method-b5debdb6aac072"></a> 本版程序给出的调用/采集参数：A/B 表示 `--ab_dtype Float16`；累加表示 `--acc_dtype Float32`；MMA tile 的 M/N `--mma_tiler_mn 128,128`；cluster 的 M/N `--cluster_shape_mn 2,1`；问题的 M、N、K、L `--mnkl 8192,8192,8192,1`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/python/CuTeDSL/cute/blackwell/efc/custom_epilogue_dense_gemm.py#L97)

<a id="method-efaaaaf2168d50"></a> 本版程序给出的调用/采集参数：A/B 表示 `--ab_dtype Float16`；累加表示 `--acc_dtype Float32`；MMA tile 的 M/N `--mma_tiler_mn 256,128`；cluster 的 M/N `--cluster_shape_mn 2,1`；问题的 M、N、K、L `--mnkl 8192,8192,8192,1`；预热迭代数 `--warmup_iterations 1`；计时迭代次数 `--iterations 10`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/python/CuTeDSL/cute/blackwell/efc/synthetic_custom_epilogue_dense_gemm.py#L86)

<a id="method-602eeac32c1e39"></a> 本版程序给出的调用/采集参数：MMA tile 的 M/N `--mma_tiler_mn 128,128`；计时迭代次数 `--iterations 10`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/python/CuTeDSL/cute/blackwell/kernel/attention/fmha/fmha.py#L90)

<a id="method-a3f9e6f12feece"></a> 本版程序给出的调用/采集参数：batch 大小 `--batch_size 4`；累加表示 `--acc_dtype Float32`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/python/CuTeDSL/cute/blackwell/kernel/attention/mla/mla_decode_fp16.py#L105)

<a id="method-85319dc4faa719"></a> 本版程序给出的调用/采集参数：batch 大小 `--batch_size 4`；累加表示 `--acc_dtype Float32`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/python/CuTeDSL/cute/blackwell/kernel/attention/mla/mla_decode_fp8.py#L109)

<a id="method-718bf5a4f1596e"></a> 本版程序给出的调用/采集参数：batch 大小 `--batch_size 4`；累加表示 `--acc_dtype Float32`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/NVIDIA/cutlass/blob/39b352fa9341cd39e5e0fa90721e6f09c751c8ff/examples/python/CuTeDSL/cute/blackwell/kernel/attention/mla/mla_decode_fp8.py#L105)

<a id="method-2a8e7b1c268e96"></a> 本版程序给出的调用/采集参数：问题的 M、N、K、L `--mnkl 8192,8192,1024,1`；MMA tile 的 M/N `--mma_tiler_mn 256,128`；cluster 的 M/N `--cluster_shape_mn 2,1`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/python/CuTeDSL/cute/blackwell/kernel/blockscaled_gemm/dense_blockscaled_gemm_persistent.py#L97)

<a id="method-57404e9887c116"></a> 本版程序给出的调用/采集参数：问题的 M、N、K、L `--mnkl 8192,8192,1024,1`；A/B 表示 `--ab_dtype Float4E2M1FN`；MMA tile 的 M/N `--mma_tiler_mn 256,128`；cluster 的 M/N `--cluster_shape_mn 2,1`；预热迭代数 `--warmup_iterations 1`；计时迭代次数 `--iterations 10`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/python/CuTeDSL/cute/blackwell/kernel/blockscaled_gemm/dense_blockscaled_gemm_persistent_amax.py#L94)

<a id="method-cc405b83eb1637"></a> 本版程序给出的调用/采集参数：A/B 表示 `--ab_dtype Float4E2M1FN`；MMA tile 的 M/N `--mma_tiler_mn 256,128`；cluster 的 M/N `--cluster_shape_mn 2,1`；问题的 M、N、K、L `--mnkl 8192,8192,1024,1`；预热迭代数 `--warmup_iterations 1`；计时迭代次数 `--iterations 10`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/python/CuTeDSL/cute/blackwell/kernel/blockscaled_gemm/dense_blockscaled_gemm_persistent_prefetch.py#L129)

<a id="method-579d1368495620"></a> 本版程序给出的调用/采集参数：问题的 M、N、K、L `--mnkl 4096,4096,6144,1`；A/B 表示 `--ab_dtype Float4E2M1FN`；MMA tile 的 M/N `--mma_tiler_mn 256,256`；cluster 的 M/N `--cluster_shape_mn 2,4`；预热迭代数 `--warmup_iterations 1`；计时迭代次数 `--iterations 10`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/python/CuTeDSL/cute/blackwell/kernel/blockscaled_gemm/sm103_dense_blockscaled_gemm_persistent.py#L96)

<a id="method-da89b3dbcbf2f1"></a> 本版程序给出的调用/采集参数：A/B 表示 `--ab_dtype Float4E2M1FN`；MMA tile 的 M/N `--mma_tiler_mn 128,128`；cluster 的 M/N `--cluster_shape_mn 1,1`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/python/CuTeDSL/cute/blackwell/kernel/blockscaled_grouped_gemm/grouped_blockscaled_gemm.py#L76)

<a id="method-d6a7fc266fc222"></a> 本版程序给出的调用/采集参数：问题的 M、N、K、L `--mnkl 4096,4096,4096,4`；A/B 表示 `--ab_dtype Float8E4M3FN`；累加表示 `--acc_dtype Float32`；MMA tile 的 M/N `--mma_tiler_mn 128,128`；cluster 的 M/N `--cluster_shape_mn 1,2`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/python/CuTeDSL/cute/blackwell/kernel/blockwise_gemm/blockwise_gemm.py#L87)

[返回已有采集脚本怎样选择测量范围（2）专题](../../profile/nsight-compute/nvidia-sm90/2025.1.1.0/h100-pcie-throughput.md#other-tools) · [GPU Wiki 目录](../../README.md)
