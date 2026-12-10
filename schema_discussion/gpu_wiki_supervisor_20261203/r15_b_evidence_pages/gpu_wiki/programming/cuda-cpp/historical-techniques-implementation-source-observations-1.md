# 历史原工况 · implementation（1）

这些是旧稿中可以定位到原始物理区间的数值/源例。保留作者年代、卡型或前端范围；现有目标须按相应协议独立复查。

<a id="history-591064406fe28e"></a> **nvidia/blackwell-geforce/any/cuda · sm120-nvfp4-decode-gemm-production-lessons**。在此旧稿的 `C1 decode` 行，按其原表头读得 `Shape family` `C1 decode`, `Typical dimensions` `M=1,N=17408,K=5120`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell-geforce/ref-docs/cuda/sm120-nvfp4-decode-gemm-production-lessons.md@20–20`。

<a id="history-7de8fca1b89509"></a> **nvidia/blackwell-geforce/any/cuda · sm120-nvfp4-decode-gemm-production-lessons**。在此旧稿的 `C2 decode` 行，按其原表头读得 `Shape family` `C2 decode`, `Typical dimensions` `M=1,N=5120,K=8704 or K=17408`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell-geforce/ref-docs/cuda/sm120-nvfp4-decode-gemm-production-lessons.md@21–21`。

<a id="history-f126e2c75619ba"></a> **nvidia/blackwell-geforce/any/cuda · sm120-nvfp4-decode-gemm-production-lessons**。在此旧稿的 `Gate/up decode` 行，按其原表头读得 `Typical dimensions` `M=1..8,N=34816,K=5120`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell-geforce/ref-docs/cuda/sm120-nvfp4-decode-gemm-production-lessons.md@22–22`。

<a id="history-755c5c2095efe6"></a> **nvidia/blackwell-geforce/any/cuda · sm120-nvfp4-decode-gemm-production-lessons**。在此旧稿的 `Linear projection decode` 行，按其原表头读得 `Typical dimensions` `M=1..16,N=16384,K=5120`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell-geforce/ref-docs/cuda/sm120-nvfp4-decode-gemm-production-lessons.md@24–24`。

<a id="history-cb9f030b8593d5"></a> **nvidia/blackwell-geforce/any/cuda · sm120-nvfp4-decode-gemm-production-lessons**。在此旧稿的 `128` 行，按其原表头读得 `Resident blocks / SM` `2`, `DRAM throughput` `54.57%`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell-geforce/ref-docs/cuda/sm120-nvfp4-decode-gemm-production-lessons.md@103–103`。

<a id="history-a3a55f88cabcaa"></a> **nvidia/blackwell-geforce/any/cuda · sm120-nvfp4-decode-gemm-production-lessons**。在此旧稿的 `64` 行，按其原表头读得 `Resident blocks / SM` `5`, `DRAM throughput` `72.99%`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell-geforce/ref-docs/cuda/sm120-nvfp4-decode-gemm-production-lessons.md@104–104`。

<a id="history-a7d681a4406fda"></a> **nvidia/blackwell-geforce/any/cuda · sm120-nvfp4-decode-gemm-production-lessons**。在此旧稿的 `32` 行，按其原表头读得 `Resident blocks / SM` `10`, `DRAM throughput` `89.51%`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell-geforce/ref-docs/cuda/sm120-nvfp4-decode-gemm-production-lessons.md@105–105`。

<a id="history-48fb83dae0dbb4"></a> **nvidia/blackwell-ultra/any/any · blackwell-tensor-core-analysis-b300**。旧稿中的操作和作用域分别为 `tcgen05.ld.red.sync.aligned.shape3.num.redOp`：按 warp 所选访问形状将 TMEM 读入寄存器。；`tcgen05.ld.red.sync.aligned.shape4.num.redOp`：按 warp 所选访问形状将 TMEM 读入寄存器。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell-ultra/ref-docs/blackwell-tensor-core-analysis-b300.md@31–33`。

