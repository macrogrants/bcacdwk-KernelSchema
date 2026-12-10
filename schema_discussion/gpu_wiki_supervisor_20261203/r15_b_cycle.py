from r15_b_common import *
from r15_b_profile import table
from urllib.parse import quote
def run():
 root='profile/nsight-compute/nvidia-sm103/2026.1.1.0/'; ad='https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/'
 gr=defaultdict(list);index=[]
 for i,r in rows('r09_a_reference.tsv'):gr[r['suite']].append((i,r))
 dest=BF+'#active-cycles'; traces={r['case']:r for r in allrows('r09_a_capture.tsv')}
 for suite,rs in gr.items():
  p=root+'b300-'+suite+'-active-cycles.md';content=[];chunks_=defaultdict(list)
  for i,r in rs:
   q=json.loads(r['probe_identity_and_input']);chunks_[q.get('stratum',q.get('family','suite'))].append((i,r,q))
  for name,gg in chunks_.items():
   content.append('## '+name)
   for i,r,q in gg:
    uid=r['case']; sid=slug(uid); index.append([i,uid,r['reference_source_line'],p+'#'+sid]); a=r['reference_source_line'].rsplit(':',1)
    # Some suite inputs are expressed as switches; only select numeric geometry and typed inputs, no source program.
    shape=q.get('shape_tag') or q.get('shape') or q.get('dense','')
    if not shape:
     args=q.get('args',[]);shapes=[]
     for k,v in zip(args,args[1:]):
      if k in ('--m','--n','--k','--mnkl','--mma_tiler_mn','--cluster_shape_mn','--problem-size','--shape') and not v.startswith('--'):shapes.append(k+'='+v)
     shape=', '.join(shapes)
    identity='，'.join(str(t) for t in [q.get('fn') or q.get('kind') or q.get('family'),q.get('dtype'),shape] if t)
    dims=[]
    for k in ('layout','batch','beta','epilogue','cta_group','cluster','sms'):
     if k in q:dims.append(k+'='+str(q[k]))
    lo,med,hi,reps=map(int,[r['min'],r['sm__cycles_active.max_median'],r['max'],r['repeats']]);assert lo<=med<=hi
    body=region(p,sid)+' **'+uid+'**。'+esc(identity)+('；'+', '.join(dims) if dims else '')+'。grid/block/cluster '+code(r['grid_block_cluster'])+'，ordinal '+r['ordinal']+'。'
    body+=f' {reps} 次的最忙 SM 活跃周期中位 **{med:,} cycles**，范围 {lo:,}–{hi:,}，跨度相当于中位的 {(hi-lo)/med*100:.2f}%。'
    body+=' 原行 SM 时钟 '+r['sm_clock_khz']+' kHz，核 '+code(r['kernel'])+'。'
    tr=traces.get(uid)
    if tr:body+=' 独立 trace 的 launch '+tr['trace_launch_number']+'，参考 ordinal '+tr['NCU_reference_ordinal']+'，函数字面相同='+tr['literal_kernel_equal']+'、几何相同='+tr['literal_grid_block_cluster_equal']+'；该 trace 的静态函数有 '+tr['static_instruction_count']+' 条指令。'
    body+=' [原参考行]('+ad+a[0]+'#L'+a[1]+') · [工况定义]('+ad+r['case_manifest_path_and_pointer'].split('#')[0]+')'
    content.append(body)
  intro='选相同 case、目标函数及网格比较活跃周期。作者在 B300 SXM6 AC、driver 580.159.03、nvcc 13.2.78，登记 NCU 2026.1.1.0 build 37634170。每次取 sm__cycles_active.max，即最忙 SM 的活跃周期，随后在独立重复中取中位。换函数、改变占用率或尾波时，最忙 SM 及其窗口都可能变化。原参考以 cache-control all、clock-control none 采集；各次会话及原始二进制报告未随摘要发布。以下为 MIT 研究项目原有计量的条件化读法，原工程的第三方实现按其各自条款。'
  page(p,'B300 '+suite+' · 同工况最忙 SM 的活跃周期',intro,'\n\n'.join(content),dest)
  sub(dest,link(dest,p,f'{suite} 的 {len(rs)} 个原窗口')+'。')
 dump('r15_b_cyclescope.tsv','R9_line case source primary',index)
if __name__=='__main__':run()
