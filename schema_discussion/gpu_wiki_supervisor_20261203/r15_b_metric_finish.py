from r15_b_common import *
from r15_b_profile import table
def run():
 cases={r['member']:r['primary'] for r in allrows('r15_b_public_reports.tsv')};raw=dict(rows('r08_b_report_fields.tsv.gz'));xs=allrows('r15_b_raw_metrics.tsv.gz');d=defaultdict(list);p=BF.replace('b300-bf16-gemm','b300-time-and-correlated-fields');p0=BF+'#metrics';cor=allrows('r12_b_correlation.tsv');src=[]
 for r in xs:
  i=int(r['column_record']);v=raw[i];k=r['key']
  if k.startswith('gpu__time_duration.'):
   if k.endswith('.sum'):
    r['disposition']='同一 action 以该历时键为主，单件报告的基线与换算';r['primary']=cases[r['report']]
   else:d[k].append((r,v))
  elif r['disposition'].startswith('原环境'):
   d[k].append((r,v))
 for k,items in d.items():
  sid=slug(k)+'-'+sh(k)[:5]
  if k.startswith('gpu__time_duration'):
   amb={'avg':'平均','min':'最小','max':'最大'}[k.split('.')[-1]]
   desc='报告另有该 GPU 实例集合上的'+amb+' duration，单位为 ns。单次 launch 对比以原报告的 sum 为准；这些 rollup 是同一采集的另一统计方式，不会增加独立重复次数。'
   nums=[]
   for r,v in items:nums.append((link(p,cases[r['report']],r['report'].split('/')[0]+'/'+Path(r['report']).stem.split('_')[0]),float(v['author_and_import_value'])/1000))
   desc+=' 单位统一成 µs：'+'；'.join(a+' '+f'{n:.3f}' for a,n in nums)+'。'
  elif k in ('Process ID','Host Name','Process Name'):
   desc={'Process ID':'进程号为本机、本次采集产生的标识。以报告 SHA 加 context、stream、action 和完整函数识别测窗；不同 NCU 会话中的同编号没有跨会话唯一性。','Host Name':'主机名只用于原环境识别；判断卡型用设备回显和 CC，主机名不作为产品 SKU 证据。','Process Name':'可执行文件名指宿主进程，同一进程能发出多个 kernel，不能凭进程名确定被计时函数。'}[k]
  elif k=='launch__function_pcs':
   desc='该 launch 的函数 PC 结构与静态反汇编关联。raw 表的单个汇总字段不提供各 PC 的执行次数。逐地址对照当前报告的 SASS 和 debug 映射；动态热点需要本次报告的相应采样计数。'
  elif k=='launch__kernel_name':desc='代码身份请用 raw 的 Kernel Name 原字符串或 IAction.name()。这个指标的 raw 单元不是可拿来比较不同 specialization 的完整函数名。'
  elif k.startswith('numa__'):desc='此 NUMA 字段属于主机拓扑或亲和性结构，须在原报告的实例值和对应索引中解释。raw 标量不足以重建 CPU 列表、NUMA 节点集合或测出 GPU 到主机的带宽。'
  else:desc='属于 NVLink 端点、设备名称或端口结构。解码时将同一实例号配到该报告的两端和相应端口。单看 raw 标量不能指定本次数据的源、目的或其流量。'
  src.append(region(p,sid)+'\n\n### '+code(k)+'\n\n'+desc)
  for r,v in items:r['primary']=p+'#'+sid;r['disposition']='字段语义、受众及原报告实例解释'
 src.append('## 哪些 correlation ID 可以给 PC 分摊动态流量\n\n34 份报告分别有自己的 ID 命名与指令地址空间。表内是各自按 Report API 找到的相关项数和数值 ID。选定的绝对 PC 与这些 ID 的精确数值交集均为零；碰巧可解码为指令，也不能代替相应指标的 PC 采样语义。')
 stats=[]
 for r in cor:stats.append((link(p,cases[r['report']],r['report'].split('/')[0]+'/'+Path(r['report']).stem.split('_')[0]),r['metric_keys'],r['keys_with_correlation_ids'],r['distinct_numeric_ids'],r['overlap_absolute_pc'],r['ids_resolving_nonempty_nonNA_SASS']))
 src.append(table(['同一报告','API metric 数','带关联项的 metric','不同数字 ID','与所选绝对 PC 交集','数值恰可解码 SASS 的 ID'],stats))
 page(p,'B300 · 历时 rollup、元数据与相关 ID','同一报告可含宿主信息、launch 字段、结构性指标及采到的性能计数。先选所问对象，再按其单位、实例和报告身份取值。','\n\n'.join(src),p0);sub(p0,link(p0,p,'元数据、历时的其他 rollup 和相关 ID')+'。')
 dump('r15_b_raw_metrics.tsv.gz','column_record report key disposition primary',(r.values() for r in xs))
 # Tiny user-facing cross references to the distinct measured source.
 sub(CUDA+'#geometry','同一均匀任务的完整字段和原回执分别见 '+ ' · '.join(link(CUDA,'microbench/nvidia/B300/probe-grid-sched.md#grid-'+r['uid'].split('/')[-1],r['uid'].split('/')[-1]) for r in allrows('r15_b_ath_delta2.tsv') if r['kind']=='cell')+'。')
 sub(OPT+'#precision','SFU 条目原值 16，原单位栏空。实验出处说明接近饱和的实测为 15.84/cycle/SM；分母按 SM，不能再按子分区数乘一次。'+link(OPT,CARD+'#sfu-throughput-per-sm','该原机测量及其分母')+'。')
if __name__=='__main__':run()
