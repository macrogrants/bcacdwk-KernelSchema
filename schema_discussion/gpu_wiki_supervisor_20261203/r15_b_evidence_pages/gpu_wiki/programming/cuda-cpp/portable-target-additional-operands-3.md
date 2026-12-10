# PORTABLE · 预处理与工具链条件（3）

结合所选修订和函数查实际使用条件。它们描述源码的调用、测试或适用前提；静态定义与一次实机结果需分别核实。

<a id="operand-ef7ee665b5c1c3d"></a> `::cuda::std::uint32_t bmsk_clamp`。本处由 `_CCCL_CUDA_COMPILER` 对 `NVHPC` 的预处理判断 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/bmsk.h#L18)

<a id="operand-e1be690d1e73549"></a> `::cuda::std::uint32_t bmsk_wrap`。本处由 `_CCCL_CUDA_COMPILER` 对 `NVHPC` 的预处理判断 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/bmsk.h#L42)

<a id="operand-3f46d0a28b02596"></a> `::cuda::std::uint32_t get_sreg_aggr_smem_size`。本处由 `_CCCL_CUDA_COMPILER` 对 `NVHPC` 的预处理判断 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/get_sreg.h#L893)

<a id="operand-56daa7527ec0708"></a> `::cuda::std::uint32_t get_sreg_clock_hi`。本处由 `_CCCL_CUDA_COMPILER` 对 `NVHPC` 的预处理判断 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/get_sreg.h#L761)

<a id="operand-7753c43b158d91e"></a> `::cuda::std::uint32_t get_sreg_cluster_ctaid_x`。本处由 `_CCCL_CUDA_COMPILER` 对 `NVHPC` 的预处理判断 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/get_sreg.h#L460)

<a id="operand-d4de927ebd780c5"></a> `::cuda::std::uint32_t get_sreg_cluster_ctaid_y`。本处由 `_CCCL_CUDA_COMPILER` 对 `NVHPC` 的预处理判断 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/get_sreg.h#L482)

<a id="operand-5e30126444f6ef2"></a> `::cuda::std::uint32_t get_sreg_cluster_ctaid_z`。本处由 `_CCCL_CUDA_COMPILER` 对 `NVHPC` 的预处理判断 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/get_sreg.h#L504)

<a id="operand-87a15f65d0222f7"></a> `::cuda::std::uint32_t get_sreg_cluster_ctarank`。本处由 `_CCCL_CUDA_COMPILER` 对 `NVHPC` 的预处理判断 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/get_sreg.h#L592)

<a id="operand-d920bf78b588846"></a> `::cuda::std::uint32_t get_sreg_cluster_nctaid_x`。本处由 `_CCCL_CUDA_COMPILER` 对 `NVHPC` 的预处理判断 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/get_sreg.h#L526)

<a id="operand-cfcb7938c0293ef"></a> `::cuda::std::uint32_t get_sreg_cluster_nctaid_y`。本处由 `_CCCL_CUDA_COMPILER` 对 `NVHPC` 的预处理判断 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/get_sreg.h#L548)

<a id="operand-e8f15106531c8b7"></a> `::cuda::std::uint32_t get_sreg_cluster_nctaid_z`。本处由 `_CCCL_CUDA_COMPILER` 对 `NVHPC` 的预处理判断 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/get_sreg.h#L570)

<a id="operand-1b930401c841683"></a> `::cuda::std::uint32_t get_sreg_cluster_nctarank`。本处由 `_CCCL_CUDA_COMPILER` 对 `NVHPC` 的预处理判断 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/get_sreg.h#L614)

<a id="operand-98dbb49b594e64d"></a> `::cuda::std::uint32_t get_sreg_clusterid_x`。本处由 `_CCCL_CUDA_COMPILER` 对 `NVHPC` 的预处理判断 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/get_sreg.h#L328)

<a id="operand-6f7e58a38f95833"></a> `::cuda::std::uint32_t get_sreg_clusterid_y`。本处由 `_CCCL_CUDA_COMPILER` 对 `NVHPC` 的预处理判断 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/get_sreg.h#L350)

