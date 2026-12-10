# 历史原工况 · memory（1）

这些是旧稿中可以定位到原始物理区间的数值/源例。保留作者年代、卡型或前端范围；现有目标须按相应协议独立复查。

<a id="history-3f8c6f8b39fedd"></a> **nvidia/blackwell/b200/any · nvfp4-gemv**。旧稿中的操作和作用域分别为 `ld.global.L1::no_allocate.v4.u64`：从指定地址空间读到寄存器。该形式的向量宽或重复数为 4；格式字段按拼写次序为 u64。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/b200/kernel-opt/kernels/nvfp4-gemv.md@55–57`。

<a id="history-97eadaeac95de8"></a> **nvidia/blackwell/b200/any · nvfp4-gemv**。旧稿中的操作和作用域分别为 `ld.global.L1::evict_last.v4.u64`：从指定地址空间读到寄存器。该形式的向量宽或重复数为 4；格式字段按拼写次序为 u64。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/b200/kernel-opt/kernels/nvfp4-gemv.md@59–61`。

<a id="history-10b42d3d83cca6"></a> **nvidia/blackwell/b200/any · nvfp4-gemv**。旧稿中的操作和作用域分别为 `ld.global.v2.u64`：从指定地址空间读到寄存器。该形式的向量宽或重复数为 2；格式字段按拼写次序为 u64。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/b200/kernel-opt/kernels/nvfp4-gemv.md@143–144`。

<a id="history-94b6ccf48042c3"></a> **nvidia/blackwell/b200/any · nvfp4-gemv**。旧稿中的操作和作用域分别为 `ld.global.v4.u64`：从指定地址空间读到寄存器。该形式的向量宽或重复数为 4；格式字段按拼写次序为 u64。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/b200/kernel-opt/kernels/nvfp4-gemv.md@146–147`。

<a id="history-90c6294a013dce"></a> **nvidia/blackwell/b200/any · nvfp4-gemv**。在此旧稿的 `CuTe DSL baseline` 行，按其原表头读得 `Latency` `~100us`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/b200/kernel-opt/kernels/nvfp4-gemv.md@184–184`。

<a id="history-bf133fb09a8f18"></a> **nvidia/blackwell/b200/any · nvfp4-gemv**。在此旧稿的 `Coalesced access` 行，按其原表头读得 `Latency` `443us -> 39us`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/b200/kernel-opt/kernels/nvfp4-gemv.md@185–185`。

<a id="history-e874aff635884a"></a> **nvidia/blackwell/b200/any · nvfp4-gemv**。在此旧稿的 `Hardware intrinsics` 行，按其原表头读得 `Latency` `~39us`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/b200/kernel-opt/kernels/nvfp4-gemv.md@186–186`。

<a id="history-d4dc937a296380"></a> **nvidia/blackwell/b200/any · nvfp4-gemv**。在此旧稿的 `PTX assembly` 行，按其原表头读得 `Latency` `~27us`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/b200/kernel-opt/kernels/nvfp4-gemv.md@187–187`。

<a id="history-269669ce9dadc3"></a> **nvidia/blackwell/b200/any · nvfp4-gemv**。在此旧稿的 `ILP optimization` 行，按其原表头读得 `Latency` `~22.9us`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/b200/kernel-opt/kernels/nvfp4-gemv.md@188–188`。

<a id="history-524d93513b1b00"></a> **nvidia/blackwell/b200/any · nvfp4-gemv**。在此旧稿的 `Final submission` 行，按其原表头读得 `Latency` `22.392us`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/b200/kernel-opt/kernels/nvfp4-gemv.md@189–189`。

<a id="history-cad90f84e2210b"></a> **nvidia/blackwell/b200/any · cutlass-python-blackwell-gemm-peak-performance**。在此旧稿的 `one_stage_A` 行，按其原表头读得 `1 CTA SMEM (KB)` `16`, `2 CTA SMEM (KB)` `16`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/b200/ref-docs/cutlass-python-blackwell-gemm-peak-performance.md@155–155`。

<a id="history-caee1e622155ce"></a> **nvidia/blackwell/b200/any · cutlass-python-blackwell-gemm-peak-performance**。在此旧稿的 `one_stage_B` 行，按其原表头读得 `1 CTA SMEM (KB)` `32`, `2 CTA SMEM (KB)` `16`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/b200/ref-docs/cutlass-python-blackwell-gemm-peak-performance.md@156–156`。

