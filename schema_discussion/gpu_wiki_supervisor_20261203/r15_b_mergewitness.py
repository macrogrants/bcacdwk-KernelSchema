from r15_b_common import *
from collections import defaultdict
def tx(s):return set(re.findall(r'[a-zA-Z_][\w:]*|\b\d+\b',s))
def short(s):
 return re.sub(r'^.*(?:::|\.)','',re.split(r'[<(\s]',s.strip())[0])
def run():
 earlier={};coords={};needed=set();out={}
 for _,r in rows('r15_b_reconciliation.tsv.gz'):
  i=r['member']
  if r['state']=='需继续判读':needed.add(i)
  else:earlier[i]=(r['state'],r['concrete_primary'],r['reason']);coords[r['source']+':'+r['physical']]=i
 for _,r in rows('r13_b_merges.tsv.gz'):
  i=r['r11_member_line'];base=coords.get(r['eligible_physical_source'])
  if i not in needed or not base or base==i:continue
  state,dst,reason=earlier[base];out[i]=('合并同 R3 身份 '+r['R3_identity']+'，合格实际主位置 '+base+'。'+reason,dst)
 # R11 original same site, token and evidence role; exports only own written operating-contract rows.
 unique={(r['table'],int(r['physical'])):r for _,r in rows('r15_b_R11_atoms.tsv.gz')};sites=defaultdict(list)
 for tab in ('r11_a_source_facts.tsv.gz','r11_a_remaining_facts.tsv.gz','r11_a_last_facts.tsv.gz'):
  for j,r in rows(tab):
   u=unique.get((tab,j))
   if not u:continue
   repo=r.get('repo') or r.get('fixed_repo');bl=r['blob'];lines=r.get('line_intervals') or r.get('original_line') or r.get('line');subj=r.get('technical_subject') or r.get('operand') or r.get('subject');kind=r['kind']
   for n in unpack(lines):sites[repo,bl,n].append((subj,kind,u['status'],u['reason'],u['primary'],tab+':'+str(j)))
 for _,r in rows('r15_b_members.tsv.gz'):
  i=r['member'];n=r['line']
  if i not in needed or i in out or not n.isdigit():continue
  choices=[];v=r['normalized'];term=r['op'];kind=r['kind']
  for subj,kt,st,why,dst,origin in sites.get((r['repo'],r['blob'],int(n)),[]):
   if kind in ('C++ 调用的实参','模板选取/显式参数','CuTe DSL operation','Python 工具/测试调用','CuTe partition/copy','CUDA operation','reference check') and kt in ('API','具名 API','实参合同'):
    a=v.split('；')[0].split(' ← ')[0].replace('验证/计时入口 ','').replace('调用 ','').strip()
    if not (a==subj or short(a)==short(subj) and (subj in v or len(short(a))>7)):continue
   elif kind in ('编译期类型绑定','配置常量','具名类型关系') and kt in ('绑定','类型关联'):
    if not tx(subj).issubset(tx(v)) or len(tx(subj))<2:continue
   elif kind in ('compile assertion','测试/运行检验片段') and kt=='编译门禁':
    if not tx(subj).issubset(tx(v)) or len(tx(subj))<2:continue
   else:continue
   choices.append((why,dst,origin))
  if choices and len({x[1] for x in choices})==1:
   why,dst,origin=choices[0];out[i]=('同父锁、同 blob 和源码行、同具名接口与操作种类。'+why+'；'+origin,dst)
 dump('r15_b_direct_merges.tsv.gz','member disposition primary',([i,*v]for i,v in sorted(out.items(),key=lambda x:int(x[0]))))
 print(len(out))
if __name__=='__main__':run()
