# 布局、向量化与地址 · 按原工作负载查旧卡经验

旧稿是原作者的历史观察。按下面每条的卡、前端、形状和实现条件选用；改目标后须重做相同的输出或计时检验。仅供有权访问固定历史树的读者，原图、原稿与私有材料留原处。

<a id="h530"></a>

### tcgen05-mma-tmem · nvidia/blackwell/any/any

TMEM 容纳 accumulator；CUDA ALU 使用前要从 TMEM 读到寄存器。双缓冲须让前一块完成 drain 才覆盖，还要为两块各留足列。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/hands-on/tcgen05-mma-tmem.md，3-30 行`。

<a id="h531"></a>

### three-role-warp-specialization · nvidia/blackwell/any/any

Hopper 的 TMA/WGMMA 与 Blackwell 的 TMA/UMMA/TMEM epilogue 分工不同；哪个 warp 发起，哪个 warp 等待和回写，依具体 schedule。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/hands-on/three-role-warp-specialization.md，3-41 行`。

<a id="h576"></a>

### fp8-block-scale-gemm · nvidia/blackwell/any/any

DeepGEMM 的 Hopper 路径与 SM100 路径在 scale 打包、WGMMA/tcgen05 与 promotion 上不同；固定版本 README 要求对 scale 做 TMA 对齐与相应转置。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/fp8-block-scale-gemm.md，46-73 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/fp8-block-scale-gemm.md，22-45 行`。

<a id="h634"></a>

### cuda-cpp · nvidia/blackwell/any/any

把 TMA 每 stage 的预期字节与 arrive 对齐；CTA 中的单发起者发 MMA，alloc/dealloc 则需要规范指定的全 warp 参与。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/languages/cuda-cpp.md，7-47 行`。

<a id="h637"></a>

### cute-dsl · nvidia/blackwell/any/any

按 1/2SM atom 及 A/B 存储位置实例化 tiled MMA。TMA copy 附带 descriptor 和坐标，不可把普通线性偏移当坐标张量。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/languages/cute-dsl.md，5-18 行`。

<a id="h687"></a>

### pipeline-stalls · nvidia/blackwell/any/any

将 TMA readiness、tensor issue、非 MMA 工作及 stage 循环分离；sectors、等待和 active-cycle 指标要带原分母与真实工作负载。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/patterns/pipeline-stalls.md，35-42 行`。

<a id="h290"></a>

### flash-attention-4-warp-specialization-2cta · nvidia/blackwell/any/any

attention 把 QK、softmax、PV 的异步工作和不同执行单元重叠；warp 分工与 TMEM D 在原架构下分别核，算法级比较回原输入。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/ref-docs/flash-attention-4-warp-specialization-2cta.md，1-6 行`。

<a id="h291"></a>

### nvfp4-mxfp4-numeric-system-quantization · nvidia/blackwell/any/any

FP4 payload、scale 表示和物理 scale layout 分列。UE8M0/32 与 UE4M3/16 依 MMA kind 配对；用独立解包参考核结果。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/ref-docs/nvfp4-mxfp4-numeric-system-quantization.md，1-6 行`。

<a id="h541"></a>

### nvfp4-gemv · nvidia/blackwell/b200/any

GEMV 大权重流式扫过、向量或 scale 可重复使用；按流选 cache policy、对齐 load 宽度与每 CTA 寄存器预算，收益只归原 shape。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/b200/kernel-opt/kernels/nvfp4-gemv.md，32-49 行`。

<a id="h330"></a>

### nvidia-ptx-sync-and-async · nvidia/generic/any/any

异步 copy 的发起、提交、完成与其他线程的可见性分开；barrier、fence、wait 各自有参与范围。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/common/ref-docs/nvidia-ptx-sync-and-async.md，1-336 行`。

<a id="h810"></a>

### flash-attention-hopper · nvidia/hopper/any/any

SM90 TMA producer 与 WGMMA consumer 以 mbarrier 协调，WGMMA 的一个 warpgroup 为 128 线程；寄存器重分配依角色。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/hopper/kernel-opt/hands-on/flash-attention-hopper.md，3-38 行`。

<a id="h825"></a>

### warp-specialization · nvidia/hopper/any/any

SM90 TMA producer 与 WGMMA consumer 以 mbarrier 协调，WGMMA 的一个 warpgroup 为 128 线程；寄存器重分配依角色。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/hopper/kernel-opt/hands-on/warp-specialization.md，3-22 行`。

<a id="h827"></a>

### wgmma-warpgroup-mma · nvidia/hopper/any/any

SM90 TMA producer 与 WGMMA consumer 以 mbarrier 协调，WGMMA 的一个 warpgroup 为 128 线程；寄存器重分配依角色。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/hopper/kernel-opt/hands-on/wgmma-warpgroup-mma.md，3-31 行`。

[返回布局、向量化与地址 专题](historical-techniques.md#memory) · [GPU Wiki 目录](../../README.md)
