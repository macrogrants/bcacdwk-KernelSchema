# 已有采集脚本怎样选择测量范围（1）

复用已有作者配方时先核脚本真正读取的参数；程序参数、独立测量结果与一份可导入报告各保留其本身的证据。

<a id="method-09d67eae0ede36"></a> 本版程序给出的调用/采集参数：A/B 表示 `--ab_dtype Float16`；累加表示 `--acc_dtype Float32`；MMA tile 的 M/N `--mma_tiler_mn 256,128`；cluster 的 M/N `--cluster_shape_mn 2,1`；问题的 M、N、K、L `--mnkl 8192,8192,8192,1`；预热迭代数 `--warmup_iterations 1`；计时迭代次数 `--iterations 10`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/persistent-kernels/full/dense_gemm_persistent_prefetch.py#L118)

<a id="method-74201833c3bdaa"></a> 本版程序给出的调用/采集参数：启用该 benchmark 的 NCU 窗口 `--ncu`；预热次数 `--warmup`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/benchmarks/bench_kda_decode.py#L33)

<a id="method-4773c172445db3"></a> 本版程序给出的调用/采集参数：启用该 benchmark 的 NCU 窗口 `--ncu`；启用该 benchmark 的 NCU 窗口 `--ncu requires`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_mamba_ssd_combined.py#L14)

<a id="method-f51695ba7bbc60"></a> 本版程序给出的调用/采集参数：仅一次供采集调用 `--ncu-single`；token 数 `--num-tokens`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_rope_quantize_fp8_append_cache.py#L205)

<a id="method-fc3ca869015828"></a> 本版程序给出的调用/采集参数：启用该 benchmark 的 NCU 窗口 `--ncu`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_ssu_sweep_mtp.py#L103)

<a id="method-d5fee511701c76"></a> 本版程序给出的调用/采集参数：启用该 benchmark 的 NCU 窗口 `--ncu`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_ssu_sweep_sol.py#L253)

<a id="method-70f376b669eb4b"></a> 本版程序给出的调用/采集参数：计时迭代次数 `--iterations 1000`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/python/CuTeDSL/ampere/elementwise_add.py#L125)

<a id="method-d7b7619528eea9"></a> 本版程序给出的调用/采集参数：计时迭代次数 `--iterations 1000`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/python/CuTeDSL/ampere/elementwise_add.py#L126)

<a id="method-f00b3127f7cd54"></a> 本版程序给出的调用/采集参数：计时迭代次数 `--iterations 1000`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/examples/python/CuTeDSL/ampere/elementwise_add.py#L123)

<a id="method-2dc449b07f83ff"></a> 本版程序给出的调用/采集参数：计时迭代次数 `--iterations 1000`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/python/CuTeDSL/ampere/elementwise_add.py#L125)

<a id="method-004364cc5e7a44"></a> 本版程序给出的调用/采集参数：输入表示 `--dtype Float16`；head dimension `--head_dim 128`；batch 大小 `--batch_size 1`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/NVIDIA/cutlass/blob/b2dd65dc864e09688245b316ac46c4a6cd07e15c/examples/python/CuTeDSL/ampere/flash_attention_v2.py#L79)

<a id="method-0e8cf92a133336"></a> 本版程序给出的调用/采集参数：输入表示 `--dtype Float16`；head dimension `--head_dim 128`；batch 大小 `--batch_size 1`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/python/CuTeDSL/ampere/flash_attention_v2.py#L80)

<a id="method-48a1f69b582742"></a> 本版程序给出的调用/采集参数：输入表示 `--dtype Float16`；head dimension `--head_dim 128`；batch 大小 `--batch_size 1`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/examples/python/CuTeDSL/ampere/flash_attention_v2.py#L78)

<a id="method-f5a0d42bc66377"></a> 本版程序给出的调用/采集参数：输入表示 `--dtype Float16`；head dimension `--head_dim 128`；batch 大小 `--batch_size 1`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/python/CuTeDSL/ampere/flash_attention_v2.py#L80)

<a id="method-33a1e32e98f5e4"></a> 本版程序给出的调用/采集参数：输入表示 `--dtype Float16`；head dimension `--head_dim 128`；batch 大小 `--batch_size 1`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/python/CuTeDSL/ampere/flash_attention_v2.py#L79)

