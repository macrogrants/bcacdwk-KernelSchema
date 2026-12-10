# 固定文档中的配置与量纲（3）

这些原行分别属于库的支持声明、布局/配置或作者实验。识别完整表头和目标后再使用；相对排名不提供独立性能归因。

<a id="data-07a9cfcf6a6668"></a> `STS.32` 在 `SASS Instruction → Optimization Mapping` 的该行给出 `SASS Pattern` `STS.32`, `Meaning` `32-bit shared store`, `Action` `Widen to 128-bit`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/resources/reference/profile_guide.md#L457)

<a id="data-e6c5500b9ace40"></a> `Scheduler` 在 `Blackwell Warp-specialized Persistent Kernel` 的该行给出 `Warp` `1`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/blackwell_cluster_launch_control.md#L109)

<a id="data-286306a74b29a1"></a> `Simple kernel` 在 `Quick Reference` 的该行给出 `Print Condition` `threadIdx.x == 0`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/.claude/skills/debug-cuda-crash/SKILL.md#L366)

<a id="data-9dacfe36a4c59e"></a> `Softmax bwd (2 tensors)` 在 `SMEM Limits on SM120 (99 KB, max cluster_n=8)` 的该行给出 `Kernel` `Softmax bwd (2 tensors)`, `fp32 max N` `65536`, `bf16 max N` `131072`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/benchmarks/sm120_cluster_benchmark.md#L75)

<a id="data-cbc2d66aaf1c97"></a> `Softmax bwd` 在 `SM120 fp32 Cluster Thresholds` 的该行给出 `Default fp32 thresholds` `(16K,1) (32K,2) (64K,4) (128K,8)`, `SM12x fp32 thresholds` `(8K,1) (16K,2) (32K,4) (64K,8)`, `Reason` `2 SMEM tensors`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/benchmarks/sm120_cluster_benchmark.md#L54)

<a id="data-4ab1dcb70ec3e5"></a> `Softmax fwd (1 tensor)` 在 `SMEM Limits on SM120 (99 KB, max cluster_n=8)` 的该行给出 `Kernel` `Softmax fwd (1 tensor)`, `fp32 max N` `131072`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/benchmarks/sm120_cluster_benchmark.md#L74)

<a id="data-395223da75bea9"></a> `SpTensorOp` 在 `Warp-level Matrix Multiply with Tensor Cores` 的该行给出 `Instruction Shape` `16-by-8-by-128`, `Warp Shapes` `64x64x128, 64x32x128, 32x64x128, 32x32x128`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/functionality.md#L121)

<a id="data-305dbc82761799"></a> `SpTensorOp` 在 `Warp-level Matrix Multiply with Tensor Cores` 的该行给出 `Instruction Shape` `16-by-8-by-16`, `Warp Shapes` `64x64x16, 64x32x16, 32x64x16, 32x32x16`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/functionality.md#L118)

<a id="data-9d0b24dd22d568"></a> `SpTensorOp` 在 `Warp-level Matrix Multiply with Tensor Cores` 的该行给出 `Instruction Shape` `16-by-8-by-32`, `Warp Shapes` `64x64x32, 64x32x32, 32x64x32, 32x32x32`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/functionality.md#L119)

<a id="data-ce0a90314fd5e8"></a> `SpTensorOp` 在 `Warp-level Matrix Multiply with Tensor Cores` 的该行给出 `Instruction Shape` `16-by-8-by-64`, `Warp Shapes` `64x64x64, 64x32x64, 32x64x64, 32x32x64`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/functionality.md#L120)

<a id="data-a2ab1e29fdc6b8"></a> `Sparse Decoding` 在 `Requirements` 的该行给出 `GPU Architecture` `SM90 & SM100`, `KVCache Format` `FP8 [1]`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/README.md#L64)

<a id="data-4c88c10f788fdb"></a> `TensorOp` 在 `Warp-level Matrix Multiply with Tensor Cores` 的该行给出 `Instruction Shape` `16-by-8-by-16`, `Warp Shapes` `32x32x16, 32x64x16, 64x32x16, 64x64x16`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/functionality.md#L111)

<a id="data-5d712ccf13e7a0"></a> `TensorOp` 在 `Warp-level Matrix Multiply with Tensor Cores` 的该行给出 `Instruction Shape` `16-by-8-by-256`, `Warp Shapes` `32x32x256, 32x64x256, 64x32x256, 64x64x256`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/functionality.md#L117)

