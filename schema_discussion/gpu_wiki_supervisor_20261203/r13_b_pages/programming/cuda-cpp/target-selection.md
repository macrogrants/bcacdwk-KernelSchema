# 库分发、编译目标和原版本的使用条件

H5 编排读稿。内部合同与 ATH 正式接口材料沿用原受众。

<a id="target-evidence"></a>

## 目标名来自注释、编译还是实际设备

分开记录源中的 target 拼写、展开的 nvcc gencode、PTX .target、实际 cubin 和设备自报 CC。文档列名和注释仅用于查找。例 89 的显式 compute_103a,code=sm_103a 可避开同时生成 generic 分支的路径。成功链接后仍须检查选定 kernel 是否到达 launch 和输出核对。

<a id="flashinfer-dispatch"></a>

## FlashInfer 同一 CC 为何选到不同后端

固定 0cb2bc9b 的 C++ CUTLASS mm_fp4 在 CC10.3 有专用 JIT，M128、N128/192/256、K768 和两种输出组成六个候选。wrapper 从 packed B 恢复逻辑 K，K/N 需整除 32，检查 scale、输出形状与 FP16/BF16。CuTe DSL 分支把 Sm103Kernel 设为 None，其专用 tactic 不生效。同一版的文档支持表只能给可选后端。

<a id="libraries"></a>

## 独立库的合同和作者计时按哪层合并

FlashMLA 的 SM90 dense decode 在该版限定 MQA 与 BF16 KV，sparse decode 给 SM90/SM100、MQA 与 FP8 KV。DeepGEMM 在 SM90/SM100 使用不同左侧 scale 编码与 TMA 对齐/转置。cuLA 作者 GB300 表要区分 kernel-only 和 wrapper，FlashInfer 的 B200 0.6.2 benchmark 保留原命令窗口。一般库函数以真实参数、返回值和调用者限定，纯工程连接按原源定位。

编辑原证索引。[r03_b_flashinfer_dispatch.tsv](../../../r03_b_flashinfer_dispatch.tsv) · [r11_a_repositories.tsv](../../../r11_a_repositories.tsv) · [r11_a_targets.tsv.gz](../../../r11_a_targets.tsv.gz)
