# 历史原工况 · scheduling（2）

这些是旧稿中可以定位到原始物理区间的数值/源例。保留作者年代、卡型或前端范围；现有目标须按相应协议独立复查。

<a id="history-449a1cfb9264ae"></a> **nvidia/generic/any/any · ptx-instruction-evolution-a100-h100-b200**。旧稿中的操作和作用域分别为 `cp.async`：异步发起复制；按方向及 completion 形式确定何时可读目的区域。；`mma.sync`：参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。；`cp.async.commit_group`：异步发起复制；按方向及 completion 形式确定何时可读目的区域。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/ptx-instruction-evolution-a100-h100-b200.md@96–97`。

<a id="history-9712b362248443"></a> **nvidia/generic/any/any · ptx-instruction-evolution-a100-h100-b200**。旧稿中的操作和作用域分别为 `wgmma.commit`：warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/ptx-instruction-evolution-a100-h100-b200.md@99–100`。

<a id="history-4e50eeb2417489"></a> **nvidia/generic/any/any · ptx-instruction-evolution-a100-h100-b200**。旧稿中的操作和作用域分别为 `tcgen05.cp`：用共享内存描述符向 TMEM 复制。；`tcgen05.mma`：用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。；`tcgen05.ld`：按 warp 所选访问形状将 TMEM 读入寄存器。；`tcgen05.commit`：将 issuing thread 先前的同组异步 tcgen 工作关联到 mbarrier。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/ptx-instruction-evolution-a100-h100-b200.md@102–104`。

<a id="history-38641b0d770c8f"></a> **nvidia/generic/any/any · ptx-instruction-set**。旧稿中的操作和作用域分别为 `ld.global.f32`：从指定地址空间读到寄存器。格式字段按拼写次序为 f32。；`ld.shared.v4.f32`：从指定地址空间读到寄存器。该形式的向量宽或重复数为 4；格式字段按拼写次序为 f32。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/ptx-instruction-set.md@208–210`。

<a id="history-08000075027d09"></a> **nvidia/generic/any/any · ptx-instruction-set**。旧稿中的操作和作用域分别为 `ld.global.ca.f32`：从指定地址空间读到寄存器。格式字段按拼写次序为 f32。；`ld.global.cg.f32`：从指定地址空间读到寄存器。格式字段按拼写次序为 f32。；`ld.global.cs.f32`：从指定地址空间读到寄存器。格式字段按拼写次序为 f32。；`ld.global.lu.f32`：从指定地址空间读到寄存器。格式字段按拼写次序为 f32。；`ld.global.cv.f32`：从指定地址空间读到寄存器。格式字段按拼写次序为 f32。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/ptx-instruction-set.md@212–217`。

<a id="history-7392ab945f3c46"></a> **nvidia/generic/any/any · ptx-instruction-set**。旧稿中的操作和作用域分别为 `ld.global.acquire.gpu.f32`：从指定地址空间读到寄存器。格式字段按拼写次序为 f32。；`ld.global.relaxed.sys.f32`：从指定地址空间读到寄存器。格式字段按拼写次序为 f32。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/ptx-instruction-set.md@219–221`。

<a id="history-d02a4424dd5bb1"></a> **nvidia/generic/any/any · ptx-instruction-set**。旧稿中的操作和作用域分别为 `st.global.f32`：从源寄存器写入指定地址空间。格式字段按拼写次序为 f32。；`st.shared.v2.f32`：从源寄存器写入指定地址空间。该形式的向量宽或重复数为 2；格式字段按拼写次序为 f32。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/ptx-instruction-set.md@227–229`。

<a id="history-6937af0e337cbd"></a> **nvidia/generic/any/any · ptx-instruction-set**。旧稿中的操作和作用域分别为 `st.global.wb.f32`：从源寄存器写入指定地址空间。格式字段按拼写次序为 f32。；`st.global.cg.f32`：从源寄存器写入指定地址空间。格式字段按拼写次序为 f32。；`st.global.cs.f32`：从源寄存器写入指定地址空间。格式字段按拼写次序为 f32。；`st.global.wt.f32`：从源寄存器写入指定地址空间。格式字段按拼写次序为 f32。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/ptx-instruction-set.md@231–235`。

