from r15_b_publish_core import *
from r15_b_assert import source
from r13_b_routes import excluded
from collections import defaultdict
import re,itertools
def labels(s):return re.sub(r'<a\s+.*','',s).replace('**','').strip()
def run():
 versions=defaultdict(list)
 for r in allrows('r03_b_manual_versions.tsv'):
  if not excluded(r['repo'],r['path']) and '/prs/'not in r['path']:versions[r['blob']].append(r)
 gr=defaultdict(dict);cells=defaultdict(list)
 for i,r in rows('r03_b_manual_cells.tsv.gz'):
  if r['blob']not in versions or 'blackwell_functionality.md'not in r['source_path']:continue
  k=r['blob'],r['source_path'],int(r['table_header_line']),int(r['source_line']),labels(r['row_key'])
  gr[k][labels(r['column'])]=labels(r['typed_value']);cells[k].append(i)
 by=defaultdict(lambda:defaultdict(list));other=defaultdict(lambda:defaultdict(list));rowsout=[];provenance={};out=[]
 for k,fields0 in gr.items():
  bl,path,header,ln,obj=k;v=min(versions[bl],key=lambda v:(v['repo']!='reference-projects/cutlass',len(v['repo'])));ls=source(v['repo'],bl);caption=next((labels(l) for l in reversed(ls[max(0,header-8):header])if re.match(r'\*\*Table\s+\d+',l)),'')
  if not caption:continue
  title=caption.split(':',1)[-1].strip();title=re.split(r' \((?:Rows|All rows)',title)[0]
  provenance[bl]=(v['repo'],v['rev'],path)
  if 'Mma Tile Shape' in fields0 and all(t in fields0 for t in ('TN','TT','NT','NN','Dispatch Policy')):
   shape=fields0['Mma Tile Shape'].replace(' ','');s=shape.split('x',2)
   if len(s)!=3 or any(not x.isdigit() for x in s[:2]):continue
   x=(obj,fields0.get('1/2 SM',''),fields0['Dispatch Policy'],tuple(t for t in ('TN','TT','NT','NN')if fields0[t]=='Y'),s[2]);by[bl,title,x][int(s[0]),int(s[1])].append(k)
  elif 'A Type'in fields0 and 'B Type'in fields0 and fields0.get('Target tcgen05.mma.kind'):
   x=tuple(fields0.get(a,'') for a in ('Dense / Sparse','AB Layout','A Alignment','B Alignment','Target tcgen05.mma.kind'));other[bl,title,x][fields0['A Type'],fields0['B Type']].append(k)
 def ranges(a):
  vs=sorted(set(a));return ','.join(map(str,vs))
 modules={}
 for logical,source_rows in by.items():
  bl,topic,x=logical;ns_by_m=defaultdict(set)
  for m,n in source_rows:ns_by_m[m].add(n)
  m_by_n=defaultdict(set)
  for m,ns in ns_by_m.items():m_by_n[tuple(sorted(ns))].add(m)
  shape='；'.join('M='+ranges(ms)+'、N='+ranges(ns) for ns,ms in sorted(m_by_n.items()))
  sign=(topic,*x,shape);modules.setdefault(sign,[]).append((bl,[k for v in source_rows.values() for k in v]))
 compatible={}
 for (bl,topic,x),pairs in other.items():
  # Never multiply independent A/B sets unless the full pair rectangle was actually present.
  ag=defaultdict(set)
  for a,b in pairs:ag[a].add(b)
  bg=defaultdict(set)
  for a,bs in ag.items():bg[tuple(sorted(bs))].add(a)
  pairing='；'.join('{'+', '.join(sorted(aa))+'} × {'+', '.join(bs)+'}' for bs,aa in sorted(bg.items()))
  sign=(topic,*x,pairing);compatible.setdefault(sign,[]).append((bl,[k for v in pairs.values()for k in v]))
 p='programming/cute-cpp/blackwell-gemm-layout-support.md';par=CPP+'#versioned-sources';sections=[]
 def citation(src):
  labels1=[];first=src[0]
  for bl,kk in src:
   repo,rev,path=provenance[bl];ln=min(k[3]for k in kk);labels1.append((rev,repo,path,ln))
  labels1.sort(key=lambda z:(z[1]!='reference-projects/cutlass',z[0]));rev,repo,path,ln=labels1[0]
  return orig(repo,path,ln,ln,'据 '+rev[:8]) if len({z[0]for z in labels1})==1 else orig(repo,path,ln,ln,'代表 '+rev[:8])+' 等 '+str(len({z[0]for z in labels1}))+' 个定版正文'
 def identify(src,dest):
  for bl,kk in src:
   for k in kk:
    for i in cells[k]:out.append((i,k[0],k[1],k[2],k[3],dest))
 def topiclabel(s):
  s=s.replace('Valid Tile Shapes and Dispatch Policies for ','').replace('Valid Tile Shapes for ','').replace(' of SM120 GEMMs','（SM120）').replace('Valid Data Type, Alignment, and Layout Combinations For ','').replace('Valid Data Type, Alignment, and Layout Combinations for ','')
  return s.replace('legacy types','常规输入格式').replace('MMAs with Legacy Types','常规 MMA').replace('Narrow Precision MMAs Without Block Scaling','不带 block scale 的窄精度 MMA').replace('Block Scaled Narrow Precision MMAs','带 block scale 的窄精度 MMA')
 for topic in sorted({key[0] for key in compatible}):
  li=[]
  for key,src in sorted(compatible.items()):
   if key[0]!=topic:continue
   _,density,layouts,al,bl,kind,pairs=key;sid='alignment-'+sh(str(key))[:12]
   li.append([region(p,sid)+esc(pairs),density,esc(layouts),esc(al)+' / '+esc(bl),code(kind),citation(src)]);identify(src,p+'#'+sid)
  sections+=['## '+topiclabel(topic)+'：输入与对齐',table(['实际出现的 A × B 类型组合','稠密性','A/B 布局','A / B 元素对齐','kind','原版本'],li)]
 p2='programming/cute-cpp/blackwell-mainloop-tiles.md';shapes=[]
 for topic in sorted({k[0]for k in modules}):
  li=[]
  for key,src in sorted(modules.items()):
   if key[0]!=topic:continue
   _,dense,sm,sched,formats,kdim,shape=key;sid='tile-'+sh(str(key))[:12];li.append([region(p2,sid)+dense+' / '+sm,shape+'；K='+kdim,', '.join(formats) or '原表无 Y',code(sched),citation(src)]);identify(src,p2+'#'+sid)
  shapes+=['## '+topiclabel(topic),table(['稠密性 / 参与 SM','配对的 M、N、K','可用的 A/B 布局','DispatchPolicy','定版原行'],li)]
 page(p,'Blackwell GEMM · 按乘数表示和布局选择对齐','先选稠密或稀疏、是否使用 scale，再选 A、B 的准确类型。下文 A×B 只压缩经原逐行验证的完整矩形；两组参数是有序的。A 或 B 为窄格式时，其 N-major、K-major 的对齐要求可不同，单位是元素而非字节。选出 kind 与布局后，再进入 ['+'按同一输入找 MMA tile]('+Path(p2).name+')。','\n\n'.join(sections),par)
 page(p2,'Blackwell GEMM · 按数据格式、CTA 范围和布局选择 tile','先给输入选对格式和对齐，再按稠密性、1SM/2SM 选择下表。每个 M 后面只列这一组实际出现的 N。K 中的 MMA-K 指所选原子指令的 K；不等于整个问题的 K。TN/TT/NT/NN 分别表示两侧布局，空/否没有被计成支持。举例：FP4 的某个 blockscaled 专用调度可以只允许 TN，即便别的浮点种类对同一 M/N 列四种布局也不能代用。\n\n'+link(p2,p,'先读 A/B 对齐及 kind'), '\n\n'.join(shapes),par)
 sub(par,link(par,p,'以数据表示选对齐和布局')+' · '+link(par,p2,'按相同表示与 1SM/2SM 选择已配对的 tile')+'。')
 dump('r15_b_release_manual_cells.tsv.gz','R3_source_line blob path header source_line primary',out);print(len(out),len(compatible),len(modules))
if __name__=='__main__':run()
