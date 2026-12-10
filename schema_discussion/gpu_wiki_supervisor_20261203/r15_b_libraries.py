from r15_b_common import *
from r15_b_profile import table
from r15_b_assert import url
from r03_b_source import POOL,g
import io,itertools
def run():
 result=[];parent=KERN+'#flashinfer-dispatch';p=KERN.replace('target-selection','flashinfer-backend-selection');groups=defaultdict(list)
 for i,r in rows('r03_b_flashinfer_dispatch.tsv'):groups[r['routine']].append((i,r))
 content=[]
 for routine,rr in groups.items():
  by=defaultdict(list);id_='api-'+slug(routine)
  for i,r in rr:by[r['backends']].append(r['cc']);result.append(['r03_b_flashinfer_dispatch.tsv',i,p+'#'+id_,'文档列出的后端与未列状态'])
  content.append(region(p,id_)+'\n\n## '+code(routine)+'\n\n'+'；'.join('CC '+', '.join(arch)+' '+('列出 '+code(back) if back else '在该程序的这版表中没有条目') for back,arch in by.items())+'。 [作者的 routine 行]('+url('reference-projects/flashinfer','benchmarks/README.md',int(rr[0][1]['benchmarks_README_line']))+')')
 page(p,'FlashInfer · 已知 CC 怎样选下一组 benchmark 后端','这份列表来自 0cb2bc9b 的 benchmark 文档。某栏为空时不能从这里认定 kernel 无法编译。列入备选后还需过 wrapper 的实际类型/对齐门禁，查 JIT 目标、当前 tactic 和此次执行的 kernel。','\n\n'.join(content),parent);sub(parent,link(parent,p,'逐 routine 的架构和后端选择')+'。')
 parent=CPP+'#atom-selection';p=CPP.replace('b300-blockscaled-gemm-layout','sm103-unit-test-configurations');content=[]
 for i,r in rows('r03_b_sm103_tests.tsv'):
  id_='test-'+str(i-1);n=int(r['start'])
  content.append(region(p,id_)+' **'+code(r['suite'])+'**。测试名 '+code(r['declared_case_label'])+'，实际 mainloop tile 与 cluster 为 '+code(r['actual_mainloop_tile_and_cluster'])+'。调度器 '+code(r['mainloop_schedule'])+'，A/B payload 与 scale 采用 '+code(r['operand_and_scale'])+'。以 '+code(r['test_runner'])+' 检验结果；仅有定义。 [具体源码]('+url('reference-projects/cutlass',r['path'],n,int(r['end']))+')');result.append(['r03_b_sm103_tests.tsv',i,p+'#'+id_,'实际参数与测试名、运行状态分列'])
 page(p,'SM103 block-scaled GEMM · 从测试名回到真正的 tile','选配置时先读实例化参数。SM103 编译门禁打开后，TestSmall 的定义用 alpha=1、beta=0 的项与参考相核；现有源码定义证明预期检查行为，目标卡执行结果须另取。第一种测试名里含 256×256，但该实例 CTA tile 是 128×128×768。','\n\n'.join(content),parent);sub(parent,link(parent,p,'每种 SM103 测试的真实 tile、scale 和执行边界')+'。')
 # Extract version-specific numeric facts and interpret each configuration rather than exporting full author manuals.
 vers=defaultdict(list)
 for r in allrows('r03_b_manual_versions.tsv'):
  if 'tilelang' in r['repo'] or 'actlize' in r['repo'] or 'sail' in r['repo']:continue
  vers[r['blob']].append(r)
 pairs=defaultdict(dict); old=defaultdict(set)
 for i,r in rows('r03_b_manual_cells.tsv.gz'):
  if r['blob'] not in vers:result.append(['r03_b_manual_cells.tsv.gz',i,'','来源位置只在排除父修订出现']);continue
  key=(r['source_path'],r['section'],r['blob'],r['table_header_line'],r['source_line'],r['row_key']);pairs[key][r['column'].strip('*')]=r['typed_value'].strip('*');old[key].add(i)
 by=defaultdict(list)
 for k,cols in pairs.items():
  path,section,blob,h,l,key=k
  clean=lambda s:re.sub(r'\[([^]]*)\]\([^)]*\)',r'\1',s.replace('**','').replace('`','')).strip()
  cols={clean(kk):clean(vv) for kk,vv in cols.items() if clean(vv) and clean(vv) not in ('-','—','N/A')}
  if not cols or ('quickstart' in path and list(cols)==['Contents']): 
   result.extend(['r03_b_manual_cells.tsv.gz',i,'','手册导航或空格；该格无独立技术数值'] for i in old[k]);continue
  where=Path(path).stem.replace('_','-').lower();pg=CPP.rpartition('/')[0]+'/cutlass-'+slug(where)+'-conditions.md';base=CPP+'#versioned-sources'
  # Multiple versions with equal scoped row may share a reading only when column mapping agrees.
  q=tuple(sorted(cols.items()));by[pg].append((k,clean(key),q,old[k],section))
 for pg,rs in by.items():
  grouped=defaultdict(list)
  for rec in rs:
   k,key,q,ix,sec=rec;grouped[sec,key,q].append(rec)
  o=[]
  for (sec,key,q),parts in grouped.items():
   cols=dict(q);rec=parts[0];k=rec[0];path,sec,bl,h,l0,_=k;v=next((a for a in vers[bl] if a['repo']=='reference-projects/cutlass'),vers[bl][0]);id_='row-'+sh(str((sec,key,q)))[:14];params=[]
   if 'Mma Tile Shape' in cols:
    shape=cols.pop('Mma Tile Shape');yes=[f for f in ['TN','TT','NT','NN'] if cols.pop(f,'')=='Y'];params.append('MMA tile '+code(shape)+('，列为支持的布局是 '+', '.join(yes) if yes else ''))
   if 'A Alignment' in cols or 'B Alignment' in cols:
    params.append('A/B 元素对齐分别为 '+cols.pop('A Alignment','未给')+' / '+cols.pop('B Alignment','未给')+'；字节数还取决于元素位宽')
   if 'Warp' in cols:params.append('该角色由 warp '+cols.pop('Warp')+' 承担')
   if 'Compute Capability' in cols:params.append('要求目标 '+code(cols.pop('Compute Capability'))+'；工具包版 '+code(cols.pop('CUDA Toolkit','未给')))
   xlat={'1/2 SM':'占用的 SM 数','Dispatch Policy':'调度策略','Throughput':'手册的相对吞吐口径','Unit Test':'上游测试名','A Type':'A 元素','B Type':'B 元素','GMEM Layout':'全局布局','SMEM Layout':'共享布局','Element':'元素类型','Data Type':'数据类型','Instruction Shape':'指令形状','Warp Shapes':'warp 形状','Layouts':'存储布局','AB Layout':'A/B 布局','Dense / Sparse':'稠密性','Target tcgen05.mma.kind':'MMA kind','Description':'取值','Notes':'条件'}
   for c,value in cols.items():
    # source textual notes in the tables describe a tuple, dtype or scope; leave long copyrightable narrative with the source.
    if len(value)>170 and c in ('Notes','Description'):continue
    params.append(xlat.get(c,c)+' '+code(value))
   if not params:
    for a in parts: result.extend(['r03_b_manual_cells.tsv.gz',i,'','原格为未提供结构数据的说明文字，内容回原许可'] for i in a[3]);continue
   o.append(region(pg,id_)+' '+code(key or '该配置')+'（'+esc(sec.split('/')[-1].strip())+'），'+'；'.join(params)+'。 [固定手册第 '+l0+' 行]('+url(v['repo'],path,int(l0))+')')
   for a in parts:result.extend(['r03_b_manual_cells.tsv.gz',i,pg+'#'+id_,'同版本或经逐列相同的参数组合'] for i in a[3])
  page(pg,'CUTLASS · '+Path(path).stem+' 的版本化配置','同名参数存在于多版手册。下面每项按该版的表头、配置、布局、数据类型或层级解释。相对 Hopper 的倍率限于作者原定义，不作为某个 B300 kernel 的实测速率。','\n\n'.join(o),base);sub(base,link(base,pg,Path(path).stem+' 的可用配置')+'。')
 # Author samples: select concrete native methods, separate error/no PERF and runtime scope.
 src='benchmarks/samples/sample_testlist_output.';repo='reference-projects/flashinfer';rev='0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf'
 raw=list(csv.DictReader(io.StringIO(g(POOL/repo,'show',rev+':'+src+'csv').decode())));stdout=g(POOL/repo,'show',rev+':'+src+'txt').decode().splitlines();sol=defaultdict(list);parent=KERN+'#libraries';p=KERN.replace('target-selection','b200-flashinfer-benchmark')
 for i,r in rows('r03_b_flashinfer_b200_join.tsv'):
  idx=int(r['csv_logical_row'])-2;data=raw[idx];sol[int(r['run_header_line'])].append((i,r,data))
 o=[]
 for i,r in rows('r03_b_flashinfer_b200_runs.tsv'):
  n=int(r['run_header_line']);id_='run-'+str(n);result.append(['r03_b_flashinfer_b200_runs.tsv',i,p+'#'+id_,'按 argv 分运行边界']);obs=sol[n]
  if not obs:
   errs=[stdout[int(z)-1].split(']',1)[-1] for z in r['error_lines'].split(',') if z]; o.append(region(p,id_)+' 运行第 '+str(n)+' 行开始，未打印 PERF。'+('有 '+str(len(errs))+' 个错误行，首个在 '+r['error_lines'].split(',')[0]+'。' if errs else '按命令和跳过条件判断。')+' [运行头]('+url(repo,src+'txt',n)+')');continue
  x=obs[0][2];dims=', '.join(k+'='+str(x[k]) for k in ('batch_size','num_qo_heads','num_kv_heads','head_dim_qk','s_qo','s_kv','m','n','k','page_size','causal','q_dtype','kv_dtype','input_dtype','refcheck','allow_output_mismatch') if x.get(k) not in (None,'','None'))
  text1=region(p,id_)+' **'+code(x['routine'])+'**，'+(dims or '以本运行命令的具名配置为准')+'。'
  stats=[]
  for j,y,vv in obs:
   result.append(['r03_b_flashinfer_b200_join.tsv',j,p+'#'+id_,'本次作者 benchmark 的署名 backend/时间窗口']);stats.append(code(vv['backend'])+' 中位 '+str(round(float(vv['median_time'])*1000,4))+' µs，标准差 '+str(round(float(vv['std_time'])*1000,4))+' µs')
  o.append(text1+'；'.join(stats)+'。 [源命令与 PERF]('+url(repo,src+'txt',n,int(obs[-1][1]['stdout_perf_line']))+')')
 page(p,'B200 · FlashInfer 0.6.2 作者 benchmark 的实测与未出数条件','原作者的 B200 stdout 把一次命令的多个 backend 连续打印。每行将其毫秒转换为微秒；过滤例外时先查同一运行是否打开允许误差的选项，只有 PERF 输出的后端才有时间。此处计量不提供 NCU counter 或 B300 兼容保证。','\n\n'.join(o),parent);sub(parent,link(parent,p,'B200 的 FlashInfer 各次运行与未出数边界')+'。')
 dump('r15_b_library_special.tsv.gz','source_table source_line primary disposition',result)
if __name__=='__main__':run()
