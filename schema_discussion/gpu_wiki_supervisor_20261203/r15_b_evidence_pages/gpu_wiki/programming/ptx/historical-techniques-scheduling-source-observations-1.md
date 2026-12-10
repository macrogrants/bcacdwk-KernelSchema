# 历史原工况 · scheduling（1）

这些是旧稿中可以定位到原始物理区间的数值/源例。保留作者年代、卡型或前端范围；现有目标须按相应协议独立复查。

<a id="history-cb2237b27e375f"></a> **nvidia/generic/any/any · nvidia-ptx-mma-instructions**。旧稿中的操作和作用域分别为 `mma.sync`：参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。；`wgmma.mma_async`：warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。；`tcgen05.mma`：用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-mma-instructions.md@6–8`。

<a id="history-d12c7f3271ee57"></a> **nvidia/generic/any/any · nvidia-ptx-mma-instructions**。在此旧稿的 `m16n16k16` 行，按其原表头读得 `Shape` `m16n16k16`, `A/B Type` `f16`, `C/D Type` `f16/f32`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-mma-instructions.md@37–37`。

<a id="history-4d4fed92b03f23"></a> **nvidia/generic/any/any · nvidia-ptx-mma-instructions**。在此旧稿的 `m32n8k16` 行，按其原表头读得 `Shape` `m32n8k16`, `A/B Type` `f16`, `C/D Type` `f16/f32`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-mma-instructions.md@38–38`。

<a id="history-4a6cbc881454c7"></a> **nvidia/generic/any/any · nvidia-ptx-mma-instructions**。在此旧稿的 `m8n32k16` 行，按其原表头读得 `Shape` `m8n32k16`, `A/B Type` `f16`, `C/D Type` `f16/f32`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-mma-instructions.md@39–39`。

<a id="history-ef681a6610a1d2"></a> **nvidia/generic/any/any · nvidia-ptx-mma-instructions**。在此旧稿的 `m16n16k16` 行，按其原表头读得 `Shape` `m16n16k16`, `A/B Type` `bf16`, `C/D Type` `f32`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-mma-instructions.md@40–40`。

<a id="history-a758ebf148584f"></a> **nvidia/generic/any/any · nvidia-ptx-mma-instructions**。在此旧稿的 `m16n16k16` 行，按其原表头读得 `Shape` `m16n16k16`, `A/B Type` `tf32`, `C/D Type` `f32`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-mma-instructions.md@41–41`。

<a id="history-63d0eca4daf6fc"></a> **nvidia/generic/any/any · nvidia-ptx-mma-instructions**。在此旧稿的 `m16n16k8` 行，按其原表头读得 `Shape` `m16n16k8`, `A/B Type` `tf32`, `C/D Type` `f32`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-mma-instructions.md@42–42`。

<a id="history-b4bbc2ee249314"></a> **nvidia/generic/any/any · nvidia-ptx-mma-instructions**。在此旧稿的 `m16n16k16` 行，按其原表头读得 `Shape` `m16n16k16`, `A/B Type` `s8/u8`, `C/D Type` `s32`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-mma-instructions.md@43–43`。

<a id="history-446fb1c9463e39"></a> **nvidia/generic/any/any · nvidia-ptx-mma-instructions**。在此旧稿的 `m8n8k128` 行，按其原表头读得 `Shape` `m8n8k128`, `A/B Type` `b1`, `C/D Type` `s32`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-mma-instructions.md@44–44`。

<a id="history-7dfd291dde358b"></a> **nvidia/generic/any/any · nvidia-ptx-mma-instructions**。在此旧稿的 `m16n16k16` 行，按其原表头读得 `Shape` `m16n16k16`, `A/B Type` `s4/u4`, `C/D Type` `s32`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-mma-instructions.md@45–45`。

<a id="history-095f59d5f31c85"></a> **nvidia/generic/any/any · nvidia-ptx-mma-instructions**。在此旧稿的 `m8n8k4` 行，按其原表头读得 `Shape` `m8n8k4`, `A/B Type` `f64`, `C/D Type` `f64`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-mma-instructions.md@46–46`。

<a id="history-da45fc26403614"></a> **nvidia/generic/any/any · nvidia-ptx-mma-instructions**。旧稿中的操作和作用域分别为 `mma.sync.aligned.m8n8k16.row.col.s32.s8.s8.s32`：参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 8×8×16；格式字段按拼写次序为 s32, s8, s8, s32。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-mma-instructions.md@70–72`。

