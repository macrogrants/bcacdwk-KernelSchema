# 历史原工况 · memory（2）

这些是旧稿中可以定位到原始物理区间的数值/源例。保留作者年代、卡型或前端范围；现有目标须按相应协议独立复查。

<a id="history-15217507cdf9bf"></a> **nvidia/generic/any/any · nvidia-ptx-sync-and-async**。旧稿中的操作和作用域分别为 `cp.async.bulk.tensor.2d.global.shared::cta.add`：异步发起复制；按方向及 completion 形式确定何时可读目的区域。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-sync-and-async.md@236–239`。

<a id="history-f3df9c07284e45"></a> **nvidia/generic/any/any · nvidia-ptx-sync-and-async**。旧稿中的操作和作用域分别为 `st.async.shared::cluster.mbarrier::complete_tx::bytes.f32`：从源寄存器写入指定地址空间。按完成字节数记入 mbarrier；格式字段按拼写次序为 f32。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-sync-and-async.md@275–277`。

<a id="history-c091ae9636de65"></a> **nvidia/generic/any/any · nvidia-ptx-sync-and-async**。旧稿中的操作和作用域分别为 `cp.async.bulk.shared::cluster.shared::cta.mbarrier::complete_tx::bytes`：异步发起复制；按方向及 completion 形式确定何时可读目的区域。按完成字节数记入 mbarrier。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-sync-and-async.md@279–281`。

<a id="history-fc7a449443fedc"></a> **nvidia/generic/any/any · nvidia-ptx-sync-and-async**。旧稿中的操作和作用域分别为 `ldmatrix.sync.aligned.m8n8.x1.shared.b16`：一个 warp 共同从共享内存读矩阵 fragment 到寄存器。该形式的向量宽或重复数为 1；格式字段按拼写次序为 b16。；`ldmatrix.sync.aligned.m8n8.x2.shared.b16`：一个 warp 共同从共享内存读矩阵 fragment 到寄存器。该形式的向量宽或重复数为 2；格式字段按拼写次序为 b16。；`ldmatrix.sync.aligned.m8n8.x4.shared.b16`：一个 warp 共同从共享内存读矩阵 fragment 到寄存器。该形式的向量宽或重复数为 4；格式字段按拼写次序为 b16。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-sync-and-async.md@294–297`。

<a id="history-c99d09ef9c3c4c"></a> **nvidia/generic/any/any · nvidia-ptx-sync-and-async**。旧稿中的操作和作用域分别为 `ldmatrix.sync.aligned.m8n8.x4.trans.shared.b16`：一个 warp 共同从共享内存读矩阵 fragment 到寄存器。使用转置片段布局；该形式的向量宽或重复数为 4；格式字段按拼写次序为 b16。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-sync-and-async.md@299–300`。

<a id="history-931ecda701b034"></a> **nvidia/generic/any/any · nvidia-ptx-sync-and-async**。旧稿中的操作和作用域分别为 `stmatrix.sync.aligned.m8n8.x4.shared.b16`：一个 warp 将寄存器矩阵 fragment 写到共享内存。该形式的向量宽或重复数为 4；格式字段按拼写次序为 b16。；`stmatrix.sync.aligned.m8n8.x4.trans.shared.b16`：一个 warp 将寄存器矩阵 fragment 写到共享内存。使用转置片段布局；该形式的向量宽或重复数为 4；格式字段按拼写次序为 b16。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-sync-and-async.md@302–304`。

[返回历史原工况 专题](historical-techniques.md#memory) · [GPU Wiki 目录](../../README.md)
