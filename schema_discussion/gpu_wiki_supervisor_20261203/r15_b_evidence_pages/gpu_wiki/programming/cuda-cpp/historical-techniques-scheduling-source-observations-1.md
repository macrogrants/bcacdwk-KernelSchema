# 历史原工况 · scheduling（1）

这些是旧稿中可以定位到原始物理区间的数值/源例。保留作者年代、卡型或前端范围；现有目标须按相应协议独立复查。

<a id="history-427c831c41f859"></a> **generic/generic/any/any · cuda-performance-fundamentals**。在此旧稿的 `Registers` 行，按其原表头读得 `Latency (GPU cycles)` `0–1`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/generic/ref-docs/cuda-performance-fundamentals.md@360–360`。

<a id="history-dca8ecb9620290"></a> **generic/generic/any/any · cuda-performance-fundamentals**。在此旧稿的 `Shared Memory / L1` 行，按其原表头读得 `Storage Type` `Shared Memory / L1`, `Latency (GPU cycles)` `~20–30`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/generic/ref-docs/cuda-performance-fundamentals.md@361–361`。

<a id="history-fe4272d53220f2"></a> **generic/generic/any/any · cuda-performance-fundamentals**。在此旧稿的 `L2 Cache` 行，按其原表头读得 `Storage Type` `L2 Cache`, `Latency (GPU cycles)` `~200`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/generic/ref-docs/cuda-performance-fundamentals.md@362–362`。

<a id="history-4d5808090364b4"></a> **generic/generic/any/any · cuda-performance-fundamentals**。在此旧稿的 `Global Memory (HBM)` 行，按其原表头读得 `Latency (GPU cycles)` `~400–800+`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/generic/ref-docs/cuda-performance-fundamentals.md@363–363`。

<a id="history-8a79c785d41162"></a> **generic/generic/any/any · cuda-performance-fundamentals**。在此旧稿的 `PCIe Gen4 x16` 行，按其原表头读得 `Interconnect Type` `PCIe Gen4 x16`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/generic/ref-docs/cuda-performance-fundamentals.md@369–369`。

<a id="history-ad64c6dc5ac80d"></a> **generic/generic/any/any · cuda-performance-fundamentals**。在此旧稿的 `PCIe Gen5 x16` 行，按其原表头读得 `Interconnect Type` `PCIe Gen5 x16`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/generic/ref-docs/cuda-performance-fundamentals.md@370–370`。

<a id="history-daa7c7ea4082df"></a> **generic/generic/any/any · cuda-performance-fundamentals**。在此旧稿的 `NVLink (H100)` 行，按其原表头读得 `Interconnect Type` `NVLink (H100)`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/generic/ref-docs/cuda-performance-fundamentals.md@371–371`。

<a id="history-155c5e89540c72"></a> **generic/generic/any/any · cuda-performance-fundamentals**。在此旧稿的 `HBM3 (H100)` 行，按其原表头读得 `Interconnect Type` `HBM3 (H100)`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/generic/ref-docs/cuda-performance-fundamentals.md@372–372`。

<a id="history-f45f261dee383d"></a> **generic/generic/any/any · gpu-execution-model**。在此旧稿的 `Arithmetic instruction latency` 行，按其原表头读得 `Typical Cycles` `~10 cycles`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/generic/ref-docs/gpu-execution-model.md@91–91`。

<a id="history-b2a13b5ae1e44b"></a> **generic/generic/any/any · gpu-execution-model**。在此旧稿的 `Global memory latency` 行，按其原表头读得 `Typical Cycles` `400-800 cycles`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/generic/ref-docs/gpu-execution-model.md@92–92`。

