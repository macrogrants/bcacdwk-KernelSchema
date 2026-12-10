# 历史原工况 · implementation

这些是旧稿中可以定位到原始物理区间的数值/源例。保留作者年代、卡型或前端范围；现有目标须按相应协议独立复查。

<a id="history-fa5f627ac1ffb8"></a> **nvidia/blackwell-geforce/any/cutedsl · cute-442-vendor-flash-attn-pitfalls**。在此旧稿的 `Initial vendor copy (3186 LoC forward-only)` 行，按其原表头读得 `time` `30 min`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cutedsl/cute-442-vendor-flash-attn-pitfalls.md@47–47`。

<a id="history-4fa50d4f3ae69b"></a> **nvidia/blackwell-geforce/any/cutedsl · cute-442-vendor-flash-attn-pitfalls**。在此旧稿的 `Shim P1 (ampere_helpers)` 行，按其原表头读得 `time` `30 min`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cutedsl/cute-442-vendor-flash-attn-pitfalls.md@48–48`。

<a id="history-fa91e844076804"></a> **nvidia/blackwell-geforce/any/cutedsl · cute-442-vendor-flash-attn-pitfalls**。在此旧稿的 `Shim P2 (get_smem_capacity_in_bytes)` 行，按其原表头读得 `time` `30 min`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cutedsl/cute-442-vendor-flash-attn-pitfalls.md@49–49`。

<a id="history-91730df83b4b66"></a> **nvidia/blackwell-geforce/any/cutedsl · cute-442-vendor-flash-attn-pitfalls**。在此旧稿的 `Shim P3 (cutlass.utils re-export + submodule register)` 行，按其原表头读得 `time` `1.5 hr`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cutedsl/cute-442-vendor-flash-attn-pitfalls.md@50–50`。

<a id="history-e0efcacebca470"></a> **nvidia/blackwell-geforce/any/cutedsl · cute-442-vendor-flash-attn-pitfalls**。在此旧稿的 `Diagnosis of P4 (private-name root cause)` 行，按其原表头读得 `time` `30 min`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cutedsl/cute-442-vendor-flash-attn-pitfalls.md@51–51`。

<a id="history-fcd78bcc7fc771"></a> **nvidia/blackwell-geforce/any/cutedsl · sm120-flash-attn-vllm-no-fast-path**。在此旧稿的 `memcpy ceiling for ~100 MB Q+K+V+O traffic on sm_120 (1099 GB/s)` 行，按其原表头读得 `Implied DRAM throughput` `1099 GB/s`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cutedsl/sm120-flash-attn-vllm-no-fast-path.md@13–13`。

<a id="history-e7e9aa49540f2e"></a> **nvidia/blackwell-geforce/any/cutedsl · sm120-flash-attn-vllm-no-fast-path**。在此旧稿的 `vllm.vllm_flash_attn.flash_attn_varlen_func` 行，按其原表头读得 `Implied DRAM throughput` `~60 GB/s effective`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cutedsl/sm120-flash-attn-vllm-no-fast-path.md@15–15`。

<a id="history-a42277a5a46956"></a> **nvidia/generic/any/cutedsl · cutedsl-inline-ptx-patterns**。旧稿中的操作和作用域分别为 `ldmatrix.sync.aligned.m8n8.x4.shared.b16`：一个 warp 共同从共享内存读矩阵 fragment 到寄存器。该形式的向量宽或重复数为 4；格式字段按拼写次序为 b16。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/cutedsl-inline-ptx-patterns.md@69–81`。

<a id="history-56e571e6e4b227"></a> **nvidia/generic/any/cutedsl · cutedsl-inline-ptx-patterns**。旧稿中的操作和作用域分别为 `ld.f32`：从指定地址空间读到寄存器。格式字段按拼写次序为 f32。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/cutedsl-inline-ptx-patterns.md@136–158`。

<a id="history-4219078b5e6f0e"></a> **nvidia/generic/any/cutedsl · cutedsl-inline-ptx-patterns**。旧稿中的操作和作用域分别为 `mma.sync.aligned.`：参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/cutedsl-inline-ptx-patterns.md@172–181`。

<a id="history-7064f0e2d2c88a"></a> **nvidia/generic/any/cutedsl · cutlass-fmha-mla**。在此旧稿的 `ResidualMask` 行，按其原表头读得 `Trip Count Optimization` `Last 1 tile masked when seqK % tileN != 0`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/cutlass-fmha-mla.md@197–197`。

<a id="history-a6f28b1f772772"></a> **nvidia/generic/any/cutedsl · cutlass-fmha-mla**。在此旧稿的 `Warp Organization` 行，按其原表头读得 `Hopper (SM90, Example 88)` `3 warp groups (1 load + 2 MMA)`, `Blackwell (SM100, Example 77)` `16 warps (5 roles)`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/cutlass-fmha-mla.md@293–293`。

