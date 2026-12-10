# 历史原工况 · traffic-window

这些是旧稿中可以定位到原始物理区间的数值/源例。保留作者年代、卡型或前端范围；现有目标须按相应协议独立复查。

<a id="history-0e5d906b0e9f7b"></a> **nvidia/generic/any/any · ncu-profile-driven-optimization-workflow**。旧稿中的操作和作用域分别为 `cp.async`：异步发起复制；按方向及 completion 形式确定何时可读目的区域。；`ld.global`：从指定地址空间读到寄存器。；`st.global`：从源寄存器写入指定地址空间。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/ncu-profile-driven-optimization-workflow.md@183–187`。

[返回历史原工况 专题](b300-async-copy.md#traffic-window) · [GPU Wiki 目录](../../../../README.md)
