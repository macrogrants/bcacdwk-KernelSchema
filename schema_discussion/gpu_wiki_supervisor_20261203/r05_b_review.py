"""Build source-specific metric roles, independent cross-references, and compact summaries of sweeps."""
from r05_b_cells import *
from collections import defaultdict
from r05_b_views import structure
UNITS={'m_pipe_cyc':'cyc/tile-mma','m_issue_cyc':'cyc (issue-slot slope)','coex_cyc_per_unit':'cyc/unit','solo_cyc_per_unit':'cyc/unit'}
def meaning(f,p):
    name=p.split('/')[-1];base=p.split('/')[1]
    if 'm2_fit' in p or 'm3_fit' in p:return '回归诊断','斜率、回边截距或拟合点，分别见字段与自变量位置；延迟拟合用依赖链，发射拟合用独立累加器。'
    if base=='m1_txn_bytes':
        return '工作量/归一分母','与此形态对应的字节，可能指 warp 请求、tile、单操作或整批输出；嵌套元素密度按各自单位。'
    if base=='m2_bw_gbps':
        return '有效带宽',{'decompression_engine':'解压后输出字节/时间；压缩比与 batch 见工作格。','nvlink_p2p':'DMA、寄存器或 TMA 的有效字节/时间；D10=bidir 计双向合计。','global_ld':'程序逻辑移动字节/带宽计时。L2 复用可超过整卡 HBM 的持续带宽。','atomic':'原子有效 payload 或 bulk 单向字节/时间；RMW 的物理流量不从该列倒推。','cluster_bulk':'多播时按送达的 tile payload 计，每目标送达的有效字节/时间。','format_xbytes':'数据与所需 scale 的有效字节/时间；Gelem/s 另列。','compute_matrix':'作者从其他探针/规格引用的路径带宽，保留来源族。'}.get(f,'该传输路径在给定工作集与并发条件下的有效字节/计时时间。')
    if base=='m5_latency_cyc':
        return '时延或发射间隔，依路径',{'latency':'每步依赖 load-to-use，SM clock64，重复取最小。','mmu_tlb':'每次依赖指针跳转跨一页的总周期；含数据访问与地址翻译。','tma_prefetch':'序列化 TMA 搬运的周期，按提前预取距离分别给出。','tcgen05_cp':'单次 cp 至提交/通知的完成周期。','tcgen05_ldst':'依赖结果消费含 wait 或写加 wait 的完成时延；与 burst 周期分开。','dsmem':'本地或 peer 的依赖加载，驻留和访问宽度随行。','constant_cache':'每次读的周期；受地址一致/分歧和活跃 lane 数影响。','cluster_bulk':'peer 写为连续发射 expect_tx+copy 间隔；multicast 为含 cluster 同步的每 tile 周期。','atomic':'返回旧值的单次 RMW 往返。','tma_bulk':'TMA 冷 tile 发射至完成，核对 tile 字节。','tma_gather4':'发起者及提前流水如格所示的每 gather 周期。','compute_matrix':'来自另一来源的周期，查原测法。'}.get(f,'此路径的依赖或单发计时，详见该格的 D5/D9 与探针。')
    if base in ('m3_sector_util_pct','m4_conflict','m6_occupancy_pct','m6_occupancy_gate'):
        return '计数器、资源或局部诊断','分清命中百分比、bank 重放、sector/request、真实执行 inst 与寄存器/动态驻留门槛。具体统计对象由末级字段给出。'
    if f=='async_occupancy':return '时间错位对照估计','从基线/峰值、拐点和 burst 斜率分别估计占用、每条带宽需求、发射和完成窗口。零值及平坦曲线受 Δ 最小分辨率限制。'
    if f=='sched_issue':return 'issuer/victim 共存','在指定 warp 与 scheduler 放置下，记录 MMA 发射间隔、受害者执行代价及窗口覆盖率。contained=false 时仅可用作下界。'
    if f in ('grid_sched','grid_sched_raw'):return '调度或同步观测','wall=端到端，span=CTA 起止跨度，CTA=块内持续时长；grid barrier 扣中性对照，利用率/离散度/派发顺序按各自字段。raw 与整理格共享观察时并行回引。'
    if f=='steady_thermal':return '运行状态/遥测','有效时钟取 clock64 与事件，SMI 时钟/功耗/温度及拟合热时间常数各自计，持续时间和负载随格。'
    if f=='compute_units_ext':return '依赖/发射/吞吐探针','U4/U5/U6/U7/U8 限定累加器、warp 放置、依赖链、并行对象与谓词；按实际单位区分每 SM 吞吐和每 warp 发射。'
    if f=='mma_shape_ext':return '形状/异步工作量','E schema 定义小 R 斜率估发射槽，较大 R 的斜率估张量管线；有效 K、R、每条 FLOP 和效率是独立量。'
    if 'Gatom' in p or 'Gincr' in p or 'Gelem' in p:return '操作或元素率','分别数完成的原子指令、逻辑增量或数据元素；向量原子可每次处理不止一个元素。'
    if 'slowdown' in p or 'ratio' in p:return '相对指标','相对同一族所标基线的比率。'
    if 'fixed' in p:return '固定开销','小块 DMA 的单次耗时，原单位微秒。'
    if 'latency_ms' in p:return '耗时','解压单次/批处理的时间，以毫秒记；参照工作格。'
    if 'Bcyc' in p or 'B_per_cyc' in p:return '局部带宽','每周期的有效字节，单 warp、SM 或 peer 的范围按行。'
    if 'scale_overhead' in p:return '格式开销','格式规定的 scale 字节相对数据 payload 的比例。'
    if 'cyc_per_inst' in p:return '发射/取指代价','每条编码指令所需周期，按实际指令工作集比较。'
    return '族专用指标','按源字段名、单位与行条件引用。'
