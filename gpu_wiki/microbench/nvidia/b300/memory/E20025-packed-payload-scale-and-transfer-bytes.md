# E20025 打包载荷、scale 与有效字节

1,073,741,824 元素的 MXFP4 连续读需要 536,870,912 B 数据与 33,554,432 B scale，scale 是 payload 的 6.25%，实测 11,732.32 Gelem/s 和 6,232.79 GB/s。相同元素数的 BF16 无 scale，为 6,704.85 GB/s。

**FP4/FP6、BF16 等格式怎样分别计算 payload、scale 和事务流量？**

<a id="format-xbytes-conditions"></a>

## format xbytes · 测量与输入条件

比较逻辑输入、实际事务字节和指令操作数宽度，打包元素与 block scale 分开计算。

共同输入：grid=1184，block=512，elements=1073741824，访问模式=contiguous，对齐=16B，执行单元=LSU，稀疏性=dense。

固定条件：DRAM→reg / cold-DRAM / load / default，工况未给具体计时边界，实测，ld.global.v4(128-bit LDG, uint4) · ["LDG.E.128.CONSTANT","LDG.E.64.CONSTANT"]。

共同值：conflict/sectors_per_req = 16.0 sector/request。

**历史微测，执行状态、拟合量与计数随各工况列示**

| 操作、路径与输入条件 | 实测、拟合或缺项（随量标单位） | 执行资源、计数及静态 SASS |
| --- | --- | --- |
| occ_pct=96.3，data_bytes=2147483648，scale_bytes=0，格式=fp16(2B) | 事务大小/bytes_per_elem (B/elem) = 2.0；事务大小/elem_per_txn128 (elem/128-bit txn) = 8.0；事务大小/elem_per_32B_sector (elem/32 B sector) = 16.0；带宽 (GB/s) = 6670.2；elem_throughput_Gelem_s (Gelem/s) = 3335.1；scale/payload (%) = 0.0；sector 利用率 (%) = 100.0 | 占用率 (%) = 96.3；动态指令计数 (count) = 4194304.0 |
| occ_pct=94.11，data_bytes=536870912，scale_bytes=67108864，格式=nvfp4(0.5B+fp8 scale/16) | 事务大小/bytes_per_elem (B/elem) = 0.5；事务大小/elem_per_txn128 (elem/128-bit txn) = 32.0；事务大小/elem_per_32B_sector (elem/32 B sector) = 64.0；带宽 (GB/s) = 6323.07；elem_throughput_Gelem_s (Gelem/s) = 11241.02；scale/payload (%) = 12.5；sector 利用率 (%) = 94.44 | 占用率 (%) = 94.11；动态指令计数 (count) = 1179648.0 |
| occ_pct=93.89，data_bytes=536870912，scale_bytes=33554432，格式=mxfp4(0.5B+e8m0/32) | 事务大小/bytes_per_elem (B/elem) = 0.5；事务大小/elem_per_txn128 (elem/128-bit txn) = 32.0；事务大小/elem_per_32B_sector (elem/32 B sector) = 64.0；带宽 (GB/s) = 6232.79；elem_throughput_Gelem_s (Gelem/s) = 11732.32；scale/payload (%) = 6.25；sector 利用率 (%) = 97.06 | 占用率 (%) = 93.89；动态指令计数 (count) = 1114112.0 |
| occ_pct=96.36，data_bytes=2147483648，scale_bytes=0，格式=bf16(2B) | 事务大小/bytes_per_elem (B/elem) = 2.0；事务大小/elem_per_txn128 (elem/128-bit txn) = 8.0；事务大小/elem_per_32B_sector (elem/32 B sector) = 16.0；带宽 (GB/s) = 6704.85；elem_throughput_Gelem_s (Gelem/s) = 3352.43；scale/payload (%) = 0.0；sector 利用率 (%) = 100.0 | 占用率 (%) = 96.36；动态指令计数 (count) = 4194304.0 |
| occ_pct=94.71，data_bytes=805306368，scale_bytes=0，格式=fp6(0.75B) | 事务大小/bytes_per_elem (B/elem) = 0.75；事务大小/elem_per_txn128 (elem/128-bit txn) = 21.3；事务大小/elem_per_32B_sector (elem/32 B sector) = 42.7；带宽 (GB/s) = 6388.89；elem_throughput_Gelem_s (Gelem/s) = 8518.52；scale/payload (%) = 0.0；sector 利用率 (%) = 100.0 | 占用率 (%) = 94.71；动态指令计数 (count) = 1572864.0 |
| occ_pct=95.18，data_bytes=1073741824，scale_bytes=0，格式=fp8_e4m3(1B) | 事务大小/bytes_per_elem (B/elem) = 1.0；事务大小/elem_per_txn128 (elem/128-bit txn) = 16.0；事务大小/elem_per_32B_sector (elem/32 B sector) = 32.0；带宽 (GB/s) = 6525.56；elem_throughput_Gelem_s (Gelem/s) = 6525.56；scale/payload (%) = 0.0；sector 利用率 (%) = 100.0 | 占用率 (%) = 95.18；动态指令计数 (count) = 2097152.0 |

<a id="format-xbytes-missing-fields"></a>

## format xbytes · 缺测字段及工况数

| 操作 | 未单列的物理量 | 对应工况数 |
| --- | --- | --- |
| ld.global.v4(128-bit LDG, uint4) | latency_cyc 为 null | 6 |

## 相关实验与规格

[位操作、解量化与重排](../arithmetic/E20011-bitwise-dequantization-and-permutation.md) · [转换、打包、舍入与控制链](../arithmetic/E20014-packed-conversion-rounding-and-control.md) · [B300 的硬件规格与适用条件](../../../../hardware/nvidia/E10001-b300-hardware-specifications.md)
