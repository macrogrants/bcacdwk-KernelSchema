# 页表与 TLB

使用页数与工作集相配的指针链调查 TLB 压力。延迟台阶并不能单独确定页表层数或 TLB 容量。 [返回主题](memory.md#tlb) · [Wiki 入口](../../../README.md)

ATH 选取的读数与工程判断面向原授权读者。通过固定版本 `4b36474c` 的 `bash b300kb/tools/query.sh get <原键>` 回查各条。

## 测量工况

本表各工况的共同条件：探针=mmu_tlb.cu；page_gpu=GPU2 (memory.md:320)。

| 原操作、窗口与状态 | 操作数、并发及工作集 | 所测量与读数 | 授权查询 |
| --- | --- | --- | --- |
| <a id="v-42d27332d9ec"></a>ld.global (LDG, void** chase, zero addr-arith) · ["LDC","LDCU.64","LD.E.64","LDC.64"]<br>DRAM-&gt;reg (pointer-chase, 1 node/page) &#124; data L1/L2-resident; PTEs = nPages &#124; load &#124; default；原格未给具体计时边界；measured；接近平稳吞吐 | issuer=1 thread (latency)；nPages=16384；pageBytes=2097152；footprintMB=32768.0；touchedDataKB=2048.0；page_size=2MB；格式=ptr(8B)；访问模式=random single-cycle pointer-chase, 1 hop = 1 new page (stride=2MB)；对齐=8B；执行单元=LSU+MMU；稀疏性=dense | latency_cyc=288.7 cyc | `get c:mmu_tlb/1137085f` · [未报告字段](#missing-ade7aa8a3ac1) |
| <a id="v-e82cef4116bc"></a>ld.global (LDG, void** chase, zero addr-arith) · ["LDC","LDCU.64","LD.E.64","LDC.64"]<br>DRAM-&gt;reg (pointer-chase, 1 node/page) &#124; data L1/L2-resident; PTEs = nPages &#124; load &#124; default；原格未给具体计时边界；measured | issuer=1 thread (latency)；nPages=8；pageBytes=2097152；footprintMB=16.0；touchedDataKB=1.0；page_size=2MB；格式=ptr(8B)；访问模式=random single-cycle pointer-chase, 1 hop = 1 new page (stride=2MB)；对齐=8B；执行单元=LSU+MMU；稀疏性=dense | latency_cyc=32.0 cyc | `get c:mmu_tlb/2209083b` · [未报告字段](#missing-ade7aa8a3ac1) |
| <a id="v-6becb13c4c02"></a>ld.global (LDG, void** chase, zero addr-arith) · ["LDC","LDCU.64","LD.E.64","LDC.64"]<br>DRAM-&gt;reg (pointer-chase, 1 node/page) &#124; data L1/L2-resident; PTEs = nPages &#124; load &#124; default；原格未给具体计时边界；measured | issuer=1 thread (latency)；nPages=2048；pageBytes=2097152；footprintMB=4096.0；touchedDataKB=256.0；page_size=2MB；格式=ptr(8B)；访问模式=random single-cycle pointer-chase, 1 hop = 1 new page (stride=2MB)；对齐=8B；执行单元=LSU+MMU；稀疏性=dense | latency_cyc=208.92 cyc | `get c:mmu_tlb/2d317ad8` · [未报告字段](#missing-ade7aa8a3ac1) |
| <a id="v-46e3569f7401"></a>ld.global (LDG, void** chase, zero addr-arith) · ["LDC","LDCU.64","LD.E.64","LDC.64"]<br>DRAM-&gt;reg (pointer-chase, 1 node/page) &#124; data L1/L2-resident; PTEs = nPages &#124; load &#124; default；原格未给具体计时边界；measured | issuer=1 thread (latency)；nPages=128；pageBytes=2097152；footprintMB=256.0；touchedDataKB=16.0；page_size=2MB；格式=ptr(8B)；访问模式=random single-cycle pointer-chase, 1 hop = 1 new page (stride=2MB)；对齐=8B；执行单元=LSU+MMU；稀疏性=dense | latency_cyc=32.03 cyc | `get c:mmu_tlb/34170091` · [未报告字段](#missing-ade7aa8a3ac1) |
| <a id="v-3c88223c1107"></a>ld.global (LDG, void** chase, zero addr-arith) · ["LDC","LDCU.64","LD.E.64","LDC.64"]<br>DRAM-&gt;reg (pointer-chase, 1 node/page) &#124; data L1/L2-resident; PTEs = nPages &#124; load &#124; default；原格未给具体计时边界；measured | issuer=1 thread (latency)；nPages=1536；pageBytes=2097152；footprintMB=3072.0；touchedDataKB=192.0；page_size=2MB；格式=ptr(8B)；访问模式=random single-cycle pointer-chase, 1 hop = 1 new page (stride=2MB)；对齐=8B；执行单元=LSU+MMU；稀疏性=dense | latency_cyc=32.38 cyc | `get c:mmu_tlb/4b200c7c` · [未报告字段](#missing-ade7aa8a3ac1) |
| <a id="v-7fe64a4cbe11"></a>ld.global (LDG, void** chase, zero addr-arith) · ["LDC","LDCU.64","LD.E.64","LDC.64"]<br>DRAM-&gt;reg (pointer-chase, 1 node/page) &#124; data L1/L2-resident; PTEs = nPages &#124; load &#124; default；原格未给具体计时边界；measured | issuer=1 thread (latency)；nPages=768；pageBytes=2097152；footprintMB=1536.0；touchedDataKB=96.0；page_size=2MB；格式=ptr(8B)；访问模式=random single-cycle pointer-chase, 1 hop = 1 new page (stride=2MB)；对齐=8B；执行单元=LSU+MMU；稀疏性=dense | latency_cyc=32.19 cyc | `get c:mmu_tlb/4e37615e` · [未报告字段](#missing-ade7aa8a3ac1) |
| <a id="v-1ae642680fbe"></a>mmu_tlb<br>TLB structure；原格未给具体计时边界；阻塞或无有效目标数；接口不能直接读出几何信息 · 受阻；指针链在若干工作集的 aggregate 时延不能独立证明 TLB 容量或页表 walker；原格分页轴独立留证。 · 无本组同操作 H3 探针 W01–03 | quantity=L1/L2-TLB entry counts, associativity, #levels；执行单元=MMU | 源格只有状态、执行旁证或探针返回量 | `get c:mmu_tlb/625a47d5` · [未报告字段](#missing-22443eb77d29) |
| <a id="v-4ca5c04c4ff7"></a>ld.global (LDG, void** chase, zero addr-arith) · ["LDC","LDCU.64","LD.E.64","LDC.64"]<br>DRAM-&gt;reg (pointer-chase, 1 node/page) &#124; data L1/L2-resident; PTEs = nPages &#124; load &#124; default；原格未给具体计时边界；measured | issuer=1 thread (latency)；nPages=1024；pageBytes=2097152；footprintMB=2048.0；touchedDataKB=128.0；page_size=2MB；格式=ptr(8B)；访问模式=random single-cycle pointer-chase, 1 hop = 1 new page (stride=2MB)；对齐=8B；执行单元=LSU+MMU；稀疏性=dense | latency_cyc=32.25 cyc | `get c:mmu_tlb/87bc5530` · [未报告字段](#missing-ade7aa8a3ac1) |
| <a id="v-f6da2606fcc4"></a>ld.global (LDG, void** chase, zero addr-arith) · ["LDC","LDCU.64","LD.E.64","LDC.64"]<br>DRAM-&gt;reg (pointer-chase, 1 node/page) &#124; data L1/L2-resident; PTEs = nPages &#124; load &#124; default；原格未给具体计时边界；measured | issuer=1 thread (latency)；nPages=512；pageBytes=2097152；footprintMB=1024.0；touchedDataKB=64.0；page_size=2MB；格式=ptr(8B)；访问模式=random single-cycle pointer-chase, 1 hop = 1 new page (stride=2MB)；对齐=8B；执行单元=LSU+MMU；稀疏性=dense | latency_cyc=32.12 cyc | `get c:mmu_tlb/ae8e2e85` · [未报告字段](#missing-ade7aa8a3ac1) |
| <a id="v-82ad13b3f0dc"></a>ld.global (LDG, void** chase, zero addr-arith) · ["LDC","LDCU.64","LD.E.64","LDC.64"]<br>DRAM-&gt;reg (pointer-chase, 1 node/page) &#124; data L1/L2-resident; PTEs = nPages &#124; load &#124; default；原格未给具体计时边界；measured；接近平稳吞吐 | issuer=1 thread (latency)；nPages=8192；pageBytes=2097152；footprintMB=16384.0；touchedDataKB=1024.0；page_size=2MB；格式=ptr(8B)；访问模式=random single-cycle pointer-chase, 1 hop = 1 new page (stride=2MB)；对齐=8B；执行单元=LSU+MMU；稀疏性=dense | latency_cyc=288.69 cyc | `get c:mmu_tlb/bec7569d` · [未报告字段](#missing-ade7aa8a3ac1) |
| <a id="v-dcac67ae7930"></a>ld.global (LDG, void** chase, zero addr-arith) · ["LDC","LDCU.64","LD.E.64","LDC.64"]<br>DRAM-&gt;reg (pointer-chase, 1 node/page) &#124; data L1/L2-resident; PTEs = nPages &#124; load &#124; default；原格未给具体计时边界；measured；接近平稳吞吐 | issuer=1 thread (latency)；nPages=4096；pageBytes=2097152；footprintMB=8192.0；touchedDataKB=512.0；page_size=2MB；格式=ptr(8B)；访问模式=random single-cycle pointer-chase, 1 hop = 1 new page (stride=2MB)；对齐=8B；执行单元=LSU+MMU；稀疏性=dense | latency_cyc=288.51 cyc | `get c:mmu_tlb/ec775aea` · [未报告字段](#missing-ade7aa8a3ac1) |

## 执行旁证与缺项

| 对应工况 | 状态 | 执行条件或原格未给的量 |
| --- | --- | --- |
| <a id="v-d62048ada62d"></a>`get c:mmu_tlb/1137085f` · [未报告字段](#missing-ade7aa8a3ac1) | 核验 | provenance/clean_raw token cyc_per_hop=288.70 cyc/hop |
| <a id="v-4eacb346738b"></a>`get c:mmu_tlb/2209083b` · [未报告字段](#missing-ade7aa8a3ac1) | 核验 | provenance/clean_raw token cyc_per_hop=32.00 cyc/hop |
| <a id="v-5712da874ed5"></a>`get c:mmu_tlb/2d317ad8` · [未报告字段](#missing-ade7aa8a3ac1) | 核验 | provenance/clean_raw token cyc_per_hop=208.92 cyc/hop |
| <a id="v-f3c71c3675d6"></a>`get c:mmu_tlb/34170091` · [未报告字段](#missing-ade7aa8a3ac1) | 核验 | provenance/clean_raw token cyc_per_hop=32.03 cyc/hop |
| <a id="v-480e93829cab"></a>`get c:mmu_tlb/4b200c7c` · [未报告字段](#missing-ade7aa8a3ac1) | 核验 | provenance/clean_raw token cyc_per_hop=32.38 cyc/hop |
| <a id="v-3bd00d7963d4"></a>`get c:mmu_tlb/4e37615e` · [未报告字段](#missing-ade7aa8a3ac1) | 核验 | provenance/clean_raw token cyc_per_hop=32.19 cyc/hop |
| <a id="v-30683220cc92"></a>`get c:mmu_tlb/87bc5530` · [未报告字段](#missing-ade7aa8a3ac1) | 核验 | provenance/clean_raw token cyc_per_hop=32.25 cyc/hop |
| <a id="v-6166191a55b2"></a>`get c:mmu_tlb/ae8e2e85` · [未报告字段](#missing-ade7aa8a3ac1) | 核验 | provenance/clean_raw token cyc_per_hop=32.12 cyc/hop |
| <a id="v-e637edee134d"></a>`get c:mmu_tlb/bec7569d` · [未报告字段](#missing-ade7aa8a3ac1) | 核验 | provenance/clean_raw token cyc_per_hop=288.69 cyc/hop |
| <a id="v-3b8474dcc11d"></a>`get c:mmu_tlb/ec775aea` · [未报告字段](#missing-ade7aa8a3ac1) | 核验 | provenance/clean_raw token cyc_per_hop=288.51 cyc/hop |

## 哪些字段在所选工况缺测

| 受影响的操作 | 原格显式为空的字段 | 读法 |
| --- | --- | --- |
| <a id="missing-ade7aa8a3ac1"></a>ld.global (LDG, void** chase, zero addr-arith) | bw_gbps、conflict、occupancy_pct、sector_util_pct、txn_bytes 均为 null | 适用于在本页回引此行的 10 个具体工况；其余测量按各工况的原键和计时窗读取。 |
| <a id="missing-22443eb77d29"></a>mmu_tlb | D10_dir、D12_sparse、D2_instr、D3_fmt、D5_pattern、D6_align、D7_hint、D8_resid、D9_conc、bw_gbps、conflict、latency_cyc、occupancy_pct、sass、sector_util_pct、txn_bytes 均为 null | 适用于在本页回引此行的 1 个具体工况；其余测量按各工况的原键和计时窗读取。 |
