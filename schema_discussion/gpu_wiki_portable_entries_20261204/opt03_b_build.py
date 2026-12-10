from pathlib import Path
from collections import defaultdict,Counter
import csv,gzip,hashlib,html,re,os,io
D=Path(__file__).resolve().parent
BASE=Path.home()/'KernelSchema/gpu_wiki'
P=Path.home()/'gpu_wiki_portable_work_20261204/gpu_wiki'
csv.field_size_limit(10000000)
def read(f):
 p=D/f
 with (gzip.open(p,'rt') if str(p).endswith('.gz') else p.open()) as h:return list(csv.DictReader(h,delimiter='\t'))
def write_table(p,head,rows):
 p.parent.mkdir(parents=True,exist_ok=True)
 b=io.StringIO();w=csv.writer(b,delimiter='\t',lineterminator='\n');w.writerow(head);w.writerows(rows)
 raw=b.getvalue().encode();p.write_bytes(gzip.compress(raw,mtime=0) if str(p).endswith('.gz') else raw)
E={int(x['id'][1:]):x for x in read('opt02_b_entries.tsv')}
paths={Path(x['path']).as_posix():k for k,x in E.items()}
mapping=read('opt02_b_mapping.tsv.gz')
M={(r['old_path'],r['old_fragment']):r for r in mapping}
A=re.compile(r'<a id="([^"]+)"></a>')
ext=re.compile(r'\[([^\]\n]*)\]\(([^)]*)\)')
hashend=re.compile(r'[-][0-9a-f]{7,}$')
C={}
for f in ['opt03_b_core_1.txt','opt03_b_core_2.txt']:
 t=re.split(r'(?m)^(\d{5})\n',(D/f).read_text())[1:]
 C.update({int(k):v.strip().split('\n') for k,v in zip(t[::2],t[1::2])})
assert set(C)==set(E)
lines_by_file={}
anchorloc={}
primary={}
for p,f in M:
 if f:continue
 data=(BASE/p).read_bytes()
 want=next((r['sha256'] for r in read('opt01_a_inventory.tsv') if r['path']==p),None)
 assert hashlib.sha256(data).hexdigest()==want,p
 lines_by_file[p]=data.decode().splitlines()
 for i,s in enumerate(lines_by_file[p]):
  for a in A.findall(s):anchorloc[p,a]=i+1
 primary[p]=paths[M[p,f]['new_path']]
external=defaultdict(set)
for r in read('opt02_b_crosslinks.tsv'):
 if r['new_path'] in paths and not r['source'].startswith(('programming/','profile/')) and r['new_fragment']:
  external[paths[r['new_path']]].add(r['new_fragment'])
assets=defaultdict(list)
for r in read('opt02_b_assets.tsv'):
 for e in r['entry_ids'].split():assets[int(e[1:])].append(r['path'])
def rel(n,path):return os.path.relpath(path,Path(E[n]['path']).parent)
def md(n,title,path):return '['+title+']('+rel(n,path)+')'
seen=defaultdict(set);sections=defaultdict(list);dec={}; used=defaultdict(set); curowner=None
def add(n,title,body,coords=(),anchor=None):
 if not body or not title:return
 anchor=anchor if anchor and re.fullmatch(r'[a-z0-9][a-z0-9_.:-]*',anchor) and not hashend.search(anchor) and not re.match(r'^(?:source-|old-|r1[3-8]-|ath-|decision-|history-)',anchor) else None
 sig=title+'\n'+body
 if sig in seen[n]:
  for k in coords:dec[k]=(n,seen[n,'sig',sig],'merge','相同条件、值与作用已合并。')
  return
 if not anchor or anchor in used[n]:
  anchor='detail-'+str(len(sections[n])+1)
 seen[n].add(sig);seen[n,'sig',sig]=anchor;used[n].add(anchor)
 sections[n].append((anchor,title,body))
 for k in coords:
  if k in M:dec[k]=(n,anchor,'section','相应条件、数据或工程判断在该小节。')
bad=re.compile(r'KernelSchema|kernel_wiki|/home/|/tmp/|/mnt/|/root/|AK[Aa]|atrex|athanor|\bATH\b|\bUID\b|git show|session_root|selected_ssh|remote_abba|ssh|startup_token|api_key|以权|授权|原权限|有权|冻结树|归档中的|原包|候选树|证书|原受众|回源|回查|回读|会话|模板行|旧章|旧文|旧稿|上轮|这轮|本轮|本批|工作树|维护者|编辑账|邻仓|镜像|讨论区|原目录|沙盒|原位置|旧仓|全文|定版原|逐行定位|热点原件|该材料|未取得的|其余原|判断来源|仅定位|H[1-6] case|原落点|git clone|query snapshot|旧返回|冻结候选|固定提交|授权|工单|本页开头|下列代码|下面的代码|如下命令|以下命令|这个脚本|旁表|站外|plan\(\) 的占位|旧索引|本文件|其余同类|条目归并|按原章节|旧专题|随原|另见|原 revision|门禁原行|原表中某|目次|原仓|R1[0-9](?:\s|[。；、])',re.I)
silly=re.compile(r'原测试标记|原实现中如何复查|怎样从.*固定调用描述|形状变化会触发哪些入口|文档对版本、输入|原工况的假设|会改变这个字段|各个原例|原代码|输入怎样改变输出、偏移或容量|哪些输入会触发编译或运行门禁|见所列|原定义|按所列|通过源码|原资料|原受众|对第三方|源级签名|追到调用|原章节|原渲染|原参数|本页|这条路径还应|代码片段|下表|上表|见表|三种.?以 K|下列|如下|以上代码|下面|上述|见小节|上面的|下方|见后|本节|上一节|本组收录|文本位置')
def nolinks(s):
 s=ext.sub(lambda m:'' if m[2].startswith(('https://','http://')) else m[1],s)
 return s
