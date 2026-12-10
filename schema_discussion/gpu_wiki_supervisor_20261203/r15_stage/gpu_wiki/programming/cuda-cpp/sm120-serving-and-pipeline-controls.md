# SM120 · 用服务窗口和并发控制检验改动

以下为固定旧树 ebce3d754c46287d8008352c0a012b12f4f0651c 的内部作者观察。每题按原实现、卡和版本解释，不把量化指标或故障归为 B300 的通用保证。

<a id="split-geometry"></a>

### 何时拆 K 反而增加工作

先算 N 方向已有多少工作。原形状 N=17408、TILE_N=32 给 544 个 CTA，再取四个 K 分片会变为 2,176 个部分任务，还须存/归约 partial。旧内核每个 K 步处理两次 m16n8k64，因而 K/S 必须被 128 整除。Stream-K 也可能引入部分结果协调，两者叠加时重新核还原路径。 原权限位置 `nvfp4-split-k-gemv-pitfalls.md 12-25, 41-53, 94-107`；`sm120-nvfp4-decode-gemm-production-pitfalls.md 13-27`。

<a id="scope-of-win"></a>

### 哪一层的收益能作为服务验收

冷缓存单算子、成对 kernel、完整 CUDA Graph、流式 TTFT/TPOT 的分母不同。旧 SM120 记录出现单算子改善、服务持平或退化，以及改变 A/B 测试顺序后符号翻转。用同输入、当前在线基线和双顺序比较。若算子同一形状下已较慢，先解释这一步，再把变体推入服务。 原权限位置 `nvfp4-split-k-gemv-pitfalls.md 26-40`；`sm120-nvfp4-decode-gemm-production-pitfalls.md 146-159, 28-42, 72-85`；`sm120-rmsnorm-mlp-pdl-pitfalls.md 41-55, 56-69, 98-110`。

<a id="sf-layout"></a>

### 何时必须移除旧的 scale 转换

原有一种 SM120 Split-K 二进制直接消费既定的 CUTLASS-swizzled SF_B。继续执行旧转换会再次重排 scale，即使 FP4 权重字节不变也会算错。给相邻 scale 块明显不同的二次幂，逐块核解码后再核矩阵。 原权限位置 `nvfp4-split-k-gemv-pitfalls.md 54-66`；`sm120-nvfp4-decode-gemm-production-pitfalls.md 43-57`。

<a id="graph-allocation"></a>

### 内部分支仍用同一 GEMM，为什么图级行为会变

将 partial workspace 申请放在 capture/replay 热段会改变分配与计时；先按同时存活的上界准备再复用。重新包一层 custom op 即便最终走同一 CUTLASS，也会改变 graph 边界或编译表面，应在固定 prompt/种子下检查完整输出以及实际图形。 原权限位置 `nvfp4-split-k-gemv-pitfalls.md 67-79, 80-93`；`sm120-nvfp4-decode-gemm-production-pitfalls.md 58-71`。

<a id="moe-buckets"></a>

### 按 N/K 固定 dispatch 是否覆盖动态 M

tactic 可能只在某些 M bucket 上可行/快。编译的 symbolic M 不一定允许沿用一次精确 M 分支。若一组形状已受分波与 DRAM 供给限制，局部寄存器改动不能证明对齐和未对齐、稠密与稀疏所有 bucket 都有收益。逐桶核退路、workspace 和数据流。 原权限位置 `sm120-nvfp4-decode-gemm-production-pitfalls.md 86-100, 101-115`。

<a id="prefetch-residency"></a>

### 增加预取级数或修改 shared padding 能解决带宽问题吗

加深预取会消耗每 CTA shared，可能使驻留 CTA 减少、并发的 DRAM 请求下降。旧例中冲突牵涉给 MMA 端口喂 scale 的标量 LDS；普通 padding/swizzle 可能破坏其他对齐。先定位真指令、shared 路径和驻留数，再比较同一工况的整核。 原权限位置 `sm120-nvfp4-decode-gemm-production-pitfalls.md 116-129, 130-145`。

<a id="pdl"></a>

### PDL 的最小就绪单位是什么

原实验的生产信号覆盖整块 A 和全部 scale；消费者即便能提前 launch，也须在真正读取两者前等待生产。拆得更细会重复启动与调度，并让等待未就绪 tile 的 CTA 占用槽位。缓存 acquire 状态只减少部分轮询，不能消掉整块 handoff 的真实依赖。 原权限位置 `sm120-rmsnorm-mlp-pdl-pitfalls.md 11-25, 26-40, 70-83, 84-97`。

<a id="histogram"></a>

### 同样是 histogram，先改 warp 聚合、排序还是 barrier

先算同 warp 输入的重复率；若冲突主要跨 warp，__match_any_sync 做额外分组也减少不了主要争用。另一个控制将 6144 个键排序，会带来多遍 radix scan/scatter 和临时空间。将后半阶段只留一个 warp 可降低每发射指令的 barrier 成本，却减少能发射的 warp。应把 stall 组成、指令总数、驻留与整核时间放在同一原工况，不能把 NCU 的 estimated speedup 百分比逐项相加。 原权限位置 `sm120-moe-data-prep-pitfalls.md 17-55, 56-110, 111-176, 177-238`。

[返回SM120 专题](historical-techniques.md#correctness) · [GPU Wiki 目录](../../README.md)

<a id="expert-scatter"></a>

### 什么时候值得把单 CTA 的专家散射拆成 histogram 与 scatter？

该 SM120 旧实现的分派量是 topk_length=T×K。E=256、K=8 时，T=4096 恰到 32,768，走单 CTA；T=6144 达 49,152，走两次 kernel。先以每 CTA 对各专家的计数建立不重叠的 (CTA,expert) 基址，再加上 CTA 内局部 rank。用同一输入核 token 的去向与每个专家的总数。最后这个 T 的原 graph 给出候选与 vLLM 的时长比约 0.706。排序、分组 atomic、减少参与 warp 都会改变付出的代价。捕获后以不同 token 值复放并核输出，才能确认计算实际入图。内部授权旧树 `ebce3d75`，原文件 `sm120-moe-data-prep.md`，第 4–100 行。

<!-- end expert-scatter -->

<a id="pdl-whole-a"></a>

### 先释放整个 A 与逐行发布，分别怎样改变下游等待？

原 SM120 RMSNorm/MLP 的 whole-A 设计等整个量化 payload 和 scale 都生产完才触发下游，只能缩短两次发射间隙。row-ready 让 C1 按行块等待；缓存相邻 N tile 已取得的 ready 状态能减少重复 acquire，等待尚未 ready 行的 CTA 仍占用资源。作者同配置的 paired median 显示缓存后的差值仍为正（更慢），若干组件的小收益也没有转成服务首 token 的收益。分别检查回写顺序、graph 中两条真实 launch、同进程组件时间与端到端 TTFT。内部授权旧树 `ebce3d75`，原文件 `sm120-rmsnorm-mlp-pdl-fusion-report.md`，第 54–96 行。

<!-- end pdl-whole-a -->
