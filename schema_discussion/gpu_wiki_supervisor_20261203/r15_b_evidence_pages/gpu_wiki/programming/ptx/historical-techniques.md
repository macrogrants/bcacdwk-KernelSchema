# ptx 在已有旧卡案例中的适用条件



<a id="correctness"></a>

## 边缘、精度与正确性

nvidia/blackwell/any/any 的旧稿「PTX-Level FMA Chain」记录以下条件。software exp 通过 range reduction 后用 FMA 多项式近似并重建指数；需与 exp2 参考核误差。SFU 需求、数据类型及负载决定原 B200/B300 可比性。 原始位置 ebce3d75 的 gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/software-exp.md 第 142-183 行。

nvidia/blackwell/any/any 的旧稿「Overlapping MMA with Epilogue via Double-Buffering」记录以下条件。融合让后续操作在 accumulator drain 时消费结果，节省中间 global round trip；分片完成、跨设备同步和新增寄存器需分别核。 原始位置 ebce3d75 的 gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/epilogue-fusion.md 第 51-129 行。

[逐原题的边界与输出验证](historical-techniques-correctness.md)。

<a id="memory"></a>

## 布局、向量与访存

nvidia/blackwell/any/any 的旧稿「SM100 Path (Blackwell, tcgen05.mma)」记录以下条件。DeepGEMM 的 Hopper 路径与 SM100 路径在 scale 打包、WGMMA/tcgen05 与 promotion 上不同；固定版本 README 要求对 scale 做 TMA 对齐与相应转置。 原始位置 ebce3d75 的 gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/fp8-block-scale-gemm.md 第 46-73 行。

nvidia/blackwell/any/any 的旧稿「Pattern: TMA Warp + MMA Warp + Epilogue Warp」记录以下条件。Hopper 的 TMA/WGMMA 与 Blackwell 的 TMA/UMMA/TMEM epilogue 分工不同；哪个 warp 发起，哪个 warp 等待和回写，依具体 schedule。 原始位置 ebce3d75 的 gpu-wiki/docs/nvidia/blackwell/kernel-opt/hands-on/three-role-warp-specialization.md 第 3-41 行。

[逐原题的布局、向量化与地址](historical-techniques-memory.md)。

[原工况和例中指令（1）](historical-techniques-memory-source-observations-1.md)。

[原工况和例中指令（2）](historical-techniques-memory-source-observations-2.md)。

<a id="scheduling"></a>

## 发射、阶段与同步

nvidia/generic/any/any 的旧稿「PTX MMA Instruction Evolution (NVIDIA General)」记录以下条件。WMMA 的片段接口、mma.sync 的 lane fragment、wgmma 的四 warp 参与及 tcgen05 的 TMEM D 是不同世代合同；PTX 到 SASS 的细节用版本化构建核。 原始位置 ebce3d75 的 gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-mma-instructions.md 第 1-2 行。

[逐原题的调度、状态与同步](historical-techniques-scheduling.md)。

[原工况和例中指令（1）](historical-techniques-scheduling-source-observations-1.md)。

[原工况和例中指令（2）](historical-techniques-scheduling-source-observations-2.md)。

<a id="implementation"></a>

## 实现与适用的目标

nvidia/blackwell/any/any 的旧稿「Pattern: Double-Buffered TMEM」记录以下条件。TMEM 容纳 accumulator；CUDA ALU 使用前要从 TMEM 读到寄存器。双缓冲须让前一块完成 drain 才覆盖，还要为两块各留足列。 原始位置 ebce3d75 的 gpu-wiki/docs/nvidia/blackwell/kernel-opt/hands-on/tcgen05-mma-tmem.md 第 31-55 行。

nvidia/hopper/any/any 的旧稿「Pattern: Efficient type conversion via PTX inline」记录以下条件。FP8/16 转换的 lane packing 与舍入模式决定结果；以实际 emit 的 cvt 选项和输入顺序核，跨版本自动向量化需实物。 原始位置 ebce3d75 的 gpu-wiki/docs/nvidia/hopper/kernel-opt/hands-on/vectorized-fp8-conversion.md 第 3-24 行。

[返回 GPU Wiki 目录](../../README.md#by-problem)

[逐原题的实现选择](historical-techniques-implementation.md)。

[原工况和例中指令](historical-techniques-implementation-source-observations.md)。
