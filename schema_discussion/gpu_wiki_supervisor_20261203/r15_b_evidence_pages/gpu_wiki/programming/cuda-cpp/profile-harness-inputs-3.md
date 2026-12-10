# 已有采集脚本怎样选择测量范围（3）

复用已有作者配方时先核脚本真正读取的参数；程序参数、独立测量结果与一份可导入报告各保留其本身的证据。

<a id="method-cad071bad55232"></a> 本版程序给出的调用/采集参数：问题的 M、N、K、L `--mnkl 4096,4096,4096,4`；A/B 表示 `--ab_dtype Float8E4M3FN`；累加表示 `--acc_dtype Float32`；MMA tile 的 M/N `--mma_tiler_mn 128,128`；cluster 的 M/N `--cluster_shape_mn 1,2`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/NVIDIA/cutlass/blob/39b352fa9341cd39e5e0fa90721e6f09c751c8ff/examples/python/CuTeDSL/cute/blackwell/kernel/blockwise_gemm/blockwise_gemm.py#L87)

<a id="method-4ce5107e95b062"></a> 本版程序给出的调用/采集参数：问题的 M、N、K、L `--mnkl 256,4096,4096,16`；A/B 表示 `--ab_dtype Float8E4M3FN`；累加表示 `--acc_dtype Float32`；MMA tile 的 M/N `--mma_tiler_mn 128,128`；cluster 的 M/N `--cluster_shape_mn 1,2`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/python/CuTeDSL/cute/blackwell/kernel/blockwise_gemm/contiguous_grouped_gemm.py#L103)

<a id="method-d9e128dfa2e07c"></a> 本版程序给出的调用/采集参数：问题的 M、N、K、L `--mnkl 256,4096,4096,16`；A/B 表示 `--ab_dtype Float8E4M3FN`；累加表示 `--acc_dtype Float32`；MMA tile 的 M/N `--mma_tiler_mn 128,128`；cluster 的 M/N `--cluster_shape_mn 1,2`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/NVIDIA/cutlass/blob/39b352fa9341cd39e5e0fa90721e6f09c751c8ff/examples/python/CuTeDSL/cute/blackwell/kernel/blockwise_gemm/contiguous_grouped_gemm.py#L103)

<a id="method-af00d370954561"></a> 本版程序给出的调用/采集参数：问题的 M、N、K、L `--mnkl 256,4096,4096,16`；A/B 表示 `--ab_dtype Float8E4M3FN`；累加表示 `--acc_dtype Float32`；MMA tile 的 M/N `--mma_tiler_mn 128,128`；cluster 的 M/N `--cluster_shape_mn 1,2`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/NVIDIA/cutlass/blob/39b352fa9341cd39e5e0fa90721e6f09c751c8ff/examples/python/CuTeDSL/cute/blackwell/kernel/blockwise_gemm/masked_grouped_gemm.py#L102)

<a id="method-2efcf59a549cc0"></a> 本版程序给出的调用/采集参数：问题的 M、N、K、L `--mnkl 256,4096,4096,16`；A/B 表示 `--ab_dtype Float8E4M3FN`；累加表示 `--acc_dtype Float32`；MMA tile 的 M/N `--mma_tiler_mn 128,128`；cluster 的 M/N `--cluster_shape_mn 1,2`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/python/CuTeDSL/cute/blackwell/kernel/blockwise_gemm/masked_grouped_gemm.py#L102)

<a id="method-3a7cac230b8660"></a> 本版程序给出的调用/采集参数：A/B 表示 `--ab_dtype Float16`；累加表示 `--acc_dtype Float32`；MMA tile 的 M/N `--mma_tiler_mn 256,128`；cluster 的 M/N `--cluster_shape_mn 2,1`；问题的 M、N、K、L `--mnkl 8192,8192,8192,1`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/python/CuTeDSL/cute/blackwell/kernel/dense_gemm/dense_gemm.py#L88)

<a id="method-7d8314471bb8b2"></a> 本版程序给出的调用/采集参数：A/B 表示 `--ab_dtype Float16`；累加表示 `--acc_dtype Float32`；MMA tile 的 M/N `--mma_tiler_mn 256,128`；cluster 的 M/N `--cluster_shape_mn 2,1`；问题的 M、N、K、L `--mnkl 8192,8192,8192,1`；预热迭代数 `--warmup_iterations 1`；计时迭代次数 `--iterations 10`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/python/CuTeDSL/cute/blackwell/kernel/dense_gemm/dense_gemm_alpha_beta_persistent.py#L88)

