# GPU 微基准与算子测量

[GPU Wiki](../README.md) › microbench

按厂商和具体设备/板型查指令延迟、吞吐、工作集与计时窗口；只比对同设备、同板型且计量口径一致的结果。

| 入口 | 收录编号 | 读者问题 | 关键词或条件 |
| --- | --- | --- | --- |
| [NVIDIA](nvidia/README.md) | E20001–20055、E20101–20111、E21001–21404、E21701–21703 | 如何查 B300 的有效 lane 率与 SMEM/TMEM 窗口，或同形状 H200 的前向、反向时间？ | B300、B200、Hopper、L20、GeForce RTX、跨卡比较 |
| [AMD Instinct](amd/README.md) | E21501–21504 | 如何从 dispatch、ATT、LDS 访问或 MFMA tile 找到瓶颈？ | MI300X、MI308X、MI355X |
| [平头哥 PPU](t-head/README.md) | E21601 | 哪种访存访问同一 bank，AIU 请求从哪里搬到哪里？ | PPU001 的 AIU、PPU001 / PPU0015 的 shared 跨距 |

- **仅有实验图例或跨卡记录的 NVIDIA 型号：** 进[NVIDIA 跨卡比较](nvidia/cross-card/README.md)查 A2、A40、L40、Titan V 的历史 GEMM 布局，H800 PCIe、H20Z、T4 的 attention，以及 A100/H100 指定板型的 W4A16 分 K。
- **单口径计时与单位复算直达：** [B300 dense INT8 warp MMA（整卡 event 与逐 SM 两种计时，附 2×MAC 换算）](nvidia/b300/tensor/E20031-warp-matrix-instructions-and-fragment-loads.md#dense-s8-warp) · [B200 4096³ FP16 整核计时（保留原始毫秒）](nvidia/b200/E21008-fp16-gemm-tile-and-consumer-timings.md#full-problem) · [H800 SXM 两组 FP16/FP8 GEMM（保留原时间单位与复算）](nvidia/cross-card/E21701-cutlass-release-gemm-and-convolution-comparisons.md#h800-sxm-gemm)。
