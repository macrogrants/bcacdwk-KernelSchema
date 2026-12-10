"""按原卡与测法拆分论文、QuACK 及其他既有来源。"""
from r10_b_common import *
from collections import defaultdict
H1K=by('r09_b_h1_knowledge.tsv.gz','evidence')
H1M='microbench/nvidia/'
NOT_ASSIGNED='r10_b.md#unassigned'
PAPER={'2507.10789v2':'Jarmusch et al.','2512.02189v3':'见同固定版本署名'}
def devices():
    for r in rows('r03_a_device_and_microbench'):
        orig=r['original_device'];op=r['item'];cond=r['conditions'];anchor=H1K[r['ref']]['specific_proposed_anchor'];ev=r['evidence']
        disp='原卡正文自写'
        if not anchor:
            if orig.startswith('gfx'):
                card='MI355X' if '950' in orig else 'MI300X'
                anchor=f'hardware/amd/{card}_hardware_datasheet.md#lds-architecture'
                disp='转 R10A 并入架构注，保留原架构作用域'
            else:anchor=NOT_ASSIGNED;disp='待原卡身份'
        if orig=='B300 / SM103a' and 'CREDUX' in op:anchor=W+'credux-max-f32'
        if r['destination'].endswith('#clone'):anchor=H1M+'H100/memory.md#clone'
        if '模型' in ev:disp='模型栏自写'
        h1src=r['repository']+'@'+r['commit']+':'+r['path']+':'+r['line']
        add('h1',r['ref'],view='h1_device',key=h1src+' '+op,physical_source=h1src,family='H1 '+r['path'].split('/')[-1],
            original_device=orig,operation=op,sass='CREDUX.MAX.F32' if 'CREDUX.MAX.F32' in op else '',version=r['commit'],
            target=orig.split(' / ')[-1] if ' / SM' in orig else '',metric=op,value=r['value'],unit=r['unit'],unit_basis='原作者表/字段',
            evidence=ev,role=ev,clock_window=cond,conditions=join(r['method_locator'],r['disposition']),
            interpretation='~ 表示作者近似数；input 字节折算与真实内存搬运表项区分。' if 'CREDUX' in op else '',
            disposition=disp,rights=r['license']+'；固定原文归原作者，自写归纳并署名',anchor=anchor)
    for r in rows('r03_a_supplement'):
        if 'ppu001' not in r['original_subject']:continue
        anchor='microbench/t-head/PPU001/memory.md#'+('aiu-transfer' if 'AIU' in r['conditions'] else 'access-patterns')
        k=r['repository']+'@'+r['commit']+':'+r['path']+':'+r['line']
        add('h1',r['ref'],view='h1_method',family='PPU samples',key=k+' '+r['field'],physical_source=k,operation=r['field'],
            metric=r['field'],value=r['value'],unit=r['unit'],version=r['commit'],original_device=r['original_subject'],
            conditions=r['conditions'],evidence='方法/文档；没有实测结果表',role='测试配置',rights=r['rights'],anchor=anchor,disposition='写测试边界')