<a id="method-c16a7b8727a1eb"></a> 本版程序给出的调用/采集参数：A 的主轴 `--a_major m`；B 的主轴 `--b_major n`；C 的主轴 `--c_major n`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/python/CuTeDSL/ampere/sgemm.py#L73)

<a id="method-a81e0b740151e0"></a> 本版程序给出的调用/采集参数：A 的主轴 `--a_major m`；B 的主轴 `--b_major n`；C 的主轴 `--c_major n`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/python/CuTeDSL/ampere/sgemm.py#L73)

<a id="method-880725c1d5bb0f"></a> 本版程序给出的调用/采集参数：A 的主轴 `--a_major m`；B 的主轴 `--b_major n`；C 的主轴 `--c_major n`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/examples/python/CuTeDSL/ampere/sgemm.py#L72)

<a id="method-91d9326896e2fc"></a> 本版程序给出的调用/采集参数：A 的主轴 `--a_major m`；B 的主轴 `--b_major n`；C 的主轴 `--c_major n`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/NVIDIA/cutlass/blob/b2dd65dc864e09688245b316ac46c4a6cd07e15c/examples/python/CuTeDSL/ampere/sgemm.py#L73)

<a id="method-f0018ee46ce30c"></a> 本版程序给出的调用/采集参数：A 的主轴 `--a_major m`；B 的主轴 `--b_major n`；C 的主轴 `--c_major n`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/python/CuTeDSL/ampere/sgemm.py#L73)

<a id="method-59fa2df49f18c8"></a> 本版程序给出的调用/采集参数：问题的 M、N、K、L `--mnkl 8192,8192,8192,1`；A/B 表示 `--ab_dtype Float16`；累加表示 `--acc_dtype Float32`；A 的主轴 `--a_major m`；B 的主轴 `--b_major n`；C 的主轴 `--c_major n`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/examples/python/CuTeDSL/ampere/tensorop_gemm.py#L76)

<a id="method-b4e5ff8a551ca5"></a> 本版程序给出的调用/采集参数：问题的 M、N、K、L `--mnkl 8192,8192,8192,1`；A/B 表示 `--ab_dtype Float16`；累加表示 `--acc_dtype Float32`；A 的主轴 `--a_major m`；B 的主轴 `--b_major n`；C 的主轴 `--c_major n`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/python/CuTeDSL/ampere/tensorop_gemm.py#L81)

<a id="method-4a6bc781c1e4b1"></a> 本版程序给出的调用/采集参数：问题的 M、N、K、L `--mnkl 8192,8192,8192,1`；A/B 表示 `--ab_dtype Float16`；累加表示 `--acc_dtype Float32`；A 的主轴 `--a_major m`；B 的主轴 `--b_major n`；C 的主轴 `--c_major n`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/NVIDIA/cutlass/blob/b2dd65dc864e09688245b316ac46c4a6cd07e15c/examples/python/CuTeDSL/ampere/tensorop_gemm.py#L81)

<a id="method-675ea41d9a92b6"></a> 本版程序给出的调用/采集参数：问题的 M、N、K、L `--mnkl 8192,8192,8192,1`；A/B 表示 `--ab_dtype Float16`；累加表示 `--acc_dtype Float32`；A 的主轴 `--a_major m`；B 的主轴 `--b_major n`；C 的主轴 `--c_major n`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/examples/python/CuTeDSL/ampere/tensorop_gemm.py#L76)

<a id="method-61f95dab8cd498"></a> 本版程序给出的调用/采集参数：问题的 M、N、K、L `--mnkl 8192,8192,8192,1`；A/B 表示 `--ab_dtype Float16`；累加表示 `--acc_dtype Float32`；A 的主轴 `--a_major m`；B 的主轴 `--b_major n`；C 的主轴 `--c_major n`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/python/CuTeDSL/ampere/tensorop_gemm.py#L79)