<a id="history-d58afbb6fce13b"></a> **generic/generic/any/any · gpu-execution-model**。在此旧稿的 `Shared memory latency` 行，按其原表头读得 `Typical Cycles` `~5 cycles`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/generic/ref-docs/gpu-execution-model.md@93–93`。

<a id="history-07985142ad3145"></a> **generic/generic/any/any · gpu-execution-model**。在此旧稿的 `Branch latency` 行，按其原表头读得 `Typical Cycles` `~20 cycles`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/generic/ref-docs/gpu-execution-model.md@94–94`。

<a id="history-837afebc8e5d86"></a> **nvidia/blackwell/any/any · nvfp4-gemm**。旧稿中的操作和作用域分别为 `cp.async.bulk.tensor.2d.shared::cluster.global.tile`：异步发起复制；按方向及 completion 形式确定何时可读目的区域。；`tcgen05.mma`：用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。；`tcgen05.alloc.cta_group::1.sync.aligned`：以列为单位申请 TMEM，遵循相应 CTA group 的参与要求。参与组含 1 个 CTA。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/nvfp4-gemm.md@90–108`。

<a id="history-9ff3a6a007017c"></a> **nvidia/blackwell/any/any · nvfp4-gemm**。旧稿中的操作和作用域分别为 `tcgen05.mma`：用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。；`tcgen05.mma.cta_group::1.kind::f8f6f4`：用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 1 个 CTA。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/nvfp4-gemm.md@115–126`。

<a id="history-deac090f96e26e"></a> **nvidia/blackwell/any/any · pipeline-stages**。在此旧稿的 `2` 行，按其原表头读得 `Stages` `2`, `SMEM Usage` `2x base`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/pipeline-stages.md@120–120`。

<a id="history-a358c398b7339d"></a> **nvidia/blackwell/any/any · pipeline-stages**。在此旧稿的 `3` 行，按其原表头读得 `Stages` `3`, `SMEM Usage` `3x base`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/pipeline-stages.md@121–121`。

<a id="history-4600397dfd1c40"></a> **nvidia/blackwell/any/any · pipeline-stages**。在此旧稿的 `4-5` 行，按其原表头读得 `Stages` `4-5`, `SMEM Usage` `4-5x base`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/pipeline-stages.md@122–122`。

<a id="history-08492229698f86"></a> **nvidia/blackwell/any/any · pipeline-stages**。在此旧稿的 `>5` 行，按其原表头读得 `Stages` `>5`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/pipeline-stages.md@123–123`。

<a id="history-92a54822d52dfb"></a> **nvidia/blackwell/any/any · pipeline-stages**。旧稿中的操作和作用域分别为 `mbarrier.arrive.shared.b64`：在指定 barrier 的当前 phase 管理到达、事务或完成。格式字段按拼写次序为 b64。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/pipeline-stages.md@142–143`。

<a id="history-7a8edafb7a465b"></a> **nvidia/blackwell/any/any · pipeline-stages**。旧稿中的操作和作用域分别为 `mbarrier.try_wait.parity.shared.b64`：在指定 barrier 的当前 phase 管理到达、事务或完成。格式字段按拼写次序为 b64。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/pipeline-stages.md@145–149`。

<a id="history-d1aeebd87ec3b6"></a> **nvidia/blackwell/any/any · pipeline-stages**。旧稿中的操作和作用域分别为 `cp.async.bulk.tensor.2d.shared::cluster.global.mbarrier::complete_tx::bytes`：异步发起复制；按方向及 completion 形式确定何时可读目的区域。按完成字节数记入 mbarrier。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/pipeline-stages.md@151–154`。

<a id="history-4c2673e5ddcb9f"></a> **nvidia/blackwell/any/any · blackwell-architecture-instruction-analysis**。旧稿中的操作和作用域分别为 `tcgen05.alloc.cta_group::1.sync.aligned.shared::cta.b32`：以列为单位申请 TMEM，遵循相应 CTA group 的参与要求。参与组含 1 个 CTA；格式字段按拼写次序为 b32。；`ld.shared.b32`：从指定地址空间读到寄存器。格式字段按拼写次序为 b32。；`tcgen05.dealloc.cta_group::1.sync.aligned.b32`：按申请时的地址、列数及参与协议归还 TMEM。参与组含 1 个 CTA；格式字段按拼写次序为 b32。；`tcgen05.relinquish_alloc_permit.cta_group::1.sync.aligned`：归还继续申请的许可，已申请的列仍需 dealloc。参与组含 1 个 CTA。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/ref-docs/blackwell-architecture-instruction-analysis.md@129–134`。

