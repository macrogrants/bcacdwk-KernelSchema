# SM90 · 内核配置如何取值（17）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-b87e0a68d3c5b"></a> `GemmUniversal`。线程数 `NumEpilogueLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L118)

<a id="rule-17f565b26ad57"></a> `GemmUniversal`。线程数 `NumEpilogueLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L118)

<a id="rule-02bd1a72814ab"></a> `GemmUniversal`。线程数 `NumEpilogueLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L114)

<a id="rule-999af3ee4da2a"></a> `GemmUniversal`。线程数 `NumEpilogueLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L118)

<a id="rule-c633a2dcbce12"></a> `GemmUniversal`。线程数 `NumEpilogueLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L130)

<a id="rule-ccbd65efee7aa"></a> `GemmUniversal`。线程数 `NumEpilogueLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L130)

<a id="rule-d14c7ec2d9821"></a> `GemmUniversal`。线程数 `NumEpilogueLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L130)

<a id="rule-ef48d1b591678"></a> `GemmUniversal`。线程数 `NumEpilogueLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L117)

<a id="rule-c3e5ba5331068"></a> `GemmUniversal`。线程数 `NumEpilogueLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L130)

<a id="rule-d876cb71d304a"></a> `GemmUniversal`。线程数 `NumMMAThreads` 取 `size(TiledMma{})`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L116)

<a id="rule-a6abe1b19dc7f"></a> `GemmUniversal`。线程数 `NumMMAThreads` 取 `size(TiledMma{})`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L134)

<a id="rule-631d3c62d9950"></a> `GemmUniversal`。线程数 `NumMMAThreads` 取 `size(TiledMma{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L116)

<a id="rule-de728a72523c8"></a> `GemmUniversal`。线程数 `NumMMAThreads` 取 `size(TiledMma{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L116)

<a id="rule-87d72971645da"></a> `GemmUniversal`。线程数 `NumMMAThreads` 取 `size(TiledMma{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L116)

<a id="rule-d03d24f960680"></a> `GemmUniversal`。线程数 `NumMMAThreads` 取 `size(TiledMma{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L112)

<a id="rule-72a71f358a242"></a> `GemmUniversal`。线程数 `NumMMAThreads` 取 `size(TiledMma{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L116)

<a id="rule-ffb01673bbbf3"></a> `GemmUniversal`。线程数 `NumMMAThreads` 取 `size(TiledMma{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L134)

<a id="rule-286f55423069f"></a> `GemmUniversal`。线程数 `NumMMAThreads` 取 `size(TiledMma{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L134)

<a id="rule-6474de71ded8e"></a> `GemmUniversal`。线程数 `NumMMAThreads` 取 `size(TiledMma{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L134)

<a id="rule-6d4846b0d49bb"></a> `GemmUniversal`。线程数 `NumMMAThreads` 取 `size(TiledMma{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L120)

<a id="rule-af761fcaefe05"></a> `GemmUniversal`。线程数 `NumMMAThreads` 取 `size(TiledMma{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L134)

<a id="rule-8c3443fe93799"></a> `GemmUniversal`。线程数 `NumMainloopLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L117)

<a id="rule-6b6f128af711e"></a> `GemmUniversal`。线程数 `NumMainloopLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L129)

<a id="rule-30fd15e55e8dd"></a> `GemmUniversal`。线程数 `NumMainloopLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L117)

<a id="rule-084921ba10ce1"></a> `GemmUniversal`。线程数 `NumMainloopLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L117)

<a id="rule-c4f840853b3ac"></a> `GemmUniversal`。线程数 `NumMainloopLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L117)

<a id="rule-c205ec29c6996"></a> `GemmUniversal`。线程数 `NumMainloopLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L113)

<a id="rule-82fc084c56ced"></a> `GemmUniversal`。线程数 `NumMainloopLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L117)

<a id="rule-8c8df46807a85"></a> `GemmUniversal`。线程数 `NumMainloopLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L129)

<a id="rule-f4e5b063019a7"></a> `GemmUniversal`。线程数 `NumMainloopLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L129)

<a id="rule-2dfdb21b06802"></a> `GemmUniversal`。线程数 `NumMainloopLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L129)

