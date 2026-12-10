from r15_b_publish_core import *
from decimal import Decimal as N
def run():
 p='programming/cuda-cpp/attention-measurement-windows.md';par=KERN+'#libraries';src=allrows('r03_b_cula_author_rows.tsv');repo='reference-projects/cuLA';rv='6cacc37fd420e72c859c1dec6c870a13dc2a0e9a';pairs=defaultdict(dict);ks=defaultdict(dict);remaining=[];links=[]
 def measures(r):return dict(m.rsplit('=',1)for m in r['measures_with_original_column_labels'].split(' | '))
 def env(name):
  s=g(POOL/repo,'show',rv+':'+name).decode().splitlines();header=' '.join(s[:10]);return re.search(r'\*\*GPU:\*\*\s*([^|]+)',header)[1].strip(),re.search(r'\*\*CUDA:\*\*\s*([^|]+)',header)[1].strip()
 for i,r in enumerate(src,2):
  reg=r['operator_and_regime'];ms=measures(r);f=r['source'];cf=r['config']
  if 'Lightning Attention / Decode' in reg and 'cuLA (ms)'in ms and re.fullmatch(r'B=\d+',cf):
   pairs[f,int(cf[2:])]['kernel' if 'Kernel-Only'in reg else 'wrapper']=(N(ms['cuLA (ms)'])*1000,i,r);continue
  if 'KDA Decode'in reg and 'cuLA v-last (ms)'in ms and 'cuLA k-last (ms)'in ms and re.fullmatch(r'N=\d+',cf):
   hh=re.search(r'H=(\d+), HV=(\d+), K=(\d+), V=(\d+)',reg)
   if hh:ks[f,hh.groups()][int(cf[2:])]=(N(ms['cuLA v-last (ms)'])*1000,N(ms['cuLA k-last (ms)'])*1000,i,r);continue
  remaining.append((i,r))
 lines=[];byf=defaultdict(dict)
 for (f,b),pair in pairs.items():
  if 'wrapper' in pair and 'kernel' in pair:byf[f][b]=pair
 for f,bs in sorted(byf.items()):
  card,cuda=env(f);sid='wrapper-'+slug(card+'-'+cuda);ordered=sorted(bs);m0=next(iter(bs.values()))['kernel'][2];cells=[]
  for b in ordered:
   k0,i0,_=bs[b]['kernel'];w0,i1,_=bs[b]['wrapper'];cells.append(str(b)+' → '+f'{k0:g}/{w0:g}')
   links.extend([(i0,p+'#'+sid,'相同环境与 batch 的 kernel-only 绝对计时'),(i1,p+'#'+sid,'相同环境与 batch 的 full wrapper 绝对计时')])
  lines.append([region(p,sid)+card+', CUDA '+cuda,'；'.join(cells),orig(repo,f,int(m0['row']),max(int(y[2]['row'])for bb in bs.values() for y in bb.values()),'两种作者窗口')])
 kv=[]
 for (f,dims),z in sorted(ks.items()):
  card,cuda=env(f);sid='layout-'+slug(card+'-'+cuda+'-'+dims[0]);cc=[];indices=sorted(z)
  for n in indices:
   v,k,i,r=z[n];cc.append(str(n)+' → '+f'{v:g}/{k:g}');links.append((i,p+'#'+sid,'同一 KDA 输入的 v-last / k-last 绝对两窗'))
  kv.append([region(p,sid)+card+', CUDA '+cuda,' / '.join(dims),'；'.join(cc),orig(repo,f,int(z[indices[0]][3]['row']),int(z[indices[-1]][3]['row']),'原布局对照')])
 sweep=defaultdict(list)
 for i,r in remaining:
  ms=measures(r);native=next(((k,v) for k,v in ms.items()if re.fullmatch(r'cuLA\s*\((?:ms|us)\)',k,re.I)),None)
  if native:sweep[r['source'],r['operator_and_regime']].append((i,r,N(native[1])*(1000 if 'ms' in native[0]else 1)))
 sweep_rows=[]
 for (f,reg),vals in sorted(sweep.items()):
  if len(vals)<2:continue
  # Express the subset that genuinely answers a fixed-workload shape/distribution comparison.
  curves=defaultdict(list)
  for i,r,tm in vals:
   c=r['config']
   m=re.fullmatch(r'B=(\d+), T=(\d+)',c)
   if m:curves['B='+m[1]].append((m[2],i,r,tm));continue
   m=re.match(r'Config=(uniform|random|skewed)\s+(\d+)seqs T=(\d+)\s*(.*)$',c)
   if m:curves['请求='+m[2]+'，总 T='+m[3]].append((m[1]+' '+m[4],i,r,tm));continue
   m=re.match(r'N \(seqs\)=(\d+), T=(\d+)',c)
   if m:curves['请求='+m[1]].append((m[2],i,r,tm))
  for conf,entries in curves.items():
   if len(entries)<2:continue
   card,cuda=env(f);sid='sweep-'+sh(f+reg+conf)[:10];first=entries[0][2];col='；'.join(tag+' → '+f'{tm:g}'for tag,i,r,tm in entries)
   sweep_rows.append([region(p,sid)+card+' / '+cuda,esc(reg),conf,col,orig(repo,f,int(first['row']),int(entries[-1][2]['row']),'原工况')])
   for tag,i,r,tm in entries:links.append((i,p+'#'+sid,'同一作者版本、算子和请求条件下的原生工时曲线'))
 out=['## Wrapper 与 kernel-only\n\n以下均是 H=64、D=128、BF16、T=1 的 Lightning Attention decode。每个数对单位 µs，前项是 kernel-only，后项是完整 wrapper。例：GB300 的 B=1 从约 11 µs 变为约 15 µs，包装成本在小任务明显；B=256 的两个独立读数可以反向，不能用单次差当作固定 host 开销。只在相同配置比较，重测应以相同 stream、预热及采样边界配对。\n\n'+table(['作者 GPU / 版本','B → kernel / wrapper（µs）','出处'],lines),
 '## K-last 与 V-last 的状态布局\n\n一次 decode 的 T=1，下面两份原件固定 K=128、V=128 和各自的 query/value 头数，并在同一个 N 上比较两种状态布局。H20-3e、H=8 的 N=1 时 v-last/k-last 为 32.2/30.9 µs；N=256 则为 2,145.1/1,767.8 µs。这个差值属于同一实现族的布局改动，不能归因给一次特定内存指令。\n\n'+table(['作者 GPU / CUDA','H / HV / K / V','N → v-last / k-last（µs）','原出处'],kv)]
 if sweep_rows:out.append('## 固定序列长度和变长请求如何选参\n\n同一 B 只改 T；同样的请求数与总 token 数只改长度分布。表中为 cuLA 原生实现的换算 µs，没有把另一种前端的排名当成硬件结论。某个变长分布用时间更长时，下一步在相同划分下检查末波与每组 tile 数。\n\n'+table(['作者 GPU / CUDA','算子和测窗','固定条件','T 或分布 → µs','来源'],sweep_rows))
 page(p,'注意力实现 · 哪些计时可用于判断 wrapper、状态布局和变长代价','先固定卡、软件版、输入及计时边界，再改变一个可控因素。以下选择 cuLA 固定提交 6cacc37f 中能形成这些对照的结果；原文独立报告的跨项目速度比分母不作为指令或设备参数。','\n\n'.join(out),par);sub(par,link(par,p,'用原 GB300/GB200/H20 的配对窗口区分 wrapper、状态布局与变长代价')+'。')
 p2='programming/cuda-cpp/vector-copy-tail.md';root='reference-projects/LeetCUDA';f='kernels/dot-product/dot_product.cu';readme='kernels/dot-product/README.md'
 page(p2,'四路向量 dot product · 怎样同时避免漏算和越界','同样是 FP32，标量 kernel 先检查 idx<N，再取一个元素；原向量 kernel 把 a[idx]、b[idx] 先作为 float4 读，再判断 idx<N。末尾没有四个可访问元素时，判断点积是否参与归约已经太晚。'+orig(root,f,35,55,'标量路径')+' · '+orig(root,f,63,86,'float4 加载发生在谓词前'),
 '## 从公开 wrapper 追到尾块\n\n每个线程取四个连续 FP32。以 source 的非二维 flatten 路径为例，grid 使用 ceil(N/256) 后再整除 4。N=1025 时得到一个 block，只处理 1024 个元素，漏掉第 1025 项。若仅把 grid 改成向上取整，第二个 block 仍会按 float4 读其不完整尾部。应在发出向量读之前保证地址满足对齐且四个元素均有效；再用单独的标量尾部，或者给输入提供并明确验证足够的 padding。两个输入要独立检查。'+orig(root,f,251,294,'dtype、维数分支和元素数')+'\n\n## 一个能复现错误结果的可控输入\n\n用一维长度 1025 的 A、B，前 1024 项均置 0，仅最后一项分别设 2 和 3。正确点积为 6，漏掉尾元素的路径会返回 0。另测相同张量向前偏移一个 float 的视图，以确认到 16 B 边界的真实对齐。作者 README 的 S=1024、K=1024 情况下，标量和四路向量报告分别约为 11.25 和 11.34 µs。那是整函数作者运行，只说明在该形状向量宽度并未带来可见加速；示例编译命令中的 Ada 不是这次采集的设备回显。'+orig(root,readme,12,32,'原命令和这一形状的计时'),CUDA+'#copy');sub(CUDA+'#copy',link(CUDA,p2,'N=1025 时，增大 grid 为什么仍不够')+'。')
 sub(H100+'#other-cards','**H100 SXM 上的独立 Hadamard 实验。** 对 M=16,384、N=32,768、BF16，作者的 EPT=32 与 64 分别对应 1,024 与 512 线程/CTA，均为 1 CTA/SM。有效带宽为 2,512 和 2,102 GB/s。更大的每线程工作量并未加速这一题；同时观察到活跃 warp 更少且 long scoreboard 更高。要区分较少 shared 指令与较弱延迟隐藏，应对同输入分别核每 SM 可发射 warp 和有效字节。这里的作者工况与该页开头的 H100 PCIe 单 launch 来自不同设备。'+orig('reference-projects/quack','AI/hadamard_roofline_analysis.md',1,60,'作者比较的原窗口')+'。')
 dump('r15_b_release_cula.tsv','R3_line primary semantic_scope',links)
if __name__=='__main__':run()
