# 从分类器的 18 条分支识别误报与缺计数

标签描述解析后的输入。先列实际采到的键和单位，再读触发阈值。原源预设的默认值也能参与判断；下列成对的正例与控制是 CPU 合成输入。

<a id="rule-a-1"></a>

### A · high

网格填充低；短 probe 有意只激活少数 SM。查 grid、cluster、SM 数和目的，拆分同工况普通 kernel vs 单 SM 探针。

触发条件为 `waves is not None and waves < 0.5`。输入：waves=launch__waves_per_multiprocessor [缺值 None]。

测试 `{'waves': 0.49}` 触发，控制 `{'waves': 0.5}` 不触发。Moral 的 34 份原报告中各输入的覆盖为 launch__waves_per_multiprocessor=34/34。固定 AKA 根 `e09aea9a` 的分类器第 49–51 行。

<a id="rule-a-2"></a>

### A · medium

block 总数小于 SM；cluster 配对及 block 驻留限制亦改变分布。同 grid 核 launch 的 waves/SM 与设备可见 SM。

触发条件为 `else(waves is not None and waves < 0.5) AND grid is not None and sm_count is not None and (grid < sm_count)`。输入：waves=launch__waves_per_multiprocessor [缺值 None]; grid=launch__grid_size [缺值 None]; sm_count=device__attribute_multiprocessor_count [缺值 None]。

测试 `{'grid': 147, 'sm_count': 148}` 触发，控制 `{'grid': 148, 'sm_count': 148}` 不触发。Moral 的 34 份原报告中各输入的覆盖为 launch__waves_per_multiprocessor=34/34 &#124; launch__grid_size=34/34 &#124; device__attribute_multiprocessor_count=34/34。固定 AKA 根 `e09aea9a` 的分类器第 53–55 行。

<a id="rule-b-3"></a>

### B · medium

假定各波 CTA 等长，按向上取整波数计算均匀容量的空槽份额；不测真实末波时长。先核 CTA 加载不均/输入长度；必要时只收相同输入的分时轴。

触发条件为 `waves is not None and waves > 1.0 AND tail_idle > 0.15`。tail_idle=(full_waves - waves) / full_waves。输入：waves=launch__waves_per_multiprocessor [缺值 None]。

测试 `{'waves': 1.6}` 触发，控制 `{'waves': 2}` 不触发。Moral 的 34 份原报告中各输入的覆盖为 launch__waves_per_multiprocessor=34/34。固定 AKA 根 `e09aea9a` 的分类器第 69–78 行。

<a id="rule-c-4"></a>

### C · high

LSU global load 平均 6 sectors/request；宽向量、warp 活跃 lane、地址步长、对齐均可改变比值。同一 PC/源访问核每线程字节和活跃 lane，再查 sector 分布。

触发条件为 `sectors is not None and requests is not None and (requests > 0) AND ratio > 5`。ratio=sectors / requests。输入：sectors=l1tex__t_sectors_pipe_lsu_mem_global_op_ld.sum [缺值 None]; requests=l1tex__t_requests_pipe_lsu_mem_global_op_ld.sum [缺值 None]。

测试 `{'sectors': 24, 'requests': 4}` 触发，控制 `{'sectors': 24, 'requests': 0}` 不触发。Moral 的 34 份原报告中各输入的覆盖为 l1tex__t_sectors_pipe_lsu_mem_global_op_ld.sum=0/34 &#124; l1tex__t_requests_pipe_lsu_mem_global_op_ld.sum=0/34。固定 AKA 根 `e09aea9a` 的分类器第 86–88 行。

<a id="rule-d-5"></a>

### D · medium

global store 的有效字节/sector 小；掩码尾块或窄标量写入也会降低。按同形状、宽度和活跃掩码比较 store sector 和字节。

触发条件为 `st_bytes_ratio is not None and st_bytes_ratio < 16`。输入：st_bytes_ratio=smsp__sass_average_data_bytes_per_sector_mem_global_op_st.ratio [缺值 None]。

测试 `{'st_bytes_ratio': 15}` 触发，控制 `{'st_bytes_ratio': 16}` 不触发。Moral 的 34 份原报告中各输入的覆盖为 smsp__sass_average_data_bytes_per_sector_mem_global_op_st.ratio=0/34。固定 AKA 根 `e09aea9a` 的分类器第 95–102 行。

