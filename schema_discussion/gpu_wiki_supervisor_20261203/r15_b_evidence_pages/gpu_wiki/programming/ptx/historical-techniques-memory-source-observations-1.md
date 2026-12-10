# 历史原工况 · memory（1）

这些是旧稿中可以定位到原始物理区间的数值/源例。保留作者年代、卡型或前端范围；现有目标须按相应协议独立复查。

<a id="history-06e70f5626a1d6"></a> **nvidia/blackwell/any/any · fp8-block-scale-gemm**。旧稿中的操作和作用域分别为 `tcgen05.mma`：用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/fp8-block-scale-gemm.md@49–50`。

<a id="history-29dff1fe808bb5"></a> **nvidia/blackwell/any/any · fp8-block-scale-gemm**。旧稿中的操作和作用域分别为 `tcgen05.mma.mxf8f6f4.block_scale`：用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。；`tcgen05.mma.cta_group::1.kind::mxf8f6f4.block_scale.scale_vec::1X`：用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 1 个 CTA。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/fp8-block-scale-gemm.md@58–66`。

<a id="history-d36c1eab03bef1"></a> **nvidia/blackwell/any/any · cuda-cpp**。旧稿中的操作和作用域分别为 `tcgen05.alloc.cta_group::1.sync.aligned`：以列为单位申请 TMEM，遵循相应 CTA group 的参与要求。参与组含 1 个 CTA。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/languages/cuda-cpp.md@10–16`。

<a id="history-5ad8b61920dc45"></a> **nvidia/blackwell/any/any · cuda-cpp**。旧稿中的操作和作用域分别为 `tcgen05.mma.cta_group::1.kind::f16`：用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 1 个 CTA。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/languages/cuda-cpp.md@18–29`。

<a id="history-5a5cad832bb9e3"></a> **nvidia/blackwell/any/any · cuda-cpp**。旧稿中的操作和作用域分别为 `tcgen05.ld.sync.aligned.32x32b.x1`：按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 1。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/languages/cuda-cpp.md@31–37`。

<a id="history-89995e292e3aef"></a> **nvidia/blackwell/any/any · cuda-cpp**。旧稿中的操作和作用域分别为 `tcgen05.dealloc.cta_group::1.sync.aligned`：按申请时的地址、列数及参与协议归还 TMEM。参与组含 1 个 CTA。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/languages/cuda-cpp.md@39–45`。

<a id="history-481ddd0059b2a3"></a> **nvidia/blackwell/any/any · flash-attention-4-warp-specialization-2cta**。旧稿中的操作和作用域分别为 `tcgen05.Field.SFA`：第五代 Tensor Core 操作，按次级操作选择 Tensor Memory、描述符或 barrier。；`tcgen05.Field.SFB`：第五代 Tensor Core 操作，按次级操作选择 Tensor Memory、描述符或 barrier。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/ref-docs/flash-attention-4-warp-specialization-2cta.md@63–65`。

<a id="history-64730d15201a82"></a> **nvidia/blackwell/any/any · flash-attention-4-warp-specialization-2cta**。在此旧稿的 `4352 × 3840 × 3072` 行，按其原表头读得 `Shape (M, K, N)` `4352 × 3840 × 3072`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/ref-docs/flash-attention-4-warp-specialization-2cta.md@138–138`。

<a id="history-d97be4d42f9328"></a> **nvidia/blackwell/any/any · flash-attention-4-warp-specialization-2cta**。在此旧稿的 `4352 × 3840 × 15360` 行，按其原表头读得 `Shape (M, K, N)` `4352 × 3840 × 15360`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/ref-docs/flash-attention-4-warp-specialization-2cta.md@139–139`。

<a id="history-d601daec7fac2f"></a> **nvidia/blackwell/any/any · flash-attention-4-warp-specialization-2cta**。在此旧稿的 `4352 × 15360 × 3840` 行，按其原表头读得 `Shape (M, K, N)` `4352 × 15360 × 3840`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/ref-docs/flash-attention-4-warp-specialization-2cta.md@140–140`。

<a id="history-252c3c71b50cd2"></a> **nvidia/blackwell/any/any · flash-attention-4-warp-specialization-2cta**。在此旧稿的 `4352 × 10240 × 3072` 行，按其原表头读得 `Shape (M, K, N)` `4352 × 10240 × 3072`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/ref-docs/flash-attention-4-warp-specialization-2cta.md@141–141`。

<a id="history-62d658715d799a"></a> **nvidia/blackwell/any/any · flash-attention-4-warp-specialization-2cta**。在此旧稿的 `2-CTA MFU` 行，按其原表头读得 `v1_fa4 (1-stage LoRA)` `6.0%`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/ref-docs/flash-attention-4-warp-specialization-2cta.md@229–229`。

