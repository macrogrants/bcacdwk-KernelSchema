# 解压格式、吞吐与字节分母

解压吞吐按输出字节计，另列输入压缩量、算法、块大小和驱动支持。 [返回主题](memory.md#decompression-engine) · [Wiki 入口](../../../README.md)

ATH 选取的读数与工程判断面向原授权读者。通过固定版本 `4b36474c` 的 `bash b300kb/tools/query.sh get <原键>` 回查各条。

## 测量工况

本表各工况的共同条件：访问模式=batch-decompress；对齐=engine；执行单元=HW-decompression-engine；稀疏性=dense；探针=decompress.cu；page_gpu=GPU3 (memory.md:358)。

| 原操作、窗口与状态 | 操作数、并发及工作集 | 所测量与读数 | 授权查询 |
| --- | --- | --- | --- |
| <a id="v-617c7afb9484"></a>cuMemBatchDecompressAsync<br>DRAM(compressed)-&gt;DRAM(decompressed) &#124; DMA/engine &#124; decompress &#124; default；原格未给具体计时边界；measured；固定开销 · 受时延限制 | batch=1；outBytesPerBlk=4194304；compBytes=165920；ratio=25.28；格式=deflate；bit_exact=True | txn_bytes=4194304 B；bw_gbps=22.25 GB/s；latency_ms=0.18848 ms | `get c:decompression_engine/06fa1556` · [未报告字段](#missing-621dfcb81e0f) |
| <a id="v-1a21463d272a"></a>cuMemBatchDecompressAsync<br>DRAM(compressed)-&gt;DRAM(decompressed) &#124; DMA/engine &#124; decompress &#124; default；原格未给具体计时边界；measured；接近平稳吞吐 | batch=256；outBytesPerBlk=4194304；compBytes=165920；ratio=25.28；格式=deflate；bit_exact=True | txn_bytes=1073741824 B；bw_gbps=654.81 GB/s | `get c:decompression_engine/1cd2c5cb` · [未报告字段](#missing-0ad925c47bd2) |
| <a id="v-cffcb8aa2f62"></a>cuMemBatchDecompressAsync<br>DRAM(compressed)-&gt;DRAM(decompressed) &#124; DMA/engine &#124; decompress &#124; default；原格未给具体计时边界；measured；接近平稳吞吐 | batch=64；outBytesPerBlk=1048576；compBytes=42029；ratio=24.95；格式=deflate；bit_exact=True | txn_bytes=67108864 B；bw_gbps=581.57 GB/s | `get c:decompression_engine/22e8fd42` · [未报告字段](#missing-0ad925c47bd2) |
| <a id="v-82a3820ce5b7"></a>cuMemBatchDecompressAsync<br>DRAM(compressed)-&gt;DRAM(decompressed) &#124; DMA/engine &#124; decompress &#124; default；原格未给具体计时边界；measured；固定开销 · 受时延限制 | batch=1；outBytesPerBlk=1048576；compBytes=213622；ratio=4.91；格式=snappy；bit_exact=True | txn_bytes=1048576 B；bw_gbps=9.48 GB/s；latency_ms=0.11066 ms | `get c:decompression_engine/272969c3` · [未报告字段](#missing-621dfcb81e0f) |
| <a id="v-48fca864c475"></a>cuMemBatchDecompressAsync<br>DRAM(compressed)-&gt;DRAM(decompressed) &#124; DMA/engine &#124; decompress &#124; default；原格未给具体计时边界；measured；接近平稳吞吐 | batch=64；outBytesPerBlk=1048576；compBytes=192715；ratio=5.44；格式=lz4；bit_exact=True | txn_bytes=67108864 B；bw_gbps=416.1 GB/s | `get c:decompression_engine/276ab0b5` · [未报告字段](#missing-0ad925c47bd2) |
| <a id="v-6b5a13e98145"></a>cuMemBatchDecompressAsync<br>DRAM(compressed)-&gt;DRAM(decompressed) &#124; DMA/engine &#124; decompress &#124; default；原格未给具体计时边界；measured；接近平稳吞吐 | batch=256；outBytesPerBlk=4194304；compBytes=859379；ratio=4.88；格式=snappy；bit_exact=True | txn_bytes=1073741824 B；bw_gbps=322.03 GB/s | `get c:decompression_engine/306173ec` · [未报告字段](#missing-0ad925c47bd2) |
| <a id="v-14689f3fd5bd"></a>cuMemBatchDecompressAsync<br>DRAM(compressed)-&gt;DRAM(decompressed) &#124; DMA/engine &#124; decompress &#124; default；原格未给具体计时边界；measured；接近平稳吞吐 | batch=256；outBytesPerBlk=1048576；compBytes=192715；ratio=5.44；格式=lz4；bit_exact=True | txn_bytes=268435456 B；bw_gbps=427.1 GB/s | `get c:decompression_engine/3e1fcba5` · [未报告字段](#missing-0ad925c47bd2) |
| <a id="v-351ec9db614b"></a>cuMemBatchDecompressAsync<br>DRAM(compressed)-&gt;DRAM(decompressed) &#124; DMA/engine &#124; decompress &#124; default；原格未给具体计时边界；measured | batch=16；outBytesPerBlk=1048576；compBytes=213622；ratio=4.91；格式=snappy；bit_exact=True | txn_bytes=16777216 B；bw_gbps=144.11 GB/s | `get c:decompression_engine/4ef7c53c` · [未报告字段](#missing-0ad925c47bd2) |
| <a id="v-f366cbe4720a"></a>cuMemBatchDecompressAsync<br>DRAM(compressed)-&gt;DRAM(decompressed) &#124; DMA/engine &#124; decompress &#124; default；原格未给具体计时边界；measured；固定开销 · 受时延限制 | batch=1；outBytesPerBlk=4194304；compBytes=769401；ratio=5.45；格式=lz4；bit_exact=True | txn_bytes=4194304 B；bw_gbps=13.96 GB/s；latency_ms=0.30054 ms | `get c:decompression_engine/5800fb5f` · [未报告字段](#missing-621dfcb81e0f) |
| <a id="v-ed6705983900"></a>cuMemBatchDecompressAsync<br>DRAM(compressed)-&gt;DRAM(decompressed) &#124; DMA/engine &#124; decompress &#124; default；原格未给具体计时边界；measured；接近平稳吞吐 | batch=256；outBytesPerBlk=4194304；compBytes=769401；ratio=5.45；格式=lz4；bit_exact=True | txn_bytes=1073741824 B；bw_gbps=449.73 GB/s | `get c:decompression_engine/661b9f9f` · [未报告字段](#missing-0ad925c47bd2) |
| <a id="v-46f7e287c9ff"></a>cuMemBatchDecompressAsync<br>DRAM(compressed)-&gt;DRAM(decompressed) &#124; DMA/engine &#124; decompress &#124; default；原格未给具体计时边界；measured | batch=16；outBytesPerBlk=1048576；compBytes=192715；ratio=5.44；格式=lz4；bit_exact=True | txn_bytes=16777216 B；bw_gbps=198.82 GB/s | `get c:decompression_engine/743d5b36` · [未报告字段](#missing-0ad925c47bd2) |
| <a id="v-d5719d71dc44"></a>cuMemBatchDecompressAsync<br>DRAM(compressed)-&gt;DRAM(decompressed) &#124; DMA/engine &#124; decompress &#124; default；原格未给具体计时边界；measured；固定开销 · 受时延限制 | batch=1；outBytesPerBlk=1048576；compBytes=42029；ratio=24.95；格式=deflate；bit_exact=True | txn_bytes=1048576 B；bw_gbps=20.18 GB/s；latency_ms=0.05197 ms | `get c:decompression_engine/8650f884` · [未报告字段](#missing-621dfcb81e0f) |
| <a id="v-01f9b85c2669"></a>cuMemBatchDecompressAsync<br>DRAM(compressed)-&gt;DRAM(decompressed) &#124; DMA/engine &#124; decompress &#124; default；原格未给具体计时边界；measured | batch=16；outBytesPerBlk=4194304；compBytes=769401；ratio=5.45；格式=lz4；bit_exact=True | txn_bytes=67108864 B；bw_gbps=221.36 GB/s | `get c:decompression_engine/87080da6` · [未报告字段](#missing-0ad925c47bd2) |
| <a id="v-d0806451940d"></a>cuMemBatchDecompressAsync<br>DRAM(compressed)-&gt;DRAM(decompressed) &#124; DMA/engine &#124; decompress &#124; default；原格未给具体计时边界；measured；固定开销 · 受时延限制 | batch=1；outBytesPerBlk=4194304；compBytes=859379；ratio=4.88；格式=snappy；bit_exact=True | txn_bytes=4194304 B；bw_gbps=10.03 GB/s；latency_ms=0.41821 ms | `get c:decompression_engine/918c3908` · [未报告字段](#missing-621dfcb81e0f) |
| <a id="v-cc31dc7d0431"></a>cuMemBatchDecompressAsync<br>DRAM-&gt;DRAM &#124; DMA/engine &#124; decompress &#124; default；原格未给具体计时边界；阻塞或无有效目标数；当前 driver API 无 ANS · 接口不能直接读出几何信息 · 含旧结果重引 · 受阻；保留 H2 成否/错误与具体压缩格式、路径；copy 和 TMA 原件未考察该解压过程。 · 无本组同操作 H3 探针 | 格式=ans | 源格只有状态、执行旁证或探针返回量 | `get c:decompression_engine/98207a1c` · [未报告字段](#missing-f9916a9e1ff8) |
| <a id="v-29c4d85dcac5"></a>cuMemBatchDecompressAsync<br>DRAM(compressed)-&gt;DRAM(decompressed) &#124; DMA/engine &#124; decompress &#124; default；原格未给具体计时边界；measured；接近平稳吞吐 | batch=64；outBytesPerBlk=4194304；compBytes=165920；ratio=25.28；格式=deflate；bit_exact=True | txn_bytes=268435456 B；bw_gbps=641.87 GB/s | `get c:decompression_engine/b09f80b3` · [未报告字段](#missing-0ad925c47bd2) |
| <a id="v-94e23f01e808"></a>cuMemBatchDecompressAsync<br>DRAM(compressed)-&gt;DRAM(decompressed) &#124; DMA/engine &#124; decompress &#124; default；原格未给具体计时边界；measured；接近平稳吞吐 | batch=256；outBytesPerBlk=1048576；compBytes=42029；ratio=24.95；格式=deflate；bit_exact=True | txn_bytes=268435456 B；bw_gbps=608.53 GB/s | `get c:decompression_engine/bc653fe4` · [未报告字段](#missing-0ad925c47bd2) |
| <a id="v-526cf9566a23"></a>cuMemBatchDecompressAsync<br>DRAM(compressed)-&gt;DRAM(decompressed) &#124; DMA/engine &#124; decompress &#124; default；原格未给具体计时边界；measured | batch=16；outBytesPerBlk=4194304；compBytes=165920；ratio=25.28；格式=deflate；bit_exact=True | txn_bytes=67108864 B；bw_gbps=352.34 GB/s | `get c:decompression_engine/c3c167a8` · [未报告字段](#missing-0ad925c47bd2) |
| <a id="v-07e747c46f8b"></a>cuMemBatchDecompressAsync<br>DRAM(compressed)-&gt;DRAM(decompressed) &#124; DMA/engine &#124; decompress &#124; default；原格未给具体计时边界；measured；接近平稳吞吐 | batch=64；outBytesPerBlk=4194304；compBytes=769401；ratio=5.45；格式=lz4；bit_exact=True | txn_bytes=268435456 B；bw_gbps=445.92 GB/s | `get c:decompression_engine/cb5eadb0` · [未报告字段](#missing-0ad925c47bd2) |
| <a id="v-55e00fe18515"></a>cuMemBatchDecompressAsync<br>DRAM(compressed)-&gt;DRAM(decompressed) &#124; DMA/engine &#124; decompress &#124; default；原格未给具体计时边界；measured | batch=16；outBytesPerBlk=1048576；compBytes=42029；ratio=24.95；格式=deflate；bit_exact=True | txn_bytes=16777216 B；bw_gbps=306.24 GB/s | `get c:decompression_engine/d55bb826` · [未报告字段](#missing-0ad925c47bd2) |
| <a id="v-7b75a093c77c"></a>cuMemBatchDecompressAsync<br>DRAM(compressed)-&gt;DRAM(decompressed) &#124; DMA/engine &#124; decompress &#124; default；原格未给具体计时边界；measured；接近平稳吞吐 | batch=64；outBytesPerBlk=4194304；compBytes=859379；ratio=4.88；格式=snappy；bit_exact=True | txn_bytes=268435456 B；bw_gbps=320.11 GB/s | `get c:decompression_engine/d9cf6b20` · [未报告字段](#missing-0ad925c47bd2) |
| <a id="v-477a309eb4bd"></a>cuMemBatchDecompressAsync<br>DRAM(compressed)-&gt;DRAM(decompressed) &#124; DMA/engine &#124; decompress &#124; default；原格未给具体计时边界；measured | batch=16；outBytesPerBlk=4194304；compBytes=859379；ratio=4.88；格式=snappy；bit_exact=True | txn_bytes=67108864 B；bw_gbps=158.5 GB/s | `get c:decompression_engine/e3b4a8f0` · [未报告字段](#missing-0ad925c47bd2) |
| <a id="v-abaddf88c52b"></a>cuMemBatchDecompressAsync<br>DRAM(compressed)-&gt;DRAM(decompressed) &#124; DMA/engine &#124; decompress &#124; default；原格未给具体计时边界；measured；接近平稳吞吐 | batch=64；outBytesPerBlk=1048576；compBytes=213622；ratio=4.91；格式=snappy；bit_exact=True | txn_bytes=67108864 B；bw_gbps=307.77 GB/s | `get c:decompression_engine/e6b12bd1` · [未报告字段](#missing-0ad925c47bd2) |
| <a id="v-f3fc083f60bd"></a>cuMemBatchDecompressAsync<br>DRAM(compressed)-&gt;DRAM(decompressed) &#124; DMA/engine &#124; decompress &#124; default；原格未给具体计时边界；measured；固定开销 · 受时延限制 | batch=1；outBytesPerBlk=1048576；compBytes=192715；ratio=5.44；格式=lz4；bit_exact=True | txn_bytes=1048576 B；bw_gbps=13.08 GB/s；latency_ms=0.08019 ms | `get c:decompression_engine/e95eefba` · [未报告字段](#missing-621dfcb81e0f) |
| <a id="v-c2413e4dc654"></a>cuMemBatchDecompressAsync<br>DRAM(compressed)-&gt;DRAM(decompressed) &#124; DMA/engine &#124; decompress &#124; default；原格未给具体计时边界；measured；接近平稳吞吐 | batch=256；outBytesPerBlk=1048576；compBytes=213622；ratio=4.91；格式=snappy；bit_exact=True | txn_bytes=268435456 B；bw_gbps=312.42 GB/s | `get c:decompression_engine/fcc9df43` · [未报告字段](#missing-0ad925c47bd2) |

## 执行旁证与缺项

| 对应工况 | 状态 | 执行条件或原格未给的量 |
| --- | --- | --- |
| <a id="v-3a1d950e9394"></a>`get c:decompression_engine/06fa1556` · [未报告字段](#missing-621dfcb81e0f) | 核验 | provenance/clean_raw token GB/s_out=22.25 GB/s output |
| <a id="v-f18a9a06f07a"></a>`get c:decompression_engine/1cd2c5cb` · [未报告字段](#missing-0ad925c47bd2) | 核验 | provenance/clean_raw token GB/s_out=654.81 GB/s output |
| <a id="v-c6f97ee79b12"></a>`get c:decompression_engine/22e8fd42` · [未报告字段](#missing-0ad925c47bd2) | 核验 | provenance/clean_raw token GB/s_out=581.57 GB/s output |
| <a id="v-3611a9965a48"></a>`get c:decompression_engine/272969c3` · [未报告字段](#missing-621dfcb81e0f) | 核验 | provenance/clean_raw token GB/s_out=9.48 GB/s output |
| <a id="v-a14bdb7e372a"></a>`get c:decompression_engine/276ab0b5` · [未报告字段](#missing-0ad925c47bd2) | 核验 | provenance/clean_raw token GB/s_out=416.10 GB/s output |
| <a id="v-486d30c42ba7"></a>`get c:decompression_engine/306173ec` · [未报告字段](#missing-0ad925c47bd2) | 核验 | provenance/clean_raw token GB/s_out=322.03 GB/s output |
| <a id="v-553188671f16"></a>`get c:decompression_engine/3e1fcba5` · [未报告字段](#missing-0ad925c47bd2) | 核验 | provenance/clean_raw token GB/s_out=427.10 GB/s output |
| <a id="v-e7fc767d1b0c"></a>`get c:decompression_engine/4ef7c53c` · [未报告字段](#missing-0ad925c47bd2) | 核验 | provenance/clean_raw token GB/s_out=144.11 GB/s output |
| <a id="v-6c8f0bdae0fe"></a>`get c:decompression_engine/5800fb5f` · [未报告字段](#missing-621dfcb81e0f) | 核验 | provenance/clean_raw token GB/s_out=13.96 GB/s output |
| <a id="v-1020b622e846"></a>`get c:decompression_engine/661b9f9f` · [未报告字段](#missing-0ad925c47bd2) | 核验 | provenance/clean_raw token GB/s_out=449.73 GB/s output |
| <a id="v-9ea1f653b83a"></a>`get c:decompression_engine/743d5b36` · [未报告字段](#missing-0ad925c47bd2) | 核验 | provenance/clean_raw token GB/s_out=198.82 GB/s output |
| <a id="v-9c89398b61bb"></a>`get c:decompression_engine/8650f884` · [未报告字段](#missing-621dfcb81e0f) | 核验 | provenance/clean_raw token GB/s_out=20.18 GB/s output |
| <a id="v-419e434ef595"></a>`get c:decompression_engine/87080da6` · [未报告字段](#missing-0ad925c47bd2) | 核验 | provenance/clean_raw token GB/s_out=221.36 GB/s output |
| <a id="v-1ccf7607cbb8"></a>`get c:decompression_engine/918c3908` · [未报告字段](#missing-621dfcb81e0f) | 核验 | provenance/clean_raw token GB/s_out=10.03 GB/s output |
| <a id="v-3c7e1a7e53ce"></a>`get c:decompression_engine/b09f80b3` · [未报告字段](#missing-0ad925c47bd2) | 核验 | provenance/clean_raw token GB/s_out=641.87 GB/s output |
| <a id="v-058116953516"></a>`get c:decompression_engine/bc653fe4` · [未报告字段](#missing-0ad925c47bd2) | 核验 | provenance/clean_raw token GB/s_out=608.53 GB/s output |
| <a id="v-6a68def60388"></a>`get c:decompression_engine/c3c167a8` · [未报告字段](#missing-0ad925c47bd2) | 核验 | provenance/clean_raw token GB/s_out=352.34 GB/s output |
| <a id="v-90a4a1f2885f"></a>`get c:decompression_engine/cb5eadb0` · [未报告字段](#missing-0ad925c47bd2) | 核验 | provenance/clean_raw token GB/s_out=445.92 GB/s output |
| <a id="v-6cf372cfd10d"></a>`get c:decompression_engine/d55bb826` · [未报告字段](#missing-0ad925c47bd2) | 核验 | provenance/clean_raw token GB/s_out=306.24 GB/s output |
| <a id="v-8daf877545f2"></a>`get c:decompression_engine/d9cf6b20` · [未报告字段](#missing-0ad925c47bd2) | 核验 | provenance/clean_raw token GB/s_out=320.11 GB/s output |
| <a id="v-442508d74a2e"></a>`get c:decompression_engine/e3b4a8f0` · [未报告字段](#missing-0ad925c47bd2) | 核验 | provenance/clean_raw token GB/s_out=158.50 GB/s output |
| <a id="v-0c5648c42359"></a>`get c:decompression_engine/e6b12bd1` · [未报告字段](#missing-0ad925c47bd2) | 核验 | provenance/clean_raw token GB/s_out=307.77 GB/s output |
| <a id="v-f2aee626efe3"></a>`get c:decompression_engine/e95eefba` · [未报告字段](#missing-621dfcb81e0f) | 核验 | provenance/clean_raw token GB/s_out=13.08 GB/s output |
| <a id="v-800a55de21fa"></a>`get c:decompression_engine/fcc9df43` · [未报告字段](#missing-0ad925c47bd2) | 核验 | provenance/clean_raw token GB/s_out=312.42 GB/s output |

## 哪些字段在所选工况缺测

| 受影响的操作 | 原格显式为空的字段 | 读法 |
| --- | --- | --- |
| <a id="missing-621dfcb81e0f"></a>cuMemBatchDecompressAsync | conflict、latency_cyc、occupancy_pct、sector_util_pct 均为 null | 适用于在本页回引此行的 6 个具体工况；其余测量按各工况的原键和计时窗读取。 |
| <a id="missing-0ad925c47bd2"></a>cuMemBatchDecompressAsync | conflict、latency_cyc、latency_ms、occupancy_pct、sector_util_pct 均为 null | 适用于在本页回引此行的 18 个具体工况；其余测量按各工况的原键和计时窗读取。 |
| <a id="missing-f9916a9e1ff8"></a>cuMemBatchDecompressAsync | D4_shape、D9_conc、bw_gbps、conflict、latency_cyc、occupancy_pct、sector_util_pct、txn_bytes 均为 null | 适用于在本页回引此行的 1 个具体工况；其余测量按各工况的原键和计时窗读取。 |