<a id="history-61eb70db3b6ff3"></a> **nvidia/blackwell/any/any · blackwell-architecture-instruction-analysis**。旧稿中的操作和作用域分别为 `tcgen05.alloc.cta_group::2.sync.aligned.shared::cta.b32`：以列为单位申请 TMEM，遵循相应 CTA group 的参与要求。参与组含 2 个 CTA；格式字段按拼写次序为 b32。；`ld.shared.b32`：从指定地址空间读到寄存器。格式字段按拼写次序为 b32。；`tcgen05.dealloc.cta_group::2.sync.aligned.b32`：按申请时的地址、列数及参与协议归还 TMEM。参与组含 2 个 CTA；格式字段按拼写次序为 b32。；`tcgen05.relinquish_alloc_permit.cta_group::2.sync.aligned`：归还继续申请的许可，已申请的列仍需 dealloc。参与组含 2 个 CTA。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/ref-docs/blackwell-architecture-instruction-analysis.md@136–141`。

<a id="history-ce3da8d3c8a225"></a> **nvidia/blackwell/any/any · blackwell-tensor-core-analysis-part1**。旧稿中的操作和作用域分别为 `tcgen05.alloc.cta_group.sync.aligned`：以列为单位申请 TMEM，遵循相应 CTA group 的参与要求。；`tcgen05.dealloc.cta_group.sync.aligned.b32`：按申请时的地址、列数及参与协议归还 TMEM。格式字段按拼写次序为 b32。；`tcgen05.relinquish_alloc_permit.cta_group.sync.aligned`：归还继续申请的许可，已申请的列仍需 dealloc。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/ref-docs/blackwell-tensor-core-analysis-part1.md@56–59`。

<a id="history-d7defb7eac8017"></a> **nvidia/blackwell/any/any · blackwell-tensor-core-analysis-part1**。旧稿中的操作和作用域分别为 `tcgen05.ld.sync.aligned.shape1.num`：按 warp 所选访问形状将 TMEM 读入寄存器。；`tcgen05.st.sync.aligned.shape1.num`：按 warp 所选访问形状将寄存器数据存入 TMEM。；`tcgen05.wait_operation.sync.aligned`：第五代 Tensor Core 操作，按次级操作选择 Tensor Memory、描述符或 barrier。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/ref-docs/blackwell-tensor-core-analysis-part1.md@72–78`。

<a id="history-038e95ec7d7277"></a> **nvidia/blackwell/any/any · blackwell-tensor-core-analysis-part1**。旧稿中的操作和作用域分别为 `tcgen05.cp.cta_group.shape`：用共享内存描述符向 TMEM 复制。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/ref-docs/blackwell-tensor-core-analysis-part1.md@88–93`。

<a id="history-4c903a233fa30e"></a> **nvidia/blackwell/any/any · blackwell-tensor-core-analysis-part1**。旧稿中的操作和作用域分别为 `tcgen05.mma.cta_group.kind`：用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/ref-docs/blackwell-tensor-core-analysis-part1.md@103–107`。

<a id="history-9e0ce67406a905"></a> **nvidia/blackwell/any/any · blackwell-tensor-core-analysis-part1**。旧稿中的操作和作用域分别为 `tcgen05.mma.cta_group.kind.block_scale`：用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/ref-docs/blackwell-tensor-core-analysis-part1.md@109–114`。

