from r15_b_common import *
from r15_b_profile import table
from decimal import Decimal,InvalidOperation
def run():
 cases={r['member']:r['primary'] for r in allrows('r15_b_public_reports.tsv')};casekeys={k:(k.split('/')[0].replace('campaign-','C').replace('gemm-profile-hot','G')+'-'+Path(k).name.split('_')[0].replace('calibration','cal')) for k in cases}
 fields=defaultdict(list)
 for i,r in rows('r08_b_report_fields.tsv.gz'):fields[r['field']].append((i,r))
 roles={
 'registers_per_thread':'每线程源报告请求的寄存器数','registers_per_thread_allocated':'按资源粒度折算出的每线程已分配寄存器','shared_mem_per_block':'每 CTA 的共享内存用量','shared_mem_per_block_allocated':'按资源粒度分配给每 CTA 的共享字节','shared_mem_per_block_static':'每 CTA 的编译期静态 shared','shared_mem_per_block_dynamic':'每 CTA 由 launch 指定的动态 shared','shared_mem_per_block_driver':'由驱动为此 CTA 预留的 shared','shared_mem_config_size':'本次 kernel 对应的共享内存配置大小','barrier_count':'该 kernel 需要的硬件 barrier 数','stack_size':'该 kernel 的栈大小，依原单位','persisting_l2_cache_size':'已设置的 persisting L2 保留容量',
 'occupancy_cluster_gpu_pct':'全 GPU 范围的理论 cluster 占用百分比','occupancy_cluster_pct':'cluster 资源口径的理论占用百分比','cluster_max_active':'在当次资源和 cluster 几何下可同时驻留的 cluster 数','cluster_max_potential_size':'在本次配置下可用的最大潜在 cluster 规模','cluster_scheduling_policy':'该 launch 请求的 cluster 调度策略标识','uses_blocks_as_clusters':'本次 launch 是否按 block-as-cluster 模式组织','uses_cdp':'是否使用 CUDA Dynamic Parallelism','uses_green_context':'是否由 green context 发起','uses_mps':'是否在 MPS 配置下执行','uses_vgpu':'是否在 vGPU 配置下执行','execution_model':'该次发射所属的执行模型标识','func_cache_config':'为函数设置的缓存配置标识','sm_count':'对本次 launch 可见的 SM 数','tpc_count':'本次 launch 报告的 TPC 数量','tpc_enabled':'本次 launch 的 TPC 可用配置，按原属性解释','waves_per_multiprocessor':'按当前 kernel 和网格推算每 SM 需要的波数','block_size':'每个 CTA 的线程总数','cluster_size':'每个 cluster 的 CTA 数','preferred_cluster_size':'首选 cluster 内的 CTA 数','grid_size':'网格的 CTA 总数','user_grid_size':'用户配置的网格 CTA 数','thread_count':'该次 grid 的线程总数'}
 sensitive={'Process ID','Host Name','Process Name','numa__cpu_affinity','numa__id_cpu','numa__id_memory','launch__function_pcs','launch__kernel_name','numa__dev_display_name_all','nvlink__dev0Id','nvlink__dev1Id','nvlink__dev_display_name_all','nvlink__source_ports','nvlink__destination_ports'}
 out=[];p0=BF+'#metrics';gr=defaultdict(list)
 for key,rr in fields.items():
  if key.startswith('device__attribute_'):continue
  title='';meaning='';limit=''
  if key in sensitive:
   for i,r in rr:out.append([i,r['report'],key,'原环境定位或结构/枚举列，仅在原报告按相应 API 读取',''])
   continue
  if key in ('ID','Context','Stream','Device','Kernel Name','Grid Size','Block Size','CC') or 'Domain:' in key or key in ('launch__context_id','launch__device_id','launch__stream_id'):
   for i,r in rr:out.append([i,r['report'],key,'按报告 SHA、同一 action 和实际采集范围归并',cases[r['report']]])
   continue
  if key.startswith('launch__'):
   base=key[8:]
   if base.startswith('occupancy_per_'):
    title='occupancy-curves';meaning='有关 '+base[14:].replace('_',' ')+' 的占用率参数扫描。raw 标量没有 occupancy 百分比单位；应从原 report 对象的逐实例输入/输出读整条阶梯，不能把表中的无单位编码当成可驻留 warp 或 CTA 数。';limit='shape-info'
   elif base.startswith('occupancy_limit_'):
    title='occupancy-limits';meaning='单独按 '+{'barriers':'barrier','blocks':'块数上限','registers':'寄存器','shared_mem':'共享内存','warps':'warp 容量'}[base.removeprefix('occupancy_limit_')]+' 计算的理论驻留 CTA 上限。各资源上限对同一 launch 取最小值，再与实测活跃 warp 分开解释。'
   elif base in roles:meaning=roles[base];title='launch-geometry' if any(w in base for w in ('dim','size','cluster','grid','block','waves','tpc','thread_count','sm_count')) else 'launch-resources'
   elif m:=re.fullmatch(r'(preferred_cluster|cluster|user_grid|grid|block)_dim_([xyz])',base):
    meaning={'cluster':'cluster 的 CTA','preferred_cluster':'首选 cluster 的 CTA','block':'CTA 的线程','grid':'实际 grid 的 block','user_grid':'用户 grid 的 block'}[m[1]]+'，沿 '+m[2]+' 轴的数目';title='launch-geometry'
  elif key.startswith(('dram__','l1tex__','sm__cycles_elapsed')):
   stem=key.split('.')[0];qual=key.split('.')[1];title='memory-and-clocks'
   name='DRAM 接口读取字节' if 'bytes_read' in stem else 'DRAM 接口写入字节' if 'bytes_write' in stem else 'global TMA 从 L2 流经 L1TEX 的读取字节' if stem.startswith('l1tex') else '按 elapsed 窗换算的 SM 时钟率'
   meaning=name+'。原 rollup 为 '+{'avg':'各计量实例的平均','max':'各计量实例的最大值','min':'各计量实例的最小值','sum':'所有实例的总和'}[qual]+'。'+('总和时钟不能当作单 SM 核心时钟。' if key.endswith('sum.per_second') else '比较不同 rollup 时先确认计量实例与窗口。')
  elif key.startswith(('sm__maximum','smsp__maximum')):
   title='occupancy-limits';meaning=('每个 SMSP' if key.startswith('smsp__') else '每个 SM')+'在 active cycle 内理论可有的 warp '+('百分比' if key.endswith('pct') else '数量')+'，实际 occupancy 另需 achieved-active-warp 指标。'
  elif key.startswith('profiler__'):
   title='replay';meaning={'profiler__perfworks_session_reuse':'PerfWorks 会话的复用状态','profiler__replayer_passes':'完成这组指标所使用的 replay pass 数','profiler__replayer_passes_type_warmup':'采集器统计的 warmup pass 数，独立于应用自行运行的五次预热'}[key]
  elif key.startswith(('nvlink__','c2clink__')):
   title='interconnect-fields';name=key.split('__')[1];meaning={'bandwidth':'原报告的链路带宽结构属性','present':'该类链路在本报告中的存在标识','enabled_mask':'已启用链路的位掩码（每个置位表示一项）','max_count':'可表示的链路数上限','count_logical':'逻辑链路数量字段','count_physical':'物理链路数量字段','is_direct_link':'是否直连','is_nvswitch_connected':'是否通过 NVSwitch','peer_access':'peer 访问能力标识','peer_atomic':'peer 原子能力标识','system_access':'系统访问能力标识','system_atomic':'系统原子能力标识','dev0type':'端点 0 的类型','dev1type':'端点 1 的类型'}.get(name,'该链接的结构字段');meaning+='。零或空的 raw rollup 不能代替端点矩阵和一次真实 P2P 传输。'
  if not title or not meaning:
   for i,r in rr:out.append([i,r['report'],key,'待核：原字段编码仍需本版 API 解释',''])
   continue
  gr[title].append((key,meaning,limit,rr))
 for title,groups in gr.items():
  pg=BF.replace('b300-bf16-gemm','b300-'+title);o=[]
  for key,meaning,limit,rr in groups:
   anchor=slug(key)+'-field';o.append(region(pg,anchor)+'\n\n## '+code(key)+'\n\n'+meaning)
   by=defaultdict(list)
   for i,r in rr:
    by[r['reported_base_unit'],r['author_and_import_value']].append(r['report']);out.append([i,r['report'],key,'同字段、同量纲、保留原采集身份',pg+'#'+anchor])
   if limit=='shape-info':o.append('本批 '+str(len(rr))+' 个 action 均返回这个结构列。请在原报告的 Occupancy 视图或 Report API 检查与参数点相联的实例。');continue
   if len(by)<=6:
    data=[]
    for (u,v),reps in by.items():
     label='全部 '+str(len(rr))+' 份已返回报告' if len(reps)==len(rr) else '、'.join(link(pg,cases[k],casekeys[k]) for k in reps)
     data.append([code(v)+' '+(u or '（原单位栏空）'),label])
    o.append(table(['同值、单位','确实返回该值的 action'],data))
   else:
    # Preserve report identity, normalized values and units while comparing effects, no raw table replication.
    series=defaultdict(list)
    for (u,v),reps in by.items():
     for k in reps:series[k.split('/')[0]].append((k,v,u))
    for series0,vals in sorted(series.items()):
     vals.sort()
     o.append('**'+series0+'**　'+'；'.join(link(pg,cases[k],casekeys[k])+' '+v+' '+u for k,v,u in vals)+'。')
  name={'occupancy-curves':'占用率参数扫描与原实例','occupancy-limits':'理论驻留上限与实际并行','launch-geometry':'网格、cluster 与波数','launch-resources':'函数资源和执行模式','memory-and-clocks':'物理读写、TMA 与各级时钟','replay':'重放及预热遍数','interconnect-fields':'互连报告的结构字段'}[title]
  page(pg,'B300 · '+name,'这批报告均采自同一公开研究，collector 2025.4.0.0、importer 2025.4.1.0。C1/C2/C3 指三个独立 campaign，G 指 GEMM 或校准部分；相同编号在不同 campaign 中仍是不同 action。链接可打开对应报告 SHA、函数及输入。','\n\n'.join(o),p0);sub(p0,link(p0,pg,name)+'。')
 dump('r15_b_raw_metrics.tsv.gz','column_record report key disposition primary',out)
if __name__=='__main__':run()