<a id="method-a099da34276821"></a> 本版程序给出的调用/采集参数：A/B 表示 `--ab_dtype Float16`；累加表示 `--acc_dtype Float32`；MMA tile 的 M/N `--mma_tiler_mn 256,128`；cluster 的 M/N `--cluster_shape_mn 2,1`；问题的 M、N、K、L `--mnkl 8192,8192,8192,1`；预热迭代数 `--warmup_iterations 1`；计时迭代次数 `--iterations 10`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/python/CuTeDSL/cute/blackwell/kernel/dense_gemm/dense_gemm_persistent.py#L84)

<a id="method-885ff49dcce4e9"></a> 本版程序给出的调用/采集参数：A/B 表示 `--ab_dtype Float16`；累加表示 `--acc_dtype Float32`；MMA tile 的 M/N `--mma_tiler_mn 256,128`；cluster 的 M/N `--cluster_shape_mn 2,1`；问题的 M、N、K、L `--mnkl 8192,8192,8192,1`；预热迭代数 `--warmup_iterations 1`；计时迭代次数 `--iterations 10`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/python/CuTeDSL/cute/blackwell/kernel/dense_gemm/dense_gemm_persistent_dynamic.py#L95)

<a id="method-840aef00d36fb0"></a> 本版程序给出的调用/采集参数：A/B 表示 `--ab_dtype Float16`；累加表示 `--acc_dtype Float32`；MMA tile 的 M/N `--mma_tiler_mn 256,128`；cluster 的 M/N `--cluster_shape_mn 2,1`；问题的 M、N、K、L `--mnkl 8192,8192,8192,1`；预热迭代数 `--warmup_iterations 1`；计时迭代次数 `--iterations 10`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/python/CuTeDSL/cute/blackwell/kernel/dense_gemm/dense_gemm_persistent_prefetch.py#L118)

<a id="method-6372444205aeea"></a> 本版程序给出的调用/采集参数：A/B 表示 `--ab_dtype Float16`；累加表示 `--acc_dtype Float32`；MMA tile 的 M/N `--mma_tiler_mn 256,128`；cluster 的 M/N `--cluster_shape_mn 2,1`；问题的 M、N、K、L `--mnkl 8192,8192,8192,1`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/python/CuTeDSL/cute/blackwell/kernel/dense_gemm/dense_gemm_software_pipeline.py#L86)

<a id="method-f6aa46838faecb"></a> 本版程序给出的调用/采集参数：A/B 表示 `--ab_dtype Float16`；累加表示 `--acc_dtype Float32`；MMA tile 的 M/N `--mma_tiler_mn 256,128`；cluster 的 M/N `--cluster_shape_mn 2,1`；问题的 M、N、K、L `--mnkl 8192,8192,8192,1`；预热迭代数 `--warmup_iterations 1`；计时迭代次数 `--iterations 10`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/python/CuTeDSL/cute/blackwell/kernel/distributed/distributed_all_gather_gemm_blackwell.py#L117)

<a id="method-cc8a2d1390d0a0"></a> 本版程序给出的调用/采集参数：A/B 表示 `--ab_dtype Float16`；累加表示 `--acc_dtype Float32`；MMA tile 的 M/N `--mma_tiler_mn 128,64`；cluster 的 M/N `--cluster_shape_mn 1,1`；预热迭代数 `--warmup_iterations 1`；计时迭代次数 `--iterations 10`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/python/CuTeDSL/cute/blackwell/kernel/grouped_gemm/grouped_gemm.py#L72)

<a id="method-479cab0b0721b0"></a> 本版程序给出的调用/采集参数：累加表示 `--acc_dtype Float32`；cluster 的 M/N `--cluster_shape_mn 1,1`；问题的 M、N、K、L `--mnkl 256,512,8192,1`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/python/CuTeDSL/cute/blackwell/kernel/mixed_input_gemm/grouped_mixed_input_gemm.py#L137)

<a id="method-f86fa9c20ab6bb"></a> 本版程序给出的调用/采集参数：累加表示 `--acc_dtype Float32`；cluster 的 M/N `--cluster_shape_mn 1,1`；问题的 M、N、K、L `--mnkl 4096,8,8192,32`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/python/CuTeDSL/cute/blackwell/kernel/mixed_input_gemm/grouped_mixed_input_gemm_acc_scale.py#L88)