<a id="data-0d2ce7a2b265b9"></a> `TensorOp` 在 `Warp-level Matrix Multiply with Tensor Cores` 的该行给出 `Instruction Shape` `16-by-8-by-32`, `Warp Shapes` `32x32x32, 32x64x32, 64x32x32, 64x64x32`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/functionality.md#L114)

<a id="data-cf1f86a0d88fb5"></a> `TensorOp` 在 `Warp-level Matrix Multiply with Tensor Cores` 的该行给出 `Instruction Shape` `16-by-8-by-64`, `Warp Shapes` `32x32x64, 32x64x64, 64x32x64, 64x64x64`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/functionality.md#L115)

<a id="data-60d2d28f704435"></a> `TensorOp` 在 `Warp-level Matrix Multiply with Tensor Cores` 的该行给出 `Instruction Shape` `16-by-8-by-8`, `Warp Shapes` `32x32x8, 32x64x8, 64x32x8, 64x64x8`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/functionality.md#L110)

<a id="data-ebe76796a1645e"></a> `TensorOp` 在 `Warp-level Matrix Multiply with Tensor Cores` 的该行给出 `Instruction Shape` `8-by-8-by-128`, `Warp Shapes` `32x32x128, 32x64x128, 64x32x128, 64x64x128`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/functionality.md#L116)

<a id="data-816f6b28f3b32c"></a> `TensorOp` 在 `Warp-level Matrix Multiply with Tensor Cores` 的该行给出 `Instruction Shape` `8-by-8-by-16`, `Warp Shapes` `32x32x16, 32x64x16, 64x32x16, 64x64x16`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/functionality.md#L112)

<a id="data-314ce9a18fa0d5"></a> `TensorOp` 在 `Warp-level Matrix Multiply with Tensor Cores` 的该行给出 `Instruction Shape` `8-by-8-by-32`, `Warp Shapes` `32x32x32, 32x64x32, 64x32x32, 64x64x32`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/functionality.md#L113)

<a id="data-b865943772e798"></a> `TensorOp` 在 `Warp-level Matrix Multiply with Tensor Cores` 的该行给出 `Instruction Shape` `8-by-8-by-4`, `Warp Shapes` `32x32x4, 32x64x4, 64x32x4, 64x64x4`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/functionality.md#L109)

<a id="data-d1cddbb62132a9"></a> `Threads` 在 `GPU Memory Hierarchy` 的该行给出 `Operating Memory` `Registers (1st memory tier)`, `Description` `Each thread can own up to 255 registers.`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/media/2025-07-10-membound-sol.md#L73)

<a id="data-957abe2b2555c4"></a> `Tile Warp (More Values)` 在 `⚡️⚡️FlashAttention-2 MMA: Write FlashAttention using Tensor Cores with pure MMA PTX` 的该行给出 `Loop over Seqlen/HeadDim` `Multi Stages (1/2)`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/README.md#L10)

<a id="data-fd48e739ba6821"></a> `Turing` 在 `GPU Support` 的该行给出 `Compute Capability` `SM 7.5`, `Example GPUs` `T4, RTX 20 series`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/README.md#L67)

<a id="data-265d974c890048"></a> `WMMA(m16n16k16)` 在 `HGEMM/SGEMM Supported Matrix` 的该行给出 `CUDA Cores` `WMMA(m16n16k16)`, `Sliced K(Loop over K)` `MMA(m16n8k16)`, `Tile Block` `Pack LDST(128 bits)`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L8)

<a id="data-54881e64a73f17"></a> `WmmaTensorOp` 在 `Warp-level Matrix Multiply with CUDA WMMA API` 的该行给出 `Instruction Shape` `16-by-16-by-16`, `Warp Shapes` `32x32x16, 32x64x16, 64x32x16`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/functionality.md#L264)

<a id="data-7f17f74811f94b"></a> `WmmaTensorOp` 在 `Warp-level Matrix Multiply with CUDA WMMA API` 的该行给出 `Instruction Shape` `32-by-8-by-16`, `Warp Shapes` `32x32x16, 32x64x16, 64x32x16`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/functionality.md#L266)

<a id="data-129186d64e49cd"></a> `WmmaTensorOp` 在 `Warp-level Matrix Multiply with CUDA WMMA API` 的该行给出 `Instruction Shape` `8-by-32-by-16`, `Warp Shapes` `32x32x16, 32x64x16, 64x32x16`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/functionality.md#L265)

