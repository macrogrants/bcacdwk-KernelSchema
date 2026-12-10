# E80005　mma、wgmma、tcgen05 的寄存器与描述符

warp mma.sync 以寄存器 tuple 传 A/B/C/D，shape、row/col、乘数类型、累计类型共同固定每个 tuple 的宽度。Hopper wgmma.mma_async 改为 warpgroup，SS/RS 的 A 来源不同；Blackwell tcgen05 的 D 可落 TMEM，A/B 用相应描述符/地址，另有 idesc。

适用条件为 PTX，SM70–SM103/SM120 实现分别查；目标与 dtype 完整形态。

<a id="contract"></a>

## 输入和验证

稀疏 mma.sp/scaled 还增加 metadata 或 scale，先确认对该 shape 的编码与 lane 归属。用只有一个 (m,k) 和 (k,n) 非零的矩阵检查输出落点，再查静态代码是否选了预想的指令。

<a id="mma"></a>

## 同为 m16n8k16，哪一段表示精度，哪个参与者必须一致

warp 的 mma.sync.aligned 先在 mMnNkK 中给出一条指令的逻辑 M/N/K；接下来的 row/col 是 A 和 B 的解释。常见四个类型字段依次是 D、A、B、C。以 mma.sync.aligned.m16n8k16.row.col.f32.f16.f16.f32 为例，一个 warp 协作按 16×8×16 用 FP16 A/B、FP32 累加和输出；不能把整 CTA 与单条 K 混算。对 .sp 形式还要匹配稀疏元数据及该指令的支持类型。实际 CuTe SM80 例的 C、D 各四个 float 可从 lane 数独立算出。[SM80 warp atom 的四个 FP32 寄存器](../cute-cpp/E60005-hopper-gmma-operands.md#warp-control)

<a id="wgmma"></a>

## 看到 wgmma.mma_async 后怎样选累加分片和等待

Hopper 的这组形状写为 `m64nNkK`，由 4 个 warp（128 线程）共同发射。常见 `wgmma.mma_async[.sp].sync.aligned.<shape>.<D>.<A>.<B>[.satfinite]` 中，`.sp` 需要稀疏元数据，`.satfinite` 为受支持整数变体的饱和选项。`N` 决定每 lane 的累加器寄存器数，`K` 取决于 A/B 类型与稠密性。仅看指令名无法区分 A 来自 shared descriptor 还是寄存器，须核对实际操作数；消费累加器前必须完成同 warpgroup 的 commit/wait。PTX 中出现该指令不代表它已在目标 B300 上运行。[按 N 和精度求每 lane 的 C 寄存器数](../cute-cpp/E60005-hopper-gmma-operands.md#accumulator)

<a id="detail-4"></a>

## WMMA 与显式 mma.sync 的 fragment 能直接互传吗

不能。WMMA 通过协同 load/mma/store 封装 fragment，其 lane 内排布不应作为跨架构 ABI；显式 `mma.sync` 则要求按精确 shape、layout 和类型提供 D/A/B/C 寄存器组（例如 `m16n8k8` 与 INT8 的 `m8n8k16` 是不同形状，不能混用分片布局）。4-bit 与 1-bit 变体另须核对允许架构及 A/B 布局。

<a id="detail-5"></a>

## m16n8k16 的 FP32 累加器每个 32 位寄存器含几个值

32 个 lane 共有 16×8=128 个 FP32，故每 lane 4 个 FP32 寄存器，每个放 1 个 FP32。A 的 4 个 b32 可各装两个 f16，B 有 2 个 b32。FP16/BF16 的 k16、TF32 的 k8、FP64 的 m8n8k4 与 INT8/FP8 k32 要分别读；FP8 的 e4m3/e5m2 可以按已支持混合组合。不能把 FP16 的 lane 图直接套到 FP8 或声称单寄存器装两个 f32。

<a id="detail-6"></a>

## WGMMA 的返回寄存器和 group wait 怎样配对

四个 warp 统一参与同一异步指令，SS A/B 是 SMEM 描述，RS 的 A 来自寄存器。64×128 的 FP32 输出为 8192 个数，128 个线程平均各 64 个寄存器。适用的 m64nNk16 形状按 N 的步进和 dtype 核；warpgroup fence 处理累加器访问序，commit_group 建组，wait_group N 留不超过 N 个较新未完成组。TMA 输入要在 MMA 前达到自己的完成条件。

<a id="sm120-ptx-fp4-scale-c"></a>

## 怎样分辨 scale 行选错与 C fragment 槽写错

按 FlashInfer `layout_128x4` 的实际映射核对（而非假设普通 row-major）：每逻辑 scale 行 `r` 的物理位置在行 `4r`。单 lane 的四个累加槽依次对应 `(m0,n0)`、`(m0,n1)`、`(m8,n0)`、`(m8,n1)`，奇偶列错位应先核 C 的 store 映射。构造小矩阵参考时，从同一份量化 payload 与 scale 反量化后算 `A×Bᵀ` 并逐元素比较，不要只拿另一后端的 tiny shape 当参考。

<a id="enum-operands"></a>

## 包装器接受的操作数枚举

按 [具名 wrapper、参数与允许值](E80005-wrapper-enums.tsv) 同时匹配函数名和 argument。只有该特化接受的值才可代入；例如目的空间、CTA group、kind 或 scope 是各自独立的约束。这里的 C++ 枚举集合不代替对应目标 ptxas 对整条指令的检查。

## 相关条目

[warp MMA 的输入和累加寄存器](../cute-cpp/E60004-warp-mma-register-fragments.md) · [Blackwell MMA 的 tile 和数据来源](../cute-cpp/E60006-blackwell-mma-shapes-and-source.md)
