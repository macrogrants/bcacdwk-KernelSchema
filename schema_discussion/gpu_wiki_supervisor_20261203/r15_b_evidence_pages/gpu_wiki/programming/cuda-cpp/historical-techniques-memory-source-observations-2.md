# 历史原工况 · memory（2）

这些是旧稿中可以定位到原始物理区间的数值/源例。保留作者年代、卡型或前端范围；现有目标须按相应协议独立复查。

<a id="history-ac824a1b62cc59"></a> **nvidia/blackwell/any/any · vectorized-loads**。旧稿中的操作和作用域分别为 `ld.global.L1::evict_last.v4.u64`：从指定地址空间读到寄存器。该形式的向量宽或重复数为 4；格式字段按拼写次序为 u64。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/vectorized-loads.md@218–226`。

<a id="history-09fcd26fbdc6f4"></a> **nvidia/blackwell/any/any · vectorized-loads**。旧稿中的操作和作用域分别为 `ld.global.L1::no_allocate.v4.u64`：从指定地址空间读到寄存器。该形式的向量宽或重复数为 4；格式字段按拼写次序为 u64。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/vectorized-loads.md@228–233`。

<a id="history-3faceadd8d6a4b"></a> **nvidia/blackwell/any/any · vectorized-loads**。在此旧稿的 `Baseline` 行，按其原表头读得 `Latency` `2000 us`, `Speedup` `1.0x`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/vectorized-loads.md@270–270`。

<a id="history-c55804a030a238"></a> **nvidia/blackwell/any/any · vectorized-loads**。在此旧稿的 `Coalesced access` 行，按其原表头读得 `Latency` `443 us`, `Speedup` `4.5x`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/vectorized-loads.md@271–271`。

<a id="history-032b8ecebd7b86"></a> **nvidia/blackwell/any/any · vectorized-loads**。在此旧稿的 `Hardware intrinsics` 行，按其原表头读得 `Latency` `39 us`, `Speedup` `51x`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/vectorized-loads.md@272–272`。

<a id="history-58a215b9ba5799"></a> **nvidia/blackwell/any/any · vectorized-loads**。在此旧稿的 `PTX assembly` 行，按其原表头读得 `Latency` `27 us`, `Speedup` `74x`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/vectorized-loads.md@273–273`。

<a id="history-270b56c2d5d977"></a> **nvidia/blackwell/any/any · vectorized-loads**。在此旧稿的 `ILP + register tuning` 行，按其原表头读得 `Latency` `22.4 us`, `Speedup` `89x`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/vectorized-loads.md@274–274`。

<a id="history-f42e9e17fac6b3"></a> **nvidia/blackwell/any/any · vectorized-loads**。在此旧稿的 `Speed of light` 行，按其原表头读得 `Latency` `~8.6 us`, `Speedup` `233x`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/vectorized-loads.md@275–275`。

<a id="history-b32d66b2aeb4ea"></a> **nvidia/blackwell/any/any · warp-specialization**。在此旧稿的 `0` 行，按其原表头读得 `Warp ID` `0`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/warp-specialization.md@13–13`。

<a id="history-807cdb81f6a450"></a> **nvidia/blackwell/any/any · warp-specialization**。在此旧稿的 `1` 行，按其原表头读得 `Warp ID` `1`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/warp-specialization.md@14–14`。

<a id="history-77d7d7fdbab974"></a> **nvidia/blackwell/any/any · warp-specialization**。在此旧稿的 `2-15` 行，按其原表头读得 `Warp ID` `2-15`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/warp-specialization.md@15–15`。

<a id="history-4a7861e56181b9"></a> **nvidia/blackwell/any/any · warp-specialization**。在此旧稿的 `MMA granularity` 行，按其原表头读得 `Hopper (SM90)` `4-warp warpgroup (128 threads)`, `Blackwell (SM100)` `Single thread in 1 warp`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/warp-specialization.md@23–23`。

<a id="history-743304c4d0f196"></a> **nvidia/blackwell/any/any · warp-specialization**。在此旧稿的 `MMA output destination` 行，按其原表头读得 `Blackwell (SM100)` `TMEM (256KB, CTA-visible)`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/warp-specialization.md@24–24`。

<a id="history-13f82063852808"></a> **nvidia/blackwell/any/any · warp-specialization**。在此旧稿的 `Producer warps` 行，按其原表头读得 `Blackwell (SM100)` `Warp 0 dedicated to TMA`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/warp-specialization.md@25–25`。