<a id="history-45fcde1b86fb7e"></a> **nvidia/blackwell/any/any · flash-attention-4-warp-specialization-2cta**。在此旧稿的 `K=3840 N=3072 R=128` 行，按其原表头读得 `Shape (M=4352, K, N, R)` `K=3840 N=3072 R=128`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/ref-docs/flash-attention-4-warp-specialization-2cta.md@243–243`。

<a id="history-3821429560661e"></a> **nvidia/blackwell/any/any · flash-attention-4-warp-specialization-2cta**。在此旧稿的 `K=3840 N=15360 R=128` 行，按其原表头读得 `Shape (M=4352, K, N, R)` `K=3840 N=15360 R=128`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/ref-docs/flash-attention-4-warp-specialization-2cta.md@244–244`。

<a id="history-6e7a26b3785175"></a> **nvidia/blackwell/any/any · flash-attention-4-warp-specialization-2cta**。在此旧稿的 `K=15360 N=3840 R=128` 行，按其原表头读得 `Shape (M=4352, K, N, R)` `K=15360 N=3840 R=128`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/ref-docs/flash-attention-4-warp-specialization-2cta.md@245–245`。

<a id="history-53729367d2c5de"></a> **nvidia/blackwell/any/any · flash-attention-4-warp-specialization-2cta**。在此旧稿的 `K=10240 N=3072 R=32` 行，按其原表头读得 `Shape (M=4352, K, N, R)` `K=10240 N=3072 R=32`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/ref-docs/flash-attention-4-warp-specialization-2cta.md@246–246`。

<a id="history-1b0f9040aec678"></a> **nvidia/blackwell/any/any · flash-attention-4-warp-specialization-2cta**。在此旧稿的 `4352 × 3840 × 3072 × R=128` 行，按其原表头读得 `Shape (M, K, N, R)` `4352 × 3840 × 3072 × R=128`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/ref-docs/flash-attention-4-warp-specialization-2cta.md@406–406`。

<a id="history-78656d4c4fead1"></a> **nvidia/blackwell/any/any · flash-attention-4-warp-specialization-2cta**。在此旧稿的 `4352 × 3840 × 15360 × R=128` 行，按其原表头读得 `Shape (M, K, N, R)` `4352 × 3840 × 15360 × R=128`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/ref-docs/flash-attention-4-warp-specialization-2cta.md@407–407`。

<a id="history-2ace402eada817"></a> **nvidia/blackwell/any/any · flash-attention-4-warp-specialization-2cta**。在此旧稿的 `4352 × 15360 × 3840 × R=128` 行，按其原表头读得 `Shape (M, K, N, R)` `4352 × 15360 × 3840 × R=128`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/ref-docs/flash-attention-4-warp-specialization-2cta.md@408–408`。

<a id="history-a53bd555729388"></a> **nvidia/blackwell/any/any · flash-attention-4-warp-specialization-2cta**。在此旧稿的 `4352 × 10240 × 3072 × R=32` 行，按其原表头读得 `Shape (M, K, N, R)` `4352 × 10240 × 3072 × R=32`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/ref-docs/flash-attention-4-warp-specialization-2cta.md@409–409`。

<a id="history-af13bdde7bd182"></a> **nvidia/blackwell/any/any · nvfp4-mxfp4-numeric-system-quantization**。在此旧稿的 `mxf8f6f4` 行，按其原表头读得 `Element type` `Mixed 8/6/4-bit`, `Scale type` `ue8m0`, `Default scale_vec` `1X`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/ref-docs/nvfp4-mxfp4-numeric-system-quantization.md@111–111`。

<a id="history-ad0e0725fa3128"></a> **nvidia/blackwell/any/any · nvfp4-mxfp4-numeric-system-quantization**。在此旧稿的 `mxf4` 行，按其原表头读得 `Element type` `e2m1`, `Scale type` `ue8m0`, `Default scale_vec` `2X`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/ref-docs/nvfp4-mxfp4-numeric-system-quantization.md@112–112`。

