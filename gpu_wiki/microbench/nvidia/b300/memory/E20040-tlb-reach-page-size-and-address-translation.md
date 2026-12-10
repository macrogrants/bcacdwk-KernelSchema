# E20040 TLB reach 与页表

每页放一个节点的 2 MiB 页链在约 3–4 GB 工作集出现转换拐点。该布局约束数据驻留和页数，单凭这一变化不能确定各级 TLB 的表项数、相联度或层数。

**什么工作集显示页转换拐点，能否据此判定表项数？**

<a id="pointer-line-page-bytes"></a>

## 同一条翻页指针链有三个不同的字节分子

B300 单线程、每页一个 8 B 指针、页长 2097152 B，以随机单环逐次加载。4096 页这个点给出访问跨度 8192 MiB，按每页一条 128 B 缓存线计的触及数据为 512 KiB，链上 4096 个指针本身合计只有 32 KiB。设备读数为 288.51 cyc/hop，每跳换一页；数据可驻留 L1/L2，地址转换工作集却有 4096 页。这项读数衡量带地址转换的依赖加载，不能用 8 GiB 除以遍历时长当作实际 DRAM 吞吐。

<a id="translation"></a>

## MMU、TLB 转换与 reach 边界

| 具名元件 | 原说明的技术结论与限制 |
| --- | --- |
| mmu | 地址转换由 MMU/TLB 模型承担，普通 load 与 TMA 的虚址行为应按各自访问模式量。 |
| mmu | — |
| tlb | 普通地址和 TMA 地址均涉及翻译。 前代 A100 的 14 组及约 2 GB 线索不直接填入 B300 容量。 |

| 物理量或条件 | 值、单位与证据等级 | 条件与时间窗 |
| --- | --- | --- |
| GPU / l2 residency controller / persistent pinning api | cudaAccessPolicyWindow 实测 | — |
| GPU / mmu / page size probed | 2MB 据规格推导 | — |
| GPU / mmu / tlb pagewalk penalty cycles at 16gb | 54 cyc 实测 | — |
| GPU / mmu / tlb pressure onset pages | 512 pages 实测 | 使用 2 MB 页，作者观察到约 512–1,024 页起延迟逐渐上升，估计可覆盖约 1–2 GB |
| GPU / mmu / tlb sharp cliff within 16gb | False 实测 | dimensions=[2MB] |
| GPU / mmu / tlb / pagewalk penalty cycles at 16gb | 54 cyc 实测 | — |
| GPU / mmu / tlb / post cliff throughput gbps | 无单标量，缺实测 | — |
| GPU / mmu / tlb / pressure onset pages | 512 pages 实测 | — |
| GPU / mmu / tlb / reach no sharp cliff gb | 16 GB 实测 | dimensions=[2MB] |
| GPU / mmu / tlb / stable throughput gbps | 无单标量，缺实测 | — |

| 失败原因、输入与证据边界 |
| --- |
| 接口只显出 2MB 页下约 3–4GB 的 reach 拐点，表项数、层数和相联度不可直接读，D1_pair=TLB structure，D4_shape=quantity=L1/L2-TLB entry counts, associativity, #levels，D11_unit=MMU，负对照 |

| 操作或负载 | 可用条件或失败原因 |
| --- | --- |
| memory | 每页访问一个节点，可看随页数增长的附加时延，无法直接求硬件 TLB 的表项数和相联度。 |

<a id="mmu-tlb-conditions"></a>

## mmu tlb · 测量与输入条件

使用页数与工作集相配的指针链调查 TLB 压力。 延迟台阶并不能单独确定页表层数或 TLB 容量。

共同输入：page_gpu=GPU2。

固定条件：工况未给具体计时边界。

**历史微测，执行状态、拟合量与计数随各工况列示**

