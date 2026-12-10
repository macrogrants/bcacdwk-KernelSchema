from r15_b_common import *
from r15_b_assert import source,url
from r03_b_source import LIVE,Objects
import re
def run():
 rs=allrows('r15_b_profile_disposition.tsv.gz');sc={r['case']:r['primary'] for r in allrows('r15_b_cyclescope.tsv')}
 hist=dict(rows('r11_b_history_sections.tsv.gz'));tools=dict(rows('r11_b_tools.tsv.gz'));h3=dict(rows('r11_b_h3.tsv.gz'));rec=dict(rows('r11_b_history_records.tsv.gz'));docs={};objs=Objects(LIVE);gp=defaultdict(dict);out=[]
 flags={'--iterations':'计时迭代次数','--num-iters':'迭代次数','--iters':'迭代次数','--warmup-iterations':'预热迭代数','--warmup_iterations':'预热迭代数','--warmup':'预热次数','--warmup-iters':'预热迭代数','--skip_ref_check':'跳过输出参考检查','--skip-ref-check':'跳过输出参考检查','--refcheck':'启用参考核对','--ncu-single-run':'仅执行一次供 NCU 采集的调用','--ncu-single':'仅一次供采集调用','--ncu':'启用该 benchmark 的 NCU 窗口','--mnkl':'问题的 M、N、K、L','--mnl':'问题形状','--batch-size':'batch 大小','--batch_size':'batch 大小','--seqlen':'序列长度','--seq-len':'序列长度','--num-tokens':'token 数','--page-size':'KV 页大小','--head_dim':'head dimension','--dtype':'输入表示','--ab_dtype':'A/B 表示','--acc_dtype':'累加表示','--atom_layout':'atom 对线程的排列','--cluster_shape_mn':'cluster 的 M/N','--mma_tiler_mn':'MMA tile 的 M/N','--a_major':'A 的主轴','--b_major':'B 的主轴','--c_major':'C 的主轴','--cold_l2':'按该 benchmark 选择冷 L2 工况','--enable-cupti':'启用 CUPTI 采样路径','--no-cuda-graph':'关闭 graph 计时路径','--lockstep-kernel-launch':'配合多进程/多 rank 按相同步调启动','--communicator-num-peers':'参与通信端点数','--communicator':'应用重放/多进程通信器','--pmc':'按原 AMD 卡和 counter 配置采集性能计数','--hip-trace':'记录 HIP API 的时间线','--kernel-trace':'记录 kernel dispatch 时间线'}
 for r in rs:
  if r['status']!='待源义核实':continue
  tab=r['source_table'];n=int(r['physical'])
  if tab=='r11_b_h3.tsv.gz' and h3[n]['earlier_table']=='r10_b_reference.tsv.gz':
   r['primary']=sc[h3[n]['original_case_or_source']];r['status']='具体主行或已有实例';r['basis']='用原 case 而非派生 hash 键匹配 500 份外部同工况参考值';continue
  if tab=='r11_b_tools.tsv.gz':
   z=tools[n];p=z['path'];repo=z['repo'];bl=z['blob'];ns=list(unpack(z['matching_lines'])) if z['matching_lines'] else [];grade='源码中的取数或调用配方';msgs=[]
   if p.endswith('/ncu_classification.py') or p.endswith('/ncu_classification_tests.py'):
    r['status']='具体主行或已有实例';r['primary']=BF.replace('b300-bf16-gemm','b300-classifier-rules');r['basis']='固定分类器的 18 个阈值、缺项和控制输入另已逐分支落实';continue
   if p.endswith('txl_fa_profile.ncu-rep'):r['status']='具体主行或已有实例';r['primary']=H100+'#same-launch';continue
   if not ns:continue
   src=source(repo,bl)
   ranges=set(j for nn in ns for j in range(max(1,nn-2),min(len(src),nn+5)+1));vv={}
   for x in sorted(ranges):
    for m in re.finditer(r'(--[a-zA-Z][\w-]*)(?:[= \t]+([A-Za-z0-9_,.:+/×-]+))?',src[x-1]):
     k=m[1];v=(m[2] or '').strip(';')
     if k in flags:vv[k,v if not v.startswith('--') else '']=x
   if vv:
    msg='本版程序给出的调用/采集参数：'+'；'.join(flags[k]+' '+code(k+(' '+v if v else '')) for (k,v),j in vv.items())+'。'+('这条配方跳过参考检查；同输入要先单独验输出。' if any('skip' in k and 'ref' in k for k,v in vv) else '该处描述配置，缺少同次 Session 时不能给它指定采集器版本或用时。')
    key=(p,bl,tuple(ns),msg);gp['harness'].setdefault(key,[]).append((r,repo));continue
   lines=' '.join(src[x-1]for x in ns)
   if re.search(r'\b(profile|profiling|ncu|nsight|sanitizer|cupti)\b',lines,re.I):
    if re.search(r'argparse|add_argument|os\.environ|getenv|is_profiler|is_ncu|skipif',lines):
     msg='该程序检查 profiler 的开关或环境后选择测试路径；原处实际标记为 '+', '.join(code(z0) for z0 in dict.fromkeys(re.findall(r'(?:\b(?:NCU|NVPROF|NSYS|PROFILE|CUPTI)[A-Z_0-9]*\b|--[\w-]+)',lines)))+'。单有这个开关不表示生成了目标报告。'
     key=(p,bl,tuple(ns),msg);gp['harness'].setdefault(key,[]).append((r,repo));continue
    if not re.search(r'\b(?:latency|bandwidth|throughput|roofline|duration|cycles?|occupancy|registers?|replay|warmup|stall|memory traffic|profiling range|collect|launch|time in|elapsed)\b|\b\d+(?:\.\d+)?\s*(?:ns|ms|us|%)',lines,re.I):
     r['status']='已排除/受限';r['basis']='核实际命中区间，只出现工具名、包依赖或文档引用，没有单位、过滤条件或独立采集结果';continue
  elif tab=='r11_b_history_sections.tsv.gz':
   z=hist[n];p=z['old_path'];bl=z['blob'];repo='.';ns=[int(z['start']),int(z['end'])];grade=z['main_question']
   if bl not in docs:docs[bl]=objs.read(bl).splitlines()
   text1=' '.join(q.strip()for q in docs[bl][ns[0]-1:ns[1]])
   if re.fullmatch(r'(?:[-*#> :\w./\-]+\s*)?\[[^]]+\]\([^)]+\)\s*[,.]?',text1) or text1.startswith(('description:','tags:','source:','title:','# ')) and len(text1)<150:
    r['status']='已排除/受限';r['basis']='旧段只是标题、前言标记或跳转，未独立施加工具/计量合同';continue
   metrics=list(dict.fromkeys(re.findall(r'\b(?:smsp|sm|dram|lts|l1tex|gpu|launch|profiler|gr|ltc|dramc)__[\w.]+',text1)))
   ff=[k for k in flags if k in text1]
   if metrics or ff:
    msg='旧稿在本段'+('使用原键 '+', '.join(code(m) for m in metrics)+'。'if metrics else '')+('使用以下开关：'+'；'.join(code(k)+' '+flags[k]for k in ff)+'。' if ff else '')+'原不同卡型、工具版或 elapsed/active 分母须先对齐。量化因果须回原 captured action。'
    key=(p,bl,tuple(ns),msg);gp['history'].setdefault(key,[]).append((r,repo));continue
  elif tab=='r11_b_history_records.tsv.gz':
   z=rec[n];rids=str(z['direct_matching_section_ledger_rows'])
   if not rids or rids=='0':continue
   # Specific note belongs to actual source sections; record is a second index.
 for kind,gg in gp.items():
  for ix,batch in enumerate(chunks(sorted(gg.items()),70),1):
   if kind=='harness':pg='programming/cuda-cpp/profile-harness-inputs'+('-'+str(ix) if len(gg)>70 else '')+'.md'
   else:pg=H100.replace('h100-pcie-throughput','older-profiling-methods'+('-'+str(ix) if len(gg)>70 else ''))
   o=[]
   for (p,bl,ns,msg),items in batch:
    sid='method-'+sh(bl+p+str(ns)+msg)[:14];cite=' [程序原位]('+url(items[0][1],p,ns[0])+')' if kind=='harness' else ' 历史原权限位置 '+code('ebce3d75:'+p+'@'+str(ns[0])+'-'+str(ns[-1]))+'。'
    o.append(region(pg,sid)+' '+msg+cite)
    for r,repo in items:r['primary']=pg+'#'+sid;r['status']='具体主行或已有实例';r['basis']='真实条件、参数或原 metric 名称，未推断未知原版本/运行状态'
   base=H100+'#other-tools';page(pg,'已有采集脚本怎样选择测量范围'+('（'+str(ix)+'）'if len(gg)>70 else '') if kind=='harness' else '其他平台旧测法 · 记录原键与统计范围'+('（'+str(ix)+'）'if len(gg)>70 else ''),'复用已有作者配方时先核脚本真正读取的参数；程序参数、独立测量结果与一份可导入报告各保留其本身的证据。','\n\n'.join(o),base);sub(base,link(base,pg,real_title(pg))+'。')
 for r in rs:
  if r['status']!='待源义核实' or r['source_table']!='r11_b_history_records.tsv.gz':continue
  z=rec[int(r['physical'])];hset={x['primary'] for x in rs if x['source_table']=='r11_b_history_sections.tsv.gz' and x['primary'] and hist[int(x['physical'])]['old_path']==z['old_path']}
  if hset:r['status']='具体主行或已有实例';r['basis']='该历史文档的独立工具观察在以下原段，程序实现仍依父来源判定';r['primary']='|'.join(sorted(hset))
 objs.close();dump('r15_b_profile_disposition.tsv.gz','selector source_table physical key status primary basis',(r.values()for r in rs))
 print(Counter(r['status']for r in rs))
if __name__=='__main__':run()
