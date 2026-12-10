# SM103 · 哪些精确输入在 generic、family、specific 三种目标上可汇编

列中 103、103f、103a 表示这份输入生成对应 cubin；全拒表示本版对三个目标都返回拒绝，未测保存为空证据。相同助记符内的 descriptor、A 来自 TMEM/SMEM、16-bit pack 和 .ashift 会改变结论。每个版本目标独立生成输入 PTX。480 个构建共 314 个静态对象、166 个拒绝。若修改原测试的操作数，其结果不能从这一格继承。

例如 max.f32x2 的四版均拒；相同宽度的 add/fma 可生成对象。例 89 的两个完整可链接 kernel 说明另一层结果，针对实际输出仍需 host reference 或目标卡验证。

## 表示、变换与标量运算

| 测试命题 | 精确变体或协议中参与的指令 | 12.9.0 | 12.9.1 | 13.1.1 | 13.2.0 |
|---|---|---|---|---|---|
| <a id="probe-add-f32x2-c7405"></a>`add.f32x2` | `add.rn.f32x2 t,b,c` | 103 / 103f / 103a | 103 / 103f / 103a | 103 / 103f / 103a | 103 / 103f / 103a |
| <a id="probe-cvt-f32-bf16-09324"></a>`cvt.f32.bf16` | `cvt.f32.bf16 r0, h1` | 未测 | 未测 | 103 / 103f / 103a | 未测 |
| <a id="probe-cvt-rn-bf16-f32-d6ed7"></a>`cvt.rn.bf16.f32` | `cvt.rn.bf16.f32 h0, r1` | 未测 | 未测 | 103 / 103f / 103a | 未测 |
| <a id="probe-cvt-rn-satfinite-e2m1x2-f32-5fd4c"></a>`cvt.rn.satfinite.e2m1x2.f32` | `cvt.rn.satfinite.e2m1x2.f32 u, r1, r2` | 未测 | 未测 | 103f / 103a | 未测 |
| <a id="probe-cvt-rn-satfinite-e4m3x2-f32-5c764"></a>`cvt.rn.satfinite.e4m3x2.f32` | `cvt.rn.satfinite.e4m3x2.f32 h0, r1, r2` | 未测 | 未测 | 103 / 103f / 103a | 未测 |
| <a id="probe-cvt-rp-satfinite-ue8m0x2-f32-7c679"></a>`cvt.rp.satfinite.ue8m0x2.f32` | `cvt.rp.satfinite.ue8m0x2.f32 h0, r1, r2` | 未测 | 未测 | 103f / 103a | 未测 |
| <a id="probe-cvt-rs-bf16x2-f32-48db6"></a>`cvt.rs.bf16x2.f32` | `cvt.rs.bf16x2.f32 r0, r1,r2,r3` | 未测 | 未测 | 103a | 未测 |
| <a id="probe-fma-f32x2-34031"></a>`fma.f32x2` | `fma.rn.f32x2 t,b,c,d` | 103 / 103f / 103a | 103 / 103f / 103a | 103 / 103f / 103a | 103 / 103f / 103a |
| <a id="probe-max-f32x2-33043"></a>`max.f32x2` | `max.f32x2 t,b,c` | 全拒 | 全拒 | 全拒 | 全拒 |
| <a id="probe-movmatrix-m8n8-trans-b16-2897f"></a>`movmatrix.m8n8.trans.b16` | `movmatrix.sync.aligned.m8n8.trans.b16 r0, r1` | 未测 | 未测 | 103 / 103f / 103a | 未测 |
| <a id="probe-mul-f32x2-89e35"></a>`mul.f32x2` | `mul.rn.f32x2 t,b,c` | 103 / 103f / 103a | 103 / 103f / 103a | 103 / 103f / 103a | 103 / 103f / 103a |
| <a id="probe-sub-f32x2-0f4ea"></a>`sub.f32x2` | `sub.rn.f32x2 t,b,c` | 103 / 103f / 103a | 103 / 103f / 103a | 103 / 103f / 103a | 103 / 103f / 103a |
| <a id="probe-tma-load-2d-5b2fe"></a>`tma-load-2d` | `cp.async.bulk.tensor.2d.shared::cluster.global.mbarrier::complete_tx::bytes [r1],[b,{r2,r3}],[r4]` | 103 / 103f / 103a | 103 / 103f / 103a | 103 / 103f / 103a | 103 / 103f / 103a |
| <a id="probe-tma-load-linear-1k-dce5f"></a>`tma-load-linear-1k` | `cp.async.bulk.shared::cluster.global.mbarrier::complete_tx::bytes [r1],[b],1024,[r2]` | 103 / 103f / 103a | 103 / 103f / 103a | 103 / 103f / 103a | 103 / 103f / 103a |

