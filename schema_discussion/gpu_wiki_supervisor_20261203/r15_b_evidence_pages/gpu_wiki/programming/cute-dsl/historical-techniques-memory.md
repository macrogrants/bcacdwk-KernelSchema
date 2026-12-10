# 布局、向量化与地址 · 按原工作负载查旧卡经验

旧稿是原作者的历史观察。按下面每条的卡、前端、形状和实现条件选用；改目标后须重做相同的输出或计时检验。仅供有权访问固定历史树的读者，原图、原稿与私有材料留原处。

<a id="h512"></a>

### sm120-gdn-decode-cpasync-cache-mode · nvidia/blackwell-geforce/any/cutedsl

SM120 原 GDN 将可证明的 16 B 对齐传给 DLPack 后采用 .cg 的 128-bit G2S；测量只归原 FP32 state 的流式 decode。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/kernel-opt/cutedsl/sm120-gdn-decode-cpasync-cache-mode.md，67-75 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/kernel-opt/cutedsl/sm120-gdn-decode-cpasync-cache-mode.md，14-66 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/kernel-opt/cutedsl/sm120-gdn-decode-cpasync-cache-mode.md，5-13 行`。

<a id="h119"></a>

### gdn-chunk-fwd-pitfalls · nvidia/blackwell-geforce/any/cutedsl

4096 个元素由 96 个 consumer 以整除切分会漏写或重复。修改线程映射须显式处理余数。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cutedsl/gdn-chunk-fwd-pitfalls.md，360-384 行`。

<a id="h129"></a>

### gdn-chunk-fwd-pitfalls · nvidia/blackwell-geforce/any/cutedsl

GDN 验收含重算 preprocess 和 final state。仅输出正确、复用预处理缓存或只胜 fast-path 基线的记录不能通过完整合同。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cutedsl/gdn-chunk-fwd-pitfalls.md，540-560 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cutedsl/gdn-chunk-fwd-pitfalls.md，620-639 行`。

<a id="h115"></a>

### gdn-chunk-fwd-pitfalls · nvidia/blackwell-geforce/any/cutedsl

bf16 每元素 2 B，每线程 128-bit cp.async 要 8 个连续元素；共享目标的每行起址也须满足 16 B 对齐。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cutedsl/gdn-chunk-fwd-pitfalls.md，15-51 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cutedsl/gdn-chunk-fwd-pitfalls.md，52-69 行`。

<a id="h116"></a>

### gdn-chunk-fwd-pitfalls · nvidia/blackwell-geforce/any/cutedsl

原 4.4.2 TMA pipeline 的 producer_acquire 会 elect 并登记事务，TMA 完成记入 full barrier；额外 warp 到达或绕开完整参与组，均可使 consumer 等不到正确 phase。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cutedsl/gdn-chunk-fwd-pitfalls.md，248-287 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cutedsl/gdn-chunk-fwd-pitfalls.md，288-319 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cutedsl/gdn-chunk-fwd-pitfalls.md，208-247 行`。

<a id="h134"></a>

### gdn-chunk-fwd-pitfalls · nvidia/blackwell-geforce/any/cutedsl

原 q_norm/k_norm 取 B,H,T,K 布局以便 (T,K) 切片保持连续，夹入 H 模会改变 stride。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cutedsl/gdn-chunk-fwd-pitfalls.md，70-90 行`。

<a id="h118"></a>

### gdn-chunk-fwd-pitfalls · nvidia/blackwell-geforce/any/cutedsl

原小 tile 的串行状态依赖限制可重叠工作；warp-specialized TMA 版本正确但端到端变慢。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cutedsl/gdn-chunk-fwd-pitfalls.md，320-359 行`。

<a id="h127"></a>

### gdn-chunk-fwd-pitfalls · nvidia/blackwell-geforce/any/cutedsl

原输出 accumulator 的静态 stride 限制 64/128-bit CopyUniversalOp；较窄 32-bit 版本编过并通过该形状。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cutedsl/gdn-chunk-fwd-pitfalls.md，508-525 行`。

