# clusterlaunchcontrol · 精确指令变体

以完整拼写和数据空间选变体。下列源字符串见于固定修订，适用目标仍查 PTX ISA 及同输入的 ptxas 对照；静态存在不证明某个历史 kernel 执行了该指令。

<a id="form-clusterlaunchcontrol-query-cancel-get-first-ctaid-v4-b32-b128-6beb76c"></a> **`clusterlaunchcontrol.query_cancel.get_first_ctaid.v4.b32.b128`**。操作 cluster 工作领取或其响应，先检查取消是否成功。该形式的向量宽或重复数为 4；格式字段按拼写次序为 b32, b128。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_tile_scheduler.hpp#L423)

<a id="form-clusterlaunchcontrol-query-cancel-get-first-ctaid-x-b32-b128-87d248c"></a> **`clusterlaunchcontrol.query_cancel.get_first_ctaid::x.b32.b128`**。操作 cluster 工作领取或其响应，先检查取消是否成功。格式字段按拼写次序为 b32, b128。 [定版拼写位置](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/device/sm100/intrinsics.cuh#L161)

<a id="form-clusterlaunchcontrol-query-cancel-get-first-ctaid-y-b32-b128-36c6d16"></a> **`clusterlaunchcontrol.query_cancel.get_first_ctaid::y.b32.b128`**。操作 cluster 工作领取或其响应，先检查取消是否成功。格式字段按拼写次序为 b32, b128。 [定版拼写位置](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/device/sm100/intrinsics.cuh#L162)

<a id="form-clusterlaunchcontrol-query-cancel-get-first-ctaid-z-b32-b128-76977a7"></a> **`clusterlaunchcontrol.query_cancel.get_first_ctaid::z.b32.b128`**。操作 cluster 工作领取或其响应，先检查取消是否成功。格式字段按拼写次序为 b32, b128。 [定版拼写位置](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/device/sm100/intrinsics.cuh#L163)

<a id="form-clusterlaunchcontrol-query-cancel-is-canceled-pred-b128-fc6e266"></a> **`clusterlaunchcontrol.query_cancel.is_canceled.pred.b128`**。操作 cluster 工作领取或其响应，先检查取消是否成功。格式字段按拼写次序为 b128。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_tile_scheduler.hpp#L421)

<a id="form-clusterlaunchcontrol-try-cancel-async-shared-cta-mbarrier-complete-tx-bytes-b128-a9998c2"></a> **`clusterlaunchcontrol.try_cancel.async.shared::cta.mbarrier::complete_tx::bytes.b128`**。操作 cluster 工作领取或其响应，先检查取消是否成功。按完成字节数记入 mbarrier；格式字段按拼写次序为 b128。 [定版拼写位置](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/device/sm100/intrinsics.cuh#L128)

<a id="form-clusterlaunchcontrol-try-cancel-async-shared-cta-mbarrier-complete-tx-bytes-multicast-cluster-all-b128-22cdb52"></a> **`clusterlaunchcontrol.try_cancel.async.shared::cta.mbarrier::complete_tx::bytes.multicast::cluster::all.b128`**。操作 cluster 工作领取或其响应，先检查取消是否成功。按完成字节数记入 mbarrier；格式字段按拼写次序为 b128。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_tile_scheduler.hpp#L400)

[返回clusterlaunchcontrol 专题](operand-and-synchronization-contracts.md#operands) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](operand-and-synchronization-contracts-operands-guide.md#category-0ce000a65)
