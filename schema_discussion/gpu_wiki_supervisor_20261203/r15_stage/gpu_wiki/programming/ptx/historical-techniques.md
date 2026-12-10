# PTX · 旧卡上的设计取舍

迁移旧 PTX 时，先确认参与者、对齐与地址空间，再核这一版是否真的产生了对应机器指令。下面各条属于原作者列出的架构和工况。

这些内部旧记录回到 atrex-kernel-agent 历史树 `ebce3d754c46287d8008352c0a012b12f4f0651c`。末列给文件名及行；以 `git ls-tree -r --name-only <rev>` 定位全路径，再用 `git show <rev>:<path>` 打开。若同名，按本行目标/工作负载与目录核对。

<a id="correctness"></a>

## 哪些变更必须重验数值和状态

同一原观察若同时涉及本题与其他题，可从 [CUDA C++ · 旧卡上的设计取舍](../cuda-cpp/historical-techniques.md#history-6701d9cb458a47) 交叉阅读。

<a id="memory"></a>

## 访存或布局改动何时会反而变慢

| 原目标与工作负载 | 观察、约束或失败条件 | 原文及行 |
|---|---|---|
| <a id="history-d78ed59c6c1d00"></a>blackwell · nvfp4-mxfp4-numeric-system-quantization | FP4 payload、scale 表示和物理 scale layout 分列。UE8M0/32 与 UE4M3/16 依 MMA kind 配对；用独立解包参考核结果。 | `nvfp4-mxfp4-numeric-system-quantization.md@1-6` |
| <a id="history-70924ca6e2e0b5"></a>generic · nvidia-ptx-sync-and-async | 异步 copy 的发起、提交、完成与其他线程的可见性分开；barrier、fence、wait 各自有参与范围。 | `nvidia-ptx-sync-and-async.md@1-336` |

同一原观察若同时涉及本题与其他题，可从 [CUDA C++ · 旧卡上的设计取舍](../cuda-cpp/historical-techniques.md#history-19b51a7382d206) 交叉阅读。

<a id="scheduling"></a>

## 哪些工作可以重叠，哪些必须等

| 原目标与工作负载 | 观察、约束或失败条件 | 原文及行 |
|---|---|---|
| <a id="history-065f6e5a9ceaf5"></a>generic · ptx-instruction-set | WMMA 的片段接口、mma.sync 的 lane fragment、wgmma 的四 warp 参与及 tcgen05 的 TMEM D 是不同世代合同；PTX 到 SASS 的细节用版本化构建核。 | `ptx-instruction-set.md@1-2` |

<a id="implementation"></a>

## 选实现时先核哪个接口或目标

| 原目标与工作负载 | 观察、约束或失败条件 | 原文及行 |
|---|---|---|
| <a id="history-e861165c223b99"></a>hopper · vectorized-fp8-conversion | FP8/16 转换的 lane packing 与舍入模式决定结果；以实际 emit 的 cvt 选项和输入顺序核，跨版本自动向量化需实物。 | `vectorized-fp8-conversion.md@3-24` |

同一原观察若同时涉及本题与其他题，可从 [CUDA C++ · 旧卡上的设计取舍](../cuda-cpp/historical-techniques.md#history-19b51a7382d206) 交叉阅读。

[返回编程问题](../../README.md#by-problem)