<a id="history-6828218cc4c977"></a> **nvidia/blackwell-ultra/any/any · blackwell-tensor-core-analysis-b300**。旧稿中的操作和作用域分别为 `tcgen05.ld.red.sync.aligned.shape3.num.redOp.type`：按 warp 所选访问形状将 TMEM 读入寄存器。；`tcgen05.ld.red.sync.aligned.shape4.num.redOp.type`：按 warp 所选访问形状将 TMEM 读入寄存器。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell-ultra/ref-docs/blackwell-tensor-core-analysis-b300.md@35–37`。

<a id="history-41e174a8da6215"></a> **nvidia/blackwell/b200/any · gdn-decode-kernel-no-tensor-core**。旧稿中的操作和作用域分别为 `tcgen05.mma`：用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/b200/ref-docs/gdn-decode-kernel-no-tensor-core.md@57–61`。

<a id="history-e086997b7902cc"></a> **nvidia/blackwell/any/any · tma-gather-sparse-decode**。在此旧稿的 `Sparse MLA Decode (FP8)` 行，按其原表头读得 `TFLOPS` `410`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/hands-on/tma-gather-sparse-decode.md@93–93`。

<a id="history-4beb1008e2b58c"></a> **nvidia/blackwell/any/any · tma-gather-sparse-decode**。在此旧稿的 `Sparse MLA Decode (FP8)` 行，按其原表头读得 `TFLOPS` `350*`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/hands-on/tma-gather-sparse-decode.md@94–94`。

<a id="history-68dd542f857b26"></a> **nvidia/blackwell/any/any · tma-gather-sparse-decode**。在此旧稿的 `Sparse MLA Prefill` 行，按其原表头读得 `TFLOPS` `1450`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/hands-on/tma-gather-sparse-decode.md@95–95`。

<a id="history-8fdffd634565ad"></a> **nvidia/blackwell/any/any · tma-gather-sparse-decode**。在此旧稿的 `Dense MHA Prefill Fwd` 行，按其原表头读得 `TFLOPS` `1460`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/hands-on/tma-gather-sparse-decode.md@96–96`。

<a id="history-8de343dfae0672"></a> **nvidia/blackwell/any/any · fused-moe**。旧稿中的操作和作用域分别为 `tcgen05.alloc.cta_group::1.sync.aligned`：以列为单位申请 TMEM，遵循相应 CTA group 的参与要求。参与组含 1 个 CTA。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/fused-moe.md@71–87`。

<a id="history-b354601cbb43a5"></a> **nvidia/blackwell/any/any · fused-moe**。旧稿中的操作和作用域分别为 `tcgen05.mma.cta_group::1.kind::f8f6f4`：用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 1 个 CTA。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/fused-moe.md@94–108`。

<a id="history-1bd8dce4f52eda"></a> **nvidia/blackwell/any/any · fused-moe**。旧稿中的操作和作用域分别为 `tcgen05.ld.sync.aligned.32x32b.x1`：按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 1。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/fused-moe.md@110–116`。

<a id="history-ee0435277723d8"></a> **nvidia/blackwell/any/any · fused-moe**。旧稿中的操作和作用域分别为 `tcgen05.dealloc.cta_group::1.sync.aligned`：按申请时的地址、列数及参与协议归还 TMEM。参与组含 1 个 CTA。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/fused-moe.md@122–127`。

<a id="history-bad4a8b3917d06"></a> **nvidia/blackwell/any/any · fused-moe**。在此旧稿的 `SGLang` 行，按其原表头读得 `Batch 4096 TFLOPS` `1262`, `Batch 1 Latency` `206.9us`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/fused-moe.md@202–202`。

<a id="history-3d55ea000da434"></a> **nvidia/blackwell/any/any · fused-moe**。在此旧稿的 `FlashInfer CuTe DSL` 行，按其原表头读得 `Batch 4096 TFLOPS` `1225`, `Batch 1 Latency` `481.9us`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/fused-moe.md@203–203`。