## MMA、TMEM 与寄存器读回

| 测试命题 | 精确变体或协议中参与的指令 | 12.9.0 | 12.9.1 | 13.1.1 | 13.2.0 |
|---|---|---|---|---|---|
| <a id="probe-alloc-protocol-1-f78a7"></a>`alloc-protocol-1` | `tcgen05.alloc.cta_group::1.sync.aligned.shared::cta.b32；tcgen05.relinquish_alloc_permit.cta_group::1.sync.aligned；ld.shared.b32；tcgen05.dealloc.cta_group::1.sync.aligned.b32` | 103f / 103a | 103f / 103a | 103f / 103a | 103f / 103a |
| <a id="probe-alloc-protocol-2-34923"></a>`alloc-protocol-2` | `tcgen05.alloc.cta_group::2.sync.aligned.shared::cta.b32；tcgen05.relinquish_alloc_permit.cta_group::2.sync.aligned；ld.shared.b32；tcgen05.dealloc.cta_group::2.sync.aligned.b32` | 103f / 103a | 103f / 103a | 103f / 103a | 103f / 103a |
| <a id="probe-mma-ashift-2cta-b1fa7"></a>`mma-ashift-2cta` | `tcgen05.mma.cta_group::2.kind::f16.ashift [r1],[r2],b,r9,p` | 103f / 103a | 103f / 103a | 103f / 103a | 103f / 103a |
| <a id="probe-mma-ashift-discard-d199e"></a>`mma-ashift-discard` | `tcgen05.mma.cta_group::1.kind::f16.ashift.collector::a::discard [r1],[r2],b,r9,p` | 103f / 103a | 103f / 103a | 103f / 103a | 103f / 103a |
| <a id="probe-mma-ashift-fill-83dc5"></a>`mma-ashift-fill` | `tcgen05.mma.cta_group::1.kind::f16.ashift.collector::a::fill [r1],[r2],b,r9,p` | 全拒 | 全拒 | 全拒 | 全拒 |
| <a id="probe-mma-ashift-lastuse-19ce1"></a>`mma-ashift-lastuse` | `tcgen05.mma.cta_group::1.kind::f16.ashift.collector::a::lastuse [r1],[r2],b,r9,p` | 103f / 103a | 103f / 103a | 103f / 103a | 103f / 103a |
| <a id="probe-mma-ashift-use-invalid-e57b6"></a>`mma-ashift-use-invalid` | `tcgen05.mma.cta_group::1.kind::f16.ashift.collector::a::use [r1],[r2],b,r9,p` | 全拒 | 全拒 | 全拒 | 全拒 |
| <a id="probe-mma-f8f6f4-d-f16-e0ca5"></a>`mma-f8f6f4-D-f16` | `tcgen05.mma.cta_group::1.kind::f8f6f4 [r1],c,b,r9,p` | 103f / 103a | 103f / 103a | 103f / 103a | 103f / 103a |
| <a id="probe-mma-f8f6f4-d-f32-f4885"></a>`mma-f8f6f4-D-f32` | `tcgen05.mma.cta_group::1.kind::f8f6f4 [r1],c,b,r9,p` | 103f / 103a | 103f / 103a | 103f / 103a | 103f / 103a |
| <a id="probe-mma-i8-46deb"></a>`mma-i8` | `tcgen05.mma.cta_group::1.kind::i8 [r1],[r2],b,r9,p` | 全拒 | 全拒 | 全拒 | 全拒 |
| <a id="probe-mma-plus-separate-shift-7b487"></a>`mma-plus-separate-shift` | `tcgen05.mma.cta_group::1.kind::f16 [r1],[r2],b,r9,p → tcgen05.shift.cta_group::1.down [r2]` | 103a | 103a | 103a | 103a |
| <a id="probe-mma-ss-ashift-invalid-07072"></a>`mma-ss-ashift-invalid` | `tcgen05.mma.cta_group::1.kind::f16.ashift [r1],c,b,r9,p` | 全拒 | 全拒 | 全拒 | 全拒 |
| <a id="probe-mma-ts-control-2f5f8"></a>`mma-ts-control` | `tcgen05.mma.cta_group::1.kind::f16 [r1],[r2],b,r9,p` | 103f / 103a | 103f / 103a | 103f / 103a | 103f / 103a |
| <a id="probe-mma-ws-ashift-invalid-2b17e"></a>`mma-ws-ashift-invalid` | `tcgen05.mma.ws.cta_group::1.kind::f16.ashift [r1],[r2],b,r9,p` | 全拒 | 全拒 | 全拒 | 全拒 |
| <a id="probe-mma-sync-m16n8k16-0dbc4"></a>`mma.sync.m16n8k16` | `mma.sync.aligned.m16n8k16.row.col.f32.f16.f16.f32 {r5,r6,r7,r8},{r1,r2,r3,r4},{r1,r2},{r1,r2,r3,r4}` | 未测 | 未测 | 103 / 103f / 103a | 未测 |
| <a id="probe-mma-sync-m16n8k256-b1-05734"></a>`mma.sync.m16n8k256.b1` | `mma.sync.aligned.m16n8k256.row.col.s32.b1.b1.s32.xor.popc {r5,r6,r7,r8},{r1,r2,r3,r4},{r1,r2},{r1,r2,r3,r4}` | 未测 | 未测 | 103 / 103f / 103a | 未测 |
| <a id="probe-mma-sync-m16n8k32-e4m3-4713f"></a>`mma.sync.m16n8k32.e4m3` | `mma.sync.aligned.m16n8k32.row.col.f32.e4m3.e4m3.f32 {r5,r6,r7,r8},{r1,r2,r3,r4},{r1,r2},{r1,r2,r3,r4}` | 未测 | 未测 | 103 / 103f / 103a | 未测 |
| <a id="probe-mma-sync-m16n8k32-s8-6e4b2"></a>`mma.sync.m16n8k32.s8` | `mma.sync.aligned.m16n8k32.row.col.s32.s8.s8.s32 {r5,r6,r7,r8},{r1,r2,r3,r4},{r1,r2},{r1,r2,r3,r4}` | 未测 | 未测 | 103 / 103f / 103a | 未测 |
| <a id="probe-tcgen05-commit-cta-group-2-multicast-cc1b6"></a>`tcgen05.commit.cta_group::2.multicast` | `tcgen05.commit.cta_group::2.mbarrier::arrive::one.shared::cluster.multicast::cluster.b64 [r1],h1` | 未测 | 未测 | 103f / 103a | 未测 |
| <a id="probe-tcgen05-cp-29d3a"></a>`tcgen05.cp` | `tcgen05.cp.cta_group::1.128x256b [r1],b` | 未测 | 未测 | 103f / 103a | 未测 |
| <a id="probe-tcgen05-fence-e9480"></a>`tcgen05.fence` | `tcgen05.fence::before_thread_sync` | 未测 | 未测 | 103f / 103a | 未测 |
| <a id="probe-tcgen05-fence-after-thread-sync-a0637"></a>`tcgen05.fence::after_thread_sync` | `tcgen05.fence::after_thread_sync` | 未测 | 未测 | 103f / 103a | 未测 |
| <a id="probe-tcgen05-mma-ashift-0f14d"></a>`tcgen05.mma.ashift` | `tcgen05.mma.cta_group::1.kind::f16.ashift [r1],[r2],b,r9,p` | 103f / 103a | 103f / 103a | 103f / 103a | 103f / 103a |
| <a id="probe-tcgen05-mma-cta-group-2-0c99d"></a>`tcgen05.mma.cta_group::2` | `tcgen05.mma.cta_group::2.kind::f16 [r1],[r2],b,r9,p` | 103f / 103a | 103f / 103a | 103f / 103a | 103f / 103a |
| <a id="probe-tcgen05-shift-cta-group-1-down-97055"></a>`tcgen05.shift.cta_group::1.down` | `tcgen05.shift.cta_group::1.down [r2]` | 103a | 103a | 103a | 103a |
| <a id="probe-tcgen05-wait-c5acd"></a>`tcgen05.wait` | `tcgen05.wait::ld.sync.aligned` | 未测 | 未测 | 103f / 103a | 未测 |
| <a id="probe-tmem-load-pack-7421c"></a>`tmem-load-pack` | `tcgen05.ld.sync.aligned.32x32b.x1.pack::16b.b32 {r0}, [r1] → tcgen05.wait::ld.sync.aligned` | 103f / 103a | 103f / 103a | 103f / 103a | 103f / 103a |
| <a id="probe-tmem-load-plain-561bd"></a>`tmem-load-plain` | `tcgen05.ld.sync.aligned.32x32b.x1.b32 {r0}, [r1] → tcgen05.wait::ld.sync.aligned` | 103f / 103a | 103f / 103a | 103f / 103a | 103f / 103a |

