# E21601 PPU001 的 shared bank 与 AIU 搬运

PPU001 的 HGGC 示例按 32 个 4 B bank 解释 shared 访问。固定 warp 与字节宽度、改变跨距时，应分开同址与同 bank 不同字。AIU 测例在 PPU001 对 2–32 KiB 的 GMEM→SMEM→GMEM 搬运，将 warp 级 bulk 与逐线程 4 B cp.async 比较。实验未提供可把 LBM 单列为计时端点的定义或读数。

**何种访存模式暴露 bank 冲突，AIU 搬运的端点在哪里？**

<a id="measurement-conditions"></a>

## 设备、计时与输入

本页记录的均为 HGGC 示例的测试配置与带宽分子口径（含 shared 跨距与 GMEM→SMEM→GMEM 往返），原例未附实机运行时间或实测速度表；比较带宽时须对齐逻辑载荷口径与计时窗口。

<a id="access-patterns"></a>

## FP32 跨距扫描：每次 launch 计多少 shared 读？

HGGC 示例支持 PPU001/PPU0015。每 CTA 有 256 线程、32 KiB shared，每线程读 256 个 FP32，遍历 `stride=1、2、4、8、16、32`（单位为元素）。每次 launch 的分子为 `256 × 256 × 4 = 262144 B`。每个 stride 单独热身一次，用两枚 HGGC event 包住 1000 次完整 kernel 求平均时长并算有效 GB/s（窗口包含初始化、同步及写回），efficiency 定义为该档 GB/s 除以 `stride=1` 的 GB/s。材料只给测法，未附板卡实测速度表。

每次读的字下标为 `(线程号 × stride + i) mod 8192`。固定 `i` 时，一个 warp 取 `stride=8`，在示例的 32 个 4 B bank 映射下会命中 4 个 bank，每个 bank 对应 8 个不同字。广播要求多个 lane 访问同一个字；原扫描未包含 `stride=0` 的广播测格。

**实验配置范围（均无已发布实测数表）**

| 对象或问题 | 配置参数 | 设备与说明 |
| --- | --- | --- |
| stride sweep | 1、2、4、8、16、32 FP32 elements | ppu001, ppu0015 · 同 warp 不同地址命中同 bank 的 stride 实验，计有效 GB/s 与相对效率 |
| allocation/copy strategies | 256KB–4MB working set | ppu001, ppu0015 · managed、zero-copy、pinned async、pageable sync 的测例目的与范围 |
| coalesced/strided device clocks | cycle counter cycles | ppu001, ppu0015 · 两种编译路径共享访问模式，不据此推算具体延迟 |

<a id="aiu-transfer"></a>

## PPU001 的 AIU 与 cp.async：往返路径共用一个逻辑载荷

HGGC 示例以 BF16 张量 rows×1×64 比较两条完整拷贝路径，rows 取 16/32/64/128/256，一个 CTA 中每 16 行分配一个 warp。每路均先热身一次，再由一对 HGGC event 计 1000 次完整 kernel 的平均时长。

| 路径 | 计时段中的操作 | GB/s 的分子 |
| --- | --- | --- |
| cp.async | 每线程 4 B 从 GMEM 搬到 SMEM，等待、同步后写回 GMEM | rows × 64 × 2 B |
| AIU | 每 warp 由 lane 0 发 3D bulk，等待、同步，经 tc01 的 ldmatrix 解 swizzle 后写回 GMEM | 同一份 rows × 64 × 2 B |

如 64×1×64 是 4 warp、128 线程，分子为 **8192 B**，往返的读和写只计一份有效载荷。speedup 为相同形状 AIU GB/s 除以 cp.async GB/s。只凭这些字节和试验源码还缺运行时间，无法求实得速率。

该旧示例限定 PPU001，依赖 tc01 的具体指令组合。PPU0015（如 M890）有自己的 tc02 与 AIU 搬运路径。[PPU0015 的 2D tile、5D im2col 与地址粒度](../../../hardware/t-head/E10021-ppu001-hardware-specifications.md#ppu0015-aiu)

## 相关实验与规格

[PPU001 的 shared bank 与软件调度预设](../../../hardware/t-head/E10021-ppu001-hardware-specifications.md)