<a id="history-b9dcd5144a259b"></a> **nvidia/blackwell/any/any · warp-specialization**。在此旧稿的 `Epilogue execution` 行，按其原表头读得 `Blackwell (SM100)` `14 dedicated warps (2-15)`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/warp-specialization.md@26–26`。

<a id="history-d228dc79fa9bee"></a> **nvidia/blackwell/any/any · warp-specialization**。旧稿中的操作和作用域分别为 `mbarrier.arrive.shared.b64`：在指定 barrier 的当前 phase 管理到达、事务或完成。格式字段按拼写次序为 b64。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/warp-specialization.md@169–170`。

<a id="history-55c3105dcd9c38"></a> **nvidia/blackwell/any/any · warp-specialization**。旧稿中的操作和作用域分别为 `mbarrier.try_wait.parity.shared.b64`：在指定 barrier 的当前 phase 管理到达、事务或完成。格式字段按拼写次序为 b64。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/warp-specialization.md@172–173`。

<a id="history-6eaea5a002a611"></a> **nvidia/blackwell/any/any · warp-specialization**。旧稿中的操作和作用域分别为 `mbarrier.arrive.shared.b64`：在指定 barrier 的当前 phase 管理到达、事务或完成。格式字段按拼写次序为 b64。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/warp-specialization.md@175–176`。

<a id="history-2b35e518e6c7c1"></a> **nvidia/blackwell/any/any · warp-specialization**。旧稿中的操作和作用域分别为 `mbarrier.try_wait.parity.shared.b64`：在指定 barrier 的当前 phase 管理到达、事务或完成。格式字段按拼写次序为 b64。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/warp-specialization.md@178–179`。

<a id="history-51d607915853d6"></a> **nvidia/blackwell/any/any · flash-attention-4-source-code-analysis-part1**。在此旧稿的 `Architecture support` 行，按其原表头读得 `cuTile` `Blackwell only (SM10x/SM12x)`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/ref-docs/flash-attention-4-source-code-analysis-part1.md@93–93`。

<a id="history-5619149363d9b9"></a> **nvidia/generic/any/any · flash-attention-1-to-4-gpu-evolution**。在此旧稿的 `Standard Attention` 行，按其原表头读得 `HBM Access Order` `\(O(Nd + N^2)\)`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/flash-attention-1-to-4-gpu-evolution.md@121–121`。

<a id="history-7ac04ccace1245"></a> **nvidia/generic/any/any · flash-attention-1-to-4-gpu-evolution**。在此旧稿的 `FlashAttention` 行，按其原表头读得 `HBM Access Order` `\(O(N^2 d^2 / M)\)`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/flash-attention-1-to-4-gpu-evolution.md@122–122`。

<a id="history-9b379978d31f12"></a> **nvidia/generic/any/any · flash-attention-1-to-4-gpu-evolution**。在此旧稿的 `Participating threads` 行，按其原表头读得 `Ampere mma.sync` `Warp (32)`, `Hopper wgmma` `Warpgroup (4 Warps = 128)`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/flash-attention-1-to-4-gpu-evolution.md@201–201`。

<a id="history-7cd0b2bb207745"></a> **nvidia/generic/any/any · flash-attention-1-to-4-gpu-evolution**。在此旧稿的 `MMA shape` 行，按其原表头读得 `Ampere mma.sync` `16×8×16`, `Hopper wgmma` `m64×n(8-256)×k16`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/flash-attention-1-to-4-gpu-evolution.md@203–203`。

<a id="history-872b80ca1c610b"></a> **nvidia/generic/any/any · flash-attention-1-to-4-gpu-evolution**。在此旧稿的 `Cluster optimization` 行，按其原表头读得 `Conventional Transfer (warp load, cp.async, etc.)` `Same data pulled by multiple SMs independently → L2/HBM pressure`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/flash-attention-1-to-4-gpu-evolution.md@218–218`。

<a id="history-1856c1306115ca"></a> **nvidia/generic/any/any · flash-attention-1-to-4-gpu-evolution**。在此旧稿的 `E4M3` 行，按其原表头读得 `vs FP16 Throughput` `2× FP16 (989 → 1978 TFLOPS)`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/flash-attention-1-to-4-gpu-evolution.md@228–228`。

