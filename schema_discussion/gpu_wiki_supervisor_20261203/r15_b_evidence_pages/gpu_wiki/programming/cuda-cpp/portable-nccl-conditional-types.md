# PORTABLE nccl · 复合类型与条件选择

先确定实例化哪个特化。或条件列出允许的组合；且条件须同时成立。编译失败时，可先检查选择到哪一支，再逐项核数据类型和布局。

<a id="pred-8d2891f715ad4a5"></a> `::copyGlobalShared_WarpUnrolled`。要求有符号类型；实际模板参数 `IntBytes`。 [原特化第 470 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/op128.h#L470)

<a id="pred-33f822596f27f82"></a> `::reduceCopyPacks`。要求有符号类型；实际模板参数 `IntBytes`。 [原特化第 41 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/common_kernel.h#L41)

<a id="pred-c003822db4a2073"></a> `ncclCoopTile`。编译分支 NCCL_CHECK_CUDACC 生效时，（调用判定 `isPow2` 的结果须为真；判定实参 `nThreadsPow2`）且（`nThreadsPow2` 取值至多为 `32`）。 [原特化第 76 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/coop.h#L76)

[返回PORTABLE nccl 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-956856639)
