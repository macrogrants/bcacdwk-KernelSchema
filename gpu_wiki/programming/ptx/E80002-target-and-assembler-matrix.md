# E80002　SM103 指令形式与汇编目标

generic `sm_103`、family `sm_103f`、specific `sm_103a` 接受的 PTX 集合不同；ISA 版本、`ptxas` 版本、完整指令形态与操作数均属于判定条件。下表按 `ptxas 12.9.0 / 12.9.1 / 13.1.1 / 13.2.0` 逐项列出通过的目标（例如 `13.1.1` 下 `cvt.rn.satfinite.e2m1x2.f32` 仅 `103f/103a` 接受、`103` 拒绝；`add.rn.f32x2` 在四版三目标均接受）。标 `全拒` 表示三目标均拒绝，标 `未测` 表示该版本未覆盖、不可外推。

适用条件为 PTX，按确切 ptxas、ISA、输入形态区分接受和拒绝；无 GPU 实测。

[可离线组装的完整模块](../../examples/disassembly/blockscaled.ptx)

<a id="contract"></a>

## 输入和验证

自测某条指令时，使用完整 `.entry` 文件每次只改 target 或指令本身，直接运行 `ptxas` 并保存 stderr 与退出码，再用 `cuobjdump` 核对 cubin 中实际保留的机器指令；区分“旧版不识别 `.version`”“操作数或目标非法”和“合法但被静态死代码消除（DCE）”三类情形。仓内教学模块的 VS16 组 1 指令在 CUDA 13.1.115 下只切 `.target` 与 `ptxas -arch`：`sm_103` 被拒，`sm_103f` 与 `sm_103a` 均产出 1 处 `UTCOMMA.BLOCK16`（函数相对偏移 `0xb0`）。同一 family 目标在 CUTLASS DSL 4.4.0 中会先触发 Python 前端白名单拦截。[DSL 的 103f/103a 选择](../cute-dsl/E70001-blockscaled-gemm-reference.md#compile-target)

<a id="detail-2"></a>

## 表示、变换与标量运算

| 测试命题 | 精确变体或协议中参与的指令 | 12.9.0 | 12.9.1 | 13.1.1 | 13.2.0 |
| --- | --- | --- | --- | --- | --- |
| `add.f32x2` | `add.rn.f32x2 t,b,c` | 103 / 103f / 103a | 103 / 103f / 103a | 103 / 103f / 103a | 103 / 103f / 103a |
| `cvt.f32.bf16` | `cvt.f32.bf16 r0, h1` | 未测 | 未测 | 103 / 103f / 103a | 未测 |
| `cvt.rn.bf16.f32` | `cvt.rn.bf16.f32 h0, r1` | 未测 | 未测 | 103 / 103f / 103a | 未测 |
| `cvt.rn.satfinite.e2m1x2.f32` | `cvt.rn.satfinite.e2m1x2.f32 u, r1, r2` | 未测 | 未测 | 103f / 103a | 未测 |
| `cvt.rn.satfinite.e4m3x2.f32` | `cvt.rn.satfinite.e4m3x2.f32 h0, r1, r2` | 未测 | 未测 | 103 / 103f / 103a | 未测 |
| `cvt.rp.satfinite.ue8m0x2.f32` | `cvt.rp.satfinite.ue8m0x2.f32 h0, r1, r2` | 未测 | 未测 | 103f / 103a | 未测 |
| `cvt.rs.bf16x2.f32` | `cvt.rs.bf16x2.f32 r0, r1,r2,r3` | 未测 | 未测 | 103a | 未测 |
| `fma.f32x2` | `fma.rn.f32x2 t,b,c,d` | 103 / 103f / 103a | 103 / 103f / 103a | 103 / 103f / 103a | 103 / 103f / 103a |
| `max.f32x2` | `max.f32x2 t,b,c` | 全拒 | 全拒 | 全拒 | 全拒 |
| `movmatrix.m8n8.trans.b16` | `movmatrix.sync.aligned.m8n8.trans.b16 r0, r1` | 未测 | 未测 | 103 / 103f / 103a | 未测 |
| `mul.f32x2` | `mul.rn.f32x2 t,b,c` | 103 / 103f / 103a | 103 / 103f / 103a | 103 / 103f / 103a | 103 / 103f / 103a |
| `sub.f32x2` | `sub.rn.f32x2 t,b,c` | 103 / 103f / 103a | 103 / 103f / 103a | 103 / 103f / 103a | 103 / 103f / 103a |
| `tma-load-2d` | `cp.async.bulk.tensor.2d.shared::cluster.global.mbarrier::complete_tx::bytes [r1],[b,{r2,r3}],[r4]` | 103 / 103f / 103a | 103 / 103f / 103a | 103 / 103f / 103a | 103 / 103f / 103a |
| `tma-load-linear-1k` | `cp.async.bulk.shared::cluster.global.mbarrier::complete_tx::bytes [r1],[b],1024,[r2]` | 103 / 103f / 103a | 103 / 103f / 103a | 103 / 103f / 103a | 103 / 103f / 103a |

<a id="probe-tma-load-linear-1k-dce5f"></a>

## MMA、TMEM 与寄存器读回

| 测试命题 | 精确变体或协议中参与的指令 | 12.9.0 | 12.9.1 | 13.1.1 | 13.2.0 |
| --- | --- | --- | --- | --- | --- |
| `alloc-protocol-1` | `tcgen05.alloc.cta_group::1.sync.aligned.shared::cta.b32；tcgen05.relinquish_alloc_permit.cta_group::1.sync.aligned；ld.shared.b32；tcgen05.dealloc.cta_group::1.sync.aligned.b32` | 103f / 103a | 103f / 103a | 103f / 103a | 103f / 103a |
| `alloc-protocol-2` | `tcgen05.alloc.cta_group::2.sync.aligned.shared::cta.b32；tcgen05.relinquish_alloc_permit.cta_group::2.sync.aligned；ld.shared.b32；tcgen05.dealloc.cta_group::2.sync.aligned.b32` | 103f / 103a | 103f / 103a | 103f / 103a | 103f / 103a |
| `mma-ashift-2cta` | `tcgen05.mma.cta_group::2.kind::f16.ashift [r1],[r2],b,r9,p` | 103f / 103a | 103f / 103a | 103f / 103a | 103f / 103a |
| `mma-ashift-discard` | `tcgen05.mma.cta_group::1.kind::f16.ashift.collector::a::discard [r1],[r2],b,r9,p` | 103f / 103a | 103f / 103a | 103f / 103a | 103f / 103a |
| `mma-ashift-fill` | `tcgen05.mma.cta_group::1.kind::f16.ashift.collector::a::fill [r1],[r2],b,r9,p` | 全拒 | 全拒 | 全拒 | 全拒 |
| `mma-ashift-lastuse` | `tcgen05.mma.cta_group::1.kind::f16.ashift.collector::a::lastuse [r1],[r2],b,r9,p` | 103f / 103a | 103f / 103a | 103f / 103a | 103f / 103a |
| `mma-ashift-use-invalid` | `tcgen05.mma.cta_group::1.kind::f16.ashift.collector::a::use [r1],[r2],b,r9,p` | 全拒 | 全拒 | 全拒 | 全拒 |
| `mma-f8f6f4-D-f16` | `tcgen05.mma.cta_group::1.kind::f8f6f4 [r1],c,b,r9,p` | 103f / 103a | 103f / 103a | 103f / 103a | 103f / 103a |
| `mma-f8f6f4-D-f32` | `tcgen05.mma.cta_group::1.kind::f8f6f4 [r1],c,b,r9,p` | 103f / 103a | 103f / 103a | 103f / 103a | 103f / 103a |
| `mma-i8` | `tcgen05.mma.cta_group::1.kind::i8 [r1],[r2],b,r9,p` | 全拒 | 全拒 | 全拒 | 全拒 |
| `mma-plus-separate-shift` | `tcgen05.mma.cta_group::1.kind::f16 [r1],[r2],b,r9,p → tcgen05.shift.cta_group::1.down [r2]` | 103a | 103a | 103a | 103a |
| `mma-ss-ashift-invalid` | `tcgen05.mma.cta_group::1.kind::f16.ashift [r1],c,b,r9,p` | 全拒 | 全拒 | 全拒 | 全拒 |
| `mma-ts-control` | `tcgen05.mma.cta_group::1.kind::f16 [r1],[r2],b,r9,p` | 103f / 103a | 103f / 103a | 103f / 103a | 103f / 103a |
| `mma-ws-ashift-invalid` | `tcgen05.mma.ws.cta_group::1.kind::f16.ashift [r1],[r2],b,r9,p` | 全拒 | 全拒 | 全拒 | 全拒 |
| `mma.sync.m16n8k16` | `mma.sync.aligned.m16n8k16.row.col.f32.f16.f16.f32 {r5,r6,r7,r8},{r1,r2,r3,r4},{r1,r2},{r1,r2,r3,r4}` | 未测 | 未测 | 103 / 103f / 103a | 未测 |
| `mma.sync.m16n8k256.b1` | `mma.sync.aligned.m16n8k256.row.col.s32.b1.b1.s32.xor.popc {r5,r6,r7,r8},{r1,r2,r3,r4},{r1,r2},{r1,r2,r3,r4}` | 未测 | 未测 | 103 / 103f / 103a | 未测 |
| `mma.sync.m16n8k32.e4m3` | `mma.sync.aligned.m16n8k32.row.col.f32.e4m3.e4m3.f32 {r5,r6,r7,r8},{r1,r2,r3,r4},{r1,r2},{r1,r2,r3,r4}` | 未测 | 未测 | 103 / 103f / 103a | 未测 |
| `mma.sync.m16n8k32.s8` | `mma.sync.aligned.m16n8k32.row.col.s32.s8.s8.s32 {r5,r6,r7,r8},{r1,r2,r3,r4},{r1,r2},{r1,r2,r3,r4}` | 未测 | 未测 | 103 / 103f / 103a | 未测 |
| `tcgen05.commit.cta_group::2.multicast` | `tcgen05.commit.cta_group::2.mbarrier::arrive::one.shared::cluster.multicast::cluster.b64 [r1],h1` | 未测 | 未测 | 103f / 103a | 未测 |
| `tcgen05.cp` | `tcgen05.cp.cta_group::1.128x256b [r1],b` | 未测 | 未测 | 103f / 103a | 未测 |
| `tcgen05.fence` | `tcgen05.fence::before_thread_sync` | 未测 | 未测 | 103f / 103a | 未测 |
| `tcgen05.fence::after_thread_sync` | `tcgen05.fence::after_thread_sync` | 未测 | 未测 | 103f / 103a | 未测 |
| `tcgen05.mma.ashift` | `tcgen05.mma.cta_group::1.kind::f16.ashift [r1],[r2],b,r9,p` | 103f / 103a | 103f / 103a | 103f / 103a | 103f / 103a |
| `tcgen05.mma.cta_group::2` | `tcgen05.mma.cta_group::2.kind::f16 [r1],[r2],b,r9,p` | 103f / 103a | 103f / 103a | 103f / 103a | 103f / 103a |
| `tcgen05.shift.cta_group::1.down` | `tcgen05.shift.cta_group::1.down [r2]` | 103a | 103a | 103a | 103a |
| `tcgen05.wait` | `tcgen05.wait::ld.sync.aligned` | 未测 | 未测 | 103f / 103a | 未测 |
| `tmem-load-pack` | `tcgen05.ld.sync.aligned.32x32b.x1.pack::16b.b32 {r0}, [r1] → tcgen05.wait::ld.sync.aligned` | 103f / 103a | 103f / 103a | 103f / 103a | 103f / 103a |
| `tmem-load-plain` | `tcgen05.ld.sync.aligned.32x32b.x1.b32 {r0}, [r1] → tcgen05.wait::ld.sync.aligned` | 103f / 103a | 103f / 103a | 103f / 103a | 103f / 103a |

<a id="probe-tmem-load-plain-561bd"></a>

## 搬运、同步及原子

| 测试命题 | 精确变体或协议中参与的指令 | 12.9.0 | 12.9.1 | 13.1.1 | 13.2.0 |
| --- | --- | --- | --- | --- | --- |
| `atom.global.add.f32` | `atom.global.add.f32 r0, [b], r1` | 未测 | 未测 | 103 / 103f / 103a | 未测 |
| `atom.global.add.f64` | `atom.global.add.f64 t, [b], c` | 未测 | 未测 | 103 / 103f / 103a | 未测 |
| `atom.shared.add.f32` | `atom.shared.add.f32 r0, [r1], r2` | 未测 | 未测 | 103 / 103f / 103a | 未测 |
| `atom.shared::cluster.add.u32` | `atom.shared::cluster.add.u32 r0, [r1], r2` | 未测 | 未测 | 103 / 103f / 103a | 未测 |
| `barrier.cluster.wait` | `barrier.cluster.wait.acquire` | 未测 | 未测 | 103 / 103f / 103a | 未测 |
| `barrier.red.popc.u32` | `bar.red.popc.u32 r0, 0, p` | 未测 | 未测 | 103 / 103f / 103a | 未测 |
| `clusterlaunchcontrol.query_cancel` | `clusterlaunchcontrol.query_cancel.is_canceled.pred.b128 p, q` | 未测 | 未测 | 103 / 103f / 103a | 未测 |
| `clusterlaunchcontrol.try_cancel.multicast` | `clusterlaunchcontrol.try_cancel.async.shared::cta.mbarrier::complete_tx::bytes.multicast::cluster::all.b128 [r1], [r2]` | 未测 | 未测 | 103f / 103a | 未测 |
| `cp.reduce.async.bulk.add` | `cp.reduce.async.bulk.global.shared::cta.bulk_group.add.u32 [b], [r1], 16` | 未测 | 未测 | 103 / 103f / 103a | 未测 |
| `discard.global.L2` | `discard.global.L2 [b], 128` | 未测 | 未测 | 103 / 103f / 103a | 未测 |
| `fence.mbarrier_init.release.cluster` | `fence.mbarrier_init.release.cluster` | 未测 | 未测 | 103 / 103f / 103a | 未测 |
| `fence.sc.sys` | `fence.sc.sys` | 未测 | 未测 | 103 / 103f / 103a | 未测 |
| `ldmatrix.x2.trans` | `ldmatrix.sync.aligned.m8n8.x2.trans.shared.b16 {r0,r5}, [r1]` | 未测 | 未测 | 103 / 103f / 103a | 未测 |
| `mbarrier.arrive.shared::cluster` | `mbarrier.arrive.release.cluster.shared::cluster.b64 _, [r1]` | 未测 | 未测 | 103 / 103f / 103a | 未测 |
| `redux.sync.add.f32` | `redux.sync.add.f32 r0,r1,0xffffffff` | 全拒 | 全拒 | 全拒 | 全拒 |
| `redux.sync.add.u32` | `redux.sync.add.u32 r0,r1,0xffffffff` | 103 / 103f / 103a | 103 / 103f / 103a | 103 / 103f / 103a | 103 / 103f / 103a |
| `redux.sync.max.abs.f32` | `redux.sync.max.abs.f32 r0,r1,0xffffffff` | 103f / 103a | 103f / 103a | 103f / 103a | 103f / 103a |
| `redux.sync.max.f32` | `redux.sync.max.f32 r0,r1,0xffffffff` | 103f / 103a | 103f / 103a | 103f / 103a | 103f / 103a |
| `stmatrix.x4` | `stmatrix.sync.aligned.m8n8.x4.shared.b16 [r1],{r1,r2,r3,r4}` | 未测 | 未测 | 103 / 103f / 103a | 未测 |
| `tma-multicast` | `cp.async.bulk.shared::cluster.global.mbarrier::complete_tx::bytes.multicast::cluster [r1],[b],4096,[r2],h1` | 103 / 103f / 103a | 103 / 103f / 103a | 103 / 103f / 103a | 103 / 103f / 103a |
| `tma-store-bulk-group` | `cp.async.bulk.global.shared::cta.bulk_group [b],[r1],1024 → cp.async.bulk.commit_group → cp.async.bulk.wait_group.read 0` | 103 / 103f / 103a | 103 / 103f / 103a | 103 / 103f / 103a | 103 / 103f / 103a |
| `weak-cluster-store` | `st.async.weak.shared::cluster.mbarrier::complete_tx::bytes.u32 [r1], r3,[r2]` | 未测 | 未测 | 103 / 103f / 103a | 未测 |

## 相关条目

[tcgen05 block-scaled MMA 的操作数和尺度](E80001-blockscaled-mma-operands.md) · [同一 cubin 的函数和相对 PC](../sass/E90001-cubin-function-offsets.md)