<a id="history-f775957383200b"></a> **nvidia/generic/any/any · gpu-architecture-deep-dive**。在此旧稿的 `FP32 CUDA Core` 行，按其原表头读得 `Count (per SM)` `64`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/gpu-architecture-deep-dive.md@15–15`。

<a id="history-56fcedd3675684"></a> **nvidia/generic/any/any · gpu-architecture-deep-dive**。在此旧稿的 `FP64 CUDA Core` 行，按其原表头读得 `Count (per SM)` `32`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/gpu-architecture-deep-dive.md@16–16`。

<a id="history-97dffa1f33bab8"></a> **nvidia/generic/any/any · gpu-architecture-deep-dive**。在此旧稿的 `INT32 Core` 行，按其原表头读得 `Count (per SM)` `64`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/gpu-architecture-deep-dive.md@17–17`。

<a id="history-b610a841ec3c10"></a> **nvidia/generic/any/any · gpu-architecture-deep-dive**。在此旧稿的 `Tensor Core` 行，按其原表头读得 `Count (per SM)` `4 (3rd gen)`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/gpu-architecture-deep-dive.md@18–18`。

<a id="history-11cabb76b07dc2"></a> **nvidia/generic/any/any · gpu-architecture-deep-dive**。在此旧稿的 `LD/ST Unit` 行，按其原表头读得 `Count (per SM)` `32`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/gpu-architecture-deep-dive.md@19–19`。

<a id="history-f8a4630be436b0"></a> **nvidia/generic/any/any · gpu-architecture-deep-dive**。在此旧稿的 `SFU` 行，按其原表头读得 `Count (per SM)` `16`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/gpu-architecture-deep-dive.md@20–20`。

<a id="history-3d2ae9287773d8"></a> **nvidia/generic/any/any · gpu-architecture-deep-dive**。在此旧稿的 `Warp Scheduler` 行，按其原表头读得 `Count (per SM)` `4`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/gpu-architecture-deep-dive.md@21–21`。

<a id="history-20a1571541f7fa"></a> **nvidia/generic/any/any · gpu-architecture-deep-dive**。在此旧稿的 `Dispatch Unit` 行，按其原表头读得 `Count (per SM)` `4`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/gpu-architecture-deep-dive.md@22–22`。

<a id="history-a1b853ce6c8b19"></a> **nvidia/generic/any/any · gpu-architecture-deep-dive**。在此旧稿的 `Register File` 行，按其原表头读得 `Count (per SM)` `65536×32-bit`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/gpu-architecture-deep-dive.md@23–23`。

<a id="history-664be2fddd6926"></a> **nvidia/generic/any/any · gpu-architecture-deep-dive**。在此旧稿的 `L1 Cache / Shared Memory` 行，按其原表头读得 `Count (per SM)` `192 KB (configurable ratio)`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/gpu-architecture-deep-dive.md@24–24`。

<a id="history-db435beaec95fa"></a> **nvidia/generic/any/any · gpu-architecture-deep-dive**。在此旧稿的 `Fermi (SM20)` 行，按其原表头读得 `SM Count` `16`, `Warp/SM` `48`, `Block/SM` `8`, `Shared Mem/SM` `48 KB`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/gpu-architecture-deep-dive.md@32–32`。

<a id="history-1d71232b6a268f"></a> **nvidia/generic/any/any · gpu-architecture-deep-dive**。在此旧稿的 `Kepler (SM35)` 行，按其原表头读得 `SM Count` `15`, `Warp/SM` `64`, `Block/SM` `16`, `Shared Mem/SM` `48 KB`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/gpu-architecture-deep-dive.md@33–33`。

<a id="history-c608adb516c2e5"></a> **nvidia/generic/any/any · gpu-architecture-deep-dive**。在此旧稿的 `Pascal (SM60)` 行，按其原表头读得 `SM Count` `60`, `Warp/SM` `64`, `Block/SM` `32`, `Shared Mem/SM` `64 KB`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/gpu-architecture-deep-dive.md@34–34`。

<a id="history-720aa26be45b53"></a> **nvidia/generic/any/any · gpu-architecture-deep-dive**。在此旧稿的 `Volta (SM70)` 行，按其原表头读得 `SM Count` `80`, `Warp/SM` `64`, `Block/SM` `32`, `Shared Mem/SM` `96 KB`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/gpu-architecture-deep-dive.md@35–35`。

