"""Bind Moral sample columns to like-unit group statistics and render the compact sample appendices."""
import csv
import gzip
import hashlib
import io
import math
from pathlib import Path
from statistics import median, mean

D = Path(__file__).resolve().parent
W = D/'r14_sample/gpu_wiki'
REV = 'b6d72b970142dbed778212e25b1e73cb0abf3a38'
BASE = Path.home()/'gpu_wiki_collect_20261203/h3/Antoniomv7/gb300-microbench'/REV
STUDY = BASE/'runs/study-20261021T202311Z'
assert hashlib.sha256((BASE/'data/study-20261021T202311Z.tar.gz').read_bytes()).hexdigest() == '8d410c2230ffad11be094df427c53394ed6145782d7a5890b6378c649a81254f'

def old_table(name):
    with gzip.open(D/name,'rt') as f:
        return list(csv.DictReader(f,delimiter='\t'))

def data(path):
    with path.open() as f:
        return list(csv.DictReader(f))

def write(name,header,rows):
    out=io.StringIO()
    writer=csv.writer(out,delimiter='\t',lineterminator='\n')
    writer.writerow(header.split())
    writer.writerows(rows)
    value=out.getvalue().encode()
    (D/name).write_bytes(gzip.compress(value,mtime=0) if name.endswith('.gz') else value)

def append_part(page, start, end, part):
    file=W/page
    content=file.read_text()
    if start in content:
        content=content[:content.index(start)]+content[content.index(end):]
    assert end in content
    file.write_text(content.replace(end,part+'\n\n'+end))