def clean(s,sent=False):
 s=A.sub('',s)
 s=nolinks(s)
 s=re.sub(r'</?code>','`',s)
 s=re.sub('<br\\s*/?>',' / ',s)
 s=html.unescape(s).strip(' \t·。') if not sent else html.unescape(s).strip()
 s=re.sub(r'。\s*[·。]+','。',s)
 if sent:
  # Original conclusions may share a line with editorial instructions. Keep complete factual sentences.
  parts=re.findall(r'[^。！？]+[。！？]?',s)
  s=''.join(x.strip() for x in parts if not bad.search(x) and not silly.search(x) and not re.search(r'专[题栏]|见链接|作者固定|固定源码示例|定版文档第|· \[|回目录|GPU Wiki 目录|窗口结构|^[ ·。；]+$|href=|github|`[^`]*\.py:\d+|(^|[。 ）])第 ?\d+ ?[–-] ?\d+ ?行',x))
  s=re.sub(r'(?:\s*·\s*)+[。]','。',s).strip(' ·。')
 else:
  if bad.search(s):return ''
 s=s.replace('原报告','报告').replace('原工况','工况').replace('原题','该接口').replace('原单窗','单窗').replace('原设备','设备').replace('原作者','作者').replace('原位写','原位写').replace('原入口','入口').replace('原参考','参考').replace('原资料','资料').replace('原采样验收','').replace('同树认证','').replace('原树','该版本').replace('固定树','该版本').replace('冻结实现','该实现').replace('原测','实测').replace('原章节','章节')
 s=re.sub(r'(?<=实现=)(?:[a-zA-Z0-9_.-]+/)+([a-zA-Z0-9_.-]+)',r'\1',s)
 s=re.sub(r'(^|[ ，·])(?:third_party|suites|tutorials)/[A-Za-z0-9_./-]*/([A-Za-z0-9_.-]+)',r'\1\2',s)
 return s.strip(' ·；')
def blockclean(t):return clean(t,True)
def coords(p,buf):return [(p,f) for s in buf for f in A.findall(s)]
def getid(p,f):
 a=M.get((p,f))
 return paths.get(a['new_path']) if a else None
def primary_or_anchor(p,f):
 return getid(p,f) or primary[p]
def rehome(p,f,n,t):
 if primary[p]>=40010 and primary[p]<=40016:return primary[p]
 if p.endswith('/l20d-capture-accounting.md'):return 40002
 if p.endswith('/b300-classifier-decisions.md'):return 40004
 if p.endswith('/sm103-assembler-compatibility.md'):return 80002
 if '/cuda-cpp/' in p and p.endswith('attention-cache-contracts.md') and f.startswith(('fmha-bf16','fmha-fp16','fmha-fp8-per-token-head')) and f in ('fmha-bf16','fmha-fp16','fmha-fp8-per-token-head'):return 50002
 if p.endswith('/grouped-tile-scheduling.md'):return 50006
 if p.endswith('/blackwell-mma-shape-constraints.md') or p.endswith('/blackwell-mainloop-tiles.md') or p.endswith('/blackwell-gemm-layout-support.md'):return 60006
 if p.endswith('/sparse-mma-and-stride-contracts.md'):return 60014
 if p.endswith('/blockwise-scale-granularity.md'):return 60007
 if p.endswith('/blackwell-fmha-paths.md'):return 60018
 if p.endswith('/sm120-serving-and-pipeline-controls.md'):return 50023
 if p.endswith('/sm120-state-and-copy-controls.md'):return 70012
 if f.startswith('fi-trace-'):
  for no,rx in [(50005,'moe|routing'),(50009,'gdn|kda'),(50003,'paged|decode|prefill|mla|merge'),(50007,'gemm|mm-|grouped-'),(70010,'rmsnorm|topk|softmax'),(50025,'.')]:
   if re.search(rx,f):return no
 if f.startswith('source-q-'):
  if re.search('softmax|ce-|topk|rms|norm|cross',f):return 70010
 if p.endswith('historical-techniques.md') and n: return n
 if p.endswith('b300-bf16-gemm.md') and re.search('active-cycles|ordinal|cyclescope',f):return 40009
 return n
exec((D/'opt03_b_style.py').read_text())
def pickcols(header):
 drop=re.compile(r'(?:原文|出处|来源|原件|证据类型|原例$|原表$|原表行|定版|原汇编与接口|回源|适用证据|代表特化|原定义|一个复查入口|原分派|原版本$|定版原行|原定位|所列实现|原代码中的|固定实例|实际原文|固定表|原例|原行|原目录|图表位置|UID|原 rep SHA|原包成员)(?!.*[数值])')
 return [i for i,h in enumerate(header) if not drop.search(h)] 
def split(s):return [q.strip() for q in re.split(r'(?<!\\)\|',s.strip()[1:-1])]
def noanchors(s):return A.sub('',s)
def cell(s):
 s=ext.sub(lambda m:m[1] if not m[2].startswith(('https:','http:')) or re.fullmatch('[A-Z0-9-]{5,}',m[1]) else '',s)
 return clean(s).replace('|','&#124;').replace('见所列原定义/使用条件','')
def tabletext(h,rows):return '\n'.join(['| '+' | '.join(h)+' |','| '+' | '.join(['---']*len(h))+' |']+['| '+' | '.join(x)+' |' for x in rows])
generic_table=re.compile(r'^接口或输入$|^需满足的条件$|^字段$|^第 \d+ 槽$|^局部绑定及适用实例$|^正文$|^原文、实作|^原固定输入或操作$|^原场景$|^原函数$|^接口、版本、参数或作者值$|^原包成员|^固定函数$|^设备动作$|^版本化原条目$|^会改变动作的实参$|^条件和事实$|^原调用$|^操作与效果$|^指令与原操作数$|^测试方法|^输入或具名对象$|^对象$')
generic_head=re.compile(r'测试覆盖哪些输入|^数据传给谁|^输入怎样改变|^固定修订|^文档对版本|^哪些输入会触发|^这里给出|^改一个参数|^怎样判断这里|原表|旧章|旧仓|原件|按编程|还原旧|原文件|如何复查|^哪些条件会|^固定章')
small=set('blockwise-scale-granularity blackwell-fmha-paths blackwell-mma-shape-constraints half-conversion b300-async-copy b300-resource-and-rollup-checks sm103-assembler-compatibility sparse-mma-and-stride-contracts grouped-tile-scheduling hopper-mma-operands tmem-transfer-width'.split())
def trimtitle(t):
 t=re.sub('^#+\\s*','',noanchors(t)).strip()
 t=re.sub(r'@?[a-f\d]{40}', '', t)
 return clean(t).strip(' ？')
