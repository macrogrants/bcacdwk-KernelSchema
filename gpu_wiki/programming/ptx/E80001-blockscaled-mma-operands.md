# E80001　tcgen05 block-scaled MMA 的操作数和尺度

tcgen05 block-scaled MMA 分开传 D 的 TMEM 地址、A/B 描述符、指令描述字、两侧 scale 的 TMEM 地址和是否累加等操作数。K96 时 block16 每行/列消耗 6 个逻辑 scale，block32 消耗 3 个；实际物理布置另由 scale layout 指定。

适用条件为 PTX，PTX ISA 9.1/9.2，SM103a K96 规范和 13.1.115 实际对象分列。

[可离线组装的完整模块](../../examples/disassembly/blockscaled.ptx) · [按同一函数核偏移](../../examples/disassembly/sass_offsets.py)

<a id="contract"></a>

## 输入和验证

在 ptxas 13.1.115、sm_103a 上，单 CTA 教学探针的 block16 汇编为一处 UTCOMMA.BLOCK16。例 89 的静态 cubin 分别有单/双 CTA 实例；二者的偏移和参与者协议不可混用。该教学 PTX 只用于汇编/反汇编，未初始化可运行的 TMEM 和数据。

<a id="build-target"></a>

## 让 PTX 和 cubin 来自同一个输入

例 89 的两个配置均调用 CuTe SM103 Ultra atom：VS16 单 CTA 分支在该版头文件第 1937 行发射 `tcgen05.mma.cta_group::1.kind::mxf4nvf4.block_scale.block16`，双 CTA 分支在第 2006 行发射 `cta_group::2`。确认编译器实际生成的代码时，先从调用方实例还原形状、分组大小、源操作数与累加类型，再保证送入 `ptxas` 的正是该构建产出的 PTX。

<a id="detail-3"></a>

- **仓内教学探针（`examples/disassembly/blockscaled.ptx`）：** 在该目录运行 `ptxas -arch=sm_103a blockscaled.ptx -o probe.cubin`，再用 `cuobjdump --dump-sass probe.cubin > probe.sass`。本机 `ptxas 13.1.115` 产出 `cta_group::1`、1 处 `UTCOMMA.BLOCK16`，函数相对偏移 `0xb0`。[完整教学输入与命令](../../examples/disassembly/README.md)
- **CUTLASS 例 89（`e8ecfad7`）：** 先用 `nvcc 13.1.115` 生成 PTX，再把这份 PTX 作为 `ptxas 13.1.115` 的唯一输入汇编为 cubin。

<a id="detail-4"></a>

对例 89 另做 `sm_103f` 与通用 `sm_103` 对照（各自独立生成输入与输出）：`13.1.115` 下 `compute_103f → sm_103f` 同样生成完整的两个 block16 函数，cubin SHA-256 为 `5bedcfb5dc16cec5e69afd4851d79d8f08eb56a44bcfdd9c4fa889091c9f783c`；通用 `compute_103` 在 `nvcc` PTX 验证阶段报 16 处 MMA 不受支持，无 cubin 输出。确认目标卡正确性仍须实跑例 89 的 host-reference 比较；Python 4.4.0 另有独立的前端架构门禁。

<a id="operands"></a>

## 怎样读确切操作数和同步约束

- **A/B 源空间：** SS 形式的 A、B 均为 SMEM 描述符；TS 形式的 A 改为 TMEM 地址。`warp mma.sync` 的 `s8`/整数变体与 `tcgen05` 的 `kind` 属不同指令族，需查各自表行。
- **常见语法拒绝例：** 裸 `.multicast` 会被汇编器拒绝，须写 `.multicast::cluster` 并配 16-bit mask；`cvt.rn.f16x2.e2m1x2` 接受 8-bit 源、拒绝 16-bit 源。源码中出现某条拼写只能用于定位代码，不代表当前目标能通过汇编或已执行。

<a id="scale-vector"></a>

## 单次 K96 消耗多少个 scale

按单条指令的矩阵形状与 block size 计算：K96 在 `block32` 下取 M×3 与 3×N 的两侧 scale，在 `block16` 下取 M×6 与 6×N。mainloop 的 K tile（如 K768）与 problem K 分别属于循环和输入层，不等于单指令 K。

<a id="ashift"></a>

## 融合 .ashift 与独立 shift 怎样区分

融合 `.ashift` 需同时核对 A 源空间（仅 TS，SS 被拒）、是否 `.ws`（`.ws` 被拒）、`kind` 与 collector 修饰（`discard`/`lastuse` 可汇编，`use`/`fill` 被拒），并按目标用 `ptxas` 实测验证。独立移动 TMEM 行的 `tcgen05.shift...down` 是另一条指令，形参与目标要求均不同（SM103 上需 `sm_103a`，见 [E80002](E80002-target-and-assembler-matrix.md)）。

<a id="detail-8"></a>

## B300 的单指令 K96 是否等于 kernel 接受 K=96 就更快 1.5×

不是。PTX 8.8 的 K=96 变体需同时核对 FP4 block-scaled `kind`、`2CTA` group、输入表示与目标门禁（`sm_103`/`sm_103f`/`sm_103a` 接受集合不同）。厂商宣传中 H100 FP8 → B200 FP4（4×）再 → B300 FP4（1.5×，合计 6×）是跨精度、跨型号的理论峰值口径，不等于同一 kernel 的实测加速；mainloop 的 `K tile=768` 也不是单条指令的 K。generic、family、specific 目标的逐指令汇编对照见 [E80002](E80002-target-and-assembler-matrix.md#contract)。

<a id="enum-operands"></a>

## 包装器接受的操作数枚举

按 [具名 wrapper、参数与允许值](E80001-wrapper-enums.tsv) 同时匹配函数名和 argument。只有该特化接受的值才可代入；例如目的空间、CTA group、kind 或 scope 是各自独立的约束。这里的 C++ 枚举集合不代替对应目标 ptxas 对整条指令的检查。

## 相关条目

[SM103 指令形式与汇编目标](E80002-target-and-assembler-matrix.md) · [同一 cubin 的函数和相对 PC](../sass/E90001-cubin-function-offsets.md) · [例 89 的 SFA、SFB 地址与容量](../cute-cpp/E60001-blockscaled-scale-layout.md)