def paper():
    ah=by('r10_a_paper_hardware','id')
    link=by('r10_a_paper_routes','row')
    for r in rows('r03_a_paper_cells'):
        v=r['version'];el=r['element'];col=r['column_or_rowkey'];orig=r['original_devices'];cond=r['conditions'];val=r['value'];unit='';stage='论文报告字段';card='';section='instructions';anchor='';role='表内条件/列标签'
        key=f'https://arxiv.org/html/{v}#{el}'; cell=key+' tr='+r['tr_1based']+' td='+r['td_1based'];disp='同工况并入'
        if v=='2507.10789v2':
            card='RTX-5080' if ('/ GB203' in orig or 'GB203' in col or col=='Blackwell') else 'H100-PCIe' if ('/ GH100' in orig or 'GH100' in col or col=='Hopper') else ''
            if el=='S4.T3' and col!='GPUs':role='作者 true/completion 顺序';unit='cycles';disp='按卡和输入对自写'
            if el=='S5.T6' and col in {'Hopper','Blackwell'}:stage='caption 合写功率/每瓦性能；单位未消歧';disp='待原量定义';role='保留原值及未解维度'
            section='memory' if el.startswith('S6.') else 'instructions'
        else:
            card='H200' if 'Hopper / H200' in orig else 'B200'
            if el=='S6.T7':
                if col=='H200':card='H200'
                if col in {'B200','H200'}:unit='TFLOPS（表 VII 标题；INT8 需单核）';role='整配置吞吐'
                if col=='Speedup':unit='×';role='B200/H200 同负载比';stage='双卡比值'
            if el in {'S4.T1','S5.T2','S5.T3','S7.T13'}:section='memory'
            if el=='S6.T5' and col=='SI-LAT (cycles)':role='依赖链 SI-LAT';unit='cycles'
            if el=='S6.T6' and col in {'Throughput','Latency'}:
                unit='cycles' if col=='Latency' else 'TOPS' if 'INT8' in cond.upper() else 'TFLOPS'
                role='作者指令延迟' if col=='Latency' else '作者配置吞吐'
                if 'FP4' in cond.split('；')[0] or 'FP6' in cond.split('；')[0]:stage='表 VI 与 §VI.B 累加器类型矛盾';disp='并列相异条件'
            if el in {'S4.T1','S5.T2','S5.T3'}:role=col
            if el=='S7.T13':role='STREAM Triad 全 kernel 有效字节'
        m=re.search(r'\((GB/s|TB/s|ms|cycles)\)',col)
        if m:unit=m[1]
        if '%' in col:unit='%'
        if col in {'Max Speedup vs Sequential','Compression Ratio'}:unit='×'
        if '.F' in el or r['disposition'].startswith('排除') or r['destination'].startswith('原文工作负载'):
            disp='定位原论文图/整算子；不入指令数表';val='';stage='图/整负载定位';role='覆盖记录'
        elif r['destination'].startswith('hardware'):disp='转 R10A 合并原卡字段';stage='规格或原文对照'
        elif r['destination'].startswith('programming'):disp='转 R11/R12 核精确构建';stage='作者映射；对象待核'
        if val.strip().lower() in {'n/a','na','—','-'}:stage='原表空项'
        if not card:card='RTX-5080' if v.startswith('2507') else 'B200'
        if r['destination'].startswith('hardware'):anchor=f'hardware/nvidia/{card}_hardware_datasheet.md#paper-comparison'
        else:anchor=H1M+card+'/'+section+'.md#'+('paper-'+slug(el))
        ar=ah.get(link[r['ref'].split(':')[1]]['main_id'],{})
        if ar:
            anchor=ar['main_anchor'];disp='转 R10A 已按固定 HTML 重读的卡/支持表'
            stage=join(ar['evidence'],ar['reader_use']);val='';unit=''
        loc=r['conditions'].split('；')[0]
        if v.startswith('2512') and el in {'S4.T1','S5.T2','S5.T3'}:window='100 MB 预压缩输入数据集（原文称 100 MB dataset），端到端设备解压含传输，100 次预热后 1000 次均值；chunk、输入/输出分子分列'
        elif v.startswith('2512') and el=='S6.T5':window='作者 dependency-chain，表 V、§VI.A；未给管线深度'
        elif v.startswith('2507') and el=='S4.T3':window='Fig.1 / §IV.A 的 cycle counter、不同长度依赖序列；保留一格内两个结果'
        else:window=''
        add('h1',r['ref'],view='h1_paper_cell',key=cell,physical_source=cell,family=el,original_device=orig,operation=join(loc,col),
            metric=col or el,value=val,unit=unit,unit_basis='列名/图注；冲突行在 evidence',evidence=stage,role=role,clock_window=window,
            version=v,conditions=cond,interpretation=join(r['authors'],r['disposition'],r['caption'] if disp!='定位原论文图/整算子；不入指令数表' else ''),
            rights='CC BY 4.0；署原作者/版本并注明转写',disposition=disp,anchor=anchor,primary=ar.get('main_id',''))