def pronounce(t):return t if t.endswith(('。','？','！','）','.',':')) else t+'。'
# Record each article's orientation and examples independently of inherited tables.
for n in E:
 title=E[n]['title']; anchor='contract' if n>=50000 else 'measurement'
 first=C[n][0]; rest=C[n][1:]
 C[n]=[first]
 if rest:add(n,{'40007':'连接 metric 实例与 PC'}.get(str(n),'输入和验证' if n>=50000 else '测量与判读'),'\n\n'.join(rest),anchor=anchor)
for p,ls in lines_by_file.items():
 n0=primary[p]; stem=Path(p).stem; hs=''; f=''; hline=-1;i=0;cc=False
 # Procedural code non-portable in legacy articles; standalone replacements supplied.
 while i<len(ls):
  l=ls[i]; i+=1
  if l.lstrip().startswith('```'):cc=not cc;continue
  if cc:continue
  if re.match(r'^#{1,4} ',l):
   hs=trimtitle(l);hline=i-1
   prev=' '.join(ls[max(0,i-4):i-1])
   af=A.findall(prev);f=af[-1] if af and not ls[max(0,i-2)].startswith('|') else ''
   continue
  if l.startswith('|') and i<len(ls) and re.match(r'^\|[\s:|-]+\|?$',ls[i]):
   start=i-1;b=[l];b.append(ls[i]);i+=1
   while i<len(ls) and ls[i].startswith('|'):b.append(ls[i]);i+=1
   hdr=split(b[0]);cols=pickcols(hdr);items=[]
   if stem=='operator-timing-comparisons' or n0==40002 and stem!='l20d-capture-accounting' or stem=='b300-report-provenance':continue
   if 40010<=n0<=40016:
    iscase=hdr[0].startswith('作者 case')
    if not iscase and hdr[0]!='case':continue
    head=['case','输入参数','launch ordinal · grid/block/cluster','active.max 中位（范围，cycle）','SM 时钟（kHz）'] if iscase else hdr
    common=[clean(x) for x in ls[max(0,hline+1):start] if x.startswith('这一组共同')];common=[x for x in common if x]
    for s in b[2:]:
     data=split(s)
     if len(data)!=len(head):continue
     a=A.findall(s); case=a[0].upper() if a else cell(data[0])
     vals=[case]+[cell(v) for v in data[1:]]
     assert all(vals),(p,s)
     if a:
      used[n0].add(a[0]);vals[0]='<a id="'+a[0]+'"></a>'+case
      for k in a:dec[p,k]=(n0,a[0],'section','套件实测工况的完整输入与周期。')
     items.append(vals)
    add(n0,hs,('\n\n'.join(common)+'\n\n' if common else '')+tabletext(head,items),anchor='cases-'+str(len(sections[n0])+1))
    continue
   if not cols or generic_table.search(hdr[0]) or '角色'==hdr[0] or len(hdr)>14:continue
   # Specialized definitions and concrete measured matrices keep all rows; omit editorial/source-only columns.
   if hdr[0]=='算子与输入合同':cols=[0,1]
   cols=[j for j in cols if any(len(v)==len(hdr) and cell(v[j]) for v in map(split,b[2:]))]
   if len(cols)<2:continue
   if not hs or bad.search(hs) or silly.search(hs) or generic_head.search(hs): hs=E[n0]['title']
   origtitle=hs
   n=rehome(p,f,primary_or_anchor(p,f),hs)
   if n0 in (40001,40004,40005,40006,40008):n=n0
   if stem in ('blackwell-gemm-test-inputs','threadblock-mma-test-inputs','warp-gemm-test-cases','epilogue-test-inputs','implicit-conv-test-inputs','warp-mma-registers','shared-layout-for-tensor-operands','blackwell-gemm-layout-support','blackwell-mainloop-tiles'):n=n0
   head=[cell(hdr[j]).replace('作者 case · 原参考行','case').replace('原报告','报告').replace('原 report','报告').replace('原 action','action').strip() for j in cols]
   if any(not x for x in head):continue
   taken=[]
   for s in b[2:]:
    v=split(s)
    if len(v)!=len(hdr):continue
    row=[cell(v[j]) for j in cols]
    if any(not x or silly.search(x) for x in row):continue
    if any(re.search(r'`[\w-]+/[\w/.-]+(?:\.py|\.md|\.json)|^L\d+|<file>|→ 见|样板|文献中|原说明|^见前|^来源|按所在原|未列出独立',x) for x in row):continue
    if row not in items:items.append(row)
    taken.extend(coords(p,[s]))
   if items:
    n=route_heading(p,f,n,origtitle)
    if origtitle==E[n0]['title']: origtitle='、'.join(head[:2])
    if stem=='l20d-capture-accounting': origtitle='20 个算子的 capture 结构'
    if stem=='sm103-assembler-compatibility':origtitle=hs
    add(n,origtitle,tabletext(head,items),taken,anchor=f)
   continue
  # Compact independent operand schemas in their own table, exposing axis and in/out mutability rather than source annotation.
  if l.startswith('<a id="fi-trace-'):
   af=A.findall(l);ff=af[0];end=next((j for j in range(i,len(ls)) if ls[j].startswith(('<a id=','</details>','## '))),i)
   chunk=ls[i:end]; name=next((q.strip('* ') for q in chunk if q.startswith('**')),ff)
   axis=next((q for q in chunk if q.startswith(('该原件的轴','固定轴','本例的轴'))),'')
   axis=clean(axis.replace('该原件的轴为','轴：').replace('原 shape=null','标量'))
   schema_io=[]
   for q in chunk:
    if q.startswith(('| 输入','| 输出','| 变更','| 原位')):
     v=split(q);schema_io.append([cell(z).replace('原 shape=null','标量') for z in v])
   if schema_io and all(all(x) for x in schema_io):
    n=rehome(p,ff,getid(p,ff),ff);add(n,name,((pronounce(axis)+'\n\n') if axis else '')+tabletext(['角色','字段','形状、类型与选项'],schema_io),[(p,ff)],anchor=ff)
   i=end;continue
  if l.startswith('<a id=') and '**`' in l and not l.startswith('|'):
   af=A.findall(l);ff=af[0] if af else ''
   if ff in ('fmha-bf16','fmha-fp16','fmha-fp8-per-token-head','bf16-fused-moe'):continue
   m=re.search(r'\*\*`([^`]+)`\*\*[。 ]*(.+)',A.sub('',l)); 
   if m:
    desc=re.split(r'同树认证|原采样验收|原包验收|性能豁免。|这里的入口|\[窗口结构',m[2])[0];desc=blockclean(desc)
    if len(desc)>14:
     n=rehome(p,ff,primary_or_anchor(p,ff),l)
     if n in E:add(n,m[1],pronounce(desc),[(p,v) for v in af],anchor=ff)
   continue
  # Each authored section is bounded before generic extracted APIs, test fixtures or navigation.
  if not hs or hline<0 or not f or generic_head.search(hs) or generic_head.search(l) or len(l)<32 or l[0] in ' #|<[*`' or ']' in l[:2] or re.search('^(?:含参考|该原件|这里执行|历史原章|固定源码示例|固定输入来自|源码中的|原测试|此处的每|此处只)',l):continue
  if re.search(r'^test-|^fi-trace-|^frozen-|^keys-|^(?:decision|guard|variant|binding)-|^ath-',f):continue
  if i-hline>22 or re.search(r'^#{1,4} ',ls[hline]) is None:continue
  if stem in ('operator-timing-comparisons',) or n0 in (50001,40002,40004,40010,40011,40012,40013,40014,40015,40016):continue
  if bad.search(hs) or silly.search(hs):continue
  if 'fmha_fp8_per_token_head' in l or ('MoE' in l and '各自在参考' in l):continue
  if not re.search(r'[0-9≥≤]|stage|offset|stride|causal|layout|copy|barrier|tile|stream|template|warp|memory_order|scale|scope|latency|推出|条件|分母',l,re.I):continue
  s=blockclean(l)
  if len(s)<42 or len(s)>2700 or '<details' in s or '&&&' in s:continue
  n=rehome(p,f,primary_or_anchor(p,f),l)
  if n not in E:continue
  n=route_heading(p,f,n,hs)
  add(n,hs,pronounce(s),[(p,f)],anchor=f)
