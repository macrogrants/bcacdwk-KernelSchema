# cuda-cpp 在已有旧卡案例中的适用条件



<a id="correctness"></a>

## 边缘、精度与正确性

nvidia/blackwell/any/any 的旧稿「Caveats」记录以下条件。分组 GEMM 的 M 按 expert 变，host 或 device scheduler 用组边界把全局 tile id 还原为 expert 与局部 tile；动态小组和 tail 影响利用率。排名/评测漏洞归测试边界。 原始位置 ebce3d75 的 gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/grouped-gemm.md 第 172-179 行。

nvidia/blackwell/any/any 的旧稿「Accuracy Considerations」记录以下条件。software exp 通过 range reduction 后用 FMA 多项式近似并重建指数；需与 exp2 参考核误差。SFU 需求、数据类型及负载决定原 B200/B300 可比性。 原始位置 ebce3d75 的 gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/software-exp.md 第 184-192 行。

[逐原题的边界与输出验证](historical-techniques-correctness.md)。

[原工况和例中指令](historical-techniques-correctness-source-observations.md)。

<a id="memory"></a>

## 布局、向量与访存

nvidia/blackwell/any/any 的旧稿「Mode: MXF8/MXF4/NVF4 Block-Scaled Matrix Multiplication」记录以下条件。NVF4 与 MXF4 都能用 E2M1 payload；scale 每组的长度、UE8M0/UE4M3 表示与 global scale 分别随 kind/格式核。旧稿的一律转 UE8M0 说法由厂商表和示例 89 收窄。 原始位置 ebce3d75 的 gpu-wiki/docs/nvidia/blackwell/kernel-opt/hands-on/block-scaled-mma.md 第 3-24 行。

nvidia/blackwell/any/any 的旧稿「Caveats」记录以下条件。DeepGEMM 的 Hopper 路径与 SM100 路径在 scale 打包、WGMMA/tcgen05 与 promotion 上不同；固定版本 README 要求对 scale 做 TMA 对齐与相应转置。 原始位置 ebce3d75 的 gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/deepgemm.md 第 153-158 行。

[逐原题的布局、向量化与地址](historical-techniques-memory.md)。

[原工况和例中指令（1）](historical-techniques-memory-source-observations-1.md)。

[原工况和例中指令（2）](historical-techniques-memory-source-observations-2.md)。

[原工况和例中指令（3）](historical-techniques-memory-source-observations-3.md)。

<a id="scheduling"></a>

## 发射、阶段与同步

nvidia/blackwell/any/any 的旧稿「Warp Specialization Changes」记录以下条件。从 WGMMA 迁移至 tcgen05 需把 D 改用 TMEM 并重做读回和 group 完成协议。swizzle、单次 M/N/K 必须按 descriptor 与 variant 核，无统一 128 B 规则。 原始位置 ebce3d75 的 gpu-wiki/docs/nvidia/blackwell/kernel-opt/migration/wgmma-to-tcgen05.md 第 292-320 行。

nvidia/blackwell/any/any 的旧稿「CUTLASS SM100 Schedule」记录以下条件。原 SM100 NVFP4 使用 ptr-array warp-specialized schedule，stage 中分别存 A/B 与 SFA/SFB；SM103 的输入和运行检查回各自 collective。 原始位置 ebce3d75 的 gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/nvfp4-gemm.md 第 27-56 行。

[逐原题的调度、状态与同步](historical-techniques-scheduling.md)。

[原工况和例中指令（1）](historical-techniques-scheduling-source-observations-1.md)。

[原工况和例中指令（2）](historical-techniques-scheduling-source-observations-2.md)。

<a id="implementation"></a>

## 实现与适用的目标

nvidia/blackwell-geforce/any/cuda 的旧稿「SM120 NVFP4 Decode GEMM Production Lessons」记录以下条件。原 SM120 NVFP4 decode 与 RMSNorm/MLP 比较将 split-K、workspace 或 PDL 的组件计时再接同配置 graph replay、prompt 精度和服务延迟。逐失败条件见 91–114。 原始位置 ebce3d75 的 gpu-wiki/docs/nvidia/blackwell-geforce/ref-docs/cuda/sm120-nvfp4-decode-gemm-production-lessons.md 第 1-6 行。

nvidia/blackwell/any/any 的旧稿「Common Migration Pitfalls」记录以下条件。从 WGMMA 迁移至 tcgen05 需把 D 改用 TMEM 并重做读回和 group 完成协议。swizzle、单次 M/N/K 必须按 descriptor 与 variant 核，无统一 128 B 规则。 原始位置 ebce3d75 的 gpu-wiki/docs/nvidia/blackwell/kernel-opt/migration/wgmma-to-tcgen05.md 第 333-344 行。

[返回 GPU Wiki 目录](../../README.md#by-problem)

[逐原题的实现选择](historical-techniques-implementation.md)。

[原工况和例中指令（1）](historical-techniques-implementation-source-observations-1.md)。

[原工况和例中指令（2）](historical-techniques-implementation-source-observations-2.md)。