<a id="method-ea86ef755cf28f"></a> 本版程序给出的调用/采集参数：问题的 M、N、K、L `--mnkl 8192,8192,8192,1`；A/B 表示 `--ab_dtype Float16`；累加表示 `--acc_dtype Float32`；A 的主轴 `--a_major m`；B 的主轴 `--b_major n`；C 的主轴 `--c_major n`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/python/CuTeDSL/ampere/tensorop_gemm.py#L79)

<a id="method-d697982607d45d"></a> 本版程序给出的调用/采集参数：问题的 M、N、K、L `--mnkl 4096,4096,4096,4`；A/B 表示 `--ab_dtype Float8E4M3FN`；累加表示 `--acc_dtype Float32`；MMA tile 的 M/N `--mma_tiler_mn 128,128`；cluster 的 M/N `--cluster_shape_mn 1,2`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/python/CuTeDSL/blackwell/blockwise_gemm/blockwise_gemm.py#L89)

<a id="method-2e97cfc2546c56"></a> 本版程序给出的调用/采集参数：问题的 M、N、K、L `--mnkl 4096,4096,4096,4`；A/B 表示 `--ab_dtype Float8E4M3FN`；累加表示 `--acc_dtype Float32`；MMA tile 的 M/N `--mma_tiler_mn 128,128`；cluster 的 M/N `--cluster_shape_mn 1,2`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/examples/python/CuTeDSL/blackwell/blockwise_gemm/blockwise_gemm.py#L87)

<a id="method-89b89aac2e592d"></a> 本版程序给出的调用/采集参数：问题的 M、N、K、L `--mnkl 4096,4096,4096,4`；A/B 表示 `--ab_dtype Float8E4M3FN`；累加表示 `--acc_dtype Float32`；MMA tile 的 M/N `--mma_tiler_mn 128,128`；cluster 的 M/N `--cluster_shape_mn 1,2`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/python/CuTeDSL/blackwell/blockwise_gemm/blockwise_gemm.py#L89)

<a id="method-e2d9f7fda56f8e"></a> 本版程序给出的调用/采集参数：问题的 M、N、K、L `--mnkl 4096,4096,4096,4`；A/B 表示 `--ab_dtype Float8E4M3FN`；累加表示 `--acc_dtype Float32`；MMA tile 的 M/N `--mma_tiler_mn 128,128`；cluster 的 M/N `--cluster_shape_mn 1,2`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/examples/python/CuTeDSL/blackwell/blockwise_gemm/blockwise_gemm.py#L87)

<a id="method-8e99836a36c475"></a> 本版程序给出的调用/采集参数：问题的 M、N、K、L `--mnkl 256,4096,4096,16`；A/B 表示 `--ab_dtype Float8E4M3FN`；累加表示 `--acc_dtype Float32`；MMA tile 的 M/N `--mma_tiler_mn 128,128`；cluster 的 M/N `--cluster_shape_mn 1,2`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/examples/python/CuTeDSL/blackwell/blockwise_gemm/contiguous_grouped_gemm.py#L103)

<a id="method-226419fb2541d2"></a> 本版程序给出的调用/采集参数：问题的 M、N、K、L `--mnkl 256,4096,4096,16`；A/B 表示 `--ab_dtype Float8E4M3FN`；累加表示 `--acc_dtype Float32`；MMA tile 的 M/N `--mma_tiler_mn 128,128`；cluster 的 M/N `--cluster_shape_mn 1,2`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/examples/python/CuTeDSL/blackwell/blockwise_gemm/contiguous_grouped_gemm.py#L103)

<a id="method-5619db91a61007"></a> 本版程序给出的调用/采集参数：问题的 M、N、K、L `--mnkl 256,4096,4096,16`；A/B 表示 `--ab_dtype Float8E4M3FN`；累加表示 `--acc_dtype Float32`；MMA tile 的 M/N `--mma_tiler_mn 128,128`；cluster 的 M/N `--cluster_shape_mn 1,2`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/python/CuTeDSL/blackwell/blockwise_gemm/contiguous_grouped_gemm.py#L105)

<a id="method-42fe96020ddb18"></a> 本版程序给出的调用/采集参数：问题的 M、N、K、L `--mnkl 256,4096,4096,16`；A/B 表示 `--ab_dtype Float8E4M3FN`；累加表示 `--acc_dtype Float32`；MMA tile 的 M/N `--mma_tiler_mn 128,128`；cluster 的 M/N `--cluster_shape_mn 1,2`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/python/CuTeDSL/blackwell/blockwise_gemm/contiguous_grouped_gemm.py#L105)