| 操作、路径与输入条件 | 实测、拟合或缺项（随量标单位） | 执行资源、计数及静态 SASS |
| --- | --- | --- |
| ld.global (LDG, void** chase, zero addr-arith) · ["LDC","LDCU.64","LD.E.64","LDC.64"] · DRAM→reg (pointer-chase, 1 node/page) / data L1/L2-resident，PTEs = nPages / load / default，实测，接近平稳吞吐 · issuer=1 thread (latency)，nPages=16384，pageBytes=2097152，footprintMB=32768.0，touchedDataKB=2048.0，page_size=2MB，格式=ptr(8B)，访问模式=random single-cycle pointer-chase, 1 hop = 1 new page (stride=2MB)，对齐=8B，执行单元=LSU+MMU，稀疏性=dense | 返回延迟=288.7 cyc | cyc_per_hop=288.70 cyc/hop |
| ld.global (LDG, void** chase, zero addr-arith) · ["LDC","LDCU.64","LD.E.64","LDC.64"] · DRAM→reg (pointer-chase, 1 node/page) / data L1/L2-resident，PTEs = nPages / load / default，实测 · issuer=1 thread (latency)，nPages=8，pageBytes=2097152，footprintMB=16.0，touchedDataKB=1.0，page_size=2MB，格式=ptr(8B)，访问模式=random single-cycle pointer-chase, 1 hop = 1 new page (stride=2MB)，对齐=8B，执行单元=LSU+MMU，稀疏性=dense | 返回延迟=32.0 cyc | cyc_per_hop=32.00 cyc/hop |
| ld.global (LDG, void** chase, zero addr-arith) · ["LDC","LDCU.64","LD.E.64","LDC.64"] · DRAM→reg (pointer-chase, 1 node/page) / data L1/L2-resident，PTEs = nPages / load / default，实测 · issuer=1 thread (latency)，nPages=2048，pageBytes=2097152，footprintMB=4096.0，touchedDataKB=256.0，page_size=2MB，格式=ptr(8B)，访问模式=random single-cycle pointer-chase, 1 hop = 1 new page (stride=2MB)，对齐=8B，执行单元=LSU+MMU，稀疏性=dense | 返回延迟=208.92 cyc | cyc_per_hop=208.92 cyc/hop |
| ld.global (LDG, void** chase, zero addr-arith) · ["LDC","LDCU.64","LD.E.64","LDC.64"] · DRAM→reg (pointer-chase, 1 node/page) / data L1/L2-resident，PTEs = nPages / load / default，实测 · issuer=1 thread (latency)，nPages=128，pageBytes=2097152，footprintMB=256.0，touchedDataKB=16.0，page_size=2MB，格式=ptr(8B)，访问模式=random single-cycle pointer-chase, 1 hop = 1 new page (stride=2MB)，对齐=8B，执行单元=LSU+MMU，稀疏性=dense | 返回延迟=32.03 cyc | cyc_per_hop=32.03 cyc/hop |
| ld.global (LDG, void** chase, zero addr-arith) · ["LDC","LDCU.64","LD.E.64","LDC.64"] · DRAM→reg (pointer-chase, 1 node/page) / data L1/L2-resident，PTEs = nPages / load / default，实测 · issuer=1 thread (latency)，nPages=1536，pageBytes=2097152，footprintMB=3072.0，touchedDataKB=192.0，page_size=2MB，格式=ptr(8B)，访问模式=random single-cycle pointer-chase, 1 hop = 1 new page (stride=2MB)，对齐=8B，执行单元=LSU+MMU，稀疏性=dense | 返回延迟=32.38 cyc | cyc_per_hop=32.38 cyc/hop |
| ld.global (LDG, void** chase, zero addr-arith) · ["LDC","LDCU.64","LD.E.64","LDC.64"] · DRAM→reg (pointer-chase, 1 node/page) / data L1/L2-resident，PTEs = nPages / load / default，实测 · issuer=1 thread (latency)，nPages=768，pageBytes=2097152，footprintMB=1536.0，touchedDataKB=96.0，page_size=2MB，格式=ptr(8B)，访问模式=random single-cycle pointer-chase, 1 hop = 1 new page (stride=2MB)，对齐=8B，执行单元=LSU+MMU，稀疏性=dense | 返回延迟=32.19 cyc | cyc_per_hop=32.19 cyc/hop |
| mmu_tlb · TLB structure，阻塞或无有效目标数，接口不能直接读出几何信息 · 受阻，指针链在若干工作集的 aggregate 时延不能独立证明 TLB 容量或页表 walker，工况分页轴独立留证。 无本组同操作 探针 W01–03 · quantity=L1/L2-TLB entry counts, associativity, #levels，执行单元=MMU | 仅有执行状态或计数，未给该性能量 | — |
| ld.global (LDG, void** chase, zero addr-arith) · ["LDC","LDCU.64","LD.E.64","LDC.64"] · DRAM→reg (pointer-chase, 1 node/page) / data L1/L2-resident，PTEs = nPages / load / default，实测 · issuer=1 thread (latency)，nPages=1024，pageBytes=2097152，footprintMB=2048.0，touchedDataKB=128.0，page_size=2MB，格式=ptr(8B)，访问模式=random single-cycle pointer-chase, 1 hop = 1 new page (stride=2MB)，对齐=8B，执行单元=LSU+MMU，稀疏性=dense | 返回延迟=32.25 cyc | cyc_per_hop=32.25 cyc/hop |
| ld.global (LDG, void** chase, zero addr-arith) · ["LDC","LDCU.64","LD.E.64","LDC.64"] · DRAM→reg (pointer-chase, 1 node/page) / data L1/L2-resident，PTEs = nPages / load / default，实测 · issuer=1 thread (latency)，nPages=512，pageBytes=2097152，footprintMB=1024.0，touchedDataKB=64.0，page_size=2MB，格式=ptr(8B)，访问模式=random single-cycle pointer-chase, 1 hop = 1 new page (stride=2MB)，对齐=8B，执行单元=LSU+MMU，稀疏性=dense | 返回延迟=32.12 cyc | cyc_per_hop=32.12 cyc/hop |
| ld.global (LDG, void** chase, zero addr-arith) · ["LDC","LDCU.64","LD.E.64","LDC.64"] · DRAM→reg (pointer-chase, 1 node/page) / data L1/L2-resident，PTEs = nPages / load / default，实测，接近平稳吞吐 · issuer=1 thread (latency)，nPages=8192，pageBytes=2097152，footprintMB=16384.0，touchedDataKB=1024.0，page_size=2MB，格式=ptr(8B)，访问模式=random single-cycle pointer-chase, 1 hop = 1 new page (stride=2MB)，对齐=8B，执行单元=LSU+MMU，稀疏性=dense | 返回延迟=288.69 cyc | cyc_per_hop=288.69 cyc/hop |
| ld.global (LDG, void** chase, zero addr-arith) · ["LDC","LDCU.64","LD.E.64","LDC.64"] · DRAM→reg (pointer-chase, 1 node/page) / data L1/L2-resident，PTEs = nPages / load / default，实测，接近平稳吞吐 · issuer=1 thread (latency)，nPages=4096，pageBytes=2097152，footprintMB=8192.0，touchedDataKB=512.0，page_size=2MB，格式=ptr(8B)，访问模式=random single-cycle pointer-chase, 1 hop = 1 new page (stride=2MB)，对齐=8B，执行单元=LSU+MMU，稀疏性=dense | 返回延迟=288.51 cyc | cyc_per_hop=288.51 cyc/hop |

状态：核验。

<a id="mmu-tlb-missing-fields"></a>

## mmu tlb · 缺测字段及工况数

| 操作 | 未单列的物理量 | 对应工况数 |
| --- | --- | --- |
| ld.global (LDG, void** chase, zero addr-arith) | bw_gbps、conflict、occupancy_pct、sector_util_pct、txn_bytes 为 null | 10 |
| mmu_tlb | D10_dir、D12_sparse、D2_instr、D3_fmt、D5_pattern、D6_align、D7_hint、D8_resid、D9_conc、bw_gbps、conflict、latency_cyc、occupancy_pct、sass、sector_util_pct、txn_bytes 为 null | 1 |

## 相关实验与规格

[B300 的硬件规格与适用条件](../../../../hardware/nvidia/E10001-b300-hardware-specifications.md)