<a id="rule-f386dce6923bc"></a> `GemmUniversal`。线程数 `NumMainloopLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L116)

<a id="rule-1344e94c5b804"></a> `GemmUniversal`。线程数 `NumMainloopLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L129)

<a id="rule-6966e5a586e7a"></a> `GemmUniversal`。线程数 `NumProducerThreads` 取 `CollectiveMainloop::NumProducerThreadEvents`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L128)

<a id="rule-228f288163eca"></a> `GemmUniversal`。线程数 `NumProducerThreads` 取 `CollectiveMainloop::NumProducerThreadEvents`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L133)

<a id="rule-a3acdb44710fc"></a> `GemmUniversal`。线程数 `NumProducerThreads` 取 `CollectiveMainloop::NumProducerThreadEvents`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L128)

<a id="rule-a038c899b3aa1"></a> `GemmUniversal`。线程数 `NumProducerThreads` 取 `CollectiveMainloop::NumProducerThreadEvents`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L128)

<a id="rule-9036de86a701c"></a> `GemmUniversal`。线程数 `NumProducerThreads` 取 `CollectiveMainloop::NumProducerThreadEvents`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L128)

<a id="rule-fe8ac160394ed"></a> `GemmUniversal`。线程数 `NumProducerThreads` 取 `CollectiveMainloop::NumProducerThreadEvents`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L123)

<a id="rule-9c0a6e8136099"></a> `GemmUniversal`。线程数 `NumProducerThreads` 取 `CollectiveMainloop::NumProducerThreadEvents`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L128)

<a id="rule-a0dd0bb46f43b"></a> `GemmUniversal`。线程数 `NumProducerThreads` 取 `CollectiveMainloop::NumProducerThreadEvents`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L133)

<a id="rule-9f69eb738ba69"></a> `GemmUniversal`。线程数 `NumProducerThreads` 取 `CollectiveMainloop::NumProducerThreadEvents`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L133)

<a id="rule-e3b6907a6e5a2"></a> `GemmUniversal`。线程数 `NumProducerThreads` 取 `CollectiveMainloop::NumProducerThreadEvents`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L133)

<a id="rule-b91ff74488065"></a> `GemmUniversal`。线程数 `NumProducerThreads` 取 `CollectiveMainloop::NumProducerThreadEvents`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L133)

<a id="rule-f9ae5fb918c02"></a> `GemmUniversal`。线程数 `NumSchedThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L115)

<a id="rule-eb0e541b45725"></a> `GemmUniversal`。线程数 `NumSchedThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L128)

<a id="rule-f1b786c974da2"></a> `GemmUniversal`。线程数 `NumSchedThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L115)

<a id="rule-75d64ce7ea04d"></a> `GemmUniversal`。线程数 `NumSchedThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L115)

<a id="rule-8c4ddbb4abfb4"></a> `GemmUniversal`。线程数 `NumSchedThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L115)

<a id="rule-f4ed60314175d"></a> `GemmUniversal`。线程数 `NumSchedThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L115)

<a id="rule-a44e492280f8e"></a> `GemmUniversal`。线程数 `NumSchedThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L128)

<a id="rule-8994f1345badc"></a> `GemmUniversal`。线程数 `NumSchedThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L128)

<a id="rule-36531b0c1c1b5"></a> `GemmUniversal`。线程数 `NumSchedThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L128)

<a id="rule-cdff35f9d0a92"></a> `GemmUniversal`。线程数 `NumSchedThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L128)

<a id="rule-05e8bc1db7f4a"></a> `IsSm120BlockScaled`。寄存器项 `IsLowRegisterPressure` 取 `IsSm120BlockScaled<DispatchPolicy>::value && (RegsPerThread <= 64)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L185)

<a id="rule-d761989131724"></a> `IsSm120BlockScaled`。寄存器项 `IsLowRegisterPressure` 取 `IsSm120BlockScaled<DispatchPolicy>::value && (RegsPerThread <= 64)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L185)

