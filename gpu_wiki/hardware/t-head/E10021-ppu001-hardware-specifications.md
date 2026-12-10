# E10021 PPU001 的 shared bank 与软件调度预设

本页覆盖三类独立口径，查阅时区分型号与来源：
- **PPU001（tc01 旧例）：** shared 按 32 个 bank、每 bank 4 B 映射同一 warp 的地址，对齐地址的 bank 为 `(字节地址 ÷ 4) mod 32`；原配置仅给搬运与冲突测试条件，实际 GB/s 随实测读取。
- **[PPU0015 / M890](#ppu0015-aiu)：** 采用 `tc02`，另列 AIU 2D tile / 5D im2col 与四组 shared 地址映射。
- **[FlashMLA 软件预设](#software-target-presets-sm-count-20)：** `sm_count=20` 仅为该实现的编译调度假设。

**怎样由字节地址确定 shared bank，软件预设能说明什么？**

<a id="specifications"></a>

## 规格与适用边界

确定是否发生共享内存 bank conflict 时，按 PPU001 的 32 个 bank 与每 bank 4 B 映射地址。 PPU0015 的项目路径限制单独标注。

<a id="shared-memory"></a>

## shared 容量、档位与限制

HGGC 跨距示例在 PPU001、PPU0015 上用 32 bank、4 B/字解释访问。固定步长同 bank 时还需区分同一字的广播与不同字的冲突；实际带宽依赖地址、工作集和计时。[FP32 六档 stride、有效字节与 elapsed 时间](../../microbench/t-head/ppu001/E21601-shared-bank-and-aiu-transfer-patterns.md#access-patterns)

<a id="ppu0015-aiu"></a>

## PPU0015（M890）的 AIU 与 shared 地址粒度

PPU0015 使用 tc02。其架构资料列出从 global 到 shared 的异步 2D tile 与 5D im2col。ACTLIZE 的 PPU0015 实现给 8/16/32-bit 元素各定义 2D tile load，设备分支要求 `__HGGC_ARCH__ >= 150`。这是实现与架构能力，未给绝对 GB/s。HGGC 旧示例的 tc01 限制只适用于那套组合。

PPU0015 的 32 个 shared bank 分四组，每组连续映射 1024 B 地址；该跨度描述地址排列。global 访存按触及的 64 B 块数分析，128/256 B 为可被硬件忽略的 prefetch hint。三种字节数分别用于地址分组、请求覆盖与预取，均需另有时间窗才能求 GB/s。

[PPU001 的 3D AIU 与 cp.async 整核测法](../../microbench/t-head/ppu001/E21601-shared-bank-and-aiu-transfer-patterns.md#aiu-transfer) · [两代可用的 shared bank 跨距实验](../../microbench/t-head/ppu001/E21601-shared-bank-and-aiu-transfer-patterns.md#access-patterns)

<a id="software-target-presets-sm-count-20"></a>

## 软件目标预设的 sm_count_20

FlashMLA 的 PPU 解码、稀疏解码和预填实现将软件调度使用的 SM 数设为 20。该常量只说明这些内核的编译假设。

适用范围：FlashMLA 的 PPU 稠密解码、稀疏解码及稀疏预填实现

**软件实现或预算条件**

| 属性或实验项 | 值与单位 |
| --- | --- |
| sm_count = 20 | sm_count=20 |

## 相关实验与规格

[PPU001 的 shared bank 与 AIU 搬运](../../microbench/t-head/ppu001/E21601-shared-bank-and-aiu-transfer-patterns.md)