<a id="data-a6498fc36e6eaa"></a> `WmmaTensorOp` 在 `Warp-level Matrix Multiply with CUDA WMMA API` 的该行给出 `Instruction Shape` `8-by-8-by-128`, `Warp Shapes` `32x32x128, 32x64x128, 64x32x128, 64x64x128`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/functionality.md#L268)

<a id="data-59beb3d1570851"></a> `WmmaTensorOp` 在 `Warp-level Matrix Multiply with CUDA WMMA API` 的该行给出 `Instruction Shape` `8-by-8-by-32`, `Warp Shapes` `32x32x32, 32x64x32, 64x32x32, 64x64x32`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/functionality.md#L267)

<a id="data-1c135eb46acefc"></a> `[Warp 0]` 在 `wmma_programming` 的该行给出 `` `[Warp 2]`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/pythonDSL/mma_docs/wmma_programming.rst#L419)

<a id="data-b9fdd95c8a582c"></a> `affine17` 在 `128-thread block-permutation stores` 的该行给出 `permutation` `affine17`, `block sec/line` `64/16`, `warp sec/line` `96/64`, `unit8 sec/line` `128/128`, `time ms` `4.312`, `GB/s` `2054`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/global_memory_coalescing_notes.md#L186)

<a id="data-eb2e378bde3f2a"></a> `bf16 hadamard GB/s` 在 `Achievable bandwidth: torch.clone as the empirical floor` 的该行给出 `` `bf16 hadamard GB/s`, `ept=32 (32 warps, eff S=3)` `2529`, `ept=64 (16 warps, eff S=3)` `2006`, `ept=128 (8 warps, eff S=2)` `2147`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/hadamard_roofline_analysis.md#L350)

<a id="data-d46d9c1a9bcedb"></a> `bf16 hadamard − clone (µs/row/SM)` 在 `Achievable bandwidth: torch.clone as the empirical floor` 的该行给出 `` `bf16 hadamard − clone (µs/row/SM)`, `ept=32 (32 warps, eff S=3)` `+1.07`, `ept=64 (16 warps, eff S=3)` `+2.85`, `ept=128 (8 warps, eff S=2)` `+2.28`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/hadamard_roofline_analysis.md#L351)

<a id="data-66aa8ba415a134"></a> `bf16` 在 `Achievable bandwidth: torch.clone as the empirical floor` 的该行给出 `dtype` `bf16`, `clone GB/s` `3003`, `clone % HBM peak` `89.6%`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/hadamard_roofline_analysis.md#L325)

<a id="data-5d5ca138deb852"></a> `bf16` 在 `Achievable bandwidth: torch.clone as the empirical floor` 的该行给出 `dtype` `bf16`, `hadamard GB/s` `2530`, `hadamard / clone` `84.2%`, `hadamard − clone (per row per SM)` `+1.08 µs`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/hadamard_roofline_analysis.md#L337)

<a id="data-913bca0f44114c"></a> `bit_reverse` 在 `128-thread block-permutation stores` 的该行给出 `block sec/line` `64/16`, `warp sec/line` `128/64`, `unit8 sec/line` `128/128`, `time ms` `4.854`, `GB/s` `1825`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/global_memory_coalescing_notes.md#L187)

<a id="data-de8f7c9b891bb3"></a> `block_reverse` 在 `128-thread block-permutation stores` 的该行给出 `block sec/line` `64/16`, `warp sec/line` `64/16`, `unit8 sec/line` `64/16`, `time ms` `2.833`, `GB/s` `3127`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/global_memory_coalescing_notes.md#L182)

<a id="data-31ab8fb1568daa"></a> `dense_gemm.py` 在 `Benchmark Results (8192x8192x4096)` 的该行给出 `TFLOPS` `~1730`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/PLAN.md#L20)

<a id="data-cf75fbfe7aac00"></a> `dense_gemm_1.py` 在 `Benchmark Results (8192x8192x4096)` 的该行给出 `Kernel` `dense_gemm_1.py`, `TFLOPS` `~340`, `Expected` `~340`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/PLAN.md#L24)

<a id="data-2a33c8bd8a1fef"></a> `dense_gemm_1.py` 在 `Working Versions` 的该行给出 `File` `dense_gemm_1.py`, `TFLOPS` `~340`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/PLAN.md#L86)

<a id="data-edd99221bacb9e"></a> `dense_gemm_2.py` 在 `Benchmark Results (8192x8192x4096)` 的该行给出 `Kernel` `dense_gemm_2.py`, `TFLOPS` `~620`, `Expected` `~620`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/PLAN.md#L23)