<a id="method-400c988e703321"></a> 本版程序给出的调用/采集参数：累加表示 `--acc_dtype Float32`；cluster 的 M/N `--cluster_shape_mn 1,1`；问题的 M、N、K、L `--mnkl 256,512,8192,1`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/python/CuTeDSL/cute/blackwell/kernel/mixed_input_gemm/mixed_input_gemm.py#L121)

<a id="method-a014807066ee8e"></a> 本版程序给出的调用/采集参数：输入表示 `--dtype BFloat16`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/python/CuTeDSL/cute/blackwell/kernel/rmsnorm/rmsnorm.py#L96)

<a id="method-c4f2f334f3b33c"></a> 本版程序给出的调用/采集参数：问题的 M、N、K、L `--mnkl 1024,1024,1024,1`；累加表示 `--acc_dtype Float32`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/python/CuTeDSL/cute/blackwell_geforce/kernel/blockscaled_gemm/dense_blockscaled_gemm_persistent_cooperative.py#L111)

<a id="method-38d9d99e740863"></a> 本版程序给出的调用/采集参数：问题的 M、N、K、L `--mnkl 1024,1024,1024,1`；累加表示 `--acc_dtype Float32`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/python/CuTeDSL/cute/blackwell_geforce/kernel/blockscaled_gemm/dense_blockscaled_gemm_persistent_pingpong.py#L118)

<a id="method-648eecea1fce3b"></a> 本版程序给出的调用/采集参数：问题的 M、N、K、L `--mnkl 8192,8192,8192,1`；累加表示 `--acc_dtype Float32`；A 的主轴 `--a_major k`；B 的主轴 `--b_major k`；C 的主轴 `--c_major n`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/python/CuTeDSL/cute/blackwell_geforce/kernel/dense_gemm/dense_gemm.py#L78)

<a id="method-4f50e24d482032"></a> 本版程序给出的调用/采集参数：MMA tile 的 M/N `--mma_tiler_mn 64,128`；计时迭代次数 `--iterations 10`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/python/CuTeDSL/cute/hopper/kernel/attention/fmha.py#L59)

<a id="method-8f61b9e15cc39a"></a> 本版程序给出的调用/采集参数：问题的 M、N、K、L `--mnkl 8192,8192,8192,1`；cluster 的 M/N `--cluster_shape_mn 1,1`；累加表示 `--acc_dtype Float32`；A 的主轴 `--a_major k`；B 的主轴 `--b_major k`；C 的主轴 `--c_major n`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/python/CuTeDSL/cute/hopper/kernel/dense_gemm/dense_gemm.py#L81)

<a id="method-9ad689d454609f"></a> 本版程序给出的调用/采集参数：问题的 M、N、K、L `--mnkl 8192,8192,8192,1`；cluster 的 M/N `--cluster_shape_mn 1,1`；累加表示 `--acc_dtype Float32`；A 的主轴 `--a_major k`；B 的主轴 `--b_major k`；C 的主轴 `--c_major n`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/python/CuTeDSL/cute/hopper/kernel/dense_gemm/dense_gemm_persistent.py#L82)

<a id="method-b1e84cbb11df97"></a> 本版程序给出的调用/采集参数：A/B 表示 `--ab_dtype Float16`；累加表示 `--acc_dtype Float32`；MMA tile 的 M/N `--mma_tiler_mn 256,128`；cluster 的 M/N `--cluster_shape_mn 2,1`；问题的 M、N、K、L `--mnkl 8192,8192,8192,1`；预热迭代数 `--warmup_iterations 1`；计时迭代次数 `--iterations 10`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/python/CuTeDSL/cute_ext/blackwell/dense_gemm_cute_pipeline.py#L88)

<a id="method-698cc22cc0d25b"></a> 本版程序给出的调用/采集参数：A/B 表示 `--ab_dtype Float16`；累加表示 `--acc_dtype Float32`；MMA tile 的 M/N `--mma_tiler_mn 256,128`；cluster 的 M/N `--cluster_shape_mn 2,1`；问题的 M、N、K、L `--mnkl 8192,8192,8192,1`；预热迭代数 `--warmup_iterations 1`；计时迭代次数 `--iterations 10`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/examples/python/CuTeDSL/distributed/distributed_all_gather_gemm_blackwell.py#L114)

<a id="method-d854ed26d5d557"></a> 本版程序给出的调用/采集参数：A/B 表示 `--ab_dtype Float16`；累加表示 `--acc_dtype Float32`；MMA tile 的 M/N `--mma_tiler_mn 256,128`；cluster 的 M/N `--cluster_shape_mn 2,1`；问题的 M、N、K、L `--mnkl 8192,8192,8192,1`；预热迭代数 `--warmup_iterations 1`；计时迭代次数 `--iterations 10`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/python/CuTeDSL/distributed/distributed_all_gather_gemm_blackwell.py#L114)