# Numerical corpus and local lookup.
leet=read('opt02_b_leet_cells.tsv.gz')
for n in (50026,50027,50028):
 values=[r for r in leet if r['entry']=='E'+str(n)]
 file=Path(E[n]['path']).with_suffix('.tsv');cols=['operator','variant','shape','mean_ms','status','original_check','keep']
 write_table(P/file,cols,([r[z] for z in cols] for r in values))
 op=Counter(r['operator'] for r in values);ret=[]
 for o,v in op.items():
  group=[r for r in values if r['operator']==o];valid=[r for r in group if r['mean_ms'] and '失败' not in r['original_check']]
  a=valid[0]; b=next((r for r in valid if r['shape']==a['shape'] and r['variant']!=a['variant']),None)
  ret.append([o,str(v),str(sum(bool(r['mean_ms']) for r in group)),a['shape'],a['variant']+' '+a['mean_ms']+((' / '+b['variant']+' '+b['mean_ms']) if b else '')])
 add(n,'同一形状的原报告均值',tabletext(['操作','形状×实现格','有时长的格','比较输入','实现与时长（ms）'],ret),anchor='timings')
 add(n,'查自己的形状','在 '+md(n,'完整逐格表',file)+' 中按 operator、shape、variant 匹配。mean_ms 是 LeetCUDA 热身后同步窗的单次均值，留空表示未报告；original_check 保留明确的通过或失败，keep 是 NMS 原保留数。全组 20 个操作共 1573 格，1541 有时长、32 缺值、404 显式通过、16 有时长但标失败，另 8 格有 keep。作者 xlite-dev/LeetCUDA，观测版本 a7d8838d。',anchor='data')
 for r in values:
  p=next(q for q in primary if q.endswith('/operator-timing-comparisons.md'))
  dec[p,r['old_cell']]=(n,'data','data','同算子、实现、形状、ms、检查与 keep 在本页链接的本地表。')


# Keep generator outcomes with exact branch identity. The embedded canonical link identifies the measured revision.
gen=[]
for p,ls in lines_by_file.items():
 if Path(p).stem!='cutlass-library-registration':continue
 for i,l in enumerate(ls):
  if not l.startswith('| <a id="registered-'):continue
  cs=split(l)
  if len(cs)!=5:continue
  link=re.search(r'github.com/([^/]+/[^/]+)/blob/([a-f0-9]{40})',cs[-1])
  if not link:continue
  key=link[1]+' '+link[2][:8]
  vals=[key]+[cell(x).replace('`','') for x in cs[:4]]
  if all(vals):
   gen.append(vals)
   for a in A.findall(l):dec[p,a]=(50017,'manifest','data','生成器、版本、门槛、实际 manifest 接纳和筛除分列。')
