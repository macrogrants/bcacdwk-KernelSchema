from r15_b_publish_core import *
from r08_b_reports import ROOT
from decimal import Decimal as N
def run():
 rr=allrows('r08_b_launches.tsv');by={r['report']:r for r in rr};pc=defaultdict(list)
 for i,z in rows('r11_b_pc.tsv'):pc[z['report']].append((i,z))
 with (ROOT/'analysis/gemm_profile.csv').open() as f:gg={(r['shape_id'],r['variant']):r for r in csv.DictReader(f)}
 pub=[];pcpub=[];rulepub=[];private=[]
 def mark(p,r):
  sid=slug(r['report'].replace('.ncu-rep',''));pub.append((r['report'],r['sha256'],p+'#'+sid));return region(p,sid)
 def v(r,k):return f'{int(N(r[k])):,}'
 # A single report is its original observation even when another report reuses ID/context/stream.
 gem=[r for r in rr if r['family']=='BF16 GEMM'];pg=BF;lines=[]
 for r in gem:
  idx=Path(r['report']).stem[:2];shape=r['shape_or_config'].replace('x1','x1')[:-2].replace('x','×');variant={'persistent_2cta':'256×128','persistent_2cta_256x256':'256×256','heuristic_first_supported':'cuBLASLt'}[r['method']];graph=gg[r['shape_or_config'],r['method']]['graph_mean_kernel_time_us']
  lines.append([mark(pg,r)+idx+' · '+shape+' · '+variant,v(r,'dram_read_byte'),v(r,'dram_write_byte'),v(r,'gpu_ns'),f'{N(r["derived_dram_GBps"]):,.3f}',f'{float(graph):,.3f}'])
 txt=(W/pg).read_text();begin=txt.index('| 报告前缀');end=txt.index('\n\n',begin)
 txt=txt[:begin]+table(['报告前缀 · M×N×K · 实现','DRAM 读（B）','DRAM 写（B）','本次时长（ns）','推得 GB/s','另窗 graph 均值（µs）'],lines)+txt[end:];put(pg,txt)
 sub(BF+'#rectangular','**cuBLASLt 需要单列。** 02、05、08 三个 heuristic_first_supported 实例的函数名分别为 '+', '.join(code(r['kernel']) for r in gem if r['method']=='heuristic_first_supported')+'。同形状三个 worker 使用相同 A/B 摘要且前后均验数。32768×512×4096 上 08 相对 07 的单次时长再低约 21.3%；这不是把 CuTe tile 进一步改宽，而是换到另一种实际选中的库算法。在自己的调用上应保留输入与 cache 状态，重新取得算法选择和验证结果。')
 sub(BF+'#hotspots','九份 BF16 报告各有一个 action，但其中没有可将运行时字节或 stall 归到某个静态 PC 的计数。同一库在不同形状会选到不同 nvJet 符号。先用上表的原单位比较整核；如要判定哪个加载热点，需在同一工作负载采集所支持的源级/PC 计数，并对上同一份函数与地址。')
 copy_page=CP;cp=[r for r in rr if r['family']=='memory_paths'];groups=defaultdict(list)
 for r in cp:
  x=json.loads(r['shape_or_config']);groups[x['stages'],x['bytes_in_flight_kib'],r['method']].append(r)
 # Keep independent reports within a single comparable configuration. The full report id is recoverable by campaign and named kernel.
 lines=[]
 for (stage,kib,kind),rs in sorted(groups.items()):
  rs.sort(key=lambda r:r['report']);vals=[]
  for r in rs:
   rate=N(r['derived_dram_GBps']);idx=Path(r['report']).stem.split('_')[0]
   vals.append(mark(CP,r)+f'{rate:,.3f}（{idx}）')
  lines.append([str(stage),str(kib),kind,*vals])
 sub(CP+'#traffic-window','**保持 stage 与在途数据相同再比较路径。** 三轮各自是一份独立 kernel replay 报告，148 CTA、每 CTA 128 threads、clock-control none、cache-control none。下表只在各自同一 action 中用 (DRAM 读 B + 写 B) / GPU ns 求十进制 GB/s。括号内是该 campaign 的原报告前缀，位于 campaign-1/2/3 的 ncu 目录。\n\n'+table(['stages','在途 KiB','搬运路径','campaign 1','campaign 2','campaign 3'],lines)+'\n\n先比较横向三次报告是否稳定，再在同一配置内比较 LDGSTS 与 TMA。作者 event 的有效数据率和这里的 DRAM 物理速率是两种量；改变在途 KiB 后须复核字节总量、cache 与 grid。')
 um=[r for r in rr if r['family']=='umma_throughput'];lines=[]
 for r in um:
  lines.append([mark(CP,r)+r['report'].split('/')[0],r['variant'] if 'variant'in r else r['method'],code(r['grid']),f'{N(r["gpu_ns"])/1000:,.3f}',f'{N(r["sm_hz"])/10**9:.6f}',str(sum(int(z['selected_PC_count']) for i,z in pc[r['report']] if z['sass_opcode'].startswith('UTCHMMA')))])
 sub(CP+'#umma','**在一或两个 SM 上做的事情并未覆盖全芯片。** 这六个探针 N=256、depth=256，block 都是 128 线程。GPU 时长来自本报告唯一 action；SM 平均 elapsed 频率是 Hz 换算而来。静态 UTCHMMA 位置数是函数里观察到的次数，不能当作动态发射次数。\n\n'+table(['轮次','原实现','grid','GPU µs','SM 平均 GHz','静态 UTCHMMA 位置'],lines)+'\n\n例如单 SM 的 grid 只有一个 CTA，低 waves/SM 正是该实验的设置。若要估每份 MMA 工作占多少周期，转到同配置微测的热循环、实际参与 SM 数以及每组条数。'+link(CP,'microbench/nvidia/B300/instructions.md#umma-group-metrics','同一作者的 UMMA 三种量纲')+'。')
 cal=next(r for r in rr if r['family']=='TMA calibration');sub(BF+'#tma-byte-calibration',mark(BF,cal)+' 原校准有效字节 '+v(cal,'calibration_useful_B')+' B，TMA global load '+v(cal,'tma_byte')+' B，DRAM 读/写 '+v(cal,'dram_read_byte')+' / '+v(cal,'dram_write_byte')+' B。GPU 用时 '+v(cal,'gpu_ns')+' ns；TMA/有效字节 = '+str(round(N(cal['tma_byte'])/N(cal['calibration_useful_B']),6))+'。校准只证明该流读中的这条计数路径；GEMM 的 TMA/DRAM 比率还反映片上复用，不能解释成 L2 命中率。')
 assert len(pub)==34
 # Keep source identities outside the reader's main argument, but a private result still needs an actionable lookup and a public report a stable key.
 p=BF.replace('b300-bf16-gemm','b300-report-provenance');p0=BF+'#one-launch';lines=[];pmap={file:dst for file,sha,dst in pub}
 for r in rr:
  key=r['report'];frag=slug(key)
  lines.append([region(p,frag)+link(p,pmap[key],key),r['sha256'],r['grid']+' / '+r['block'],r['replay']])
 page(p,'B300 报告怎样锁到同一份 launch','作者研究包 study-20261021T202311Z 中每份所列原报告只有一个 action。34 份都采于 NCU 2025.4.0.0 build 36690805，并以 2025.4.1.0 build 37053803 独立复导。用 SHA-256 验原文件，再按 session、action ID、context、stream 和完整函数名检查身份。示例导入命令见 BF16 主文。下表链接直达相应读数。',table(['原包成员','原 rep SHA-256','grid / block','replay'],lines),p0)
 sub(p0,link(p0,p,'用 34 份报告各自的 SHA 与 launch 检查原件')+'。')
 # PC groups: aggregate addresses only within the same report + same SASS/PTX + original line.
 p=SASS;par=p+'#report-source';lines=[];codes={}
 for file,items in pc.items():
  for n,r in items:
   code_key=(r['sass_opcode'],r['PTX_mnemonic'],r['source_at_debug'],r['original_line'],r['source_verification']);codes.setdefault(code_key,[]).append((n,r))
 for (op,ptx,src,ln,st),items in codes.items():
  sid='link-'+sh('|'.join((op,ptx,src,ln,st)))[:12];ct=Counter(int(r['selected_PC_count']) for _,r in items);first=items[0][1]
  rep0=first['report'];src0=(code(src)+(' 第 '+ln+' 行' if ln else '')) if src else '此报告未恢复源行'
  lines.append([region(p,sid)+code(op),code(ptx) if ptx else '无同函数 PTX',src0,', '.join(f'{c} 处 × {k} 份' for c,k in sorted(ct.items())),link(p,pmap[rep0],rep0.rsplit('/',1)[-1].split('.')[0])+' @ '+code(first['first_PC'])])
  for n,r in items:pcpub.append((n,r['report'],r['sha'],r['selected_PC_count'],r['ordered_PC_list_sha256'],p+'#'+sid))
 sub(par,'**静态地址只在自己那份报告中成立。** 把同一 SASS、PTX 拼写、调试源位置且同证据强度的组放在一行。最后一列给一份可重导的报告和该份首个选中 PC；其余报告的独立地址仍按各自 SHA 查询。\n\n'+table(['SASS','同报告 PTX','源级位置','同类报告的静态分布','一个复查入口'],lines))
 dump('r15_b_release_reports.tsv','member sha256 primary',pub);dump('r15_b_release_pc.tsv','R11_source member sha256 count ordered_pc_sha256 primary',pcpub)
 # One rule has multiple confidence branches only when the stated condition changes the reader's next action.
 p=BF.replace('b300-bf16-gemm','b300-classifier-decisions');par=BF+'#classifier'
 cases=allrows('r11_b_rules.tsv');lines=[]
 for n,r in enumerate(cases,2):
  sid='rule-'+slug(r['rule'])+'-'+str(n-1)
  relation=r['interpretation_and_alternative'];action=r['minimum_action'];expr=r['predicate']
  lines.append([region(p,sid)+r['rule']+' '+r['implementation_confidence'],code(expr),esc(relation),esc(action)]);rulepub.append((n,p+'#'+sid))
 page(p,'从一条瓶颈标签选下一次 NCU 采集','原分类器在 34 份 B300 报告中只拿到 24 个所需输入中的 5 项。实际 6 个 A-high 都是只测一或两个 SM 的 UMMA；3 个 K-medium 是寄存器数很高的函数，其余 25 份没有输出标签。先核字段是否存在，再检查分类器用了什么默认值。F 的 tensor 输入缺失时仍可报 high，补一个恰为阈值的控制即可改变结果；H 的 short scoreboard 提示还需 shared bank 的独立证据。阈值是这版程序的行为，不能当成硬件定律。',table(['分支','本版 CPU 分类谓词','这项还能怎样解释','最小下一步'],lines)+'\n\n原脚本 `e09aea9a:src/aka/execution/profiling/nvidia/ncu_classification.py`。可用 rows 内的每条谓词构造恰低于、等于阈值和缺键三个输入；再回原 rep 确认对应 metric 实际存在。',par);sub(par,link(par,p,'逐判据选择独立验证或下一组指标')+'。')
 dump('r15_b_release_rules.tsv','r11_line primary',rulepub)
 # Internal result counts only. Keep per-case group consistency with original data and do not publish times.
 p=PR.replace('b300-mxfp4-gemm','l20d-capture-accounting');par=PR+'#other-operators';cgroups=defaultdict(list)
 for n,r in rows('r11_b_private.tsv'):cgroups[r['operator']].append((n,r))
 lines=[]
 for opname,vv in cgroups.items():
  sid=slug(opname);counts=defaultdict(list)
  for n,x in vv:counts[int(x['single_kernel_captures']),int(x['multiple_kernel_captures']),int(x['kernel_rows'])].append(x['case']);private.append((n,opname,x['case'],p+'#'+sid))
  lines.append([region(p,sid)+link(p,oper(opname),opname),'；'.join(','.join(c)+' → '+str(a)+' 单窗、'+str(b)+' 多窗、共 '+str(z)+' launch' for (a,b,z),c in counts.items()),code(vv[0][1]['csv'].rsplit('/',1)[0])])
 page(p,'L20D 内部结果 · 一次 capture 的所有 launch 怎样求和','在有权访问的 20261030 归档中，20 项具备原结果，每项 10 个 case、每 case 5 窗，合计 200 份 CSV、1,000 窗与 1,900 次 launch。按算子/编号读同一 CSV 的表头和单位，将该窗所有 kernel 的 ns 相加再除以 1,000，与同 shape 的 samples_us 逐次比；最后比较五窗中位。原时长和输入保留在原归档。下表在每个算子内按相同窗结构合并 case。',table(['算子与输入合同','case → 每 case 五次采集的结构','该算子 CSV 所在原目录'],lines),par);sub(par,link(par,p,'按算子和 case 查应该有几条 launch')+'。')
 dump('r15_b_release_private.tsv','R11_line operator case primary',private)
if __name__=='__main__':run()
