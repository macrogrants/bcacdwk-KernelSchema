from r15_b_common import *
from r03_b_source import Objects,LIVE
from collections import defaultdict
from r15_b_primitives import FLAV,interpretation
import re
def tokens(s):
 return set(x.lower() for x in re.findall(r'(?<![\w])(?:[a-zA-Z][\w:.]{2,}|\d+(?:\.\d+)?(?:x\d+)+)(?!\w)',s) if x.lower() not in ('and','with','the','this','step','notes','from','cuda','nvidia','for','access','source','kernel'))
def clean(x):return re.sub(r'\[([^\]]+)\]\([^)]+\)',r'\1',x.replace('**','').replace('`','')).strip()
def run():
 olds=dict(rows('r03_b_old_sections.tsv'));orig={r['path']:r['blob'] for r in olds.values()};history={r['history_id']:r for r in allrows('r15_b_historical.tsv')};hsource={r['history_id']:r for r in allrows('r11_a_history.tsv')}
 oo=Objects(LIVE);sources={};out=[];pgs=defaultdict(dict)
 for i,r in rows('r13_b_sections.tsv.gz'):
  p=r['source_path'];a=r['admissible_parents'];lo=int(r['start']);hi=int(r['end'])
  if not a:out.append([i,p,lo,hi,r['fingerprint'],'原范围/其他类，按具体处置保留','',r['disposition']]);continue
  if p not in sources:sources[p]=oo.read(orig[p]).splitlines()
  ls=sources[p];lines=ls[lo-1:hi];assert sh('\n'.join(lines))[:16]==r['fingerprint'];flat=' '.join(l.strip() for l in lines);ids=r['history_ids'].split(',');ids=[v for v in ids if v in history];k=olds[int(r['r11_section_line'])]['kind'];trg=a.split(' | ')[0].split('|')[0].strip();reason='';tgt='';state='需继续判读';msg=''
  if all(not l.strip() or re.match(r'^\s*(?:#{1,6}\s+|---+$|\|[\s|:\-]+\|$|<a\s+|</div>|<div\b|<!--|\x60{3}[\w-]*\s*$|~~~[\w-]*\s*$)',l) for l in lines):
   state='有据排除/语法归并';reason='标题、锚、表分隔或代码围栏自身无独立知识'
  elif re.fullmatch(r'(?:\s*(?:[-*]\s*)?\[[^]]+\]\([^)]+\)[,.\s·]*)+',flat):
   state='有据排除/语法归并';reason='纯引用/阅读列表；实际技术合同由来源对象独立支撑'
  elif re.search(r'triton\.jit|tl\.(?:load|dot|store)|@gluon|flydsl|hipBLASLt|rocBLAS',flat,re.I) and k!='表行定位':
   state='有据排除/语法归并';reason='此片段的实际编程或调优对象属非目标前端/平台；独立测量、Profiler 或其他卡的来源另计'
  elif k=='表行定位' and flat.startswith('|'):
   first=lo-1
   while first>0 and ls[first-1].lstrip().startswith('|'):first-=1
   cols=[clean(s) for s in ls[first].strip().strip('|').split('|')];vals=[clean(s) for s in flat.strip().strip('|').split('|')]
   if lo-1==first or not any(re.search(r'\d',x) for x in vals):
    if lo-1==first:state='有据排除/语法归并';reason='表头定义坐标，随具名数据行使用'
   elif len(cols)==len(vals) and 1<len(cols)<=12 and all(len(vv)<180 for vv in vals):
    selected=[(c,val)for c,val in zip(cols,vals) if re.search(r'\d',val) and re.search(r'tile|size|warp|thread|bytes?|time|latency|throughput|speed|BW|GB/s|TFLOP|layout|scale|shape|type|stride|align|stage|cluster|occup|cycles?|SM|dim|register|MMA|precision|peak|lat|group|bits?|vector|cache|CC|index|count',c,re.I)]
    if selected and len(vals[0])<80:
     msg='在此旧稿的 '+code(vals[0])+' 行，按其原表头读得 '+', '.join(code(c)+' '+code(vv) for c,vv in selected)+'。不能把文献表中的参考值直接当成眼前部署的测量。'
  elif k=='代码块定位':
   if all(re.match(r'^\s*(?:$|//|#include|#pragma once|from |import |using namespace |[;{}]|\x60{3}|~~~)',l) for l in lines):
    state='有据排除/语法归并';reason='仅导入、命名空间、围栏或空壳语法'
   forms=list(dict.fromkeys(re.findall(r'(?<![\w.])(?:tcgen05|wgmma|mma|ldmatrix|stmatrix|cp|mbarrier|fence|redux|barrier|shfl|ld|st)\.[A-Za-z][A-Za-z0-9_.:]+',flat)))
   if forms and len(forms)<=8:
    recognized=[op for op in forms if op.split('.')[0] in FLAV and len(op)<150]
    if recognized:
     msg='旧稿中的操作和作用域分别为 '+ '；'.join(code(op)+'：'+interpretation(op) for op in recognized)+' 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。'
  if not state.startswith('有据') and not msg:
   # Do not reuse generic parent summaries on grounds of source file alone.
   facts=[]
   for hid in ids:
    h=hsource[hid];rr=history[hid]
    if not rr['primary']:continue
    fact=h['selfwritten_reading'];shared=tokens(flat)&tokens(fact);nums=set(re.findall(r'\b\d+(?:\.\d+)?\b',flat));fn=set(re.findall(r'\b\d+(?:\.\d+)?\b',fact))
    if len(shared)>=3 and nums and nums.issubset(fn) and len(flat)<240:
     facts.append((rr['primary'],fact))
   if len({d for d,t in facts})==1 and facts:tgt=facts[0][0];state='沿同父记录的具名命题交叉待核';reason='技术标识及数值与已写旧记录相同；尚须复核方向和测窗，未以文本相似计入完成'
  if msg:
   scope=hsource[ids[0]]['original_target'] if ids else Path(p).parts[2];key=(p,lo,hi,msg,scope);pgs[trg].setdefault(key,[]).append((i,r['fingerprint']));continue
  out.append([i,p,lo,hi,r['fingerprint'],state,tgt,reason or '有实质叙述/代码，尚未把该区间与主记录内具体语义逐命题对证'])
 oo.close()
 for par,gg in pgs.items():
  if not par.startswith(('programming/','profile/')):continue
  prefix,tag=par.split('#');pr=Path(prefix)
  for j,batch in enumerate(chunks(sorted(gg.items()),65),1):
   pg=pr.with_name(pr.stem+'-'+tag+'-source-observations'+('-'+str(j) if len(gg)>65 else '')+'.md').as_posix();o=[]
   for (p,lo,hi,msg,scope),rr in batch:
    sid='history-'+sh(p+str(lo)+str(hi))[:14];o.append(region(pg,sid)+' **'+esc(scope)+' · '+esc(Path(p).stem)+'**。'+msg+' 原权限位置 '+code('ebce3d75:'+p+'@'+str(lo)+'–'+str(hi))+'。')
    for i,fp in rr:out.append([i,p,lo,hi,fp,'已抽具体原行；其他从句仍须核',pg+'#'+sid,'原历史区间按对象与角色自述；单个窄命题结算'])
   page(pg,'历史原工况 · '+tag+('（'+str(j)+'）' if len(gg)>65 else ''),'这些是旧稿中可以定位到原始物理区间的数值/源例。保留作者年代、卡型或前端范围；现有目标须按相应协议独立复查。','\n\n'.join(o),par);sub(par,link(par,pg,'原工况和例中指令'+('（'+str(j)+'）' if len(gg)>65 else ''))+'。')
 assert len(out)==23198
 dump('r15_b_history_intervals.tsv.gz','r13_line file start end digest state primary basis',sorted(out))
if __name__=='__main__':run()