<a id="history-607d6b59e4c3de"></a> **nvidia/generic/any/any · flash-attention-1-to-4-gpu-evolution**。在此旧稿的 `E5M2` 行，按其原表头读得 `vs FP16 Throughput` `2× FP16`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/flash-attention-1-to-4-gpu-evolution.md@229–229`。

<a id="history-22184531854e51"></a> **nvidia/generic/any/any · flash-attention-1-to-4-gpu-evolution**。在此旧稿的 `FP16 matmul (Tensor Core)` 行，按其原表头读得 `Throughput` `989 TFLOPS`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/flash-attention-1-to-4-gpu-evolution.md@237–237`。

<a id="history-b48b8cab5e944f"></a> **nvidia/generic/any/any · flash-attention-1-to-4-gpu-evolution**。在此旧稿的 `Special functions (exp, SFU)` 行，按其原表头读得 `Throughput` `~3.9 TFLOPS`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/flash-attention-1-to-4-gpu-evolution.md@238–238`。

<a id="history-74533f705667fe"></a> **nvidia/generic/any/any · flash-attention-1-to-4-gpu-evolution**。在此旧稿的 `Issuing thread` 行，按其原表头读得 `Hopper wgmma` `Warpgroup (128)`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/flash-attention-1-to-4-gpu-evolution.md@309–309`。

<a id="history-3fe543ba5f2e0a"></a> **nvidia/generic/any/any · flash-attention-1-to-4-gpu-evolution**。在此旧稿的 `Max tile` 行，按其原表头读得 `Hopper wgmma` `~128×128×16`, `Blackwell tcgen05.mma` `128×256×16 (1-CTA)`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/flash-attention-1-to-4-gpu-evolution.md@310–310`。

<a id="history-48f7142c737561"></a> **nvidia/generic/any/any · flash-attention-1-to-4-gpu-evolution**。在此旧稿的 `BF16 Tensor Core` 行，按其原表头读得 `Scale Factor` `2.25×`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/flash-attention-1-to-4-gpu-evolution.md@333–333`。

<a id="history-3971dd427d8ce8"></a> **nvidia/generic/any/any · flash-attention-1-to-4-gpu-evolution**。在此旧稿的 `SFU (exp operations)` 行，按其原表头读得 `Scale Factor` `1×`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/flash-attention-1-to-4-gpu-evolution.md@334–334`。

<a id="history-43a0606834222a"></a> **nvidia/generic/any/any · flash-attention-1-to-4-gpu-evolution**。在此旧稿的 `Shared Memory bandwidth` 行，按其原表头读得 `Scale Factor` `1×`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/flash-attention-1-to-4-gpu-evolution.md@335–335`。

<a id="history-7911e8ef12dcc6"></a> **nvidia/generic/any/any · flash-attention-1-to-4-gpu-evolution**。在此旧稿的 `Tensor Core` 行，按其原表头读得 `Forward (2 MMA + MN exp)` `1,024 cycles`, `Backward (5 MMA + MN exp)` `2,560 cycles`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/flash-attention-1-to-4-gpu-evolution.md@343–343`。

<a id="history-ddf39c330aabc7"></a> **nvidia/generic/any/any · flash-attention-1-to-4-gpu-evolution**。在此旧稿的 `SFU (exp)` 行，按其原表头读得 `Forward (2 MMA + MN exp)` `1,024 cycles`, `Backward (5 MMA + MN exp)` `1,024 cycles`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/flash-attention-1-to-4-gpu-evolution.md@344–344`。

<a id="history-a469d9c2e70e6f"></a> **nvidia/generic/any/any · flash-attention-1-to-4-gpu-evolution**。在此旧稿的 `Shared Memory` 行，按其原表头读得 `Forward (2 MMA + MN exp)` `768 cycles`, `Backward (5 MMA + MN exp)` `3,328 cycles`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/flash-attention-1-to-4-gpu-evolution.md@345–345`。

<a id="history-4ffbf5c1cd3673"></a> **nvidia/generic/any/any · flash-attention-1-to-4-gpu-evolution**。在此旧稿的 `FA1` 行，按其原表头读得 `Peak TFLOPS` `~124`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/flash-attention-1-to-4-gpu-evolution.md@444–444`。

<a id="history-695b1e2d9487c2"></a> **nvidia/generic/any/any · flash-attention-1-to-4-gpu-evolution**。在此旧稿的 `FA2` 行，按其原表头读得 `Peak TFLOPS` `~230`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/flash-attention-1-to-4-gpu-evolution.md@445–445`。

<a id="history-a24e4aa9446ff3"></a> **nvidia/generic/any/any · flash-attention-1-to-4-gpu-evolution**。在此旧稿的 `FA3` 行，按其原表头读得 `Peak TFLOPS` `~740`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/flash-attention-1-to-4-gpu-evolution.md@446–446`。

