from r15_b_publish_core import *
from collections import defaultdict,Counter
def compact(x):return ''.join(x.split()).strip(';')
def run():
 outcomes={r['member']:(r['state'],r['real_primary'])for _,r in rows('r15_b_release_members.tsv.gz')}
 used=defaultdict(list)
 source_ident={}
 for _,r in rows('r15_b_members.tsv.gz'):
  role=r['kind'];vals=r['normalized'];n=r['line'];repo=r['repo'];bl=r['blob'];i=r['member']
  if not bl or not n.isdigit()or not vals or not r['primary']:continue
  if role=='PTX spelling':k='ptx';v=vals.split('；')[0]
  elif role in ('CUDA timing','CUDA operation','CuTe DSL operation','CuTe partition/copy','C++ 调用的实参','Python 工具/测试调用'):k='api';v=vals.split('；')[0].split(' ← ')[0].removeprefix('调用 ').removeprefix('验证/计时入口 ')
  elif role in ('编译期类型绑定','配置常量'):k='bind';v=vals.replace(' → ',' = ')
  elif role=='compile assertion':k='assert';v=vals.removeprefix('该实例通过编译的必要断言 ')
  else:continue
  if not v or any(p in v for p in ('<literal>','[complex','原行表达式')):continue
  st,d=outcomes[i];sig=(repo,bl,int(n),k,compact(v));used[sig].append((i,st,d))
 bytab=defaultdict(dict);data=allrows('r15_b_release_selected_sources.tsv.gz')
 for z in data:
  if z['state']=='pending':bytab[z['table']][int(z['physical'])]=z
 bound=[];unresolved=0
 for tb in ['r11_a_source_facts.tsv.gz','r11_a_remaining_facts.tsv.gz','r11_a_last_facts.tsv.gz']:
  for ln,r in rows(tb):
   if ln not in bytab[tb]:continue
   rec=bytab[tb][ln];repo=r.get('repo')or r.get('fixed_repo');bl=r['blob'];v=r.get('technical_subject')or r.get('operand')or r.get('subject','');ns=r.get('line_intervals') or r.get('original_line')or r.get('line');k={'PTX':'ptx','API':'api','具名 API':'api','实参合同':'api','绑定':'bind','编译门禁':'assert'}.get(r['kind'])
   if not k:continue
   rr=[];allmatch=True
   for n in unpack(ns):
    candidates=used.get((repo,bl,n,k,compact(v)),[])
    if not candidates:allmatch=False;break
    positive=[z for z in candidates if z[1] in ('有正文或有据并入','来源角色已判、无独立运行结论') and z[2]]
    if positive and len({z[2] for z in positive})==1:rr.append((n,positive[0]))
    elif all(z[1]=='待独立义项判读'for z in candidates):rr.append((n,candidates[0]))
    else:allmatch=False;break
   if not allmatch or not rr:continue
   for n,(i,st,d)in rr:bound.append((tb,ln,repo,bl,n,k,v,i,st,d))
   pending=any(z[1][1]=='待独立义项判读' for z in rr)
   if pending:
    rec['decision']='该原记录的全部物理位置均已按同父、同 blob、同物理行及相同操作精确对应 H1；其中仍有 H1 主项未解决，不能用其原索引结清';unresolved+=1
   else:
    ds=list(dict.fromkeys(z[1][2]for z in rr));rec['reader_primary']='|'.join(ds);rec['state']='read' if all(z[1][1]=='有正文或有据并入'for z in rr)else'catalog';rec['decision']='与已核读者主项逐原位同名且同角色；如果只有 API 使用登记，沿用相同的源码证据层'
 dump('r15_b_release_selected_sources.tsv.gz','selector table physical original_anchor state reader_primary decision',(z.values()for z in data));dump('r15_b_release_selector_dependencies.tsv.gz','R11_table physical repo blob code_line evidence_role exact_subject R3_member native_state reader_primary',bound)
 qs={str(i):r['reader_question']for i,r in rows('r11_a_page_shards.tsv.gz')};c=defaultdict(Counter)
 for z in data:c[z['selector']][z['state']]+=1
 dump('r15_b_release_questions.tsv','selector question readable source_role excluded A_owned pending denominator',([k,qs[k],s['read'],s['catalog'],s['out'],s['A'],s['pending'],sum(s.values())]for k,s in sorted(c.items(),key=lambda kv:int(kv[0]))));print('exact bound positions',len(bound),'same pending claims',unresolved,Counter(r['state']for r in data))
if __name__=='__main__':run()