file=Path(E[50017]['path']).with_name('E50017-cutlass-manifest.tsv')
write_table(P/file,['implementation_revision','generator','toolkit_and_gate','accepted_filtered','example_operation_and_domain'],gen)
add(50017,'SM103a 的 Toolkit 门槛','调用 GenerateSM103_TensorOp_fp4_ultra_UMMA_gemm_with_block_scaled，CUDA 12.9.0 在 13.0 门限前返回，候选数 0；13.0.0 相同请求产生 1,080 个，所用 manifest 全部接收。全架构对照统一请求 13.1.0、空 kernels 过滤及该版可表示的目标。按库修订、生成函数和 toolkit 查 '+md(50017,'生成结果与实际候选',file)+'，accepted_filtered 为接纳/筛除数。示例编码给出 A/B/C/D、tile/cluster 和该函数取值域的大小。',anchor='manifest')
# Source projection is not executable evidence. Preserve bounded selectors and explicit public-API error predicates, with matching conditions.
rules=defaultdict(dict)
generic_subject=re.compile(r'^(?:<|main$|self$|type$|value$|return$|setUp$|[xyzabcde]$|Module|test_|pytest|assert|<module>|module ·|os\.|torch.testing|(?:std|cuda::std)::)')
sensitive=re.compile(r'[:=] *["\x27]/|(?:^|[ ])/[a-z]+/|[a-zA-Z0-9._-]+/[a-zA-Z0-9._-]+/[a-zA-Z0-9._-]+\.(?:cu|py|md|h)|kernel_wiki|redact|candidate/|benchmark_contract|_extension|problem/reference|customer|private|占位|见原|导航|原行|此固定|^test_|\b(?:CI|DLRM|testbed|testcase)\b|SSH|wget|GitHub|malloc\(|free\(|extern "C"|\.\.|测试要求|〈|〉|省略|不展开',re.I)
tech=re.compile(r'dtype|stride|tile|dim|head|stage|group|cluster|shape|batch|warp|scale|align|Mma|Layout|bit|nrank|block|tensor|device|scope|arch|contigu|offset|window|split|kv|memory|smem|schedule|register|epilogue|vector|barrier|stream|indptr|[mkn]\s*%|swizzle|rank|TMA|major|expert|rotary|quant|nccl|transpose|format',re.I)
def sn(s):return html.unescape(s).strip().replace('\t',' ').replace('\n',' ')
def asset_for(n,suffix):return Path(E[n]['path']).with_name('E'+str(n)+'-'+suffix+'.tsv')
for (p,f),line in anchorloc.items():
 if (p,f) in dec or f.startswith(('keys-','ath-')) or not f.startswith(('decision-','guard-','binding-','returns-','variant-')):continue
 r=M[p,f];n=paths.get(r['new_path'])
 if not n or n<50000:continue
 l=lines_by_file[p][line-1];vs=[sn(x) for x in re.findall(r'<code>(.*?)</code>',l)]
 if len(vs)<2:continue
 symbol=vs[0].split('；在 ',1);name=symbol[0];outer=symbol[1] if len(symbol)>1 else ''
 if len(name)>120 or not re.search(r'[a-zA-Z][a-zA-Z_]',name) or generic_subject.search(name) or sensitive.search(name) or bad.search(name):continue
 for val in vs[1:]:
  cond='';effect='';kind=''
  if m:=re.match(r'触发 (ValueError|RuntimeError|TypeError|AssertionError|NotImplementedError|IndexError) (.+)',val):
   cond=re.split('；| → ',m[2],maxsplit=1)[0];effect=m[1];kind='满足时拒绝'
  elif val.startswith('入口或内部要求 '):
   cond=re.split('；| → ',val[len('入口或内部要求 '):],maxsplit=1)[0];effect='该分支的条件必须成立';kind='入口要求'
  elif m:=re.match(r'若 (.*?) 选 (.*?)；否则选 ([^，；]+)',val):
   cond=m[1];effect=m[2]+' / '+m[3];kind='真 / 假的类型'
   if len(vs)>2 and len(vs[2])<80 and not re.search('[<>{}]',vs[2]) and not sensitive.search(vs[2]) and not bad.search(vs[2]):name=vs[2]+' · '+symbol[0]
  if not cond or len(cond)>230 or len(effect)>270 or len(outer)>160 or '；' in name:continue
  if any(bad.search(z) or sensitive.search(z) for z in [cond,effect,outer]):continue
  if not tech.search(' '.join([name,cond,effect])):continue
  if kind=='入口要求' and not re.search(r'==|!=|[<>%]|isinstance| is | in |check_|dtype|support|_aligned|is_contiguous',cond):continue
  if kind=='真 / 假的类型' and len(cond+effect)>250:continue
  if len(outer):cond='('+outer+') 下：'+cond
  # One row per contract, with deduplication across repeated references.
  k=(name,kind,cond,effect)
  rules[n].setdefault(k,set()).add((p,f))
for n,g in sorted(rules.items()):
 if not g:continue
 file=asset_for(n,'predicates')
 rows=sorted(g)
 if len(rows)<5:
  body=tabletext(['具名接口或字段','判断','谓词','结果'],[[('`'+v.replace('|','&#124;')+'`') if j!=1 else v for j,v in enumerate(row)] for row in rows])
 else:
  write_table(P/file,['operation','rule','condition','outcome'],rows)
  body='在 '+md(n,'按操作名查准入与选择条件',file)+' 中先匹配 operation，再在该实现分支代入 condition。“满足时拒绝”列出触发异常的表达式；“入口要求”需为真；“真 / 假的类型”的 outcome 依次给两种选择。谓词中的变量沿用所列接口或特化的参数名。同名函数的外层分支条件仍需同时满足，这些记录描述静态接口。'
 add(n,'具名实现的准入与分支',body,anchor='predicates')
 for s in g.values():
  for k in s:dec[k]=(n,'predicates','data','独有的可判谓词或特化选择，按操作名查本地完整表达式。')