<a id="history-cfb1ff5f8b2ad8"></a> **nvidia/generic/any/any · nvidia-ptx-mma-instructions**。旧稿中的操作和作用域分别为 `mma.sync.aligned.m16n8k8.row.col.f32.f16.f16.f32`：参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×8；格式字段按拼写次序为 f32, f16, f16, f32。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-mma-instructions.md@74–76`。

<a id="history-61d88a41c4245a"></a> **nvidia/generic/any/any · nvidia-ptx-mma-instructions**。旧稿中的操作和作用域分别为 `mma.sync.aligned.m16n8k16.row.col.f32.f16.f16.f32`：参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×16；格式字段按拼写次序为 f32, f16, f16, f32。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-mma-instructions.md@84–86`。

<a id="history-0d73f3c16f1213"></a> **nvidia/generic/any/any · nvidia-ptx-mma-instructions**。旧稿中的操作和作用域分别为 `mma.sync.aligned.m16n8k16.row.col.f32.bf16.bf16.f32`：参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×16；格式字段按拼写次序为 f32, bf16, bf16, f32。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-mma-instructions.md@88–90`。

<a id="history-99bbafae91b5c3"></a> **nvidia/generic/any/any · nvidia-ptx-mma-instructions**。旧稿中的操作和作用域分别为 `mma.sync.aligned.m16n8k8.row.col.f32.tf32.tf32.f32`：参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×8；格式字段按拼写次序为 f32, tf32, tf32, f32。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-mma-instructions.md@92–94`。

<a id="history-b555790b8389d1"></a> **nvidia/generic/any/any · nvidia-ptx-mma-instructions**。旧稿中的操作和作用域分别为 `mma.sync.aligned.m8n8k4.row.col.f64.f64.f64.f64`：参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 8×8×4；格式字段按拼写次序为 f64, f64, f64, f64。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-mma-instructions.md@96–98`。

<a id="history-97aa8464ba84a1"></a> **nvidia/generic/any/any · nvidia-ptx-mma-instructions**。旧稿中的操作和作用域分别为 `mma.sync.aligned.m16n8k32.row.col.s32.s8.s8.s32`：参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×32；格式字段按拼写次序为 s32, s8, s8, s32。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-mma-instructions.md@100–102`。

<a id="history-00e2c5bac10cbb"></a> **nvidia/generic/any/any · nvidia-ptx-mma-instructions**。旧稿中的操作和作用域分别为 `mma.sync.aligned.m16n8k32.row.col.f32.e4m3.e4m3.f32`：参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×32；格式字段按拼写次序为 f32, e4m3, e4m3, f32。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-mma-instructions.md@108–110`。

<a id="history-2841d29521d9f7"></a> **nvidia/generic/any/any · nvidia-ptx-mma-instructions**。旧稿中的操作和作用域分别为 `mma.sync.aligned.m16n8k32.row.col.f32.e5m2.e4m3.f32`：参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×32；格式字段按拼写次序为 f32, e5m2, e4m3, f32。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-mma-instructions.md@112–114`。

<a id="history-4ea9271a9d55c3"></a> **nvidia/generic/any/any · nvidia-ptx-mma-instructions**。旧稿中的操作和作用域分别为 `wgmma.fence.sync.aligned`：warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-mma-instructions.md@142–143`。

<a id="history-bfee51c0e0b5a2"></a> **nvidia/generic/any/any · nvidia-ptx-mma-instructions**。旧稿中的操作和作用域分别为 `wgmma.mma_async.sync.aligned.m64n128k16.f32.f16.f16`：warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×128×16；格式字段按拼写次序为 f32, f16, f16。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-mma-instructions.md@145–151`。

<a id="history-d7f7b9efd0e8fb"></a> **nvidia/generic/any/any · nvidia-ptx-mma-instructions**。旧稿中的操作和作用域分别为 `wgmma.commit_group.sync.aligned`：warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-mma-instructions.md@153–154`。

<a id="history-2d735d3261d566"></a> **nvidia/generic/any/any · nvidia-ptx-mma-instructions**。旧稿中的操作和作用域分别为 `wgmma.wait_group.sync.aligned`：warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-mma-instructions.md@156–157`。

<a id="history-577e8f6782aff9"></a> **nvidia/generic/any/any · nvidia-ptx-mma-instructions**。在此旧稿的 `64` 行，按其原表头读得 `A/B Type` `f16`, `D Type` `f16/f32`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-mma-instructions.md@164–164`。

<a id="history-24f8646804947e"></a> **nvidia/generic/any/any · nvidia-ptx-mma-instructions**。在此旧稿的 `64` 行，按其原表头读得 `A/B Type` `bf16`, `D Type` `f32`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-mma-instructions.md@165–165`。