<a id="history-38b806ec7f2d80"></a> **nvidia/generic/any/any · ptx-instruction-set**。旧稿中的操作和作用域分别为 `st.global.release.gpu.f32`：从源寄存器写入指定地址空间。格式字段按拼写次序为 f32。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/ptx-instruction-set.md@237–238`。

<a id="history-90fd154b016712"></a> **nvidia/generic/any/any · ptx-instruction-set**。旧稿中的操作和作用域分别为 `shfl.sync.up.b32`：掩码内的 warp lane 按索引、偏移或异或掩码交换寄存器。格式字段按拼写次序为 b32。；`shfl.sync.down.b32`：掩码内的 warp lane 按索引、偏移或异或掩码交换寄存器。格式字段按拼写次序为 b32。；`shfl.sync.bfly.b32`：掩码内的 warp lane 按索引、偏移或异或掩码交换寄存器。格式字段按拼写次序为 b32。；`shfl.sync.idx.b32`：掩码内的 warp lane 按索引、偏移或异或掩码交换寄存器。格式字段按拼写次序为 b32。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/ptx-instruction-set.md@284–288`。

<a id="history-8deaf7f088997a"></a> **nvidia/generic/any/any · ptx-instruction-set**。旧稿中的操作和作用域分别为 `redux.sync.add.s32`：在给定成员掩码内进行 warp 归约。格式字段按拼写次序为 s32。；`redux.sync.min.u32`：在给定成员掩码内进行 warp 归约。格式字段按拼写次序为 u32。；`redux.sync.max.s32`：在给定成员掩码内进行 warp 归约。格式字段按拼写次序为 s32。；`redux.sync.and.b32`：在给定成员掩码内进行 warp 归约。格式字段按拼写次序为 b32。；`redux.sync.or.b32`：在给定成员掩码内进行 warp 归约。格式字段按拼写次序为 b32。；`redux.sync.xor.b32`：在给定成员掩码内进行 warp 归约。格式字段按拼写次序为 b32。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/ptx-instruction-set.md@364–369`。

<a id="history-bc1fe0ae400a07"></a> **nvidia/generic/any/any · ptx-instruction-set**。旧稿中的操作和作用域分别为 `st.global.u32`：从源寄存器写入指定地址空间。格式字段按拼写次序为 u32。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/ptx-instruction-set.md@375–378`。

<a id="history-3fd73c8e147bea"></a> **nvidia/generic/any/any · ptx-programming-model**。旧稿中的操作和作用域分别为 `ld.generic`：从指定地址空间读到寄存器。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/ptx-programming-model.md@51–52`。

<a id="history-2800de336bf5f3"></a> **nvidia/generic/any/any · ptx-programming-model**。在此旧稿的 `.b8, .b16, .b32, .b64` 行，按其原表头读得 `Type` `.b8, .b16, .b32, .b64`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/ptx-programming-model.md@69–69`。

<a id="history-d24eb227d6fd4a"></a> **nvidia/generic/any/any · ptx-programming-model**。在此旧稿的 `.u8, .u16, .u32, .u64` 行，按其原表头读得 `Type` `.u8, .u16, .u32, .u64`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/ptx-programming-model.md@70–70`。

<a id="history-2e9df2474b984b"></a> **nvidia/generic/any/any · ptx-programming-model**。在此旧稿的 `.s8, .s16, .s32, .s64` 行，按其原表头读得 `Type` `.s8, .s16, .s32, .s64`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/ptx-programming-model.md@71–71`。

<a id="history-6f3aba8491624f"></a> **nvidia/generic/any/any · ptx-programming-model**。在此旧稿的 `.f16` 行，按其原表头读得 `Type` `.f16`, `Precision` `IEEE FP16`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/ptx-programming-model.md@77–77`。

<a id="history-6ecf72236e70f4"></a> **nvidia/generic/any/any · ptx-programming-model**。在此旧稿的 `.bf16` 行，按其原表头读得 `Type` `.bf16`, `Precision` `BFloat16`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/ptx-programming-model.md@78–78`。

