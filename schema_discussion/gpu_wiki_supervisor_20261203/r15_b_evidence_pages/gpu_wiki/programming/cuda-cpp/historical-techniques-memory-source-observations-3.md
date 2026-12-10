# 历史原工况 · memory（3）

这些是旧稿中可以定位到原始物理区间的数值/源例。保留作者年代、卡型或前端范围；现有目标须按相应协议独立复查。

<a id="history-65d9510297d091"></a> **nvidia/generic/any/any · smem-swizzling-bank-conflicts**。旧稿中的操作和作用域分别为 `cp.async`：异步发起复制；按方向及 completion 形式确定何时可读目的区域。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/smem-swizzling-bank-conflicts.md@320–325`。

<a id="history-541e6856a2e1c6"></a> **nvidia/generic/any/any · smem-swizzling-bank-conflicts**。旧稿中的操作和作用域分别为 `cp.async`：异步发起复制；按方向及 completion 形式确定何时可读目的区域。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/smem-swizzling-bank-conflicts.md@329–331`。

<a id="history-ab44db848e5c82"></a> **nvidia/generic/any/any · tile-rasterization-l2-locality**。在此旧稿的 `M=N=2048, K=2048` 行，按其原表头读得 `Problem Size` `M=N=2048, K=2048`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/tile-rasterization-l2-locality.md@356–356`。

<a id="history-2236332449d676"></a> **nvidia/generic/any/any · tile-rasterization-l2-locality**。在此旧稿的 `M=N=4096, K=4096` 行，按其原表头读得 `Problem Size` `M=N=4096, K=4096`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/tile-rasterization-l2-locality.md@357–357`。

<a id="history-04726e5aad40fc"></a> **nvidia/generic/any/any · tile-rasterization-l2-locality**。在此旧稿的 `M=N=8192, K=8192` 行，按其原表头读得 `Problem Size` `M=N=8192, K=8192`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/tile-rasterization-l2-locality.md@358–358`。

<a id="history-3b40a38497a86f"></a> **nvidia/generic/any/any · tile-rasterization-l2-locality**。在此旧稿的 `M=16384, N=1024` 行，按其原表头读得 `Problem Size` `M=16384, N=1024`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/tile-rasterization-l2-locality.md@359–359`。

<a id="history-564d0c620ffdf2"></a> **nvidia/generic/any/any · warp-specialization-design-principles**。在此旧稿的 `Conv2d / Conv3d` 行，按其原表头读得 `Kernel Type` `Conv2d / Conv3d`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/warp-specialization-design-principles.md@101–101`。

<a id="history-ced0b1f1fd0ecb"></a> **nvidia/generic/any/any · warp-specialization-design-principles**。旧稿中的操作和作用域分别为 `barrier.try_wait`：按指定 CTA 或 cluster 范围管理到达与等待。；`barrier.wait`：按指定 CTA 或 cluster 范围管理到达与等待。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/warp-specialization-design-principles.md@272–274`。

<a id="history-f6f3bcce3cd982"></a> **nvidia/generic/any/any · warp-specialization-design-principles**。在此旧稿的 `__syncthreads()` 行，按其原表头读得 `Latency` `~20 cycles`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/warp-specialization-design-principles.md@327–327`。

<a id="history-eb00a4dda758b1"></a> **nvidia/generic/any/any · warp-specialization-design-principles**。在此旧稿的 `mbarrier arrive/wait` 行，按其原表头读得 `Latency` `~5 cycles`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/warp-specialization-design-principles.md@328–328`。

<a id="history-264faf566f83b4"></a> **nvidia/generic/any/any · warp-specialization-design-principles**。在此旧稿的 `OrderedSequenceBarrier` 行，按其原表头读得 `Latency` `~10 cycles`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/warp-specialization-design-principles.md@329–329`。

<a id="history-c4aa6411245e5d"></a> **nvidia/generic/any/any · warp-specialization-design-principles**。在此旧稿的 `Named barrier` 行，按其原表头读得 `Latency` `~5 cycles`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/warp-specialization-design-principles.md@330–330`。

<a id="history-de6e5e1f2c762f"></a> **nvidia/generic/any/any · warp-specialization-design-principles**。在此旧稿的 `__syncwarp()` 行，按其原表头读得 `Latency` `~1 cycle`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/warp-specialization-design-principles.md@331–331`。

<a id="history-25707273b0e877"></a> **nvidia/generic/any/any · warp-specialization-design-principles**。在此旧稿的 `Mainloop Load` 行，按其原表头读得 `Threads` `32`, `Active Threads` `1`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/warp-specialization-design-principles.md@389–389`。

<a id="history-b15fa05e6f499e"></a> **nvidia/generic/any/any · warp-specialization-design-principles**。在此旧稿的 `Scheduler` 行，按其原表头读得 `Threads` `32`, `Active Threads` `1`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/warp-specialization-design-principles.md@390–390`。

<a id="history-b03247dc68f9d0"></a> **nvidia/generic/any/any · warp-specialization-design-principles**。在此旧稿的 `Epilogue Load` 行，按其原表头读得 `Threads` `32`, `Active Threads` `1`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/warp-specialization-design-principles.md@391–391`。