<a id="method-3778ff45c7616f"></a> 本版程序给出的调用/采集参数：问题的 M、N、K、L `--mnkl 256,4096,4096,16`；A/B 表示 `--ab_dtype Float8E4M3FN`；累加表示 `--acc_dtype Float32`；MMA tile 的 M/N `--mma_tiler_mn 128,128`；cluster 的 M/N `--cluster_shape_mn 1,2`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/python/CuTeDSL/blackwell/blockwise_gemm/masked_grouped_gemm.py#L104)

<a id="method-114d7bcf1a5432"></a> 本版程序给出的调用/采集参数：问题的 M、N、K、L `--mnkl 256,4096,4096,16`；A/B 表示 `--ab_dtype Float8E4M3FN`；累加表示 `--acc_dtype Float32`；MMA tile 的 M/N `--mma_tiler_mn 128,128`；cluster 的 M/N `--cluster_shape_mn 1,2`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/python/CuTeDSL/blackwell/blockwise_gemm/masked_grouped_gemm.py#L104)

<a id="method-275eec1b1b24be"></a> 本版程序给出的调用/采集参数：问题的 M、N、K、L `--mnkl 256,4096,4096,16`；A/B 表示 `--ab_dtype Float8E4M3FN`；累加表示 `--acc_dtype Float32`；MMA tile 的 M/N `--mma_tiler_mn 128,128`；cluster 的 M/N `--cluster_shape_mn 1,2`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/examples/python/CuTeDSL/blackwell/blockwise_gemm/masked_grouped_gemm.py#L102)

<a id="method-253ba1f2c57a38"></a> 本版程序给出的调用/采集参数：问题的 M、N、K、L `--mnkl 256,4096,4096,16`；A/B 表示 `--ab_dtype Float8E4M3FN`；累加表示 `--acc_dtype Float32`；MMA tile 的 M/N `--mma_tiler_mn 128,128`；cluster 的 M/N `--cluster_shape_mn 1,2`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/examples/python/CuTeDSL/blackwell/blockwise_gemm/masked_grouped_gemm.py#L102)

<a id="method-c01f6fba734171"></a> 本版程序给出的调用/采集参数：问题的 M、N、K、L `--mnkl 8192,8192,1024,1`；A/B 表示 `--ab_dtype Float4E2M1FN`；MMA tile 的 M/N `--mma_tiler_mn 256,128`；cluster 的 M/N `--cluster_shape_mn 2,1`；预热迭代数 `--warmup_iterations 1`；计时迭代次数 `--iterations 10`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/python/CuTeDSL/blackwell/dense_blockscaled_gemm_persistent.py#L95)

<a id="method-5c574abead8ae6"></a> 本版程序给出的调用/采集参数：问题的 M、N、K、L `--mnkl 8192,8192,1024,1`；A/B 表示 `--ab_dtype Float4E2M1FN`；MMA tile 的 M/N `--mma_tiler_mn 256,128`；cluster 的 M/N `--cluster_shape_mn 2,1`；预热迭代数 `--warmup_iterations 1`；计时迭代次数 `--iterations 10`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/examples/python/CuTeDSL/blackwell/dense_blockscaled_gemm_persistent.py#L95)

<a id="method-12cd8ec20a2aae"></a> 本版程序给出的调用/采集参数：问题的 M、N、K、L `--mnkl 8192,8192,1024,1`；A/B 表示 `--ab_dtype Float4E2M1FN`；MMA tile 的 M/N `--mma_tiler_mn 256,128`；cluster 的 M/N `--cluster_shape_mn 2,1`；预热迭代数 `--warmup_iterations 1`；计时迭代次数 `--iterations 10`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/NVIDIA/cutlass/blob/b2dd65dc864e09688245b316ac46c4a6cd07e15c/examples/python/CuTeDSL/blackwell/dense_blockscaled_gemm_persistent.py#L94)