<a id="history-d8e8a0c0a36295"></a> **nvidia/generic/any/any · ptx-programming-model**。在此旧稿的 `.f32` 行，按其原表头读得 `Type` `.f32`, `Precision` `IEEE FP32`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/ptx-programming-model.md@79–79`。

<a id="history-45408ce7dcb2a7"></a> **nvidia/generic/any/any · ptx-programming-model**。在此旧稿的 `.f64` 行，按其原表头读得 `Type` `.f64`, `Precision` `IEEE FP64`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/ptx-programming-model.md@80–80`。

<a id="history-b08645a83a2266"></a> **nvidia/generic/any/any · ptx-programming-model**。在此旧稿的 `.tf32` 行，按其原表头读得 `Type` `.tf32`, `Precision` `TF32`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/ptx-programming-model.md@81–81`。

<a id="history-b337e1a4ac8e9a"></a> **nvidia/generic/any/any · ptx-programming-model**。在此旧稿的 `.e4m3` 行，按其原表头读得 `Type` `.e4m3`, `Precision` `FP8 E4M3`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/ptx-programming-model.md@82–82`。

<a id="history-9ec08c9b8c3556"></a> **nvidia/generic/any/any · ptx-programming-model**。在此旧稿的 `.e5m2` 行，按其原表头读得 `Type` `.e5m2`, `Precision` `FP8 E5M2`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/ptx-programming-model.md@83–83`。

<a id="history-752a502440e0a8"></a> **nvidia/generic/any/any · ptx-programming-model**。在此旧稿的 `.e2m3` 行，按其原表头读得 `Type` `.e2m3`, `Precision` `FP6 E2M3`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/ptx-programming-model.md@84–84`。

<a id="history-0a4eedcf327a6f"></a> **nvidia/generic/any/any · ptx-programming-model**。在此旧稿的 `.e3m2` 行，按其原表头读得 `Type` `.e3m2`, `Precision` `FP6 E3M2`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/ptx-programming-model.md@85–85`。

<a id="history-b379979c256c9e"></a> **nvidia/generic/any/any · ptx-programming-model**。在此旧稿的 `.e2m1` 行，按其原表头读得 `Type` `.e2m1`, `Precision` `FP4 E2M1`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/ptx-programming-model.md@86–86`。

<a id="history-360f64bcfbc787"></a> **nvidia/generic/any/any · ptx-programming-model**。在此旧稿的 `%clock64` 行，按其原表头读得 `Register` `%clock64`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/ptx-programming-model.md@147–147`。

<a id="history-256ff1507e5c2b"></a> **nvidia/generic/any/any · ptx-programming-model**。旧稿中的操作和作用域分别为 `fence.sc.gpu`：在所列 scope 或 proxy 间建立内存序；需要到达与会合时另选同步。；`fence.acq_rel.sys`：在所列 scope 或 proxy 间建立内存序；需要到达与会合时另选同步。；`fence.proxy.alias`：在所列 scope 或 proxy 间建立内存序；需要到达与会合时另选同步。；`fence.proxy.async`：在所列 scope 或 proxy 间建立内存序；需要到达与会合时另选同步。；`cp.async`：异步发起复制；按方向及 completion 形式确定何时可读目的区域。；`fence.proxy.async.global`：在所列 scope 或 proxy 间建立内存序；需要到达与会合时另选同步。；`fence.proxy.async.shared::cta`：在所列 scope 或 proxy 间建立内存序；需要到达与会合时另选同步。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/ptx-programming-model.md@252–257`。

<a id="history-3b624ebeb45246"></a> **nvidia/generic/any/any · ptx-programming-model**。旧稿中的操作和作用域分别为 `ld.param.u64`：从指定地址空间读到寄存器。格式字段按拼写次序为 u64。；`ld.param.u32`：从指定地址空间读到寄存器。格式字段按拼写次序为 u32。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/ptx-programming-model.md@333–334`。

<a id="history-1409c8ab2dcd9c"></a> **nvidia/generic/any/any · ptx-sass-programming**。在此旧稿的 `.reg` 行，按其原表头读得 `Latency (cycles)` `1`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/ptx-sass-programming.md@34–34`。

