# 从 PTX 的操作数和作用域查一次调用

H5 编排读稿。内部合同与 ATH 正式接口材料沿用原受众。

<a id="operands"></a>

## 怎样核一条完整的拼写

先分 mnemonic、操作数类型、宽度、修饰符和地址空间。warp redux 的 f32 列 min/max；整数 add 是另一种形式。add.rn.f32x2 对两个 lane 分别加法。把可用的单精度变体改写成 max.f32x2，在四版测试的精确输入上均因类型被拒。

<a id="memory"></a>

## 搬运完成后谁可以读取

线性 cp.async.bulk 从 global 到 shared 以 mbarrier complete_tx::bytes 跟踪完成。反向 shared 到 global 的 bulk group 用发起线程的 commit/wait。tensor 形式还要核 tensorMap、坐标、方向、目的 CTA rank 及 mask。

<a id="synchronization"></a>

## 为什么 proxy fence 与 barrier 需要分别核

fence.proxy.tensormap::generic.release.gpu 处理 tensor-map 与 generic proxy 的排序，.gpu 给作用域。mbarrier phase 还要核 pending arrivals 与 transaction bytes 都满足，parity 属当前 phase；CTA/cluster 的线程会合需自己的参与约束。

<a id="target"></a>

## API、PTX 规范和汇编器提供哪些保证

先核固定版 wrapper 的 ISA/arch guard，回同版规范看 target note，再核原 PTX 输入在特定 ptxas 目标上的成功或拒绝。目标字样、声明或离线对象单独出现时，记录其实际证据层级。

编辑原证索引。[r11_a_manual.tsv](../../../r11_a_manual.tsv) · [r11_a_build_matrix.tsv](../../../r11_a_build_matrix.tsv)