def main():
    rows=structure();ctx={r['id']:r for r in rows.values()};ms=read('r05_b_measurements.tsv')
    catalog={}
    for m in ms:
        path=m['field'];canon=re.sub(r'/\d+(?=/|$)','/[index]',path);p=path.rsplit('/',1)[-1];co=UNITS.get(p,m['original_unit_or_field_semantics']);role,definition=meaning(m['family'],canon)
        # Fit point coordinates must preserve separate x/y units across indexes.
        if 'points_' in path and p in ('0','1'):canon=canon.rsplit('/',1)[0]+'/'+p
        catalog[(m['family'],canon,co)]=(role,definition)
    emit('metric_definitions',['family','field_pattern','unit','role','interpretation'],[list(k)+list(v)for k,v in sorted(catalog.items())])
    old=read('r04_b_families.tsv');base={x['id'] for x in read('r04_b_cell_fields.tsv')};seed=defaultdict(list)
    for x in read('r05_b_semantic_hits.tsv'):
        if x['kind']=='cell' and x['id'] not in base:seed[x['id']].append((x['engineering_question'],x['source_trigger']))
    emit('new_cells',['id','topic','family','citation','question_and_trigger'],[[k,ctx[k]['topic'],ctx[k]['family'],ctx[k]['citation'],js(v)] for k,v in sorted(seed.items())])
    emit('family_coverage',['topic','family','native_count','r4_distinct','r5_new','reviewed','without_visible_id'],[[r['topic'],r['family'],r['total_cells'],r['unique_ids'],sum(x['family']==r['family'] and k not in base for k,x in ctx.items()),sum(x['family']==r['family'] for x in ctx.values()),int(r['total_cells'])-sum(x['family']==r['family'] for x in ctx.values())]for r in old])
    cite_to_cell={v['citation'].partition('@')[2]:k for k,v in ctx.items()}
    negrows=[]
    for a in read('r04_a_optimization_routes.tsv'):
        if a['group']!='d:compute_units_ext':continue
        cor=a['citation'].partition('@')[2];cell=cite_to_cell.get(cor,'')
        negrows.append([a['atom_id'],a['citation'],cell,'同一来源行；负例归 A，测量格归 B'if cell else '已有 A 负例键；B 未见同源 cell 键'])
    emit('dead_cell_links',['deadpath_atom','citation','cell','disposition'],negrows)
    schema={'s:mma_shape_ext._schema':'GPU5 独占，发射槽由小 R 斜率、管线占用由大 R 饱和斜率估计。','s:sched5_gpu_log._schema':'GPU5 门禁，计算进程为零、util=0%、占用显存小于 1024 MiB；前后均检查。','s:sched_issue._schema':'GPU2 独占，grid=1，nrep=64000，nunit=400；contained=false 表示下界。'}
    emit('schemas',['id','citation','interpretation','field'],[[k,get(k)['citation'],s,'/claim']for k,s in schema.items()])
    # Keep the per-cell shape of the telemetry and the first observed maximum; the curve
    # itself remains reachable by the exact get key. Never archive the underlying log.
    occ=[]
    with ThreadPoolExecutor(8) as ex:
        keys=[k for k,v in ctx.items() if v['family']=='async_occupancy']
        for k,d in zip(keys,ex.map(get,keys)):
            v,carrier=extract(d);pts=v['curve'];pc=[t['probe_cyc'] for t in pts]
            best=max(pc);peak=pc.index(best);b=v['m1_probe_baseline_cyc'];lo=min(pc)
            occ.append([k,d['citation'],carrier,'/curve/[i]/{delta_cyc,probe_cyc}',len(pts),min(t['delta_cyc'] for t in pts),max(t['delta_cyc'] for t in pts),lo,best,pts[peak]['delta_cyc'],round(best/b,6) if b else '',v.get('p4_verdict'),v.get('status')])
    emit('occupancy_sweep',['id','citation','carrier','source_fields','number_of_points','min_delta_cyc','max_delta_cyc','min_probe_cyc','max_probe_cyc','first_peak_delta_cyc','observed_peak_over_field_baseline','control_verdict','status'],occ)
if __name__=='__main__':main()