<a id="history-c9070178480d92"></a> **nvidia/generic/any/any · ptx-sass-programming**。在此旧稿的 `.shared` 行，按其原表头读得 `Latency (cycles)` `~5`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/ptx-sass-programming.md@35–35`。

<a id="history-ede8bc25453444"></a> **nvidia/generic/any/any · ptx-sass-programming**。在此旧稿的 `.global` 行，按其原表头读得 `Latency (cycles)` `~500`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/ptx-sass-programming.md@36–36`。

<a id="history-2bb31609bec369"></a> **nvidia/generic/any/any · ptx-sass-programming**。在此旧稿的 `.local` 行，按其原表头读得 `Latency (cycles)` `~500`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/ptx-sass-programming.md@37–37`。

<a id="history-b5c0266fd669ac"></a> **nvidia/generic/any/any · ptx-sass-programming**。在此旧稿的 `.const` 行，按其原表头读得 `Latency (cycles)` `1–5`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/ptx-sass-programming.md@38–38`。

<a id="history-1062b4241e5228"></a> **nvidia/generic/any/any · ptx-sass-programming**。旧稿中的操作和作用域分别为 `wgmma.mma_async.sync.aligned.m64n256k16.f32.bf16.bf16`：warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×256×16；格式字段按拼写次序为 f32, bf16, bf16。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/ptx-sass-programming.md@88–93`。

<a id="history-bb2cdbf95a99b4"></a> **nvidia/generic/any/any · ptx-sass-programming**。旧稿中的操作和作用域分别为 `fence.proxy.async`：在所列 scope 或 proxy 间建立内存序；需要到达与会合时另选同步。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/ptx-sass-programming.md@99–102`。

<a id="history-5a8dd88337fb02"></a> **nvidia/generic/any/any · ptx-sass-programming**。旧稿中的操作和作用域分别为 `mbarrier.init.shared.b64`：在指定 barrier 的当前 phase 管理到达、事务或完成。格式字段按拼写次序为 b64。；`mbarrier.arrive.shared.b64`：在指定 barrier 的当前 phase 管理到达、事务或完成。格式字段按拼写次序为 b64。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/ptx-sass-programming.md@104–106`。

<a id="history-e4d637ec2807f1"></a> **nvidia/generic/any/any · ptx-sass-programming**。旧稿中的操作和作用域分别为 `cp.async`：异步发起复制；按方向及 completion 形式确定何时可读目的区域。；`cp.async.ca.shared.global`：异步发起复制；按方向及 completion 形式确定何时可读目的区域。；`cp.async.commit_group`：异步发起复制；按方向及 completion 形式确定何时可读目的区域。；`cp.async.wait_group`：异步发起复制；按方向及 completion 形式确定何时可读目的区域。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/ptx-sass-programming.md@112–115`。

<a id="history-45a629b98bf9fe"></a> **nvidia/generic/any/any · ptx-sass-programming**。旧稿中的操作和作用域分别为 `cp.async.bulk.tensor.2d.shared::cluster.global.mbarrier::complete_tx::bytes`：异步发起复制；按方向及 completion 形式确定何时可读目的区域。按完成字节数记入 mbarrier。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/ptx-sass-programming.md@117–119`。

<a id="history-492d748b01c918"></a> **nvidia/generic/any/any · ptx-sass-programming**。旧稿中的操作和作用域分别为 `ld.global.v4.f32`：从指定地址空间读到寄存器。该形式的向量宽或重复数为 4；格式字段按拼写次序为 f32。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/ptx-sass-programming.md@154–158`。