# 按固定 HTML 段核量后自写。第二篇解压各段与相应表格同一研究。
PARA_SHORT=[
'仅执行两条相依 FP64 指令时，RTX 5080 的片段为 37.5 cycles；1024 条链另见表 III。',
'一 warp、ILP=1 的低精度 MMA，RTX 5080 为 1.21094 cycles，H100 PCIe 为 1.65625 cycles；作者称 completion。6 ILP、32 warp 的吞吐另计。',
'作者用 128/256 KB、30/60 MB 量级标识三个工作集区间。',
'两个 L1 区间端点的近似分段；见同页总段。',
'两个 L2 区间端点的近似分段；见同页总段。',
'两卡在 Fig.6 所示 L1 区域的 pointer chase 约 30–40 cycles。',
'H100 PCIe 与 RTX 5080 的合并 L1/SMEM 报 256、128 KB/SM。',
'动态申请 SMEM 约 227 KB/SM（GH100）和 99 KB/SM（GB203），文中静态默认均标 48 KB/SM。',
'常规 L2 命中 RTX 5080 约 358 cycles、H100 PCIe 约 273；H100 PCIe 在 31–45 MB 报约 508 cycles。分区机理是作者解释。',
'持续读 H100 PCIe/RTX 5080 为 15.8/8.2 TB/s，写为 2.2/1.6；Fig.6 的 H100 超 55 MB 约 658.7 cycles，RTX 5080 超 71 MB 约 876.7 cycles。流量层需回原图。',
'GEMM 的 32 MB workspace 和每形状 100 次均值，功耗用 nvidia-smi。',
'B200 双 die 作为一个设备的作者架构说明。',
'七格式、100 MB 数据集、预先压缩，设备端解压含数据传输；100 次热身后取 1000 次均值，输入与输出字节分别作分子。',
'chunk 32–256 KB、1–1024 并行请求。作者以约 85% 单操作峰值界定流水深度，约 5% 边际收益界定饱和。',
'作者说明 B200 TMEM 512 columns × 128 lanes × 32 bit/SM。',
'B200 宽度/stride 测例的 64×64 FP8 tile 为 4 KB。文中带宽结论按作者 TMEM 方法使用。',
'表 I 中 Bitcomp 输出 462.4 GB/s，0.227 ms。',
'0.227–1.251 ms 的正文范围包含超过 1 ms 的值；以表 I 按格式核对。',
'表 I 中 zstd 输入/输出为 77.5/154.9 GB/s。Snappy 0.894 ms。GZIP 输入/输出为 42.0/83.8 GB/s。',
'表 II，LZ4 数据分布改变压缩比；压缩输入吞吐和解压输出吞吐分开。',
'表 II，不同熵的 LZ4 输入下，输出范围与输入变化分开；按原 pattern 查。',
'表 II 的 100 MB LZ4 工作集，各模式端到端时间依表中 latency 列。',
'表 III 将 chunk 大小、并发深度一起扫描。',
'表 III，32 KB 与 256 KB 的峰值分别 55.84/112.10 GB/s。小 chunk 的最佳深度 1–2，大 chunk 约 8。',
'表 III，32 KB 请求至 batch=1024 仍上升，较大 chunk 在 batch 约 256 达饱和口径。',
'单请求从 32 KB 的 0.63 GB/s 升至 256 KB 的 3.13 GB/s；另有并发测试。',
'在本文数据上作者给 32–64 KB 小块 1–2 流水深度，更大块约 8；随数据和实现适用。',
'表 V，B200 的依赖链 SI-LAT 在这些 tile 约 11.0–11.4 cycles。Hopper 使用 wgmma，作者未测管线深度。',
'表 VI 横跨多个精度。吞吐分子分别为浮点操作或整数操作，延迟 11.2–12.6 cycles。',
'表 VI，作者报告 FP16 输入换累加器时吞吐 964.8→482.4 TFLOPS，归因属于作者解释。',
'表 VI 的 INT8 是 3928.5 TOPS，FP8/FP4 分别为 1912.8/3850.1 TFLOPS。',
'表 VI 的 FP4/FP6 累加列为 FP16，§VI.B 写 PTX .f32；两组作者读数只带双引与未解类型。',
'FP4 的完整算法路径包含转换；作者没有单独计时解量化。MXFP4/32 与 NVFP4/16 分列。',
'表 VII 的整配置比例与表 VI 的指令工况分列；FP6 的 5134.4 与 FP4 的 7700.2 TFLOPS 各自回表。',
'表 VII 的利用率由作者给定理论峰值归一；访存/发射归因需要相应计数。',
'整算子 10 次热身后 100 次，另有分位数和 NVML 10 ms 采样窗。',
'该文给 CUDA 12.6，STREAM/DGEMM 是 driver 560.x、nvcc 12.6；模型中的 L2 hit-rate 由 throughput counters 解释，非逐请求命中计数。',
'精度/缓存利用涉及 Mistral 实际负载，不能充作 load 指令计量。',
'模型 perplexity 比较不属微测。',
'Mixtral 时延的批量和 P99/median 是整模型口径。',
'作者区分 DGEMM FP64 路径与 tcgen05；整核吞吐按原矩阵。',
'STREAM Triad 三数组；本机实测 4 GB 与 16 GB，64/128 GB 档未运行。',
'B200 两个已测数组档约 4.14 TB/s，约 52% 的 8 TB/s。'
]

