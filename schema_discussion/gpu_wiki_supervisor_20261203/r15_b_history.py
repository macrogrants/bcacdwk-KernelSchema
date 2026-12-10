from r15_b_common import *
from r03_b_source import Objects,LIVE
from r15_b_profile import table
from urllib.parse import quote
def run():
 facts={r['history_id']:r for r in allrows('r11_a_history.tsv')};olds={r['record_id']:r for r in allrows('r03_b_records.tsv')};codes=Objects(LIVE)
 store=defaultdict(dict);decisions=[];obj={}
 for i,r in rows('r13_b_history.tsv.gz'):
  h=r['id'];fact=facts[h];doc=olds[r['record']]
  p0=r['primary']
  if not p0:
   decisions.append([h,i,r['record'],r['original_path'],r['line_interval'],r['disposition'],'']);continue
  if doc['old_blob'] not in obj and r['line_interval']!='固定 gitlink':obj[doc['old_blob']]=codes.read(doc['old_blob']).splitlines()
  pos=r['line_interval'];snippet=''
  if re.fullmatch(r'\d+-\d+',pos):
   lo,hi=map(int,pos.split('-'));ss=obj[doc['old_blob']][lo-1:hi];assert len(ss)==hi+1-lo;snippet=sh('\n'.join(ss))
  k=(r['original_scope'],r['original_path'],fact['selfwritten_reading'])
  val=store[p0].setdefault(k,{'ids':[],'pub':[],'range':[]});val['ids'].append(h);val['pub'].append((r['original_rev'],pos,h));val['range'].append((r['original_path'],pos,snippet))
 for p0,g in store.items():
  pg,tag=p0.split('#');title=({'memory':'布局、向量化与地址','correctness':'边界与输出验证','implementation':'实现选择','scheduling':'调度、状态与同步'}.get(tag,'已有卡的测法'))
  n=pg.replace('.md','-'+tag+'.md');out=[]
  for (scope,path,fact),group in sorted(g.items()):
   refs=group['pub'];rid=group['ids'][0];trg=n+'#'+rid.lower()
   out.append(region(n,rid.lower())+'\n\n### '+esc(Path(path).stem)+' · '+esc(scope))
   out.append(fact)
   citations=[]
   for rev,lines,h in refs:
    sr=ranges=lines.split(',')[0].replace('-','-L')
    if (rev,lines) not in citations:
     citations.append((rev,lines))
    decisions.append([h,next(i for i,r in rows('r13_b_history.tsv.gz') if r['id']==h),facts[h]['record'],path,lines,'按原版作者观察自述或同源同义项归并',trg])
   out.append('原作者位置 '+', '.join('`'+rv[:8]+'/'+path+'，'+l+' 行`' for rv,l in citations)+'。')
  page(n,title+' · 按原工作负载查旧卡经验','旧稿是原作者的历史观察。按下面每条的卡、前端、形状和实现条件选用；改目标后须重做相同的输出或计时检验。仅供有权访问固定历史树的读者，原图、原稿与私有材料留原处。','\n\n'.join(out),p0);sub(p0,link(p0,n,'逐原题的'+title)+'。')
 codes.close();dump('r15_b_historical.tsv','history_id R13_row record source physical_interval disposition primary',sorted(decisions));assert len(decisions)==851
if __name__=='__main__':run()