<a id="rule-e-6"></a>

### E · high

L1TEX 依赖等待相对 issue 明显；DRAM 读占持续峰值低，亦可能有写或 L2 依赖。先查同层读写和 eligible/issue，再决定需要的 PC 样本。

触发条件为 `long_sb is not None and long_sb > 3 AND dram_rd_pct is not None and dram_rd_pct < 10`。输入：long_sb=smsp__average_warps_issue_stalled_long_scoreboard_per_issue_active.ratio [缺值 None]; dram_rd_pct=dram__bytes_read.sum.pct_of_peak_sustained_elapsed [缺值 None]。

测试 `{'long_sb': 4, 'dram_rd_pct': 9}` 触发，控制 `{'long_sb': 3, 'dram_rd_pct': 9}` 不触发。Moral 的 34 份原报告中各输入的覆盖为 smsp__average_warps_issue_stalled_long_scoreboard_per_issue_active.ratio=0/34 &#124; dram__bytes_read.sum.pct_of_peak_sustained_elapsed=0/34。固定 AKA 根 `e09aea9a` 的分类器第 111–119 行。

<a id="rule-e-7"></a>

### E · medium

仅有 long scoreboard，DRAM 缺失仍能报 medium。先补 DRAM 读写及实际时长；依赖类型留待实证。

触发条件为 `long_sb is not None and long_sb > 3 AND else(dram_rd_pct is not None and dram_rd_pct < 10)`。输入：long_sb=smsp__average_warps_issue_stalled_long_scoreboard_per_issue_active.ratio [缺值 None]; dram_rd_pct=dram__bytes_read.sum.pct_of_peak_sustained_elapsed [缺值 None]。

测试 `{'long_sb': 4}` 触发，控制 `{'long_sb': 3}` 不触发。Moral 的 34 份原报告中各输入的覆盖为 smsp__average_warps_issue_stalled_long_scoreboard_per_issue_active.ratio=0/34 &#124; dram__bytes_read.sum.pct_of_peak_sustained_elapsed=0/34。固定 AKA 根 `e09aea9a` 的分类器第 121–123 行。

<a id="rule-f-8"></a>

### F · high

FMA 指标按 active，tensor 指标按 elapsed；FMA 高且 tensor 缺值也触发。先查目标卡支持的 tensor 路径实际计数、精度和对应代码。

触发条件为 `fma_pct is not None and fma_pct > 50 and (tc_pct is None or tc_pct < 1)`。输入：fma_pct=sm__inst_executed_pipe_fma.avg.pct_of_peak_sustained_active [缺值 None]; tc_pct=sm__pipe_tensor_cycles_active.avg.pct_of_peak_sustained_elapsed [缺值 None]。

测试 `{'fma_pct': 51}` 触发，控制 `{'fma_pct': 51, 'tc_pct': 1}` 不触发。Moral 的 34 份原报告中各输入的覆盖为 sm__inst_executed_pipe_fma.avg.pct_of_peak_sustained_active=0/34 &#124; sm__pipe_tensor_cycles_active.avg.pct_of_peak_sustained_elapsed=0/34。固定 AKA 根 `e09aea9a` 的分类器第 129–136 行。

<a id="rule-g-9"></a>

### G · low

有 atomic sector 与 LG throttle；不同地址的原子也可同现，未证同址竞争。确认地址分布/聚合，再做相同原子数但不同碰撞率的对照。

触发条件为 `atom + red > 0 and lg_throttle is not None and (lg_throttle > 1.0)`。输入：atom=l1tex__t_sectors_pipe_lsu_mem_global_op_atom.sum [缺值 0]; red=l1tex__t_sectors_pipe_lsu_mem_global_op_red.sum [缺值 0]; lg_throttle=smsp__average_warps_issue_stalled_lg_throttle_per_issue_active.ratio [缺值 None]。

测试 `{'atom': 3, 'lg_throttle': 1.1}` 触发，控制 `{'lg_throttle': 1.1}` 不触发。Moral 的 34 份原报告中各输入的覆盖为 l1tex__t_sectors_pipe_lsu_mem_global_op_atom.sum=0/34 &#124; l1tex__t_sectors_pipe_lsu_mem_global_op_red.sum=0/34 &#124; smsp__average_warps_issue_stalled_lg_throttle_per_issue_active.ratio=0/34。固定 AKA 根 `e09aea9a` 的分类器第 150–158 行。

