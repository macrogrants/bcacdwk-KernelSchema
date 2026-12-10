from r15_b_publish_core import *
from r15_b_revision import manual
def run():
 manual()
 sub(CUDA+'#geometry','ATH 的同一 B300 原机对照把 148 个常驻 CTA 的原子任务队列与普通多波 grid 相比，每 CTA 128 线程、上限 1 CTA/SM。条件固定为 296 个均匀任务：每任务 200 次 FFMA 时普通/常驻为 8.608/8.544 µs，改为 2,000 次则是 20.736/20.864 µs，差异方向反转。先匹配每块工作量，再判断队列开销是否明显。其余三个独立输入仍各保留原工况。'+ ' · '.join(link(CUDA,'microbench/nvidia/B300/probe-grid-sched.md#grid-'+r['uid'].split('/')[-1],r['uid'].split('/')[-1])for r in allrows('r15_b_ath_delta2.tsv')if r['kind']=='cell')+'。')
 sub(OPT+'#precision','SFU 项的原 unit 为空；来源描述中原测接近饱和的 15.84/cycle/SM 取整为 16。字段路径含 subpartition，并没有改变实验的每 SM 分母。'+link(OPT,CARD+'#sfu-throughput-per-sm','原机单位与来源')+'。')
 guide=allrows('r08_b_official.tsv');gg=defaultdict(list);ledger=[]
 for idx,r in enumerate(guide,2):
  key='选择指标' if idx<=5 else '重放和测量环境' if idx<=10 else 'launch、occupancy 与 profiler 的不同性质' if idx<=13 else '导入、选定 kernel 与定位源信息'
  gg[key].append((idx,r))
 body=[]
 for title,rs in gg.items():
  sid='guide-'+sh(title)[:9]
  s=' '.join(r['self_authored_scope']for _,r in rs)
  body.append(region(BF,sid)+' **'+title+'。** '+s+' '+' · '.join('['+r['section_title']+']('+r['versioned_anchor']+')'for _,r in rs))
  ledger.extend((i,r['section_title'],BF+'#'+sid)for i,r in rs)
 sub(BF+'#replay-controls','\n\n'.join(body));dump('r15_b_release_ncu_manual.tsv','physical chapter primary',ledger)
 # Remove editor-only route labels left in older approved notes, keeping the actual technical source or reproduction.
 entry=next(r['primary']for r in allrows('r15_b_release_builds.tsv')if r['form']=='add.f32x2'and r['toolkit'].startswith('13.1'))
 for fil in [ISA,DSL,H100,BF]:
  fp=W/fil;t=fp.read_text().replace('诊断资料交 R11B 核 NCU 原版本、报告、launch 和分母；','该工况应核 NCU 原采集版本、报告、launch 与分母。').replace('技术表按部署卡与 CC 交 R10/R11B。','技术表按实际部署卡与 CC 选择。').replace('`r08_a_cute.cu &#124; r08_a_cute_build.py`',link(ISA,entry,'同版 add.f32x2 的三种目标与确切操作数')).replace('r08_a_dsl_probe.py &#124; wheel ','原例的 can_implement 和编译路径；wheel ').replace('。；','。')
  fp.write_text(t)
 # Two generator runs may have linked the same independently refined section; deduplicate only identical standalone source links.
 for fp in [W/CUTEOPS,W/CPP]:
  text_=fp.read_text();seen=set();o=[]
  for l in text_.splitlines():
   if l.startswith('[') and l.endswith(')。'):
    if l in seen:continue
    seen.add(l)
   o.append(l)
  fp.write_text('\n'.join(o)+'\n')
if __name__=='__main__':run()
