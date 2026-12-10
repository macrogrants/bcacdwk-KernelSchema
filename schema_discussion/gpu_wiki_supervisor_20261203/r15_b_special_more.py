from r15_b_common import *
from r15_b_assert import url,source
from r15_b_profile import table
from r03_b_source import POOL,g
def run():
 out=[];parent=KERN+'#libraries';cu='reference-projects/cuLA';rev='6cacc37fd420e72c859c1dec6c870a13dc2a0e9a';groups=defaultdict(list)
 for i,r in rows('r03_b_cula_author_rows.tsv'):groups[r['source']].append((i,r))
 for path,rs in groups.items():
  pg=KERN.replace('target-selection','cula-'+slug(Path(path).stem.removeprefix('BENCHMARK_'))+'-workloads');ls=g(POOL/cu,'show',rev+':'+path).decode().splitlines();env=' '.join(ls[:12]);gpu=re.search(r'\*\*GPU:\*\* ([^|]+)',env)[1].strip();cuda=re.search(r'\*\*CUDA:\*\* ([^|]+)',env)[1].strip();torch=re.search(r'\*\*PyTorch:\*\*\s*([\w.+-]+)',env)[1];o=[]
  for (reg,items) in __import__('itertools').groupby(rs,key=lambda z:z[1]['operator_and_regime']):
   o.append('## '+esc(reg));tr=[]
   for i,r in items:
    nums=[]
    for m in r['measures_with_original_column_labels'].split(' | '):
     k,v=m.rsplit('=',1)
     if not re.search(r'cuLA|kernel|wrapper|error|relerr|MAE',k,re.I) or re.search(r'speedup|ratio|/cuLA|FLA|Triton',k,re.I):continue
     nums.append(esc(k)+' '+code(v))
    if not nums:
     out.append(['r03_b_cula_author_rows.tsv',i,'','原行仅相对整核榜或其他实现的数列，未产生独立 cuLA 实现/计量合同']);continue
    a='case-'+r['row'];tr.append([region(pg,a)+' '+esc(r['config']), '；'.join(nums),'[原行 '+r['row']+']('+url(cu,path,int(r['row']))+')']);out.append(['r03_b_cula_author_rows.tsv',i,pg+'#'+a,'原本机作者测窗与条件；只取本实现、误差或布局口径'])
   if tr:o.append(table(['输入或布局','原窗内 cuLA 的读数','具体位置'],tr))
  page(pg,gpu+' · cuLA 的形状、布局与调用窗口','固定作者环境 '+gpu+'、CUDA '+cuda+'、PyTorch '+torch+'。同一算子的 wrapper 包含宿主/调度成本；标 kernel-only 的行另读，T=1 decode 与整段 prefill 各自配对。保留本实现的输入、绝对计量或误差，跨库名次不能定位瓶颈。','\n\n'.join(o),parent);sub(parent,link(parent,pg,gpu+'、CUDA '+cuda+' 的 cuLA 工况')+'。')
 repo='reference-projects/LeetCUDA';groups=defaultdict(list)
 for i,r in rows('r03_b_leetcuda.tsv'):groups[r['readme']].append((i,r))
 for path,rs in groups.items():
  ls=source(repo,rs[0][1]['doc_blob']);topic=Path(path).parent.name;p='programming/cuda-cpp/leetcuda-'+slug(topic)+'-variants.md';o=[];samples=defaultdict(list);codeids=defaultdict(list)
  for i,r in rs:
   n=int(r['source_line']);label=r['technical_identifier'];ln=ls[n-1];key='row-'+str(n)+'-'+sh(label)[:5]
   if r['kind']=='作者已勾选的实现':
    if not r['source_matches_and_lines']:out.append(['r03_b_leetcuda.tsv',i,'','作者勾选或文字标签无同名定义证据，不能单独形成接口合同']);continue
    codeids[(label,r['source_matches_and_lines'])].append((i,n,key));continue
   t=re.search(r'\btime\s*:\s*([\d.]+)\s*(ms|us|s)',ln,re.I)
   if not t:
    # several upstream cases print a timing under a different column heading; leave these out of numerical claims.
    out.append(['r03_b_leetcuda.tsv',i,'','需继续判读：作者行的时间格式或对应单位待原测法核']);continue
   if re.search(r'(?:^|_)(?:th|torch|triton|cublas)(?:_|$)',label,re.I):out.append(['r03_b_leetcuda.tsv',i,'','仅框架/第三方整核对照值，不构成本 CUDA 变体的独立合同']);continue
   shape=''
   for line in reversed(ls[:n-1]):
    clean=line.strip().strip('- ')
    if clean and len(clean)<150 and re.search(r'\b(?:S|M|N|B|K|H|D|L|dim|shape|seq_len|seqlen|heads)\s*[:=]\s*[\d([]',clean,re.I) and 'time' not in clean.lower():shape=clean;break
   if not shape:shape='作者本段未单独标明几何'
   samples[shape].append((i,n,key,label,float(t[1]),t[2].lower()))
  for (sym,loc),vals in codeids.items():
   start=vals[0];n=start[1];coord=loc.split(' | ')[0].split(';')[0];match=re.match(r'([^:]+):(\d+)',coord);uri=url(repo,match[1],int(match[2])) if match else url(repo,path,n)
   o.append(region(p,start[2])+' '+code(sym)+' 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义]('+uri+')')
   for i,_,_ in vals:out.append(['r03_b_leetcuda.tsv',i,p+'#'+start[2],'具名 CUDA 变体与源码本体；不推定某次实跑'])
  for shape,items in samples.items():
   o.append('### '+esc(shape));vs=[]
   for i,n,key,ln,tm,unit in items:
    vs.append([region(p,key)+' '+code(ln),f'{tm*dict(ms=1000,us=1,s=1000000)[unit]:.6g} µs','[作者计时行]('+url(repo,path,n)+')']);out.append(['r03_b_leetcuda.tsv',i,p+'#'+key,'从作者该形状的单变体时间换算；时窗非 NCU'])
   o.append(table(['作者变体标签','独立换算的时间','原位置'],vs))
  if o:
   page(p,topic+' · 原 CUDA 变体与计时边界','按相同 shape 对照标量、向量或 packed 变量，先核输入类型和边界处理。这里的时间来自作者 README，不能把编译命令示例中的架构当成设备回显，亦不能作为单条指令的吞吐。','\n\n'.join(o),parent);sub(parent,link(parent,p,topic+' 的实现/原测窗口')+'。')
 # Hashed correctness cache is not evidence of execution: make the independent cache row retrievable by problem/dtype.
 valid=defaultdict(list)
 for r in allrows('r03_b_correctness_cache_versions.tsv'):
  if r['repo'].startswith(('reference-projects/cutlass','reference-projects/flashinfer/3rdparty/cutlass','reference-projects/DeepGEMM/third-party/cutlass')):valid[r['blob']].append(r)
 gr=defaultdict(list)
 for i,r in rows('r03_b_correctness_cache.tsv.gz'):
  if r['blob'] not in valid:out.append(['r03_b_correctness_cache.tsv.gz',i,'','该缓存没有在已核独立准入上游取得相同 blob']);continue
  a=valid[r['blob']][0];gr[r['operation']].append((i,r,a))
 parent=CUDA+'#validation'
 for op,rs in gr.items():
  grouped=defaultdict(list)
  for i,r,v in rs:grouped[r['problem_and_layout_key'],r['datatype_key'],r['blob'],r['source_line']].append((i,r,v))
  ks=sorted(grouped)
  for j,batch in enumerate(chunks(ks,100),1):
   p='programming/cuda-cpp/cutlass-'+slug(op)+'-reference-cases'+('-'+str(j) if len(ks)>100 else '')+'.md';o=[]
   for key in batch:
    prob,dt,bl,line=key;ll=grouped[key];i,r,v=ll[0];sid='case-'+sh('|'.join(key))[:12];o.append(region(p,sid)+' '+code(prob)+' 采用 '+code(dt)+' 的输入、累加和输出编码。原缓存键含 '+r['input_hash_count']+' 份输入哈希，'+('含' if r['output_hash_present']=='yes' else '未提供')+'参考 D 哈希。 [独立准入的定版缓存]('+url(v['repo'],v['path'],int(line))+')')
    for i,_,_ in ll:out.append(['r03_b_correctness_cache.tsv.gz',i,p+'#'+sid,'用同 blob 的独立上游证明参考缓存语义；不计为通过/板测'])
   page(p,'CUTLASS '+op+' · 输入布局和输出哈希的匹配'+('（'+str(j)+'）' if len(ks)>100 else ''),'使用缓存时，必须同时匹配 operation、问题形状、步长/布局、dtype、输入与系数。输出摘要对应这种组合，在另一个架构拿到相同测试名并不能替代实际执行。以下只判断某个组合会使用哪类 oracle，原哈希仍在定版缓存。','\n\n'.join(o),parent);sub(parent,link(parent,p,op+' 参考缓存'+('（'+str(j)+'）' if len(ks)>100 else ''))+'。')
 dump('r15_b_special_more.tsv.gz','source_table source_line primary disposition',out)
if __name__=='__main__':run()