exec((D/'opt03_b_supplement.py').read_text())
# Cross-domain destinations requested by the hardware and measurement chapters.
direct={
(50001,'input-contract'):(0,'输入与解码'),(50001,'dispatch'):(1,'K32、K64 与 K256 各控制什么'),(50001,'epilogue-oracle'):(2,'含尾行的原位写回'),
(60001,'example-89'):(0,'例 89 的布局实例'),(60001,'scale-layout'):(0,'计算 scale 的物理偏移'),(60001,'epilogue'):(1,'旧 C 与 scale 的移植'),
(70001,'input-contract'):(0,'默认计算与输入'),(70001,'reference-inputs'):(1,'独立参考与别名'),
(80001,'build-target'):(1,'静态组装的对象'),(90001,'same-cubin'):(0,'同一个对象中的符号与偏移'),(90002,'report-source'):(0,'同一 action 的 PC 与源行'),
(40001,'one-launch'):(0,'单次 GEMM 的物理字节率'),(40001,'gemm-hot'):(0,'热启动报告'),(40001,'rectangular'):(0,'非方阵与 tile'),(40001,'other-captures'):(1,'其他函数的占用与现有采集'),
(40005,'traffic-window'):(0,'完整 LDGSTS 窗口'),(40005,'umma'):(1,'MMA 发射与整核计时'),
(40002,'launch'):(0,'逐 capture 的启动与单位'),(40009,'active-cycles'):(0,'按活跃周期选择 case'),(40008,'same-launch'):(0,'H100 PCIe 的单次采集'),
(40006,'occupancy'):(0,'理论驻留与实际活动'),(50012,'resources'):(0,'每个 CTA 的资源'),(50012,'cuda-runtime-decisions'):(1,'Runtime 的发射参数'),
(60013,'read-first-failing-predicate'):(0,'实例化的第一条失败谓词'),(50006,'problem-visitor-boundary'):(1,'问题编号在组间切换'),
(80004,'synchronization'):(1,'同步与代理可见性'),(80004,'memory'):(0,'异步数据何时可读'),
(80004,'operands'):(1,'操作数与同步作用域')}
custom={
(60001,'epilogue'):('旧 C 的系数','例 89 以可选旧 C 参与 D=α·acc+β·C。移植显式加旧 C 的入口，给出了 C 时取 β=1，省略时取 β=0；若 C/D 共用存储，要保证访问读取到写前的值。'),
(40001,'other-captures'):('另一个占用对照','FlashKDA 两个 B300 kernel 各 256 线程、8192 B 静态 shared、0 动态 shared，每线程 128/40 寄存器时 occupancy API 得 2/6 CTA/SM。n=1 与 128 的 pos49 cold/warm 和 pos63 cold 的六份逐项计数未取得，无法从驻留上界重建其 PC 等待。'),
(50012,'copy'):('移动数据前的对齐与同步','核实际地址和 stride。float4 需要起点 16 B 对齐，尾块改用标量或有界访问。异步 copy 后只在消费线程已满足对应完成协议时读目的区。'),
(50017,'sm80-fp64-warp-count'):('SM80 FP64 的 warp 数','双 row-major double 的 OpClassTensorOp 特化以 threadblock 各轴除以 warp tile 取 WarpCount，显式要求 M/N 整除，且总数 >1。nvcc 13.1.115、sm_80，warp=(32,32,16)、指令=(8,8,4)、三级流水，CTA=(64,32,16) 编译通过，(32,32,16) 被两 warp 门槛拒绝。'),
(50017,'sm90-ss-pipe'):('SM90 array GMMA 的 PIPE','SS 路径的共享视图 sA/sB 第 2 轴、分区视图 tCsA/tCsB 第 3 轴是 PIPE（从零计）。两侧长度须相同且等于 DispatchPolicy::Stages；3/2 在相等检查失败，3/3 配 policy=2 在后一条件失败。'),
(60005,'split-tree-aux'):('同一输入同时写 Aux 与 D','Sm90SplitTreeVisitor 将同一份 frg_input 分给各辅助树和主输出树。辅助树以副作用写 Aux，返回主树结果。Z=[−2,3] 时 Aux=[−2,3]，ReLU 主树 D=[0,3]。'),
(50010,'b200-rejected'):('B200 缺 PERF 的三种输入错误','一个 MoE 配置给了 FP32 routing_logits，实际要求 BF16。两组 RoPE 的 cos_sin_cache 要求 FP32，一组 interleave、Q/K 为 BF16，另一组 Q/K 为 FP16。三者均未产生时长。'),
(50008,'laptop-stages'):('RTX 3080 Laptop 的 split-Q','同卡作者的 split-Q 与共享 Q/K/V 方案各热身一次、计十次，D=64 时增 stage 的时长变化方向依方案。D=512 的实跑设置为 H=8。比较须同 dtype、head 数和实际实现。') }
cores={}
for f in ['opt03_b_core_1.txt','opt03_b_core_2.txt']:
 t=re.split(r'(?m)^(\d{5})\n',(D/f).read_text())[1:];cores.update({int(k):v.strip().split('\n') for k,v in zip(t[::2],t[1::2])})
for n,frags in external.items():
 for a in sorted(frags):
  if a in used[n]:continue
  if (n,a) in custom:t,b=custom[n,a]
  elif (n,a) in direct:
   i,t=direct[n,a];b=cores[n][i]
  else:raise ValueError((n,a))
  add(n,t,b,anchor=a)
# Exact case/benchmark provenance for attributed redistributions.
licpath=Path(E[40009]['path']).with_name('CycleScope-LICENSE.txt')
src=next((Path.home()/'gpu_wiki_collect_20261203/h3/CycleScope-project/CycleScope').glob('*/LICENSE'))
(P/licpath).parent.mkdir(parents=True,exist_ok=True);(P/licpath).write_bytes(src.read_bytes())