<a id="rule-h-10"></a>

### H · low

short scoreboard 表征短依赖，shared bank conflict、其他 MIO 依赖均可能。只补同路径的 shared load/store bank-conflict 或 actual 与 ideal wavefront，再核源/PC。

触发条件为 `short_sb is not None and short_sb > 2`。输入：short_sb=smsp__average_warps_issue_stalled_short_scoreboard_per_issue_active.ratio [缺值 None]。

测试 `{'short_sb': 2.1}` 触发，控制 `{'short_sb': 2}` 不触发。Moral 的 34 份原报告中各输入的覆盖为 smsp__average_warps_issue_stalled_short_scoreboard_per_issue_active.ratio=0/34。固定 AKA 根 `e09aea9a` 的分类器第 168–176 行。

<a id="rule-i-11"></a>

### I · medium

barrier 等待可能源自抵达不齐，包括工作分配、前置访存、分支。核 warp 角色与屏障位置，若 issue 低再采该 PC 的 stall。

触发条件为 `barrier is not None and barrier > 2`。输入：barrier=smsp__average_warps_issue_stalled_barrier_per_issue_active.ratio [缺值 None]。

测试 `{'barrier': 2.1}` 触发，控制 `{'barrier': 2}` 不触发。Moral 的 34 份原报告中各输入的覆盖为 smsp__average_warps_issue_stalled_barrier_per_issue_active.ratio=0/34。固定 AKA 根 `e09aea9a` 的分类器第 181–181 行。

<a id="rule-j-12"></a>

### J · medium

实际 occupancy 低于理论上限一半；尾部、短 grid、调度与资源配置均需分清。看 waves 和 active/elapsed，改变瓶颈资源前先核 limiter。

触发条件为 `theoretical_occ is not None and achieved_occ is not None and (theoretical_occ > 50) and (achieved_occ < theoretical_occ * 0.5)`。输入：theoretical_occ=sm__maximum_warps_per_active_cycle_pct [缺值 None]; achieved_occ=sm__warps_active.avg.pct_of_peak_sustained_active [缺值 None]。

测试 `{'theoretical_occ': 80, 'achieved_occ': 39}` 触发，控制 `{'theoretical_occ': 80, 'achieved_occ': 40}` 不触发。Moral 的 34 份原报告中各输入的覆盖为 sm__maximum_warps_per_active_cycle_pct=34/34 &#124; sm__warps_active.avg.pct_of_peak_sustained_active=0/34。固定 AKA 根 `e09aea9a` 的分类器第 192–200 行。

<a id="rule-k-13"></a>

### K · high

真实执行 local load；局部数组/寻址也用 local，不能证明寄存器 spill。核同构建 ptxas spill/stack、LDL/STL 源位置与该 launch 动态计数。

触发条件为 `local_ld > 0 or local_st > 0`。输入：local_ld=smsp__sass_inst_executed_op_local_ld.sum [缺值 0]; local_st=smsp__sass_inst_executed_op_local_st.sum [缺值 0]。

测试 `{'local_ld': 1}` 触发，控制 `{'local_ld': 0}` 不触发。Moral 的 34 份原报告中各输入的覆盖为 smsp__sass_inst_executed_op_local_ld.sum=0/34 &#124; smsp__sass_inst_executed_op_local_st.sum=0/34。固定 AKA 根 `e09aea9a` 的分类器第 207–215 行。

<a id="rule-k-14"></a>

### K · medium

仅凭寄存器数超过启发式阈值也触发，local 指令缺失默认 0。先查动态 local load/store 与同目标编译资源报告。

触发条件为 `else(local_ld > 0 or local_st > 0) AND regs is not None and regs > 128`。输入：local_ld=smsp__sass_inst_executed_op_local_ld.sum [缺值 0]; local_st=smsp__sass_inst_executed_op_local_st.sum [缺值 0]; regs=launch__registers_per_thread [缺值 None]。

