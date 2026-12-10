# NVIDIA 微基准与算子测量

[GPU Wiki](../../README.md) › [microbench](../README.md) › nvidia

先按具体型号和板型进单卡目录（如 `H100（板型未注明）` 与 `H100 PCIe` 分列）；仅有实验图例或跨卡对照的型号进[跨卡比较](cross-card/README.md)。

| 入口 | 收录编号 | 读者问题 | 关键词或条件 |
| --- | --- | --- | --- |
| [B300](b300/README.md) | E20001–20055、E20101–20111 | 如何配对依赖和发射、TMEM 在途数和共跑、组宽和屏障深度？ | SM103、同一计时窗口 · [S8 warp MMA 的每周期与整卡 TOPS](b300/tensor/E20031-warp-matrix-instructions-and-fragment-loads.md#dense-s8-warp) |
| [B200](b200/README.md) | E21001–21008 | 怎样比对 FlashInfer 后端、时钟校正 MFU 或双 CTA 驻留？ | SM100、0.6.2、TMEM · [SpMV 的软件压缩基线与 DE 流水](b200/E21002-decompression-chunks-and-memory-working-sets.md#compressed-spmv) |
| [H100（板型未注明）](h100/README.md) | E21101–21103 | 怎样从 warp 地址算 sector，从混合归约估 shared 与 SHFL 的开销？ | half-line、bank、spill |
| [H100 PCIe](h100-pcie/README.md) | E21104 | 怎样配对精度功耗、ALU 混发和缓存工作集的周期？ | GH100 PCIe、80 GB HBM2e · [H100 PCIe / RTX 5080 成对整核时窗](rtx-5080/E21403-alu-tensor-power-and-cache-working-sets.md#dense-fp8-gemm) |
| [H200](h200/README.md) | E21201–21202 | 哪些张量精度可用，8K/16K 的 40 个 FFPA 工况如何按方向查找？ | Hopper、D=512、SDPA |
| [L20](l20/README.md) | E21301–21302 | 如何配对 attention 的分块或逐形状 GEMM 的精度与 swizzle？ | Ada L20、split-Q、SGEMM 的 378 格 |
| [RTX 3080 Laptop](rtx-3080-laptop/README.md) | E21401 | 同一移动卡上加深 attention 流水何时受益？ | H=8/48，GEMM 另有 cuBLAS 对照 |
| [RTX 4090](rtx-4090/README.md) | E21402 | 哪些 attention 或 HGEMM 结果给齐形状和算法分子？ | FP16、cuBLAS |
| [RTX 5080](rtx-5080/README.md) | E21403 | 怎样把低精度矩阵负载功耗和缓存延迟分开？ | GB203、NVML 与指针链 · [Dense GEMM 图注时长与表 VII 单位](rtx-5080/E21403-alu-tensor-power-and-cache-working-sets.md#dense-fp8-gemm) |
| [RTX 5090](rtx-5090/README.md) | E21404 | 改变归约宽度会增加几轮 shared 交换？ | BF16 Hadamard、8K–32K |
| [跨卡比较](cross-card/README.md) | E21701–21703 | 怎样按原图设备、板型、方向和形状比较基线？ | CUTLASS、FFPA、W4A16 · [表 7、8 的单次采样](cross-card/E21703-w4a16-split-k-and-data-parallel-gemm.md#split-factor-and-profile) |

**跨卡与无独立目录型号直达：**

- **GEMM 图例与软件组合：** [A2](cross-card/E21701-cutlass-release-gemm-and-convolution-comparisons.md#a2) · [A40](cross-card/E21701-cutlass-release-gemm-and-convolution-comparisons.md#a40) · [L40](cross-card/E21701-cutlass-release-gemm-and-convolution-comparisons.md#l40) · [Titan V（TitanV）](cross-card/E21701-cutlass-release-gemm-and-convolution-comparisons.md#titan-v) · [RTX 2080 Ti](cross-card/E21701-cutlass-release-gemm-and-convolution-comparisons.md#rtx-2080-ti) · [A100（图例）](cross-card/E21701-cutlass-release-gemm-and-convolution-comparisons.md#a100-release) · [H100（图例）](cross-card/E21701-cutlass-release-gemm-and-convolution-comparisons.md#h100-release) · [H100 SXM5 700 W](cross-card/E21701-cutlass-release-gemm-and-convolution-comparisons.md#h100-sxm5-700w) · [Blackwell SM100（SKU 未给）](cross-card/E21701-cutlass-release-gemm-and-convolution-comparisons.md#sm100-at-power) · [H800 SXM（两组 8192×8192 GEMM，可由原时间数字与 2MNK 复算 TFLOP/s）](cross-card/E21701-cutlass-release-gemm-and-convolution-comparisons.md#h800-sxm-gemm)。
- **Attention：** [H800 PCIe](cross-card/E21702-attention-directions-and-precision-by-device.md#h800-pcie) · [H20Z（8K 图题）](cross-card/E21702-attention-directions-and-precision-by-device.md#h20z) · [Tesla T4](cross-card/E21702-attention-directions-and-precision-by-device.md#t4) · [H20](cross-card/E21702-attention-directions-and-precision-by-device.md#h20) · [H200 SXM](cross-card/E21702-attention-directions-and-precision-by-device.md#h200) · [L20](cross-card/E21702-attention-directions-and-precision-by-device.md#l20) · [RTX 5090](cross-card/E21702-attention-directions-and-precision-by-device.md#rtx-5090)。
- **W4A16 分 K：** [A100 PCIe 40 GB](cross-card/E21703-w4a16-split-k-and-data-parallel-gemm.md#a100-pcie-40gb) · [A100 SXM 80 GB](cross-card/E21703-w4a16-split-k-and-data-parallel-gemm.md#a100-sxm-80gb) · [H100 PCIe](cross-card/E21703-w4a16-split-k-and-data-parallel-gemm.md#h100-pcie)。