<a id="history-6cec77702c4d1b"></a> **nvidia/blackwell/any/any · nvfp4-mxfp4-numeric-system-quantization**。在此旧稿的 `mxf4nvf4` 行，按其原表头读得 `Element type` `e2m1`, `Scale type` `ue8m0/ue4m3`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/ref-docs/nvfp4-mxfp4-numeric-system-quantization.md@113–113`。

<a id="history-3e2547a432e937"></a> **nvidia/blackwell/any/any · nvfp4-mxfp4-numeric-system-quantization**。在此旧稿的 `1X` 行，按其原表头读得 `scale_vec_size` `1X`, `scale_A shape` `M × 1`, `scale_B shape` `1 × N`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/ref-docs/nvfp4-mxfp4-numeric-system-quantization.md@123–123`。

<a id="history-1c83f7db64b2f9"></a> **nvidia/blackwell/any/any · nvfp4-mxfp4-numeric-system-quantization**。在此旧稿的 `2X` 行，按其原表头读得 `scale_vec_size` `2X`, `scale_A shape` `M × 2`, `scale_B shape` `2 × N`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/ref-docs/nvfp4-mxfp4-numeric-system-quantization.md@124–124`。

<a id="history-dabd5e3869cccf"></a> **nvidia/blackwell/any/any · nvfp4-mxfp4-numeric-system-quantization**。在此旧稿的 `4X` 行，按其原表头读得 `scale_vec_size` `4X`, `scale_A shape` `M × 4`, `scale_B shape` `4 × N`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/ref-docs/nvfp4-mxfp4-numeric-system-quantization.md@125–125`。

<a id="history-afddd658487de2"></a> **nvidia/blackwell/any/any · nvfp4-mxfp4-numeric-system-quantization**。旧稿中的操作和作用域分别为 `mma.sync.aligned.m16n8k64.row.col.kind::mxf4.block_scale`：参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×64。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/ref-docs/nvfp4-mxfp4-numeric-system-quantization.md@131–133`。

<a id="history-cdfd00ae18df9f"></a> **nvidia/blackwell/any/any · nvfp4-mxfp4-numeric-system-quantization**。旧稿中的操作和作用域分别为 `mma.sync.aligned.m16n8k64.row.col.kind::mxf4nvf4.block_scale.scale_vec::4X`：参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×64。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/ref-docs/nvfp4-mxfp4-numeric-system-quantization.md@138–140`。

<a id="history-8a16ebc7554103"></a> **nvidia/blackwell/any/any · nvfp4-mxfp4-numeric-system-quantization**。旧稿中的操作和作用域分别为 `tcgen05.mma.cta_group::1.kind::mxf4.scale_vectorsize::block32`：用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 1 个 CTA；每个 scale 对应 32 个沿 K 的元素。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/ref-docs/nvfp4-mxfp4-numeric-system-quantization.md@145–146`。

<a id="history-47b3b2bd6ce42c"></a> **nvidia/blackwell/any/any · nvfp4-mxfp4-numeric-system-quantization**。在此旧稿的 `mx_float4_t` 行，按其原表头读得 `Scale type` `UE8M0`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/ref-docs/nvfp4-mxfp4-numeric-system-quantization.md@184–184`。

<a id="history-ccc2cfc6e91b68"></a> **nvidia/blackwell/any/any · nvfp4-mxfp4-numeric-system-quantization**。在此旧稿的 `nv_float4_t` 行，按其原表头读得 `Scale type` `UE4M3`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/ref-docs/nvfp4-mxfp4-numeric-system-quantization.md@185–185`。

<a id="history-2c7ee9e716e4e1"></a> **nvidia/generic/any/any · nvidia-ptx-sync-and-async**。旧稿中的操作和作用域分别为 `barrier.sync`：按指定 CTA 或 cluster 范围管理到达与等待。；`barrier.sync.aligned`：按指定 CTA 或 cluster 范围管理到达与等待。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-sync-and-async.md@24–26`。

<a id="history-4a2d88554a7a43"></a> **nvidia/generic/any/any · nvidia-ptx-sync-and-async**。旧稿中的操作和作用域分别为 `barrier.arrive`：按指定 CTA 或 cluster 范围管理到达与等待。；`barrier.arrive.aligned`：按指定 CTA 或 cluster 范围管理到达与等待。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-sync-and-async.md@28–29`。

<a id="history-ecb24f9655c5b5"></a> **nvidia/generic/any/any · nvidia-ptx-sync-and-async**。旧稿中的操作和作用域分别为 `barrier.arrive`：按指定 CTA 或 cluster 范围管理到达与等待。；`barrier.sync`：按指定 CTA 或 cluster 范围管理到达与等待。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-sync-and-async.md@31–35`。