测试 `{'regs': 129}` 触发，控制 `{'regs': 128}` 不触发。Moral 的 34 份原报告中各输入的覆盖为 smsp__sass_inst_executed_op_local_ld.sum=0/34 &#124; smsp__sass_inst_executed_op_local_st.sum=0/34 &#124; launch__registers_per_thread=34/34。固定 AKA 根 `e09aea9a` 的分类器第 217–219 行。

<a id="rule-l-15"></a>

### L · medium

激活 FP64 管线；分类实现未阅读预期 dtype，可能为明确要求的双精度。核数据合同、转换及相应 SASS 操作。

触发条件为 `fp64 is not None and fp64 > 1.0`。输入：fp64=sm__pipe_fp64_cycles_active.avg.pct_of_peak_sustained_active [缺值 None]。

测试 `{'fp64': 1.1}` 触发，控制 `{'fp64': 1}` 不触发。Moral 的 34 份原报告中各输入的覆盖为 sm__pipe_fp64_cycles_active.avg.pct_of_peak_sustained_active=0/34。固定 AKA 根 `e09aea9a` 的分类器第 228–235 行。

<a id="rule-m-16"></a>

### M · medium

长依赖与 DRAM 读率共现；同一汇总不能给出计算与搬运的时间重叠。先核 eligible/issue 与 DRAM 读/写，仍需时间重叠才采分时轴。

触发条件为 `long_sb is not None and long_sb > 2 and (dram_rd_pct is not None) and (dram_rd_pct > 30)`。输入：long_sb=smsp__average_warps_issue_stalled_long_scoreboard_per_issue_active.ratio [缺值 None]; dram_rd_pct=dram__bytes_read.sum.pct_of_peak_sustained_elapsed [缺值 None]。

测试 `{'long_sb': 2.5, 'dram_rd_pct': 31}` 触发，控制 `{'long_sb': 2.5, 'dram_rd_pct': 30}` 不触发。Moral 的 34 份原报告中各输入的覆盖为 smsp__average_warps_issue_stalled_long_scoreboard_per_issue_active.ratio=0/34 &#124; dram__bytes_read.sum.pct_of_peak_sustained_elapsed=0/34。固定 AKA 根 `e09aea9a` 的分类器第 241–249 行。

<a id="rule-n-17"></a>

### N · medium

每条 warp 指令平均活跃线程不足 24；尾块掩码、边界、分支均可造成。核维度、predication 及源处分支，必要时改变对齐整除性对照。

触发条件为 `active_per_warp is not None and active_per_warp < 24`。输入：active_per_warp=smsp__thread_inst_executed_per_inst_executed.ratio [缺值 None]。

测试 `{'active_per_warp': 23}` 触发，控制 `{'active_per_warp': 24}` 不触发。Moral 的 34 份原报告中各输入的覆盖为 smsp__thread_inst_executed_per_inst_executed.ratio=0/34。固定 AKA 根 `e09aea9a` 的分类器第 259–267 行。

<a id="rule-mem-18"></a>

### _mem · medium

memory 综合吞吐超过独立阈值；构成项可能是 L2、L1 或其他内存路径。看具体 breakdown 与同窗 DRAM 实际字节；已匹配 memory 类别会压抑这个 fallback。

触发条件为 `sm_throughput is not None and mem_throughput is not None and (mem_throughput > sm_throughput * 1.5) and (mem_throughput > 30) AND not already_has_mem`。already_has_mem=any((PATTERNS[f[0]][2] == 'memory-bound' for f in findings))。输入：sm_throughput=sm__throughput.avg.pct_of_peak_sustained_elapsed [缺值 None]; mem_throughput=gpu__compute_memory_throughput.avg.pct_of_peak_sustained_elapsed [缺值 None]。

测试 `{'sm_throughput': 20, 'mem_throughput': 31}` 触发，控制 `{'sm_throughput': 20, 'mem_throughput': 30}` 不触发。Moral 的 34 份原报告中各输入的覆盖为 sm__throughput.avg.pct_of_peak_sustained_elapsed=0/34 &#124; gpu__compute_memory_throughput.avg.pct_of_peak_sustained_elapsed=0/34。固定 AKA 根 `e09aea9a` 的分类器第 282–289 行。

[返回从分类器的 18 条分支识别误报与缺计数专题](b300-bf16-gemm.md#classifier) · [GPU Wiki 目录](../../../../README.md)