<a id="history-3a67cb1c6b8bf2"></a> **nvidia/generic/any/any · gpu-architecture-deep-dive**。在此旧稿的 `Ampere (SM80)` 行，按其原表头读得 `SM Count` `108`, `Warp/SM` `64`, `Block/SM` `32`, `Shared Mem/SM` `164 KB`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/gpu-architecture-deep-dive.md@36–36`。

<a id="history-a0789c2b665dc0"></a> **nvidia/generic/any/any · gpu-architecture-deep-dive**。在此旧稿的 `Hopper (SM90)` 行，按其原表头读得 `SM Count` `132`, `Warp/SM` `64`, `Block/SM` `32`, `Shared Mem/SM` `228 KB`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/gpu-architecture-deep-dive.md@37–37`。

<a id="history-465f356417211d"></a> **nvidia/generic/any/any · gpu-architecture-deep-dive**。在此旧稿的 `Blackwell (SM100)` 行，按其原表头读得 `SM Count` `148`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/gpu-architecture-deep-dive.md@38–38`。

<a id="history-2a028574009816"></a> **nvidia/generic/any/any · gpu-architecture-deep-dive**。在此旧稿的 `Register File` 行，按其原表头读得 `Latency` `1 cycle`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/gpu-architecture-deep-dive.md@76–76`。

<a id="history-3984173ab59dec"></a> **nvidia/generic/any/any · gpu-architecture-deep-dive**。在此旧稿的 `L1 / SMEM` 行，按其原表头读得 `Latency` `~5 cycles`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/gpu-architecture-deep-dive.md@77–77`。

<a id="history-7937e3c87b228b"></a> **nvidia/generic/any/any · gpu-architecture-deep-dive**。在此旧稿的 `Stall Count` 行，按其原表头读得 `Bits` `4 bits`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/gpu-architecture-deep-dive.md@225–225`。

<a id="history-c77e0a7814a56c"></a> **nvidia/generic/any/any · gpu-architecture-deep-dive**。在此旧稿的 `Yield Flag` 行，按其原表头读得 `Bits` `1 bit`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/gpu-architecture-deep-dive.md@226–226`。

<a id="history-2beb080b091c88"></a> **nvidia/generic/any/any · gpu-architecture-deep-dive**。在此旧稿的 `Write Barrier (WB)` 行，按其原表头读得 `Bits` `3 bits`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/gpu-architecture-deep-dive.md@227–227`。

<a id="history-ad83b46441a054"></a> **nvidia/generic/any/any · gpu-architecture-deep-dive**。在此旧稿的 `Read Barrier (RB)` 行，按其原表头读得 `Bits` `3 bits`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/gpu-architecture-deep-dive.md@228–228`。

<a id="history-eb49711408a04f"></a> **nvidia/generic/any/any · gpu-architecture-deep-dive**。在此旧稿的 `Wait Barrier Mask` 行，按其原表头读得 `Bits` `6 bits`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/gpu-architecture-deep-dive.md@229–229`。

<a id="history-fde9cd5dfe415a"></a> **nvidia/generic/any/any · gpu-architecture-deep-dive**。在此旧稿的 `V100` 行，按其原表头读得 `SM Count` `80`, `Bandwidth/SM` `11.25 GB/s`, `Simple Kernel BWUtil` `~98%`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/gpu-architecture-deep-dive.md@309–309`。

<a id="history-e945a78f85a181"></a> **nvidia/generic/any/any · gpu-architecture-deep-dive**。在此旧稿的 `A100` 行，按其原表头读得 `SM Count` `108`, `Bandwidth/SM` `18.9 GB/s`, `Simple Kernel BWUtil` `~95%`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/gpu-architecture-deep-dive.md@310–310`。

