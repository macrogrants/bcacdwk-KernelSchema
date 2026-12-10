# E80008　inline PTX 的类型、寄存器类和降级

inline PTX 的输出、读写和输入约束分别给编译器寄存器类与数据依赖，如 32 位整型 r、64 位整型 l、FP32 f。predicate 通常在花括号局部声明，并用 setp/selp 在 C++ 可表示类型与 predicate 间转换。指针所指空间还需按指令要求变换。

适用条件为 PTX，按编译目标和具名固定代码区分文档示意、字符串和实发汇编。

<a id="contract"></a>

## 输入和验证

volatile 约束编译器保留相应副作用，memory clobber 表达编译器层面的内存效果，二者都不等价于设备线程间的 fence/barrier。若有 target 宏或 fallback，分别编出实际目标 PTX 与 cubin，检查最终执行的那一支。

<a id="correctness"></a>

## 哪些变更必须重验数值和状态

<a id="detail-4"></a>
<a id="detail-7"></a>

将 `add.rn.f32` 改写成 packed 操作后，两条 lane 各自的结果都要与标量参考比较。若改了 store 或 barrier，同时核访问宽度、地址对齐和读者等待范围。

<a id="memory"></a>

## 访存或布局改动何时会反而变慢

| 原目标与工作负载 | 观察、约束或失败条件 |
| --- | --- |
| blackwell · nvfp4-mxfp4-numeric-system-quantization | FP4 payload、scale 表示和物理 scale layout 分列。UE8M0/32 与 UE4M3/16 依 MMA kind 配对；用独立解包参考核结果 |
| generic · nvidia-ptx-sync-and-async | 异步 copy 的发起、提交、完成与其他线程的可见性分开；barrier、fence、wait 各自有参与范围 |

<a id="scheduling"></a>

## 哪些工作可以重叠，哪些必须等

| 原目标与工作负载 | 观察、约束或失败条件 |
| --- | --- |
| generic · ptx-instruction-set | WMMA 的片段接口、mma.sync 的 lane fragment、wgmma 的四 warp 参与及 tcgen05 的 TMEM D 是不同世代合同；PTX 到 SASS 的细节用版本化构建核 |

<a id="implementation"></a>

## 选实现时先核哪个接口或目标

| 原目标与工作负载 | 观察、约束或失败条件 |
| --- | --- |
| hopper · vectorized-fp8-conversion | FP8/16 转换的 lane packing 与舍入模式决定结果；以实际 emit 的 cvt 选项和输入顺序核，跨版本自动向量化需实物 |

<a id="r2p-mask-boundary"></a>

## R2P 的静态列掩码怎样配到下游条件

旧示意按 `-1 << col_lim` 构造列掩码，再由 `R2P` 一次抽取 16 个 predicate。验证时先按边界核对哪一位代表可见列、逻辑是否反相，再核对消费该 predicate 的 masked value。源码级 mask/where 的构造顺序本身不能反映实际执行耗时。

<a id="detail-9"></a>

## V100 的 125 TFLOP/s 是模型还是一次实测

V100 示例按每 SM 每周期 1024 FLOP × 80 SM × 1.53 GHz ≈ 125.34 TFLOP/s，这是假设算力单元满占的理论峰值（每个 FMA 计 2 FLOP）。Amdahl 公式 `1/[(1−p)+p/s]` 以固定工作量与可加时间为前提；强扩展固定总问题规模，弱扩展保持每处理器工作量不变。

<a id="detail-10"></a>

## 按每条 MMA 的形状怎样区分 FLOP 数、发射间隔和响应延迟

`16×8×16` 对应 2048 FMA，`64×256×16` 对应 262,144 FMA（524,288 FLOP）；除以 4096 FLOP/cycle 得到的 128 cycles 是理想吞吐服务量，并非实测依赖延迟。跨代协议差异：Ampere 用寄存器 fragment 与 `cp.async`；Hopper 引入 cluster DSM、TMA 与四 warp WGMMA；SM100 的 CTA pair、TMEM 与 elected 发起者再次改变输入和完成协议。大 tile 提高复用但也可能放大尾部效应（tail），低 occupancy 是否占优取决于具体问题。稀疏与低精度吞吐须按明确输入/累加器类型和 SKU 核对，不能由单张峰值图推断某世代停止支持整数。

<a id="detail-11"></a>

## A100、H100、B200 的哪条数据链需要显式完成

- **A100：** `cp.async`（global→shared）→ `wait_group` → `ldmatrix` 装入寄存器 → `mma.sync` 计算。
- **H100：** TMA transaction→shared（`mbarrier` 完成）→ 发起 WGMMA → 读累加器前等待已提交的 MMA 组。
- **B200：** UMMA→TMEM → `mbarrier` 确认完成 → 从 TMEM 读出并等待 `wait::ld`。

`mbarrier`、warpgroup 与 TMEM 的完成时间窗各不相同；旧资料中“各种 tile 约 11 cycles”未交代 issue 间隔、等待条件与测法，不可当作 MMA 延迟常数。

<a id="detail-12"></a>

## PTX 虚拟架构、SASS 与 Volta 四线程 quad 能怎样比较

PTX 是编译目标 IR，SASS 为某 SM 实际模块中的机器指令；程序模型中的 warp 协同与硬件执行片段不等价。Volta 的特定 MMA 可按 quadpair 理解，不能从名称推出一次调用只需 8 个活跃线程。矩阵乘的 2MNK FLOP（FMA 按两次）要与可用时钟和 SKU 比。Amdahl 速度上限及强扩展固定问题、弱扩展固定每资源工作量，与 GPU occupancy 分母不同。

## 相关条目

[SM103 指令形式与汇编目标](E80002-target-and-assembler-matrix.md) · [同一 cubin 的函数和相对 PC](../sass/E90001-cubin-function-offsets.md)
