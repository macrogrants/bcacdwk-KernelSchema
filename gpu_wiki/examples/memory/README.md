# 访存微测与地址枚举

[样例目录](../README.md) › [memory](README.md)

| 源文件或输入 | 关联条目、用途与先决条件 |
| --- | --- |
| [pointer_chase.cu](pointer_chase.cu) | E20002 · 4 B 索引环的依赖加载。给 entries、steps，以兼容 CUDA Toolkit 和 C++17 编译。CPU 可校验终点，计时需要 GPU。 |
| [warp_addresses.py](warp_addresses.py) | E21101 / E21103 · 每 warp 的 sector、half-line 与 shared bank。Python 3.9+ 标准库，枚举 32 个 lane 和整 CTA 的 16 B 槽。 |

<a id="run"></a>

从本目录执行以下命令。指针链使用 CUDA Toolkit、兼容的 C++17 主机编译器和标准库。地址枚举只需 Python 3.9 或更新版本。

## E20002　单线程依赖加载

输入两个正整数 `entries steps`。在主机上把 `entries` 个自然对齐的 4 B 索引连成一个随机单环，从第 0 项走 `steps` 步，预期终点为打散顺序中的第 `steps % entries` 项。分配在 GPU 上的环占 `4 × entries` B。一次加载只取一个索引。[CUDA 源码](pointer_chase.cu) · [B300 的历史指针链与计时窗口](../../microbench/nvidia/b300/memory/E20002-pointer-chase-latency-by-working-set.md)

先选本机 Toolkit 支持的设备目标。例如 A100 用 `sm_80`，H100 用 `sm_90`，B300 用 `sm_103`。没有 GPU 也可以选其中一个目标做下面的编译、CPU 自检和反汇编。

```bash
nvcc --list-gpu-code
arch=sm_80
nvcc -O3 -std=c++17 -lineinfo -arch="$arch" pointer_chase.cu -o chase
./chase --self-check 65536 262145
nvcc -O3 -std=c++17 -lineinfo -arch="$arch" --cubin pointer_chase.cu -o chase.cubin
nvdisasm chase.cubin > chase.sass
cuobjdump --dump-sass chase > chase-executable.sass
```

自检应打印 `CPU single cycle OK: entries=65536 bytes=262144 steps=262145` 及 `last`。它验证恰好在第 65,536 跳首次回到 0，并校验计步终点。同一 C++ 标准库采用固定种子 7，可在同一可执行文件上比对 CPU 和设备的 `last`。不同标准库的 `std::shuffle` 可以生成不同的排列。

用文本查看器打开 `chase.sass`，也可在可执行文件导出的 `chase-executable.sass` 对照同一内核。查两次读取 `SR_CLOCKLO` 的 64 位计时指令，第一条的结果与运行时传入的零掩码相与，用于首地址。回边内应有全局加载，目标寄存器在下一轮进入地址计算。末次加载结果用于范围判断，有效路径才执行第二次读钟并写出终点。检查的是每个编译目标生成的寄存器依赖与顺序，GPU 周期需在该设备上运行才会打印。

有可见的兼容 GPU 时，用**同一份可执行文件**运行。以下两次固定 256 KiB 工作集，额外的一跳便于发现误将整圈终点直接写成 0 的情况。

```bash
./chase 65536 262145
./chase 65536 524289
```

- **运行与退出码：** 程序把环拷上设备，单线程走完整一圈预热，再从 0 开始独立启动七次。每个窗口仅一个活跃 lane，用 `clock64()` 计当前 SM 周期，每步以 `ld.global.cg.u32` 缓存在 L2 并绕过 L1 数据缓存，前一步返回值决定下一步 4 B 槽下标。每次结果与 CPU 预期终点比对通过后，打印设备、CC、工作集字节、步数、末索引及七次总周期的最小/中位/最大。终点错误或 CUDA 失败返回 1，参数错误返回 2，无可用设备或兼容驱动返回 77。
- **周期换算与窗口口径：** `median_cycles_per_step = median_cycles / steps` 包含循环、寻址与检查开销。固定工作集、目标和缓存策略后，也可用两个总周期中位数之差除以步数差（上例为 262,144 步）并加测更多步数核斜率；七次离散明显时记齐三项统计并排查并发负载与时钟。换工作集须同时报告步数、热身与重复覆盖范围（预热不保证大环常驻 L2）。默认缓存的 8 B 指针历史测量、CUDA event 的 ns/load 与本例各有窗口。

## E21101、E21103　一个 warp 和一个 CTA 覆盖多少地址

```bash
python3 warp_addresses.py
```

脚本枚举每个活跃 lane 的字节区间。第一组每 warp 32 lanes、每 lane 16 B，分别计覆盖的 32 B sector、64 B half-line 和 128 B line。同为 512 B 请求，`K_same_half 16 8 8` 与 `K_split_half 16 16 8` 的区别只在半行分布。第二组的每对数字是 sector/line 的个数，每 CTA 128 线程共写 2048 B，依次对整个 CTA 去重、对 4 个 warp 分别去重后求和、对 16 个八线程小组分别去重后求和。`affine17 64/16 96/64 128/128` 可用来检查是否误把分组和当作 CTA 的并集。[地址和 bank 枚举源码](warp_addresses.py) · [H100 地址、sector 与 shared bank](../../microbench/nvidia/h100/E21101-warp-address-sectors-and-shared-memory-banks.md) · [H100 的整 CTA 写入对照](../../microbench/nvidia/h100/E21103-bandwidth-accounting-spills-and-host-transfer.md#block-store)

第三组为一次标量 shared **读**，32 个活跃 lane 各取 4 B，32 个 bank 各宽 4 B。三列依次是占用 bank 数、不同 word 数、单个 bank 要服务的最多不同 word 数。`broadcast 1 1 1` 可广播，`column_pitch32 1 32 32` 为同 bank 的 32 个不同 word，`column_pitch33 32 32 1` 消除这一冲突。这些数由地址算出。硬件重放次数、读写字节和时间须另采集。