<a id="method-cbb011bb85ba91"></a> 本版程序给出的调用/采集参数：问题的 M、N、K、L `--mnkl 8192,8192,1024,1`；A/B 表示 `--ab_dtype Float4E2M1FN`；MMA tile 的 M/N `--mma_tiler_mn 256,128`；cluster 的 M/N `--cluster_shape_mn 2,1`；预热迭代数 `--warmup_iterations 1`；计时迭代次数 `--iterations 10`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/examples/python/CuTeDSL/blackwell/dense_blockscaled_gemm_persistent.py#L95)

<a id="method-b812abc52634c5"></a> 本版程序给出的调用/采集参数：问题的 M、N、K、L `--mnkl 8192,8192,1024,1`；A/B 表示 `--ab_dtype Float4E2M1FN`；MMA tile 的 M/N `--mma_tiler_mn 256,128`；cluster 的 M/N `--cluster_shape_mn 2,1`；预热迭代数 `--warmup_iterations 1`；计时迭代次数 `--iterations 10`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/python/CuTeDSL/blackwell/dense_blockscaled_gemm_persistent.py#L95)

<a id="method-74ecac94a5b39b"></a> 本版程序给出的调用/采集参数：问题的 M、N、K、L `--mnkl 8192,8192,1024,1`；A/B 表示 `--ab_dtype Float4E2M1FN`；MMA tile 的 M/N `--mma_tiler_mn 256,128`；cluster 的 M/N `--cluster_shape_mn 2,1`；预热迭代数 `--warmup_iterations 1`；计时迭代次数 `--iterations 10`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/python/CuTeDSL/blackwell/dense_blockscaled_gemm_persistent.py#L94)

<a id="method-c7a3b926827667"></a> 本版程序给出的调用/采集参数：问题的 M、N、K、L `--mnkl 8192,8192,1024,1`；A/B 表示 `--ab_dtype Float4E2M1FN`；MMA tile 的 M/N `--mma_tiler_mn 256,128`；cluster 的 M/N `--cluster_shape_mn 2,1`；预热迭代数 `--warmup_iterations 1`；计时迭代次数 `--iterations 10`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/examples/python/CuTeDSL/blackwell/dense_blockscaled_gemm_persistent_amax.py#L94)

<a id="method-9f5506d0b6ece9"></a> 本版程序给出的调用/采集参数：问题的 M、N、K、L `--mnkl 8192,8192,1024,1`；A/B 表示 `--ab_dtype Float4E2M1FN`；MMA tile 的 M/N `--mma_tiler_mn 256,128`；cluster 的 M/N `--cluster_shape_mn 2,1`；预热迭代数 `--warmup_iterations 1`；计时迭代次数 `--iterations 10`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/examples/python/CuTeDSL/blackwell/dense_blockscaled_gemm_persistent_amax.py#L94)

<a id="method-a5708793acb276"></a> 本版程序给出的调用/采集参数：A/B 表示 `--ab_dtype Float4E2M1FN`；MMA tile 的 M/N `--mma_tiler_mn 256,128`；cluster 的 M/N `--cluster_shape_mn 2,1`；问题的 M、N、K、L `--mnkl 8192,8192,1024,1`；预热迭代数 `--warmup_iterations 1`；计时迭代次数 `--iterations 10`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/examples/python/CuTeDSL/blackwell/dense_blockscaled_gemm_persistent_prefetch.py#L129)

<a id="method-dcfc3976ef729c"></a> 本版程序给出的调用/采集参数：A/B 表示 `--ab_dtype Float4E2M1FN`；MMA tile 的 M/N `--mma_tiler_mn 256,128`；cluster 的 M/N `--cluster_shape_mn 2,1`；问题的 M、N、K、L `--mnkl 8192,8192,1024,1`；预热迭代数 `--warmup_iterations 1`；计时迭代次数 `--iterations 10`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/python/CuTeDSL/blackwell/dense_blockscaled_gemm_persistent_prefetch.py#L129)

<a id="method-b49b91d16d41d6"></a> 本版程序给出的调用/采集参数：A/B 表示 `--ab_dtype Float4E2M1FN`；MMA tile 的 M/N `--mma_tiler_mn 256,128`；cluster 的 M/N `--cluster_shape_mn 2,1`；问题的 M、N、K、L `--mnkl 8192,8192,1024,1`；预热迭代数 `--warmup_iterations 1`；计时迭代次数 `--iterations 10`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/python/CuTeDSL/blackwell/dense_blockscaled_gemm_persistent_prefetch.py#L129)