<a id="history-ea2a771cb852db"></a> **nvidia/blackwell/any/any · fused-moe**。在此旧稿的 `vLLM` 行，按其原表头读得 `Batch 4096 TFLOPS` `1117`, `Batch 1 Latency` `369.5us`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/fused-moe.md@204–204`。

<a id="history-cb6fd24df4ae75"></a> **nvidia/blackwell/any/any · gated-delta-net**。旧稿中的操作和作用域分别为 `tcgen05.mma`：用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。；`tcgen05.mma.cta_group::1.kind::f16f16f32`：用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 1 个 CTA。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/gated-delta-net.md@177–183`。

<a id="history-cd592880fea73e"></a> **nvidia/blackwell/any/any · nsa**。在此旧稿的 `64K` 行，按其原表头读得 `Forward Speedup` `9.0x`, `Backward Speedup` `6.0x`, `Decoding Speedup` `11.6x`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/nsa.md@154–154`。

<a id="history-177d951f708ac3"></a> **nvidia/blackwell/any/any · register-to-tmem**。旧稿中的操作和作用域分别为 `tcgen05.alloc.cta_group::1.sync.aligned.b32`：以列为单位申请 TMEM，遵循相应 CTA group 的参与要求。参与组含 1 个 CTA；格式字段按拼写次序为 b32。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/migration/register-to-tmem.md@133–143`。

<a id="history-23267496a215fc"></a> **nvidia/blackwell/any/any · register-to-tmem**。旧稿中的操作和作用域分别为 `tcgen05.st.sync.aligned.32x1b.x4.b32`：按 warp 所选访问形状将寄存器数据存入 TMEM。该形式的向量宽或重复数为 4；格式字段按拼写次序为 b32。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/migration/register-to-tmem.md@145–152`。

<a id="history-71e412dc900599"></a> **nvidia/blackwell/any/any · register-to-tmem**。旧稿中的操作和作用域分别为 `tcgen05.mma.cta_group::1.kind::f16`：用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 1 个 CTA。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/migration/register-to-tmem.md@154–165`。

<a id="history-8ce7e0ca1ad811"></a> **nvidia/blackwell/any/any · register-to-tmem**。旧稿中的操作和作用域分别为 `tcgen05.mma.fence::before_thread_sync`：用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/migration/register-to-tmem.md@167–169`。

<a id="history-9ef4831f8b369a"></a> **nvidia/blackwell/any/any · register-to-tmem**。旧稿中的操作和作用域分别为 `tcgen05.ld.sync.aligned.32x1b.x4.b32`：按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 4；格式字段按拼写次序为 b32。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/migration/register-to-tmem.md@171–179`。

<a id="history-f79392368ea9f8"></a> **nvidia/blackwell/any/any · register-to-tmem**。旧稿中的操作和作用域分别为 `tcgen05.dealloc.cta_group::1.sync.aligned.b32`：按申请时的地址、列数及参与协议归还 TMEM。参与组含 1 个 CTA；格式字段按拼写次序为 b32。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/migration/register-to-tmem.md@199–206`。

<a id="history-f86064a4acbf2a"></a> **nvidia/blackwell/any/any · register-to-tmem**。在此旧稿的 `Register pressure` 行，按其原表头读得 `Register (Hopper)` `~128-256 regs for accumulator`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/migration/register-to-tmem.md@441–441`。

<a id="history-9532dd9c5733da"></a> **nvidia/blackwell/any/any · register-to-tmem**。在此旧稿的 `Double-buffering` 行，按其原表头读得 `Register (Hopper)` `Doubles register pressure (2x acc)`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/migration/register-to-tmem.md@443–443`。

<a id="history-bd9eaea3fbf94c"></a> **nvidia/blackwell/any/any · register-to-tmem**。在此旧稿的 `Max practical tile` 行，按其原表头读得 `Register (Hopper)` `m64xn256 (limited by registers)`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/migration/register-to-tmem.md@444–444`。

