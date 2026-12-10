from collections import defaultdict,Counter
from pathlib import Path
from r13_b_catalog import *
from r09_b_common import dump
import re,os,csv,gzip,hashlib,json
W=Path(os.environ.get('R15_B_RENDER_ROOT',str(D/'r15_b_evidence_pages/gpu_wiki')));OLD=D/'r13_b_pages';SAMPLE=D/'r14_sample/gpu_wiki'
def allrows(n):return [r for i,r in rows(n)]
def slug(s):return re.sub('[^a-z0-9-]+','-',s.lower()).strip('-')
def sh(s):return hashlib.sha256(s.encode()).hexdigest()
def esc(s):return str(s).replace('|','&#124;').replace('\n',' ').strip()
def code(s):return '`'+esc(s)+'`'
def link(src,dest,label):
 p,_,f=dest.partition('#');return '['+label+']('+os.path.relpath(p,Path(src.partition('#')[0]).parent)+(('#'+f) if f else '')+')'
def put(n,t):
 p=W/n;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(t.rstrip()+'\n')
def append(n,t):
 p=W/n;p.write_text(p.read_text().rstrip()+'\n\n'+t.strip()+'\n')
def sub(anchor,t):
 p,f=anchor.split('#');s=(W/p).read_text();m=re.search(r'<a id="'+re.escape(f)+'"></a>',s);assert m,anchor
 end=s.find('<a id="',m.end());end=len(s) if end<0 else end
 # Place after the current paragraph, before subsequent navigation.
 s=s[:end].rstrip()+'\n\n'+t.strip()+'\n\n'+s[end:];put(p,s)
def page(n,title,intro,body,parent):
 put(n,'# '+title+'\n\n'+intro+'\n\n'+body+'\n\n'+link(n,parent,'返回'+title.split('·')[0]+'专题')+' · '+link(n,'README.md','GPU Wiki 目录'))
def region(n,start):return f'<a id="{start}"></a>'
def real_title(n):return (W/n).read_text().splitlines()[0][2:]
def chunks(seq,num):
 for i in range(0,len(seq),num):yield seq[i:i+num]
def init():
 for p in OLD.rglob('*.md'):
  rel=str(p.relative_to(OLD))
  if rel=='README.md':continue
  orig=p.read_text();orig=re.sub('^编辑原证索引。.*$','',orig,flags=re.M)
  orig=orig.replace('H5 编排读稿。内部合同与 ATH 正式接口材料沿用原受众。','')
  sm=SAMPLE/rel
  if sm.exists():
   s=sm.read_text(); ids=set(re.findall('<a id="([^"]+)">',s))
   for m in re.finditer(r'(<a id="([^"]+)"></a>.*?)(?=<a id="|\Z)',orig,flags=re.S):
    if m[2] not in ids:s+='\n'+m[1].strip()+'\n'
  else:s=orig
  s='\n'.join(l for l in s.splitlines() if not l.strip().startswith('编辑原证索引。'));put(rel,s)
 for p in OLD.rglob('*.md'):
  rel=str(p.relative_to(OLD))
  if rel!='README.md':append(rel,link(rel,'README.md#by-tool' if rel.startswith('profile') else 'README.md#by-problem','返回 GPU Wiki 目录'))
 for _,r in rows('r13_b_cross.tsv'):
  a1,b1=r['A_section'],r['B_section']
  sub(b1,link(b1,a1,r['relation'])+'。'+r['identity_or_limit']+'。')
if __name__=='__main__':init()
