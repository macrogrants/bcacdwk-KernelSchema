# TMA gather4

按索引组合和 tile 选择 gather4，对比连续拷贝时应配齐有用字节。 [返回主题](memory.md#tma-gather4) · [Wiki 入口](../../../README.md)

ATH 选取的读数与工程判断面向原授权读者。通过固定版本 `4b36474c` 的 `bash b300kb/tools/query.sh get <原键>` 回查各条。

## 测量工况

本表各工况的共同条件：rows_per_gather=4；格式=u32(4B)；对齐=128B(TMA box)；执行单元=TMA-unit；稀疏性=dense；探针=tma_gather4.cu；bit_exact=256/256 (verify)；page_gpu=GPU3 (memory.md:358)。

| 原操作、窗口与状态 | 操作数、并发及工作集 | 所测量与读数 | 授权查询 |
| --- | --- | --- | --- |
| <a id="v-0acfc65ef8b0"></a>cp.async.bulk.tensor.2d.tile::gather4 · ["UTMALDG.2D.GATHER4"]<br>DRAM-&gt;SMEM(TMA gather4) &#124; cold-DRAM(&gt;L2) &#124; load(gather) &#124; default；原格未给具体计时边界；measured；接近平稳吞吐 | stages=2；grid=148；boxW_elems=128；rowBytes=512；tile_bytes=2048；nGathers=512；访问模式=random4 | txn_bytes=2048 B；bw_gbps=1184.29 GB/s；sector_util_pct=100.0 % | `get c:tma_gather4/00191866` · [未报告字段](#missing-cc9b90eb814c) |
| <a id="v-5e274b5e2d95"></a>cp.async.bulk.tensor.2d.tile::gather4 · ["UTMALDG.2D.GATHER4"]<br>DRAM-&gt;SMEM(TMA gather4) &#124; cold-DRAM(&gt;L2) &#124; load(gather) &#124; default；原格未给具体计时边界；measured；接近平稳吞吐 | stages=4；grid=148；boxW_elems=256；rowBytes=1024；tile_bytes=4096；nGathers=512；访问模式=contig4 | txn_bytes=4096 B；bw_gbps=2218.51 GB/s；sector_util_pct=100.0 % | `get c:tma_gather4/2b330b4e` · [未报告字段](#missing-cc9b90eb814c) |
| <a id="v-2eeaa0662685"></a>cp.async.bulk.tensor.2d.tile::gather4 · ["UTMALDG.2D.GATHER4"]<br>DRAM-&gt;SMEM(TMA gather4) &#124; cold-DRAM(&gt;L2) &#124; load(gather) &#124; default；原格未给具体计时边界；measured；接近平稳吞吐 | stages=8；grid=148；boxW_elems=128；rowBytes=512；tile_bytes=2048；nGathers=512；访问模式=random4 | txn_bytes=2048 B；bw_gbps=1180.83 GB/s；sector_util_pct=100.0 % | `get c:tma_gather4/2f24afe3` · [未报告字段](#missing-cc9b90eb814c) |
| <a id="v-93a96a2d87f0"></a>cp.async.bulk.tensor.2d.tile::gather4 · ["UTMALDG.2D.GATHER4"]<br>DRAM-&gt;SMEM(TMA gather4) &#124; cold-DRAM(&gt;L2) &#124; load(gather) &#124; default；原格未给具体计时边界；measured | stages=1；grid=1；boxW_elems=128；rowBytes=512；tile_bytes=2048；nGathers=128；访问模式=contig4 | txn_bytes=2048 B；bw_gbps=5.45 GB/s；sector_util_pct=100.0 %；latency_cyc=639.6 cyc | `get c:tma_gather4/34def1a9` · [未报告字段](#missing-492625ab8b00) |
| <a id="v-223dfff5ceae"></a>cp.async.bulk.tensor.2d.tile::gather4 · ["UTMALDG.2D.GATHER4"]<br>DRAM-&gt;SMEM(TMA gather4) &#124; cold-DRAM(&gt;L2) &#124; load(gather) &#124; default；原格未给具体计时边界；measured | stages=1；grid=1；boxW_elems=128；rowBytes=512；tile_bytes=2048；nGathers=128；访问模式=random4 | txn_bytes=2048 B；bw_gbps=5.37 GB/s；sector_util_pct=100.0 %；latency_cyc=625.8 cyc | `get c:tma_gather4/4432abc8` · [未报告字段](#missing-492625ab8b00) |
| <a id="v-8733a04a5006"></a>cp.async.bulk.tensor.2d.tile::gather4 · ["UTMALDG.2D.GATHER4"]<br>DRAM-&gt;SMEM(TMA gather4) &#124; cold-DRAM(&gt;L2) &#124; load(gather) &#124; default；原格未给具体计时边界；measured；接近平稳吞吐 | stages=4；grid=148；boxW_elems=64；rowBytes=256；tile_bytes=1024；nGathers=512；访问模式=broadcast4 | txn_bytes=1024 B；bw_gbps=614.19 GB/s；sector_util_pct=100.0 % | `get c:tma_gather4/54368b88` · [未报告字段](#missing-cc9b90eb814c) |
| <a id="v-ca37a0ff8c57"></a>cp.async.bulk.tensor.2d.tile::gather4 · ["UTMALDG.2D.GATHER4"]<br>DRAM-&gt;SMEM(TMA gather4) &#124; cold-DRAM(&gt;L2) &#124; load(gather) &#124; default；原格未给具体计时边界；measured；接近平稳吞吐 | stages=4；grid=148；boxW_elems=64；rowBytes=256；tile_bytes=1024；nGathers=512；访问模式=contig4 | txn_bytes=1024 B；bw_gbps=555.01 GB/s；sector_util_pct=100.0 % | `get c:tma_gather4/71da2988` · [未报告字段](#missing-cc9b90eb814c) |
| <a id="v-95cd3f93a9af"></a>cp.async.bulk.tensor.2d.tile::gather4 · ["UTMALDG.2D.GATHER4"]<br>DRAM-&gt;SMEM(TMA gather4) &#124; cold-DRAM(&gt;L2) &#124; load(gather) &#124; default；原格未给具体计时边界；measured；接近平稳吞吐 | stages=4；grid=148；boxW_elems=256；rowBytes=1024；tile_bytes=4096；nGathers=512；访问模式=broadcast4 | txn_bytes=4096 B；bw_gbps=2458.64 GB/s；sector_util_pct=100.0 % | `get c:tma_gather4/7df5b956` · [未报告字段](#missing-cc9b90eb814c) |
| <a id="v-d63b17638b00"></a>cp.async.bulk.tensor.2d.tile::gather4 · ["UTMALDG.2D.GATHER4"]<br>DRAM-&gt;SMEM(TMA gather4) &#124; cold-DRAM(&gt;L2) &#124; load(gather) &#124; default；原格未给具体计时边界；measured | stages=1；grid=1；boxW_elems=128；rowBytes=512；tile_bytes=2048；nGathers=128；访问模式=broadcast4 | txn_bytes=2048 B；bw_gbps=5.8 GB/s；sector_util_pct=100.0 %；latency_cyc=594.6 cyc | `get c:tma_gather4/99a2697e` · [未报告字段](#missing-492625ab8b00) |
| <a id="v-e0fd854e4024"></a>cp.async.bulk.tensor.2d.tile::gather4 · ["UTMALDG.2D.GATHER4"]<br>DRAM-&gt;SMEM(TMA gather4) &#124; cold-DRAM(&gt;L2) &#124; load(gather) &#124; default；原格未给具体计时边界；measured；受时延限制 | stages=1；grid=148；boxW_elems=128；rowBytes=512；tile_bytes=2048；nGathers=512；访问模式=random4 | txn_bytes=2048 B；bw_gbps=891.15 GB/s；sector_util_pct=100.0 % | `get c:tma_gather4/b207e238` · [未报告字段](#missing-cc9b90eb814c) |
| <a id="v-a976c1cfc488"></a>cp.async.bulk.tensor.2d.tile::gather4 · ["UTMALDG.2D.GATHER4"]<br>DRAM-&gt;SMEM(TMA gather4) &#124; cold-DRAM(&gt;L2) &#124; load(gather) &#124; default；原格未给具体计时边界；measured；接近平稳吞吐 | stages=4；grid=148；boxW_elems=128；rowBytes=512；tile_bytes=2048；nGathers=512；访问模式=contig4 | txn_bytes=2048 B；bw_gbps=1110.78 GB/s；sector_util_pct=100.0 % | `get c:tma_gather4/b46c1ea1` · [未报告字段](#missing-cc9b90eb814c) |
| <a id="v-a69e573be78f"></a>cp.async.bulk.tensor.2d.tile::gather4 · ["UTMALDG.2D.GATHER4"]<br>DRAM-&gt;SMEM(TMA gather4) &#124; cold-DRAM(&gt;L2) &#124; load(gather) &#124; default；原格未给具体计时边界；measured；接近平稳吞吐 | stages=4；grid=148；boxW_elems=256；rowBytes=1024；tile_bytes=4096；nGathers=512；访问模式=random4 | txn_bytes=4096 B；bw_gbps=2371.47 GB/s；sector_util_pct=100.0 % | `get c:tma_gather4/b7c1226f` · [未报告字段](#missing-cc9b90eb814c) |
| <a id="v-ea12335302d5"></a>cp.async.bulk.tensor.2d.tile::gather4 · ["UTMALDG.2D.GATHER4"]<br>DRAM-&gt;SMEM(TMA gather4) &#124; cold-DRAM(&gt;L2) &#124; load(gather) &#124; default；原格未给具体计时边界；measured；接近平稳吞吐 | stages=4；grid=148；boxW_elems=64；rowBytes=256；tile_bytes=1024；nGathers=512；访问模式=random4 | txn_bytes=1024 B；bw_gbps=592.43 GB/s；sector_util_pct=100.0 % | `get c:tma_gather4/ce8dc541` · [未报告字段](#missing-cc9b90eb814c) |
| <a id="v-08c1c7a65e5c"></a>cp.async.bulk.tensor.2d.tile::gather4 · ["UTMALDG.2D.GATHER4"]<br>DRAM-&gt;SMEM(TMA gather4) &#124; cold-DRAM(&gt;L2) &#124; load(gather) &#124; default；原格未给具体计时边界；measured；接近平稳吞吐 | stages=4；grid=148；boxW_elems=128；rowBytes=512；tile_bytes=2048；nGathers=512；访问模式=random4 | txn_bytes=2048 B；bw_gbps=1186.32 GB/s；sector_util_pct=100.0 % | `get c:tma_gather4/e37b2a60` · [未报告字段](#missing-cc9b90eb814c) |
| <a id="v-908ae2c27380"></a>cp.async.bulk.tensor.2d.tile::gather4 · ["UTMALDG.2D.GATHER4"]<br>DRAM-&gt;SMEM(TMA gather4) &#124; cold-DRAM(&gt;L2) &#124; load(gather) &#124; default；原格未给具体计时边界；measured；接近平稳吞吐 | stages=4；grid=148；boxW_elems=128；rowBytes=512；tile_bytes=2048；nGathers=512；访问模式=broadcast4 | txn_bytes=2048 B；bw_gbps=1228.7 GB/s；sector_util_pct=100.0 % | `get c:tma_gather4/e96fb4b6` · [未报告字段](#missing-cc9b90eb814c) |

## 执行旁证与缺项

| 对应工况 | 状态 | 执行条件或原格未给的量 |
| --- | --- | --- |
| <a id="v-36f03e8a2773"></a>`get c:tma_gather4/00191866` · [未报告字段](#missing-cc9b90eb814c) | 核验 | provenance/clean_raw token cyc_per_gather4=497.4 cyc/gather4 |
| <a id="v-28c6b8ba60a7"></a>`get c:tma_gather4/2b330b4e` · [未报告字段](#missing-cc9b90eb814c) | 核验 | provenance/clean_raw token cyc_per_gather4=531.1 cyc/gather4 |
| <a id="v-180e6d5e416b"></a>`get c:tma_gather4/2f24afe3` · [未报告字段](#missing-cc9b90eb814c) | 核验 | provenance/clean_raw token cyc_per_gather4=494.3 cyc/gather4 |
| <a id="v-8984c2e27230"></a>`get c:tma_gather4/34def1a9` · [未报告字段](#missing-492625ab8b00) | 核验 | provenance/clean_raw token cyc_per_gather4=639.6 cyc/gather4 |
| <a id="v-5813824d33b1"></a>`get c:tma_gather4/4432abc8` · [未报告字段](#missing-492625ab8b00) | 核验 | provenance/clean_raw token cyc_per_gather4=625.8 cyc/gather4 |
| <a id="v-40887b89f378"></a>`get c:tma_gather4/54368b88` · [未报告字段](#missing-cc9b90eb814c) | 核验 | provenance/clean_raw token cyc_per_gather4=477.5 cyc/gather4 |
| <a id="v-f76931b5af36"></a>`get c:tma_gather4/71da2988` · [未报告字段](#missing-cc9b90eb814c) | 核验 | provenance/clean_raw token cyc_per_gather4=531.1 cyc/gather4 |
| <a id="v-fc0732f00187"></a>`get c:tma_gather4/7df5b956` · [未报告字段](#missing-cc9b90eb814c) | 核验 | provenance/clean_raw token cyc_per_gather4=477.5 cyc/gather4 |
| <a id="v-da4dda23e552"></a>`get c:tma_gather4/99a2697e` · [未报告字段](#missing-492625ab8b00) | 核验 | provenance/clean_raw token cyc_per_gather4=594.6 cyc/gather4 |
| <a id="v-330e64b45741"></a>`get c:tma_gather4/b207e238` · [未报告字段](#missing-cc9b90eb814c) | 核验 | provenance/clean_raw token cyc_per_gather4=639.8 cyc/gather4 |
| <a id="v-862f55bcafe5"></a>`get c:tma_gather4/b46c1ea1` · [未报告字段](#missing-cc9b90eb814c) | 核验 | provenance/clean_raw token cyc_per_gather4=531.1 cyc/gather4 |
| <a id="v-140bd8546861"></a>`get c:tma_gather4/b7c1226f` · [未报告字段](#missing-cc9b90eb814c) | 核验 | provenance/clean_raw token cyc_per_gather4=496.4 cyc/gather4 |
| <a id="v-a966ba55c3bf"></a>`get c:tma_gather4/ce8dc541` · [未报告字段](#missing-cc9b90eb814c) | 核验 | provenance/clean_raw token cyc_per_gather4=496.4 cyc/gather4 |
| <a id="v-7c1c4f266c30"></a>`get c:tma_gather4/e37b2a60` · [未报告字段](#missing-cc9b90eb814c) | 核验 | provenance/clean_raw token cyc_per_gather4=496.4 cyc/gather4 |
| <a id="v-27cb125bc673"></a>`get c:tma_gather4/e96fb4b6` · [未报告字段](#missing-cc9b90eb814c) | 核验 | provenance/clean_raw token cyc_per_gather4=477.5 cyc/gather4 |

## 哪些字段在所选工况缺测

| 受影响的操作 | 原格显式为空的字段 | 读法 |
| --- | --- | --- |
| <a id="missing-cc9b90eb814c"></a>cp.async.bulk.tensor.2d.tile::gather4 | conflict、latency_cyc、occupancy_pct 均为 null | 适用于在本页回引此行的 12 个具体工况；其余测量按各工况的原键和计时窗读取。 |
| <a id="missing-492625ab8b00"></a>cp.async.bulk.tensor.2d.tile::gather4 | conflict、occupancy_pct 均为 null | 适用于在本页回引此行的 3 个具体工况；其余测量按各工况的原键和计时窗读取。 |
