# 常量缓存与广播

constant cache 的广播收益随一 warp 的不同地址数而变，应固定访问模式、工作集和并行度。 [返回主题](memory.md#constant-cache) · [Wiki 入口](../../../README.md)

ATH 选取的读数与工程判断面向原授权读者。通过固定版本 `4b36474c` 的 `bash b300kb/tools/query.sh get <原键>` 回查各条。

## 测量工况

本表各工况的共同条件：格式=u32(4B)；对齐=4B；执行单元=LSU/const-path；稀疏性=dense；探针=constant_cache.cu；page_gpu=GPU3 (memory.md:358)。

| 原操作、窗口与状态 | 操作数、并发及工作集 | 所测量与读数 | 授权查询 |
| --- | --- | --- | --- |
| <a id="v-7eaac804e835"></a>ld.global.nc(LDG.E.CONSTANT) · ["LDG.E.CONSTANT"]<br>DRAM-&gt;RO$-&gt;reg &#124; L1.5/L2 &#124; load &#124; .nc；原格未给具体计时边界；measured | lanes=1；wsBytes=65536；n_elem=16384；访问模式=uniform | txn_bytes=4 B；latency_cyc=155.81 cyc | `get c:constant_cache/0da80fe6` · [未报告字段](#missing-2674df0576e1) |
| <a id="v-b007d9ae10e9"></a>ld.const(LDC) · ["LDC","LDC.64","LDCU"]<br>const-&gt;L0C-&gt;reg &#124; L1.5/L2 &#124; load &#124; const-bank；原格未给具体计时边界；measured | lanes=32；wsBytes=8192；n_elem=2048；访问模式=divergent(per-lane addr) | txn_bytes=4 B；conflict/divergent_serialization_cyc=2084.22 cyc；latency_cyc=2084.22 cyc | `get c:constant_cache/1d8bc96a` · [未报告字段](#missing-8c63b419c3ee) |
| <a id="v-a10a86bf4b70"></a>ld.const(LDC) · ["LDC","LDC.64","LDCU"]<br>const-&gt;L0C-&gt;reg &#124; L1.5/L2 &#124; load &#124; const-bank；原格未给具体计时边界；measured | lanes=32；wsBytes=65536；n_elem=16384；访问模式=divergent(per-lane addr) | txn_bytes=4 B；conflict/divergent_serialization_cyc=2513.79 cyc；latency_cyc=2513.79 cyc | `get c:constant_cache/21205e75` · [未报告字段](#missing-8c63b419c3ee) |
| <a id="v-4617eadfa740"></a>ld.const(LDC) · ["LDC","LDC.64","LDCU"]<br>const-&gt;L0C-&gt;reg &#124; L0C &#124; load &#124; const-bank；原格未给具体计时边界；measured | lanes=1；wsBytes=512；n_elem=128；访问模式=uniform-broadcast | txn_bytes=4 B；latency_cyc=38.29 cyc | `get c:constant_cache/3572d7b9` · [未报告字段](#missing-2674df0576e1) |
| <a id="v-dcbc524f7794"></a>ld.const(LDC) · ["LDC","LDC.64","LDCU"]<br>const-&gt;L0C-&gt;reg &#124; L1.5/L2 &#124; load &#124; const-bank；原格未给具体计时边界；measured | lanes=1；wsBytes=65536；n_elem=16384；访问模式=uniform-broadcast | txn_bytes=4 B；latency_cyc=117.44 cyc | `get c:constant_cache/3fc20e4d` · [未报告字段](#missing-2674df0576e1) |
| <a id="v-d9c23f4f8a12"></a>ld.global.nc(LDG.E.CONSTANT) · ["LDG.E.CONSTANT"]<br>DRAM-&gt;RO$-&gt;reg &#124; L1.5/L2 &#124; load &#124; .nc；原格未给具体计时边界；measured | lanes=1；wsBytes=2048；n_elem=512；访问模式=uniform | txn_bytes=4 B；latency_cyc=49.73 cyc | `get c:constant_cache/4194a71e` · [未报告字段](#missing-2674df0576e1) |
| <a id="v-ceb44d422901"></a>ld.global.nc(LDG.E.CONSTANT) · ["LDG.E.CONSTANT"]<br>DRAM-&gt;RO$-&gt;reg &#124; L1.5/L2 &#124; load &#124; .nc；原格未给具体计时边界；measured | lanes=1；wsBytes=8192；n_elem=2048；访问模式=uniform | txn_bytes=4 B；latency_cyc=61.59 cyc | `get c:constant_cache/5c981d19` · [未报告字段](#missing-2674df0576e1) |
| <a id="v-06d1056ec993"></a>ld.global.nc(LDG.E.CONSTANT) · ["LDG.E.CONSTANT"]<br>DRAM-&gt;RO$-&gt;reg &#124; L1.5/L2 &#124; load &#124; .nc；原格未给具体计时边界；measured | lanes=1；wsBytes=512；n_elem=128；访问模式=uniform | txn_bytes=4 B；latency_cyc=46.98 cyc | `get c:constant_cache/6a4d4911` · [未报告字段](#missing-2674df0576e1) |
| <a id="v-2246878f04d3"></a>ld.const(LDC) · ["LDC","LDC.64","LDCU"]<br>const-&gt;L0C-&gt;reg &#124; L0C &#124; load &#124; const-bank；原格未给具体计时边界；measured | lanes=1；wsBytes=2048；n_elem=512；访问模式=uniform-broadcast | txn_bytes=4 B；latency_cyc=39.0 cyc | `get c:constant_cache/73d2c64d` · [未报告字段](#missing-2674df0576e1) |
| <a id="v-07b9d4875564"></a>ld.const(LDC) · ["LDC","LDC.64","LDCU"]<br>const-&gt;L0C-&gt;reg &#124; L0C &#124; load &#124; const-bank；原格未给具体计时边界；measured | lanes=32；wsBytes=512；n_elem=128；访问模式=divergent(per-lane addr) | txn_bytes=4 B；conflict/divergent_serialization_cyc=354.91 cyc；latency_cyc=354.91 cyc | `get c:constant_cache/7881555f` · [未报告字段](#missing-8c63b419c3ee) |
| <a id="v-c58e24a1d33c"></a>ld.const(LDC) · ["LDC","LDC.64","LDCU"]<br>const-&gt;L0C-&gt;reg &#124; L1.5/L2 &#124; load &#124; const-bank；原格未给具体计时边界；measured | lanes=1；wsBytes=8192；n_elem=2048；访问模式=uniform-broadcast | txn_bytes=4 B；latency_cyc=92.95 cyc | `get c:constant_cache/a173c093` · [未报告字段](#missing-2674df0576e1) |
| <a id="v-54abd5c49456"></a>ld.const(LDC) · ["LDC","LDC.64","LDCU"]<br>const-&gt;L0C-&gt;reg &#124; L0C &#124; load &#124; const-bank；原格未给具体计时边界；measured | lanes=32；wsBytes=2048；n_elem=512；访问模式=divergent(per-lane addr) | txn_bytes=4 B；conflict/divergent_serialization_cyc=377.6 cyc；latency_cyc=377.6 cyc | `get c:constant_cache/d0de6a4f` · [未报告字段](#missing-8c63b419c3ee) |

## 执行旁证与缺项

| 对应工况 | 状态 | 执行条件或原格未给的量 |
| --- | --- | --- |
| <a id="v-e2c34a813a81"></a>`get c:constant_cache/0da80fe6` · [未报告字段](#missing-2674df0576e1) | 核验 | provenance/clean_raw token cyc_per_load=155.81 cyc/load |
| <a id="v-84319d2a067f"></a>`get c:constant_cache/1d8bc96a` · [未报告字段](#missing-8c63b419c3ee) | 核验 | provenance/clean_raw token cyc_per_load=2084.22 cyc/load |
| <a id="v-30255e45bacd"></a>`get c:constant_cache/21205e75` · [未报告字段](#missing-8c63b419c3ee) | 核验 | provenance/clean_raw token cyc_per_load=2513.79 cyc/load |
| <a id="v-d8d49df71c65"></a>`get c:constant_cache/3572d7b9` · [未报告字段](#missing-2674df0576e1) | 核验 | provenance/clean_raw token cyc_per_load=38.29 cyc/load |
| <a id="v-9c73e78d92b5"></a>`get c:constant_cache/3fc20e4d` · [未报告字段](#missing-2674df0576e1) | 核验 | provenance/clean_raw token cyc_per_load=117.44 cyc/load |
| <a id="v-af22558100d3"></a>`get c:constant_cache/4194a71e` · [未报告字段](#missing-2674df0576e1) | 核验 | provenance/clean_raw token cyc_per_load=49.73 cyc/load |
| <a id="v-a537efaf6c80"></a>`get c:constant_cache/5c981d19` · [未报告字段](#missing-2674df0576e1) | 核验 | provenance/clean_raw token cyc_per_load=61.59 cyc/load |
| <a id="v-2f71cba5c254"></a>`get c:constant_cache/6a4d4911` · [未报告字段](#missing-2674df0576e1) | 核验 | provenance/clean_raw token cyc_per_load=46.98 cyc/load |
| <a id="v-0d5934d1e585"></a>`get c:constant_cache/73d2c64d` · [未报告字段](#missing-2674df0576e1) | 核验 | provenance/clean_raw token cyc_per_load=39.00 cyc/load |
| <a id="v-78a5384ca001"></a>`get c:constant_cache/7881555f` · [未报告字段](#missing-8c63b419c3ee) | 核验 | provenance/clean_raw token cyc_per_load=354.91 cyc/load |
| <a id="v-44cda2fd38c6"></a>`get c:constant_cache/a173c093` · [未报告字段](#missing-2674df0576e1) | 核验 | provenance/clean_raw token cyc_per_load=92.95 cyc/load |
| <a id="v-a09fd6eb1fde"></a>`get c:constant_cache/d0de6a4f` · [未报告字段](#missing-8c63b419c3ee) | 核验 | provenance/clean_raw token cyc_per_load=377.60 cyc/load |

## 哪些字段在所选工况缺测

| 受影响的操作 | 原格显式为空的字段 | 读法 |
| --- | --- | --- |
| <a id="missing-2674df0576e1"></a>ld.global.nc(LDG.E.CONSTANT)、ld.const(LDC) | bw_gbps、conflict、occupancy_pct、sector_util_pct 均为 null | 适用于在本页回引此行的 8 个具体工况；其余测量按各工况的原键和计时窗读取。 |
| <a id="missing-8c63b419c3ee"></a>ld.const(LDC) | bw_gbps、occupancy_pct、sector_util_pct 均为 null | 适用于在本页回引此行的 4 个具体工况；其余测量按各工况的原键和计时窗读取。 |