<a id="rule-a001780c5f43c"></a> `IsSm120BlockScaled`。寄存器项 `IsLowRegisterPressure` 取 `IsSm120BlockScaled<DispatchPolicy>::value && (RegsPerThread <= 64)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L184)

<a id="rule-c56f4b410e777"></a> `IsSm120BlockScaled`。寄存器项 `IsLowRegisterPressure` 取 `IsSm120BlockScaled<DispatchPolicy>::value && (RegsPerThread <= 64)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L184)

<a id="rule-3f715bd368786"></a> `IsSm120BlockScaled`。寄存器项 `LoadRegisterRequirement` 取 `!HeavyRegisterPressure ? 40 : 24`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L150)

<a id="rule-51787fc73c287"></a> `IsSm120BlockScaled`。寄存器项 `LoadRegisterRequirement` 取 `!HeavyRegisterPressure ? 40 : 24`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L150)

<a id="rule-959533072c4af"></a> `IsSm120BlockScaled`。寄存器项 `LoadRegisterRequirement` 取 `!HeavyRegisterPressure ? 40 : 24`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L150)

<a id="rule-6f4e537f6bb89"></a> `IsSm120BlockScaled`。寄存器项 `LoadRegisterRequirement` 取 `!HeavyRegisterPressure ? 40 : 24`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L150)

<a id="rule-f898ec292f883"></a> `IsSm120BlockScaled`。寄存器项 `LoadRegisterRequirement` 取 `40`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L188)

<a id="rule-1d257106545f0"></a> `IsSm120BlockScaled`。寄存器项 `LoadRegisterRequirement` 取 `40`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L188)

<a id="rule-6aed8def99b2d"></a> `IsSm120BlockScaled`。寄存器项 `LoadRegisterRequirement` 取 `40`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L187)

<a id="rule-1e0ab7d040015"></a> `IsSm120BlockScaled`。寄存器项 `LoadRegisterRequirement` 取 `40`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L187)

<a id="rule-a07bdb5fe856b"></a> `IsSm120BlockScaled`。寄存器项 `MmaRegisterRequirement` 取 `!HeavyRegisterPressure ? 232 : 240`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L151)

<a id="rule-875f022d31ea0"></a> `IsSm120BlockScaled`。寄存器项 `MmaRegisterRequirement` 取 `!HeavyRegisterPressure ? 232 : 240`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L151)

<a id="rule-d2dec7e9cdf30"></a> `IsSm120BlockScaled`。寄存器项 `MmaRegisterRequirement` 取 `!HeavyRegisterPressure ? 232 : 240`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L151)

<a id="rule-add30f5e4c9a4"></a> `IsSm120BlockScaled`。寄存器项 `MmaRegisterRequirement` 取 `!HeavyRegisterPressure ? 232 : 240`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L151)

<a id="rule-54361a17e1812"></a> `IsSm120BlockScaled`。寄存器项 `MmaRegisterRequirement` 取 `232`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L189)

<a id="rule-77820704c7a52"></a> `IsSm120BlockScaled`。寄存器项 `MmaRegisterRequirement` 取 `232`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L189)

<a id="rule-8ce4e25bccaa7"></a> `IsSm120BlockScaled`。寄存器项 `MmaRegisterRequirement` 取 `232`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L188)

<a id="rule-55dee220dea44"></a> `IsSm120BlockScaled`。寄存器项 `MmaRegisterRequirement` 取 `232`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L188)

<a id="rule-a95ed2afa8208"></a> `IsSm120BlockScaled`。流水级数 `StagesPerMathWarpGroup` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L196)

<a id="rule-956509796e49b"></a> `IsSm120BlockScaled`。流水级数 `StagesPerMathWarpGroup` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L196)

<a id="rule-108e55bcf5a83"></a> `KVTilePartLoader`。分支 `编译分支 !(IS_MLA)`。tile 配置 `nbPagesPerTile` 取 `SharedMem::nbPagesPerTile`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_sm90.cu#L279)

<a id="rule-66bbadd3eaa91"></a> `KernelTemplate`。cluster 配置 `CLUSTER_SIZE` 取 `NUM_M_BLOCKS`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/sparse_fp8/config.h#L21)