<a id="history-6ca00f6592f4d1"></a> **nvidia/blackwell/b200/any · cutlass-python-blackwell-gemm-peak-performance**。在此旧稿的 `one_stage_all` 行，按其原表头读得 `1 CTA SMEM (KB)` `48`, `2 CTA SMEM (KB)` `32`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/b200/ref-docs/cutlass-python-blackwell-gemm-peak-performance.md@157–157`。

<a id="history-8233996ff80587"></a> **nvidia/blackwell/b200/any · cutlass-python-blackwell-gemm-peak-performance**。在此旧稿的 `num_ab_stages` 行，按其原表头读得 `1 CTA SMEM (KB)` `227÷48 = 4`, `2 CTA SMEM (KB)` `227÷32 = 7`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/b200/ref-docs/cutlass-python-blackwell-gemm-peak-performance.md@158–158`。

<a id="history-a12147617f285f"></a> **nvidia/blackwell/b200/any · cutlass-python-blackwell-gemm-peak-performance**。在此旧稿的 `8K³` 行，按其原表头读得 `With Preferred Cluster` `73.63%`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/b200/ref-docs/cutlass-python-blackwell-gemm-peak-performance.md@227–227`。

<a id="history-37469dbe43cd31"></a> **nvidia/blackwell/b200/any · cutlass-python-blackwell-gemm-peak-performance**。在此旧稿的 `16K³` 行，按其原表头读得 `With Preferred Cluster` `51.13%`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/b200/ref-docs/cutlass-python-blackwell-gemm-peak-performance.md@228–228`。

<a id="history-85123049015420"></a> **nvidia/blackwell/b200/any · cutlass-python-blackwell-gemm-peak-performance**。在此旧稿的 `2CTA + Multicast` 行，按其原表头读得 `TFLOPS Achieved` `1393`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/b200/ref-docs/cutlass-python-blackwell-gemm-peak-performance.md@296–296`。

<a id="history-701077f21af424"></a> **nvidia/blackwell/b200/any · cutlass-python-blackwell-gemm-peak-performance**。在此旧稿的 `Warp Specialization + TMA STG` 行，按其原表头读得 `TFLOPS Achieved` `1429`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/b200/ref-docs/cutlass-python-blackwell-gemm-peak-performance.md@297–297`。

<a id="history-9f1d1f99184e71"></a> **nvidia/blackwell/b200/any · cutlass-python-blackwell-gemm-peak-performance**。在此旧稿的 `Persistent Scheduler` 行，按其原表头读得 `TFLOPS Achieved` `1468`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/b200/ref-docs/cutlass-python-blackwell-gemm-peak-performance.md@298–298`。

<a id="history-3c90c53d603b27"></a> **nvidia/blackwell/b200/any · cutlass-python-blackwell-gemm-peak-performance**。在此旧稿的 `Preferred & Fallback Clusters` 行，按其原表头读得 `TFLOPS Achieved` `1597`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/b200/ref-docs/cutlass-python-blackwell-gemm-peak-performance.md@299–299`。

<a id="history-4e950ac419c4ab"></a> **nvidia/blackwell/any/any · deepgemm**。旧稿中的操作和作用域分别为 `tcgen05.mma`：用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/deepgemm.md@61–63`。

<a id="history-b4e4d99255e627"></a> **nvidia/blackwell/any/any · deepgemm**。旧稿中的操作和作用域分别为 `tcgen05.mma`：用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。；`tcgen05.mma.cta_group::1.kind::f8f6f4`：用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 1 个 CTA。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/deepgemm.md@68–76`。

<a id="history-6545eb50e75243"></a> **nvidia/blackwell/any/any · deepgemm**。在此旧稿的 `H800` 行，按其原表头读得 `Dtype` `FP8`, `Shape` `M=4096, N=4096, K=4096`, `TFLOPS` `1550`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/deepgemm.md@145–145`。

<a id="history-24ac55006194bd"></a> **nvidia/blackwell/any/any · flash-attention-4**。旧稿中的操作和作用域分别为 `tcgen05.mma`：用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/flash-attention-4.md@28–35`。

