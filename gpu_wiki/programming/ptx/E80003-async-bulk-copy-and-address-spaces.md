# E80003　cp.async、TMA 与向量访存操作数

cp.async.cg.shared.global 将 global 的数据送到 shared，方向、缓存修饰、地址空间和拷贝字节由具体指令决定；16 B 的变体需满足相应对齐。group commit/wait 建立该批异步拷贝完成条件，跨线程消费再按参与范围同步。

适用条件为 PTX，按 PTX ISA、目标、address space、字节单位与方向。

<a id="contract"></a>

## 输入和验证

TMA tensor load 还需合法 tensormap、坐标、shared 目的与 mbarrier 完成字节。反向 TMA store 用 bulk group 完成协议。ldmatrix/stmatrix 使用特定 lane 集合提供行地址与 fragment，不能把普通 global 指针直接当 shared 地址。

<a id="memory"></a>

## 缓存提示 128B 是否表示每个 lane 读了 128 个字节

读写首先看状态空间：global、shared 或其 cluster/CTA 子空间、local、const、param 均有不同的地址来源。末尾 b/s/u/f 加位宽给数据表示；v2/v4 等向量修饰表示每个操作数包含多个元素。例如 ld.global.v4.u32 的每条活动 lane 读取 4×4=16 B，一个满 warp 的逻辑载荷是 512 B。实际经过的 sectors 和 DRAM 字节还取决于地址、掩码、对齐和 cache。L2::128B/64B/256B 是缓存预取提示，不是向量宽度；.ca/.cg 等缓存操作、L1 eviction 选项也不产生线程同步。volatile、relaxed/acquire 或 release 的可见性与 .cta/.cluster/.gpu/.sys 范围须各自满足。[float4 的尾块、载荷和地址检查](../cuda-cpp/E50013-aligned-vector-io-and-tails.md#contract)

<a id="matrix-copy"></a>

## ldmatrix 的 x 数与每个 lane 的普通 vector load 有何不同

ldmatrix 是 warp 对 shared 矩阵片段的集体装载。m8n8 等字段是矩阵形状，x1/x2/x4 是一条指令处理的矩阵数，.trans 改变分片排布。不能把 x4 直接解释成每个 lane 的四个相邻标量。反向的 stmatrix 也要与实际 warp 参与、shared 地址、元素位宽及其 .trans 映射匹配。用目标 MMA 前先让 thread/value 分区与所选加载 atom 保持一致。

<a id="async"></a>

## 同样从 global 读，谁的完成可以解锁消费者

- **普通 `cp.async`：** 传输字节由指令操作数指定。发起线程通过 `commit_group`/`wait_group` 跟踪已提交拷贝组，`mbarrier.arrive` 变体则把普通到达或预留到达关联到此前拷贝。
- **`cp.async.bulk` 与 TMA：** 完成协议随搬运方向切换——global→shared 的 `complete_tx::bytes` 向指定 `mbarrier` 记账完成字节，shared→global 的 `bulk_group` 由发起线程提交并等待。`tensorMap` 定义多维布局，multicast 掩码指定目的 CTA，`gather4`/`scatter4` 改变逻辑行访问。

不要用普通 `cp.async` 的 `wait_group` 等 TMA 的 `mbarrier`，也不要从 `.L2::128B` 预取提示推断实际拷贝字节。[同一 paged decode 的 cp.async 与 TMA 完成信号](../cute-dsl/E70003-async-copy-and-pipeline-completion.md#ordinary-async)

当源与目的地均为 multicast VA，可分别映到归约载入与对全组写入。[FP16/BF16 的操作数与 SM80/90/103 目标守卫](E80004-barriers-fences-and-memory-orders.md#multimem-code-and-address)

<a id="atomics"></a>

## 只有目标值需要原子更新时，是否要把历史值送回寄存器

atom 读改写并返回原值，可用于后续分配/决策。red 执行相应归约而无相同的旧值返回。操作（add/min/max/and/or/xor 等）还需与元素类型、状态空间和作用域相容；相同数值操作在 CTA 内共享位置和多个 CTA 共用的 global 地址上有不同的争用者。不要用静态 opcode 数量替动态冲突率。

<a id="conversion"></a>

## 怎样从 cvt 辨认是数值转换还是搬运原比特

普通 `cvt` 的类型顺序为“目的在前、源在后”；`rn`/`rz`/`rp`/`rm` 对应最近偶数、向零、向正无穷、向负无穷舍入，`.satfinite`、packed `x2`/`x4` 与随机舍入各有额外类型或操作数限制。单纯位型重解释（bitcast）不做数值转换——例如两个 FP4 按 nibble 打包进 1 byte，不能以“目标寄存器也是 32 位”跳过解码。具体修饰符是否支持，按目标和 `ptxas` 版本实测汇编确认（见 [E80002](E80002-target-and-assembler-matrix.md)）。[窄化舍入的中点对照](../cuda-cpp/E50021-half-conversion-and-rounding.md)

对有序的 `cvt.rn.satfinite.e2m1x2.f32 dst,a,b`，a 占高四位、b 占低四位。给逻辑数组 `[first=1,second=−3]`，E2M1 的两项编码分别为 0x2、0xD。CUTLASS `e8ecfad7` 的成对转换绑定 %1=first、%2=second，指令写 `dst,%2,%1`，得到 **0xD2**；直接给 PTX 文本 `dst,1,−3` 则为 **0x2D**。CUDA 13.1 的 float2 宿主转换以两种顺序实际得到这两个字节。

本地 `pack_logical_pair` 从地址 src 和 src+4 读取 first、second，以 `dst,second,first` 转换。在 `sm_103a`、CUDA 13.1.115 的该函数中，0x30、0x40 的 LDG 分别把 first 放进 R0、second 放进 R7；0x60 的 `F2FP.SATFINITE.E2M1.F32.PACK_AB_MERGE_C R7,R7,R0,RZ` 以 R7、R0 为有序数值源，0x70 从 R7 写一个 byte。寄存器编号与相对 PC 都属于这个静态对象。设备上的随机舍入或吞吐需要自己的执行输入和计时。[完整转换模块与重组命令](../../examples/disassembly/README.md#fp4) · [B300 的编码、打包与测量](../../microbench/nvidia/b300/arithmetic/E20014-packed-conversion-rounding-and-control.md#nibble-operand-order)

<a id="detail-7"></a>

## 结构化稀疏与 ldmatrix 提供的分别是什么

2:4 的 sparse MMA 由压缩的非零值加 metadata 恢复位置，运行前需按 dtype/metadata 布局预处理；NVFP4 的成对稀疏形式须核对应明确指令。稀疏理论峰值按稠密等价工作量表述，不能保证实机两倍。ldmatrix 把 shared 矩阵片送往 warp 的目标寄存器，x1/x2/x4、trans 和元素打包改变每 lane 的解释；它不完成数值矩阵乘。

<a id="sm120-ptx-fp4-lanes"></a>

## SM120 上这个 FP4 warp atom 如何打包 A/B

最小例使用 32 线程的 m16n8k64，A/B/SF 与 accumulator 都由普通寄存器承载。这不同于 SM100 的 tcgen05/TMEM。每 lane 的 A 为 32 个 FP4 按 nibble 顺序放进 4 个 uint32，B 为 16 个放进 2 个；每个 uint32 的八个 4-bit 值依序左移 4k，不是把各位拆成八个 bitplane。

<a id="sm120-ptx-fp4-layout"></a>

## 给 lane t 怎样手算 A、B、SF 的坐标

取 `g = t % 4`、`r = t // 4`。A 的 `row = r + 8*v1`、`k = 8*g + v0 + 32*v2`（`v0 = 0…7`，`v1, v2 ∈ {0, 1}`）；B 的 `row = r`、`k = 8*g + v0 + 32*v1`（`v0 = 0…7`，`v1 ∈ {0, 1}`）。SFA 逻辑行取 `r + (t % 2) × 8`，SFB 逻辑行取 `r`，经 `layout_128x4` 映到逻辑行号 4 倍的物理行，再把 4 个 uint8 打包进 1 个 uint32。例如 `t = 5` 时 `g = 1, r = 1`，初始 A/B 均取 `k = 8`，SFA 物理 `row = 36`，SFB 为 `4`。

<a id="sm120-ptx-fp4-accept"></a>

## 怎样证明 inline atom 与完整 kernel 各自正确

先在真实目标验证 atom 的编译与访问，再隔离 A/B nibble、scale 的物理坐标、四个 C store 位置。将结果与显式反量化参考及相同输入的库实现比较。单 atom 通过不证明 persistent 多 stage 的吞吐；另一次 4096³ 的 71% CUTLASS 结果属于后续完整 v43，不归给基本 atom。

<a id="tensormap-replace"></a>

## TMEM 与第五代矩阵指令

先分清 D 的 TMEM 地址、A 的 shared descriptor 或 TMEM 地址、B descriptor、idesc 及可选 scale/mask。group::2 和 group::1 不是同一参与合同。读回时核 pack 与寄存器数组长度。单独调整 C++ 参数类型即可改变所需的 PTX 形式。

<a id="detail-12"></a>

| CCCL 包装族 | 签名选择/完成条件 | 这版实际记录的 ISA 与目标 gate |
| --- | --- | --- |
| `tcgen05_alloc` | 对整个参与 warp 分配或归还 TMEM 列；group::2 的两侧参与要求见 PTX issue-granularity | ISA 8.6；sm_100a、sm_100f、sm_103a、sm_103f、sm_110a、sm_110f |
| `tcgen05_commit` | 让 barrier 跟踪同发起线程、同 CTA group 的先前支持的 tcgen 异步操作 | ISA 8.6；sm_100a、sm_100f、sm_103a、sm_103f、sm_110a、sm_110f |
| `tcgen05_cp` | 把 shared 描述符指定的数据按特定 shape/投影方式异步复制到 TMEM | ISA 8.6；sm_100a、sm_100f、sm_103a、sm_103f、sm_110a、sm_110f |
| `tcgen05_fence` | before/after_thread_sync 配合实际线程同步，建立 tcgen 与线程间的顺序 | ISA 8.6；sm_100a、sm_100f、sm_103a、sm_103f、sm_110a、sm_110f |
| `tcgen05_ld` | 从 TMEM 指定 datapath/列映射读寄存器，shape、重复数及 pack 改变结果寄存器数量。 例如示例族 16x32bx2 的 x4.pack::16b 采用四项 B32 输出数组，还要传 TMEM 地址和立即数 half-split 偏移 | 8.6：`tcgen05.ld.sync.aligned.16x64b.x1.b32` 对应 sm_100a、sm_100f、sm_103a、sm_103f、sm_110a、sm_110f；8.8：`tcgen05.ld.red.sync.aligned.32x32b.x2.u32.min` 对应 sm_103a、sm_103f、sm_110a、sm_110f |
| `tcgen05_mma` | CTA group、kind、A 的 shared/TMEM 表示、scale 与 collector 共同选择 MMA overload；D 在 TMEM。 A 类型为 64 位 descriptor 的 SS 和以 32 位 TMEM 地址供 A 的 TS 不能互换；以实际 kind、idesc、是否 blockscale 和 enable-input-D 选签名 | 8.6：`tcgen05.mma.cta_group::1.kind::f16` 对应 sm_100a、sm_100f、sm_103a、sm_103f；8.6：`tcgen05.mma.cta_group::1.kind::f16` 对应 sm_100a、sm_100f、sm_103a、sm_103f、sm_110a、sm_110f；8.6：`tcgen05.mma.cta_group::1.kind::mxf8f6f4.block_scale.scale_vec::1X` 对应 sm_100a、sm_103a、sm_110a；8.8：`tcgen05.mma.cta_group::1.kind::mxf4nvf4.block_scale.block16` 对应 sm_100a、sm_100f、sm_103a、sm_103f、sm_110a、sm_110f |
| `tcgen05_mma_ws` | warp-specialized MMA 的 B collector 选择 b0…b3 并跟踪其生命周期，采用本指令族的 group/kind 限制。 同一 collector 的 fill/use/lastuse 含义不同。修改 CTA group 或添加 .ashift 前应先重查该族的语法及构建负控 | ISA 8.6；sm_100a、sm_100f、sm_103a、sm_103f、sm_110a、sm_110f |
| `tcgen05_shift` | 独立移动 TMEM 数据行，按方向和 group 操作；不同于嵌入 MMA 的 .ashift | ISA 8.6；sm_100a、sm_103a、sm_110a |
| `tcgen05_st` | 从寄存器写入 TMEM，按 shape 和 unpack/重复数分配输入寄存器 | ISA 8.6；sm_100a、sm_100f、sm_103a、sm_103f、sm_110a、sm_110f |
| `tcgen05_wait` | wait::ld 或 wait::st 等特定 TMEM 读/写的完成，再使用寄存器或重用位置 | ISA 8.6；sm_100a、sm_100f、sm_103a、sm_103f、sm_110a、sm_110f |

<a id="detail-13"></a>

## TMA 的 rank 怎样确定坐标数，stmatrix 与 ldmatrix 各要求什么目标

TMA 按 tensor map 的 rank 提供坐标。描述符编码全局地址、维度、stride、box、swizzle、interleave 和越界模式，multicast 还需 cluster 及目的 CTA 掩码。

对 shared 中的 8×8 矩阵、16 位元素，`ldmatrix` 把矩阵片段读入 warp 寄存器，`stmatrix` 从寄存器写回 shared。下表用 PTX ISA 8.8、ptxas 13.1.115，各组同时设置模块 `.target` 与 `ptxas -arch`，再以 `cuobjdump --dump-sass` 检查实际生成的 opcode。四种形式都使用 `.sync.aligned`，均未加 `.trans`。

| PTX 形态 | sm_75 与 sm_80 | sm_90、sm_90a、sm_100a、sm_103a、sm_120a | 通过时的 SASS |
| --- | --- | --- | --- |
| `ldmatrix.sync.aligned.m8n8.x1.shared.b16` | 接受 | 接受 | `LDSM.16.M88` |
| `ldmatrix.sync.aligned.m8n8.x4.shared.b16` | 接受 | 接受 | `LDSM.16.M88.4` |
| `stmatrix.sync.aligned.m8n8.x1.shared.b16` | 拒绝，要求 sm_90 或更高 | 接受 | `STSM.16.M88` |
| `stmatrix.sync.aligned.m8n8.x4.shared.b16` | 拒绝，要求 sm_90 或更高 | 接受 | `STSM.16.M88.4` |

x1 需要每 lane 一个 32 位片段字，x4 有四个。组装 x1 时，load 的操作数顺序为 `{%r1}, [%addr]`，store 为 `[%addr], {%r1}`。这些结果覆盖表内四种静态指令，实际使用还需保证 warp 统一参与、行地址映射与对齐。

<a id="enum-operands"></a>

## 包装器接受的操作数枚举

按 [具名 wrapper、参数与允许值](E80003-wrapper-enums.tsv) 同时匹配函数名和 argument。只有该特化接受的值才可代入；例如目的空间、CTA group、kind 或 scope 是各自独立的约束。这里的 C++ 枚举集合不代替对应目标 ptxas 对整条指令的检查。

## 相关条目

[mbarrier、fence、atom 和 cluster 同步](E80004-barriers-fences-and-memory-orders.md) · [CuTe DSL 的 copy 参与者和完成协议](../cute-dsl/E70003-async-copy-and-pipeline-completion.md)
