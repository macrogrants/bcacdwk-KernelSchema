# 历史原工况 · memory（3）

这些是旧稿中可以定位到原始物理区间的数值/源例。保留作者年代、卡型或前端范围；现有目标须按相应协议独立复查。

<a id="history-c2fd09b12a4438"></a> **nvidia/hopper/any/cutedsl · hopper-cutedsl-sm90**。旧稿中的操作和作用域分别为 `wgmma.fence`：warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/hopper/ref-docs/cutedsl/hopper-cutedsl-sm90.md@43–46`。

<a id="history-5012891e36924f"></a> **nvidia/hopper/any/cutedsl · hopper-cutedsl-sm90**。旧稿中的操作和作用域分别为 `cp.async`：异步发起复制；按方向及 completion 形式确定何时可读目的区域。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/hopper/ref-docs/cutedsl/hopper-cutedsl-sm90.md@99–106`。

[返回历史原工况 专题](historical-techniques.md#memory) · [GPU Wiki 目录](../../README.md)