<a id="history-32487ed466870f"></a> **nvidia/generic/any/any · nvidia-ptx-mma-instructions**。在此旧稿的 `64` 行，按其原表头读得 `A/B Type` `tf32`, `D Type` `f32`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-mma-instructions.md@166–166`。

<a id="history-efdd906ab3c0d8"></a> **nvidia/generic/any/any · nvidia-ptx-mma-instructions**。在此旧稿的 `64` 行，按其原表头读得 `A/B Type` `e4m3/e5m2`, `D Type` `f16/f32`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-mma-instructions.md@167–167`。

<a id="history-9d632f611d2e67"></a> **nvidia/generic/any/any · nvidia-ptx-mma-instructions**。在此旧稿的 `64` 行，按其原表头读得 `A/B Type` `s8/u8`, `D Type` `s32`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-mma-instructions.md@168–168`。

<a id="history-3e70b6119905dc"></a> **nvidia/generic/any/any · nvidia-ptx-mma-instructions**。在此旧稿的 `64` 行，按其原表头读得 `A/B Type` `e4m3/e5m2`, `D Type` `f16/f32`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-mma-instructions.md@169–169`。

<a id="history-3e4849203e39ab"></a> **nvidia/generic/any/any · nvidia-ptx-mma-instructions**。旧稿中的操作和作用域分别为 `wgmma.mma_async.sync.aligned.m64n128k16.f32.f16.f16`：warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×128×16；格式字段按拼写次序为 f32, f16, f16。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-mma-instructions.md@176–178`。

<a id="history-675e2301877590"></a> **nvidia/generic/any/any · nvidia-ptx-mma-instructions**。旧稿中的操作和作用域分别为 `wgmma.mma_async.sync.aligned.m64n128k16.f32.f16.f16`：warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×128×16；格式字段按拼写次序为 f32, f16, f16。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-mma-instructions.md@180–182`。

<a id="history-2e2446a121baf2"></a> **nvidia/generic/any/any · nvidia-ptx-mma-instructions**。旧稿中的操作和作用域分别为 `wgmma.fence.sync.aligned`：warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-mma-instructions.md@199–202`。

<a id="history-e01302df09badb"></a> **nvidia/generic/any/any · nvidia-ptx-mma-instructions**。旧稿中的操作和作用域分别为 `wgmma.commit_group.sync.aligned`：warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。；`cp.async.commit_group`：异步发起复制；按方向及 completion 形式确定何时可读目的区域。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-mma-instructions.md@204–206`。

<a id="history-ce92d36dfb7584"></a> **nvidia/generic/any/any · nvidia-ptx-mma-instructions**。旧稿中的操作和作用域分别为 `wgmma.wait_group.sync.aligned`：warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-mma-instructions.md@208–210`。

<a id="history-c64c8aadfb24ee"></a> **nvidia/generic/any/any · nvidia-ptx-mma-instructions**。旧稿中的操作和作用域分别为 `tcgen05.alloc`：以列为单位申请 TMEM，遵循相应 CTA group 的参与要求。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-mma-instructions.md@222–223`。

<a id="history-4225727829d923"></a> **nvidia/generic/any/any · nvidia-ptx-mma-instructions**。旧稿中的操作和作用域分别为 `tcgen05.fence::before_thread_sync`：第五代 Tensor Core 操作，按次级操作选择 Tensor Memory、描述符或 barrier。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-mma-instructions.md@225–227`。

<a id="history-892fff167aaff7"></a> **nvidia/generic/any/any · nvidia-ptx-mma-instructions**。旧稿中的操作和作用域分别为 `tcgen05.mma.cta_group::1.kind::f16`：用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 1 个 CTA。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-mma-instructions.md@229–231`。

<a id="history-f8ac1920b04448"></a> **nvidia/generic/any/any · nvidia-ptx-mma-instructions**。旧稿中的操作和作用域分别为 `tcgen05.commit.cta_group::1`：将 issuing thread 先前的同组异步 tcgen 工作关联到 mbarrier。参与组含 1 个 CTA。；`tcgen05.wait.cta_group::1`：等待对应 TMEM 读或写队列；必须选择与待消费动作相符的方向。参与组含 1 个 CTA。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-mma-instructions.md@233–235`。

<a id="history-f9ba666a683bc5"></a> **nvidia/generic/any/any · nvidia-ptx-mma-instructions**。旧稿中的操作和作用域分别为 `tcgen05.ld`：按 warp 所选访问形状将 TMEM 读入寄存器。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-mma-instructions.md@237–238`。

