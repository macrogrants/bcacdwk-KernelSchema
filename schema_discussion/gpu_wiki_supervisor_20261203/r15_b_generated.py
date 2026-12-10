from r15_b_common import *
from r15_b_assert import source,url
from r15_b_calls import CUDA_RULE
from r15_b_primitives import FLAV,interpretation
from bs4 import BeautifulSoup
from collections import defaultdict
def run():
 tab=dict(rows('r03_b_doxygen_facts.tsv.gz'));search={r['member'] for _,r in rows('r15_b_reconciliation.tsv.gz') if r['state']=='需继续判读'};chosen=defaultdict(list);out=[];pgs=defaultdict(list)
 for _,r in rows('r15_b_members.tsv.gz'):
  if r['input']=='r03_b_doxygen_facts.tsv.gz' and r['member'] in search:
   z=tab[int(r['physical'])];chosen[z['doc_blob']].append((r['member'],z))
 for bl,lst in chosen.items():
  repo=lst[0][1]['canonical_repo'];soup=BeautifulSoup('\n'.join(source(repo,bl)),'html.parser');dox={}
  for a in soup.find_all('a'):
   line=a.get('id') or a.get('name') or ''
   if re.fullmatch(r'l\d+',line):dox[line]=a.parent.get_text(' ',strip=True)
  for i,z in lst:
   anchor=z['source_line_anchor'];old=dox.get(anchor,'');path=z['generated_source_path'];k=z['kind'];v=z['value'];scope=z['conditions'];p=PTXC.replace('operand-and-synchronization-contracts','archived-header-instruction-forms') if k=='PTX spelling' else CUDA.replace('launch-and-data-movement','archived-library-calls')
   if not old:out.append((i,'待核：归档 HTML 此行未能渲染',''));continue
   if k=='PTX spelling':
    form=v.split('；')[0];base=form.split('.')[0]
    if base not in FLAV:out.append((i,'待核：旧指令拼写需要具体操作语义',''));continue
    msg='归档源例使用 '+code(form)+'。'+interpretation(form)
   elif k=='CUDA launch':
    mm=re.search(r'kernel=(.*?); launch operands=(.*)',v);msg='被发射的函数为 '+code(mm[1])+'，其 grid、block 及显式动态 shared/stream 依次为 '+code(mm[2])+'。省略项沿用该版 CUDA 启动默认，整核执行仍需对应目标的记录。' if mm else ''
   elif k=='CUDA operation':
    f=v.split('；')[0].removeprefix('调用 ');act=CUDA_RULE.get(f)
    if not act:out.append((i,'待核：旧 CUDA helper 的精确操作待确认',''));continue
    msg=code(f)+'：'+act[0]+'。旧行中可辨的调用形态只属于这份头的内嵌版本。'
   else:continue
   a='old-'+sh(bl+path+anchor+msg)[:13];loc=url(repo,path,1).split('#')[0]+'#'+anchor
   pgs[p].append(region(p,a)+' '+code(scope)+'。'+msg+' ['+Path(path).name+' '+anchor+']('+loc+')');out.append((i,'已写：实际旧 Doxygen 行 ID 与自身源版本',p+'#'+a))
 for p,o in pgs.items():
  par=PTXC+'#operands' if p.startswith('programming/ptx/') else CUDA+'#dispatch';page(p,'归档 CUTLASS 生成头 · '+('指令形式' if p.startswith('programming/ptx/') else 'CUDA 调用与发射几何'),'固定仓中 Doxygen 的内嵌源片段自带行号。以下结论取自这个旧版页面；当前同名头或新版本的二进制需独立核对。','\n\n'.join(dict.fromkeys(o)),par);sub(par,link(par,p,real_title(p))+'。')
 dump('r15_b_doxygen.tsv.gz','member disposition primary',out)
if __name__=='__main__':run()