<a id="history-fcf6410e83f99a"></a> **nvidia/blackwell/any/any · wgmma-to-tcgen05**。旧稿中的操作和作用域分别为 `wgmma.mma_async`：warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。；`tcgen05.mma`：用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/migration/wgmma-to-tcgen05.md@16–24`。

<a id="history-0aaad1cf142d55"></a> **nvidia/blackwell/any/any · wgmma-to-tcgen05**。旧稿中的操作和作用域分别为 `cp.async`：异步发起复制；按方向及 completion 形式确定何时可读目的区域。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/migration/wgmma-to-tcgen05.md@47–51`。

<a id="history-bddfad64b6efec"></a> **nvidia/blackwell/any/any · wgmma-to-tcgen05**。旧稿中的操作和作用域分别为 `ldmatrix.sync.aligned.m8n8.x4.shared.b16`：一个 warp 共同从共享内存读矩阵 fragment 到寄存器。该形式的向量宽或重复数为 4；格式字段按拼写次序为 b16。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/migration/wgmma-to-tcgen05.md@53–61`。

<a id="history-bf84448405652d"></a> **nvidia/blackwell/any/any · wgmma-to-tcgen05**。旧稿中的操作和作用域分别为 `wgmma.mma_async.sync.aligned.m64n256k16.f32.bf16.bf16`：warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×256×16；格式字段按拼写次序为 f32, bf16, bf16。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/migration/wgmma-to-tcgen05.md@63–71`。

<a id="history-b721df33c19507"></a> **nvidia/blackwell/any/any · wgmma-to-tcgen05**。旧稿中的操作和作用域分别为 `wgmma.commit_group.sync.aligned`：warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。；`wgmma.wait_group.sync.aligned`：warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/migration/wgmma-to-tcgen05.md@73–76`。

<a id="history-36085f871d7bf1"></a> **nvidia/blackwell/any/any · wgmma-to-tcgen05**。旧稿中的操作和作用域分别为 `tcgen05.alloc.cta_group::1.sync.aligned.b32`：以列为单位申请 TMEM，遵循相应 CTA group 的参与要求。参与组含 1 个 CTA；格式字段按拼写次序为 b32。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/migration/wgmma-to-tcgen05.md@98–107`。

<a id="history-fa13dceaf0be34"></a> **nvidia/blackwell/any/any · wgmma-to-tcgen05**。旧稿中的操作和作用域分别为 `tcgen05.mma.cta_group::1.kind::f16`：用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 1 个 CTA。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/migration/wgmma-to-tcgen05.md@119–133`。

<a id="history-b9046424435cec"></a> **nvidia/blackwell/any/any · wgmma-to-tcgen05**。旧稿中的操作和作用域分别为 `wgmma.wait_group`：warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。；`tcgen05.mma.fence::before_thread_sync`：用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/migration/wgmma-to-tcgen05.md@135–137`。

<a id="history-25d9719f7cc459"></a> **nvidia/blackwell/any/any · wgmma-to-tcgen05**。旧稿中的操作和作用域分别为 `tcgen05.dealloc.cta_group::1.sync.aligned.b32`：按申请时的地址、列数及参与协议归还 TMEM。参与组含 1 个 CTA；格式字段按拼写次序为 b32。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/migration/wgmma-to-tcgen05.md@144–152`。

<a id="history-3faa6fdbfb1112"></a> **nvidia/blackwell/any/any · wgmma-to-tcgen05**。旧稿中的操作和作用域分别为 `ldmatrix.sync.aligned.m8n8.x4.shared.b16`：一个 warp 共同从共享内存读矩阵 fragment 到寄存器。该形式的向量宽或重复数为 4；格式字段按拼写次序为 b16。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/migration/wgmma-to-tcgen05.md@178–186`。

