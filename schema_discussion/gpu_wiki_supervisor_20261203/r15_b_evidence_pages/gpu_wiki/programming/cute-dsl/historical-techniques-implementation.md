# 实现选择 · 按原工作负载查旧卡经验

旧稿是原作者的历史观察。按下面每条的卡、前端、形状和实现条件选用；改目标后须重做相同的输出或计时检验。仅供有权访问固定历史树的读者，原图、原稿与私有材料留原处。

<a id="h114"></a>

### cute-442-vendor-flash-attn-pitfalls · nvidia/blackwell-geforce/any/cutedsl

SM120 项目的 vendored flash_attn.cute 调用私有 CuTe API。旧 cutlass-dsl 4.4.2 上导入失败，依赖必须与 vendored revision 配对。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cutedsl/cute-442-vendor-flash-attn-pitfalls.md，1-2 行`。

<a id="h128"></a>

### gdn-chunk-fwd-pitfalls · nvidia/blackwell-geforce/any/cutedsl

GDN 验收含重算 preprocess 和 final state。仅输出正确、复用预处理缓存或只胜 fast-path 基线的记录不能通过完整合同。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cutedsl/gdn-chunk-fwd-pitfalls.md，526-539 行`。

<a id="h135"></a>

### gdn-chunk-fwd-pitfalls · nvidia/blackwell-geforce/any/cutedsl

原 cute.compile warm callable 的 Constexpr 已内嵌。调用端只传运行时张量/标量，避免后续实参错位。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cutedsl/gdn-chunk-fwd-pitfalls.md，91-113 行`。

<a id="h139"></a>

### gdn-chunk-fwd-pitfalls · nvidia/blackwell-geforce/any/cutedsl

原 fusion 需要 acc_qS 穿过 Neumann solve。寄存器保留这组值可去掉中间 GMEM 往返。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cutedsl/gdn-chunk-fwd-pitfalls.md，189-207 行`。

<a id="h136"></a>

### gdn-chunk-fwd-pitfalls · nvidia/blackwell-geforce/any/cutedsl

只把逻辑搬到 @cute.jit helper 没有缩短 live range；v 外层循环使 ptxas 提前载入 32+32 个量，长寿命迭代器还可引发 spill。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cutedsl/gdn-chunk-fwd-pitfalls.md，114-131 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cutedsl/gdn-chunk-fwd-pitfalls.md，132-164 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cutedsl/gdn-chunk-fwd-pitfalls.md，165-188 行`。

<a id="h124"></a>

### gdn-chunk-fwd-pitfalls · nvidia/blackwell-geforce/any/cutedsl

用共享 FP32 state MMA 或 pair-V 减少部分 FFMA 并未改善该题总时长；后者在约 198 regs/thread 时压低驻留。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cutedsl/gdn-chunk-fwd-pitfalls.md，474-490 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cutedsl/gdn-chunk-fwd-pitfalls.md，491-507 行`。

<a id="h142"></a>

### gdn-decode-pitfalls · nvidia/blackwell-geforce/any/cutedsl

get_value 的 MLIR 入口要求 coordinate、component 和底层 raw_value。数值 wrapper 自身不能直接替代 raw Value。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cutedsl/gdn-decode-pitfalls.md，193-216 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cutedsl/gdn-decode-pitfalls.md，172-192 行`。

<a id="h141"></a>

### gdn-decode-pitfalls · nvidia/blackwell-geforce/any/cutedsl

原 RTX PRO 5000 / SM120 的 attention 快路不可借用 SM100 的 TMEM/tcgen05 选择；须核实际 backend 的 SM120 dispatch 与头维支持。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cutedsl/gdn-decode-pitfalls.md，12-30 行`。

<a id="h158"></a>

### sm120-flash-attn-vllm-no-fast-path · nvidia/blackwell-geforce/any/cutedsl

原 RTX PRO 5000 / SM120 的 attention 快路不可借用 SM100 的 TMEM/tcgen05 选择；须核实际 backend 的 SM120 dispatch 与头维支持。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cutedsl/sm120-flash-attn-vllm-no-fast-path.md，1-2 行`。

<a id="h164"></a>

### sm120-tma-warp-spec-pitfalls · nvidia/blackwell-geforce/any/cutedsl

4.4.2 现场 @cute.struct 注解需实际 DSL type；host class、迟求值注解与动态 ceil_div 的常量形参分别走不同前端路径。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cutedsl/sm120-tma-warp-spec-pitfalls.md，9-33 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cutedsl/sm120-tma-warp-spec-pitfalls.md，34-60 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cutedsl/sm120-tma-warp-spec-pitfalls.md，107-136 行`。

<a id="h168"></a>

### sm120-tma-warp-spec-pitfalls · nvidia/blackwell-geforce/any/cutedsl

原 cute.compile warm callable 的 Constexpr 已内嵌。调用端只传运行时张量/标量，避免后续实参错位。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cutedsl/sm120-tma-warp-spec-pitfalls.md，137-170 行`。

<a id="h354"></a>

### cutedsl-gemm-allreduce-fusion · nvidia/generic/any/cutedsl

融合 GEMM/AllReduce 时需在跨设备消费每个输出片段前保证其完成与对等可见。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/cutedsl-gemm-allreduce-fusion.md，1-7 行`。

<a id="h355"></a>

### cutedsl-inline-ptx-patterns · nvidia/generic/any/cutedsl

DSL inline PTX 要声明结果/输入寄存器约束与副作用，并在编译出的 PTX 和同模块机器码核形态。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/cutedsl-inline-ptx-patterns.md，1-9 行`。

<a id="h359"></a>

### cutlass-4.0-python-support · nvidia/generic/any/cutedsl

toolkit、CUTLASS release、PTX ISA 与目标 arch 各有独立门禁；编译/运行以对应版本同一模块为准。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/cutlass-4.0-python-support.md，1-6 行`。

<a id="h363"></a>

### cutlass-fmha-mla · nvidia/generic/any/cutedsl

MLA decode 与 FMHA prefill 在 KV 表示、heads 和调度上不同，按实际 operator 入口选择。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/cutlass-fmha-mla.md，1-4 行`。

<a id="h366"></a>

### cutlass-tile-scheduling · nvidia/generic/any/cutedsl

固定 grid 的 persistent worker 可循环领 tile；静态步进和 CLC 动态取消/领取的终止条件不同。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/cutlass-tile-scheduling.md，1-4 行`。

[返回实现选择 专题](historical-techniques.md#implementation) · [GPU Wiki 目录](../../README.md)