<a id="h122"></a>

### gdn-chunk-fwd-pitfalls · nvidia/blackwell-geforce/any/cutedsl

衰减对 t 可分，能消去一块 K scratch；转置 sK 还需与 LDSM atom 的取向及 128-bit 对齐匹配。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cutedsl/gdn-chunk-fwd-pitfalls.md，423-446 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cutedsl/gdn-chunk-fwd-pitfalls.md，447-473 行`。

<a id="h121"></a>

### gdn-chunk-fwd-pitfalls · nvidia/blackwell-geforce/any/cutedsl

该 GDN 的 V 直接标量 global 读取输给 cp.async staging；去掉 STS.U16 后仍有 LDS.U16、LDS.64 与打包操作。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cutedsl/gdn-chunk-fwd-pitfalls.md，405-422 行`。

<a id="h147"></a>

### gdn-decode-pitfalls · nvidia/blackwell-geforce/any/cutedsl

4.4.2 的 load cache/eviction 组合由 verifier 核；CopyOp 是基类，按 G2S 或 bulk S2G 选择具体 atom。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cutedsl/gdn-decode-pitfalls.md，65-81 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cutedsl/gdn-decode-pitfalls.md，82-101 行`。

<a id="h144"></a>

### gdn-decode-pitfalls · nvidia/blackwell-geforce/any/cutedsl

DLPack bridge 需传可信对齐；recast_tensor 只改 Numeric dtype；.cg 异步拷贝的 16 B 形式不能靠缩成 8 B 满足对齐。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cutedsl/gdn-decode-pitfalls.md，233-252 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cutedsl/gdn-decode-pitfalls.md，31-51 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cutedsl/gdn-decode-pitfalls.md，52-64 行`。

<a id="h150"></a>

### gdn-decode-pitfalls · nvidia/blackwell-geforce/any/cutedsl

原 streaming GDN 中每 CTA 的 V tile 加宽、跨 warp 拆 K、提高 L1 命中率各改变资源和重用；以同一输出和 wall clock 复核。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cutedsl/gdn-decode-pitfalls.md，120-140 行`。

<a id="h151"></a>

### gdn-decode-pitfalls · nvidia/blackwell-geforce/any/cutedsl

原手写 TMA mbarrier 核挂起。按初始化期望到达、expect_tx 字节、完成与翻转 phase 逐项重建。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cutedsl/gdn-decode-pitfalls.md，141-171 行`。

<a id="h154"></a>

### nvfp4-gemm-pitfalls · nvidia/blackwell-geforce/any/cutedsl

该历史 scale atom 的 512 B staging 中有效数据仅 64 B。是该 layout 的占用，重新排布须保持 MMA 的 scale lane 映射。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cutedsl/nvfp4-gemm-pitfalls.md，41-61 行`。

<a id="h163"></a>

### sm120-ncu-l1-hit-rate-shared-pollution · nvidia/blackwell-geforce/any/cutedsl

该 SM120 报告的 L1/TEX 总 sector 命中还含 shared 路径；判断 global/TMA 绕过 L1 应按空间拆分指标。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cutedsl/sm120-ncu-l1-hit-rate-shared-pollution.md，1-2 行`。

<a id="h301"></a>

### blackwell-cutedsl-sm100 · nvidia/blackwell/any/cutedsl

把 tile 的 load、MMA、TMEM drain 分到不同角色，满/空 stage 别混；可按同版 helper、atom、pipeline 的实际签名回查。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/ref-docs/cutedsl/blackwell-cutedsl-sm100.md，1-6 行`。

<a id="h302"></a>

### blackwell-gemm-low-precision · nvidia/blackwell/any/cutedsl

FP4 payload、scale 表示和物理 scale layout 分列。UE8M0/32 与 UE4M3/16 依 MMA kind 配对；用独立解包参考核结果。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/ref-docs/cutedsl/blackwell-gemm-low-precision.md，1-6 行`。

<a id="h303"></a>

### blackwell-gemm-tensor-memory · nvidia/blackwell/any/cutedsl

