# E90004　SASS 等待、依赖链与发射控制

SASS 的 scoreboard dependency、wait mask、stall/yield 和 register reuse 提供静态调度信息。wait mask 要与产生依赖的读/写 barrier 槽在同一函数和控制流内配对；同一数字可在后续程序点重用。PTX 的 mbarrier 则是程序显式操作的同步对象。

适用条件为 SASS，从对应 cubin 指令及控制码读；动态代价须同窗观测。

<a id="contract"></a>

## 输入和验证

静态 stall 字段不能直接加总成动态等待周期。若要分辨指令依赖、内存长延迟和发射不足，需同一 action 的指令位置、活跃/可发射 warp 和匹配的停顿采样。没有 correlation IDs 时保留整核范围。

<a id="detail-2"></a>

## SASS 的 wait mask 和 PTX 的 mbarrier 是同一个 barrier 吗

不是。例如指令编码将写依赖槽 0 绑定到 `LDG.E` 的目的寄存器 `R2`，后续消费 `R2` 的 `IADD3` 再通过 wait mask 等待槽 0；已知的固定短延迟则可直接用 stall count 表达。这些读/写依赖槽、wait mask、yield 与 reuse 是单 warp 内的底层调度控制码，不能替代线程间显式同步的 `mbarrier`。三条指令共享一个控制字属于旧架构布局，Volta 以后的实际控制码布局须按对应架构反汇编；单看控制码也无法读出真实 latency 或动态 stall 周期。

<a id="detail-3"></a>

## 重排同一 cubin 的指令时，如何区分收益和编译器副作用

作者转述的 CUTLASS 样本平均约 9%、最高约 26%，均未附带二进制、样本集合与计时窗。源码的微小改动可能同时改变 `ptxas` 的寄存器分配、spill、指令选择或调度；须在同目标模块上逐项比对，不能将性能差全部归因于指令顺序。

<a id="detail-4"></a>

## 编译器流水 pass 选 cp.async 或 TMA 后还要核哪些等待

SM80 的按线程 global→shared 需提交/等待拷贝组；Hopper 的 TMA 依 tensor map 和 mbarrier 的到达与期望字节，随后 WGMMA 又有自己的完成组。循环可分预取、稳态、排空，新增 stage 改每 CTA shared 与尾部条件。该示例前端名称和伪码只说明期望生成的 PTX，要靠具体实例及模块确认真正路径。

## 相关条目

[NCU 的相关 ID、绝对 PC 和源码](../../profile/nsight-compute/nvidia-sm103/2025.4.0.0/E40007-pc-correlation-and-source-lines.md) · [mbarrier、fence、atom 和 cluster 同步](../ptx/E80004-barriers-fences-and-memory-orders.md)