def key(row,copy,raw=False):
    if not copy:
        return row['method'],int(row['n']),int(row['depth'])
    return row['method'],int(row['stages']),(int(row['bytes_in_flight_per_sm'])//1024 if raw else int(row['bytes_in_flight_kib']))

# Tuple fields are (raw input, unit directly measured, normalized-to-one-SM?, published analysis column, definition).
copy_metrics=[
    ('useful_bytes','B',False,'','逻辑载荷字节，整次 kernel'),
    ('kernel_time_ms','ms',False,'','CUDA event，整次 kernel'),
    ('effective_gbps','GB/s',False,'mean_gbps','useful_bytes/(kernel_time_ms×10^6)'),
]
umma_metrics=[
    ('elapsed_cycles','cycles',False,'','发起 SM 计时热循环跨度 C'),
    ('loop_elapsed_ns','ns',False,'','发起 SM 热循环墙钟跨度 T'),
    ('cycles_per_umma','cycles/UMMA',False,'','C/(iterations×depth)，按组内一发'),
    ('effective_sm_clock_mhz','MHz',False,'mean_issuing_sm_clock_mhz','1000×C/T，发起 SM 的有效频率'),
    ('flops_per_cycle','FLOP/cycle/group',False,'mean_flops_per_cycle','W/C，组内工作 W'),
    ('flops_per_cycle','FLOP/cycle/SM',True,'mean_flops_cycle_sm','W/C/G，G=活跃 SM 数'),
    ('loop_tflops','TFLOP/s/group',False,'','W/(1000×T)，组内热循环'),
    ('loop_tflops','TFLOP/s/SM',True,'mean_loop_tflops_per_sm','W/(1000×T×G)，G=活跃 SM 数'),
]
old_samples={ (r['key'],r['metric']):(i,r['id'],r['value']) for i,r in enumerate(old_table('r10_b_h3_samples.tsv.gz'),2)}
old_groups={r['key']:r['id'] for r in old_table('r10_b_h3_observations.tsv.gz') if r['view']=='moral_group' and r['metric']=='arithmetic_mean'}
old_locations={r['row_id']:i for i,r in enumerate(old_table('r13_a_records.tsv.gz'),2) if r['row_id'].startswith(('h3_samples-','h3_observations-'))}
bindings=[]; measures=[]; shown={'memory_paths':[],'umma_throughput':[]}; seen_old=set()
for family in ['memory_paths','umma_throughput']:
    copy=(family=='memory_paths')
    page='microbench/nvidia/B300/'+('memory.md' if copy else 'instructions.md')
    fields=copy_metrics if copy else umma_metrics
    group_file='analysis/'+family+'.csv'
    stats=data(STUDY/group_file)
    samples={}
    for c in range(1,4):
        member=f'campaign-{c}/raw/{family}.csv'
        for lineno,row in enumerate(data(STUDY/member),2):
            g=key(row,copy,True)
            samples.setdefault((g,c),[]).append((member,lineno,row))
            if copy:
                assert math.isclose(int(row['useful_bytes'])/(float(row['kernel_time_ms'])*1e6),float(row['effective_gbps']),rel_tol=1e-6)
            else:
                C,T,F=float(row['elapsed_cycles']),float(row['loop_elapsed_ns']),int(row['total_flops'])
                for metric,val in [('effective_sm_clock_mhz',1000*C/T),('flops_per_cycle',F/C),('loop_tflops',F/T/1000),('cycles_per_umma',C/(int(row['iterations'])*int(row['depth'])))]:
                    assert math.isclose(float(row[metric]),val,rel_tol=1e-6),(member,lineno,metric)
    for lineno,row in enumerate(stats,2):
        group=key(row,copy)
        method,k1,k2=group
        gid=f'{method.replace("_","-")}-{k1}-{k2}'
        anchor=page+'#'+gid
        gsize=1 if copy else int(row['cta_group'])
        value_map={}
        originals={}
        for raw,unit,per_sm,pub,formula in fields:
            pid=gid+'/'+raw+('/per-active-sm' if per_sm else '')
            multiple=gsize if per_sm else 1
            mids=[]
            for c in range(1,4):
                batch=samples[(group,c)]
                assert sorted(int(r['sample_index']) for _,_,r in batch)==list(range(30))
                mids.append(median(float(r[raw]) for _,_,r in batch)/multiple)
            v=mean(mids)
            if pub:
                assert abs(v-float(row[pub]))<0.000002,(group,raw,unit,pub,row[pub],v)
            if raw=='effective_gbps' or (raw=='flops_per_cycle' and per_sm):
                old_group_id=old_groups[group_file+':'+str(lineno)]
            else:
                old_group_id=''
            measures.append((pid,anchor,method,k1,k2,"" if copy else gsize,raw,unit,formula,multiple,*[f'{x:.9f}' for x in mids],f'{v:.9f}',group_file+':'+str(lineno) if pub else '',pub,row[pub] if pub else '',old_group_id,old_locations.get(old_group_id,''),'作者汇总已复核' if pub else '由原样本另算；作者汇总表无此列'))
            value_map[(raw,per_sm)]=v
            originals.setdefault(raw,[]).append(pid)
        for c in range(1,4):
            for member,line,sample in samples[(group,c)]:
                fixed='runs/study-20261021T202311Z/'+member+':'+str(line)
                for raw,pids in originals.items():
                    old=old_samples.get((fixed,raw))
                    if old:
                        assert float(old[2])==float(sample[raw]),(fixed,raw,old[2],sample[raw])
                        seen_old.add((fixed,raw))
                    rawunit=next(unit for k,unit,sm,pub,f in fields if k==raw and not sm)
                    bindings.append((old[1] if old else '',old[0] if old else '',old_locations.get(old[1],'') if old else '',fixed,method,k1,k2,c,sample['sample_index'],raw,sample[raw],rawunit,pids[0],pids[1] if len(pids)>1 else '',anchor))
        vals=[value_map[(raw,per_sm)] for raw,unit,per_sm,pub,formula in fields]
        if copy:
            nbytes,ms,rate=vals
            show=f'| <a id="{gid}"></a>{method} | {k1} | {k2} | {nbytes:,.0f} | {ms:.6f} | {rate:,.3f} |'
        else:
            cyc,ns,cp,freq,fpc_group,fpc_sm,tf_group,tf_sm=vals
            show=f'| <a id="{gid}"></a>{method} | {k1} / {k2} | {cyc:,.1f} / {ns:,.1f} | {cp:.3f} | {freq:,.3f} | {fpc_group:,.3f} / {fpc_sm:,.3f} | {tf_group:,.3f} / {tf_sm:,.3f} |'
        shown[family].append(show)
assert seen_old==set(old_samples) and len(seen_old)==15660 and len(bindings)==17820 and len(measures)==246
write('r14_a_moral_samples.tsv.gz','r10_id r10_physical_line r13_physical_line fixed_original_row method N_or_stages depth_or_in_flight_KiB campaign sample_index raw_field raw_value raw_unit same_unit_group_primary optional_per_SM_projection sample_anchor',bindings)
write('r14_a_moral_measures.tsv','primary sample_anchor method N_or_stages depth_or_in_flight_KiB active_SMs_in_UMMA_work_unit raw_input primary_unit basis divisor_applied_to_raw_column median1_normalized median2_normalized median3_normalized mean_of_three published_analysis_row published_column published_value equivalent_r10_observation equivalent_r13_line status',measures)
umul='''<a id="umma-group-metrics"></a>

### 两个 SM 协作时怎样读时钟和每 SM 的工作量？

Moral 的 BF16 形状对照中，`umma_2sm` 的一发由两个 SM 完成，发起 SM 记录循环周期 C 和墙钟纳秒 T。若组内共有 W FLOP，发起 SM 的有效时钟为 **1000 C/T MHz**，每 SM 每周期工作量为 **W/(2C) FLOP/cycle/SM**，每 SM 的热循环吞吐为 **W/(2000 T) TFLOP/s/SM**。单 SM 组把两个算力公式的资源分母改为 1。CUDA event 的全 kernel 窗口另列在卡页。[计时定义](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/docs/methodology.md#timing-and-effective-clock)

取双 SM、BF16 M256N128K16、depth=16、1,000 轮。发布包 `campaign-2/raw/umma_throughput.csv` 第 344 行是 sample_index=12，C=1,760,133 cycles，T=916,720 ns，W=16,777,216,000 FLOP。由这一行得 **1,920.033380 MHz**、9,531.788791 FLOP/cycle/group、18.301353 TFLOP/s/group。要给这组实验下结论，作者先按 method、N、depth 在三批中各取 30 个样本的中位，再平均三个中位。`analysis/umma_throughput.csv` 第 13 行的三项是 **1,919.988699 MHz**（发起 SM）、**4,765.894396 FLOP/cycle/SM**、**9.150463 TFLOP/s/SM**。频率的资源分母为 1，后两项的资源分母为 2。组均值分别由本列原样本得到，直接把两个均值相乘不能复算第三列。[作者的分组与归一代码 L293–316](https://github.com/Antoniomv7/gb300-microbench/blob/5f6902c536a2d35183d2d2cbe0ec2561364f4884/analysis/analyze.py#L293-L316) · [发布包][moral]

<details>
<summary>24 个 BF16 配置的同组循环量</summary>

每行 3×30 个样本。C/T 一栏并排给 cycles、ns 两个统计值；cycle 和秒的吞吐栏依次给整个组／每个活跃 SM。末尾均摊的 cycles/UMMA=循环周期÷(1,000×depth)。全表取各列原样本中位再平均；作者发表了发起 SM 时钟、组和单 SM 的每周期工作量、单 SM 每秒吞吐，其余列为本页用原样本复算。表内显示精度用于比较，精确源值按上述 CSV 和列名回查。

| method | N / depth | C（cycles） / T（ns） | cycles/UMMA | 发起 SM（MHz） | FLOP/cycle（组 / SM） | TFLOP/s（组 / SM） |
|---|---:|---:|---:|---:|---:|---:|
'''+'\n'.join(shown['umma_throughput'])+'\n\n</details>'
append_part('microbench/nvidia/B300/instructions.md','<a id="umma-group-metrics"></a>','<a id="dfma-launch-gate"></a>',umul)
copies='''<a id="copy-group-metrics"></a>

<details>
<summary>18 个拷贝配置的载荷、整核 event 时长和逻辑 GB/s</summary>

每个 method/stages/在途量各有 3×30 个样本。每列独立取每批中位后平均；GB/s 按原样本的 `effective_gbps` 分组，等于样本的有用字节除以同次 event 时长，汇总见 `analysis/memory_paths.csv`（行 2–19 的 `mean_gbps`）。有用字节和 ms 两列为本页分别据 `useful_bytes` 与 `kernel_time_ms` 复算。[作者数据包][moral]

| 方法 | stages | 在途 KiB/SM | 逻辑载荷（B） | 整核 event（ms） | 实测（GB/s） |
|---|---:|---:|---:|---:|---:|
'''+'\n'.join(shown['memory_paths'])+'\n\n</details>'
append_part('microbench/nvidia/B300/memory.md','<a id="copy-group-metrics"></a>','<a id="p2p"></a>',copies)