<a id="history-475848afd11c4a"></a> **nvidia/generic/any/any · flash-attention-1-to-4-gpu-evolution**。在此旧稿的 `FA4` 行，按其原表头读得 `Peak TFLOPS` `~1,605`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/flash-attention-1-to-4-gpu-evolution.md@447–447`。

<a id="history-2ab9680f77b0f6"></a> **nvidia/generic/any/any · flash-attention-1-to-4-gpu-evolution**。在此旧稿的 `FA1` 行，按其原表头读得 `Thread Organization` `Warp (32)`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/flash-attention-1-to-4-gpu-evolution.md@488–488`。

<a id="history-48088fca1ebf45"></a> **nvidia/generic/any/any · flash-attention-1-to-4-gpu-evolution**。在此旧稿的 `FA2` 行，按其原表头读得 `Thread Organization` `Warp (32)`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/flash-attention-1-to-4-gpu-evolution.md@489–489`。

<a id="history-9974f139947c3f"></a> **nvidia/generic/any/any · flash-attention-1-to-4-gpu-evolution**。在此旧稿的 `FA3` 行，按其原表头读得 `Thread Organization` `Warpgroup (128) + Warp specialization`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/flash-attention-1-to-4-gpu-evolution.md@490–490`。

<a id="history-eff6daf4019695"></a> **nvidia/generic/any/any · flash-attention-1-to-4-gpu-evolution**。在此旧稿的 `FA4` 行，按其原表头读得 `Parallel Dimensions` `batch × heads × seq_len × 2-SM`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/flash-attention-1-to-4-gpu-evolution.md@491–491`。

<a id="history-12ee265d625524"></a> **nvidia/generic/any/any · hierarchical-reduction-memory-bound**。在此旧稿的 `Elementwise (ReLU)` 行，按其原表头读得 `Bytes per element` `2R + 2W = 4 (BF16)`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/hierarchical-reduction-memory-bound.md@32–32`。

<a id="history-db49129832c06a"></a> **nvidia/generic/any/any · hierarchical-reduction-memory-bound**。在此旧稿的 `RMSNorm` 行，按其原表头读得 `Bytes per element` `2R + 2W = 4 (BF16)`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/hierarchical-reduction-memory-bound.md@33–33`。

<a id="history-f180659b74f752"></a> **nvidia/generic/any/any · hierarchical-reduction-memory-bound**。在此旧稿的 `Softmax` 行，按其原表头读得 `Bytes per element` `2R + 2W = 4 (BF16)`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/hierarchical-reduction-memory-bound.md@34–34`。

<a id="history-c7533062c3c189"></a> **nvidia/generic/any/any · hierarchical-reduction-memory-bound**。在此旧稿的 `GEMM (M=N=K=4096)` 行，按其原表头读得 `Bytes per element` `~2 (BF16, amortized)`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/hierarchical-reduction-memory-bound.md@35–35`。

<a id="history-49c82a39748c2c"></a> **nvidia/generic/any/any · hierarchical-reduction-memory-bound**。在此旧稿的 `FP32` 行，按其原表头读得 `dtype` `FP32`, `Element Size` `4 bytes`, `128-bit Vector Width` `4 elements`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/hierarchical-reduction-memory-bound.md@136–136`。

<a id="history-7f63ffce8a65fc"></a> **nvidia/generic/any/any · hierarchical-reduction-memory-bound**。在此旧稿的 `BF16/FP16` 行，按其原表头读得 `dtype` `BF16/FP16`, `Element Size` `2 bytes`, `128-bit Vector Width` `8 elements`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/hierarchical-reduction-memory-bound.md@137–137`。

<a id="history-bb7f4064ef6abb"></a> **nvidia/generic/any/any · hierarchical-reduction-memory-bound**。在此旧稿的 `FP8` 行，按其原表头读得 `dtype` `FP8`, `Element Size` `1 byte`, `128-bit Vector Width` `16 elements`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/hierarchical-reduction-memory-bound.md@138–138`。

