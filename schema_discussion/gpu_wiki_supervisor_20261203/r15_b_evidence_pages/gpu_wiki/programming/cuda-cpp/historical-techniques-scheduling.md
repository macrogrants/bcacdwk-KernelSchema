# 调度、状态与同步 · 按原工作负载查旧卡经验

旧稿是原作者的历史观察。按下面每条的卡、前端、形状和实现条件选用；改目标后须重做相同的输出或计时检验。仅供有权访问固定历史树的读者，原图、原稿与私有材料留原处。

<a id="h252"></a>

### cuda-performance-fundamentals · generic/generic/any/any

CTA grid 映射到物理 SM 由设备调度，warp 内 divergent path 及 block 资源影响可用并发；设备上限归原卡页。

原作者位置 `ebce3d75/gpu-wiki/docs/generic/ref-docs/cuda-performance-fundamentals.md，1-8 行`。

<a id="h255"></a>

### gpu-execution-model · generic/generic/any/any

CTA grid 映射到物理 SM 由设备调度，warp 内 divergent path 及 block 资源影响可用并发；设备上限归原卡页。

原作者位置 `ebce3d75/gpu-wiki/docs/generic/ref-docs/gpu-execution-model.md，1-2 行`。

<a id="h256"></a>

### gpu-instruction-optimization · generic/generic/any/any

WMMA 的片段接口、mma.sync 的 lane fragment、wgmma 的四 warp 参与及 tcgen05 的 TMEM D 是不同世代合同；PTX 到 SASS 的细节用版本化构建核。

原作者位置 `ebce3d75/gpu-wiki/docs/generic/ref-docs/gpu-instruction-optimization.md，1-2 行`。

<a id="h096"></a>

### nvfp4-split-k-gemv-pitfalls · nvidia/blackwell-geforce/any/cuda

Split-K 按 K 分片并合并 partial；Stream-K 调度同样可能担负 partial 协调，叠加时核额外流量与同步。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cuda/nvfp4-split-k-gemv-pitfalls.md，94-107 行`。

<a id="h104"></a>

### sm120-nvfp4-decode-gemm-production-pitfalls · nvidia/blackwell-geforce/any/cuda

加深 cold-weight GEMV 的预取会增加每 CTA 共享内存。若驻留块减少，单 warp 的延迟收益可被总并发请求数下降抵消。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cuda/sm120-nvfp4-decode-gemm-production-pitfalls.md，101-115 行`。

<a id="h108"></a>

### sm120-rmsnorm-mlp-pdl-pitfalls · nvidia/blackwell-geforce/any/cuda

PDL 可提前启动消费者。读 input_fp4/input_sf 前需等生产完成；只有整 A 一个信号时，可消费的粒度也是整 A。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cuda/sm120-rmsnorm-mlp-pdl-pitfalls.md，26-40 行`。

<a id="h110"></a>

### sm120-rmsnorm-mlp-pdl-pitfalls · nvidia/blackwell-geforce/any/cuda

该 fused/PDL 试验的 kernel、component 与端到端 TTFT 使用不同窗口；次序翻转或较差的组件路径都须单独保留。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cuda/sm120-rmsnorm-mlp-pdl-pitfalls.md，56-69 行`。

<a id="h528"></a>

### programmatic-dependent-launch · nvidia/blackwell/any/any

PDL 是 producer/consumer kernel 间依赖的启动机制；在消费区域前放置设备端依赖等待。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/hands-on/programmatic-dependent-launch.md，3-23 行`。

<a id="h622"></a>

### nvfp4-gemm · nvidia/blackwell/any/any

原 SM100 NVFP4 使用 ptr-array warp-specialized schedule，stage 中分别存 A/B 与 SFA/SFB；SM103 的输入和运行检查回各自 collective。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/nvfp4-gemm.md，27-56 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/nvfp4-gemm.md，57-135 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/nvfp4-gemm.md，180-185 行`。

<a id="h662"></a>

### wgmma-to-tcgen05 · nvidia/blackwell/any/any

从 WGMMA 迁移至 tcgen05 需把 D 改用 TMEM 并重做读回和 group 完成协议。swizzle、单次 M/N/K 必须按 descriptor 与 variant 核，无统一 128 B 规则。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/migration/wgmma-to-tcgen05.md，292-320 行`。

<a id="h704"></a>

### chunk-parallelism · nvidia/blackwell/any/any

切分工作提升并行度但引入中间状态与合并。调 tile 前先查相邻 lane 的地址和 transaction，按原逻辑字节核带宽。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/chunk-parallelism.md，7-37 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/chunk-parallelism.md，38-43 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/chunk-parallelism.md，44-48 行`。

<a id="h707"></a>

### cuda-gemm-optimization-ladder · nvidia/blackwell/any/any

切分工作提升并行度但引入中间状态与合并。调 tile 前先查相邻 lane 的地址和 transaction，按原逻辑字节核带宽。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/cuda-gemm-optimization-ladder.md，6-18 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/cuda-gemm-optimization-ladder.md，19-31 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/cuda-gemm-optimization-ladder.md，32-37 行`。

<a id="h713"></a>

### double-buffering · nvidia/blackwell/any/any

TMEM 容纳 accumulator；CUDA ALU 使用前要从 TMEM 读到寄存器。双缓冲须让前一块完成 drain 才覆盖，还要为两块各留足列。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/double-buffering.md，109-141 行`。