把 tile 的 load、MMA、TMEM drain 分到不同角色，满/空 stage 别混；可按同版 helper、atom、pipeline 的实际签名回查。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/ref-docs/cutedsl/blackwell-gemm-tensor-memory.md，1-6 行`。

<a id="h304"></a>

### blackwell-gemm-thread-block-cluster · nvidia/blackwell/any/cutedsl

两 CTA 组成配对组，同一 MMA group/资源释放需按两边 warp 的参与合同核；TMA 复制的去向另由 cluster mask 指定。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/ref-docs/cutedsl/blackwell-gemm-thread-block-cluster.md，1-6 行`。

<a id="h305"></a>

### blackwell-tcgen05-gemm-from-scratch · nvidia/blackwell/any/cutedsl

原 B200 教程分步比较单 tile、TMA、persistent/CLC 与流水；最终百分比属于作者的 problem shape 与库基线。双缓冲要核资源成本。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/ref-docs/cutedsl/blackwell-tcgen05-gemm-from-scratch.md，1-6 行`。

<a id="h306"></a>

### cute-cutlass-blackwell-tensor-core-programming · nvidia/blackwell/any/cutedsl

把 tile 的 load、MMA、TMEM drain 分到不同角色，满/空 stage 别混；可按同版 helper、atom、pipeline 的实际签名回查。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/ref-docs/cutedsl/cute-cutlass-blackwell-tensor-core-programming.md，1-6 行`。

<a id="h307"></a>

### cutedsl-blackwell-umma-pipeline-analysis · nvidia/blackwell/any/cutedsl

把 tile 的 load、MMA、TMEM drain 分到不同角色，满/空 stage 别混；可按同版 helper、atom、pipeline 的实际签名回查。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/ref-docs/cutedsl/cutedsl-blackwell-umma-pipeline-analysis.md，1-7 行`。

<a id="h308"></a>

### cutedsl-nvfp4-gemm-tutorial · nvidia/blackwell/any/cutedsl

FP4 payload、scale 表示和物理 scale layout 分列。UE8M0/32 与 UE4M3/16 依 MMA kind 配对；用独立解包参考核结果。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/ref-docs/cutedsl/cutedsl-nvfp4-gemm-tutorial.md，1-6 行`。

<a id="h309"></a>

### cutedsl-sm100-helper-api · nvidia/blackwell/any/cutedsl

把 tile 的 load、MMA、TMEM drain 分到不同角色，满/空 stage 别混；可按同版 helper、atom、pipeline 的实际签名回查。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/ref-docs/cutedsl/cutedsl-sm100-helper-api.md，1-25 行`。

<a id="h296"></a>

### colfax-blackwell-gemm-part1-basics · nvidia/blackwell/b200/cutedsl

原 B200 教程分步比较单 tile、TMA、persistent/CLC 与流水；最终百分比属于作者的 problem shape 与库基线。双缓冲要核资源成本。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/b200/ref-docs/cutedsl/colfax-blackwell-gemm-part1-basics.md，1-6 行`。

<a id="h297"></a>

### colfax-blackwell-gemm-part2-hardware-optimization · nvidia/blackwell/b200/cutedsl

原 B200 教程分步比较单 tile、TMA、persistent/CLC 与流水；最终百分比属于作者的 problem shape 与库基线。双缓冲要核资源成本。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/b200/ref-docs/cutedsl/colfax-blackwell-gemm-part2-hardware-optimization.md，1-6 行`。

<a id="h298"></a>

### colfax-blackwell-gemm-part3-85-percent-sota · nvidia/blackwell/b200/cutedsl

原 B200 教程分步比较单 tile、TMA、persistent/CLC 与流水；最终百分比属于作者的 problem shape 与库基线。双缓冲要核资源成本。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/b200/ref-docs/cutedsl/colfax-blackwell-gemm-part3-85-percent-sota.md，1-6 行`。

<a id="h299"></a>

### colfax-blackwell-gemm-part4-beyond-sota · nvidia/blackwell/b200/cutedsl