<a id="operand-43ea4f500daab2f"></a> `::cuda::std::uint32_t get_sreg_clusterid_z`。本处由 `_CCCL_CUDA_COMPILER` 对 `NVHPC` 的预处理判断 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/get_sreg.h#L372)

<a id="operand-838d2490f4c26d8"></a> `::cuda::std::uint32_t get_sreg_dynamic_smem_size`。本处由 `_CCCL_CUDA_COMPILER` 对 `NVHPC` 的预处理判断 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/get_sreg.h#L915)

<a id="operand-1d4bb32e3c77d44"></a> `::cuda::std::uint32_t get_sreg_globaltimer_hi`。本处由 `_CCCL_CUDA_COMPILER` 对 `NVHPC` 的预处理判断 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/get_sreg.h#L849)

<a id="operand-9d012a068db3f3a"></a> `::cuda::std::uint32_t get_sreg_globaltimer_lo`。本处由 `_CCCL_CUDA_COMPILER` 对 `NVHPC` 的预处理判断 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/get_sreg.h#L827)

<a id="operand-91277135faf1e77"></a> `::cuda::std::uint32_t get_sreg_lanemask_eq`。本处由 `_CCCL_CUDA_COMPILER` 对 `NVHPC` 的预处理判断 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/get_sreg.h#L636)

<a id="operand-42b6729e753b1c3"></a> `::cuda::std::uint32_t get_sreg_lanemask_ge`。本处由 `_CCCL_CUDA_COMPILER` 对 `NVHPC` 的预处理判断 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/get_sreg.h#L702)

<a id="operand-b830193bc3680bc"></a> `::cuda::std::uint32_t get_sreg_lanemask_gt`。本处由 `_CCCL_CUDA_COMPILER` 对 `NVHPC` 的预处理判断 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/get_sreg.h#L724)

<a id="operand-09a9996230f57ea"></a> `::cuda::std::uint32_t get_sreg_lanemask_le`。本处由 `_CCCL_CUDA_COMPILER` 对 `NVHPC` 的预处理判断 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/get_sreg.h#L658)

<a id="operand-b2525e10554f566"></a> `::cuda::std::uint32_t get_sreg_lanemask_lt`。本处由 `_CCCL_CUDA_COMPILER` 对 `NVHPC` 的预处理判断 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/get_sreg.h#L680)

<a id="operand-f8cebec02dae5a2"></a> `::cuda::std::uint32_t get_sreg_nclusterid_x`。本处由 `_CCCL_CUDA_COMPILER` 对 `NVHPC` 的预处理判断 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/get_sreg.h#L394)

<a id="operand-8e5cf87862accea"></a> `::cuda::std::uint32_t get_sreg_nclusterid_y`。本处由 `_CCCL_CUDA_COMPILER` 对 `NVHPC` 的预处理判断 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/get_sreg.h#L416)

<a id="operand-16c37b15beef1ae"></a> `::cuda::std::uint32_t get_sreg_nclusterid_z`。本处由 `_CCCL_CUDA_COMPILER` 对 `NVHPC` 的预处理判断 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/get_sreg.h#L438)

<a id="operand-c9c896382f82055"></a> `::cuda::std::uint32_t get_sreg_nsmid`。本处由 `_CCCL_CUDA_COMPILER` 对 `NVHPC` 的预处理判断 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/get_sreg.h#L263)

<a id="operand-1e89f1fdfd37f79"></a> `::cuda::std::uint32_t get_sreg_nwarpid`。本处由 `_CCCL_CUDA_COMPILER` 对 `NVHPC` 的预处理判断 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/get_sreg.h#L136)

<a id="operand-79d67131f63ad33"></a> `::cuda::std::uint32_t get_sreg_total_smem_size`。本处由 `_CCCL_CUDA_COMPILER` 对 `NVHPC` 的预处理判断 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/get_sreg.h#L871)

<a id="operand-e87a6c4578384f7"></a> `::cuda::std::uint32_t getctarank`。本处由 `_CCCL_CUDA_COMPILER` 对 `NVHPC` 的预处理判断 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/getctarank.h#L20)

<a id="operand-90a89a73803dc1f"></a> `::cuda::std::uint64_t get_sreg_clock64`。本处由 `_CCCL_CUDA_COMPILER` 对 `NVHPC` 的预处理判断 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/get_sreg.h#L783)