<a id="data-6767c2e7dfb750"></a> `dense_gemm_2.py` 在 `Working Versions` 的该行给出 `File` `dense_gemm_2.py`, `TFLOPS` `~620`, `Notes` `4-stage pipeline`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/PLAN.md#L85)

<a id="data-73ab27240c7123"></a> `dense_gemm_3.py` 在 `Benchmark Results (8192x8192x4096)` 的该行给出 `Kernel` `dense_gemm_3.py`, `TFLOPS` `~620`, `Expected` `~750`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/PLAN.md#L22)

<a id="data-b9031eda6c0d73"></a> `dense_gemm_3.py` 在 `Working Versions` 的该行给出 `File` `dense_gemm_3.py`, `TFLOPS` `~620`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/PLAN.md#L84)

<a id="data-2d1f0e04892d43"></a> `dense_gemm_4.py` 在 `Benchmark Results (8192x8192x4096)` 的该行给出 `Kernel` `dense_gemm_4.py`, `TFLOPS` `634.07`, `Expected` `~1100`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/PLAN.md#L21)

<a id="data-3093945f4048ce"></a> `dense_gemm_4.py` 在 `Working Versions` 的该行给出 `File` `dense_gemm_4.py`, `TFLOPS` `634`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/PLAN.md#L83)

<a id="data-97fd5d67846304"></a> `fp32 hadamard GB/s` 在 `Achievable bandwidth: torch.clone as the empirical floor` 的该行给出 `` `fp32 hadamard GB/s`, `ept=32 (32 warps, eff S=3)` `3005`, `ept=64 (16 warps, eff S=3)` `2998`, `ept=128 (8 warps, eff S=2)` `2982`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/hadamard_roofline_analysis.md#L352)

<a id="data-366667ebface2d"></a> `fp32 hadamard − clone (µs/row/SM)` 在 `Achievable bandwidth: torch.clone as the empirical floor` 的该行给出 `` `fp32 hadamard − clone (µs/row/SM)`, `ept=32 (32 warps, eff S=3)` `+0.08`, `ept=64 (16 warps, eff S=3)` `+0.11`, `ept=128 (8 warps, eff S=2)` `+0.17`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/hadamard_roofline_analysis.md#L353)

<a id="data-191cbeb695633e"></a> `fp32` 在 `Achievable bandwidth: torch.clone as the empirical floor` 的该行给出 `dtype` `fp32`, `clone GB/s` `3029`, `clone % HBM peak` `90.4%`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/hadamard_roofline_analysis.md#L326)

<a id="data-a32874585aab8d"></a> `fp32` 在 `Achievable bandwidth: torch.clone as the empirical floor` 的该行给出 `dtype` `fp32`, `hadamard GB/s` `3005`, `hadamard / clone` `99.2%`, `hadamard − clone (per row per SM)` `+0.09 µs`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/hadamard_roofline_analysis.md#L338)

<a id="data-58cfe382a5e7e2"></a> `identity` 在 `128-thread block-permutation stores` 的该行给出 `block sec/line` `64/16`, `warp sec/line` `64/16`, `unit8 sec/line` `64/16`, `time ms` `2.839`, `GB/s` `3120`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/global_memory_coalescing_notes.md#L179)

<a id="data-2d6b6b7598ebf3"></a> `ladder set B` 在 `Lessons: mining GPU-kernel knowledge out of agent session transcripts` 的该行给出 `what it is` `a second Claude Code project directory, 126 transcripts, ladder reaches v98`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/skills/session-trace-mining/references/lessons.md#L12)

<a id="data-ad2bf12d2d4c82"></a> `lane_reverse` 在 `128-thread block-permutation stores` 的该行给出 `block sec/line` `64/16`, `warp sec/line` `64/16`, `unit8 sec/line` `64/16`, `time ms` `2.842`, `GB/s` `3117`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/global_memory_coalescing_notes.md#L181)

<a id="data-0237772e07f288"></a> `racecheck_repro_1d_bulk.py` 在 `AI/ (preferred, cleaner)` 的该行给出 `File` `racecheck_repro_1d_bulk.py`, `Result` `1 error`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/AI/RACECHECK_TMA_HAZARD.md#L73)

