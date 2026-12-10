# SM103 的 PTX 操作数与实编目标

H5 编排读稿。内部合同与 ATH 正式接口材料沿用原受众。

<a id="build-target"></a>

## generic、f、a 的结果怎样同时读

PTX ISA 8.8、9.1、9.2、9.3 的 matrix shape Target ISA Note 将 K96 指到 sm_103a。另把同一完整例 89 用 13.1.115 编成 103f、103a，各有两个完整 specialization，generic 103 的 16 处 MMA 拒绝。文法说明、编译器实际接受、库门禁与真实输出各留一列。R8 的 4 版 assembler 矩阵检验 160 个形式×版本的三个目标，314 成功、166 拒绝；查某格时必须还原同版操作数。

例 89 的同一 nvcc 输入、PTX、版本与分目标后端结果。[从实例 89 找到可反汇编的 kernel](../cute-cpp/b300-blockscaled-gemm-layout.md#example-89)

同 target、cubin SHA、完整 specialization 内的 PTX/SASS。[按完整函数和 cubin 核相对偏移](../sass/b300-blockscaled-mma.md#same-cubin)

<a id="operands"></a>

## 怎样读确切操作数和同步约束

SS 取 SMEM A/B 描述符，TS 的 A 改为 TMEM 地址。warp mma.sync 的 s8 或整数变体和 tcgen05 的 kind 需查各自表行。旧示意的裸 .multicast 被拒；.multicast::cluster 配相符 16-bit mask 可汇编。旧 cvt.rn.f16x2.e2m1x2 给 8-bit 源可编、16-bit 源被拒。程序中出现拼写仅支持定位。

<a id="scale-vector"></a>

## 单次 K96 消耗多少个 scale

按同条矩阵形状与 block size 计算。K96 的 block32 取 M×3 与 3×N 的两侧 scale；block16 改为 M×6 与 6×N。mainloop tile K768 与 problem K 分别记在实现和输入行。

<a id="two-cta-lifecycle"></a>

## 释放 TMEM 要等到什么时候

规范要求双 CTA 两侧各一整 warp 参与，分配列数在 [32,512] 且为二次幂，两侧在释放前完成使用与 cluster 同步。ATH 的 E7 在其配置里 leader 申请并释放后续 ::1 为 5/5，申请未释放则为 0/5，换进程后恢复。每侧实际申请地址与时序仍缺。relinquish 管后续申请权，单独调用不能当数据已释放。

<a id="ashift"></a>

## 融合 .ashift 与独立 shift 怎样区分

先写清 TS 或 SS、A 空间、B collector、kind、.ws 与 discard/lastuse，再跑对应 assembler。把 use/fill、SS 或 .ws 拼到同一形式有实际拒绝。独立 tcgen05.shift...down 另有形参。ATH M034/M035/M105 的原判词还缺两份原 probe 的逐字实参与原工具小版本。

<a id="f8f6f4-accumulator"></a>

## 同一静态 opcode 能确定舍入吗

非 blockscaled E4M3/E4M3 的 D 从 F16 改为 F32，descriptor bits 4–5 改变；两个对象的 UTCQMMA 拼写仍同。检查 TMEM 读回时还需读 LDTM 或 PACK16BIT。人工 oracle 先得到 2048，再逐 issue 加 1 共 32 次，两种假设可给出 2048 或 2080；尚缺四 warp 的同机输出。

[K96 Target ISA Note](https://docs.nvidia.com/cuda/archive/13.2.0/parallel-thread-execution/index.html#tcgen05-matrix-shape-target-isa-note)

编辑原证索引。[r11_a_manual.tsv](../../../r11_a_manual.tsv) · [r11_a_build_matrix.tsv](../../../r11_a_build_matrix.tsv) · [r12_a_h1_syntax.tsv](../../../r12_a_h1_syntax.tsv) · [r12_b_build.tsv](../../../r12_b_build.tsv)
