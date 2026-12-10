from r15_b_publish_core import *
from decimal import Decimal as N
def run():
 rr=allrows('r08_b_launches.tsv');rows0={r['report']:r for r in rr};by=defaultdict(dict);units=defaultdict(dict);raw=list(rows('r08_b_report_fields.tsv.gz'));cases={r['member']:r['primary'] for r in allrows('r15_b_release_reports.tsv')};dest={};p=BF.replace('b300-bf16-gemm','b300-resource-and-rollup-checks');p0=BF+'#resources' if (W/BF).read_text().find('<a id="resources">')>=0 else BF+'#occupancy'
 def short(k):return ('G' if k.startswith('gemm-')else 'C'+k[len('campaign-')])+'-'+Path(k).stem.split('_')[0].replace('calibration','cal')
 for i,r in raw:by[r['report']][r['field']]=r['author_and_import_value'];units[r['report']][r['field']]=r['reported_base_unit']
 def compact(x):
  try:d=N(x);return str(int(d)) if int(d)==d else str(d.normalize())
  except:return x
 def group_table(keys,names,prefix,scope,transform=None):
  clustered=defaultdict(list)
  for key,v in by.items():
   if all(f in v for f in keys):clustered[tuple(v[f] for f in keys)].append(key)
  tr=[]
  for i,(vals,reports) in enumerate(sorted(clustered.items()),1):
   sid=prefix+'-'+str(i);d=p+'#'+sid
   for name in reports:
    for fld in keys:dest[name,fld]=d
   disp=transform(vals)if transform else [compact(v) for v in vals];tr.append([region(p,sid)+'、'.join(link(p,cases[k],short(k)) for k in sorted(reports)),*disp])
  return table(['原报告（同一组字段全部相同才并行）',*names],tr)
 groups=[];groups.append(add(p,'identities','怎样逆查每个工况','G 是 gemm-profile-hot，C1–C3 是各独立 campaign 的 ncu 子目录。短名最后的数字是该目录的原报告前缀，cal 是 TMA 流读校准。点击短名可回本次 launch 的读数与工况。原包文件、SHA、grid/block 和采集模式另有 '+link(p,BF.replace('b300-bf16-gemm','b300-report-provenance'),'报告清单')+'。'))
 def k(x):return 'launch__'+x
 resources=list(map(k,('registers_per_thread','registers_per_thread_allocated','shared_mem_per_block_dynamic','shared_mem_per_block_static','shared_mem_per_block_driver','shared_mem_per_block_allocated')))
 groups.append(add(p,'resources','报告的 53 个寄存器怎样对应 56 个已分配寄存器','registers_per_thread 与 allocated 不是同一列；分配给 warp/CTA 的资源有粒度。六个 persistent BF16 工况均是 53 / 56 registers/thread，动态 shared 229,632 B/block，加 driver 预留后分配 230,656 B/block。此条件相同但两种 tile 用时不同，不能用寄存器数独自解释差异。以下九组按完整资源元组逐件验证。\n\n'+group_table(resources,['请求/分配寄存器每线程','动态 / 静态 / driver 预留 B/block','实际分配 B/block'],'alloc','resources',lambda v:[compact(v[0])+' / '+compact(v[1]),' / '.join(map(compact,v[2:5])),compact(v[5])])))
 occ=list(map(k,('occupancy_limit_barriers','occupancy_limit_blocks','occupancy_limit_registers','occupancy_limit_shared_mem','occupancy_limit_warps','waves_per_multiprocessor')))+['sm__maximum_warps_avg_per_active_cycle','smsp__maximum_warps_avg_per_active_cycle','sm__maximum_warps_per_active_cycle_pct']
 groups.append(add(p,'limits','哪些资源先限制 block 驻留，怎样与实际活跃 warp 区分','同一 launch 对 barrier、block 上限、寄存器、shared、warp 容量各算一个允许驻留的 block 数，取最小值定位理论限制。其后两列为理论每 SM/SMSP 的 warp 和理论百分比，实际 achieved occupancy 仍需另外采键。单/双 SM 的 UMMA probe 有意只发 1 或 2 CTA；显示的 waves/SM 经 raw 四舍五入后可能接近零。\n\n'+group_table(occ,['各上限（barrier / blocks / regs / shared / warps）','waves/SM','理论 warps/SM、warps/SMSP','理论 %'],'limit','occupancy',lambda v:[' / '.join(map(compact,v[:5])),compact(v[5]),compact(v[6])+' / '+compact(v[7]),compact(v[8])])))
 geo=list(map(k,('grid_dim_x','grid_dim_y','grid_dim_z','block_dim_x','block_dim_y','block_dim_z','cluster_dim_x','cluster_dim_y','cluster_dim_z','cluster_max_active','cluster_max_potential_size','occupancy_cluster_gpu_pct','occupancy_cluster_pct')))
 groups.append(add(p,'dimensions','原始 grid、block 和 cluster 字段分别以什么为单位','grid 各分量数 CTA，block 各分量数线程，cluster 各分量数 CTA。原字段 0/0/0 不能直接当成每簇零个正在运行的 CTA。cluster_max_active 和 max_potential_size 是这次启动的资源模型值，cluster 与全 GPU 的百分比分母也不同。\n\n'+group_table(geo,['grid','block','cluster 原分量','最大 active / 潜在规模','cluster 全 GPU / cluster %'],'geom','geometry',lambda v:['×'.join(map(compact,v[:3])),'×'.join(map(compact,v[3:6])),'×'.join(map(compact,v[6:9])),compact(v[9])+' / '+compact(v[10]),compact(v[11])+' / '+compact(v[12])])))
 # The report rows retain the explicit byte and time numerators for every unique diagnostic condition.
 buf=defaultdict(list)
 for r in rr:
  if r['family']=='memory_paths':
   x=json.loads(r['shape_or_config']);buf[x['stages'],x['bytes_in_flight_kib'],r['method']].append(r)
 for (st,ki,met),xs in buf.items():
  for r in xs:
   name=r['report'];sid='traffic-'+short(name).lower();ky=cases[name]
   for f in ('dram__bytes_read.sum','dram__bytes_write.sum','gpu__time_duration.sum'):dest[name,f]=p+'#'+sid
 data=[]
 for (st,ki,met),xs in sorted(buf.items()):
  row=[str(st)+' / '+str(ki)+' / '+met]
  for r in sorted(xs,key=lambda q:q['report']):
   name=r['report'];row.append(region(p,'traffic-'+short(name).lower())+f'{int(N(r["dram_read_byte"])):,} + {int(N(r["dram_write_byte"])):,} / {int(N(r["gpu_ns"])):,}')
  data.append(row)
 groups.append(add(p,'traffic','如何复算各个 copy campaign 的物理速率','每格依次是同一 action 的 **(DRAM 读 B + 写 B) / GPU ns**。例如 C1 的 LDGSTS S2 / 16 KiB，可直接把两项字节相加再除最后一项。不要用某一轮 NCU 字节除另外一次 event 窗的时长。\n\n'+table(['stages / 在途 KiB / 方法','C1','C2','C3'],data)))
 # Distinct rollups are kept only if they change the numerical question; when equal, make the tested equality explicit.
 assert all(all(z.get('gpu__time_duration.'+w,z['gpu__time_duration.sum'])==z['gpu__time_duration.sum'] for w in ('avg','min','max'))for z in by.values())
 centers=[]
 for name,z in by.items():
  if 'sm__cycles_elapsed.avg.per_second'not in z:continue
  fs=['sm__cycles_elapsed.'+w+'.per_second'for w in ('min','avg','max','sum')]
  sid='clock-'+short(name).lower();centers.append([region(p,sid)+link(p,cases[name],short(name)),*[f'{N(z[f])/10**9:.6f}'for f in fs]])
  for f in fs:dest[name,f]=p+'#'+sid
 groups.append(add(p,'clock','为何 298 GHz 的 sum 不能当作这块 GPU 的芯片时钟','Moral 的 15 份时钟采集保留所有 SM 实例的 min/avg/max/sum；把 Hz 除 10⁹ 得 GHz。单个 SM 的时钟可在约 2 GHz，而各 SM 速率相加的 sum 可达数百 GHz。选择平均 SM 时钟换算模型时，还要核时钟来自所用负载。另一方面，对同时给四个 gpu__time_duration rollup 的 15 份报告，min/avg/max/sum 在各自报告内完全相等；那是同一次采集，不是四次重复。\n\n'+table(['原 action','最低 GHz','平均 GHz','最高 GHz','各实例相加 GHz'],centers)))
 dist=[];ordered=set()
 for name,z in by.items():
  ss='';item=[]
  for stem in ['dram__bytes_read','dram__bytes_write','l1tex__m_xbar2l1tex_read_bytes_mem_global_op_tma_ld']:
   keys=[stem+'.'+w for w in ('min','avg','max')];sid='distribution-'+short(name).lower()
   if not all(k0 in z for k0 in keys):item.append('未采');continue
   item.append(' / '.join(compact(z[k0]) for k0 in keys));ss=sid
   for f in keys:dest[name,f]=p+'#'+sid
  if ss:dist.append([region(p,ss)+link(p,cases[name],short(name)),*item])
 groups.append(add(p,'distribution','读写总字节相似时，计量实例之间分布也均匀吗','min / avg / max 在原报告的硬件计量实例间聚合，而不是在多次 kernel 执行间取统计值。三项同单位 B；比较同一条路径的最大与平均值可发现偏斜，再结合源地址、步长和工作集判断。某份报告未采 TMA 时留空，不能补成零。\n\n'+table(['原 report','DRAM 读 min / avg / max（B）','DRAM 写 min / avg / max（B）','global TMA load min / avg / max（B）'],dist)))
 groups.append(add(p,'structure','哪些原始字段不能直接读成 occupancy 或链路速率','launch__occupancy_per_block_size 等 occupancy_per_* 是扫描曲线的数据结构；raw 无单位字段的标量不能读作可驻留 CTA/warp 数或 occupancy 百分比，需用 Report API 的相应实例/相关 ID。34 份原报告内并无带 PC sampling 语义的原始 stall 样本，可解码成指令的数字 ID 也不自动是 PC。\n\n互连字段同理：本批 nvlink__enabled_mask 的 raw 为 262143，18 个置位是掩码；同页的 count_physical 汇总标量为 0，单靠这组输出不能还原端点矩阵或带宽。主机、PID、主机 NUMA 亲和性只在原环境定位，报告内的函数完整名以 Kernel Name/IAction.name() 为准。已有 P2P 带宽另按发起端、远端和方向读。'+link(p,'microbench/nvidia/B300/memory.md#p2p','原 P2P 工况')+'。'))
 # Record which immutable launch settings actually change here; broad feature flags are not independent measurements in every rep.
 fothers=[f for f in sorted(next(iter(by.values()))) if f.startswith('launch__') and f not in resources+occ+geo and not f.startswith('launch__occupancy_per_') and f not in ('launch__kernel_name','launch__function_pcs','launch__context_id','launch__stream_id','launch__device_id')]
 low=[];vary=[]
 for f in fothers:
  s=defaultdict(list)
  for name,z in by.items():
   if f in z:s[z[f]].append(name)
  if len(s)==1:low.append((f,next(iter(s))))
  elif f in [k(s)for s in ['grid_size','user_grid_size','block_size','thread_count','cluster_size','user_grid_dim_x','user_grid_dim_y','user_grid_dim_z']]:
   # Grid etc can be reconstructed exactly from the physical geometry; confirm equality, including user grid.
   valid=True
   for name,z in by.items():
    a=f.removeprefix('launch__')
    if a.startswith('user_grid_dim_'):want=N(z['launch__'+a.removeprefix('user_')])
    elif a in ('grid_size','user_grid_size'):want=N(z[geo[0]])*N(z[geo[1]])*N(z[geo[2]])
    elif a=='block_size':want=N(z[geo[3]])*N(z[geo[4]])*N(z[geo[5]])
    elif a=='cluster_size':want=N(z[geo[6]])*N(z[geo[7]])*N(z[geo[8]])
    else:want=N(z[k('grid_size')])*N(z[k('block_size')])
    valid &= N(z[f])==want
   if valid:
    for name in by:dest[name,f]=p+'#dimensions'
   else:vary.append((f,s))
  else:vary.append((f,s))
 parts=['本批所有报告返回相同值的字段，分为几何/资源配置与功能开关。它们本身没有生成独立测时。组成维度与派生规模逐报告对过：可复算的 grid/block/线程数按上面的具体几何使用。']
 parts.append(table(['具名启动属性','这 34 个 action 共同返回的原值'],[(code(f),code(compact(x)))for f,x in low]))
 for f,x in low:
  for name in by:dest[name,f]=p+'#settings'
 if vary:
  parts.append(table(['会变化的其余配置','逐值的原 action'],[(code(f),'；'.join(code(compact(x))+'：'+', '.join(short(n)for n in ns) for x,ns in s.items()))for f,s in vary]))
  for f,s in vary:
   for name in by:dest[name,f]=p+'#settings'
 groups.append(add(p,'settings','哪些启动选项在这批报告中没有变化','\n\n'.join(parts)))
 page(p,'B300 · 资源约束、硬件实例间的分布与计时窗口','同一份 NCU 报告可同时包含设备能力、kernel 配置、理论资源模型、采到的计数和多实例结果。先决定比较哪一项，再选单位和分母。以下把值完全相同的配置合并，独立实测仍保留其报告身份。','\n\n'.join(groups),p0)
 sub(p0,link(p0,p+'#resources','按实际 launch 比较请求/分配寄存器与 shared')+' · '+link(p0,p+'#limits','定位理论驻留的限制资源')+'。');sub(CP+'#traffic-window',link(CP,p+'#traffic','复算全部三轮 copy 的同窗读写字节与时间')+'。')
 dev={(r['report'],r['field']):r['primary'] for r in allrows('r15_a_moral_device_columns.tsv.gz')};res=[];pending=[]
 for i,r in raw:
  name,f=r['report'],r['field'];d=dest.get((name,f),'');why='原字段与正文中的值/可复算关系按同 report 配对'
  if (name,f)in dev:d=dev[name,f];why='同设备属性 A 主行'
  elif not d and f.startswith('gpu__time_duration.'):d=dest.get((name,'gpu__time_duration.sum'),cases[name]);why='同一报告已验证 min/avg/max/sum 等值；只记一次实际测量'
  elif not d and f in ('dram__bytes_read.sum','dram__bytes_write.sum'):d=cases[name];why='该实测行的读写字节'
  elif not d and f=='l1tex__m_xbar2l1tex_read_bytes_mem_global_op_tma_ld.sum':
   # BF16 sum wasn't already in every matrix row; materialize the values in one focused test of the geometric prediction.
   d=BF+'#tma-counts';why='同一报告的 TMA 单向实际字节'
  elif not d and (f.startswith(('nvlink__','numa__','c2clink__','launch__occupancy_per_')) or f in ('Host Name','Process Name','Process ID','launch__function_pcs','launch__kernel_name')):d=p+'#structure';why='部署元数据、结构或枚举，限原始会话；不重复发布部署属性或把结构标量当计数'
  elif not d and (f.startswith('profiler__') or 'Domain:' in f or f in ('ID','Kernel Name','Context','Stream','Block Size','Grid Size','CC','Device','launch__context_id','launch__stream_id','launch__device_id')):d=cases[name];why='采集范围、报告内唯一身份或重放配置，按具体 report 解释'
  if not d:pending.append((name,f))
  res.append((i,name,r['csv_column_1based'],f,d,why if d else '待另核字段解释'))
 tc=[]
 for r in rr:
  if r['tma_byte']:tc.append([link(BF,cases[r['report']],short(r['report'])),f'{int(N(r["tma_byte"])):,}'])
 sub(BF+'#tma-byte-calibration',region(BF,'tma-counts')+' 把 global TMA load 字节与此处校准对照。前九行是各自形状和实现的一次 launch，cal 是流读校准。\n\n'+table(['原 action','global TMA load sum（B）'],tc))
 dump('r15_b_release_report_fields.tsv.gz','raw_line report column key primary semantic_disposition',res);assert len(res)==9601;print('unrouted',pending[:8],len(pending))
if __name__=='__main__':run()