<a id="history-c0c00d74081395"></a> **nvidia/blackwell/any/any · flash-attention-4**。旧稿中的操作和作用域分别为 `tcgen05.mma`：用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/flash-attention-4.md@96–100`。

<a id="history-a2cf1c297edc08"></a> **nvidia/blackwell/any/any · flash-attention-4**。在此旧稿的 `seqlen=8192, headdim=128` 行，按其原表头读得 `Dtype` `BF16`, `TFLOPS` `1605`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/flash-attention-4.md@124–124`。

<a id="history-f5a8c9e0771130"></a> **nvidia/blackwell/any/any · flashmla**。旧稿中的操作和作用域分别为 `tcgen05.mma`：用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/flashmla.md@125–126`。

<a id="history-c5c945baffc19c"></a> **nvidia/blackwell/any/any · flashmla**。旧稿中的操作和作用域分别为 `tcgen05.mma`：用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/flashmla.md@128–133`。

<a id="history-75e92ecaf17237"></a> **nvidia/blackwell/any/any · flashmla**。在此旧稿的 `Dense decode` 行，按其原表头读得 `Dtype` `BF16`, `TFLOPS` `660`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/flashmla.md@143–143`。

<a id="history-a0c4449182a7cd"></a> **nvidia/blackwell/any/any · flashmla**。在此旧稿的 `Sparse decode` 行，按其原表头读得 `Dtype` `FP8`, `TFLOPS` `410`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/flashmla.md@144–144`。

<a id="history-d05c9b267e897b"></a> **nvidia/blackwell/any/any · flashmla**。在此旧稿的 `Sparse decode` 行，按其原表头读得 `Dtype` `FP8`, `TFLOPS` `350`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/flashmla.md@145–145`。

<a id="history-27f42d5729a490"></a> **nvidia/blackwell/any/any · flashmla**。在此旧稿的 `Dense prefill fwd` 行，按其原表头读得 `Dtype` `BF16`, `TFLOPS` `1460`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/flashmla.md@146–146`。

<a id="history-a0696e715e7ec4"></a> **nvidia/blackwell/any/any · flashmla**。在此旧稿的 `Dense prefill bwd` 行，按其原表头读得 `Dtype` `BF16`, `TFLOPS` `1000`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/flashmla.md@147–147`。

<a id="history-e4257043a6c718"></a> **nvidia/blackwell/any/any · flashmla**。在此旧稿的 `Sparse prefill` 行，按其原表头读得 `Dtype` `FP8`, `TFLOPS` `640`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/flashmla.md@148–148`。

<a id="history-03ab7bcd32f21c"></a> **nvidia/blackwell/any/any · flashmla**。在此旧稿的 `Sparse prefill` 行，按其原表头读得 `Dtype` `FP8`, `TFLOPS` `1450`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/flashmla.md@149–149`。

<a id="history-5aec78def72e76"></a> **nvidia/blackwell/any/any · nvfp4-gemm**。旧稿中的操作和作用域分别为 `tcgen05.mma`：用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/nvfp4-gemm.md@156–167`。

<a id="history-d04a5a328e49a3"></a> **nvidia/blackwell/any/any · sparse-mla**。在此旧稿的 `Dense MLA decode` 行，按其原表头读得 `TFLOPS` `660 (BF16)`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/sparse-mla.md@85–85`。

<a id="history-bc4902b0560c8f"></a> **nvidia/blackwell/any/any · sparse-mla**。在此旧稿的 `Sparse MLA decode` 行，按其原表头读得 `TFLOPS` `410 (FP8)`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/sparse-mla.md@86–86`。

<a id="history-fb0e4df58fefbb"></a> **nvidia/blackwell/any/any · sparse-mla**。在此旧稿的 `Sparse MLA decode` 行，按其原表头读得 `TFLOPS` `350 (FP8)`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/sparse-mla.md@87–87`。

<a id="history-f91c8d16df2c14"></a> **nvidia/blackwell/any/any · sparse-mla**。在此旧稿的 `Dense prefill` 行，按其原表头读得 `TFLOPS` `1460 (BF16)`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/sparse-mla.md@88–88`。