<a id="rule-8d2df335cb32e"></a> `KernelTemplate`。块配置 `BLOCK_M` 取 `64`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/sparse_fp8/config.h#L32)

<a id="rule-a93dbf33f88e5"></a> `KernelTemplate`。块配置 `NUM_M_BLOCKS` 取 `NUM_HEADS / 64`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/sparse_fp8/config.h#L20)

<a id="rule-02a7e77216e30"></a> `KernelTemplate`。块配置 `TOPK_BLOCK_SIZE` 取 `64`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/sparse_fp8/config.h#L33)

<a id="rule-ee437ab8073c8"></a> `KernelTemplate`。尺寸 `QUANT_TILE_SIZE` 取 `MODEL_TYPE == ModelType::V32 ? 128 : 64`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/sparse_fp8/config.h#L28)

<a id="rule-62380c416841e"></a> `KernelTemplate`。线程数 `NUM_THREADS` 取 `128*3`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/sparse_fp8/config.h#L31)

<a id="rule-f8c7de5740288"></a> `KernelTemplate`。线程数 `NUM_THREADS` 取 `128*3`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/prefill/sparse/config.h#L28)

<a id="rule-03be39f828bb1"></a> `KernelTemplate`。缩放项 `NUM_SCALES` 取 `MODEL_TYPE == ModelType::V32 ? 4 : 8`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/sparse_fp8/config.h#L29)

<a id="rule-63c67dda7e761"></a> `LaunchCfg`。tile 配置 `kTileK` 取 `kTileK_`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/gemm/sm90/gemm_bf16xfp32.cu#L482)

<a id="rule-dc4e4de785222"></a> `LaunchCfg`。tile 配置 `kTileM` 取 `kTileM_`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/gemm/sm90/gemm_bf16xfp32.cu#L480)

<a id="rule-fd318c3eadf68"></a> `LaunchCfg`。tile 配置 `kTileN` 取 `kTileN_`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/gemm/sm90/gemm_bf16xfp32.cu#L481)

<a id="rule-61eafa7b0e01e"></a> `LinCombGatedActFunc`。A 的元素对齐 `AlignmentAux` 取 `Alignment`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/sm90_visitor_gated_act.hpp#L340)

<a id="rule-845bea8e63474"></a> `MetadataOneChunk2to4`。MMA 组织 `ElementAMmaRawNumBits` 取 `cute::sizeof_bits_v<ElementAMmaRaw>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L392)

<a id="rule-d6ba7cd785e7c"></a> `MetadataOneChunk2to4`。MMA 组织 `ElementAMmaRawNumBits` 取 `cute::sizeof_bits_v<ElementAMmaRaw>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L392)

<a id="rule-b5accad3bf2f1"></a> `MetadataOneChunk2to4`。MMA 组织 `ElementAMmaRawNumBits` 取 `cute::sizeof_bits_v<ElementAMmaRaw>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L392)

<a id="rule-4201514b24b4a"></a> `MetadataOneChunk2to4`。块配置 `blockDim_X` 取 `blockDim.x`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L306)

<a id="rule-b4439cffc3c1b"></a> `MetadataOneChunk2to4`。块配置 `blockDim_X` 取 `blockDim.x`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L306)

<a id="rule-8dc15658fdf88"></a> `MetadataOneChunk2to4`。块配置 `blockDim_X` 取 `blockDim.x`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L305)

<a id="rule-a151bc7c96c8b"></a> `MetadataOneChunk2to4`。块配置 `blockDim_X` 取 `blockDim.x`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L306)

<a id="rule-531fb9750b881"></a> `MetadataOneChunk2to4`。块配置 `blockDim_X` 取 `blockDim.x`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L306)

<a id="rule-da57d794ebb17"></a> `MetadataOneChunk2to4`。块配置 `blockIdx_X` 取 `blockIdx.x`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L332)

<a id="rule-f8443a34ad70e"></a> `MetadataOneChunk2to4`。块配置 `blockIdx_X` 取 `blockIdx.x`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L332)

<a id="rule-90090a6a5725c"></a> `MetadataOneChunk2to4`。块配置 `blockIdx_X` 取 `blockIdx.x`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L331)

[返回SM90 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-907c823e8)