<a id="method-aa30d5d8e08692"></a> 本版程序给出的调用/采集参数：A/B 表示 `--ab_dtype Float16`；累加表示 `--acc_dtype Float32`；MMA tile 的 M/N `--mma_tiler_mn 256,128`；cluster 的 M/N `--cluster_shape_mn 2,1`；问题的 M、N、K、L `--mnkl 8192,8192,8192,1`；预热迭代数 `--warmup_iterations 1`；计时迭代次数 `--iterations 10`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/examples/python/CuTeDSL/distributed/distributed_all_gather_gemm_blackwell.py#L114)

<a id="method-4f558bbee12ba6"></a> 本版程序给出的调用/采集参数：A/B 表示 `--ab_dtype Float16`；累加表示 `--acc_dtype Float32`；MMA tile 的 M/N `--mma_tiler_mn 256,128`；cluster 的 M/N `--cluster_shape_mn 2,1`；问题的 M、N、K、L `--mnkl 8192,8192,8192,1`；预热迭代数 `--warmup_iterations 1`；计时迭代次数 `--iterations 10`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/python/CuTeDSL/distributed/distributed_all_gather_gemm_blackwell.py#L114)

<a id="method-08a3f2d93a073d"></a> 本版程序给出的调用/采集参数：A/B 表示 `--ab_dtype Float16`；累加表示 `--acc_dtype Float32`；MMA tile 的 M/N `--mma_tiler_mn 256,128`；cluster 的 M/N `--cluster_shape_mn 2,1`；问题的 M、N、K、L `--mnkl 8192,8192,8192,1`；预热迭代数 `--warmup_iterations 1`；计时迭代次数 `--iterations 10`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/examples/python/CuTeDSL/experimental/blackwell/dense_gemm_cute_pipeline.py#L88)

<a id="method-c0e7a982e38930"></a> 本版程序给出的调用/采集参数：A/B 表示 `--ab_dtype Float16`；累加表示 `--acc_dtype Float32`；MMA tile 的 M/N `--mma_tiler_mn 256,128`；cluster 的 M/N `--cluster_shape_mn 2,1`；问题的 M、N、K、L `--mnkl 8192,8192,8192,1`；预热迭代数 `--warmup_iterations 1`；计时迭代次数 `--iterations 10`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/examples/python/CuTeDSL/experimental/blackwell/dense_gemm_cute_pipeline.py#L88)

<a id="method-28c13c7f9d58c1"></a> 本版程序给出的调用/采集参数：问题的 M、N、K、L `--mnkl 8192,8192,8192,1`；cluster 的 M/N `--cluster_shape_mn 1,1`；累加表示 `--acc_dtype Float32`；A 的主轴 `--a_major k`；B 的主轴 `--b_major k`；C 的主轴 `--c_major n`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/python/CuTeDSL/hopper/dense_gemm.py#L84)

<a id="method-8067ce7bd0ba8a"></a> 本版程序给出的调用/采集参数：问题的 M、N、K、L `--mnkl 8192,8192,8192,1`；cluster 的 M/N `--cluster_shape_mn 1,1`；累加表示 `--acc_dtype Float32`；A 的主轴 `--a_major k`；B 的主轴 `--b_major k`；C 的主轴 `--c_major n`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/NVIDIA/cutlass/blob/b2dd65dc864e09688245b316ac46c4a6cd07e15c/examples/python/CuTeDSL/hopper/dense_gemm.py#L83)

<a id="method-0c273bb93c045a"></a> 本版程序给出的调用/采集参数：问题的 M、N、K、L `--mnkl 8192,8192,8192,1`；cluster 的 M/N `--cluster_shape_mn 1,1`；累加表示 `--acc_dtype Float32`；A 的主轴 `--a_major k`；B 的主轴 `--b_major k`；C 的主轴 `--c_major n`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/examples/python/CuTeDSL/hopper/dense_gemm.py#L81)

<a id="method-9806e57ce188e4"></a> 本版程序给出的调用/采集参数：问题的 M、N、K、L `--mnkl 8192,8192,8192,1`；cluster 的 M/N `--cluster_shape_mn 1,1`；累加表示 `--acc_dtype Float32`；A 的主轴 `--a_major k`；B 的主轴 `--b_major k`；C 的主轴 `--c_major n`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/python/CuTeDSL/hopper/dense_gemm.py#L83)