<a id="history-25f7048062ef70"></a> **nvidia/blackwell/any/any · wgmma-to-tcgen05**。旧稿中的操作和作用域分别为 `tcgen05.mma`：用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/migration/wgmma-to-tcgen05.md@192–194`。

<a id="history-27301f118322a0"></a> **nvidia/blackwell/any/any · wgmma-to-tcgen05**。旧稿中的操作和作用域分别为 `wgmma.mma_async.sync.aligned.m64n256k16.f32.bf16.bf16`：warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×256×16；格式字段按拼写次序为 f32, bf16, bf16。；`wgmma.commit_group.sync.aligned`：warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/migration/wgmma-to-tcgen05.md@220–227`。

<a id="history-d70949de6f6f54"></a> **nvidia/blackwell/any/any · wgmma-to-tcgen05**。旧稿中的操作和作用域分别为 `tcgen05.mma.cta_group::1.kind::f16`：用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 1 个 CTA。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/migration/wgmma-to-tcgen05.md@233–242`。

<a id="history-093d29563bc459"></a> **nvidia/blackwell/any/any · wgmma-to-tcgen05**。旧稿中的操作和作用域分别为 `wgmma.wait_group.sync.aligned`：warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/migration/wgmma-to-tcgen05.md@250–252`。

<a id="history-798dae4ae89125"></a> **nvidia/blackwell/any/any · wgmma-to-tcgen05**。旧稿中的操作和作用域分别为 `tcgen05.mma.fence::before_thread_sync`：用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/migration/wgmma-to-tcgen05.md@258–261`。

<a id="history-d01e591f254bf2"></a> **nvidia/blackwell/any/any · wgmma-to-tcgen05**。在此旧稿的 `m64 x n256 x k16` 行，按其原表头读得 `Blackwell (1-SM)` `m128 x n256 x k16`, `Blackwell (2-SM)` `m256 x n256 x k16`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/migration/wgmma-to-tcgen05.md@325–325`。

<a id="history-4b72805a60d0c4"></a> **nvidia/blackwell/any/any · wgmma-to-tcgen05**。在此旧稿的 `m64 x n128 x k16` 行，按其原表头读得 `Blackwell (1-SM)` `m128 x n128 x k16`, `Blackwell (2-SM)` `m256 x n128 x k16`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/migration/wgmma-to-tcgen05.md@326–326`。

<a id="history-546df755e94a09"></a> **nvidia/blackwell/any/any · double-buffering**。在此旧稿的 `Double-buffer cost` 行，按其原表头读得 `Hopper (Registers)` `2x register usage`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/double-buffering.md@219–219`。

<a id="history-747d5409a26047"></a> **nvidia/blackwell/any/any · double-buffering**。在此旧稿的 `Typical occupancy impact` 行，按其原表头读得 `Hopper (Registers)` `Reduces from 2 to 1 CTA/SM`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/double-buffering.md@220–220`。

<a id="history-944e6dbad5729e"></a> **nvidia/blackwell/any/any · double-buffering**。在此旧稿的 `Max accumulator size` 行，按其原表头读得 `Hopper (Registers)` `~16K elements (register limited)`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/double-buffering.md@222–222`。

<a id="history-61b849e03ab51b"></a> **nvidia/blackwell/any/any · persistent-kernels**。旧稿中的操作和作用域分别为 `ld.shared.b32`：从指定地址空间读到寄存器。格式字段按拼写次序为 b32。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/persistent-kernels.md@57–59`。

<a id="history-e9ad62d1ab0b5e"></a> **nvidia/blackwell/any/any · persistent-kernels**。旧稿中的操作和作用域分别为 `ld.shared.b32`：从指定地址空间读到寄存器。格式字段按拼写次序为 b32。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/persistent-kernels.md@61–63`。

