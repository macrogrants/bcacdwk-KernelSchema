"""Physical source-to-final statement reconciliation. Unknowns stay open; never count routing as writing."""
from r15_b_common import *
def run():
 direct={};bytab={};members={}
 def add(table,keycol,valcol='primary',exist=None):
  if not (D/table).exists():return
  for _,r in rows(table):
   dic=members if keycol=='member' else bytab
   key=r[keycol] if keycol=='member' else (r[keycol],r['source_line'])
   op=r['disposition'];dst=r.get(valcol,'')
   if dst:state='正文或实证归并'
   elif '待核' in op or '另处置' in op or '按旧版' in op or '未携带' in op:state='需继续判读'
   elif any(w in op for w in ('排除','语法','空格','导航')):state='有据排除/语法归并'
   else:state='需继续判读'
   dic[key]=(state,dst,op)
 for t in ('r15_b_assertions.tsv.gz','r15_b_additional_assertions.tsv.gz','r15_b_group8_final.tsv.gz','r15_b_bindings.tsv.gz','r15_b_alias_more.tsv.gz','r15_b_spellings.tsv.gz','r15_b_calls.tsv.gz','r15_b_test_cases.tsv.gz','r15_b_test_bodies.tsv.gz','r15_b_conditions.tsv.gz','r15_b_extra_sites.tsv.gz','r15_b_residual.tsv.gz','r15_b_source_docs.tsv.gz','r15_b_language.tsv.gz','r15_b_concrete.tsv.gz','r15_b_direct_merges.tsv.gz','r15_b_quality_dispositions.tsv.gz','r15_b_terminal_sites.tsv.gz','r15_b_doxygen.tsv.gz','r15_b_macro_tests.tsv.gz','r15_b_python_sites.tsv.gz','r15_b_cpp_sites.tsv.gz','r15_b_reviewed_docs.tsv.gz'):add(t,'member')
 for t in ('r15_b_library_special.tsv.gz','r15_b_special_more.tsv.gz'):add(t,'source_table')
 if (D/'r15_b_target_evidence.tsv.gz').exists():
  for _,r in rows('r15_b_target_evidence.tsv.gz'):
   state='正文或实证归并' if r['primary'] else '需继续判读' if '待核' in r['disposition'] else '有据排除/语法归并'
   bytab['r03_b_target_actions.tsv.gz',r['r03_line']]=(state,r['primary'],r['disposition'])
 for _,r in rows('r15_b_cccl.tsv.gz'):bytab[('r03_b_cccl_ptx.tsv.gz' if r['role']=='definition' else 'r03_b_cccl_ptx_tests.tsv.gz',r['source_line'])]=('正文或实证归并',r['primary'],'同重载/实例化签名的 PTX 家族主行')
 history={r['record']:r for r in allrows('r15_b_historical.tsv')}
 for i,r in rows('r03_b_migration_origins.tsv.gz'):
  if r['record'] in history:
   h=history[r['record']];bytab['r03_b_migration_origins.tsv.gz',str(i)]=('正文或实证归并' if h['primary'] else '有据排除/语法归并',h['primary'],h['disposition'])
 choices={r['input'] for _,r in []};ss=Counter();gg=defaultdict(Counter);pp=defaultdict(Counter);ff=defaultdict(Counter);pending=defaultdict(Counter)
 with gzip.open(D/'r15_b_reconciliation.tsv.gz','wt',compresslevel=4) as stream:
  w=csv.writer(stream,delimiter='\t',lineterminator='\n');w.writerow('member group source physical previous_primary state concrete_primary reason'.split())
  for _,r in rows('r15_b_members.tsv.gz'):
   i=r['member'];p=r['primary'];src=r['input'];j=r['physical'];coords=src,j
   if not p:a=('有据排除/语法归并','',r['prior_disposition'])
   elif coords in bytab:a=bytab[coords]
   elif i in members:a=members[i]
   else:a=('需继续判读','','原筛选命中尚未形成独立核实的正文/有效归并')
   w.writerow([i,r['group'],src,j,p,*a]);ss[a[0]]+=1;gg[r['group']][a[0]]+=1;ff[r['kind'] or src][a[0]]+=1;pp[p][a[0]]+=1
   if a[0]=='需继续判读':pending[(r['group'],r['kind'],r['op'])][r['family']]+=1
 states=['正文或实证归并','有据排除/语法归并','需继续判读']
 for typ,dic in [('group',gg),('kind',ff),('page',pp)]:
  dump('r15_b_balance_'+typ+'.tsv','key published excluded pending total',([k,*[v[x] for x in states],sum(v.values())] for k,v in dic.items()))
 dump('r15_b_open_groups.tsv','group kind operation family physical_open',([*k,f,n] for k,v in sorted(pending.items(),key=lambda z:-sum(z[1].values())) for f,n in v.items()))
 print('H1',dict(ss),'group8',gg['8'],'libraries',pp[KERN+'#libraries'])
if __name__=='__main__':run()