<a id="history-85ec5fbfcbccba"></a> **nvidia/generic/any/any · warp-specialization-design-principles**。在此旧稿的 `Aux Load` 行，按其原表头读得 `Threads` `32`, `Active Threads` `0-1`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/warp-specialization-design-principles.md@392–392`。

<a id="history-23eb2c24985aa1"></a> **nvidia/generic/any/any · warp-specialization-design-principles**。在此旧稿的 `Consumer0 (MMA)` 行，按其原表头读得 `Threads` `128`, `Active Threads` `128`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/warp-specialization-design-principles.md@393–393`。

<a id="history-16166d794afe03"></a> **nvidia/generic/any/any · warp-specialization-design-principles**。在此旧稿的 `Consumer1 (MMA)` 行，按其原表头读得 `Threads` `128`, `Active Threads` `128`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/warp-specialization-design-principles.md@394–394`。

<a id="history-30faf6a3c183f0"></a> **nvidia/generic/any/any · warp-specialization-design-principles**。在此旧稿的 `Total` 行，按其原表头读得 `Threads` `384`, `Active Threads` `~259`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/warp-specialization-design-principles.md@395–395`。

<a id="history-cd132e303223e0"></a> **nvidia/generic/any/any · warp-specialization-design-principles**。在此旧稿的 `MMA` 行，按其原表头读得 `Threads` `32`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/warp-specialization-design-principles.md@405–405`。

<a id="history-8230c0b25ee62c"></a> **nvidia/generic/any/any · warp-specialization-design-principles**。在此旧稿的 `Scheduler` 行，按其原表头读得 `Threads` `32`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/warp-specialization-design-principles.md@406–406`。

<a id="history-143986e5a2b88e"></a> **nvidia/generic/any/any · warp-specialization-design-principles**。在此旧稿的 `Mainloop Load` 行，按其原表头读得 `Threads` `32`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/warp-specialization-design-principles.md@407–407`。

<a id="history-276f096eb744f2"></a> **nvidia/generic/any/any · warp-specialization-design-principles**。在此旧稿的 `Epilogue Load` 行，按其原表头读得 `Threads` `32`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/warp-specialization-design-principles.md@408–408`。

<a id="history-f4ccacb9de3890"></a> **nvidia/generic/any/any · warp-specialization-design-principles**。在此旧稿的 `Epilogue` 行，按其原表头读得 `Threads` `32+`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/warp-specialization-design-principles.md@409–409`。

<a id="history-237dec7118bc9c"></a> **nvidia/generic/any/any · warp-specialization-design-principles**。在此旧稿的 `Total` 行，按其原表头读得 `Threads` `160+`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/warp-specialization-design-principles.md@410–410`。

<a id="history-e9d0da3aa178ec"></a> **nvidia/generic/any/any · warp-specialization-design-principles**。旧稿中的操作和作用域分别为 `cp.async`：异步发起复制；按方向及 completion 形式确定何时可读目的区域。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/warp-specialization-design-principles.md@442–445`。

<a id="history-1d280c64dccff1"></a> **nvidia/hopper/any/any · seesaw-warpgroup-scheduling**。在此旧稿的 `WG0` 行，按其原表头读得 `Warpgroup` `WG0`, `Register Allocation` `192`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/hopper/kernel-opt/hands-on/seesaw-warpgroup-scheduling.md@58–58`。

<a id="history-1a7c9135d8dc72"></a> **nvidia/hopper/any/any · seesaw-warpgroup-scheduling**。在此旧稿的 `WG1` 行，按其原表头读得 `Warpgroup` `WG1`, `Register Allocation` `160`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/hopper/kernel-opt/hands-on/seesaw-warpgroup-scheduling.md@59–59`。

<a id="history-2dbc0d79063001"></a> **nvidia/hopper/any/any · seesaw-warpgroup-scheduling**。在此旧稿的 `WG2` 行，按其原表头读得 `Warpgroup` `WG2`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/hopper/kernel-opt/hands-on/seesaw-warpgroup-scheduling.md@60–60`。

<a id="history-a13670b06d7ed3"></a> **nvidia/hopper/any/any · hopper-optimization-insights**。在此旧稿的 `MLA Attention Kernel` 行，按其原表头读得 `End-to-End Speedup` `+20%`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/hopper/ref-docs/hopper-optimization-insights.md@30–30`。

<a id="history-b55a36e1994068"></a> **nvidia/hopper/any/any · hopper-optimization-insights**。在此旧稿的 `Top-K Fusion` 行，按其原表头读得 `End-to-End Speedup` `+7.4%`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/hopper/ref-docs/hopper-optimization-insights.md@31–31`。

<a id="history-245fef23585b2b"></a> **nvidia/hopper/any/any · hopper-optimization-insights**。在此旧稿的 `Multi-Stream Optimization` 行，按其原表头读得 `End-to-End Speedup` `+5.3%`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/hopper/ref-docs/hopper-optimization-insights.md@32–32`。

<a id="history-fee80b0ac8360c"></a> **nvidia/hopper/any/any · hopper-optimization-insights**。在此旧稿的 `CUDA Graph` 行，按其原表头读得 `End-to-End Speedup` `+22%`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/hopper/ref-docs/hopper-optimization-insights.md@33–33`。

<a id="history-1639c203e8112f"></a> **nvidia/hopper/any/any · hopper-optimization-insights**。在此旧稿的 `Overlap Scheduler` 行，按其原表头读得 `End-to-End Speedup` `+4%`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/hopper/ref-docs/hopper-optimization-insights.md@34–34`。

[返回历史原工况 专题](historical-techniques.md#memory) · [GPU Wiki 目录](../../README.md)