原 B200 教程分步比较单 tile、TMA、persistent/CLC 与流水；最终百分比属于作者的 problem shape 与库基线。双缓冲要核资源成本。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/b200/ref-docs/cutedsl/colfax-blackwell-gemm-part4-beyond-sota.md，1-6 行`。

<a id="h300"></a>

### mxfp8-b200-high-performance-memory-bound-kernel · nvidia/blackwell/b200/cutedsl

历史 B200 MXFP8 quant 的输出含 payload 和 scale，重排后的写流量与读带宽必须同窗口比较。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/b200/ref-docs/cutedsl/mxfp8-b200-high-performance-memory-bound-kernel.md，1-6 行`。

<a id="h356"></a>

### cutedsl-pipeline-patterns · nvidia/generic/any/cutedsl

把 tile 的 load、MMA、TMEM drain 分到不同角色，满/空 stage 别混；可按同版 helper、atom、pipeline 的实际签名回查。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/cutedsl-pipeline-patterns.md，1-2 行`。

<a id="h357"></a>

### cutedsl-programming-model · nvidia/generic/any/cutedsl

把 tile 的 load、MMA、TMEM drain 分到不同角色，满/空 stage 别混；可按同版 helper、atom、pipeline 的实际签名回查。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/cutedsl-programming-model.md，1-2 行`。

<a id="h358"></a>

### cutlass-3x-architecture · nvidia/generic/any/cutedsl

从 atom、tiled operation、collective 到 kernel 逐级核类型与 tile。CuTe layout 的 shape/stride 将逻辑坐标映到数据位置。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/cutlass-3x-architecture.md，1-4 行`。

<a id="h360"></a>

### cutlass-conv-implicit-gemm · nvidia/generic/any/cutedsl

implicit GEMM 卷积由 iterator 将输出位置、filter 位置映到输入坐标；stride/padding/dilation 与 fprop/dgrad/wgrad 决定映射。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/cutlass-conv-implicit-gemm.md，1-4 行`。

<a id="h361"></a>

### cutlass-cute-fundamentals · nvidia/generic/any/cutedsl

从 atom、tiled operation、collective 到 kernel 逐级核类型与 tile。CuTe layout 的 shape/stride 将逻辑坐标映到数据位置。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/cutlass-cute-fundamentals.md，1-2 行`。

<a id="h364"></a>

### cutlass-gemm-optimization · nvidia/generic/any/cutedsl

从 atom、tiled operation、collective 到 kernel 逐级核类型与 tile。CuTe layout 的 shape/stride 将逻辑坐标映到数据位置。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/cutlass-gemm-optimization.md，1-2 行`。

<a id="h365"></a>

### cutlass-quantization-block-scaled · nvidia/generic/any/cutedsl

FP4 payload、scale 表示和物理 scale layout 分列。UE8M0/32 与 UE4M3/16 依 MMA kind 配对；用独立解包参考核结果。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/cutlass-quantization-block-scaled.md，1-4 行`。

<a id="h367"></a>

### nvidia-cutedsl-arch-primitives · nvidia/generic/any/cutedsl

把 tile 的 load、MMA、TMEM drain 分到不同角色，满/空 stage 别混；可按同版 helper、atom、pipeline 的实际签名回查。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/nvidia-cutedsl-arch-primitives.md，1-2 行`。

<a id="h370"></a>

### quack-reduction-kernels · nvidia/generic/any/cutedsl

行规约按 lane/warp/block 分层合并，行长、连续维与最后一次 store 决定加载宽度和 shared 临时空间。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/quack-reduction-kernels.md，1-10 行`。

<a id="h376"></a>

### hopper-cutedsl-sm90 · nvidia/hopper/any/cutedsl

SM90 中可由不同 warpgroup 负责 TMA 与 WGMMA，交接依赖 mbarrier 与组等待。与 SM100 的单发起者 MMA 分开。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/hopper/ref-docs/cutedsl/hopper-cutedsl-sm90.md，1-2 行`。

[返回布局、向量化与地址 专题](historical-techniques.md#memory) · [GPU Wiki 目录](../../README.md)