<a id="history-4204168c9a63ac"></a> **nvidia/generic/any/cutedsl · cutlass-fmha-mla**。在此旧稿的 `Softmax Location` 行，按其原表头读得 `Blackwell (SM100, Example 77)` `Dedicated Softmax warp (2 groups × 4 warps)`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/cutlass-fmha-mla.md@294–294`。

<a id="history-69e93206c468a3"></a> **nvidia/generic/any/cutedsl · cutlass-fmha-mla**。在此旧稿的 `Pipeline Count` 行，按其原表头读得 `Hopper (SM90, Example 88)` `2 (Q + KV)`, `Blackwell (SM100, Example 77)` `6 (Q, KV, S0, S1, O, E)`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/cutlass-fmha-mla.md@297–297`。

<a id="history-dc1ba2575221f4"></a> **nvidia/generic/any/cutedsl · cutlass-fmha-mla**。在此旧稿的 `HeadDim Support` 行，按其原表头读得 `Hopper (SM90, Example 88)` `32, 64, 128, 256`, `Blackwell (SM100, Example 77)` `32, 64, 128`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/cutlass-fmha-mla.md@300–300`。

<a id="history-ff500f8ffd03e5"></a> **nvidia/generic/any/cutedsl · cutlass-tile-scheduling**。在此旧稿的 `void (default)` 行，按其原表头读得 `SM90` `PersistentTileSchedulerSm90`, `SM100/SM103` `PersistentTileSchedulerSm100`, `SM120` `PersistentTileSchedulerSm100`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/cutlass-tile-scheduling.md@25–25`。

<a id="history-8e85973f71d2c3"></a> **nvidia/generic/any/cutedsl · cutlass-tile-scheduling**。在此旧稿的 `PersistentScheduler` 行，按其原表头读得 `SM90` `PersistentTileSchedulerSm90`, `SM100/SM103` `PersistentTileSchedulerSm100`, `SM120` `PersistentTileSchedulerSm100`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/cutlass-tile-scheduling.md@26–26`。

<a id="history-1e833525c7c85e"></a> **nvidia/generic/any/cutedsl · cutlass-tile-scheduling**。在此旧稿的 `StreamKScheduler` 行，按其原表头读得 `SM90` `PersistentTileSchedulerSm90StreamK`, `SM100/SM103` `PersistentTileSchedulerSm100StreamK`, `SM120` `PersistentTileSchedulerSm100StreamK`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/cutlass-tile-scheduling.md@27–27`。

<a id="history-6e59f0c0889a17"></a> **nvidia/generic/any/cutedsl · cutlass-tile-scheduling**。在此旧稿的 `GroupScheduler` 行，按其原表头读得 `SM90` `PersistentTileSchedulerSm90Group`, `SM100/SM103` `PersistentTileSchedulerSm100Group`, `SM120` `PersistentTileSchedulerSm90Group`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/cutlass-tile-scheduling.md@28–28`。

<a id="history-806a6295f549e1"></a> **nvidia/generic/any/cutedsl · cutlass-tile-scheduling**。在此旧稿的 `DynamicPersistentScheduler` 行，按其原表头读得 `SM100/SM103` `PersistentTileSchedulerSm100`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/cutlass-tile-scheduling.md@29–29`。

<a id="history-f96fbd4971030f"></a> **nvidia/generic/any/cutedsl · cutlass-tile-scheduling**。在此旧稿的 `StaticPersistentScheduler` 行，按其原表头读得 `SM90` `PersistentTileSchedulerSm90`, `SM100/SM103` `StaticPersistentTileScheduler100`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/cutlass-tile-scheduling.md@30–30`。

<a id="history-fafacefe892a00"></a> **nvidia/generic/any/cutedsl · cutlass-tile-scheduling**。在此旧稿的 `Implementation class` 行，按其原表头读得 `SM90` `PersistentTileSchedulerSm90StreamK`, `SM100` `PersistentTileSchedulerSm100StreamK`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/cutlass-tile-scheduling.md@217–217`。

<a id="history-3a47933ca86345"></a> **nvidia/generic/any/cutedsl · cutlass-tile-scheduling**。在此旧稿的 `Base scheduler` 行，按其原表头读得 `SM90` `PersistentTileSchedulerSm90`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/cutlass-tile-scheduling.md@218–218`。

<a id="history-098de0c71552f5"></a> **nvidia/generic/any/cutedsl · cutlass-tile-scheduling**。在此旧稿的 `Implementation class` 行，按其原表头读得 `SM90` `PersistentTileSchedulerSm90Group`, `SM100` `PersistentTileSchedulerSm100Group`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/cutlass-tile-scheduling.md@286–286`。

[返回历史原工况 专题](historical-techniques.md#implementation) · [GPU Wiki 目录](../../README.md)