<a id="operand-09ababd5439e64b"></a> `::cuda::std::uint64_t get_sreg_current_graph_exec`。本处由 `_CCCL_CUDA_COMPILER` 对 `NVHPC` 的预处理判断 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/get_sreg.h#L937)

<a id="operand-3088b8386de560f"></a> `::cuda::std::uint64_t get_sreg_globaltimer`。本处由 `_CCCL_CUDA_COMPILER` 对 `NVHPC` 的预处理判断 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/get_sreg.h#L805)

<a id="operand-2b23ef3f7979400"></a> `_CCCL_TARGET_CONSTEXPR ::cuda::arch_id current_arch_id`。本处由 `_CCCL_CUDA_COMPILER` 对 `NVHPC` 的预处理判断 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__device/arch_id.h#L197)

<a id="operand-663dc3715780be7"></a> `allocate`。本处由 `_CCCL_CUDA_COMPILATION` 的编译环境判定 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/allocator/temporary_allocator.h#L73)

<a id="operand-932731c4e377cd8"></a> `barrier_cluster_arrive`。本处由 `_CCCL_CUDA_COMPILER` 对 `NVHPC` 的预处理判断 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/barrier_cluster.h#L17)

<a id="operand-6673344f772f337"></a> `barrier_cluster_arrive`。本处由 `_CCCL_CUDA_COMPILER` 对 `NVHPC` 的预处理判断 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/barrier_cluster.h#L60)

<a id="operand-615122919538c30"></a> `barrier_cluster_arrive`。本处由 `_CCCL_CUDA_COMPILER` 对 `NVHPC` 的预处理判断 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/barrier_cluster.h#L83)

<a id="operand-9536a7700675187"></a> `barrier_cluster_wait`。本处由 `_CCCL_CUDA_COMPILER` 对 `NVHPC` 的预处理判断 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/barrier_cluster.h#L37)

<a id="operand-901e5ae8e2382ab"></a> `barrier_cluster_wait`。本处由 `_CCCL_CUDA_COMPILER` 对 `NVHPC` 的预处理判断 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/barrier_cluster.h#L106)

<a id="operand-51ff74ddb570ad0"></a> `create_fake_strided_mdspan`。本处由 `_CCCL_CUDA_COMPILER` 对 `NVCC, <, 12, 6` 的预处理判断 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/algorithm/common.cuh#L65)

<a id="operand-9a880fb33e8e6e2"></a> `cudax_require_impl`。本处由 `_CCCL_CUDA_COMPILER` 对 `CLANG` 的预处理判断 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/common/testing.cuh#L43)

<a id="operand-4e45ddbe756c022"></a> `current_compute_capability`。本处由 `_CCCL_CUDA_COMPILER` 对 `NVHPC` 的预处理判断 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__device/compute_capability.h#L210)

<a id="operand-47f4776d216dfdb"></a> `enable_smem_spilling`。本处由 `_CCCL_CUDA_COMPILER` 对 `NVHPC` 的预处理判断 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/pragmas/enable_smem_spilling.h#L33)

<a id="operand-de5c88673ada9f5"></a> `exit`。本处由 `_CCCL_CUDA_COMPILER` 对 `NVHPC` 的预处理判断 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/exit.h#L16)

<a id="operand-40965ad224a7294"></a> `get_sreg_is_explicit_cluster`。本处由 `_CCCL_CUDA_COMPILER` 对 `NVHPC` 的预处理判断 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/get_sreg.h#L300)

<a id="operand-a57d3654fcf2bc7"></a> `sincos`。本处由 `_LIBCUDACXX_HAS_NVFP16` 的编译环境判定 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__cmath/sincos.h#L111)

<a id="operand-fbc7241fd6e31f3"></a> `sincos`。本处由 `_LIBCUDACXX_HAS_NVBF16` 的编译环境判定 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__cmath/sincos.h#L118)

<a id="operand-f837613e82487e7"></a> `trap`。本处由 `_CCCL_CUDA_COMPILER` 对 `NVHPC` 的预处理判断 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/trap.h#L16)

[返回PORTABLE 专题](target-selection.md#target-evidence) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-target-evidence-guide.md#category-48e870b2a)