<a id="method-876317b395c93d"></a> 本版程序给出的调用/采集参数：A/B 表示 `--ab_dtype Float4E2M1FN`；MMA tile 的 M/N `--mma_tiler_mn 256,128`；cluster 的 M/N `--cluster_shape_mn 2,1`；问题的 M、N、K、L `--mnkl 8192,8192,1024,1`；预热迭代数 `--warmup_iterations 1`；计时迭代次数 `--iterations 10`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/examples/python/CuTeDSL/blackwell/dense_blockscaled_gemm_persistent_prefetch.py#L129)

<a id="method-74bd899b188672"></a> 本版程序给出的调用/采集参数：A/B 表示 `--ab_dtype Float16`；累加表示 `--acc_dtype Float32`；MMA tile 的 M/N `--mma_tiler_mn 256,128`；cluster 的 M/N `--cluster_shape_mn 2,1`；问题的 M、N、K、L `--mnkl 8192,8192,8192,1`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/python/CuTeDSL/blackwell/dense_gemm.py#L90)

<a id="method-b34fcc4b6f2371"></a> 本版程序给出的调用/采集参数：A/B 表示 `--ab_dtype Float16`；累加表示 `--acc_dtype Float32`；MMA tile 的 M/N `--mma_tiler_mn 256,128`；cluster 的 M/N `--cluster_shape_mn 2,1`；问题的 M、N、K、L `--mnkl 8192,8192,8192,1`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/examples/python/CuTeDSL/blackwell/dense_gemm.py#L88)

<a id="method-bbdf6978f7ec2d"></a> 本版程序给出的调用/采集参数：A/B 表示 `--ab_dtype Float16`；累加表示 `--acc_dtype Float32`；MMA tile 的 M/N `--mma_tiler_mn 256,128`；cluster 的 M/N `--cluster_shape_mn 2,1`；问题的 M、N、K、L `--mnkl 8192,8192,8192,1`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/examples/python/CuTeDSL/blackwell/dense_gemm.py#L88)

<a id="method-09a2bd0ec1c102"></a> 本版程序给出的调用/采集参数：A/B 表示 `--ab_dtype Float16`；累加表示 `--acc_dtype Float32`；MMA tile 的 M/N `--mma_tiler_mn 256,128`；cluster 的 M/N `--cluster_shape_mn 2,1`；问题的 M、N、K、L `--mnkl 8192,8192,8192,1`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/NVIDIA/cutlass/blob/b2dd65dc864e09688245b316ac46c4a6cd07e15c/examples/python/CuTeDSL/blackwell/dense_gemm.py#L88)

<a id="method-abfdffc1dc0f67"></a> 本版程序给出的调用/采集参数：A/B 表示 `--ab_dtype Float16`；累加表示 `--acc_dtype Float32`；MMA tile 的 M/N `--mma_tiler_mn 256,128`；cluster 的 M/N `--cluster_shape_mn 2,1`；问题的 M、N、K、L `--mnkl 8192,8192,8192,1`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/python/CuTeDSL/blackwell/dense_gemm.py#L90)

<a id="method-3a96f1174084af"></a> 本版程序给出的调用/采集参数：A/B 表示 `--ab_dtype Float16`；累加表示 `--acc_dtype Float32`；MMA tile 的 M/N `--mma_tiler_mn 256,128`；cluster 的 M/N `--cluster_shape_mn 2,1`；问题的 M、N、K、L `--mnkl 8192,8192,8192,1`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/python/CuTeDSL/blackwell/dense_gemm.py#L88)

<a id="method-c5619dcdd09233"></a> 本版程序给出的调用/采集参数：A/B 表示 `--ab_dtype Float16`；累加表示 `--acc_dtype Float32`；MMA tile 的 M/N `--mma_tiler_mn 256,128`；cluster 的 M/N `--cluster_shape_mn 2,1`；问题的 M、N、K、L `--mnkl 8192,8192,8192,1`；预热迭代数 `--warmup_iterations 1`；计时迭代次数 `--iterations 10`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/python/CuTeDSL/blackwell/dense_gemm_alpha_beta_persistent.py#L90)

