# elect sync：按拼法选择计量窗口

检查参与 mask、选举者和使用选举结果的后继。只有按相同 warp 布局计时的结果可作为延迟依据。先选带类型与修饰符的变体。原键区分实测字段和作者判词；若带宽与等待来自不同的原行，表中分别标出窗口。下方的机制观察和静态汇编用于解释读数。 [返回主题](warp-collectives.md#elect-sync) · [Wiki 入口](../../../README.md)

ATH 选取的读数与工程判断面向原授权读者。通过固定版本 `4b36474c` 的 `bash b300kb/tools/query.sh get <原键>` 回查各条。

## elect sync：按拼法选择计量窗口 · 这条变体测到了什么

| 助记符与作者报告的 SASS | 字段、单位与窗口 | 方法与独立对照 | 出处 |
| --- | --- | --- | --- |
| <a id="v-f2c889ae7b3d"></a>`elect.sync` | 实测 latency 9 cyc；实测 marginal-cost 1 cyc；判词 semantics lowest-active-lane；判词 divergence no-deadlock | 原变体未单列测法 · 独立试验 f:elect_sync/M021 · clock64 dependency-chain, N-scaling · 独立流水约 1 cyc/op，无分歧依赖 leader 约 9 cyc · 原变体未单列测法 · 独立试验 f:elect_sync/M005 · run · 多个活动集均选编号最小的活动 lane · f:elect_sync/M008 · SASS + run (runtime-varied mask) + negative-control · 硬件轨迹未读取 PTX mask 寄存器，各种 mask 在全活动时仍选 0；须遵守架构的成员合同 · 原变体未单列测法 · 独立试验 f:elect_sync/M020 · clock64 · 相对空体的边际随 harness 为 1.0、0.265 或约 20.252 周期，相同 harness 中两种 gate 无显著差别 · 原变体未单列测法 · 独立试验 f:elect_sync/M024 · run + timeout + SASS · even 子组内选举不等待其他 lane，未见额外 WARPSYNC/BAR · f:elect_sync/M029 · run · 低编号线程已退出时转选最低存活 lane | `get i:elect.sync/merged` · sync_async.csv:24、sync_async.csv:25、sync_async.csv:26、sync_async.csv:27 |

## elect sync 的探针判断 · 布局、参与者和运行结果

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-6da3bab63b5d"></a>目的寄存器装 leader 的 lane ID，谓词标识是否当选，可丢弃 ID | 编译可接受性；compile | `get f:elect_sync/M001` |
| <a id="v-26e399da0e0e"></a>多个活动集均选编号最小的活动 lane | 运行返回/正确性；run | `get f:elect_sync/M005` |
| <a id="v-e480eae763c8"></a>每个活动集恰有一个真谓词 | 运行返回/正确性；run | `get f:elect_sync/M006` |
| <a id="v-d8fad474724e"></a>每个活动 lane 都能读到同一 leader ID | 运行返回/正确性；run | `get f:elect_sync/M007` |
| <a id="v-5e53adf4f6f6"></a>全活动传零掩码这次仍选 0，不能解释为无人执行 | 运行返回/正确性；run | `get f:elect_sync/M009` |
| <a id="v-2b56db9f7332"></a>十万次乘六种活动集未观察到选举抖动 | 运行返回/正确性；run 100k | `get f:elect_sync/M010` |
| <a id="v-f0d918a8adbd"></a>全活动及奇数 lane 分歧时均匹配活动掩码最低置位 | 随机输入/种子、host/CPU 参考、运行返回/正确性；run random + host ref | `get f:elect_sync/M011` |
| <a id="v-18faa488b069"></a>谓词守卫单 lane 指令可复现全活动时 lane0 守卫的输出 | 运行返回/正确性；run · [single-lane] | `get f:elect_sync/M013` |
| <a id="v-7ec2378bda8d"></a>elect 本身不发同步，跨 warp 通知另走 barrier | 运行返回/正确性；run | `get f:elect_sync/M014` |
| <a id="v-aeb3af75c919"></a>每个 warp 独立选举，其 leader ID 是 warp 内坐标 | 运行返回/正确性；run | `get f:elect_sync/M015` |
| <a id="v-0716c15300c3"></a>全 warp 活动时 leader=0，可对齐 lane0 比较 | 运行返回/正确性；run | `get f:elect_sync/M016` |
| <a id="v-dba1f3dd54b0"></a>多种随机 GEMM 形状的 elect 与 lane0 结果逐元素相同 | 随机输入/种子、host/CPU 参考、运行返回/正确性；run random + host ref | `get f:elect_sync/M017` |
| <a id="v-f745d658f32a"></a>相对空体的边际随 harness 为 1.0、0.265 或约 20.252 周期，相同 harness 中两种 gate 无显著差别 | clock64 计时；clock64 | `get f:elect_sync/M020` |
| <a id="v-e4be4e36e0d2"></a>谓词可直接守卫异步发起，完成仍需相应 commit/barrier | 运行返回/正确性；run · 完成往返 | `get f:elect_sync/M026` |
| <a id="v-afe73d8bd13d"></a>全部活动但传不一致掩码，所试仍选 0；结果局限于该机的未定义输入 | 运行返回/正确性；run | `get f:elect_sync/M027` |
| <a id="v-b7ac551f0752"></a>仅 lane8–15 活动时选出 8 | 运行返回/正确性；run | `get f:elect_sync/M028` |
| <a id="v-2e343a3b04bf"></a>低编号线程已退出时转选最低存活 lane | 运行返回/正确性；run | `get f:elect_sync/M029` |
| <a id="v-8967d108df6d"></a>活动集中没有 lane0 时固定 lane0 会无人执行，elect 仍选一人 | 运行返回/正确性；run · [single-lane] | `get f:elect_sync/M030` |
| <a id="v-e08e15599aa9"></a>20/48 线程块的尾 warp 也选出最低活动 lane | 运行返回/正确性；run | `get f:elect_sync/M031` |
| <a id="v-97a093a9ea73"></a>用 leader ID 作 shuffle 源可广播 leader 值，256 次检查零错 | 运行返回/正确性；run | `get f:elect_sync/M032` |

## elect sync 的探针判断 · 编译器实际生成什么

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-19f95d6e1db6"></a>单条 ELECT 把 leader ID 放统一寄存器，谓词可直接驱动条件执行 | SASS 静态检查；SASS | `get f:elect_sync/M002` |
| <a id="v-fe14a9b3addc"></a>三个 PTX elect 对应三条 SASS | SASS 静态检查；SASS count | `get f:elect_sync/M003` |
| <a id="v-f00ba5fbc8ba"></a>13.2 下四种 sm_90a–120a 目标的 opcode 相同，低于 sm_90 被拒 | SASS 静态检查、编译可接受性；compile+SASS | `get f:elect_sync/M004` |
| <a id="v-b380cf13a065"></a>硬件轨迹未读取 PTX mask 寄存器，各种 mask 在全活动时仍选 0；须遵守架构的成员合同 | SASS 静态检查、负对照、运行返回/正确性；SASS + run (runtime-varied mask) + negative-control · [32 lanes] | `get f:elect_sync/M008` |
| <a id="v-8671d10c4ebd"></a>单独 elect 样例一条 SASS，显式测试 lane0 的对照两条；编译器也可能把后者化为 ELECT | SASS 静态检查；SASS | `get f:elect_sync/M018` |
| <a id="v-4af133890692"></a>选举不传递数据可见性；生产消费按作用域用 __syncwarp 或 mbarrier | SASS 静态检查、运行返回/正确性；SASS+run | `get f:elect_sync/M025` |

## elect sync 的探针判断 · 怎样估算发射率或吞吐

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-2455e231a47e"></a>生产 warp 用 elect 发 TMA，MMA warp 同样实施单 lane 发射，随机样例正确 | 随机输入/种子、运行返回/正确性；run random GEMM | `get f:elect_sync/M012` |
| <a id="v-fda43505248f"></a>单 lane 发 MMA 的两个变体比值均 1，放开所有 lane 发射引发多次累加 | 运行返回/正确性；run · [single-lane, 1 lane] | `get f:elect_sync/M019` |
| <a id="v-4ab318cee74e"></a>每轮分歧再收敛的串行链约 54 cyc/op，含额外控制开销 | clock64 计时、负对照；clock64 negative contrast | `get f:elect_sync/M022` |
| <a id="v-85e4af3cb3e5"></a>每 K tile 做一次选举的 GEMM 对照在所报噪声范围内，4096³ 为 687.5/713.3 TFLOP/s | clock64 计时；clock64 + end-to-end | `get f:elect_sync/M023` |

## elect sync 的探针判断 · 需要等待多久

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-f0a81cdf93df"></a>独立流水约 1 cyc/op，无分歧依赖 leader 约 9 cyc | clock64 计时；clock64 dependency-chain, N-scaling · [N=5] · 显式依赖链 | `get f:elect_sync/M021` |
| <a id="v-88d95f8e3cbe"></a>even 子组内选举不等待其他 lane，未见额外 WARPSYNC/BAR | SASS 静态检查、运行返回/正确性；run + timeout + SASS · [32 lanes] | `get f:elect_sync/M024` |