<a id="h741"></a>

### pipeline-stages · nvidia/blackwell/any/any

多级共享环用 stage index 与 parity 回收；增 stage 增加每 CTA 占用，必须给尾轮 drain 留出正确的 full/empty 状态。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/pipeline-stages.md，191-196 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/pipeline-stages.md，132-158 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/pipeline-stages.md，159-184 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/pipeline-stages.md，19-113 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/pipeline-stages.md，7-18 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/pipeline-stages.md，114-131 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/pipeline-stages.md，185-190 行`。

<a id="h285"></a>

### blackwell-architecture-instruction-analysis · nvidia/blackwell/any/any

WMMA 的片段接口、mma.sync 的 lane fragment、wgmma 的四 warp 参与及 tcgen05 的 TMEM D 是不同世代合同；PTX 到 SASS 的细节用版本化构建核。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/ref-docs/blackwell-architecture-instruction-analysis.md，1-6 行`。

<a id="h286"></a>

### blackwell-gpgpu-new-features-overview · nvidia/blackwell/any/any

WMMA 的片段接口、mma.sync 的 lane fragment、wgmma 的四 warp 参与及 tcgen05 的 TMEM D 是不同世代合同；PTX 到 SASS 的细节用版本化构建核。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/ref-docs/blackwell-gpgpu-new-features-overview.md，1-6 行`。

<a id="h287"></a>

### blackwell-tensor-core-analysis-part1 · nvidia/blackwell/any/any

WMMA 的片段接口、mma.sync 的 lane fragment、wgmma 的四 warp 参与及 tcgen05 的 TMEM D 是不同世代合同；PTX 到 SASS 的细节用版本化构建核。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/ref-docs/blackwell-tensor-core-analysis-part1.md，1-6 行`。

<a id="h294"></a>

### tensor-core-volta-to-blackwell · nvidia/blackwell/any/any

WMMA 的片段接口、mma.sync 的 lane fragment、wgmma 的四 warp 参与及 tcgen05 的 TMEM D 是不同世代合同；PTX 到 SASS 的细节用版本化构建核。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/ref-docs/tensor-core-volta-to-blackwell.md，1-6 行`。

<a id="h788"></a>

### async-global-to-shared-copy · nvidia/generic/any/any

异步 global→shared 可省中转寄存器，双缓冲消费前仍须等待对应 group 并同步参与线程。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/common/kernel-opt/async-global-to-shared-copy.md，5-10 行`, `ebce3d75/gpu-wiki/docs/nvidia/common/kernel-opt/async-global-to-shared-copy.md，11-38 行`。

<a id="h318"></a>

### gpu-architecture-deep-dive · nvidia/generic/any/any

CTA grid 映射到物理 SM 由设备调度，warp 内 divergent path 及 block 资源影响可用并发；设备上限归原卡页。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/common/ref-docs/gpu-architecture-deep-dive.md，1-6 行`。

<a id="h331"></a>

### nvidia-tensor-core-evolution-history · nvidia/generic/any/any

WMMA 的片段接口、mma.sync 的 lane fragment、wgmma 的四 warp 参与及 tcgen05 的 TMEM D 是不同世代合同；PTX 到 SASS 的细节用版本化构建核。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/common/ref-docs/nvidia-tensor-core-evolution-history.md，1-6 行`。

<a id="h339"></a>

### register-pressure-warp-occupancy · nvidia/generic/any/any

每块的寄存器、共享 stage 与最大驻留 CTA 共同限制 occupancy；调整 stage 深度后查 ptxas 资源与真实 launch。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/common/ref-docs/register-pressure-warp-occupancy.md，1-8 行`。

<a id="h344"></a>

### software-pipeline-depth-optimization · nvidia/generic/any/any

每块的寄存器、共享 stage 与最大驻留 CTA 共同限制 occupancy；调整 stage 深度后查 ptxas 资源与真实 launch。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/common/ref-docs/software-pipeline-depth-optimization.md，1-2 行`。

<a id="h807"></a>

### dsm-crossover-fp8-dequant · nvidia/hopper/any/any

原 H800 FP8 MLA 的 DSM crossover 让两 CTA 各自解量化一部分 token，再把半块供 peer 消费；多出的同步与单 CTA 版本分开比较。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/hopper/kernel-opt/hands-on/dsm-crossover-fp8-dequant.md，18-71 行`, `ebce3d75/gpu-wiki/docs/nvidia/hopper/kernel-opt/hands-on/dsm-crossover-fp8-dequant.md，72-78 行`, `ebce3d75/gpu-wiki/docs/nvidia/hopper/kernel-opt/hands-on/dsm-crossover-fp8-dequant.md，79-85 行`。

[返回调度、状态与同步 专题](historical-techniques.md#scheduling) · [GPU Wiki 目录](../../README.md)
