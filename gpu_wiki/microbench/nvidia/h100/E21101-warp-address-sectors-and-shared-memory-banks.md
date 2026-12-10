# E21101 H100 的地址、sector 与 shared bank

H100 上两组全 warp 的 16 B/lane 读取都覆盖 16 个 32 B sector、8 条 128 B line。把每条 line 的两个 sector 从同一半拆到两半后，覆盖的 64 B half-line 从 8 个变成 16 个。QuACK 的 streaming load 用时从 **6.447 ms 增至 11.151 ms**。下表将 CPU 可算的地址几何和 H100 实测的请求带宽分列。[Python 地址枚举与 CTA 置换](../../../examples/memory/warp_addresses.py) · [运行方法与可核对的输出](../../../examples/memory/README.md)

<a id="address-sectors"></a>

## 从每个 lane 的地址重建访问范围

设 base 按 128 B 对齐，32 个 lane 全活跃。每个 lane 访问从其首址起的连续 16 B。分别以 32、64、128 B 为组距，对全部字节取组号再去重，即得 sector/half-line/line 三列。以四个 lane 为一组，每组独占一条 128 B line。令 `j = lane % 4`，K_same_half 的行内首址为 `16*j`，依次是 0、16、32、48 B；K_split_half 的四个首址为 0、16、64、80 B。每行两种图形都用掉 2 sectors，每行分别覆盖 1 或 2 个 half-line。

QuACK 使用 NVIDIA H100 80GB HBM3，streaming，缓冲区参数 `1G`，不做显式初始化。每组 3 次热身、5 次计时取中位。warp 实验发 528 blocks（132 SM × 4）、每 block 8 warps、8192 次迭代。每行分子为 528 × 8 × 8192 × 32 × 16 = **17,716,740,096 请求字节**。例如 K_split_half 的 17.716740096 GB ÷ 0.011151 s ≈ 1,589 GB/s。以下所有 GB/s 均取十进制。NCU 计数器返回 `ERR_NVGPUCTRPERM`，无法由这些行确定实际 DRAM 事务数。

| 读访问法 | sector/half-line/line（每 warp） | 中位 ms | 有效 GB/s |
| --- | --- | ---: | ---: |
| A，连续 512 B | 16/8/4 | 6.141 | 2885 |
| K_same_half，每行两 sector 同半 | 16/8/8 | 6.447 | 2748 |
| K_split_half，每行两 sector 分半 | 16/16/8 | 11.151 | 1589 |
| J_16lines，16 个 sector 各在一行 | 16/16/16 | 11.369 | 1558 |

<a id="half-line-regions"></a>

## 改变远端区域数，以及把读改成写

设备仍为 H100 80 GB HBM3。下表沿用 528 blocks、每个 8 warps、8192 轮、3 次预热、5 次取中位的请求字节口径。

下面的 load 用另一组 streaming 测时研究分流，A 也有独立读数。store 使用 `st.global.v4.u32`，其几何只比较 sector 与 line。B 与 C 改变 lane 分组而保留两段连续 256 B。D 的 16/8/4 与 A/B/C 相同，但拆成四条独立的 128 B 流。该机 D 读约比 A 慢 8%，证明仅用三个覆盖计数仍不足以解释所有时长。

| 图形与每 warp 的有效数据 | 读 sector/half-line/line | 读 ms | 读 GB/s | 写 sector/line | 写 ms | 写 GB/s |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| A，1×512 B 连续 | 16/8/4 | 6.122 | 2894 | 16/4 | 5.581 | 3175 |
| B，奇偶 lane 分入两段 256 B | 16/8/4 | 6.211 | 2853 | 16/4 | 5.637 | 3143 |
| C，前后 16 lanes 各一段 256 B | 16/8/4 | 6.200 | 2857 | 16/4 | 5.624 | 3150 |
| D，每 8 lanes 一段，共 4×128 B | 16/8/4 | 6.614 | 2679 | 16/4 | 5.959 | 2973 |
| E，每相邻两 lane 一段，共 16×32 B | 16/16/16 | 12.084 | 1466 | 16/16 | 17.595 | 1007 |
| F，每 lane 一段，共 32×16 B | 32/32/32 | 32.184 | 550 | 32/32 | 71.066 | 249 |
| J_16lines，每对 lane 写一条独立 line 的一个 sector | 见上表 | — | — | 16/16 | 14.243 | 1244 |

