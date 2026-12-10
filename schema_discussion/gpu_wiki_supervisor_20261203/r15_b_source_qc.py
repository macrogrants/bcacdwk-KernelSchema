from r15_b_common import *
from r15_b_assert import source,url
from r15_b_alias_more import args
from r15_b_syntax import cpp,tx
from collections import defaultdict
import re
def original(repo,bl,n,alias,ls=None):
 ls=source(repo,bl) if ls is None else ls;body=' '.join(re.sub(r'//.*$','',x).strip() for x in ls[n-1:n+80]);m=re.search(r'\busing\s+'+re.escape(alias)+r'\s*=\s*(.+?);',body)
 if not m:return None
 return ' '.join(re.sub(r'/\*.*?\*/','',m[1]).split())
def builder(v,alias):
 mat=args(v)
 if not mat:return ''
 name,a=mat;f=v.split('<',1)[0]
 if name=='CollectiveBuilder':
  if 'epilogue::' in f and len(a)>=14:
   ra='累加 '+code(a[5])+'，epilogue 计算 '+code(a[6])+'；C '+code(a[7])+'（'+code(a[8])+'，元素对齐 '+code(a[9])+'），D '+code(a[10])+'（'+code(a[11])+'，元素对齐 '+code(a[12])+'）；调度 '+code(a[13])
   if len(a)>14:ra+='，融合回调 '+code(a[14])
   return '回写以 '+code(a[0])+' / '+code(a[1])+' 为目标与操作类。MMA tile '+code(a[2])+'、cluster '+code(a[3])+'，回写 tile '+code(a[4])+'。'+ra+'。'
  isconv='conv::' in f
  if len(a)>=(14 if isconv else 13):
   y=1 if isconv else 0
   return ('卷积 '+code(a[2]) if isconv else 'GEMM')+' 选 '+code(a[0])+' / '+code(a[1])+'。A 为 '+code(a[2+y])+'，采用 '+code(a[3+y])+'、元素对齐 '+code(a[4+y])+'；B 为 '+code(a[5+y])+'，采用 '+code(a[6+y])+'、对齐 '+code(a[7+y])+'。累加器 '+code(a[8+y])+'；tile '+code(a[9+y])+'、cluster '+code(a[10+y])+'、级数策略 '+code(a[11+y])+'、调度 '+code(a[12+y])+'。'
 return ''
def qc():
 pri='r15_b_conditions.tsv.gz';sl={};allpub={};src=defaultdict(dict);changed=0
 for filename in (pri,'r15_b_alias_more.tsv.gz'):
  for _,r in rows(filename):
   d=r['primary']
   if d:allpub[r['member']]=d
 for _,r in rows('r15_b_members.tsv.gz'):
  i=r['member'];dest=allpub.get(i)
  if not dest or not r['line'].isdigit() or r['kind'] not in ('编译期类型门类','编译期类型绑定'):continue
  alias,sep,_=r['normalized'].partition(' → ')
  if not sep:continue
  if 'Collective' not in alias and 'CollectiveBuilder' not in r['normalized']:continue
  if not (v:=original(r['repo'],r['blob'],int(r['line']),alias)):continue
  if not (desc:=builder(v,alias)):continue
  page,frag=dest.split('#');src[page][frag]=desc
 for p,rr in src.items():
  txt=(W/p).read_text();ls=txt.splitlines()
  for n,l in enumerate(ls):
   if '<a id="' not in l:continue
   a=l.split('<a id="',1)[1].split('"',1)[0]
   if a not in rr:continue
   loc=l.rfind(' [')
   if loc<0:continue
   # Existing text may describe other bindings on the same row; only replace direct single-purpose builder paragraphs.
   if ('conditional-types' in p or 'operand-bindings' in p):continue
   ls[n]=region(p,a)+' '+rr[a]+l[loc:];changed+=1
  put(p,'\n'.join(ls))
 # Repair formatting errors from old Doxygen reader: the optional diagnostic string isn't compared with the integer.
 for p in (W/'programming').rglob('*.md'):
  text_=p.read_text();x=text_.replace('0,<literal>','0').replace('0, <literal>','0').replace('；逐分支见 r03_b_实取.md。','。').replace('H1 r03_b_sm103_tests.tsv 的 VS32 工况按其本身 commit 单列。','VS32 测试按该版源码另列。').replace('。。','。')
  if x!=text_:p.write_text(x)
 print('recovered exact builder rows',changed,flush=True)
if __name__=='__main__':qc()
