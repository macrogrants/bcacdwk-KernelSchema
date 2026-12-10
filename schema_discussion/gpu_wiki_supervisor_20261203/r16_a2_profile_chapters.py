from r16_a2_core import *
P='profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-capture-and-replay.md'
HP='profile/nsight-compute/nvidia-sm90/2025.1.1.0/h100-pcie-throughput.md'
def main():
    old=list(rows('r16_scope_max2_old_tasks.tsv.gz'));profiles=list(rows('r16_a2_profile_material.tsv.gz'));o=[];rr=[];a=[]
    def add(name,pg,parts):
        p=next(r['path'] for r in rows('r16_scope_arbiter_old_446.tsv') if r['path'].endswith('/'+name));b,src=original('@old',OLD,p);maps=[]
        for lo,hi,key,title,body in parts:
            hi=min(hi,len(src));ad=wiki_section(pg,key,title,body+' [旧章原例]('+ref('@old',OLD,p,lo,hi)+')');maps.append((lo,hi,ad,title))
        for r in old:
            if r['path']!=p:continue
            lo,hi=int(r['start']),int(r['end']);hits=[u for u in maps if u[0]<=lo and hi<=u[1]]
            if not hits:continue
            st=ROLE if ('原图' in r['input_shape'] or src[lo-1].strip().endswith(':') and hi==lo and len(src[lo-1].split())<7 or all(x.strip().startswith(('- [','[http','[NCU')) for x in src[lo-1:hi])) else READ
            u=hits[0];o.append((r['r13_id'],p,b,lo,hi,r['source_sha256'],st,u[2],u[3],ref('@old',OLD,p,lo,hi)))
        for r in profiles:
            if r['path']!=p:continue
            lo,hi=int(r['first']),int(r['last']);hits=[u for u in maps if u[0]<=hi and u[1]>=lo]
            if not hits:continue
            ref_only=all(x.strip().startswith(('- [','[http','[NCU','#','- `kernel_opt_')) for x in src[lo-1:hi] if x.strip())
            rr.append((r['table'],r['physical'],r['old_id'],p,b,lo,hi,r['sha256'],ROLE if ref_only else READ,' | '.join(u[2] for u in hits),'该选择器只表示工具方法/原作者记录，原独立区间按相同量与版本回证。'))
    add('ncu-measurement-discipline.md',P,[
      (1,76,'b200-ncu-vs-wall','NCU 的单 launch 时长怎样与独立计时配对？','旧案例为 B200、CUDA 13.2、Triton 3.6、cutlass-dsl 4.3.4。作者观察某 Triton 前向在 NCU 为 11.58 µs、独立 harness 约 1.5 µs，CuTe reduce 为 13.15 对约 0.9 µs。二者的比值不同，不能按旧文概述的约 5–20 倍作通用校正。原报告的 Duration 仍是该采集条件下该 action 的指标；记录 replay、cache、时钟和调用边界，用同输入的独立事件/graph 测实际优化效应。staging 可能增加 shared 往返和 barrier，即使 occupancy 上升也未必缩短时间。多个逻辑任务合成一个 CTA 可摊销搬运，但总 CTA 不足一波时又会暴露尾部。'),
      (77,130,'b200-timing-repeat','比较小于噪声的改动时怎样报告方差？','固定 GPU、时钟、shape、batch 及后台负载，同进程交错跑 A/B，再用未经修改的 A/A 重复测噪声基线；按受改动和未改动的 workload 分层报告，单次有标签运行的 shape 不能与来自另一组方差测量的 shape 直接拼接。旧作者在共享 VM 对同一代码见 0.33 与 4.0 ms，并把约 15%、三种以内 shape、2–3 倍方差等作为本项目的经验。把样本数、统计量和量纲写明，低于实测噪声且缺少与机制一致的计数时保持未决。'),
      (131,211,'b200-graph-missing-action','graph replay 没有匹配 action 时，怎样区分过滤与漏捕获？','先在相同输入取消 kernel/NVTX 过滤并限制少量 launch，判断是正则/范围不匹配还是根本没有目标 action。原工件若捕获 CUDA graph，可在只采集路径关闭 graph，独立计时仍使用生产路径。怀疑陈旧输出导致假通过时，在固定地址改输入、重放后核完整数值；另用已知应更新的位置设置 sentinel 或用预期非零的输出作对照。清零不适用于正确答案本来就是零的 case，且错误的当前 stream、FFI 绑定和未参与 replay 的副作用要分别核查。'),
      (212,264,'b200-host-overhead','很短的算子应如何区分宿主提交和设备工作？','旧 harness 对某路径曾见约 80 µs 的调用下限。动态尺寸、读回设备标量、to host 或同步会影响宿主 wall；先固定地址和 shape，分别核事件 GPU 窗与含分配/调度/同步的 API 窗。图回放适合固定 work，只能在 sentinel 与完整输出通过后用于对比。PDL 是否有用应比较同实际流、相同依赖的 enable/disable，不能由工具是否附着决定。')])
    add('ncu-rule-est-speedup-meta-rules.md',P,[
      (1,91,'ncu-rule-multiple-stalls','怎样把某条规则的 Est. Speedup 变成可证伪的实验？','NCU 规则值是该局部问题的估算。记录它假设移去的工作与保持不变的其他瓶颈，再分别核前后绝对 sector、指令数、活跃 warp 和 wall。旧笔记以一个主 stall 超过约 60% CPI、其他低于约 15% 为较单一的情形；多种 stall 各约 30% 时可能相互替代。50–80% 的“实现估计比例”等经验属于旧作者样本而非 NCU 合同。对齐、padding、少量 histogram 复制，与增加排序、同步、大量寄存器和 shared 的改造应分别测。不要把三条规则的百分比相加。'),
      (92,156,'ncu-rule-moe-counterexample','为什么 bank、sector 或 barrier 指标改善，MoE 的 wall 反而可以变差？','在作者的原迭代中，V8 规则称 bank conflicts 27.52%，实际冲突未变，wall +24.5%；V10 规则称 uncoalesced stores 48.85%，a_map 比例从 68% 到 61%，但绝对 sector 上升，排序指令量约 5.8 倍，wall +41.5%。V11-A 的 barrier 规则 45.27%，Warp Cyc/Inst 下降 43%，occupancy 却从 64% 到 21%，wall +25.1%。V9 四路 bank 复制约用 5 KB shared，Eligible Warps/Sched +52%、Warp Cyc/Inst −10.6%，该轮 wall 大致不变。用同一 shape 检验是否新增同步、shared 和分支；“三次相似回退后先停”的说法只是本作者的预算选择。')])
    add('sm120-ncu-l1-hit-rate-shared-pollution.md',P,[
      (1,75,'sm120-global-only-l1','怎样在 SM120 的 TMA 路径区分全 L1/TEX 命中率与 global LSU 子集？','旧作者在 SM120、CuTe 4.4.2、ncu 2025.2.1 的 V2 TMA 窗，M=6144、K=4096。sm__inst_executed_pipe_tma.sum=6144，smsp__inst_executed_op_global_ld.sum=990、shared_ld.sum=196608。LSU global-load sector 总 990，其中 hit 880、miss 110，故该 traffic 的命中率 88.9%；local load sector=0，ldsm.sum=0。总 l1tex__t_sector_hit_rate.pct=49.93%，分母涵盖其他流量。不能将 196608 个 shared 指令和 880 个 sector 直接相加还原 49.93%。作者把少量 LSU 读解释为 110 SM 的 scale 广播，把大量 tile 数据归 TMA；核实际 grid、预期的 row_tiles×col_chunks×buffers 与该类指令计数。要把这一经验推广到 Hopper/Ada，需同采集器的指标定义和独立分解窗。原章仅给原日志相对路径。')])
    save('r16_a2_old_profile_chapters.tsv','r13_line path blob lo hi sha256 status primary reason source_url',o);save('r16_a2_profile_chapter_rows.tsv','table physical old_id path blob lo hi sha256 status primary reason',rr)
    print('history',len(o),'profile',len(rr))
if __name__=='__main__':main()