<a id="history-38ec213d5caa08"></a> **nvidia/generic/any/any · nvidia-ptx-sync-and-async**。旧稿中的操作和作用域分别为 `barrier.cluster.arrive`：按指定 CTA 或 cluster 范围管理到达与等待。；`barrier.cluster.arrive.aligned`：按指定 CTA 或 cluster 范围管理到达与等待。；`barrier.cluster.wait`：按指定 CTA 或 cluster 范围管理到达与等待。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-sync-and-async.md@41–43`。

<a id="history-bedc887be17f36"></a> **nvidia/generic/any/any · nvidia-ptx-sync-and-async**。旧稿中的操作和作用域分别为 `barrier.cluster.arrive`：按指定 CTA 或 cluster 范围管理到达与等待。；`barrier.cluster.wait`：按指定 CTA 或 cluster 范围管理到达与等待。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-sync-and-async.md@45–48`。

<a id="history-352e87c6dfd726"></a> **nvidia/generic/any/any · nvidia-ptx-sync-and-async**。旧稿中的操作和作用域分别为 `mbarrier.init.shared::cta.b64`：在指定 barrier 的当前 phase 管理到达、事务或完成。格式字段按拼写次序为 b64。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-sync-and-async.md@70–72`。

<a id="history-544e0d614cfe98"></a> **nvidia/generic/any/any · nvidia-ptx-sync-and-async**。旧稿中的操作和作用域分别为 `fence.mbarrier_init.release.cluster`：在所列 scope 或 proxy 间建立内存序；需要到达与会合时另选同步。；`fence.mbarrier_init.release.cta`：在所列 scope 或 proxy 间建立内存序；需要到达与会合时另选同步。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-sync-and-async.md@74–76`。

<a id="history-13a35f82c3168b"></a> **nvidia/generic/any/any · nvidia-ptx-sync-and-async**。旧稿中的操作和作用域分别为 `mbarrier.arrive.shared::cta.b64`：在指定 barrier 的当前 phase 管理到达、事务或完成。格式字段按拼写次序为 b64。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-sync-and-async.md@82–83`。

<a id="history-5c69894371be70"></a> **nvidia/generic/any/any · nvidia-ptx-sync-and-async**。旧稿中的操作和作用域分别为 `mbarrier.arrive.expect_tx.shared::cta.b64`：在指定 barrier 的当前 phase 管理到达、事务或完成。格式字段按拼写次序为 b64。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-sync-and-async.md@85–87`。

<a id="history-28ba58e249cc8b"></a> **nvidia/generic/any/any · nvidia-ptx-sync-and-async**。旧稿中的操作和作用域分别为 `mbarrier.expect_tx.shared::cta.b64`：在指定 barrier 的当前 phase 管理到达、事务或完成。格式字段按拼写次序为 b64。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-sync-and-async.md@89–90`。

<a id="history-923fdd7857ce14"></a> **nvidia/generic/any/any · nvidia-ptx-sync-and-async**。旧稿中的操作和作用域分别为 `mbarrier.arrive.shared::cluster.b64`：在指定 barrier 的当前 phase 管理到达、事务或完成。格式字段按拼写次序为 b64。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-sync-and-async.md@92–94`。

<a id="history-49827f3cd27e22"></a> **nvidia/generic/any/any · nvidia-ptx-sync-and-async**。旧稿中的操作和作用域分别为 `mbarrier.try_wait.shared::cta.b64`：在指定 barrier 的当前 phase 管理到达、事务或完成。格式字段按拼写次序为 b64。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-sync-and-async.md@100–102`。

<a id="history-bd5444f3b4f9ad"></a> **nvidia/generic/any/any · nvidia-ptx-sync-and-async**。旧稿中的操作和作用域分别为 `mbarrier.try_wait.parity.shared::cta.b64`：在指定 barrier 的当前 phase 管理到达、事务或完成。格式字段按拼写次序为 b64。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-sync-and-async.md@104–105`。

<a id="history-85632ebc8045ae"></a> **nvidia/generic/any/any · nvidia-ptx-sync-and-async**。旧稿中的操作和作用域分别为 `mbarrier.test_wait.shared::cta.b64`：在指定 barrier 的当前 phase 管理到达、事务或完成。格式字段按拼写次序为 b64。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-sync-and-async.md@107–108`。

<a id="history-9aa1e1faa5afd0"></a> **nvidia/generic/any/any · nvidia-ptx-sync-and-async**。旧稿中的操作和作用域分别为 `mbarrier.expect_tx.shared::cta.b64`：在指定 barrier 的当前 phase 管理到达、事务或完成。格式字段按拼写次序为 b64。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-sync-and-async.md@114–116`。