<a id="history-de30ce97d50820"></a> **nvidia/blackwell/any/any · sparse-mla**。在此旧稿的 `Sparse prefill` 行，按其原表头读得 `TFLOPS` `1450 (FP8)`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/sparse-mla.md@89–89`。

<a id="history-44a8a4161cae77"></a> **nvidia/blackwell/any/any · cuda-cpp**。旧稿中的操作和作用域分别为 `mbarrier.arrive.expect_tx.shared.b64`：在指定 barrier 的当前 phase 管理到达、事务或完成。格式字段按拼写次序为 b64。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/languages/cuda-cpp.md@51–59`。

<a id="history-622bc6d514ec47"></a> **nvidia/blackwell/any/any · cuda-cpp**。旧稿中的操作和作用域分别为 `mbarrier.try_wait.parity.shared.b64`：在指定 barrier 的当前 phase 管理到达、事务或完成。格式字段按拼写次序为 b64。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/languages/cuda-cpp.md@61–72`。

<a id="history-0da803c1887b35"></a> **nvidia/blackwell/any/any · cuda-cpp**。旧稿中的操作和作用域分别为 `cp.async.bulk.tensor`：异步发起复制；按方向及 completion 形式确定何时可读目的区域。；`tcgen05.mma`：用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/languages/cuda-cpp.md@82–92`。

<a id="history-a1a051245d857a"></a> **nvidia/blackwell/any/any · pipeline-stalls**。旧稿中的操作和作用域分别为 `tcgen05.fence::after_thread_sync`：第五代 Tensor Core 操作，按次级操作选择 Tensor Memory、描述符或 barrier。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/patterns/pipeline-stalls.md@27–32`。

<a id="history-c95c7f843b5a78"></a> **nvidia/blackwell/any/any · cache-policy**。旧稿中的操作和作用域分别为 `ld.global.L1::no_allocate.v4.u64`：从指定地址空间读到寄存器。该形式的向量宽或重复数为 4；格式字段按拼写次序为 u64。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/cache-policy.md@10–12`。

<a id="history-2f9fc557f6b2d3"></a> **nvidia/blackwell/any/any · cache-policy**。旧稿中的操作和作用域分别为 `ld.global.L1::evict_last.v4.u64`：从指定地址空间读到寄存器。该形式的向量宽或重复数为 4；格式字段按拼写次序为 u64。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/cache-policy.md@14–15`。

<a id="history-a5eeeab5fd7913"></a> **nvidia/blackwell/any/any · cache-policy**。旧稿中的操作和作用域分别为 `st.global.L1::evict_first.v2.u64`：从源寄存器写入指定地址空间。该形式的向量宽或重复数为 2；格式字段按拼写次序为 u64。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/cache-policy.md@17–18`。

<a id="history-c5a6dd5ea8b456"></a> **nvidia/blackwell/any/any · fine-grained-quantization**。旧稿中的操作和作用域分别为 `tcgen05.mma`：用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/fine-grained-quantization.md@145–146`。

<a id="history-8625d645ab05dc"></a> **nvidia/blackwell/any/any · fine-grained-quantization**。旧稿中的操作和作用域分别为 `tcgen05.mma`：用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/fine-grained-quantization.md@157–159`。

<a id="history-3d0617e4efa1fc"></a> **nvidia/blackwell/any/any · fine-grained-quantization**。旧稿中的操作和作用域分别为 `tcgen05.mma`：用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。；`tcgen05.mma.cta_group::1.kind::f8f6f4`：用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 1 个 CTA。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/fine-grained-quantization.md@163–172`。

<a id="history-df4c3289164c1a"></a> **nvidia/blackwell/any/any · register-budgeting**。在此旧稿的 `1` 行，按其原表头读得 `Register count` `32`, `Latency` `18.5μs`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/register-budgeting.md@33–33`。

