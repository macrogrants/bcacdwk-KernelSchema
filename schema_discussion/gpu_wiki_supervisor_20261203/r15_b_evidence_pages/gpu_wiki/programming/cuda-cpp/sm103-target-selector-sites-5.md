# 架构 sm103 · 编译与分发条件（5）

对照同一修订的条件宏、实例或构建项判断候选能否进入编译，这些证据不替代独立目标卡运行。

<a id="target-1ff899c35be2c"></a> 此库把目标名 `sm_103a` 与本地架构枚举/数值 `sm_103a` 关联。该映射只用于代码选择。 [具体源行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_traits.c2h.cu#L71)

<a id="target-a6a0afbb5db21"></a> 此处分支对 `sm_103` 使用 `assert(!cuda::__is_specific_arch(cuda::arch_id::sm_103));` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/is_specific_arch.pass.cpp#L36)

<a id="target-de8f3f8bfe755"></a> 此处分支对 `sm_103a` 使用 `assert(cuda::__is_specific_arch(cuda::arch_id::sm_103a));` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/is_specific_arch.pass.cpp#L42)

<a id="target-0a571b41f71d8"></a> 构建把 `-gencode`, `compute_103a`, `sm_103a` 纳入 `compute_103a,sm_103a` 的候选。只有完成这一版编译/链接才取得可检验的模块。 [具体源行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/gpu_pipe_microbench.cu#L42)

<a id="target-8f3cf187cb8fb"></a> 构建把 `-gencode`, `compute_103a`, `sm_103a` 纳入 `compute_103a,sm_103a` 的候选。只有完成这一版编译/链接才取得可检验的模块。 [具体源行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/gpu_pipe_microbench.cu#L580)

<a id="target-7fe04b6c58ccc"></a> 构建把 `-gencode`, `compute_103a`, `sm_103a` 纳入 `compute_103a,sm_103a` 的候选。只有完成这一版编译/链接才取得可检验的模块。 [具体源行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/gpu_pipe_microbench.cu#L591)

<a id="target-a8b6950e7c5af"></a> 构建把 `-gencode`, `compute_103a`, `sm_103a` 纳入 `compute_103a,sm_103a` 的候选。只有完成这一版编译/链接才取得可检验的模块。 [具体源行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/gpu_pipe_microbench.cu#L602)

<a id="target-09355b987db0c"></a> 构建把 `-gencode`, `compute_103a`, `sm_103a` 纳入 `compute_103a,sm_103a` 的候选。只有完成这一版编译/链接才取得可检验的模块。 [具体源行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/gpu_pipe_microbench.cu#L613)

<a id="target-cb2c0a553b44b"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelScheduleType`, `MxNvf4UltraTmaWarpSpecialized1SmVs16Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/gemm_operation.py#L999)

<a id="target-d9744c21166a7"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelScheduleType`, `MxNvf4UltraTmaWarpSpecialized1SmVs32Sm103DisablePrefetch`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/gemm_operation.py#L1000)

<a id="target-3ecc865780970"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelScheduleType`, `MxNvf4UltraTmaWarpSpecialized1SmVs16Sm103DisablePrefetch`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/gemm_operation.py#L1001)

<a id="target-bbef78d836b97"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelScheduleType`, `MxNvf4UltraTmaWarpSpecialized1SmVs32Sm103TmaPrefetch`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/gemm_operation.py#L1002)

<a id="target-5945d351eac74"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelScheduleType`, `MxNvf4UltraTmaWarpSpecialized1SmVs16Sm103TmaPrefetch`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/gemm_operation.py#L1003)

<a id="target-cdbd44fa659dd"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelScheduleType`, `MxNvf4UltraTmaWarpSpecialized2SmVs16Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/gemm_operation.py#L1006)

<a id="target-9b2c9dc0dc400"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelScheduleType`, `MxNvf4UltraTmaWarpSpecialized2SmVs32Sm103DisablePrefetch`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/gemm_operation.py#L1007)

<a id="target-c2e583ace64a9"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelScheduleType`, `MxNvf4UltraTmaWarpSpecialized2SmVs16Sm103DisablePrefetch`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/gemm_operation.py#L1008)

<a id="target-d765cbe9b79ad"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelScheduleType`, `MxNvf4UltraTmaWarpSpecialized2SmVs32Sm103TmaPrefetch`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/gemm_operation.py#L1009)

<a id="target-6703f5a53b5f8"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelScheduleType`, `MxNvf4UltraTmaWarpSpecialized2SmVs16Sm103TmaPrefetch`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/gemm_operation.py#L1010)

<a id="target-9ad4790fd06ed"></a> 此处分支对 `sm103` 使用 `if cta_n == 256 and is_sm103_fp4_ultra_1sm_kernel_schedule` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/gemm_operation.py#L1012)

<a id="target-f3490236ba467"></a> 此处分支对 `sm103` 使用 `if cta_n == 256 and is_sm103_fp4_ultra_2sm_kernel_schedule` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/gemm_operation.py#L1016)

<a id="target-856a0d5c4afa8"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelScheduleType`, `MxNvf4UltraTmaWarpSpecialized1SmVs16Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/gemm_operation.py#L1010)

<a id="target-3f9610325ae84"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelScheduleType`, `MxNvf4UltraTmaWarpSpecialized1SmVs32Sm103DisablePrefetch`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/gemm_operation.py#L1011)

<a id="target-f7906770f1c2c"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelScheduleType`, `MxNvf4UltraTmaWarpSpecialized1SmVs16Sm103DisablePrefetch`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/gemm_operation.py#L1012)

<a id="target-cf7263dd84feb"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelScheduleType`, `MxNvf4UltraTmaWarpSpecialized1SmVs32Sm103TmaPrefetch`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/gemm_operation.py#L1013)

<a id="target-2f9764e81b70d"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelScheduleType`, `MxNvf4UltraTmaWarpSpecialized1SmVs16Sm103TmaPrefetch`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/gemm_operation.py#L1014)

<a id="target-810c4966f39e6"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelScheduleType`, `MxNvf4UltraTmaWarpSpecialized2SmVs16Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/gemm_operation.py#L1017)

<a id="target-302d7d26c0c35"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelScheduleType`, `MxNvf4UltraTmaWarpSpecialized2SmVs32Sm103DisablePrefetch`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/gemm_operation.py#L1018)

<a id="target-de0db5f801162"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelScheduleType`, `MxNvf4UltraTmaWarpSpecialized2SmVs16Sm103DisablePrefetch`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/gemm_operation.py#L1019)

<a id="target-b487d0f4ab6ba"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelScheduleType`, `MxNvf4UltraTmaWarpSpecialized2SmVs32Sm103TmaPrefetch`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/gemm_operation.py#L1020)

<a id="target-e8eada934da4b"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelScheduleType`, `MxNvf4UltraTmaWarpSpecialized2SmVs16Sm103TmaPrefetch`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/gemm_operation.py#L1021)

<a id="target-d1371eba461e0"></a> 此处分支对 `sm103` 使用 `if cta_n == 256 and is_sm103_fp4_ultra_1sm_kernel_schedule` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/gemm_operation.py#L1023)

<a id="target-de203552dd1bc"></a> 此处分支对 `sm103` 使用 `if cta_n == 256 and is_sm103_fp4_ultra_2sm_kernel_schedule` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/gemm_operation.py#L1027)

<a id="target-272569ae77229"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelScheduleType`, `MxNvf4UltraTmaWarpSpecialized1SmVs16Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/gemm_operation.py#L1010)

<a id="target-a10275c09381f"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelScheduleType`, `MxNvf4UltraTmaWarpSpecialized1SmVs32Sm103DisablePrefetch`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/gemm_operation.py#L1011)

<a id="target-3ab2c033bd549"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelScheduleType`, `MxNvf4UltraTmaWarpSpecialized1SmVs16Sm103DisablePrefetch`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/gemm_operation.py#L1012)

<a id="target-4d6c269116e62"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelScheduleType`, `MxNvf4UltraTmaWarpSpecialized1SmVs32Sm103TmaPrefetch`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/gemm_operation.py#L1013)

<a id="target-937778fdea86e"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelScheduleType`, `MxNvf4UltraTmaWarpSpecialized1SmVs16Sm103TmaPrefetch`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/gemm_operation.py#L1014)

<a id="target-2eb588d99f6a5"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelScheduleType`, `MxNvf4UltraTmaWarpSpecialized2SmVs16Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/gemm_operation.py#L1017)

<a id="target-6be5de89f0a6f"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelScheduleType`, `MxNvf4UltraTmaWarpSpecialized2SmVs32Sm103DisablePrefetch`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/gemm_operation.py#L1018)

<a id="target-c1d5e17ccd7ec"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelScheduleType`, `MxNvf4UltraTmaWarpSpecialized2SmVs16Sm103DisablePrefetch`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/gemm_operation.py#L1019)

<a id="target-efa536127b15e"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelScheduleType`, `MxNvf4UltraTmaWarpSpecialized2SmVs32Sm103TmaPrefetch`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/gemm_operation.py#L1020)

<a id="target-d54a523063656"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelScheduleType`, `MxNvf4UltraTmaWarpSpecialized2SmVs16Sm103TmaPrefetch`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/gemm_operation.py#L1021)

<a id="target-b98bff08c57c6"></a> 此处分支对 `sm103` 使用 `if cta_n == 256 and is_sm103_fp4_ultra_1sm_kernel_schedule` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/gemm_operation.py#L1023)

<a id="target-c8d842a25449b"></a> 此处分支对 `sm103` 使用 `if cta_n == 256 and is_sm103_fp4_ultra_2sm_kernel_schedule` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/gemm_operation.py#L1027)

<a id="target-2e0ac876cf3ee"></a> 该版在 `Sm103` 的选择器/实例表中出现 `MxNvf4UltraTmaWarpSpecialized1SmVs16Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/library.py#L552)

<a id="target-df1dccf80595b"></a> 该版在 `Sm103` 的选择器/实例表中出现 `MxNvf4UltraTmaWarpSpecialized2SmVs16Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/library.py#L553)

<a id="target-ba5819f989237"></a> 该版在 `Sm103` 的选择器/实例表中出现 `MxNvf4UltraTmaWarpSpecialized1SmVs32Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/library.py#L554)

<a id="target-bc283634c9c0b"></a> 该版在 `Sm103` 的选择器/实例表中出现 `MxNvf4UltraTmaWarpSpecialized2SmVs32Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/library.py#L555)

<a id="target-9572f5fe061c4"></a> 该版在 `Sm103` 的选择器/实例表中出现 `MxNvf4UltraTmaWarpSpecialized1SmVs16Sm103DisablePrefetch`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/library.py#L557)

<a id="target-43f7a33ba043a"></a> 该版在 `Sm103` 的选择器/实例表中出现 `MxNvf4UltraTmaWarpSpecialized2SmVs16Sm103DisablePrefetch`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/library.py#L558)

<a id="target-819b57c22563c"></a> 该版在 `Sm103` 的选择器/实例表中出现 `MxNvf4UltraTmaWarpSpecialized1SmVs32Sm103DisablePrefetch`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/library.py#L559)

<a id="target-a5aef8018bffb"></a> 该版在 `Sm103` 的选择器/实例表中出现 `MxNvf4UltraTmaWarpSpecialized2SmVs32Sm103DisablePrefetch`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/library.py#L560)

<a id="target-b08d7ffa4cd9a"></a> 该版在 `Sm103` 的选择器/实例表中出现 `MxNvf4UltraTmaWarpSpecialized1SmVs16Sm103TmaPrefetch`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/library.py#L562)

<a id="target-8aa6e396627b3"></a> 该版在 `Sm103` 的选择器/实例表中出现 `MxNvf4UltraTmaWarpSpecialized2SmVs16Sm103TmaPrefetch`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/library.py#L563)

<a id="target-97b2fb3b5371b"></a> 该版在 `Sm103` 的选择器/实例表中出现 `MxNvf4UltraTmaWarpSpecialized1SmVs32Sm103TmaPrefetch`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/library.py#L564)

<a id="target-c2716311a8d07"></a> 该版在 `Sm103` 的选择器/实例表中出现 `MxNvf4UltraTmaWarpSpecialized2SmVs32Sm103TmaPrefetch`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/library.py#L565)

<a id="target-352cc6f54baca"></a> 该版在 `Sm103` 的选择器/实例表中出现 `PtrArrayMxNvf4UltraTmaWarpSpecialized1SmVs16Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/library.py#L567)

<a id="target-911b618718e88"></a> 该版在 `Sm103` 的选择器/实例表中出现 `PtrArrayMxNvf4UltraTmaWarpSpecialized2SmVs16Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/library.py#L568)

<a id="target-dacb204f65dce"></a> 该版在 `Sm103` 的选择器/实例表中出现 `PtrArrayMxNvf4UltraTmaWarpSpecialized1SmVs32Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/library.py#L569)

<a id="target-73e904abdda09"></a> 该版在 `Sm103` 的选择器/实例表中出现 `PtrArrayMxNvf4UltraTmaWarpSpecialized2SmVs32Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/library.py#L570)

<a id="target-b6e4aeda79b33"></a> 该版在 `Sm103` 的选择器/实例表中出现 `PtrArrayMxNvf4UltraTmaWarpSpecialized1SmVs16Sm103DisablePrefetch`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/library.py#L572)

<a id="target-47c6a50ff926c"></a> 该版在 `Sm103` 的选择器/实例表中出现 `PtrArrayMxNvf4UltraTmaWarpSpecialized2SmVs16Sm103DisablePrefetch`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/library.py#L573)

<a id="target-81f78667894bd"></a> 该版在 `Sm103` 的选择器/实例表中出现 `PtrArrayMxNvf4UltraTmaWarpSpecialized1SmVs32Sm103DisablePrefetch`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/library.py#L574)

<a id="target-7ebcd61f70714"></a> 该版在 `Sm103` 的选择器/实例表中出现 `PtrArrayMxNvf4UltraTmaWarpSpecialized2SmVs32Sm103DisablePrefetch`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/library.py#L575)

<a id="target-85c4490b19eb9"></a> 该版在 `Sm103` 的选择器/实例表中出现 `PtrArrayMxNvf4UltraTmaWarpSpecialized1SmVs16Sm103TmaPrefetch`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/library.py#L577)

<a id="target-1d7512dff800f"></a> 该版在 `Sm103` 的选择器/实例表中出现 `PtrArrayMxNvf4UltraTmaWarpSpecialized2SmVs16Sm103TmaPrefetch`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/library.py#L578)

<a id="target-544893fbf1c31"></a> 该版在 `Sm103` 的选择器/实例表中出现 `PtrArrayMxNvf4UltraTmaWarpSpecialized1SmVs32Sm103TmaPrefetch`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/library.py#L579)

<a id="target-d955222b0173a"></a> 该版在 `Sm103` 的选择器/实例表中出现 `PtrArrayMxNvf4UltraTmaWarpSpecialized2SmVs32Sm103TmaPrefetch`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/library.py#L580)

<a id="target-edfcf01b34775"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelScheduleType`, `MxNvf4UltraTmaWarpSpecialized1SmVs16Sm103`, `KernelTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs16Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/library.py#L641)

<a id="target-42d427269e722"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelScheduleType`, `MxNvf4UltraTmaWarpSpecialized2SmVs16Sm103`, `KernelTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs16Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/library.py#L642)

<a id="target-a0eff43a1311a"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelScheduleType`, `MxNvf4UltraTmaWarpSpecialized1SmVs32Sm103`, `KernelTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs32Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/library.py#L643)

<a id="target-148e9631d5557"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelScheduleType`, `MxNvf4UltraTmaWarpSpecialized2SmVs32Sm103`, `KernelTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs32Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/library.py#L644)

<a id="target-f43faae3bdc60"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelScheduleType`, `MxNvf4UltraTmaWarpSpecialized1SmVs16Sm103TmaPrefetch`, `KernelTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs16Sm103TmaPrefetch`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/library.py#L646)

<a id="target-a5dbbd76846de"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelScheduleType`, `MxNvf4UltraTmaWarpSpecialized2SmVs16Sm103TmaPrefetch`, `KernelTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs16Sm103TmaPrefetch`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/library.py#L647)

<a id="target-b3ec551db4a19"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelScheduleType`, `MxNvf4UltraTmaWarpSpecialized1SmVs32Sm103TmaPrefetch`, `KernelTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs32Sm103TmaPrefetch`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/library.py#L648)

<a id="target-d7cf9c544be84"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelScheduleType`, `MxNvf4UltraTmaWarpSpecialized2SmVs32Sm103TmaPrefetch`, `KernelTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs32Sm103TmaPrefetch`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/library.py#L649)

<a id="target-da4bfcd004827"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelScheduleType`, `MxNvf4UltraTmaWarpSpecialized1SmVs16Sm103DisablePrefetch`, `KernelTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs16Sm103DisablePrefetch`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/library.py#L651)

<a id="target-d7ebe04515213"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelScheduleType`, `MxNvf4UltraTmaWarpSpecialized2SmVs16Sm103DisablePrefetch`, `KernelTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs16Sm103DisablePrefetch`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/library.py#L652)

<a id="target-24a61b74c6e50"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelScheduleType`, `MxNvf4UltraTmaWarpSpecialized1SmVs32Sm103DisablePrefetch`, `KernelTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs32Sm103DisablePrefetch`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/library.py#L653)

<a id="target-39e2cf8a7c06c"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelScheduleType`, `MxNvf4UltraTmaWarpSpecialized2SmVs32Sm103DisablePrefetch`, `KernelTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs32Sm103DisablePrefetch`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/library.py#L654)

<a id="target-78654a8b624b2"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelScheduleType`, `PtrArrayMxNvf4UltraTmaWarpSpecialized1SmVs16Sm103`, `KernelPtrArrayTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs16Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/library.py#L673)

<a id="target-8b0b9b5371941"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelScheduleType`, `PtrArrayMxNvf4UltraTmaWarpSpecialized2SmVs16Sm103`, `KernelPtrArrayTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs16Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/library.py#L674)

<a id="target-83fdba7ea08f4"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelScheduleType`, `PtrArrayMxNvf4UltraTmaWarpSpecialized1SmVs32Sm103`, `KernelPtrArrayTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs32Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/library.py#L675)

<a id="target-55b7d128ff406"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelScheduleType`, `PtrArrayMxNvf4UltraTmaWarpSpecialized2SmVs32Sm103`, `KernelPtrArrayTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs32Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/library.py#L676)

<a id="target-0ba8f6819794b"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelScheduleType`, `PtrArrayMxNvf4UltraTmaWarpSpecialized1SmVs16Sm103TmaPrefetch`, `KernelPtrArrayTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs16Sm103TmaPrefetch`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/library.py#L677)

<a id="target-2f463b28613ec"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelScheduleType`, `PtrArrayMxNvf4UltraTmaWarpSpecialized2SmVs16Sm103TmaPrefetch`, `KernelPtrArrayTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs16Sm103TmaPrefetch`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/library.py#L678)

<a id="target-9224eb8b54abd"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelScheduleType`, `PtrArrayMxNvf4UltraTmaWarpSpecialized1SmVs32Sm103TmaPrefetch`, `KernelPtrArrayTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs32Sm103TmaPrefetch`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/library.py#L679)

<a id="target-609354751d8c3"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelScheduleType`, `PtrArrayMxNvf4UltraTmaWarpSpecialized2SmVs32Sm103TmaPrefetch`, `KernelPtrArrayTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs32Sm103TmaPrefetch`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/library.py#L680)

<a id="target-144e23b328673"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelScheduleType`, `PtrArrayMxNvf4UltraTmaWarpSpecialized1SmVs16Sm103DisablePrefetch`, `KernelPtrArrayTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs16Sm103DisablePrefetch`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/library.py#L681)

<a id="target-e8c847ce6372b"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelScheduleType`, `PtrArrayMxNvf4UltraTmaWarpSpecialized2SmVs16Sm103DisablePrefetch`, `KernelPtrArrayTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs16Sm103DisablePrefetch`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/library.py#L682)

[返回架构 sm103 专题](target-selection.md#target-evidence) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-target-evidence-guide.md#category-ea65f3a73)