<a id="history-ed4fb28f74ba79"></a> **nvidia/generic/any/any · nvidia-ptx-sync-and-async**。旧稿中的操作和作用域分别为 `cp.async.bulk.tensor.2d.shared::cluster.global.mbarrier::complete_tx::bytes`：异步发起复制；按方向及 completion 形式确定何时可读目的区域。按完成字节数记入 mbarrier。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-sync-and-async.md@118–120`。

<a id="history-0decfc3d8c8ca5"></a> **nvidia/generic/any/any · nvidia-ptx-sync-and-async**。旧稿中的操作和作用域分别为 `mbarrier.try_wait.shared::cta.b64`：在指定 barrier 的当前 phase 管理到达、事务或完成。格式字段按拼写次序为 b64。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-sync-and-async.md@122–125`。

<a id="history-1a366eb42c2ce2"></a> **nvidia/generic/any/any · nvidia-ptx-sync-and-async**。旧稿中的操作和作用域分别为 `ld.shared.f32`：从指定地址空间读到寄存器。格式字段按拼写次序为 f32。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-sync-and-async.md@127–128`。

<a id="history-f8839786aa81d2"></a> **nvidia/generic/any/any · nvidia-ptx-sync-and-async**。旧稿中的操作和作用域分别为 `fence.acq_rel.cta`：在所列 scope 或 proxy 间建立内存序；需要到达与会合时另选同步。；`fence.acq_rel.cluster`：在所列 scope 或 proxy 间建立内存序；需要到达与会合时另选同步。；`fence.acq_rel.gpu`：在所列 scope 或 proxy 间建立内存序；需要到达与会合时另选同步。；`fence.acq_rel.sys`：在所列 scope 或 proxy 间建立内存序；需要到达与会合时另选同步。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-sync-and-async.md@138–142`。

<a id="history-baab141df4e09f"></a> **nvidia/generic/any/any · nvidia-ptx-sync-and-async**。旧稿中的操作和作用域分别为 `fence.sc.gpu`：在所列 scope 或 proxy 间建立内存序；需要到达与会合时另选同步。；`fence.sc.sys`：在所列 scope 或 proxy 间建立内存序；需要到达与会合时另选同步。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-sync-and-async.md@144–146`。

<a id="history-7b7e71aa07c6bf"></a> **nvidia/generic/any/any · nvidia-ptx-sync-and-async**。旧稿中的操作和作用域分别为 `fence.proxy.alias`：在所列 scope 或 proxy 间建立内存序；需要到达与会合时另选同步。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-sync-and-async.md@152–153`。

<a id="history-7be8064cbe3fab"></a> **nvidia/generic/any/any · nvidia-ptx-sync-and-async**。旧稿中的操作和作用域分别为 `cp.async`：异步发起复制；按方向及 completion 形式确定何时可读目的区域。；`fence.proxy.async`：在所列 scope 或 proxy 间建立内存序；需要到达与会合时另选同步。；`fence.proxy.async.global`：在所列 scope 或 proxy 间建立内存序；需要到达与会合时另选同步。；`fence.proxy.async.shared::cta`：在所列 scope 或 proxy 间建立内存序；需要到达与会合时另选同步。；`fence.proxy.async.shared::cluster`：在所列 scope 或 proxy 间建立内存序；需要到达与会合时另选同步。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-sync-and-async.md@155–159`。

<a id="history-241f74c6249c42"></a> **nvidia/generic/any/any · nvidia-ptx-sync-and-async**。旧稿中的操作和作用域分别为 `fence.proxy.tensormap::generic.acquire.cta`：在所列 scope 或 proxy 间建立内存序；需要到达与会合时另选同步。；`fence.proxy.tensormap::generic.release.cta`：在所列 scope 或 proxy 间建立内存序；需要到达与会合时另选同步。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-sync-and-async.md@161–163`。

