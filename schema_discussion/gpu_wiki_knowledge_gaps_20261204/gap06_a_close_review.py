from pathlib import Path
import csv,collections,re
D=Path(__file__).resolve().parent;W=D.parent.parent/'gpu_wiki'
def read(n):
 with (D/(n+'.tsv')).open() as f:return list(csv.DictReader(f,delimiter='\t'))
def save(n,header,rows):
 with (D/(n+'.tsv')).open('w') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(header);w.writerows(rows)
src={(x['mount'],x['native_path']):(x['fact'],x['current_E'])for x in read('gap06_a_sources')}
allr=read('gap06_a_close_units');result=[];near=collections.defaultdict(list);allwiki={p.name.split('-')[0]:p for p in W.rglob('E*.md')}
for row in allr:
 m=row['mount'];p=row['path'];k=(m,p);t=row['native_top'];s=' '.join(row['near_sku'].split());v=' '.join(row['complete_value_token'].split())
 near[m,row['pin'],t].append(p+' '+s+' / '+v)
 if k in src:jud='新条件或纠错，已回原件核全部工况';route=src[k][0]+' '+src[k][1]
 elif p.endswith('08-warp-specialization.py') and s.lower()=='t4':jud='假阳性，t4是教程导入名；ms_start赋值与Tesla T4板无关';route=''
 elif '.claude/' in p and v.startswith('8.1 '):jud='假阳性，8.1 是 TFLOPS Calculation 小节序号；设备引用在后面';route=''
 elif '/nixl' in m:jud='36 TFLOP/s 为 KV workload 生成器朴素 H100 假设；缺运行';route=''
 elif 'tuning_reduce.cuh' in p:jud='具名硬件的重复调度注释';route='CUBP'
 elif '47_ampere' in p:jud='CUTLASS例47的A100评测参数；原版与广播版输出须分开，未运行该锁';route='STR'
 elif '63_hopper' in p:jud='CUTLASS例63 H100的评测配置，无同次功耗/时钟实测';route='STR'
 elif '03-matrix-multiplication' in p:jud='A100 220→245 的教学对照；其它平台拷贝同注释，不能认作PPU实测';route='STR'
 elif 'hardware_wiki/records/' in p:jud='平台或模型额定；按卡和来源脚注核，600 不能填为单卡FP32';route='E10001 / E10002'
 elif m=='.':jud='已清洗记录摘要。按设备与单位交叉历史446/851、硬件/微测索引；该相邻字段本身不签独立实验';route=('E10019 / E21503' if 'mi308' in p else '历史工具原段另见gap06_a_history.tsv')
 elif 'KernelWiki' in m:jud='导读、论文/博客提要、比赛说明或其产物。已签原件按R03事实/卡档复查；该上下文独立性与完全工况未证，不用作新实测';route='R03原件列 / R04具名卡工单'
 elif 'modern-gpu' in m:jud='按实际整核和屋顶模型分立；70ms有工况，峰值/生成roofline线不是另一次运行';route='E21008'
 elif 'FlashMLA' in m or 'DeepGEMM' in m or 'tilelang' in m and 'deepseek' in p:jud='具名作者吞吐或架构比较，保留已知原工况；不能把near-unit当新板型';route='E10009#mla-task-length'
 elif 'ffpa-attn' in m:jud='FFPA原报告/bench规格、前后向数据已有，按case/dtype查；同章镜像';route='E21202 / E21702'
 elif 'benchmarks/benchmark_mla_paged_kv' in p or 'benchmark_mla_decode' in p:jud='脚本注释给建议锁频；没有本次时钟样本或实机报告';route='E10004 / E10002'
 elif 'quack' in m:jud='具名roofline、SM120限制、NCU与另一种softmax按各自窗；当前RMS对照另签';route='E10004 / E21103 / E21404 / E40003'
 elif 'LeetCUDA' in m:jud='按LeetCUDA各算法的单机数、设备名或多机兴趣值联查；原计时程序/表与已收卡档，重复README不增实测';route='E21301 / E21302 / E50026–28 / E21702'
 elif '/aiter' in m:jud='异平台实现的示意、基准参数、ROCm日志/协作范例；原机原窗未从邻近字段核实';route='E10018–20；测得的MI355X条件另签AMD'
 else:jud='原说明中的概述、模型或端到端数字；按原件边界保留。卡和一个单位未给该窗独立测量';route=''
 result.append([*row.values(),jud,route])
save('gap06_a_close_decisions',[*allr[0],'review_result','specific_receipt_or_existing_scope'],result)
prior=read('gap06_a_body_scan')
for r in prior:
 k=(r['mount'],r['pin'],r['native_top'])
 # Keep full source tokens in this display; stage one only used a short regex as a gate.
 if k in near:r['examples_as_leads']=' | '.join(near[k][:3])
save('gap06_a_body_scan',prior[0].keys(),[r.values()for r in prior])
