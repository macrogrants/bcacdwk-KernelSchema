# E90003　SASS 类别、估算吞吐与物理分母

B300 模型字段族 `throughput_tflops_per_precision` 中，FP16→FP32 为 2291，另一整卡模型的 BF16 默认值为 2290.0；两种 FP4 为 4582 与 9164，FP64 via DMMA 为 1.1，INT8→INT32 标量缺失。该字段族各单项的 `unit` 字段为空；两种 FP4 有独立的 TFLOPS 推导对照，不可把模型数值当作具体 kernel 的实测。

适用条件为 SASS，明确具名芯片、模型字段族、交叉证据和 workload；空值保留。

<a id="contract"></a>

## 输入和验证

4582 对应 `.kind::f8f6f4` 的 dense E2M1 K32 路径，9164 对应 `.kind::mxf4.block_scale.block32` 的 K64 路径。选用模型值前，先核 dtype、指令 kind、每指令 FLOP、参与 SM 数与时钟。该 `tcgen05` 模型的 INT8 字段为空；若查 warp 级 `mma.sync`，另有 B300 整卡 event 与独立逐 SM 计数实测。[S8×S8→S32 的真实计时窗](../../microbench/nvidia/b300/tensor/E20031-warp-matrix-instructions-and-fragment-loads.md#dense-s8-warp)

<a id="opcode-model"></a>

## 操作类、回退周期与实测如何区分

CUDA Binary Utilities 13.1.1 表 8 的章节指定 CC 10.0/12.0。要确认 CC 10.3 的确切后缀，应读同目标反汇编。

<a id="detail-3"></a>

## FMA、向量 load、shfl 和预取在 SASS 中各怎样辨认

`a*b+c` 是否融合为 FMA 取决于类型、收缩/舍入选项与数据依赖。向量访存可减少每 lane 指令数，但实际 sector 数与合并程度仍取决于 warp 地址分布（历史 H200/B200“带宽利用率提高 21–25%”未附独立测窗，不可直接套用）。`SHFL` 使用寄存器值与参与 mask；`EX2`/`RCP` 等特殊函数常落到 `MUFU`，精度需对照 PTX 修饰符。shared transpose 的 padding 针对 bank 冲突；global prefetch 只是缓存提示，不返回值也不建立后继数据依赖。

<a id="detail-4"></a>

## 用 0x0123 如何反转 64 位网络字节序

先 mov.b64 拆成 lo/hi，对每个 32 位半部按四个 selector nibble 倒序，再交换二者重新拼 64 位。对 0x0123456789abcdef 应得 0xefcdab8967452301。prmt 的 ISA 语义不保证在某个目标上的单周期延迟，已是大端数据时执行同样转换会再次翻转。

<a id="redux"></a>

## 跨卡 opcode 的整数与浮点归约

SM90 的 warp 整数 AND/OR/XOR/SUM/MIN/MAX 可落 REDUX，SM100+ 整数 max/min 也可见 CREDUX。B300 的 redux.sync.max.f32 在 generic sm_103 被拒，具体支持要看 family/specific 目标、工具版和同一模块；H100 的整数 REDUX.MAX.S32 是另一目标。指令拼写、依赖链 latency 与每周期 warp 指令数须分别计量。

<a id="model-fields"></a>

## 模型输入、单位与边界

例如 M128/N128/K64 的 block-scale 模型项为 64.0 cyc/MMA，scale 占 4 个 TMEM 列，读 scale 与读 accumulator 争用的模型标志为 false。它们分别度量 issue 周期、存储列和模型开关。[按指令或字段查模型值](E90003-instruction-model.tsv) 保留吞吐、关联指令、资源、标志与已知缺项。模型的 stall 分类与 NCU 的动态采样应按各自分母解释。

## 相关条目

[mma、wgmma、tcgen05 的寄存器与描述符](../ptx/E80005-matrix-mma-fragments-and-descriptors.md) · [PTX 数值、位操作与 warp 集合指令](../ptx/E80006-vector-conversion-and-warp-votes.md) · [E10001 b300-hardware-specifications](../../hardware/nvidia/E10001-b300-hardware-specifications.md) · [E20003 tcgen05-mma-issue-and-completion](../../microbench/nvidia/b300/tensor/E20003-tcgen05-mma-issue-and-completion.md)
