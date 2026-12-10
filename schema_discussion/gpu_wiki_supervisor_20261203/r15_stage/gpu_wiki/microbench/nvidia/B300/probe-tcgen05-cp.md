# SMEM 到 TMEM 的搬运

把 TMEM 拷贝形态、每次字节和在途请求配齐，再看 SMEM→TMEM 的发射与持续速率。 [返回主题](memory.md#tcgen05-cp) · [Wiki 入口](../../../README.md)

ATH 选取的读数与工程判断面向原授权读者。通过固定版本 `4b36474c` 的 `bash b300kb/tools/query.sh get <原键>` 回查各条。

## 测量工况

本表各工况的共同条件：格式=b32 tile；访问模式=SMEM matrix-descriptor(swizzle none)；对齐=128B smem desc；执行单元=tcgen05-engine；稀疏性=dense；探针=tcgen05_cp.cu。

| 原操作、窗口与状态 | 操作数、并发及工作集 | 所测量与读数 | 授权查询 |
| --- | --- | --- | --- |
| <a id="v-20720d40b796"></a>tcgen05.cp.128x256b (peak) · ["UTCCP.T.S.128","UTCCP.T.S","UTCCP.T.S.4"]<br>SMEM-&gt;TMEM &#124; SMEM-&gt;TMEM on-chip &#124; copy &#124; default；原格未给具体计时边界；measured；接近平稳吞吐 | grid=296；in_flight_cp=128；shape=128x256b；in_flight_batch=128 | bw_gbps=17830.0 GB/s | `get c:tcgen05_cp/16926cf0` · [未报告字段](#missing-aaf44469ceb9) |
| <a id="v-736c124a8d34"></a>tcgen05.cp.128x256b (pipelined) · ["UTCCP.T.S.128","UTCCP.T.S","UTCCP.T.S.4"]<br>SMEM-&gt;TMEM &#124; SMEM-&gt;TMEM on-chip &#124; copy &#124; default；原格未给具体计时边界；measured；接近平稳吞吐 · 受时延限制 | grid=296；warps_per_SM=2；in_flight_cp=32；shape=128x256b；bytes_per_cp=4096；in_flight_batch=32 | txn_bytes=4096 B；bw_gbps=15780.0 GB/s | `get c:tcgen05_cp/236daa7d` · [未报告字段](#missing-954ee06829ec) |
| <a id="v-953a843e3656"></a>tcgen05.cp.128x256b (pipelined) · ["UTCCP.T.S.128","UTCCP.T.S","UTCCP.T.S.4"]<br>SMEM-&gt;TMEM &#124; SMEM-&gt;TMEM on-chip &#124; copy &#124; default；原格未给具体计时边界；measured；接近平稳吞吐 · 受时延限制 | grid=296；warps_per_SM=2；in_flight_cp=64；shape=128x256b；bytes_per_cp=4096；in_flight_batch=64 | txn_bytes=4096 B；bw_gbps=17080.0 GB/s | `get c:tcgen05_cp/38e779e5` · [未报告字段](#missing-954ee06829ec) |
| <a id="v-c9fc591e862b"></a>tcgen05.cp.128x256b (pipelined) · ["UTCCP.T.S.128","UTCCP.T.S","UTCCP.T.S.4"]<br>SMEM-&gt;TMEM &#124; SMEM-&gt;TMEM on-chip &#124; copy &#124; default；原格未给具体计时边界；measured；接近平稳吞吐 · 受时延限制 | grid=296；warps_per_SM=2；in_flight_cp=2；shape=128x256b；bytes_per_cp=4096；in_flight_batch=2 | txn_bytes=4096 B；bw_gbps=4880.0 GB/s | `get c:tcgen05_cp/4aa61788` · [未报告字段](#missing-954ee06829ec) |
| <a id="v-6547860c56f8"></a>tcgen05.cp.32x128b.warpx4 (UTCCP.T.S.4) · ["UTCCP.T.S.128","UTCCP.T.S","UTCCP.T.S.4"]<br>SMEM-&gt;TMEM &#124; SMEM-&gt;TMEM on-chip &#124; copy &#124; default；原格未给具体计时边界；measured(emit+run); 4x-saving=reference(KB)；混入旁路工作；保留原组、形状、TMEM 目的、时钟。H3 elected 独立目的 OLS/UTCCP 及已安装 knot 与原格两种窗口对读。 · CycleScope tmem_pipeline.b300.r5.cg1/.cg2 tcgen05.cp | grid=148；活动 warp=4；shape=32x128b.warpx4 | bw_gbps=430.0 GB/s | `get c:tcgen05_cp/629d0d5a` · [未报告字段](#missing-aaf44469ceb9) |
| <a id="v-294e5e24c4d2"></a>tcgen05.cp.128x256b (pipelined) · ["UTCCP.T.S.128","UTCCP.T.S","UTCCP.T.S.4"]<br>SMEM-&gt;TMEM &#124; SMEM-&gt;TMEM on-chip &#124; copy &#124; default；原格未给具体计时边界；measured；接近平稳吞吐 · 受时延限制 | grid=296；warps_per_SM=2；in_flight_cp=1；shape=128x256b；bytes_per_cp=4096；in_flight_batch=1 | txn_bytes=4096 B；bw_gbps=3080.0 GB/s | `get c:tcgen05_cp/67147595` · [未报告字段](#missing-954ee06829ec) |
| <a id="v-0fcc23cfbcc6"></a>tcgen05.cp.128x256b (pipelined) · ["UTCCP.T.S.128","UTCCP.T.S","UTCCP.T.S.4"]<br>SMEM-&gt;TMEM &#124; SMEM-&gt;TMEM on-chip &#124; copy &#124; default；原格未给具体计时边界；measured；接近平稳吞吐 · 受时延限制 | grid=296；warps_per_SM=2；in_flight_cp=4；shape=128x256b；bytes_per_cp=4096；in_flight_batch=4 | txn_bytes=4096 B；bw_gbps=7400.0 GB/s | `get c:tcgen05_cp/9197a56c` · [未报告字段](#missing-954ee06829ec) |
| <a id="v-f77f436eae8a"></a>tcgen05.cp.128x256b (pipelined) · ["UTCCP.T.S.128","UTCCP.T.S","UTCCP.T.S.4"]<br>SMEM-&gt;TMEM &#124; SMEM-&gt;TMEM on-chip &#124; copy &#124; default；原格未给具体计时边界；measured；接近平稳吞吐 · 受时延限制 | grid=296；warps_per_SM=2；in_flight_cp=128；shape=128x256b；bytes_per_cp=4096；in_flight_batch=128 | txn_bytes=4096 B；bw_gbps=17830.0 GB/s | `get c:tcgen05_cp/a1a5be32` · [未报告字段](#missing-954ee06829ec) |
| <a id="v-e37a877d04bc"></a>tcgen05.cp.128x256b (pipelined) · ["UTCCP.T.S.128","UTCCP.T.S","UTCCP.T.S.4"]<br>SMEM-&gt;TMEM &#124; SMEM-&gt;TMEM on-chip &#124; copy &#124; default；原格未给具体计时边界；measured；接近平稳吞吐 · 受时延限制 | grid=296；warps_per_SM=2；in_flight_cp=16；shape=128x256b；bytes_per_cp=4096；in_flight_batch=16 | txn_bytes=4096 B；bw_gbps=13530.0 GB/s | `get c:tcgen05_cp/a8ab4df2` · [未报告字段](#missing-954ee06829ec) |
| <a id="v-e4cc3150e77e"></a>tcgen05.cp.128x256b (pipelined) · ["UTCCP.T.S.128","UTCCP.T.S","UTCCP.T.S.4"]<br>SMEM-&gt;TMEM &#124; SMEM-&gt;TMEM on-chip &#124; copy &#124; default；原格未给具体计时边界；measured；接近平稳吞吐 · 受时延限制 | grid=296；warps_per_SM=2；in_flight_cp=8；shape=128x256b；bytes_per_cp=4096；in_flight_batch=8 | txn_bytes=4096 B；bw_gbps=11320.0 GB/s | `get c:tcgen05_cp/a94e9c74` · [未报告字段](#missing-954ee06829ec) |
| <a id="v-fc9488fe2536"></a>tcgen05.cp.cta_group::1.128x128b · ["UTCCP.T.S.128","UTCCP.T.S","UTCCP.T.S.4"]<br>SMEM-&gt;TMEM &#124; SMEM-&gt;TMEM on-chip &#124; copy &#124; default；原格未给具体计时边界；measured；完成窗口 · 受时延限制 | 活动 warp=1；SMs=1；in_flight=1；shape=128x128b；bytes_per_cp=2048 | txn_bytes=2048 B；latency_cyc=173.94 cyc | `get c:tcgen05_cp/d1b5b81c` · [未报告字段](#missing-e9c5a6a73c3a) |
| <a id="v-96b940bfebf7"></a>tcgen05.cp.cta_group::1.128x256b · ["UTCCP.T.S.128","UTCCP.T.S","UTCCP.T.S.4"]<br>SMEM-&gt;TMEM &#124; SMEM-&gt;TMEM on-chip &#124; copy &#124; default；原格未给具体计时边界；measured；完成窗口 · 受时延限制 | 活动 warp=1；SMs=1；in_flight=1；shape=128x256b；bytes_per_cp=4096 | txn_bytes=4096 B；latency_cyc=173.94 cyc | `get c:tcgen05_cp/d588c068` · [未报告字段](#missing-e9c5a6a73c3a) |

## 执行旁证与缺项

| 对应工况 | 状态 | 执行条件或原格未给的量 |
| --- | --- | --- |
| <a id="v-05c00f045ddb"></a>`get c:tcgen05_cp/d1b5b81c` · [未报告字段](#missing-e9c5a6a73c3a) | 核验 | provenance/clean_raw token Bcyc=11.8 B/cyc；provenance/clean_raw token cyc_per_cp=173.94 cyc/cp |
| <a id="v-66cc3b7c91cf"></a>`get c:tcgen05_cp/d588c068` · [未报告字段](#missing-e9c5a6a73c3a) | 核验 | provenance/clean_raw token Bcyc=23.5 B/cyc；provenance/clean_raw token cyc_per_cp=173.94 cyc/cp |

## 哪些字段在所选工况缺测

| 受影响的操作 | 原格显式为空的字段 | 读法 |
| --- | --- | --- |
| <a id="missing-aaf44469ceb9"></a>tcgen05.cp.128x256b (peak)、tcgen05.cp.32x128b.warpx4 (UTCCP.T.S.4) | conflict、latency_cyc、occupancy_pct、sector_util_pct、txn_bytes 均为 null | 适用于在本页回引此行的 2 个具体工况；其余测量按各工况的原键和计时窗读取。 |
| <a id="missing-954ee06829ec"></a>tcgen05.cp.128x256b (pipelined) | conflict、latency_cyc、occupancy_pct、sector_util_pct 均为 null | 适用于在本页回引此行的 8 个具体工况；其余测量按各工况的原键和计时窗读取。 |
| <a id="missing-e9c5a6a73c3a"></a>tcgen05.cp.cta_group::1.128x128b、tcgen05.cp.cta_group::1.128x256b | bw_gbps、conflict、occupancy_pct、sector_util_pct 均为 null | 适用于在本页回引此行的 2 个具体工况；其余测量按各工况的原键和计时窗读取。 |