<a id="history-809c2deaff93be"></a> **nvidia/generic/any/any · ptx-sass-programming**。旧稿中的操作和作用域分别为 `shfl.sync.idx.b32`：掩码内的 warp lane 按索引、偏移或异或掩码交换寄存器。格式字段按拼写次序为 b32。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/ptx-sass-programming.md@169–171`。

<a id="history-58e111b3bdba1d"></a> **nvidia/generic/any/any · ptx-sass-programming**。旧稿中的操作和作用域分别为 `shfl.sync.down.b32`：掩码内的 warp lane 按索引、偏移或异或掩码交换寄存器。格式字段按拼写次序为 b32。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/ptx-sass-programming.md@173–178`。

<a id="history-17e816a5400228"></a> **nvidia/generic/any/any · ptx-sass-programming**。旧稿中的操作和作用域分别为 `cp.async.wait_group`：异步发起复制；按方向及 completion 形式确定何时可读目的区域。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/ptx-sass-programming.md@244–245`。

<a id="history-da2d9bae836aca"></a> **nvidia/generic/any/any · ptx-sass-programming**。旧稿中的操作和作用域分别为 `cp.async`：异步发起复制；按方向及 completion 形式确定何时可读目的区域。；`cp.async.commit_group`：异步发起复制；按方向及 completion 形式确定何时可读目的区域。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/ptx-sass-programming.md@247–250`。

<a id="history-ee813a49b191ef"></a> **nvidia/generic/any/any · ptx-sass-programming**。旧稿中的操作和作用域分别为 `cp.async.wait_group`：异步发起复制；按方向及 completion 形式确定何时可读目的区域。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/ptx-sass-programming.md@252–253`。

<a id="history-dc37ce97c471fc"></a> **nvidia/generic/any/any · ptx-sass-programming**。旧稿中的操作和作用域分别为 `wgmma.mma_async.sync.aligned.m64n256k16.f32.bf16.bf16`：warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×256×16；格式字段按拼写次序为 f32, bf16, bf16。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/ptx-sass-programming.md@292–301`。

<a id="history-49f2aa51decf54"></a> **nvidia/generic/any/any · ptx-sass-programming**。在此旧稿的 `Stall Count` 行，按其原表头读得 `Bits` `4 bits`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/ptx-sass-programming.md@320–320`。

<a id="history-27fb65d82a1ccf"></a> **nvidia/generic/any/any · ptx-sass-programming**。在此旧稿的 `Yield Flag` 行，按其原表头读得 `Bits` `1 bit`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/ptx-sass-programming.md@321–321`。

<a id="history-849c196608d447"></a> **nvidia/generic/any/any · ptx-sass-programming**。在此旧稿的 `Write Barrier` 行，按其原表头读得 `Bits` `3 bits`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/ptx-sass-programming.md@322–322`。

<a id="history-48e45ea44e5a5e"></a> **nvidia/generic/any/any · ptx-sass-programming**。在此旧稿的 `Read Barrier` 行，按其原表头读得 `Bits` `3 bits`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/ptx-sass-programming.md@323–323`。

<a id="history-162b96658d332c"></a> **nvidia/generic/any/any · ptx-sass-programming**。在此旧稿的 `Wait Mask` 行，按其原表头读得 `Bits` `6 bits`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/ptx-sass-programming.md@324–324`。

<a id="history-437c60a72573c4"></a> **nvidia/generic/any/any · ptx-sass-programming**。在此旧稿的 `2 (double buffering)` 行，按其原表头读得 `Stages` `2 (double buffering)`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/ptx-sass-programming.md@421–421`。

<a id="history-04349209e61391"></a> **nvidia/generic/any/any · ptx-sass-programming**。在此旧稿的 `3 (triple buffering)` 行，按其原表头读得 `Stages` `3 (triple buffering)`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/ptx-sass-programming.md@422–422`。

<a id="history-7dbc1d2d0667c1"></a> **nvidia/generic/any/any · ptx-sass-programming**。在此旧稿的 `4+` 行，按其原表头读得 `Stages` `4+`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/ptx-sass-programming.md@423–423`。

[返回历史原工况 专题](historical-techniques.md#scheduling) · [GPU Wiki 目录](../../README.md)
