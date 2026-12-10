# E70004　warp 参与集合、barrier 与寄存器预算

warp 的 shuffle/ballot mask 必须与执行集合及源 lane 相容；一个 elected lane 可以代表一组发起某些操作，不能替代该集合必须到齐的 barrier。warpgroup 含四个 warp，CTA 的多个 warpgroup 另有各自职责。

适用条件为 CuTe DSL，按 SM90/100/120 和 warp/warpgroup/CTA 作用域。

<a id="contract"></a>

## 输入和验证

寄存器重分配按目标支持的 setmaxnreg 协议成组增/减。producer 归还的额度必须在 consumer 提高预算之前可用；实际占用、每线程指令预算与可被调度的 active warp 要分别测量。

<a id="warp-identity"></a>

## lane、warp、CTA 与 cluster 坐标各指谁

在相应作用域取坐标。warp 内选 leader 发 TMA 或记 barrier 时，其他 warp 仍可作为消费者。cluster 中的 CTA rank 与整个 grid 的 CTA 编号属于不同坐标系。

<a id="detail-3"></a>

一个 CTA 有 128 线程，即 4 个 warp。每个 warp 选一个 leader 会产生四个发起者；要限为一个 CTA 发起者，另加 warp 选择。

<a id="detail-4"></a>

## NamedBarrier、CooperativeGroup 与 PipelineOrder 怎样配对

NamedBarrier 按 ID 和参与线程数等待具名组。CooperativeGroup 的 Agent 和 size 对应线程/CTA/cluster 的参与单位；PipelineOp 区分普通异步线程、TMA、UMMA 等生产/消费协议。PipelineOrder 让 ping-pong 两个消费组依次 wait/arrive。初始化共享 barrier 后，对 CTA 或 cluster 使用相应范围的同步，再交给其他参与者。原例取 named barrier ID 1、num_threads=128，旧接口中的 ID 0–15 还要避开被库占用的 ID。

<a id="predicates"></a>

## 具名实现的准入与分支

| 具名接口或字段 | 判断 | 谓词 | 结果 |
| --- | --- | --- | --- |
| `MbarrierArrayWDropCount.__init__` | 满足时拒绝 | `self.arrive_count <= 0` | `ValueError` |
| `MbarrierArrayWDropCount.__init__` | 满足时拒绝 | `self.num_stages <= 0` | `ValueError` |
| `MbarrierArrayWDropCount.__init__` | 满足时拒绝 | `self.op_type is PipelineOp.TmaLoad and self.tx_count < 0` | `ValueError` |
| `TileScheduler._init_clc_mbarrier` | 入口要求 | `cute.size(sched_smem, mode=[0]) >= 12` | `该分支的条件必须成立` |

## 相关条目

[DSL 环形流水线的 stage 和 phase](E70013-warp-specialized-pipeline-stages.md) · [mbarrier、fence、atom 和 cluster 同步](../ptx/E80004-barriers-fences-and-memory-orders.md)
