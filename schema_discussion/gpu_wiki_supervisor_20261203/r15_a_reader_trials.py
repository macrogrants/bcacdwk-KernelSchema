"""Take independent expected answers from originals, then open the actual reader rows."""
import csv,hashlib,json,re,subprocess,html,tarfile,io,gzip
from pathlib import Path
from statistics import median,mean
from r15_a_common import D,W,tab,out,RAW,slug
from r15_a_ath import ask
def run(w=W):
    h3=Path.home()/'gpu_wiki_collect_20261203/h3';coords={x['row_id']:x for x in tab('r15_a_positions.tsv.gz')};saves=[]
    measured=tab('r10_b_cell_fields.tsv.gz');obs=tab('r10_b_h3_observations.tsv.gz');inst=tab('r10_b_instruction.tsv.gz');models=tab('r10_b_model.tsv.gz')
    def row(z):return coords[z['id']]['primary']
    def choose(rows,**kw):return next(x for x in rows if all(x[k]==v for k,v in kw.items()))
    def verify(q,expect,proof,spots):
        targets=[]
        for anchor,should,scope in spots:
            p,tag=anchor.split('#');s=(w/p).read_text();lines=s.splitlines();i=next(i for i,l in enumerate(lines) if 'id="'+tag+'"' in l);line=html.unescape(lines[i]) if scope=='实际表行' else html.unescape(s)
            assert all(v in line for v in should),(q,anchor,should)
            targets.append(anchor)
        saves.append((q,expect,proof,' | '.join(targets),'原件定答案后，核实际表行 / 对应段的窗口、证据等级与单位'))
    z,dig=ask('get','i:cp.async.bulk.tensor.2d/merged');rate=z['measured']['bandwidth'];waiting=z['verdict']['latency']
    src=[q for q in inst if q['operation']=='cp.async.bulk.tensor.2d' and q['view']=='historical_csv'];anchors={row(q) for q in src};assert len(anchors)==1 and {q['physical_source'].split(':')[-1] for q in src}=={'25','26'}
    verify('cp.async.bulk.tensor.2d 的 6,350 和 1,100–1,550 能否当成同一种速度？',f'带宽字段为 {rate}；等待是判词字段 {waiting} cyc，冷态。原 CSV 行 25 与 26 分别提供这两个量。',z['citation']+' get SHA256 '+dig,[(anchors.pop(),[rate,waiting,'冷态','csv:25','csv:26'],'实际表行')])
    k='c:latency/0427abf3';z,dig=ask('get',k);c=json.loads(z['claim']);assert c['m5_latency_cyc']==48.3 and c['m1_txn_bytes']==8 and c['D4_shape']['working_set_bytes']==32768
    a=row(choose(measured,key=k,metric='/m5_latency_cyc'));verify('32 KiB、16,384 步的一线程追址，8 与 48.3 的物理意义分别是什么？','一次事务 8 B，每次相依 load 的最短窗 48.3 cyc；clock64、min-of-reps。',z['citation']+' get SHA256 '+dig,[(a,[k,'8 B','48.3 cyc','32768','16384'],'实际表行'),(a,['clock64','min-of-reps'],'同页共用窗')])
    n=Path('gpu-wiki/docs/amd/cdna3/mi300x/hardware-specs/hardware_specs_mi300x.md');rev='ebce3d754c46287d8008352c0a012b12f4f0651c'
    raw=subprocess.check_output(['git','-C',Path.home()/'atrex-kernel-agent','show',rev+':'+str(n)]).decode().splitlines()[20]
    assert all(q in raw for q in ('FP64 (Vector)','81.7','—','Scientific computing'))
    a=coords['OLD-mi300x-21-2']['primary'];assert a==coords['OLD-mi300x-21-3']['primary']==coords['NOTE-mi300x-21-4']['primary']
    verify('MI300X 的 81.7 TFLOPS 属于 FP64 向量还是矩阵，结构稀疏列给值了吗？','81.7 TFLOPS 是固定资料的 FP64 vector 峰值；同行 sparse 显示破折号，用途为科学计算。',rev+':'+str(n)+':21',[(a,['81.7 TFLOPS','FP64 (Vector)','With Sparsity','Scientific computing','—'],'实际表行')])
    study=h3/'Antoniomv7/gb300-microbench/b6d72b970142dbed778212e25b1e73cb0abf3a38/runs/study-20261021T202311Z'
    ms=[]
    for n in (1,2,3):
        p=study/f'campaign-{n}/raw/umma_throughput.csv'
        with p.open() as fp:z=[r for r in csv.DictReader(fp) if r['method']=='umma_2sm' and r['depth']=='16' and r['n']=='128']
        assert len(z)==30;ms.append(tuple(median(float(r[k])/div for r in z) for k,div in [('effective_sm_clock_mhz',1),('flops_per_cycle',2),('loop_tflops',2)]))
        if n==2:assert z[12]['effective_sm_clock_mhz']=='1920.033380'
    results=[f'{mean(ys):.9f}' for ys in zip(*ms)];p0='microbench/nvidia/B300/umma-campaigns.md#umma-2sm-128-16-'
    verify('2-SM、N=128、depth=16 的 UMMA 可否把发起时钟也除以 2？','采样时钟用 MHz 直接求三轮中位的平均；按每 SM 表示的两种算力才除以 2。对应数值为 '+', '.join(results)+'。','Moral b6d72b97，3×30 个对应原样本及 analysis/umma_throughput.csv:13',[(p0+s,[v,u],'实际表行') for s,v,u in zip(['effective-sm-clock-mhz','flops-per-cycle-per-active-sm','loop-tflops-per-active-sm'],results,['MHz','FLOP/cycle/SM','TFLOP/s/SM'])])
    f=h3/'gpu004/napkin-math-gpu/f2b4f8fbb8ac1316f339a34f75c254aac5bd7bd7/profiles/b300.measured.json';z=json.loads(f.read_text());g=z['gemm_shapes'];assert z['driver_version']=='610.57.04' and g['driver_version']=='580.95.05'
    a=row(choose(obs,key='profiles/b300.measured.json#/gemm_shapes/shapes/0',view='napkin_gemm_shape'));b=row(choose(obs,key='profiles/b300.measured.json#/hbm_latency_ns',view='napkin_run'))
    verify('gpu004 主记录的指针链能直接配给内嵌 8192³ FP16 GEMM 的驱动和时间吗？',f"指针链 {z['hbm_latency_ns']} ns/load，父记录 {z['captured_at']}、driver {z['driver_version']}。GEMM 子记录 {g['captured_at']}、driver {g['driver_version']}，FP16 square {g['shapes'][0]['tflops']} TFLOPS。",str(f.relative_to(h3)),[(a,[str(g['shapes'][0]['tflops']),'8192','fp16'],'实际表行'),(b,[str(z['hbm_latency_ns'])],'实际表行'),(a,[g['captured_at'],z['captured_at'],g['driver_version'],z['driver_version']],'同页共用窗')])
    f=h3/'CycleScope-project/CycleScope/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/configs/mechanism_tree/blackwell/leaves/instruction.service.json';z=json.loads(f.read_text());op='instruction.service.root/predicated_on=1/operation_class=FFMA';fields=z[op]['fields']
    q=['issue_interval_cycles','result_latency_cycles','completion_latency_cycles'];v=[str(fields[m]['model']['value']) for m in q];aa=[row(choose(models,operation=op,metric=m)) for m in q];assert len(set(aa))==1
    verify('CycleScope 对谓词开启的 FFMA，发射间隔、结果就绪与完成应各读哪个字段？','发布模型给 issue_interval_cycles='+v[0]+'，result_latency_cycles='+v[1]+'，completion_latency_cycles='+v[2]+'。该数值的证据来自各字段所列登记。',str(f.relative_to(h3))+'#/'+op,[(aa[0],[m+'='+n for m,n in zip(q,v)]+['mechtree.w4.pipe.FFMA'],'实际表行')])
    f=h3/'junyimei/FlashKDA/ea8683469a7ab9a0f4241c8ecd8a1aab0cd28bb0/docs/cfbi-decode-decision-record.json';z=json.loads(f.read_text())['phase_profile']['cells'][9];phase='p1_p2';vals=[str(z[k][phase]) for k in ['phase_cycles','share_percent','share_min_percent','share_max_percent']]
    a=row(choose(obs,metric='/phase_profile/cells/9/phase_cycles/p1_p2',view='flash_record'))
    verify('FlashKDA 的 B300 regular/N=1、756 行样本，p1_p2 占行时间多少？能否作为 NCU 指标？',f"程序内 phase 计时 {vals[0]} cycles，份额 {vals[1]}%，区间 {vals[2]}–{vals[3]}%。六份 NCU 生产报告不包含在固定发布树。",str(f.relative_to(h3))+'#/phase_profile/cells/9',[(a,[phase,'756',*vals],'实际表行'),(a,['六份 NCU','phase 仪表'],'同页共用窗')])
    z,dig=ask('get','c:grid_sched/caa13613');c=json.loads(z['claim'].partition(' || ')[2]);assert c['work_iters_ffma']==2000 and c['G3_imbalance']=='uniform' and c['G2_ncta']==296
    a='microbench/nvidia/B300/probe-grid-sched.md#grid-caa13613'
    verify('296 CTA、每 tile 2,000 个 FFMA 工作迭代，常驻队列有没有明确快过普通多波？','原报判词 tie。普通 multiwave 为 20.736 µs，常驻原子队列 20.864 µs，ratio 0.9939；GPU5、uniform、128 threads、1 CTA/SM。',z['citation']+' get SHA256 '+dig,[(a,['296','2000','20.736','20.864','0.9939','tie'],'实际表行')])
    qa=['cells','c:compute_units_ext/','--metric','m1_throughput_op_per_cyc_sm','--agg','max'];z,dig=ask(*qa)
    assert (z['value'],z['n_cells'],z['total_matched'])==(126.493,916,985)
    a=row(choose(tab('r10_b_quantity.tsv.gz'),key=' '.join(qa)))
    verify('计算单元族公布 126.493 op/cyc/SM 的最大值。985 个格是否都有该数值？','仅 916/985 个格有此指标的数值。该条是按字段跨格求 max，另一个字段的峰值可能出自另一格。',' '.join(qa)+' SHA '+dig,[(a,['126.493','916/985'],'实际表行')])
    out('r15_a_reader_source_trials.tsv','question answer original_evidence reader_rows procedure',saves);print(len(saves),'engineering questions checked from original sources')
if __name__=='__main__':
    import sys
    run(Path(sys.argv[1]) if len(sys.argv)>1 else W)