<a id="method-08ad882691b33f"></a> 本版程序给出的调用/采集参数：问题的 M、N、K、L `--mnkl 8192,8192,8192,1`；cluster 的 M/N `--cluster_shape_mn 1,1`；累加表示 `--acc_dtype Float32`；A 的主轴 `--a_major k`；B 的主轴 `--b_major k`；C 的主轴 `--c_major n`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/python/CuTeDSL/hopper/dense_gemm.py#L84)

<a id="method-8a9ded666b4cd7"></a> 本版程序给出的调用/采集参数：问题的 M、N、K、L `--mnkl 8192,8192,8192,1`；cluster 的 M/N `--cluster_shape_mn 1,1`；累加表示 `--acc_dtype Float32`；A 的主轴 `--a_major k`；B 的主轴 `--b_major k`；C 的主轴 `--c_major n`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/python/CuTeDSL/hopper/dense_gemm_persistent.py#L85)

<a id="method-63310112a74a46"></a> 本版程序给出的调用/采集参数：问题的 M、N、K、L `--mnkl 8192,8192,8192,1`；cluster 的 M/N `--cluster_shape_mn 1,1`；累加表示 `--acc_dtype Float32`；A 的主轴 `--a_major k`；B 的主轴 `--b_major k`；C 的主轴 `--c_major n`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/examples/python/CuTeDSL/hopper/dense_gemm_persistent.py#L82)

<a id="method-d9c57d865a0837"></a> 本版程序给出的调用/采集参数：问题的 M、N、K、L `--mnkl 8192,8192,8192,1`；cluster 的 M/N `--cluster_shape_mn 1,1`；累加表示 `--acc_dtype Float32`；A 的主轴 `--a_major k`；B 的主轴 `--b_major k`；C 的主轴 `--c_major n`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/python/CuTeDSL/hopper/dense_gemm_persistent.py#L85)

<a id="method-8466d194c1a75c"></a> 本版程序给出的调用/采集参数：MMA tile 的 M/N `--mma_tiler_mn 64,128`；计时迭代次数 `--iterations 10`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/examples/python/CuTeDSL/hopper/fmha.py#L59)

<a id="method-cb2b5e104fb512"></a> 本版程序给出的调用/采集参数：MMA tile 的 M/N `--mma_tiler_mn 64,128`；计时迭代次数 `--iterations 10`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/python/CuTeDSL/hopper/fmha.py#L59)

<a id="method-7940cb7fe67a0d"></a> 本版程序给出的调用/采集参数：MMA tile 的 M/N `--mma_tiler_mn 64,128`；计时迭代次数 `--iterations 10`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/NVIDIA/cutlass/blob/982748aa7356fa838c2ea4994ddcb0b2a4b4cefa/examples/python/CuTeDSL/hopper/fmha.py#L59)

<a id="method-d5dd727683c6a2"></a> 本版程序给出的调用/采集参数：MMA tile 的 M/N `--mma_tiler_mn 64,128`；计时迭代次数 `--iterations 10`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/python/CuTeDSL/hopper/fmha.py#L59)

<a id="method-5ccd8d6ecbefc3"></a> 本版程序给出的调用/采集参数：MMA tile 的 M/N `--mma_tiler_mn 64,128`；计时迭代次数 `--iterations 10`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/examples/python/CuTeDSL/hopper/fmha.py#L59)

<a id="method-5955602fb47a56"></a> 本版程序给出的调用/采集参数：A/B 表示 `--ab_dtype Float4E2M1FN`；MMA tile 的 M/N `--mma_tiler_mn 256,128`；cluster 的 M/N `--cluster_shape_mn 2,1`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L116)

<a id="method-5f77b5168fd037"></a> 本版程序给出的调用/采集参数：问题的 M、N、K、L `--mnkl 8192,8192,1024,1`；A/B 表示 `--ab_dtype Float4E2M1FN`；MMA tile 的 M/N `--mma_tiler_mn 256,128`；cluster 的 M/N `--cluster_shape_mn 2,1`；预热迭代数 `--warmup_iterations 1`；计时迭代次数 `--iterations 10`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L560)

<a id="method-47632e01202c03"></a> 本版程序给出的调用/采集参数：A/B 表示 `--ab_dtype Float16`；累加表示 `--acc_dtype Float32`；MMA tile 的 M/N `--mma_tiler_mn 256,128`；cluster 的 M/N `--cluster_shape_mn 2,1`；问题的 M、N、K、L `--mnkl 8192,8192,8192,1`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L90)

