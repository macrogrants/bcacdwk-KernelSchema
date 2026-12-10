"""Evaluate each H1 decision branch with a hand-specified positive and distinguishing control, on CPU only."""
import re
from r09_b_common import rows,dump
from r11_b_reports import fixed_module,run,INSTALL
source='src/aka/execution/profiling/nvidia/ncu_classification.py'
fn=fixed_module(source)['classify']
rules=list(rows('r03_b_ncu_rules.tsv'))
def fromrow(r):
    return {x:y for x,y in re.findall(r'(\w+)=(\w+__\w+(?:\.\w+)*) ',r['source_metrics_and_missing_defaults'])}

CASES=[
({'waves':.49},{'waves':.5},'网格填充低；短 probe 有意只激活少数 SM','查 grid、cluster、SM 数和目的，拆分同工况普通 kernel vs 单 SM 探针','LaunchStats','resources'),
({'grid':147,'sm_count':148},{'grid':148,'sm_count':148},'block 总数小于 SM；cluster 配对及 block 驻留限制亦改变分布','同 grid 核 launch 的 waves/SM 与设备可见 SM','LaunchStats','resources'),
({'waves':1.6},{'waves':2},'假定各波 CTA 等长，按向上取整波数计算均匀容量的空槽份额；不测真实末波时长','先核 CTA 加载不均/输入长度；必要时只收相同输入的分时轴','LaunchStats，按需 PmSampling','resources'),
({'sectors':24,'requests':4},{'sectors':24,'requests':0},'LSU global load 平均 6 sectors/request；宽向量、warp 活跃 lane、地址步长、对齐均可改变比值','同一 PC/源访问核每线程字节和活跃 lane，再查 sector 分布','MemoryWorkloadAnalysis','traffic'),
({'st_bytes_ratio':15},{'st_bytes_ratio':16},'global store 的有效字节/sector 小；掩码尾块或窄标量写入也会降低','按同形状、宽度和活跃掩码比较 store sector 和字节','MemoryWorkloadAnalysis','traffic'),
({'long_sb':4,'dram_rd_pct':9},{'long_sb':3,'dram_rd_pct':9},'L1TEX 依赖等待相对 issue 明显；DRAM 读占持续峰值低，亦可能有写或 L2 依赖','先查同层读写和 eligible/issue，再决定需要的 PC 样本','WarpStateStats + SchedulerStats','scheduler'),
({'long_sb':4},{'long_sb':3},'仅有 long scoreboard，DRAM 缺失仍能报 medium','先补 DRAM 读写及实际时长；依赖类型留待实证','WarpStateStats','scheduler'),
({'fma_pct':51},{'fma_pct':51,'tc_pct':1},'FMA 指标按 active，tensor 指标按 elapsed；FMA 高且 tensor 缺值也触发','先查目标卡支持的 tensor 路径实际计数、精度和对应代码','ComputeWorkloadAnalysis','sol'),
({'atom':3,'lg_throttle':1.1},{'lg_throttle':1.1},'有 atomic sector 与 LG throttle；不同地址的原子也可同现，未证同址竞争','确认地址分布/聚合，再做相同原子数但不同碰撞率的对照','MemoryWorkloadAnalysis + WarpStateStats','traffic'),
({'short_sb':2.1},{'short_sb':2},'short scoreboard 表征短依赖，shared bank conflict、其他 MIO 依赖均可能','只补同路径的 shared load/store bank-conflict 或 actual 与 ideal wavefront，再核源/PC','WarpStateStats + MemoryWorkloadAnalysis','scheduler'),
({'barrier':2.1},{'barrier':2},'barrier 等待可能源自抵达不齐，包括工作分配、前置访存、分支','核 warp 角色与屏障位置，若 issue 低再采该 PC 的 stall','WarpStateStats + SchedulerStats','scheduler'),
({'theoretical_occ':80,'achieved_occ':39},{'theoretical_occ':80,'achieved_occ':40},'实际 occupancy 低于理论上限一半；尾部、短 grid、调度与资源配置均需分清','看 waves 和 active/elapsed，改变瓶颈资源前先核 limiter','Occupancy + LaunchStats','resources'),
({'local_ld':1},{'local_ld':0},'真实执行 local load；局部数组/寻址也用 local，不能证明寄存器 spill','核同构建 ptxas spill/stack、LDL/STL 源位置与该 launch 动态计数','SourceCounters + LaunchStats','resources'),
({'regs':129},{'regs':128},'仅凭寄存器数超过启发式阈值也触发，local 指令缺失默认 0','先查动态 local load/store 与同目标编译资源报告','LaunchStats','resources'),
({'fp64':1.1},{'fp64':1},'激活 FP64 管线；分类实现未阅读预期 dtype，可能为明确要求的双精度','核数据合同、转换及相应 SASS 操作','ComputeWorkloadAnalysis','sol'),
({'long_sb':2.5,'dram_rd_pct':31},{'long_sb':2.5,'dram_rd_pct':30},'长依赖与 DRAM 读率共现；同一汇总不能给出计算与搬运的时间重叠','先核 eligible/issue 与 DRAM 读/写，仍需时间重叠才采分时轴','WarpStateStats + SchedulerStats','scheduler'),
({'active_per_warp':23},{'active_per_warp':24},'每条 warp 指令平均活跃线程不足 24；尾块掩码、边界、分支均可造成','核维度、predication 及源处分支，必要时改变对齐整除性对照','WarpStateStats + SourceCounters','scheduler'),
({'sm_throughput':20,'mem_throughput':31},{'sm_throughput':20,'mem_throughput':30},'memory 综合吞吐超过独立阈值；构成项可能是 L2、L1 或其他内存路径','看具体 breakdown 与同窗 DRAM 实际字节；已匹配 memory 类别会压抑这个 fallback','SpeedOfLight','sol')]
def main():
    out=[]
    keys=sorted({v for _,r in rules for v in fromrow(r).values()})
    queried=run(INSTALL/'ncu','--chip','gb110','--query-metrics-mode','suffix','--metrics',','.join(dict.fromkeys(k.split('.')[0] for k in keys))).decode()
    exact={}
    for line in queried.splitlines():
        cells=re.split(r'\s{2,}',line.strip(),maxsplit=3)
        if len(cells) in (3,4) and cells[0] in keys:
            exact[cells[0]]=cells[1]+' / '+(cells[2] if len(cells)==4 else '目录单位栏空')
    launches=[r for _,r in rows('r11_b_reports.tsv')]
    for (i,r),(yes,no,meaning,action,sec,anchor) in zip(rules,CASES,strict=True):
        aliases=fromrow(r)
        pos=fn({aliases[k]:v for k,v in yes.items()});neg=fn({aliases[k]:v for k,v in no.items()})
        assert any(x[0]==r['rule'] and x[2]==r['tool_confidence'] for x in pos)
        assert not any(x[0]==r['rule'] for x in neg)
        out.append([r['rule'],r['start']+'–'+r['end'],r['tool_confidence'],r['actual_condition'],r['source_metrics_and_missing_defaults'],r['derived_vars'],sec,meaning,action,str(yes),str(no),' | '.join(k+' = '+exact.get(k,'无后缀的 launch/设备属性；原 raw 字段存在，单位回表头') for k in aliases.values()),' | '.join(k+'='+str(sum(k in z['classifier_available_inputs'].split(',') for z in launches))+'/34' for k in aliases.values()),'positive emitted / control did not; synthetic CPU, no GPU',anchor,'r03_b_ncu_rules.tsv:'+str(i)])
    dump('r11_b_rules.tsv','rule code_lines implementation_confidence predicate original_inputs_and_missing_defaults calculation applicable_section interpretation_and_alternative minimum_action synthetic_positive synthetic_control gb110_2025_4_1_catalog_type_and_unit public_report_input_presence cpu_result main_question prior_evidence',out)
    print('branches checked',len(out),'GB110 exact suffix',len(exact),'of',len(keys))
if __name__=='__main__':main()
