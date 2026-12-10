# 从一条瓶颈标签选下一次 NCU 采集

原分类器在 34 份 B300 报告中只拿到 24 个所需输入中的 5 项。实际 6 个 A-high 都是只测一或两个 SM 的 UMMA；3 个 K-medium 是寄存器数很高的函数，其余 25 份没有输出标签。先核字段是否存在，再检查分类器用了什么默认值。F 的 tensor 输入缺失时仍可报 high，补一个恰为阈值的控制即可改变结果；H 的 short scoreboard 提示还需 shared bank 的独立证据。阈值是这版程序的行为，不能当成硬件定律。

| 分支 | 本版 CPU 分类谓词 | 这项还能怎样解释 | 最小下一步 |
|---|---|---|---|
| <a id="rule-a-1"></a>A high | `waves is not None and waves < 0.5` | 网格填充低；短 probe 有意只激活少数 SM | 查 grid、cluster、SM 数和目的，拆分同工况普通 kernel vs 单 SM 探针 |
| <a id="rule-a-2"></a>A medium | `else(waves is not None and waves < 0.5) AND grid is not None and sm_count is not None and (grid < sm_count)` | block 总数小于 SM；cluster 配对及 block 驻留限制亦改变分布 | 同 grid 核 launch 的 waves/SM 与设备可见 SM |
| <a id="rule-b-3"></a>B medium | `waves is not None and waves > 1.0 AND tail_idle > 0.15` | 假定各波 CTA 等长，按向上取整波数计算均匀容量的空槽份额；不测真实末波时长 | 先核 CTA 加载不均/输入长度；必要时只收相同输入的分时轴 |
| <a id="rule-c-4"></a>C high | `sectors is not None and requests is not None and (requests > 0) AND ratio > 5` | LSU global load 平均 6 sectors/request；宽向量、warp 活跃 lane、地址步长、对齐均可改变比值 | 同一 PC/源访问核每线程字节和活跃 lane，再查 sector 分布 |
| <a id="rule-d-5"></a>D medium | `st_bytes_ratio is not None and st_bytes_ratio < 16` | global store 的有效字节/sector 小；掩码尾块或窄标量写入也会降低 | 按同形状、宽度和活跃掩码比较 store sector 和字节 |
| <a id="rule-e-6"></a>E high | `long_sb is not None and long_sb > 3 AND dram_rd_pct is not None and dram_rd_pct < 10` | L1TEX 依赖等待相对 issue 明显；DRAM 读占持续峰值低，亦可能有写或 L2 依赖 | 先查同层读写和 eligible/issue，再决定需要的 PC 样本 |
| <a id="rule-e-7"></a>E medium | `long_sb is not None and long_sb > 3 AND else(dram_rd_pct is not None and dram_rd_pct < 10)` | 仅有 long scoreboard，DRAM 缺失仍能报 medium | 先补 DRAM 读写及实际时长；依赖类型留待实证 |
| <a id="rule-f-8"></a>F high | `fma_pct is not None and fma_pct > 50 and (tc_pct is None or tc_pct < 1)` | FMA 指标按 active，tensor 指标按 elapsed；FMA 高且 tensor 缺值也触发 | 先查目标卡支持的 tensor 路径实际计数、精度和对应代码 |
| <a id="rule-g-9"></a>G low | `atom + red > 0 and lg_throttle is not None and (lg_throttle > 1.0)` | 有 atomic sector 与 LG throttle；不同地址的原子也可同现，未证同址竞争 | 确认地址分布/聚合，再做相同原子数但不同碰撞率的对照 |
| <a id="rule-h-10"></a>H low | `short_sb is not None and short_sb > 2` | short scoreboard 表征短依赖，shared bank conflict、其他 MIO 依赖均可能 | 只补同路径的 shared load/store bank-conflict 或 actual 与 ideal wavefront，再核源/PC |
| <a id="rule-i-11"></a>I medium | `barrier is not None and barrier > 2` | barrier 等待可能源自抵达不齐，包括工作分配、前置访存、分支 | 核 warp 角色与屏障位置，若 issue 低再采该 PC 的 stall |
| <a id="rule-j-12"></a>J medium | `theoretical_occ is not None and achieved_occ is not None and (theoretical_occ > 50) and (achieved_occ < theoretical_occ * 0.5)` | 实际 occupancy 低于理论上限一半；尾部、短 grid、调度与资源配置均需分清 | 看 waves 和 active/elapsed，改变瓶颈资源前先核 limiter |
| <a id="rule-k-13"></a>K high | `local_ld > 0 or local_st > 0` | 真实执行 local load；局部数组/寻址也用 local，不能证明寄存器 spill | 核同构建 ptxas spill/stack、LDL/STL 源位置与该 launch 动态计数 |
| <a id="rule-k-14"></a>K medium | `else(local_ld > 0 or local_st > 0) AND regs is not None and regs > 128` | 仅凭寄存器数超过启发式阈值也触发，local 指令缺失默认 0 | 先查动态 local load/store 与同目标编译资源报告 |
| <a id="rule-l-15"></a>L medium | `fp64 is not None and fp64 > 1.0` | 激活 FP64 管线；分类实现未阅读预期 dtype，可能为明确要求的双精度 | 核数据合同、转换及相应 SASS 操作 |
| <a id="rule-m-16"></a>M medium | `long_sb is not None and long_sb > 2 and (dram_rd_pct is not None) and (dram_rd_pct > 30)` | 长依赖与 DRAM 读率共现；同一汇总不能给出计算与搬运的时间重叠 | 先核 eligible/issue 与 DRAM 读/写，仍需时间重叠才采分时轴 |
| <a id="rule-n-17"></a>N medium | `active_per_warp is not None and active_per_warp < 24` | 每条 warp 指令平均活跃线程不足 24；尾块掩码、边界、分支均可造成 | 核维度、predication 及源处分支，必要时改变对齐整除性对照 |
| <a id="rule-mem-18"></a>_mem medium | `sm_throughput is not None and mem_throughput is not None and (mem_throughput > sm_throughput * 1.5) and (mem_throughput > 30) AND not already_has_mem` | memory 综合吞吐超过独立阈值；构成项可能是 L2、L1 或其他内存路径 | 看具体 breakdown 与同窗 DRAM 实际字节；已匹配 memory 类别会压抑这个 fallback |

原脚本 `e09aea9a:src/aka/execution/profiling/nvidia/ncu_classification.py`。可用 rows 内的每条谓词构造恰低于、等于阈值和缺键三个输入；再回原 rep 确认对应 metric 实际存在。

[返回从一条瓶颈标签选下一次 NCU 采集专题](b300-bf16-gemm.md#classifier) · [GPU Wiki 目录](../../../../README.md)
