from r15_b_publish_core import *
from r09_a_reference import fetch,SUITES,REV
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import quote
def pretty(v):
 if isinstance(v,(list,tuple)):return '×'.join(str(x)for x in v)
 if isinstance(v,dict):return ', '.join(str(k)+'='+str(x) for k,x in v.items())
 return str(v)
def numeric_case(c):
 primary=c.get('shape') or c.get('dense') or c.get('einsum_dims') or c.get('grouped') or c.get('m_grouped') or c.get('masked') or None
 args=c.get('args',[]);opts={}
 for j,a in enumerate(args):
  if not isinstance(a,str) or not a.startswith('--'):continue
  k,eq,v=a.partition('=');val=v if eq else args[j+1] if j+1<len(args) and not str(args[j+1]).startswith('--') else ''
  if val!='':opts[k.lstrip('-').replace('-','_')]=val
 if primary is None:
  if all(k in opts for k in ('m','n','k')):primary=[opts[k]for k in ('m','n','k')]
  else:primary=next((v for k,v in opts.items() if k in ('mnkl','problem_shape','shape','problem_size','m_n_k_l')),None)
 if primary is None:
  dims={k:v for k,v in c.items()if k in ('m','n','k','l','b','t','g','h','d','head_dim','batch_size','m_sizes','n_sizes','k_sizes','expert_sizes','groups','num_experts','einsum','params') and not isinstance(v,dict) and len(str(v))<100}
  primary=pretty(dims) if dims else ''
 extras=[]
 for k in ('batch','layout','beta','epilogue','cta_group','cluster','sms','einsum','scale_granularity','disable_2cta','causal','split_kv','topk'):
  if k in c and len(str(c[k]))<95:extras.append(k+'='+pretty(c[k]))
 params=c.get('params',{})
 if isinstance(params,dict):
  for k in ('causal','head_dim','topk','groups','tile_m','block','ab_dtype','sf_dtype','split_kv','sf_vec_size','mma_tiler_mn','cluster_shape_mn','use_tmem_red','num_buffers'):
   if k in params:extras.append(k+'='+pretty(params[k]))
 for k in ('sf_vec_size','mma_tiler_mn','cluster_shape_mn','ab_dtype','sf_dtype','d_dtype','s','seqlen'):
  if k in opts:extras.append(k+'='+str(opts[k]))
 return (pretty(primary) if primary else ''),', '.join(extras)
def run():
 rr=allrows('r09_a_reference.tsv');ver={r['pinned_url'].split('/')[-1].removeprefix('cases_').removesuffix('.json'):r for r in allrows('r09_a_reference_sources.tsv')};base='https://github.com/CycleScope-project/CycleScope/blob/'+REV+'/';root='profile/nsight-compute/nvidia-sm103/2026.1.1.0/';para=BF+'#active-cycles';out=[];trace={r['case']:r for r in allrows('r09_a_capture.tsv')}
 introductions={'cublas':'固定 M/N/K 后，beta=0 与读旧 C 的 beta=1、带偏置/GELU 的 epilogue 还是不同工作。用 batch、layout 和实际选择的函数筛条件，再比较重复窗口。','cutlass':'先分普通 GEMM、blockwise 与 native blockscaled，再核 A/B/scale 表示、tile 与 cluster。举例 C04 的 33,190 个 active cycles 是最忙 SM 的三次中位，不是整卡平均或 wall time。','deepgemm':'稠密 GEMM 比 M/N/K；einsum 比下标关系及各维；grouped 还要比每 expert 的有效行数。只比较总元素数会掩盖空组和长尾。','flashattention':'将 forward、backward、MLA 分开，保留 Q/KV 长度、GQA 头数和 head_dim。表中的形状取原 manifest 的实际数值，作者的 shape_tag 有时仍保存基准族名，不能覆盖该行的 shape。','flashinfer':'不同 routine 可能执行 paged attention、RoPE、稀疏、量化或 GEMM。先限同一 routine，再对相同页大小、head 或 dtype 与 CTA 配置；全套并非同一个算子的缩放曲线。','flashmla':'稀疏或稠密、split-KV 与非 split、head 与可见 KV 长度会改变工作量。比较时应以实际形状与 kernel ordinal 找这一次调用。','triton':'此处仅记录作者的 GPU 参考计量。保留实际 shape 和输入签名，以便在同一计量窗口比较；这组前端不作为 Programming 的实现或教程。'}
 with ThreadPoolExecutor(max_workers=3) as po:man={t[0]:t for t in po.map(fetch,SUITES)}
 for suite in SUITES:
  _,mfile,bl,dig,idx=man[suite];assert dig==ver[suite]['sha256'] and bl==ver[suite]['git_blob'];p=root+'b300-'+suite+'-active-cycles.md';g=defaultdict(list);rowsout=[]
  for i,r in enumerate(rr,2):
   if r['suite']!=suite:continue
   uid=r['case'];ix,c=idx[uid];assert r['case_manifest_path_and_pointer']==mfile+'#/cases/'+str(ix)
   shape,extras=numeric_case(c);a=slug(uid);out.append((i,uid,r['reference_source_line'],p+'#'+a));source_line=r['reference_source_line'].split(':')[-1]
   caseinfo=(c.get('dtype') or c.get('edtype') or c.get('ab_dtype') or '')+(' '+shape if shape else '')+('，'+extras if extras else '')
   if not caseinfo.strip():caseinfo='原工况 '+(c.get('family') or uid)
   g[c.get('stratum',c.get('family','其他'))].append((region(p,a)+' ['+uid+']('+base+r['reference_source_line'].split(':')[0]+'#L'+source_line+')',esc(caseinfo),r['ordinal']+' · '+code(r['grid_block_cluster']),f'{int(r["sm__cycles_active.max_median"]):,}（{int(r["min"]):,}–{int(r["max"]):,}）',f'{int(r["sm_clock_khz"]):,}'))
  for fam,entries in g.items():
   rowsout+=['## '+esc(fam),table(['作者 case · 原参考行','计算输入/差异参数','ordinal · grid/block/cluster','active cycles 中位（范围）','SM 时钟 kHz'],entries)]
  tr=[z for z in trace.values() if z['case'] in idx and z['case'] in {u[1] for u in out if u[3].startswith(p)}]
  if tr:
   rowsout+=['## 与另行 trace 能否配对',table(['case','trace launch','NCU ordinal','函数名相同','几何相同','判读'],[(code(z['case']),z['trace_launch_number'],z['NCU_reference_ordinal'],z['literal_kernel_equal'],z['literal_grid_block_cluster_equal'],'即使两列相同，独立采集的 ordinal 仍不可当同一 launch 或 PC 采样') for z in tr])]
  intro=introductions[suite]+'\n\n作者环境是 B300 SXM6 AC、NCU 2026.1.1.0 build 37634170、nvcc 13.2.78。每次取各 SM 中最大的 `sm__cycles_active.max`，三次重复再取中位及最小/最大值，cache-control all、clock-control none。原表没有提供逐次 Session 或全部 rep。函数全名按下表的 case/ordinal 对上作者 reference 原行，形状按固定 [工况 manifest]('+base+mfile+')。'
  page(p,'B300 '+suite+' · 同一工作负载的活跃周期',intro,'\n\n'.join(rowsout),para);sub(para,link(para,p,suite+' 的原工况及重复窗口')+'。')
 dump('r15_b_release_cyclescope.tsv','R9_line case source primary',out);assert len(out)==500
if __name__=='__main__':run()