related={
40001:[40005,40006,40009],40002:[50001,50002,50005],40003:[40004,40007],40004:[40006,40007],40005:[40001,40007,90002],40006:[50012,40004],40007:[90001,90002],40008:[40003,40006],40009:list(range(40010,40017)),
50001:[60001,70001,80001,40002],50002:[50003,50008,40002],50003:[50002,50008,70009],50004:[50005,50022],50005:[50004,50006,50007],50006:[50005,50007],50007:[60001,60007,50001],50008:[50002,50003,50031],
50009:[70009,70012],50010:[50012,40001],50011:[40003,50012],50012:[40006,50013],50013:[60003,50022],50014:[50016,80004],50015:[50016,50029],50016:[50015,50014],50017:[50018,60012,80002],50018:[60013,50017],50019:[50020,50030],50020:[50019,50014],50021:[80006,50022],50022:[50002,50004,50021],50023:[70012,50010],50024:[40006,50012],50025:[50030,50022],50026:[50027,50028],50027:[50026,50028],50028:[50026,50027],50029:[50015,50016],50030:[50019,50025],50031:[50008,70008],50032:[50007,50031],
60001:[50001,70001,80001],60002:[60019,60020],60003:[60002,60008],60004:[60005,80005],60005:[60004,60006],60006:[60009,80001],60007:[50007,60001],60008:[70013,80004],60009:[80007,60006],60010:[60020,60003],60011:[60021,50022],60012:[60013,60017,50017],60013:[60002,60006],60014:[60004,80005],60015:[60016,60003],60016:[60015,50022],60017:[60012,60020],60018:[70008,50003],60019:[60002,60003],60020:[60010,60002],60021:[60011,60012],
70001:[50001,60001,80002],70002:[60002,60019],70003:[70013,80003],70004:[70013,80004],70005:[60006,80005],70006:[50021,70010],70007:[80002,50032],70008:[70009,50002,60018],70009:[50009,70012],70010:[50027,70006],70011:[50022,50011],70012:[50023,50009],70013:[60008,70003],
80001:[80002,90001,60001],80002:[80001,90001],80003:[80004,70003],80004:[80003,80007],80005:[60004,60006],80006:[50021,90003],80007:[60009,80004],80008:[80002,90001],
90001:[90002,80001],90002:[40007,40005,90001],90003:[80005,80006],90004:[40007,80004]}
for n in range(40010,40017):related[n]=[40009,40003]
write_table(D/'opt03_b_crossnav.tsv',['from_entry','to_entry'],[['E'+str(n),'E'+str(k)] for n in sorted(related) for k in related[n]])
entriesA={r['id']:r['path'] for r in read('opt02_a_entries.tsv')}
exec((D/'opt03_b_cross.py').read_text())
a_links={40001:['E10001'],40005:['E10001'],40006:['E10001'],50012:['E10001'],90003:['E10001','E20003']}
for n in E:
 p=Path(E[n]['path']);file=P/p;file.parent.mkdir(parents=True,exist_ok=True)
 stack=dict(profile='Nsight Compute',**{'cuda-cpp':'CUDA C++','cute-cpp':'CuTe C++','cute-dsl':'CuTe DSL','ptx':'PTX','sass':'SASS'}).get(p.parts[1],'Nsight Compute')
 out=['# E'+str(n)+'　'+E[n]['title'],C[n][0]]
 scope=E[n]['conditions'].replace('原单窗','单窗').replace('原报告','报告').replace('各自固定版本','本文列出版本').replace('固定源码分支','具体实现分支').replace('原机型','机型').replace('按具名库和实际 guard/exception','按具名调用的 guard/exception')
 if n<40010 or n>40016:out.append('适用条件为 '+stack+'，'+scope+'。')
 if 40010<=n<=40016:out.append('CycleScope 的 B300 SXM6 AC 参考，NCU 2026.1.1.0。每次取所有 SM 的 active cycles 最大值，三个重复报告中位与范围。grid/block/cluster 的三元组照采集保留，时钟以 kHz 给出。逐案 Session 未提供。')
 if n in (40001,40005,40006,40007,90002):out.append('B300 采集使用 Nsight Compute 2025.4.0.0。具名报告来自 Antonio Moral 的 GB300 microbench 研究。')
 if n==40004:out.append('分类器按 Atrex Kernel Agent 公开实现的有限数值谓词重述，Copyright 2026 Alibaba Group。')
 if n==40007:out.append('[Nsight Compute Report Interface](https://docs.nvidia.com/nsight-compute/PythonReportInterface/index.html)')
 if n==80004:out.append('[PTX ISA 的内存一致性模型与指令规范](https://docs.nvidia.com/cuda/parallel-thread-execution/index.html)')
 if 40009<=n<=40016:out.append(md(n,'CycleScope 作者与数据许可',licpath))
 if assets[n]:
  uses={ 'fmha_contract.py':'检验 sink、缓冲区与返回','moe_rounding.py':'计算三处 BF16 舍入','mxfp4_writeback.py':'复算 16512 个写回位置','scale_layout.py':'枚举两侧物理偏移','ncu_action.py':'复算时窗或读取自己的报告','ncu_classifier.py':'给单个 action 分类','sass_offsets.py':'按同一函数核偏移','blockscaled.ptx':'可离线组装的完整模块'}
  links=[md(n,uses.get(Path(a).name,'检索完整逐格时间'),a) for a in assets[n] if Path(a).suffix!='.tsv']
  if links:out.append(' · '.join(links))
 # Group adjacent subparagraphs under one question; retain anchors only where material actually appears.
 prev=None
 for a,h,b in sections[n]:
  out.append('<a id="'+a+'"></a>')
  if prev!=h:out.append('## '+h)
  out.append(b);prev=h
 ln=[md(n,E[k]['title'],E[k]['path']) for k in related[n]]
 ln+= [md(n,k+' '+Path(entriesA[k]).stem.split('-',1)[1],entriesA[k]) for k in a_links.get(n,[]) if k in entriesA]
 ln += [md(n,title + (' · '+frag if frag else ''),where) for where,(title,frag) in crosslocal[n].items()]
 out.extend(['## 相关条目',' · '.join(ln)])
 out='\n\n'.join(out)+'\n'
 file.write_text(correct_verified(tidy_articles(style(out))))