<a id="method-9398b7f3096c8f"></a> 本版程序给出的调用/采集参数：A/B 表示 `--ab_dtype Float16`；累加表示 `--acc_dtype Float32`；MMA tile 的 M/N `--mma_tiler_mn 256,128`；cluster 的 M/N `--cluster_shape_mn 2,1`；问题的 M、N、K、L `--mnkl 8192,8192,8192,1`；预热迭代数 `--warmup_iterations 1`；计时迭代次数 `--iterations 10`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/python/CuTeDSL/blackwell/dense_gemm_alpha_beta_persistent.py#L90)

<a id="method-bb4b907066dfb7"></a> 本版程序给出的调用/采集参数：A/B 表示 `--ab_dtype Float16`；累加表示 `--acc_dtype Float32`；MMA tile 的 M/N `--mma_tiler_mn 256,128`；cluster 的 M/N `--cluster_shape_mn 2,1`；问题的 M、N、K、L `--mnkl 8192,8192,8192,1`；预热迭代数 `--warmup_iterations 1`；计时迭代次数 `--iterations 10`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/examples/python/CuTeDSL/blackwell/dense_gemm_alpha_beta_persistent.py#L88)

<a id="method-b2516e953a2e59"></a> 本版程序给出的调用/采集参数：A/B 表示 `--ab_dtype Float16`；累加表示 `--acc_dtype Float32`；MMA tile 的 M/N `--mma_tiler_mn 256,128`；cluster 的 M/N `--cluster_shape_mn 2,1`；问题的 M、N、K、L `--mnkl 8192,8192,8192,1`；预热迭代数 `--warmup_iterations 1`；计时迭代次数 `--iterations 10`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/examples/python/CuTeDSL/blackwell/dense_gemm_alpha_beta_persistent.py#L88)

<a id="method-8bbdce5f8e254d"></a> 本版程序给出的调用/采集参数：A/B 表示 `--ab_dtype Float16`；累加表示 `--acc_dtype Float32`；MMA tile 的 M/N `--mma_tiler_mn 256,128`；cluster 的 M/N `--cluster_shape_mn 2,1`；问题的 M、N、K、L `--mnkl 8192,8192,8192,1`；预热迭代数 `--warmup_iterations 1`；计时迭代次数 `--iterations 10`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/examples/python/CuTeDSL/blackwell/dense_gemm_persistent.py#L84)

<a id="method-5ec8f084088644"></a> 本版程序给出的调用/采集参数：A/B 表示 `--ab_dtype Float16`；累加表示 `--acc_dtype Float32`；MMA tile 的 M/N `--mma_tiler_mn 256,128`；cluster 的 M/N `--cluster_shape_mn 2,1`；问题的 M、N、K、L `--mnkl 8192,8192,8192,1`；预热迭代数 `--warmup_iterations 1`；计时迭代次数 `--iterations 10`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/NVIDIA/cutlass/blob/b2dd65dc864e09688245b316ac46c4a6cd07e15c/examples/python/CuTeDSL/blackwell/dense_gemm_persistent.py#L87)

<a id="method-348526753a6ac5"></a> 本版程序给出的调用/采集参数：A/B 表示 `--ab_dtype Float16`；累加表示 `--acc_dtype Float32`；MMA tile 的 M/N `--mma_tiler_mn 256,128`；cluster 的 M/N `--cluster_shape_mn 2,1`；问题的 M、N、K、L `--mnkl 8192,8192,8192,1`；预热迭代数 `--warmup_iterations 1`；计时迭代次数 `--iterations 10`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/python/CuTeDSL/blackwell/dense_gemm_persistent.py#L84)

<a id="method-74fe75b70f6cf7"></a> 本版程序给出的调用/采集参数：A/B 表示 `--ab_dtype Float16`；累加表示 `--acc_dtype Float32`；MMA tile 的 M/N `--mma_tiler_mn 256,128`；cluster 的 M/N `--cluster_shape_mn 2,1`；问题的 M、N、K、L `--mnkl 8192,8192,8192,1`；预热迭代数 `--warmup_iterations 1`；计时迭代次数 `--iterations 10`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/NVIDIA/cutlass/blob/982748aa7356fa838c2ea4994ddcb0b2a4b4cefa/examples/python/CuTeDSL/blackwell/dense_gemm_persistent.py#L84)