在真机重建 streaming 实验时，每个 warp 的槽要覆盖整条访问，远流应落在互不重叠的区域。若邻 warp 的 base 只差 128 B，而 A 读 512 B，就会相互复用。原实验为每条流按迭代和 warp 编号分配槽，至少保留两轮完整 grid 的槽，E/F 的槽距取 128 B。另一种 J_16pages 会跨迭代轮换 4 KiB 页内的 sector 偏移。Python 只枚举一次访问，用对齐的 4096 B 区隔代表远流。若目的是让 128 线程写同一 2048 B tile，则每 CTA 都覆盖 64 sectors，各 lane 的分配仍会改变写入速度。[10 种 CTA 置换和三种计数分组](E21103-bandwidth-accounting-spills-and-host-transfer.md#block-store)

<a id="sector-geometry"></a>

## 4 B 标量的对齐、跨距与 sector 利用率

全 warp 连续取 32 个 float，共 128 B。32 B 对齐时覆盖 4 sectors，起点错开一个 float 时覆盖 5 个，利用率为 128/(5×32)=80%。从对齐地址起每隔 2 个 float 取一个，覆盖 8 个，利用率 50%。若相邻活跃地址至少相距 32 B，则覆盖 32 个，利用率 12.5%。分母是此次 warp 请求覆盖的 sector 字节。二维布局可让相邻 lane 沿连续维取数，也可分列存字段或合并读后在 shared 转置。对子视图的 8 B 或 16 B 向量访问还要检查实际首址对齐。

<a id="shared-bank-padding"></a>

## Shared 标量读的广播、冲突和 padding

假定 32 个 bank，每 bank 宽 4 B。一个标量 word 的 bank 号为 `word % 32`。对同一条 warp 读指令，先在每个 bank 内按 word 去重。全部 32 lane 读 `tile[0][0]` 只需 bank 0 的一个 word，可广播。若 `float tile[32][32]` 按行存，每 lane 读 `tile[lane][0]`，word 号为 `32*lane`，同为 bank 0，却有 32 个不同 word 需要服务。把行距加到 33 后 bank 号等于 lane，每 bank 只服务一个 word，每 CTA 的 tile 多占 32×4=128 B。向量指令还需按实际服务请求拆分讨论。[B300 的标量、向量与 ldmatrix 实测](../b300/memory/E20019-shared-memory-bank-service-and-vector-access.md)

<a id="shared-vector"></a>

## H100 每 SM 的向量 shared 读写速率

QuACK 在 H100/SM90 的 conflict-free shared 读和写两个单测各得 **128 B/clk/SM**。每个活跃 lane 使用 `uint4`（16 B），grid.x=设备报告的 SM 数、每 CTA 256 线程，热循环 50,000 轮，每轮交错 16 步，以最慢 CTA 的 `clock64` 周期为分母。独立 shared 的字节来自实际读或写指令。另有与每步 4 条归约的 r4 配对实验，SHFL 按 4 B/lane 的有用数据计，REDUX 按寄存器输入量计。[H100 的混跑与独立对照](E21102-shuffle-shared-memory-and-mixed-reduction.md#warp-mix)

H100 的 HBM3 单向额定带宽为 3.35 TB/s。原 softmax 的 NCU 报告另有 3.01 TB/s，库对照出现约 2.0 和 3.0 TB/s，分子取决于实际 DRAM 流量或算法逻辑读写量。[softmax 的计数和模型分母](E21103-bandwidth-accounting-spills-and-host-transfer.md#logical-and-dram-bytes)

<a id="bank-geometry"></a>

## 跨架构使用 bank 公式

CDNA4 的 MI355X 资料列 64 个 LDS banks。移植时应重新选用该卡的 bank 数、bank 宽、wave 参与方式和指令服务分组，再以该设备的计数或计时检验延迟。[MI355X 的片上存储](../../../hardware/amd/E10020-mi355x-hardware-specifications.md#on-chip-memory)

## 相关实验与规格

[H100 shared 与 SHFL 混合归约](E21102-shuffle-shared-memory-and-mixed-reduction.md) · [H100 带宽口径、spill 与主机拷贝](E21103-bandwidth-accounting-spills-and-host-transfer.md) · [QuACK 的 grid、共享申请和最慢 CTA 计量](../b300/arithmetic/E20001-warp-reduction-latency-and-throughput.md#conditions) · [H100 未注明板型时的 shared 容量与在途预算](../../../hardware/nvidia/E10004-h100-hardware-specifications.md) · [MI355X 的硬件规格与适用条件](../../../hardware/amd/E10020-mi355x-hardware-specifications.md#on-chip-memory)