# Editorial audit associates every previous HTML fragment with the actual, published answer or scope-specific omission.
remove_token=re.compile(r'见所列原定义|原函数入口 → 原函数入口|原定义的有序形参|无显式实参|源码位置|只核定出现|该原行无|此固定位置|沿同一行|按具体模板类型比较|原键|回源|原包|授权|<file>|〈x〉|引用出自|条件表达式所在行')
ledger=[];intervals=[];tallies=defaultdict(Counter)
assetsused=defaultdict(list)
for n in E:
 for q in (P/E[n]['path']).parent.glob('E'+str(n)+'*.tsv'):assetsused[n].append(q.relative_to(P).as_posix())
def oldline(p,f):return lines_by_file[p][anchorloc[p,f]-1]
def disposition(p,f):
 r=M[p,f];n=paths.get(r['new_path'])
 if not f:return (n,'','entry','整页读者问题；具体主题按同文件各区间拆分。')
 if (p,f) in dec:return dec[p,f]
 if not n:return (None,'','remove',r['reason'])
 if r['new_fragment'] in external[n] and r['new_fragment'] in used[n]:return n,r['new_fragment'],'merge','并入跨域查询直接到达的具体工况或判法。'
 l=oldline(p,f);sec=r['new_fragment']
 if sec in used[n] and (not hashend.search(f) or sec in ('active-cycles','scale-layout','weighted-activation','fp8-visible-output','lse-sink')):
  return n,sec,'merge','同一入口事实收在目标已有的可读节；原地址仅供编辑核对。'
 # Distinguish a substantive referent from a projected stub; do not imply that a raw source tuple was republished.
 if f.startswith(('keys-','ath-source-keys','decide-')) or 'query snapshot' in l or re.search(r'\bq:(?:suite|arch|code|l2|tma|system)/',l):
  return None,'','remove','内部查询和索引字串；该原坐标不再提供复查命令。实际模型数值、测量与单元见有数据的坐标。'
 base='contract' if n>=50000 else 'measurement'
 if base not in used[n]:base=''
 if f.startswith(('decision-','guard-','binding-','variant-','returns-','expect-setup-','args-','test-contract-','decision','branch-')):
  if remove_token.search(html.unescape(l)) or f.startswith('expect-setup-'):
   return None,'','remove','原符号回显、形参登记、占位代换或测试装配；没有把调用链当作完整接口合同。'
  # The group identifies the question and public rule; the individual implementation trace is deliberately left out.
  return n,base,'fold','局部变量/实参、断言、测试或模板投影归入该问题的准入与操作规则；不逐一发布每个源码调用点。独立谓词与具名取值在本地附表另列。'
 if f.startswith(('source-','old-','arch-case-','impl-','manual-','ath-','history-','doc-','decide-')) or hashend.search(f):
  return n,base,'fold','历史说明、模式、原比较或操作类按具体技术问题归纳；不是该原行每个源码字段的独立验证或逐字复制。'
 return n,base,'merge','原小节主问题并入本页工程判法，原目录导航和回源措辞删除。'
for (p,f),r in M.items():
 n,a,action,why=disposition(p,f)
 if n and a:assert a in used[n],(p,f,n,a)
 src=anchorloc.get((p,f),0);dest=E[n]['path'] if n else ''
 ledger.append((p,f,src,action,dest,a,why))
 tallies[p][action]+=1
write_table(D/'opt03_b_mapping.tsv.gz',['old_path','old_fragment','old_line','decision','new_path','new_fragment','reason'],ledger)
byline=defaultdict(lambda:defaultdict(list))
for p,f,i,action,dest,frag,reason in ledger:
 if f:byline[p][i].append((action,dest,frag))
for p,ls in sorted(lines_by_file.items()):
 ids=sorted(byline[p]);cuts=sorted(set([1]+ids))
 for j,start in enumerate(cuts):
  stop=cuts[j+1]-1 if j+1<len(cuts) else len(ls)
  group=byline[p].get(start) or [('entry',E[primary[p]]['path'],'')]
  for action,target,endf in set(group):intervals.append([p,start,stop,action,target,endf])
write_table(D/'opt03_b_intervals.tsv.gz',['old_path','first_line','last_line','decision_at_start','new_path','new_fragment'],intervals)
write_table(D/'opt03_b_page_balance.tsv',['old_path','entry','section','data','merge','fold','remove'],[[p]+[tallies[p][k] for k in ('entry','section','data','merge','fold','remove')] for p in sorted(tallies)])
write_table(D/'opt03_b_output.tsv',['entry','path','size_bytes','sha256','format','reader_question'],[[E[n]['id'],x,(P/x).stat().st_size,hashlib.sha256((P/x).read_bytes()).hexdigest(),Path(x).suffix[1:],E[n]['question']] for n in E for x in [E[n]['path']]+sorted(assetsused[n])+([licpath.as_posix()] if n==40009 else [])])
print('files',len(E),'data and license',sum(map(len,assetsused.values()))+1,'old coords',len(ledger),'decisions',Counter(r[3] for r in ledger))
print('case IDs',sum(1 for (p,f) in dec if re.fullmatch(r'(?:blf|cuf|dgf|faf|fif|mlf|trf)-[a-z0-9-]+',f)),'manifest',len(gen),'runtime guards',sum(1 for line in (P/asset_for(50032,'flashinfer-guards')).open())-1,'borrowed source links',sum((P/E[n]['path']).read_text().count('](https://') for n in E))