<a id="history-58f3ed1c8cb771"></a> **nvidia/generic/any/any · nvidia-ptx-mma-instructions**。旧稿中的操作和作用域分别为 `tcgen05.dealloc`：按申请时的地址、列数及参与协议归还 TMEM。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-mma-instructions.md@240–241`。

<a id="history-f246514a9348a6"></a> **nvidia/generic/any/any · nvidia-ptx-mma-instructions**。在此旧稿的 `f16` 行，按其原表头读得 `A/B Type` `f16, bf16`, `Accumulator` `f32`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-mma-instructions.md@248–248`。

<a id="history-2151c169563753"></a> **nvidia/generic/any/any · nvidia-ptx-mma-instructions**。在此旧稿的 `tf32` 行，按其原表头读得 `A/B Type` `tf32`, `Accumulator` `f32`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-mma-instructions.md@249–249`。

<a id="history-4f49a46fdd3095"></a> **nvidia/generic/any/any · nvidia-ptx-mma-instructions**。在此旧稿的 `f8f6f4` 行，按其原表头读得 `A/B Type` `e4m3, e5m2, e2m3, e3m2, e2m1`, `Accumulator` `f32`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-mma-instructions.md@250–250`。

<a id="history-399d57cb52fe94"></a> **nvidia/generic/any/any · nvidia-ptx-mma-instructions**。在此旧稿的 `i8` 行，按其原表头读得 `A/B Type` `s8, u8`, `Accumulator` `s32`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-mma-instructions.md@251–251`。

<a id="history-6b276720763732"></a> **nvidia/generic/any/any · nvidia-ptx-mma-instructions**。在此旧稿的 `mxf8` 行，按其原表头读得 `A/B Type` `MX FP8`, `Accumulator` `f32`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-mma-instructions.md@252–252`。

<a id="history-5a443433b07a9a"></a> **nvidia/generic/any/any · nvidia-ptx-mma-instructions**。在此旧稿的 `mxf4` 行，按其原表头读得 `A/B Type` `MX FP4`, `Accumulator` `f32`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-mma-instructions.md@253–253`。

<a id="history-f8ac0d06b17ebe"></a> **nvidia/generic/any/any · nvidia-ptx-mma-instructions**。在此旧稿的 `mxf4nvf4` 行，按其原表头读得 `A/B Type` `MX FP4 NV`, `Accumulator` `f32`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-mma-instructions.md@254–254`。

<a id="history-165da82e3876b4"></a> **nvidia/generic/any/any · nvidia-ptx-mma-instructions**。旧稿中的操作和作用域分别为 `tcgen05.mma.cta_group::1.kind::f16`：用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 1 个 CTA。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-mma-instructions.md@259–260`。

<a id="history-ce64dc22bb3170"></a> **nvidia/generic/any/any · nvidia-ptx-mma-instructions**。旧稿中的操作和作用域分别为 `tcgen05.mma.cta_group::2.kind::f16`：用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 2 个 CTA。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-mma-instructions.md@262–263`。

<a id="history-e4789b6c01a8d3"></a> **nvidia/generic/any/any · nvidia-ptx-mma-instructions**。旧稿中的操作和作用域分别为 `tcgen05.alloc`：以列为单位申请 TMEM，遵循相应 CTA group 的参与要求。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-mma-instructions.md@269–270`。

<a id="history-8d218e9360ca2a"></a> **nvidia/generic/any/any · nvidia-ptx-mma-instructions**。旧稿中的操作和作用域分别为 `tcgen05.dealloc`：按申请时的地址、列数及参与协议归还 TMEM。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-mma-instructions.md@272–273`。

<a id="history-8c04df9e3027b0"></a> **nvidia/generic/any/any · nvidia-ptx-mma-instructions**。旧稿中的操作和作用域分别为 `tcgen05.ld`：按 warp 所选访问形状将 TMEM 读入寄存器。；`tcgen05.ld.16x256b`：按 warp 所选访问形状将 TMEM 读入寄存器。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-mma-instructions.md@275–277`。

<a id="history-bc5541393aad59"></a> **nvidia/generic/any/any · nvidia-ptx-mma-instructions**。旧稿中的操作和作用域分别为 `tcgen05.st`：按 warp 所选访问形状将寄存器数据存入 TMEM。；`tcgen05.st.16x32b`：按 warp 所选访问形状将寄存器数据存入 TMEM。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-mma-instructions.md@279–281`。