def paragraphs():
    rr=list(rows('r03_a_paper_paragraphs'))
    assert len(rr)==len(PARA_SHORT)
    for r,summary in zip(rr,PARA_SHORT):
        v=r['version'];el=r['paragraph']; isfirst=v.startswith('2507');card='RTX-5080' if isfirst else 'B200';device='RTX GeForce 5080 / H100 PCIe（逐卡见自述）' if isfirst else 'B200；H200 对照只依原段'
        loc=r['locator'];disp='自写条件及独立观测'
        if '模型' in summary or ('S7.' in el and not 'STREAM' in summary):disp='原方法/整负载定位'
        anchor=H1M+card+('/memory.md#paper-working-sets' if ('Cache' in r['section'] or 'Memory' in r['section'] or 'Decompression' in r['section'] or 'STREAM' in summary) else '/instructions.md#paper-method')
        add('h1',r['ref'],view='h1_paper_paragraph',physical_source=loc,key=loc,version=v,original_device=device,operation=r['section'],family='论文段落',
            metric=el,value=summary,conditions=r['numeric_quantities'],role='原文讨论/方法',evidence='按原段区分观测、范围、模型与解释',
            interpretation='同表同值沿对应表格主行；独立补充见逐卡段或该段自述。',anchor=anchor,
            disposition=disp,rights='CC BY 4.0；'+r['attribution'])

def paragraph_measures():
    measurements={
        'S4.SS3.p3':[('RTX-5080','FP64 dependent instructions ×2',37.5,'cycles','两条相依指令；与 1024 条链分开')],
        'S5.SS4.p3':[('RTX-5080','MMA completion',1.21094,'cycles','ILP=1，1 warp'),('H100-PCIe','MMA completion',1.65625,'cycles','ILP=1，1 warp')],
        'S6.SS2.p2':[(c,'L1 pointer chase','30–40','cycles','Fig.6 的 L1 区段') for c in ('RTX-5080','H100-PCIe')],
        'S6.SS3.p3':[('RTX-5080','L2 pointer chase',358,'cycles','常规命中，约数'),('H100-PCIe','L2 pointer chase',273,'cycles','常规命中，约数'),('H100-PCIe','L2 pointer chase',508,'cycles','31–45 MB，约数')],
        'S6.SS4.p1':[('H100-PCIe','sustained read',15.8,'TB/s','Fig.10；持续传输，流量层回原图'),('RTX-5080','sustained read',8.2,'TB/s','Fig.10；持续传输，流量层回原图'),('H100-PCIe','sustained write',2.2,'TB/s','Fig.10'),('RTX-5080','sustained write',1.6,'TB/s','Fig.10'),('H100-PCIe','global pointer chase',658.7,'cycles','Fig.6；超 55 MB'),('RTX-5080','global pointer chase',876.7,'cycles','Fig.6；超 71 MB')]
    }
    for r in rows('r03_a_paper_paragraphs'):
        if r['version']!='2507.10789v2':continue
        for card,op,val,unit,cond in measurements.get(r['paragraph'],[]):
            device='H100 PCIe / GH100' if card=='H100-PCIe' else 'RTX GeForce 5080 / GB203'
            topic='memory' if r['paragraph'].startswith('S6.') else 'instructions'
            add('h1',r['ref'],view='h1_paragraph_readout',key=join(r['locator'],card,op,cond),operation=op,family='Jarmusch paper',
                original_device=device,version=r['version'],physical_source=r['locator'],metric=op,value=val,unit=unit,unit_basis='原段单位',
                evidence='作者段内报告',role='整次持续读/写' if 'sustained' in op else '依赖/完成时延',conditions=cond,
                interpretation='常规命中及转折仅指作者所示工作集。',rights='CC BY 4.0；'+r['attribution'],disposition='署名按卡转写',anchor=H1M+card+'/'+topic+'.md#paper-working-sets' if topic=='memory' else H1M+card+'/instructions.md#paper-method')

def build():
    devices();paper();paragraphs();paragraph_measures()