<a id="data-b43d9abda58fa5"></a> `racecheck_repro_1d_tensor.py` 在 `AI/ (preferred, cleaner)` 的该行给出 `File` `racecheck_repro_1d_tensor.py`, `Copy instruction` `cp.async.bulk.tensor.1d (TMA descriptor)`, `Result` `0 hazards`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/AI/RACECHECK_TMA_HAZARD.md#L74)

<a id="data-13ccb75a6b475e"></a> `sector_striped / pair_contiguous` 在 `128-thread block-permutation stores` 的该行给出 `block sec/line` `64/16`, `warp sec/line` `64/64`, `unit8 sec/line` `64/64`, `time ms` `3.057`, `GB/s` `2898`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/global_memory_coalescing_notes.md#L185)

<a id="data-cdb2889fca37fc"></a> `split_halves` 在 `128-thread block-permutation stores` 的该行给出 `block sec/line` `64/16`, `warp sec/line` `64/32`, `unit8 sec/line` `64/32`, `time ms` `2.839`, `GB/s` `3120`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/global_memory_coalescing_notes.md#L183)

<a id="data-3f8a8cdc76c0a1"></a> `torch.matmul (cuBLAS)` 在 `Benchmark Results (8192x8192x4096)` 的该行给出 `TFLOPS` `~1700`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/PLAN.md#L19)

<a id="data-d24f6ccba92bf3"></a> `two_line_striped` 在 `128-thread block-permutation stores` 的该行给出 `block sec/line` `64/16`, `warp sec/line` `64/32`, `unit8 sec/line` `64/32`, `time ms` `2.931`, `GB/s` `3022`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/global_memory_coalescing_notes.md#L184)

<a id="data-315aed2fa9a10b"></a> `unit8_interleave` 在 `128-thread block-permutation stores` 的该行给出 `permutation` `unit8_interleave`, `block sec/line` `64/16`, `warp sec/line` `64/16`, `unit8 sec/line` `64/16`, `time ms` `2.941`, `GB/s` `3012`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/global_memory_coalescing_notes.md#L180)

<a id="data-1c9fd0238f01d4"></a> `unit_test_5090` 在 `NVIDIA Internal CI (GitLab)` 的该行给出 `Test` `unit_test_5090`, `GPU` `RTX 5090`, `CUDA` `cu129, cu130`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/CONTRIBUTING.md#L84)

<a id="data-835de4051266dd"></a> `unit_test_rtx_pro_6000` 在 `NVIDIA Internal CI (GitLab)` 的该行给出 `Test` `unit_test_rtx_pro_6000`, `GPU` `RTX PRO 6000 Blackwell`, `CUDA` `cu129, cu130`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/CONTRIBUTING.md#L85)

<a id="data-5dabac47fe1441"></a> `warp_interleave` 在 `128-thread block-permutation stores` 的该行给出 `block sec/line` `64/16`, `warp sec/line` `128/64`, `unit8 sec/line` `128/64`, `time ms` `6.025`, `GB/s` `1470`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/global_memory_coalescing_notes.md#L188)

<a id="data-fe959b8524681a"></a> `✔️ hgemm_t_8/16x8...k16/32...async` 在 `📚 Hard ⭐⭐⭐️ (©️back👆🏻)` 的该行给出 `📖 CUDA Kernel` `✔️ hgemm_t_8/16x8...k16/32...async`, `📖 Elem DType` `f16`, `📖 Acc DType` `f16`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/README.md#L413)

<a id="data-b3942ad1d11fef"></a> `✔️ hgemm_t_8/16x8...k16/32...dbuf` 在 `📚 Hard ⭐⭐⭐️ (©️back👆🏻)` 的该行给出 `📖 CUDA Kernel` `✔️ hgemm_t_8/16x8...k16/32...dbuf`, `📖 Elem DType` `f16`, `📖 Acc DType` `f16`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/README.md#L412)

<a id="data-866768665bd678"></a> `✔️ sigmoid_f16` 在 `📚 Easy ⭐️ & Medium ⭐️⭐️  (©️back👆🏻)` 的该行给出 `📖 CUDA Kernel` `✔️ sigmoid_f16`, `📖 Elem DType` `16`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/README.md#L270)

<a id="data-78c13a8a540e80"></a> `✔️Copy Async` 在 `⚡️⚡️Toy-HGEMM: Achieve the 98%~100% TFLOPS of cuBLAS 🎉🎉` 的该行给出 `📚Feature` `✔️Multi Stages(2~4)`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/README.md#L23)

[返回固定文档中的配置与量纲（3）专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)
