from r15_b_common import *
from r15_b_assert import url
from collections import defaultdict
def run():
 jobs=defaultdict(dict)
 for i,r in rows('r13_b_questions.tsv.gz'):
  for ln in unpack(r['physical_underlying_starts']):jobs[r['underlying_table']][ln]=(r['physical_r11_selector'],r['primary'],r['disposition'])
 exact={};site=defaultdict(list)
 for _,r in rows('r15_b_reconciliation.tsv.gz'):
  if r['concrete_primary'] or r['state']=='有据排除/语法归并':exact[r['member']]=(r['concrete_primary'],r['state'],r['reason'])
 # Physical parent/blob/line plus a semantic token: two unrelated facts on the same line cannot match silently.
 for _,r in rows('r15_b_members.tsv.gz'):
  i=r['member'];bl=r['blob'];repo=r['repo'];n=r['line']
  if i not in exact or not bl or not n.isdigit():continue
  prim,state,why=exact[i];k=r['kind'];val=r['normalized'];fn=val.split('；')[0].replace('调用 ','').replace('验证/计时入口 ','')
  tokens=set(re.findall(r'[A-Za-z_][\w.:]*|\b\d+\b',val));site[repo,bl,int(n)].append((k,fn,tokens,prim,state,why))
 owners={r['uid']:r['primary'] for r in allrows('r15_b_ath_published.tsv')};hist={r['record']:r for r in allrows('r15_b_historical.tsv')};rep={r['member']:r['primary'] for r in allrows('r15_b_public_reports.tsv')};h3={r['r11_line']:r['primary'] for r in allrows('r15_b_h3_published.tsv')};op={r['source_line']:r['primary'] for r in allrows('r15_b_operator_contracts.tsv')};bind={r['id']:r for r in allrows('r15_a_cross_published.tsv')};specific={(r['table'],int(r['physical'])):r for r in allrows('r15_b_R11_specific.tsv.gz')};specific.update({(r['table'],int(r['physical'])):r for _,r in rows('r15_b_R11_atoms.tsv.gz')}) if (D/'r15_b_R11_atoms.tsv.gz').exists() else None;targ={r['r03_line']:r for r in allrows('r15_b_target_evidence.tsv.gz')}
 matrix=defaultdict(list)
 for _,r in rows('r15_b_builds.tsv'):matrix[r['toolkit'].split()[0],r['form']].append(r['primary'])
 out=[];c=defaultdict(Counter)
 for tab,js in jobs.items():
  for ln,r in rows(tab):
   q,p,why=js[ln];d='';stage='需继续判读';reason=why
   if not p:stage='已排除或仅定位'
   elif p.startswith(('hardware/','microbench/')):stage='原类负责';d=p
   elif tab=='r11_a_operators.tsv':d=op[str(ln)]
   elif tab=='r11_a_ath.tsv':d=owners[r['atom']]
   elif tab=='r11_a_history.tsv':
    x=hist[r['record']];d=x['primary'];reason=x['disposition'];stage='已排除或仅定位' if not d else stage
   elif tab=='r11_a_h3.tsv':
    if str(ln) in h3:d=h3[str(ln)]
   elif tab=='r11_a_cccl.tsv':d=WRAP+'#'+r['family'].replace('_','-')
   elif tab=='r11_a_real_kernels.tsv':d=rep[r['original_report']]
   elif tab=='r11_a_manual.tsv':d=PTXC+'#operands' if r['authority'].startswith('PTX') else SASS+'#opcode-model';reason='该章或 opcode 以原名作为独立正文行'
   elif tab=='r11_a_build_matrix.tsv':
    key=r['toolkit'].split()[0],r['form'];xx=set(matrix.get(key,[]));d=next(iter(xx)) if len(xx)==1 else '';reason='按该 toolkit、形式和三种目标匹配同一专题；如形式存在不同实参则续核'
   elif (tab,ln) in specific:
    x=specific[tab,ln];d=x['primary'];stage='需继续判读' if x['status']=='待核' else '已排除或仅定位' if not d else stage;reason=x['reason']
   elif tab=='r11_a_r10_resolution.tsv' and r['id'] in bind:
    x=bind[r['id']];d=x['primary'];reason=x['disposition'];stage=stage if d else '已排除或仅定位'
   elif tab=='r11_a_targets.tsv.gz':
    x=targ[r['R3_target_row']];d=x['primary'];reason=x['disposition'];stage='已排除或仅定位' if not d and '待核' not in reason else stage
   elif (tab,ln) in specific:
    x=specific[tab,ln];d=x['primary'];stage='需继续判读' if x['status']=='待核' else '已排除或仅定位' if not d else stage;reason=x['reason']
   else:
    bl=r.get('blob');repo=r.get('repo') or r.get('fixed_repo');ls=r.get('line_intervals') or r.get('original_line') or r.get('line');subject=r.get('technical_subject') or r.get('operand') or ''
    if ls and bl and repo and subject:
     tokens=set(re.findall(r'[A-Za-z_][\w.:]*|\b\d+\b',subject));dests=[];disps=set();match=True
     for n in unpack(ls):
      cand=site.get((repo,bl,n),[]);a1=[]
      for k,fn,t,mark,st,wh in cand:
       if tokens and tokens.issubset(t) or subject==fn or subject in t:a1.append((mark,st,wh))
      if not a1:match=False;break
      priorities={item[0] for item in a1 if item[0]}
      if len(priorities)>1:match=False;break
      if priorities:dests.append(next(iter(priorities)))
      elif len({j[1] for j in a1})==1:disps.add(a1[0][2])
     if match and dests and not disps:
      d='|'.join(dict.fromkeys(dests));reason='所有被聚合的物理行都匹配同父/同 blob/相同具名操作及实际正文'
     elif match and not dests and disps:
      stage='已排除或仅定位';reason='；'.join(sorted(disps))
   if d and stage!='原类负责':stage='正文或实证归并'
   out.append([q,tab,ln,p,stage,d,reason]);c[q][stage]+=1
 dump('r15_b_selector_sources.tsv.gz','selector source_table physical prior_primary state concrete_primary reason',out)
 sh={str(i):r for i,r in rows('r11_a_page_shards.tsv.gz')};sts=['正文或实证归并','原类负责','已排除或仅定位','需继续判读']
 dump('r15_b_selector_counts.tsv','selector reader_question formal published transfer excluded pending',([q,sh[q]['reader_question'],sum(v.values()),*[v[k] for k in sts]] for q,v in sorted(c.items(),key=lambda x:int(x[0]))))
 print(len(out),len(c),Counter(r[4] for r in out))
if __name__=='__main__':run()