<a id="history-0321e1fe7ef40b"></a> **nvidia/generic/any/any · gpu-architecture-deep-dive**。在此旧稿的 `H100` 行，按其原表头读得 `SM Count` `132`, `Bandwidth/SM` `25.4 GB/s`, `Simple Kernel BWUtil` `~88%`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/gpu-architecture-deep-dive.md@311–311`。

<a id="history-c5e5ecd9db0fbf"></a> **nvidia/generic/any/any · gpu-architecture-deep-dive**。在此旧稿的 `H200` 行，按其原表头读得 `SM Count` `132`, `Bandwidth/SM` `36.4 GB/s`, `Simple Kernel BWUtil` `~79%`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/gpu-architecture-deep-dive.md@312–312`。

<a id="history-193bfba93911dc"></a> **nvidia/generic/any/any · gpu-architecture-deep-dive**。在此旧稿的 `B200` 行，按其原表头读得 `SM Count` `148`, `Bandwidth/SM` `54.1 GB/s`, `Simple Kernel BWUtil` `~75%`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/gpu-architecture-deep-dive.md@313–313`。

<a id="history-c0ffa487ff0df1"></a> **nvidia/generic/any/any · gpu-architecture-deep-dive**。在此旧稿的 `cp.async` 行，按其原表头读得 `Alignment Requirements` `4/8/16B`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/gpu-architecture-deep-dive.md@320–320`。

<a id="history-3116d986d4de1f"></a> **nvidia/generic/any/any · gpu-architecture-deep-dive**。在此旧稿的 `cp.async.bulk` 行，按其原表头读得 `Alignment Requirements` `16B`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/gpu-architecture-deep-dive.md@321–321`。

<a id="history-bd4a8305c00ecc"></a> **nvidia/generic/any/any · gpu-architecture-deep-dive**。在此旧稿的 `TMA (Tensor Memory Accelerator)` 行，按其原表头读得 `Alignment Requirements` `SMEM 128B, GMEM 16B`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/gpu-architecture-deep-dive.md@322–322`。

<a id="history-3fd4c7bc2c9e1b"></a> **nvidia/generic/any/any · gpu-architecture-deep-dive**。在此旧稿的 `CUDA Graph` 行，按其原表头读得 `Effect (Small Scale)` `~50% improvement`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/gpu-architecture-deep-dive.md@330–330`。

<a id="history-67ca65ae00d060"></a> **nvidia/generic/any/any · gpu-architecture-deep-dive**。在此旧稿的 `PDL (Programmatic Dependent Launch)` 行，按其原表头读得 `Effect (Small Scale)` `Cumulative ~70% improvement`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/gpu-architecture-deep-dive.md@331–331`。

<a id="history-9674d3f371a6eb"></a> **nvidia/generic/any/any · gpu-architecture-deep-dive**。在此旧稿的 `Early Exit Signal` 行，按其原表头读得 `Effect (Small Scale)` `Cumulative ~75% improvement`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/gpu-architecture-deep-dive.md@332–332`。

<a id="history-0c972616f19e88"></a> **nvidia/generic/any/any · gpu-architecture-deep-dive**。在此旧稿的 `All Three Combined` 行，按其原表头读得 `Effect (Small Scale)` `Up to 3× speedup (10KB data)`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/gpu-architecture-deep-dive.md@333–333`。

<a id="history-17d79d5fa99e3b"></a> **nvidia/generic/any/any · register-pressure-warp-occupancy**。在此旧稿的 `Volta (SM70)` 行，按其原表头读得 `Registers per SM` `65536`, `Register Width` `32-bit`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/register-pressure-warp-occupancy.md@17–17`。

[返回历史原工况 专题](historical-techniques.md#scheduling) · [GPU Wiki 目录](../../README.md)