<a id="history-682b40c6bb91ed"></a> **nvidia/generic/any/any · hierarchical-reduction-memory-bound**。旧稿中的操作和作用域分别为 `cp.async`：异步发起复制；按方向及 completion 形式确定何时可读目的区域。；`cp.async.cg.shared.global`：异步发起复制；按方向及 completion 形式确定何时可读目的区域。；`cp.async.commit_group`：异步发起复制；按方向及 completion 形式确定何时可读目的区域。；`cp.async.wait_group`：异步发起复制；按方向及 completion 形式确定何时可读目的区域。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/hierarchical-reduction-memory-bound.md@145–148`。

<a id="history-e5c6137c070841"></a> **nvidia/generic/any/any · hierarchical-reduction-memory-bound**。旧稿中的操作和作用域分别为 `st.async`：从源寄存器写入指定地址空间。；`st.async.shared::cluster.mbarrier::complete_tx::bytes.f32`：从源寄存器写入指定地址空间。按完成字节数记入 mbarrier；格式字段按拼写次序为 f32。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/hierarchical-reduction-memory-bound.md@310–315`。

<a id="history-13ff1b334f1526"></a> **nvidia/generic/any/any · hierarchical-reduction-memory-bound**。旧稿中的操作和作用域分别为 `mbarrier.try_wait`：在指定 barrier 的当前 phase 管理到达、事务或完成。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/hierarchical-reduction-memory-bound.md@317–318`。

<a id="history-f36c04dc83c0b9"></a> **nvidia/generic/any/any · hierarchical-reduction-memory-bound**。在此旧稿的 `1` 行，按其原表头读得 `cluster_n` `1`, `Equivalent SMEM` `192-256 KB`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/hierarchical-reduction-memory-bound.md@336–336`。

<a id="history-246645e898023d"></a> **nvidia/generic/any/any · hierarchical-reduction-memory-bound**。在此旧稿的 `2` 行，按其原表头读得 `cluster_n` `2`, `Equivalent SMEM` `384-512 KB`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/hierarchical-reduction-memory-bound.md@337–337`。

<a id="history-14db10bd00907e"></a> **nvidia/generic/any/any · hierarchical-reduction-memory-bound**。在此旧稿的 `4` 行，按其原表头读得 `cluster_n` `4`, `Equivalent SMEM` `768 KB - 1 MB`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/hierarchical-reduction-memory-bound.md@338–338`。

<a id="history-48e3f649e40bfb"></a> **nvidia/generic/any/any · hierarchical-reduction-memory-bound**。在此旧稿的 `8` 行，按其原表头读得 `cluster_n` `8`, `Equivalent SMEM` `1.5-2 MB`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/hierarchical-reduction-memory-bound.md@339–339`。

<a id="history-f6d8be19900677"></a> **nvidia/generic/any/any · hierarchical-reduction-memory-bound**。在此旧稿的 `16` 行，按其原表头读得 `cluster_n` `16`, `Equivalent SMEM` `3-4 MB`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/hierarchical-reduction-memory-bound.md@340–340`。

<a id="history-f9471f789eb396"></a> **nvidia/generic/any/any · hierarchical-reduction-memory-bound**。旧稿中的操作和作用域分别为 `st.async`：从源寄存器写入指定地址空间。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/hierarchical-reduction-memory-bound.md@395–398`。

<a id="history-7930210df67b9c"></a> **nvidia/generic/any/any · hierarchical-reduction-memory-bound**。旧稿中的操作和作用域分别为 `st.async`：从源寄存器写入指定地址空间。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/hierarchical-reduction-memory-bound.md@400–402`。

<a id="history-0248e26fd275da"></a> **nvidia/generic/any/any · smem-swizzling-bank-conflicts**。在此旧稿的 `4B (float)` 行，按其原表头读得 `Access Width` `4B (float)`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/smem-swizzling-bank-conflicts.md@42–42`。

<a id="history-e723e2f78edd6a"></a> **nvidia/generic/any/any · smem-swizzling-bank-conflicts**。在此旧稿的 `8B (double/float2)` 行，按其原表头读得 `Access Width` `8B (double/float2)`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/smem-swizzling-bank-conflicts.md@43–43`。

<a id="history-76b53b4046d5a7"></a> **nvidia/generic/any/any · smem-swizzling-bank-conflicts**。在此旧稿的 `16B (float4)` 行，按其原表头读得 `Access Width` `16B (float4)`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/smem-swizzling-bank-conflicts.md@44–44`。

[返回历史原工况 专题](historical-techniques.md#memory) · [GPU Wiki 目录](../../README.md)
