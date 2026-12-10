# 指令缓存工作集

比较相同执行指令数但不同代码足迹的热循环，检查是否有分支、unroll 或缓存预热差别。 [返回主题](memory.md#instruction-fetch) · [Wiki 入口](../../../README.md)

ATH 选取的读数与工程判断面向原授权读者。通过固定版本 `4b36474c` 的 `bash b300kb/tools/query.sh get <原键>` 回查各条。

## 测量工况

本表各工况的共同条件：issuer=1 thread (fetch-bound)；格式=code(16B/inst)；访问模式=straight-line body re-fetched each outer iteration；执行单元=FP32-ALU (issue/fetch-bound)；稀疏性=dense；探针=l0i_icache.cu；page_gpu=GPU2 (memory.md:320)。

| 原操作、窗口与状态 | 操作数、并发及工作集 | 所测量与读数 | 授权查询 |
| --- | --- | --- | --- |
| <a id="v-6ae1df2d7d86"></a>FFMA x NOPS (4-acc ILP, runtime-looped body) · ["FFMA"]<br>L2/L1i-&gt;L0i-&gt;issue (instruction fetch) &#124; code footprint vs L0i(~32KB) &#124; instruction-fetch；原格未给具体计时边界；measured | nops=512；codeBytes=8192；codeKB=8.0；ffma_emitted=512 | cyc_per_inst=1.0568 cyc/instr；slowdown_vs_smallest=0.9944481038863273 ratio | `get c:l0i_icache/0346deaf` · [未报告字段](#missing-ac7fd0faf584) |
| <a id="v-5ab7c9981003"></a>FFMA x NOPS (4-acc ILP, runtime-looped body) · ["FFMA"]<br>L2/L1i-&gt;L0i-&gt;issue (instruction fetch) &#124; code footprint vs L0i(~32KB) &#124; instruction-fetch；原格未给具体计时边界；measured | nops=4096；codeBytes=65536；codeKB=64.0；ffma_emitted=4096 | cyc_per_inst=2.1062 cyc/instr；slowdown_vs_smallest=1.981932812647031 ratio | `get c:l0i_icache/19232cfa` · [未报告字段](#missing-ac7fd0faf584) |
| <a id="v-314b8de78b19"></a>FFMA x NOPS (4-acc ILP, runtime-looped body) · ["FFMA"]<br>L2/L1i-&gt;L0i-&gt;issue (instruction fetch) &#124; code footprint vs L0i(~32KB) &#124; instruction-fetch；原格未给具体计时边界；measured | nops=16384；codeBytes=262144；codeKB=256.0；ffma_emitted=16384 | cyc_per_inst=5.6358 cyc/instr；slowdown_vs_smallest=5.3032840877011385 ratio | `get c:l0i_icache/3df17165` · [未报告字段](#missing-ac7fd0faf584) |
| <a id="v-feb1d32b6c36"></a>FFMA x NOPS (4-acc ILP, runtime-looped body) · ["FFMA"]<br>L2/L1i-&gt;L0i-&gt;issue (instruction fetch) &#124; code footprint vs L0i(~32KB) &#124; instruction-fetch；原格未给具体计时边界；measured | nops=8192；codeBytes=131072；codeKB=128.0；ffma_emitted=8192 | cyc_per_inst=2.459 cyc/instr；slowdown_vs_smallest=2.313917380257834 ratio | `get c:l0i_icache/4acc428d` · [未报告字段](#missing-ac7fd0faf584) |
| <a id="v-96a454ff3fe6"></a>FFMA x NOPS (4-acc ILP, runtime-looped body) · ["FFMA"]<br>L2/L1i-&gt;L0i-&gt;issue (instruction fetch) &#124; code footprint vs L0i(~32KB) &#124; instruction-fetch；原格未给具体计时边界；measured | nops=2048；codeBytes=32768；codeKB=32.0；ffma_emitted=2048 | cyc_per_inst=1.1397 cyc/instr；slowdown_vs_smallest=1.0724569492801355 ratio | `get c:l0i_icache/5a6949d2` · [未报告字段](#missing-ac7fd0faf584) |
| <a id="v-c33db678a3f2"></a>FFMA x NOPS (4-acc ILP, runtime-looped body) · ["FFMA"]<br>L2/L1i-&gt;L0i-&gt;issue (instruction fetch) &#124; code footprint vs L0i(~32KB) &#124; instruction-fetch；原格未给具体计时边界；measured | nops=1024；codeBytes=16384；codeKB=16.0；ffma_emitted=1024 | cyc_per_inst=1.0284 cyc/instr；slowdown_vs_smallest=0.9677237225933942 ratio | `get c:l0i_icache/8869c07a` · [未报告字段](#missing-ac7fd0faf584) |
| <a id="v-be3d21f4e91f"></a>FFMA x NOPS (4-acc ILP, runtime-looped body) · ["FFMA"]<br>L2/L1i-&gt;L0i-&gt;issue (instruction fetch) &#124; code footprint vs L0i(~32KB) &#124; instruction-fetch；原格未给具体计时边界；measured | nops=256；codeBytes=4096；codeKB=4.0；ffma_emitted=256 | cyc_per_inst=1.0627 cyc/instr；slowdown_vs_smallest=1.0 ratio | `get c:l0i_icache/de3e3244` · [未报告字段](#missing-ac7fd0faf584) |

## 哪些字段在所选工况缺测

| 受影响的操作 | 原格显式为空的字段 | 读法 |
| --- | --- | --- |
| <a id="missing-ac7fd0faf584"></a>FFMA x NOPS (4-acc ILP, runtime-looped body) | D6_align、D7_hint、bw_gbps、conflict、latency_cyc、occupancy_pct、sector_util_pct、txn_bytes 均为 null | 适用于在本页回引此行的 7 个具体工况；其余测量按各工况的原键和计时窗读取。 |