<a id="history-8ee0872b9dc53a"></a> **nvidia/generic/any/any · nvidia-ptx-sync-and-async**。旧稿中的操作和作用域分别为 `fence.acq_rel.cta`：在所列 scope 或 proxy 间建立内存序；需要到达与会合时另选同步。；`fence.acq_rel.gpu`：在所列 scope 或 proxy 间建立内存序；需要到达与会合时另选同步。；`fence.acq_rel.sys`：在所列 scope 或 proxy 间建立内存序；需要到达与会合时另选同步。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-sync-and-async.md@169–171`。

<a id="history-fd0b3bb3064ec2"></a> **nvidia/generic/any/any · nvidia-ptx-sync-and-async**。旧稿中的操作和作用域分别为 `cp.async.ca.shared.global`：异步发起复制；按方向及 completion 形式确定何时可读目的区域。；`cp.async.cg.shared.global`：异步发起复制；按方向及 completion 形式确定何时可读目的区域。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-sync-and-async.md@181–184`。

<a id="history-623c4730a90f10"></a> **nvidia/generic/any/any · nvidia-ptx-sync-and-async**。旧稿中的操作和作用域分别为 `cp.async.ca.shared.global`：异步发起复制；按方向及 completion 形式确定何时可读目的区域。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-sync-and-async.md@186–188`。

<a id="history-1fd52c8f7d3a83"></a> **nvidia/generic/any/any · nvidia-ptx-sync-and-async**。旧稿中的操作和作用域分别为 `cp.async.commit_group`：异步发起复制；按方向及 completion 形式确定何时可读目的区域。；`cp.async.wait_group`：异步发起复制；按方向及 completion 形式确定何时可读目的区域。；`cp.async.wait_all`：异步发起复制；按方向及 completion 形式确定何时可读目的区域。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-sync-and-async.md@190–194`。

<a id="history-af301c278b76f8"></a> **nvidia/generic/any/any · nvidia-ptx-sync-and-async**。旧稿中的操作和作用域分别为 `cp.async.bulk.shared::cluster.global.mbarrier::complete_tx::bytes`：异步发起复制；按方向及 completion 形式确定何时可读目的区域。按完成字节数记入 mbarrier。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-sync-and-async.md@200–203`。

<a id="history-d742517fd06c47"></a> **nvidia/generic/any/any · nvidia-ptx-sync-and-async**。旧稿中的操作和作用域分别为 `cp.async.bulk.global.shared::cta`：异步发起复制；按方向及 completion 形式确定何时可读目的区域。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-sync-and-async.md@205–207`。

<a id="history-e3add52c3c4f36"></a> **nvidia/generic/any/any · nvidia-ptx-sync-and-async**。旧稿中的操作和作用域分别为 `cp.async.bulk.commit_group`：异步发起复制；按方向及 completion 形式确定何时可读目的区域。；`cp.async.bulk.wait_group`：异步发起复制；按方向及 completion 形式确定何时可读目的区域。；`cp.async.bulk.wait_group.read`：异步发起复制；按方向及 completion 形式确定何时可读目的区域。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-sync-and-async.md@209–212`。

<a id="history-c2b30aaa69abc0"></a> **nvidia/generic/any/any · nvidia-ptx-sync-and-async**。旧稿中的操作和作用域分别为 `cp.async.bulk.tensor.2d.shared::cluster.global.mbarrier::complete_tx::bytes`：异步发起复制；按方向及 completion 形式确定何时可读目的区域。按完成字节数记入 mbarrier。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-sync-and-async.md@220–222`。

<a id="history-420b52dec948ac"></a> **nvidia/generic/any/any · nvidia-ptx-sync-and-async**。旧稿中的操作和作用域分别为 `cp.async.bulk.tensor.3d.shared::cluster.global.mbarrier::complete_tx::bytes`：异步发起复制；按方向及 completion 形式确定何时可读目的区域。按完成字节数记入 mbarrier。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-sync-and-async.md@224–226`。

<a id="history-b0f429987409db"></a> **nvidia/generic/any/any · nvidia-ptx-sync-and-async**。旧稿中的操作和作用域分别为 `cp.async.bulk.tensor.2d.global.shared::cta`：异步发起复制；按方向及 completion 形式确定何时可读目的区域。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-sync-and-async.md@228–230`。

<a id="history-aab09d2f23c10f"></a> **nvidia/generic/any/any · nvidia-ptx-sync-and-async**。旧稿中的操作和作用域分别为 `cp.async.bulk.tensor.2d.shared::cluster.global.mbarrier::complete_tx::bytes.multicast::cluster`：异步发起复制；按方向及 completion 形式确定何时可读目的区域。按完成字节数记入 mbarrier。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-sync-and-async.md@232–234`。

[返回历史原工况 专题](historical-techniques.md#memory) · [GPU Wiki 目录](../../README.md)