<a id="method-bdb7e292fb2da7"></a> 本版程序给出的调用/采集参数：A/B 表示 `--ab_dtype Float16`；累加表示 `--acc_dtype Float32`；MMA tile 的 M/N `--mma_tiler_mn 256,128`；cluster 的 M/N `--cluster_shape_mn 2,1`；问题的 M、N、K、L `--mnkl 8192,8192,8192,1`；预热迭代数 `--warmup_iterations 1`；计时迭代次数 `--iterations 10`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/examples/python/CuTeDSL/blackwell/dense_gemm_persistent.py#L84)

<a id="method-b2c665209996b9"></a> 本版程序给出的调用/采集参数：A/B 表示 `--ab_dtype Float16`；累加表示 `--acc_dtype Float32`；MMA tile 的 M/N `--mma_tiler_mn 256,128`；cluster 的 M/N `--cluster_shape_mn 2,1`；问题的 M、N、K、L `--mnkl 8192,8192,8192,1`；预热迭代数 `--warmup_iterations 1`；计时迭代次数 `--iterations 10`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/python/CuTeDSL/blackwell/dense_gemm_persistent.py#L84)

<a id="method-1bf1aedae23698"></a> 本版程序给出的调用/采集参数：A/B 表示 `--ab_dtype Float16`；累加表示 `--acc_dtype Float32`；MMA tile 的 M/N `--mma_tiler_mn 256,128`；cluster 的 M/N `--cluster_shape_mn 2,1`；问题的 M、N、K、L `--mnkl 8192,8192,8192,1`；预热迭代数 `--warmup_iterations 1`；计时迭代次数 `--iterations 10`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/python/CuTeDSL/blackwell/dense_gemm_persistent.py#L87)

<a id="method-d844488ff03266"></a> 本版程序给出的调用/采集参数：A/B 表示 `--ab_dtype Float16`；累加表示 `--acc_dtype Float32`；MMA tile 的 M/N `--mma_tiler_mn 256,128`；cluster 的 M/N `--cluster_shape_mn 2,1`；问题的 M、N、K、L `--mnkl 8192,8192,8192,1`；预热迭代数 `--warmup_iterations 1`；计时迭代次数 `--iterations 10`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/examples/python/CuTeDSL/blackwell/dense_gemm_persistent_dynamic.py#L92)

<a id="method-ab4eb1487542ec"></a> 本版程序给出的调用/采集参数：A/B 表示 `--ab_dtype Float16`；累加表示 `--acc_dtype Float32`；MMA tile 的 M/N `--mma_tiler_mn 256,128`；cluster 的 M/N `--cluster_shape_mn 2,1`；问题的 M、N、K、L `--mnkl 8192,8192,8192,1`；预热迭代数 `--warmup_iterations 1`；计时迭代次数 `--iterations 10`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/examples/python/CuTeDSL/blackwell/dense_gemm_persistent_dynamic.py#L92)

<a id="method-3cfb679ffb458f"></a> 本版程序给出的调用/采集参数：A/B 表示 `--ab_dtype Float16`；累加表示 `--acc_dtype Float32`；MMA tile 的 M/N `--mma_tiler_mn 256,128`；cluster 的 M/N `--cluster_shape_mn 2,1`；问题的 M、N、K、L `--mnkl 8192,8192,8192,1`；预热迭代数 `--warmup_iterations 1`；计时迭代次数 `--iterations 10`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/NVIDIA/cutlass/blob/982748aa7356fa838c2ea4994ddcb0b2a4b4cefa/examples/python/CuTeDSL/blackwell/dense_gemm_persistent_dynamic.py#L92)

[返回已有采集脚本怎样选择测量范围（1）专题](../../profile/nsight-compute/nvidia-sm90/2025.1.1.0/h100-pcie-throughput.md#other-tools) · [GPU Wiki 目录](../../README.md)