<a id="method-55da660263fd49"></a> 本版程序给出的调用/采集参数：A/B 表示 `--ab_dtype Float16`；累加表示 `--acc_dtype Float32`；MMA tile 的 M/N `--mma_tiler_mn 256,128`；cluster 的 M/N `--cluster_shape_mn 2,1`；问题的 M、N、K、L `--mnkl 8192,8192,8192,1`；预热迭代数 `--warmup_iterations 1`；计时迭代次数 `--iterations 10`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_cute_pipeline.py#L90)

<a id="method-973d0a74687596"></a> 本版程序给出的调用/采集参数：A/B 表示 `--ab_dtype Float16`；累加表示 `--acc_dtype Float32`；MMA tile 的 M/N `--mma_tiler_mn 256,128`；cluster 的 M/N `--cluster_shape_mn 2,1`；问题的 M、N、K、L `--mnkl 8192,8192,8192,1`；预热迭代数 `--warmup_iterations 1`；计时迭代次数 `--iterations 10`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L86)

<a id="method-b9a53abf710607"></a> 本版程序给出的调用/采集参数：A/B 表示 `--ab_dtype Float16`；累加表示 `--acc_dtype Float32`；MMA tile 的 M/N `--mma_tiler_mn 256,128`；cluster 的 M/N `--cluster_shape_mn 2,1`；问题的 M、N、K、L `--mnkl 8192,8192,8192,1`；预热迭代数 `--warmup_iterations 1`；计时迭代次数 `--iterations 10`；跳过输出参考检查 `--skip_ref_check`。这条配方跳过参考检查；同输入要先单独验输出。 [程序原位](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L120)

<a id="method-69399cb6389491"></a> 本版程序给出的调用/采集参数：A/B 表示 `--ab_dtype Float16`；累加表示 `--acc_dtype Float32`；MMA tile 的 M/N `--mma_tiler_mn 256,128`；cluster 的 M/N `--cluster_shape_mn 2,1`；问题的 M、N、K、L `--mnkl 8192,8192,8192,1`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_software_pipeline.py#L88)

<a id="method-1e733778e13e81"></a> 该程序检查 profiler 的开关或环境后选择测试路径；原处实际标记为 `NCU`, `--query-metrics`, `--chip`。单有这个开关不表示生成了目标报告。 [程序原位](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/scripts/quick_plot_pm.py#L2)

<a id="method-e0f12707d489f5"></a> 该程序检查 profiler 的开关或环境后选择测试路径；原处实际标记为 `--profiler`。单有这个开关不表示生成了目标报告。 [程序原位](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/evaluation/cli_adapter.py#L14)

<a id="method-e0538ee3b118b7"></a> 该程序检查 profiler 的开关或环境后选择测试路径；原处实际标记为 `NCU`, `PROFILE_JSON`, `NCU_BIN`。单有这个开关不表示生成了目标报告。 [程序原位](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/evaluation/ncu_profile.py#L2)

<a id="method-62f07b31f3772f"></a> 本版程序给出的调用/采集参数：按原 AMD 卡和 counter 配置采集性能计数 `--pmc`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/evaluation/source_diagnostics.py#L4)

<a id="method-a9bdd2f52c5a7f"></a> 该程序检查 profiler 的开关或环境后选择测试路径；原处实际标记为 `--profiler`。单有这个开关不表示生成了目标报告。 [程序原位](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/evaluation/tool_requests.py#L46)

<a id="method-3d36e8388ccb69"></a> 该程序检查 profiler 的开关或环境后选择测试路径；原处实际标记为 `--report`, `--tag`, `NCU`。单有这个开关不表示生成了目标报告。 [程序原位](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/nvidia/ncu_helpers/analyze_reports.py#L16)

<a id="method-24c9dadd717297"></a> 本版程序给出的调用/采集参数：应用重放/多进程通信器 `--communicator shmem`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/skills/atrex-gpu-gateway/reference/collectives.md#L96)

<a id="method-81be1280b7dd68"></a> 本版程序给出的调用/采集参数：token 数 `--num-tokens`。该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。 [程序原位](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/tests/test_mega_moe.py#L132)

[返回已有采集脚本怎样选择测量范围（3）专题](../../profile/nsight-compute/nvidia-sm90/2025.1.1.0/h100-pcie-throughput.md#other-tools) · [GPU Wiki 目录](../../README.md)