## 搬运、同步及原子

| 测试命题 | 精确变体或协议中参与的指令 | 12.9.0 | 12.9.1 | 13.1.1 | 13.2.0 |
|---|---|---|---|---|---|
| <a id="probe-atom-global-add-f32-6d2a5"></a>`atom.global.add.f32` | `atom.global.add.f32 r0, [b], r1` | 未测 | 未测 | 103 / 103f / 103a | 未测 |
| <a id="probe-atom-global-add-f64-35ae0"></a>`atom.global.add.f64` | `atom.global.add.f64 t, [b], c` | 未测 | 未测 | 103 / 103f / 103a | 未测 |
| <a id="probe-atom-shared-add-f32-83e22"></a>`atom.shared.add.f32` | `atom.shared.add.f32 r0, [r1], r2` | 未测 | 未测 | 103 / 103f / 103a | 未测 |
| <a id="probe-atom-shared-cluster-add-u32-0573c"></a>`atom.shared::cluster.add.u32` | `atom.shared::cluster.add.u32 r0, [r1], r2` | 未测 | 未测 | 103 / 103f / 103a | 未测 |
| <a id="probe-barrier-cluster-wait-0e2db"></a>`barrier.cluster.wait` | `barrier.cluster.wait.acquire` | 未测 | 未测 | 103 / 103f / 103a | 未测 |
| <a id="probe-barrier-red-popc-u32-7a9ce"></a>`barrier.red.popc.u32` | `bar.red.popc.u32 r0, 0, p` | 未测 | 未测 | 103 / 103f / 103a | 未测 |
| <a id="probe-clusterlaunchcontrol-query-cancel-91f12"></a>`clusterlaunchcontrol.query_cancel` | `clusterlaunchcontrol.query_cancel.is_canceled.pred.b128 p, q` | 未测 | 未测 | 103 / 103f / 103a | 未测 |
| <a id="probe-clusterlaunchcontrol-try-cancel-multicast-fb35d"></a>`clusterlaunchcontrol.try_cancel.multicast` | `clusterlaunchcontrol.try_cancel.async.shared::cta.mbarrier::complete_tx::bytes.multicast::cluster::all.b128 [r1], [r2]` | 未测 | 未测 | 103f / 103a | 未测 |
| <a id="probe-cp-reduce-async-bulk-add-1fdf6"></a>`cp.reduce.async.bulk.add` | `cp.reduce.async.bulk.global.shared::cta.bulk_group.add.u32 [b], [r1], 16` | 未测 | 未测 | 103 / 103f / 103a | 未测 |
| <a id="probe-discard-global-l2-f3b9b"></a>`discard.global.L2` | `discard.global.L2 [b], 128` | 未测 | 未测 | 103 / 103f / 103a | 未测 |
| <a id="probe-fence-mbarrier-init-release-cluster-a7d79"></a>`fence.mbarrier_init.release.cluster` | `fence.mbarrier_init.release.cluster` | 未测 | 未测 | 103 / 103f / 103a | 未测 |
| <a id="probe-fence-sc-sys-1efd7"></a>`fence.sc.sys` | `fence.sc.sys` | 未测 | 未测 | 103 / 103f / 103a | 未测 |
| <a id="probe-ldmatrix-x2-trans-272ec"></a>`ldmatrix.x2.trans` | `ldmatrix.sync.aligned.m8n8.x2.trans.shared.b16 {r0,r5}, [r1]` | 未测 | 未测 | 103 / 103f / 103a | 未测 |
| <a id="probe-mbarrier-arrive-shared-cluster-e97f6"></a>`mbarrier.arrive.shared::cluster` | `mbarrier.arrive.release.cluster.shared::cluster.b64 _, [r1]` | 未测 | 未测 | 103 / 103f / 103a | 未测 |
| <a id="probe-redux-sync-add-f32-9523b"></a>`redux.sync.add.f32` | `redux.sync.add.f32 r0,r1,0xffffffff` | 全拒 | 全拒 | 全拒 | 全拒 |
| <a id="probe-redux-sync-add-u32-e35f6"></a>`redux.sync.add.u32` | `redux.sync.add.u32 r0,r1,0xffffffff` | 103 / 103f / 103a | 103 / 103f / 103a | 103 / 103f / 103a | 103 / 103f / 103a |
| <a id="probe-redux-sync-max-abs-f32-5fecf"></a>`redux.sync.max.abs.f32` | `redux.sync.max.abs.f32 r0,r1,0xffffffff` | 103f / 103a | 103f / 103a | 103f / 103a | 103f / 103a |
| <a id="probe-redux-sync-max-f32-226c4"></a>`redux.sync.max.f32` | `redux.sync.max.f32 r0,r1,0xffffffff` | 103f / 103a | 103f / 103a | 103f / 103a | 103f / 103a |
| <a id="probe-stmatrix-x4-374cd"></a>`stmatrix.x4` | `stmatrix.sync.aligned.m8n8.x4.shared.b16 [r1],{r1,r2,r3,r4}` | 未测 | 未测 | 103 / 103f / 103a | 未测 |
| <a id="probe-tma-multicast-409f1"></a>`tma-multicast` | `cp.async.bulk.shared::cluster.global.mbarrier::complete_tx::bytes.multicast::cluster [r1],[b],4096,[r2],h1` | 103 / 103f / 103a | 103 / 103f / 103a | 103 / 103f / 103a | 103 / 103f / 103a |
| <a id="probe-tma-store-bulk-group-7d143"></a>`tma-store-bulk-group` | `cp.async.bulk.global.shared::cta.bulk_group [b],[r1],1024 → cp.async.bulk.commit_group → cp.async.bulk.wait_group.read 0` | 103 / 103f / 103a | 103 / 103f / 103a | 103 / 103f / 103a | 103 / 103f / 103a |
| <a id="probe-weak-cluster-store-c385b"></a>`weak-cluster-store` | `st.async.weak.shared::cluster.mbarrier::complete_tx::bytes.u32 [r1], r3,[r2]` | 未测 | 未测 | 103 / 103f / 103a | 未测 |

[返回SM103 专题](b300-blockscaled-mma.md#build-target) · [GPU Wiki 目录](../../README.md)
