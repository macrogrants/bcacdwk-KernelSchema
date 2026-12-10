# 枚举 scale 地址与 CuTe 切片坐标

[样例目录](../README.md) › [layout](README.md)

| 源文件或输入 | 关联条目、用途与先决条件 |
| --- | --- |
| [scale_layout.py](scale_layout.py) | E60001 · SFA/SFB 物理偏移。Python 3.9+ 标准库，SM103 例 89 的 K-major、M128/N256/K64/L1，对照 K=64 与 K=80 的填充和 batch stride。 |
| [slice_coordinates.py](slice_coordinates.py) | E70002 / E70007 · Python 3.9+ 标准库。整模、分层省略号和 setter 转发，五组被拒输入。 |
| [tmem_x8.py](tmem_x8.py) | E20014 / E60009 / E80007 · 枚举普通与 packed x8 的列、M64 的两种 lane 对齐。 |

<a id="run"></a>

## SM103 block-scaled GEMM 的 scale 偏移（E60001）

在本目录使用 Python 3.9 或更新版本运行：

```sh
python3 scale_layout.py
```

默认参数为 SM103 的 K-major 布局（`M=128`、`N=256`、`K=64`、`L=1`），scale 为 UE4M3（每个占 1 B）；A 沿 M、B 沿 N 选行，两侧每 16 个 K 元素共享一个 scale。将行号拆成 `row=128×tile+32×strip4+8×quad4+lane8`，物理元素偏移为 `512×tile+4×strip4+128×quad4+16×lane8+floor(k/16)`。

程序逐个遍历逻辑坐标：SFA 覆盖 `0–511`（512 B），SFB 覆盖 `0–1023`（1,024 B）。例如 `(0,0)` 与 `(0,15)` 均指向 `0`，`(0,16)` 指向 `1`，`(1,0)` 指向 `16`，SFB 下一组 128 行的 `(128,0)` 指向 `512`。此处逻辑 `K=64`（合法 k 为 `0–63`）；其他 K、L、major 或 atom 需另行展开。

再运行 `python3 scale_layout.py --k 80 --batches 2`：SFA 每批触及 640 个有效 scale，却需预留 1,024 B；SFB 为 1,280 个与 2,048 B。对比 `--k 128`，每批物理容量相同但有效量填满分配。脚本分别打印最大已访问偏移与完整预留容量，仅覆盖这组固定 M、N 与 VS。

[源码](scale_layout.py) · [E60001 scale 布局及模板准入](../../programming/cute-cpp/E60001-blockscaled-scale-layout.md#scale-layout)

<a id="slice"></a>

## 检查冒号、setter 和省略号

在本目录运行 `python3 slice_coordinates.py`（纯 Python 静态整数/tuple 演示，用接收器记录 setter 参数，无需 CuTe DSL、MLIR 或 GPU）。

输入 `shape=(4,5)`、`((4,5),6)` 和 `(2,3,4)`：
- 首行应为 `get None (1, 2) ((None, 1), None)`；
- 第二行显示 `(None,1,2)`、`(0,None,2)` 与原样传入的两个值；
- 随后五行 `reject` 依次对应区间、显式步长 1、同层两个省略号、显式项多于 rank、缺 shape。

[补丁适用版本和原接口的限制](../../programming/cute-dsl/E70007-jit-targets-and-ffi-inputs.md#slice-canonicalization)

<a id="tmem-x8"></a>

## 一次 TMEM x8 传输沿列前进多少？

运行 `python3 tmem_x8.py`。普通 .32x32b.x8 的四个 warp 从 0 列扫过 128 列，得到 16,384 个不同的 (row,column)。w=2、t=5、step=2、r=3 应得 (69,19)，按一字节行主序写出时为 byte 8851、sector 276。pack 的同一步与同一寄存器应得列 (38,39)，连续八步要前进 16 列才覆盖 128 列，错用步长 8 只覆盖 72 列。末行显示 M64 Layout F 在两种对齐下逻辑 m=37 所在的 TMEM lane。[纯 Python 3 坐标例](tmem_x8.py) · [PTX 的形状、pack 与对齐](../../programming/ptx/E80007-tensor-memory-allocation-and-completion.md#x8-fragment)
