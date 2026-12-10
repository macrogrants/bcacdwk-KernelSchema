# payload 与事务字节

比较逻辑输入、实际事务字节和指令操作数宽度，打包元素与 block scale 分开计算。 [返回主题](memory.md#format) · [Wiki 入口](../../../README.md)

ATH 选取的读数与工程判断面向原授权读者。通过固定版本 `4b36474c` 的 `bash b300kb/tools/query.sh get <原键>` 回查各条。

## 测量工况

本表各工况的共同条件：grid=1184；block=512；elements=1073741824；访问模式=contiguous；对齐=16B；执行单元=LSU；稀疏性=dense；探针=format_xbytes.cu。

| 原操作、窗口与状态 | 操作数、并发及工作集 | 所测量与读数 | 授权查询 |
| --- | --- | --- | --- |
| <a id="v-2c63615e0e01"></a>ld.global.v4(128-bit LDG, uint4) · ["LDG.E.128.CONSTANT","LDG.E.64.CONSTANT"]<br>DRAM-&gt;reg &#124; cold-DRAM &#124; load &#124; default；原格未给具体计时边界；measured | occ_pct=96.3；data_bytes=2147483648；scale_bytes=0；格式=fp16(2B) | txn_bytes/bytes_per_elem=2.0 B/elem；txn_bytes/elem_per_txn128=8.0 elem/128-bit txn；txn_bytes/elem_per_32B_sector=16.0 elem/32 B sector；bw_gbps=6670.2 GB/s；elem_throughput_Gelem_s=3335.1 Gelem/s；scale_overhead_pct=0.0 %；sector_util_pct=100.0 %；conflict/sectors_per_req=16.0 sector/request | `get c:format_xbytes/43b64317` · [未报告字段](#missing-b0c5870c9345) |
| <a id="v-8bbe1c3b9ba5"></a>ld.global.v4(128-bit LDG, uint4) · ["LDG.E.128.CONSTANT","LDG.E.64.CONSTANT"]<br>DRAM-&gt;reg &#124; cold-DRAM &#124; load &#124; default；原格未给具体计时边界；measured | occ_pct=94.11；data_bytes=536870912；scale_bytes=67108864；格式=nvfp4(0.5B+fp8 scale/16) | txn_bytes/bytes_per_elem=0.5 B/elem；txn_bytes/elem_per_txn128=32.0 elem/128-bit txn；txn_bytes/elem_per_32B_sector=64.0 elem/32 B sector；bw_gbps=6323.07 GB/s；elem_throughput_Gelem_s=11241.02 Gelem/s；scale_overhead_pct=12.5 %；sector_util_pct=94.44 %；conflict/sectors_per_req=16.0 sector/request | `get c:format_xbytes/51d3d8f6` · [未报告字段](#missing-b0c5870c9345) |
| <a id="v-730e848d673f"></a>ld.global.v4(128-bit LDG, uint4) · ["LDG.E.128.CONSTANT","LDG.E.64.CONSTANT"]<br>DRAM-&gt;reg &#124; cold-DRAM &#124; load &#124; default；原格未给具体计时边界；measured | occ_pct=93.89；data_bytes=536870912；scale_bytes=33554432；格式=mxfp4(0.5B+e8m0/32) | txn_bytes/bytes_per_elem=0.5 B/elem；txn_bytes/elem_per_txn128=32.0 elem/128-bit txn；txn_bytes/elem_per_32B_sector=64.0 elem/32 B sector；bw_gbps=6232.79 GB/s；elem_throughput_Gelem_s=11732.32 Gelem/s；scale_overhead_pct=6.25 %；sector_util_pct=97.06 %；conflict/sectors_per_req=16.0 sector/request | `get c:format_xbytes/6e1dc864` · [未报告字段](#missing-b0c5870c9345) |
| <a id="v-8008aebc4b28"></a>ld.global.v4(128-bit LDG, uint4) · ["LDG.E.128.CONSTANT","LDG.E.64.CONSTANT"]<br>DRAM-&gt;reg &#124; cold-DRAM &#124; load &#124; default；原格未给具体计时边界；measured | occ_pct=96.36；data_bytes=2147483648；scale_bytes=0；格式=bf16(2B) | txn_bytes/bytes_per_elem=2.0 B/elem；txn_bytes/elem_per_txn128=8.0 elem/128-bit txn；txn_bytes/elem_per_32B_sector=16.0 elem/32 B sector；bw_gbps=6704.85 GB/s；elem_throughput_Gelem_s=3352.43 Gelem/s；scale_overhead_pct=0.0 %；sector_util_pct=100.0 %；conflict/sectors_per_req=16.0 sector/request | `get c:format_xbytes/ad7c418e` · [未报告字段](#missing-b0c5870c9345) |
| <a id="v-d564d8af1bba"></a>ld.global.v4(128-bit LDG, uint4) · ["LDG.E.128.CONSTANT","LDG.E.64.CONSTANT"]<br>DRAM-&gt;reg &#124; cold-DRAM &#124; load &#124; default；原格未给具体计时边界；measured | occ_pct=94.71；data_bytes=805306368；scale_bytes=0；格式=fp6(0.75B) | txn_bytes/bytes_per_elem=0.75 B/elem；txn_bytes/elem_per_txn128=21.3 elem/128-bit txn；txn_bytes/elem_per_32B_sector=42.7 elem/32 B sector；bw_gbps=6388.89 GB/s；elem_throughput_Gelem_s=8518.52 Gelem/s；scale_overhead_pct=0.0 %；sector_util_pct=100.0 %；conflict/sectors_per_req=16.0 sector/request | `get c:format_xbytes/c89aeb72` · [未报告字段](#missing-b0c5870c9345) |
| <a id="v-822bbe89d962"></a>ld.global.v4(128-bit LDG, uint4) · ["LDG.E.128.CONSTANT","LDG.E.64.CONSTANT"]<br>DRAM-&gt;reg &#124; cold-DRAM &#124; load &#124; default；原格未给具体计时边界；measured | occ_pct=95.18；data_bytes=1073741824；scale_bytes=0；格式=fp8_e4m3(1B) | txn_bytes/bytes_per_elem=1.0 B/elem；txn_bytes/elem_per_txn128=16.0 elem/128-bit txn；txn_bytes/elem_per_32B_sector=32.0 elem/32 B sector；bw_gbps=6525.56 GB/s；elem_throughput_Gelem_s=6525.56 Gelem/s；scale_overhead_pct=0.0 %；sector_util_pct=100.0 %；conflict/sectors_per_req=16.0 sector/request | `get c:format_xbytes/f6f084c0` · [未报告字段](#missing-b0c5870c9345) |

## 执行旁证与缺项

| 对应工况 | 状态 | 执行条件或原格未给的量 |
| --- | --- | --- |
| <a id="v-af11c6756410"></a>`get c:format_xbytes/43b64317` · [未报告字段](#missing-b0c5870c9345) | 核验 | occupancy_pct=96.3 %；sass/measured_inst=4194304.0 counter native count |
| <a id="v-62e2e2e2c93c"></a>`get c:format_xbytes/51d3d8f6` · [未报告字段](#missing-b0c5870c9345) | 核验 | occupancy_pct=94.11 %；sass/measured_inst=1179648.0 counter native count |
| <a id="v-7bbf8c9f856a"></a>`get c:format_xbytes/6e1dc864` · [未报告字段](#missing-b0c5870c9345) | 核验 | occupancy_pct=93.89 %；sass/measured_inst=1114112.0 counter native count |
| <a id="v-8b97d6fd150f"></a>`get c:format_xbytes/ad7c418e` · [未报告字段](#missing-b0c5870c9345) | 核验 | occupancy_pct=96.36 %；sass/measured_inst=4194304.0 counter native count |
| <a id="v-ccfb030d48f3"></a>`get c:format_xbytes/c89aeb72` · [未报告字段](#missing-b0c5870c9345) | 核验 | occupancy_pct=94.71 %；sass/measured_inst=1572864.0 counter native count |
| <a id="v-dab3e8cb3a4f"></a>`get c:format_xbytes/f6f084c0` · [未报告字段](#missing-b0c5870c9345) | 核验 | occupancy_pct=95.18 %；sass/measured_inst=2097152.0 counter native count |

## 哪些字段在所选工况缺测

| 受影响的操作 | 原格显式为空的字段 | 读法 |
| --- | --- | --- |
| <a id="missing-b0c5870c9345"></a>ld.global.v4(128-bit LDG, uint4) | latency_cyc 均为 null | 适用于在本页回引此行的 6 个具体工况；其余测量按各工况的原键和计时窗读取。 |
