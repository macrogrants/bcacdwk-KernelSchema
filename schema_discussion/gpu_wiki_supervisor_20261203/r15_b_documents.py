from r15_b_common import *
from r15_b_assert import url,source
from r15_b_profile import table
from r03_b_source import valid_license
from r13_b_routes import excluded
from collections import defaultdict
import bisect
def clean(x):return re.sub(r'\[([^]]+)\]\([^)]+\)',r'\1',x).replace('**','').replace('`','').strip()
def split(l):return [clean(x) for x in l.strip().strip('|').split('|')]
def run():
 already={r['source_line']:r['primary'] for _,r in rows('r15_b_library_special.tsv.gz') if r['source_table']=='r03_b_manual_cells.tsv.gz' and r['primary']};manual=defaultdict(set)
 for i,r in rows('r03_b_manual_cells.tsv.gz'):
  if str(i) in already:manual[r['blob'],int(r['source_line'])].add(already[str(i)])
 pindex={r['member'] for _,r in rows('r15_b_reconciliation.tsv.gz') if r['state']=='需继续判读'};finfo={(r['repo'],r['path']):r['license'] for _,r in rows('r11_a_source_files.tsv.gz')};gr=defaultdict(list);out={};body=defaultdict(dict);final=dict(rows('r03_b_final_units.tsv.gz'))
 for _,r in rows('r15_b_members.tsv.gz'):
  i=r['member'];k=r['kind'];repo=r['repo'];p=r['path'];ln=r['line'];bl=r['blob']
  if i not in pindex:continue
  if r['input']=='r03_b_final_units.tsv.gz':
   z=final[int(r['physical'])];p=z['source'];ln=z['start'];k=z['type'];r['scope']=z['section'];r['normalized']=z['technical_operands']
  if k not in ('authored table','文档量纲线索（需语义核）','版本/类型/数量的条件原句','作者段落中声明的关系','文档工具命令的参数') or not ln.isdigit() or not p:continue
  if len(manual[bl,int(ln)])==1 and k=='authored table':out[i]=('同一手册 blob/原表行的参数/布局/维度已逐列重写',next(iter(manual[bl,int(ln)])));continue
  if excluded(repo,p) or '/prs/' in p or not valid_license(finfo.get((repo,p),'')):out[i]=('排除：原作者、父来源或该资产权利不满足本编程发布范围','');continue
  gr[bl,p].append((i,repo,int(ln),k,r['normalized'],r['scope']))
 for (bl,p),rr in gr.items():
  ls=source(rr[0][1],bl);headings=[(j,clean(l.lstrip('# ')))for j,l in enumerate(ls,1) if re.match(r'^#{1,6}\s',l)]
  for i,repo,n,kind,v,sc in rr:
   line=ls[n-1].strip();idx=bisect.bisect_right(headings,(n,chr(0x10ffff)))-1;h=headings[idx][1] if idx>=0 else '';ctx=' '.join(ls[max(0,n-4):n+2]);header=None;m='';bucket='manual'
   if kind=='authored table' and line.startswith('|'):
    j=n-1
    while j and ls[j-1].lstrip().startswith('|'):j-=1
    header=split(ls[j]);cells=split(line)
    if len(header)==len(cells):cols=dict(zip(header,cells))
    else:cols={}
    if re.search(r'Triton|FlyDSL|Gluon|ROCm|TileLang|PPU',h,re.I):out[i]=('排除：表所在具体实验节使用非目标实现，整核对比无独立设备计量','');continue
    if any('Compute Capability' in c for c in cols) and any('Toolkit' in c for c in cols):
     gpu=next((val for c,val in cols.items() if c in ('GPU','Device','Product')),cells[0]);cc=next(val for c,val in cols.items() if 'Compute Capability' in c);tk=next(val for c,val in cols.items() if 'Toolkit' in c)
     if tk:m=code(gpu)+' 在这个版本的 CUTLASS 兼容表列 CC '+code(cc)+'，最低 CUDA Toolkit 为 '+code(tk)+'。该表说明所列库版本的构建前提，未指定部署实例的启用资源。';bucket='compatibility'
     else:m=code(gpu)+' 在此版表中列 CC '+code(cc)+'，最低 Toolkit 单元为空；不能给当前工件补取一个版本。';bucket='compatibility'
    elif any('FFPA' in c for c in cols) and any('SDPA' in c for c in cols):
     val=next(v for c,v in cols.items() if 'FFPA' in c and 'SDPA'in c);meta='，'.join(k+'='+v for k,v in cols.items() if k in ('Case','dtype','Nq/Nkv'))
     if re.search(r'CUDA|CuTe|CUTLASS',h,re.I):
      m=code(h)+'，'+meta+'。作者整核 FFPA/SDPA 的成对时间为 '+code(val)+'；该时间须随本实现与形状解释，无法定位单一硬件指令。';bucket='benchmark'
     else:out[i]=('排除：整核榜行没有可独立证明的准入实现；无同一 launch 指令/硬件读数','');continue
    elif cols and len(cols)<=16:
     label=cells[0];qs=[(a,b)for a,b in cols.items() if b and re.search(r'\d',b) and len(b)<80 and not re.search('ranking|speedup|rank|best',a,re.I)]
     if not qs and not re.search(r'mma|tma|warp|thread|tile|scale|datatype|layout',h,re.I):out[i]=('排除：该表是无独立 GPU 参数的说明、目录或整核排名','');continue
     if qs and len(label)<90:
      m=code(label)+' 在 '+code(h or Path(p).stem)+' 的该行给出 '+', '.join(code(a)+' '+code(b) for a,b in qs)+'。各列沿用原表的单位与实验层级。'
   if not m:
    if re.search(r'(^|/)(CONTRIBUTING|CHANGELOG|LICENSE|CITATION|AGENTS|CLAUDE)(?:\.|/)|\.github/|/ci/|/docs/contributing|/devcontainer',p,re.I) and not re.search(r'(__CUDA_ARCH__|cuda\w+\(|warp size|shared memory|mbarrier|global memory|dtype)',line,re.I):
     out[i]=('排除：原段是贡献指南、工程维护、版本标题、依赖清单或机器配置说明，不含独立 GPU 合同','');continue
    if len(line)<4 or line.startswith(('.. toctree','.. include','# ','## ','### ','#### ')) or re.fullmatch(r'\[[^]]+\]\([^)]+\)[.!]?',line) or re.fullmatch(r'[-| :]+',line):
     out[i]=('排除：标题、空格、表分隔线或纯跳转，不构成独立技术命题','');continue
    if repo=='.' and re.search(r'workflow|agent|skills/|docs/|schema|eval',p,re.I) and not re.search(r'cudaEvent|sm__|dram__|mbarrier|launch__|TCGEN|cp\.async|__CUDA_ARCH__',line,re.I):
     out[i]=('排除：原段服务于框架工程或运行记录管理，数值与关系不属于独立 GPU 计量或实现合同','');continue
    if re.search(r'(?i)\b(includes?|maintainers?|contributor|documentation|see also|see the|tutorial|release notes)\b',line) and not re.search(r'\b(?:requires?|must|cannot|only|at least|at most|default|latency|throughput|bytes|cycles|alignment)\b',line,re.I):
     out[i]=('排除：链接/文档组织或作者指向外部资料，没有在本段给出可用 GPU 条件','');continue
   if not m:continue
   sg=(m,p,bl,n);body[bucket].setdefault(sg,[]).append((i,repo))
 for b,gg in body.items():
  par=KERN+'#libraries'
  for j,items in enumerate(chunks(sorted(gg.items()),75),1):
   pg=KERN.replace('target-selection','library-'+b+'-table-conditions'+('-'+str(j) if len(gg)>75 else ''));o=[]
   for (m,p,bl,n),rr in items:
    sid='data-'+sh(bl+p+str(n))[:14];o.append(region(pg,sid)+' '+m+' [定版表行]('+url(rr[0][1],p,n)+')')
    for i,repo in rr:out[i]=('已写：真实表头、对象、工况与数值/空缺含义',pg+'#'+sid)
   page(pg,{'compatibility':'CUTLASS 的 GPU/CC 与最低 Toolkit','benchmark':'原库实现的形状与整核测窗','manual':'固定文档中的配置与量纲'}[b]+('（'+str(j)+'）' if len(gg)>75 else ''),'这些原行分别属于库的支持声明、布局/配置或作者实验。识别完整表头和目标后再使用；相对排名不提供独立性能归因。','\n\n'.join(o),par);sub(par,link(par,pg,real_title(pg))+'。')
 dump('r15_b_source_docs.tsv.gz','member disposition primary',([i,*v] for i,v in sorted(out.items(),key=lambda z:int(z[0]))))
if __name__=='__main__':run()