<a id="history-ea69a11c94373b"></a> **nvidia/blackwell/any/any · register-budgeting**。在此旧稿的 `3` 行，按其原表头读得 `Register count` `45`, `Latency` `~20μs`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/register-budgeting.md@34–34`。

<a id="history-0af679dd05eb41"></a> **nvidia/blackwell/any/any · vectorized-loads**。旧稿中的操作和作用域分别为 `ld.global.b32`：从指定地址空间读到寄存器。格式字段按拼写次序为 b32。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/vectorized-loads.md@13–15`。

<a id="history-86605efee14d59"></a> **nvidia/blackwell/any/any · vectorized-loads**。旧稿中的操作和作用域分别为 `ld.global.v2.u32`：从指定地址空间读到寄存器。该形式的向量宽或重复数为 2；格式字段按拼写次序为 u32。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/vectorized-loads.md@17–20`。

<a id="history-775c8ddfe88bc4"></a> **nvidia/blackwell/any/any · vectorized-loads**。旧稿中的操作和作用域分别为 `ld.global.v4.u32`：从指定地址空间读到寄存器。该形式的向量宽或重复数为 4；格式字段按拼写次序为 u32。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/vectorized-loads.md@22–26`。

<a id="history-64fde7d58f5757"></a> **nvidia/blackwell/any/any · vectorized-loads**。旧稿中的操作和作用域分别为 `ld.global.v4.u64`：从指定地址空间读到寄存器。该形式的向量宽或重复数为 4；格式字段按拼写次序为 u64。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/vectorized-loads.md@28–33`。

<a id="history-a01498f2b033ce"></a> **nvidia/blackwell/any/any · vectorized-loads**。旧稿中的操作和作用域分别为 `ld.global.v4.u64`：从指定地址空间读到寄存器。该形式的向量宽或重复数为 4；格式字段按拼写次序为 u64。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/vectorized-loads.md@39–53`。

<a id="history-f9cb9d1c2bfae8"></a> **nvidia/blackwell/any/any · vectorized-loads**。旧稿中的操作和作用域分别为 `ld.global.L1::no_allocate.v4.u32`：从指定地址空间读到寄存器。该形式的向量宽或重复数为 4；格式字段按拼写次序为 u32。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/vectorized-loads.md@96–102`。

<a id="history-70ff62560a68a0"></a> **nvidia/blackwell/any/any · vectorized-loads**。旧稿中的操作和作用域分别为 `ld.global.L1::evict_last.v4.u32`：从指定地址空间读到寄存器。该形式的向量宽或重复数为 4；格式字段按拼写次序为 u32。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/vectorized-loads.md@104–110`。

<a id="history-d39115350067ea"></a> **nvidia/blackwell/any/any · vectorized-loads**。旧稿中的操作和作用域分别为 `ld.global.b32`：从指定地址空间读到寄存器。格式字段按拼写次序为 b32。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/vectorized-loads.md@125–126`。

<a id="history-120d108f7f4f6d"></a> **nvidia/blackwell/any/any · vectorized-loads**。旧稿中的操作和作用域分别为 `ld.global.L1::no_allocate.b32`：从指定地址空间读到寄存器。格式字段按拼写次序为 b32。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/vectorized-loads.md@128–129`。

<a id="history-1b9f73c475bd27"></a> **nvidia/blackwell/any/any · vectorized-loads**。旧稿中的操作和作用域分别为 `ld.global.L1::evict_last.b32`：从指定地址空间读到寄存器。格式字段按拼写次序为 b32。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/vectorized-loads.md@131–132`。

<a id="history-01a095d801d530"></a> **nvidia/blackwell/any/any · vectorized-loads**。旧稿中的操作和作用域分别为 `ld.global.nc.L1::no_allocate.L2::256B.b32`：从指定地址空间读到寄存器。格式字段按拼写次序为 b32。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/vectorized-loads.md@134–136`。

<a id="history-1800dd02a80164"></a> **nvidia/blackwell/any/any · vectorized-loads**。旧稿中的操作和作用域分别为 `ld.global.nc.b32`：从指定地址空间读到寄存器。格式字段按拼写次序为 b32。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/vectorized-loads.md@138–140`。

[返回历史原工况 专题](historical-techniques.md#memory) · [GPU Wiki 目录](../../README.md)
