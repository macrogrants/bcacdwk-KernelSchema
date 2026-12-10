# 工作集与指针链延迟

单线程依赖链的下一地址要等前一条 load 完成。工作集大小和步数决定缓存层；事务宽度不表示一次访问的时长。 [返回主题](memory.md#pointer-chase) · [Wiki 入口](../../../README.md)

ATH 选取的读数与工程判断面向原授权读者。通过固定版本 `4b36474c` 的 `bash b300kb/tools/query.sh get <原键>` 回查各条。

## 测量工况

本表各工况的共同条件：线程=1；访问模式=random-pointer-chase(single full cycle)；对齐=natural；执行单元=LSU；稀疏性=dense；探针=latency.cu；method=void** pointer-chase, SM-clock clock64, min-of-reps。

| 原操作、窗口与状态 | 操作数、并发及工作集 | 所测量与读数 | 授权查询 |
| --- | --- | --- | --- |
| <a id="v-af152449a19f"></a>ld.global(LDG, void** chase)<br>DRAM/L2/L1-&gt;reg &#124; L1 &#124; load &#124; default；void** pointer-chase, SM-clock clock64, min-of-reps；measured | 工作集 B=32768；依赖步数=16384；格式=ptr(8B) | txn_bytes=8 B；latency_cyc=48.3 cyc | `get c:latency/0427abf3` · [未报告字段](#missing-f4fd120b0b8a) |
| <a id="v-c84f3c1aa64d"></a>ld.global(LDG, void** chase)<br>DRAM/L2/L1-&gt;reg &#124; L2 &#124; load &#124; default；void** pointer-chase, SM-clock clock64, min-of-reps；measured | 工作集 B=67108864；依赖步数=16384；格式=ptr(8B) | txn_bytes=8 B；latency_cyc=293.3 cyc | `get c:latency/0e365d67` · [未报告字段](#missing-f4fd120b0b8a) |
| <a id="v-a2b42a7d4a98"></a>ld.global(LDG, void** chase)<br>DRAM/L2/L1-&gt;reg &#124; DRAM &#124; load &#124; default；void** pointer-chase, SM-clock clock64, min-of-reps；measured | 工作集 B=268435456；依赖步数=33554432；格式=ptr(8B) | txn_bytes=8 B；latency_cyc=664.89 cyc | `get c:latency/0ee2ba97` · [未报告字段](#missing-f4fd120b0b8a) |
| <a id="v-d20c2f56d0ce"></a>ld.shared.b32(LDS)<br>SMEM-&gt;reg &#124; SMEM &#124; load &#124; default；void** pointer-chase, SM-clock clock64, min-of-reps；measured | 工作集 B=131072；依赖步数=16384；格式=int(4B) | txn_bytes=4 B；latency_cyc=28.57 cyc | `get c:latency/232be31c` · [未报告字段](#missing-f4fd120b0b8a) |
| <a id="v-af5b405ebbb1"></a>ld.global(LDG, void** chase)<br>DRAM/L2/L1-&gt;reg &#124; L2 &#124; load &#124; default；void** pointer-chase, SM-clock clock64, min-of-reps；measured | 工作集 B=8388608；依赖步数=16384；格式=ptr(8B) | txn_bytes=8 B；latency_cyc=292.09 cyc | `get c:latency/42abc3e6` · [未报告字段](#missing-f4fd120b0b8a) |
| <a id="v-dcbb63f05187"></a>ld.global(LDG, void** chase)<br>DRAM/L2/L1-&gt;reg &#124; L2 &#124; load &#124; default；void** pointer-chase, SM-clock clock64, min-of-reps；measured | 工作集 B=1048576；依赖步数=16384；格式=ptr(8B) | txn_bytes=8 B；latency_cyc=279.0 cyc | `get c:latency/528e29fa` · [未报告字段](#missing-f4fd120b0b8a) |
| <a id="v-7d9cf144efa9"></a>ld.global(LDG, void** chase)<br>DRAM/L2/L1-&gt;reg &#124; L1 &#124; load &#124; default；void** pointer-chase, SM-clock clock64, min-of-reps；measured | 工作集 B=2048；依赖步数=16384；格式=ptr(8B) | txn_bytes=8 B；latency_cyc=32.93 cyc | `get c:latency/7ed1f45d` · [未报告字段](#missing-f4fd120b0b8a) |
| <a id="v-ba06019158f4"></a>ld.global(LDG, void** chase)<br>DRAM/L2/L1-&gt;reg &#124; L1 &#124; load &#124; default；void** pointer-chase, SM-clock clock64, min-of-reps；measured | 工作集 B=8192；依赖步数=16384；格式=ptr(8B) | txn_bytes=8 B；latency_cyc=36.07 cyc | `get c:latency/ae5ba800` · [未报告字段](#missing-f4fd120b0b8a) |
| <a id="v-c8710b585552"></a>ld.global(LDG, void** chase)<br>DRAM/L2/L1-&gt;reg &#124; DRAM &#124; load &#124; default；void** pointer-chase, SM-clock clock64, min-of-reps；measured | 工作集 B=1073741824；依赖步数=33554432；格式=ptr(8B) | txn_bytes=8 B；latency_cyc=797.51 cyc | `get c:latency/deee0c5c` · [未报告字段](#missing-f4fd120b0b8a) |
| <a id="v-6fb3065ede68"></a>ld.global(LDG, void** chase)<br>DRAM/L2/L1-&gt;reg &#124; L1 &#124; load &#124; default；void** pointer-chase, SM-clock clock64, min-of-reps；measured | 工作集 B=131072；依赖步数=16384；格式=ptr(8B) | txn_bytes=8 B；latency_cyc=97.3 cyc | `get c:latency/f9352bed` · [未报告字段](#missing-f4fd120b0b8a) |

## 哪些字段在所选工况缺测

| 受影响的操作 | 原格显式为空的字段 | 读法 |
| --- | --- | --- |
| <a id="missing-f4fd120b0b8a"></a>ld.global(LDG, void** chase)、ld.shared.b32(LDS) | bw_gbps、conflict、occupancy_pct、sector_util_pct 均为 null | 适用于在本页回引此行的 10 个具体工况；其余测量按各工况的原键和计时窗读取。 |