<a id="history-58f6f6a26288ec"></a> **nvidia/generic/any/any · low-precision-accumulation-strategies**。在此旧稿的 `E4M3` 行，按其原表头读得 `Exponent Bits` `4`, `Mantissa Bits` `3`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/low-precision-accumulation-strategies.md@15–15`。

<a id="history-bbd5d7f8b59020"></a> **nvidia/generic/any/any · low-precision-accumulation-strategies**。在此旧稿的 `E5M2` 行，按其原表头读得 `Exponent Bits` `5`, `Mantissa Bits` `2`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/low-precision-accumulation-strategies.md@16–16`。

<a id="history-a3d08535df272b"></a> **nvidia/generic/any/any · low-precision-accumulation-strategies**。在此旧稿的 `FP16` 行，按其原表头读得 `Exponent Bits` `5`, `Mantissa Bits` `10`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/low-precision-accumulation-strategies.md@17–17`。

<a id="history-e12b0fa8a408c1"></a> **nvidia/generic/any/any · low-precision-accumulation-strategies**。在此旧稿的 `BF16` 行，按其原表头读得 `Exponent Bits` `8`, `Mantissa Bits` `7`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/low-precision-accumulation-strategies.md@18–18`。

<a id="history-87805ba957ff0e"></a> **nvidia/generic/any/any · low-precision-accumulation-strategies**。在此旧稿的 `FP32` 行，按其原表头读得 `Exponent Bits` `8`, `Mantissa Bits` `23`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/low-precision-accumulation-strategies.md@19–19`。

<a id="history-7e29216220b18d"></a> **nvidia/generic/any/any · low-precision-accumulation-strategies**。在此旧稿的 `FP32 accumulator` 行，按其原表头读得 `Accumulator Type` `FP32 accumulator`, `Precision` `High (~7.2 decimal digits)`, `Register Usage` `32 bits per element`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/low-precision-accumulation-strategies.md@43–43`。

<a id="history-75fa33fb32a688"></a> **nvidia/generic/any/any · low-precision-accumulation-strategies**。在此旧稿的 `FP16 accumulator` 行，按其原表头读得 `Accumulator Type` `FP16 accumulator`, `Precision` `Low (~3.3 decimal digits)`, `Speed` `~2x on some hardware`, `Register Usage` `16 bits per element`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/low-precision-accumulation-strategies.md@44–44`。

<a id="history-6eb9cef34517d3"></a> **nvidia/generic/any/any · low-precision-accumulation-strategies**。在此旧稿的 `MXFP8 (E5M2)` 行，按其原表头读得 `Element Bit Width` `8`, `Block Size` `32`, `Total Effective Bits` `2 mantissa + shared exp`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/low-precision-accumulation-strategies.md@256–256`。

<a id="history-e7ce28729568b1"></a> **nvidia/generic/any/any · low-precision-accumulation-strategies**。在此旧稿的 `MXFP8 (E4M3)` 行，按其原表头读得 `Element Bit Width` `8`, `Block Size` `32`, `Total Effective Bits` `3 mantissa + shared exp`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/low-precision-accumulation-strategies.md@257–257`。

<a id="history-0cb2afc0a09af7"></a> **nvidia/generic/any/any · low-precision-accumulation-strategies**。在此旧稿的 `MXFP4 (E2M1)` 行，按其原表头读得 `Element Bit Width` `4`, `Block Size` `32`, `Total Effective Bits` `1 mantissa + shared exp`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/low-precision-accumulation-strategies.md@258–258`。

<a id="history-b25e39fb2363b3"></a> **nvidia/generic/any/any · low-precision-accumulation-strategies**。在此旧稿的 `NVFP4 (E2M1)` 行，按其原表头读得 `Element Bit Width` `4`, `Block Size` `16`, `Total Effective Bits` `1 mantissa + shared exp`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/low-precision-accumulation-strategies.md@259–259`。

[返回历史原工况 专题](historical-techniques.md#implementation) · [GPU Wiki 目录](../../README.md)