<a id="history-6dc41bee6c85fb"></a> **nvidia/generic/any/any · nvidia-ptx-mma-instructions**。旧稿中的操作和作用域分别为 `tcgen05.st.shared::cluster`：按 warp 所选访问形状将寄存器数据存入 TMEM。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-mma-instructions.md@283–284`。

<a id="history-0c47920e33b293"></a> **nvidia/generic/any/any · nvidia-ptx-mma-instructions**。旧稿中的操作和作用域分别为 `mma.sync`：参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。；`mma.sync.aligned.m16n8k32.row.col.f32.f16.f16.f32`：参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×32；格式字段按拼写次序为 f32, f16, f16, f32。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-mma-instructions.md@296–299`。

<a id="history-1a47b17e4d1686"></a> **nvidia/generic/any/any · nvidia-ptx-mma-instructions**。旧稿中的操作和作用域分别为 `wgmma.mma_async.sp.sync.aligned.m64n128k32.f32.f16.f16`：warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×128×32；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, f16, f16。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-mma-instructions.md@301–305`。

<a id="history-b8d0f7f6495da9"></a> **nvidia/generic/any/any · nvidia-ptx-mma-instructions**。在此旧稿的 `SM70 (Volta)` 行，按其原表头读得 `FP16 TFLOPS (typical)` `~125`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-mma-instructions.md@324–324`。

<a id="history-1b7fcb81ca4d27"></a> **nvidia/generic/any/any · nvidia-ptx-mma-instructions**。在此旧稿的 `SM75 (Turing)` 行，按其原表头读得 `FP16 TFLOPS (typical)` `~130`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-mma-instructions.md@325–325`。

<a id="history-bd7d5e307749e8"></a> **nvidia/generic/any/any · nvidia-ptx-mma-instructions**。在此旧稿的 `SM80 (Ampere)` 行，按其原表头读得 `FP16 TFLOPS (typical)` `~312`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-mma-instructions.md@326–326`。

<a id="history-305642f9b6fe00"></a> **nvidia/generic/any/any · nvidia-ptx-mma-instructions**。在此旧稿的 `SM89 (Ada)` 行，按其原表头读得 `FP16 TFLOPS (typical)` `~660`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-mma-instructions.md@327–327`。

<a id="history-f06fcfd6c8d957"></a> **nvidia/generic/any/any · nvidia-ptx-mma-instructions**。在此旧稿的 `SM90 (Hopper)` 行，按其原表头读得 `FP16 TFLOPS (typical)` `~990`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-mma-instructions.md@328–328`。

<a id="history-47071672dbe053"></a> **nvidia/generic/any/any · nvidia-ptx-mma-instructions**。在此旧稿的 `SM100 (Blackwell)` 行，按其原表头读得 `FP16 TFLOPS (typical)` `~2500+`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-mma-instructions.md@329–329`。

<a id="history-9926306edff0dc"></a> **nvidia/generic/any/any · nvidia-ptx-mma-instructions**。旧稿中的操作和作用域分别为 `stmatrix.sync.aligned.m8n8.x4.shared.b16`：一个 warp 将寄存器矩阵 fragment 写到共享内存。该形式的向量宽或重复数为 4；格式字段按拼写次序为 b16。；`stmatrix.sync.aligned.m8n8.x4.trans.shared.b16`：一个 warp 将寄存器矩阵 fragment 写到共享内存。使用转置片段布局；该形式的向量宽或重复数为 4；格式字段按拼写次序为 b16。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-mma-instructions.md@335–337`。

<a id="history-94f7b2deb8ff6b"></a> **nvidia/generic/any/any · nvidia-ptx-mma-instructions**。旧稿中的操作和作用域分别为 `ldmatrix.sync.aligned.m16n8.x1.shared.b8`：一个 warp 共同从共享内存读矩阵 fragment 到寄存器。该形式的向量宽或重复数为 1；格式字段按拼写次序为 b8。；`ldmatrix.sync.aligned.m16n8.x2.shared.b8`：一个 warp 共同从共享内存读矩阵 fragment 到寄存器。该形式的向量宽或重复数为 2；格式字段按拼写次序为 b8。；`ldmatrix.sync.aligned.m16n8.x4.shared.b8`：一个 warp 共同从共享内存读矩阵 fragment 到寄存器。该形式的向量宽或重复数为 4；格式字段按拼写次序为 b8。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-mma-instructions.md@339–342`。

[返回历史原工况 专题](historical-techniques.md#scheduling) · [GPU Wiki 目录](../../README.md)
