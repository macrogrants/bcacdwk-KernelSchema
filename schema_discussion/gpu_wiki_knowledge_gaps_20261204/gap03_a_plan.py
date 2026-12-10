"""Build discussion work orders against the frozen wiki and prior adjudicated source rows."""
from pathlib import Path
import csv, collections, re, subprocess, hashlib, json
D=Path(__file__).resolve().parent
W=D.parents[1]/'gpu_wiki'
C=Path.home()/'gpu_wiki_gap_collect_20261204/gap03_a'
def read(name):
    with (D/name).open() as f: return list(csv.DictReader(f,delimiter='\t'))
def write(name, fields, rows):
    with (D/('gap03_a_'+name+'.tsv')).open('w') as f:
        wr=csv.writer(f,delimiter='\t',lineterminator='\n'); wr.writerow(fields); wr.writerows(rows)
def lines(s):
    return [x.split('|') for x in s.strip().splitlines()]
def anchors(e):
    return re.findall(r'<a id="([^"]+)',(W/paths[e]).read_text())
paths={p.stem.split('-')[0]:p.relative_to(W).as_posix() for p in W.rglob('E*.md')}
base=set(paths)
assert len(base)==205
rpaths=lines("""
10022|hardware/nvidia|tesla-k40-hardware-specifications|Tesla K40|H06|低延迟应用按810/875 MHz boost、15 SM、额定FP32算力及384bit GDDR5选列。
10023|hardware/nvidia|tesla-m40-hardware-specifications|Tesla M40|H06|GM200/24 SM/96 FP64核/最高24 GB，FP64为0.21 TFLOP/s。
10024|hardware/nvidia|tesla-p100-hardware-specifications|Tesla P100（SXM）|H06 H07|16 GB HBM2、单卡带宽720与另一文档最大732 GB/s分来源，另列DGX-1。
10025|hardware/nvidia|tesla-v100-hardware-specifications|Tesla V100（SXM2额定及实验设备）|H06 H07 X03|GV100满芯片84 SM vs V100产品80 SM；125与实验112.7 TFLOP/s用不同boost。
10026|hardware/nvidia|a100-sxm4-40gb-hardware-specifications|A100 SXM4 40 GB|H07|1555 GB/s、400 W、5120bit；与80GB和PCIe版分开。
10027|hardware/nvidia|geforce-rtx-2080-ti-device-and-measurements|GeForce RTX 2080 Ti|H02 H08 V03|68 SM与544 Tensor Core实物；共驻表、两版GEMM、四张厂商说明图各建入口。
10028|hardware/nvidia|rtx-a6000-ampere-device-and-measurements|RTX A6000（Ampere）|H09 X01|84 SM、1536 threads/SM及48 KB块默认，本实验卡的每SM shared 102400 B、FP32配置、算例。
10029|hardware/nvidia|rtx-a4500-device-attributes|RTX A4500|V01 V02|一套原报告的56 SM、320 bit、L2与可见内存，以6个action连接工作负载。
10030|hardware/nvidia|a100-pcie-40gb-device-and-measurements|A100 PCIe 40 GB|X02|论文环境表40 GB HBM2/108 SM/40 MB L2/标示1.5 TB/s；保留末位精度及出处级别。
21008|microbench/nvidia/b200|fp16-gemm-tile-and-consumer-timings|B200 4096³ FP16整核|H12|同一计时条件读0.103529、0.094139毫秒及rounding/小演示。
21701|microbench/nvidia/cross-card|cutlass-release-gemm-and-convolution-comparisons|按卡与版本查CUTLASS GEMM/卷积性能图|H01 H02 H03 H04 H05|按每一设备显式锚索引同一张历史表，分别找各自cuBLAS、前版软件、cuDNN、理论@power分母。
21702|microbench/nvidia/cross-card|attention-directions-and-precision-by-device|具名卡的attention前后向结果|H10 H11 X04|H800 PCIe/H20Z/历史T4图分节；H20/H800 PCIe/H200/L20/RTX 5090技术报告有具名不同上下文。
21703|microbench/nvidia/cross-card|w4a16-split-k-and-data-parallel-gemm|W4A16分K与数据并行随形状的比较|X02|三个板型、M=1/16、六个N=K；小形状的负例。实现语言作为测量标签。
40017|profile/nsight-compute/nvidia-sm103/2026.1|calibration-denominators-and-metric-scope|B300 NCU校准量与物理分母|Q06 Q07 Q12|bank分母、模型峰与实测、原名和单位；此材料只知minor。
40018|profile/nsight-compute/nvidia-sm86/2023.3.0.0|rtx-a4500-sobel-transpose-and-double3-actions|A4500六个SDK示教action|V01 V02|Target 2023.3.0.0 build 33266684；2023.3.1命令路径、2025.4.1.0导入；三组独立量。
40019|profile/nsight-compute/nvidia-sm103/2026.1|workload-preconditions-and-profiler-windows|B300分类器自测：干扰、反例及工作量|Q08 Q09 Q10 Q11 Q13|GPU1叙述和GPU2默认/deep单列，18输入20结果；视窗、异常分母与无效前提。
""")
reserved={}
for num,dd,slug,title,keys,target in rpaths:
    e='E'+num; assert e not in paths and not (W/dd/(e+'-'+slug+'.md')).exists()
    paths[e]=str(Path(dd)/(e+'-'+slug+'.md')); reserved[e]=(title,keys,target)
tasks=lines("""
K40|4A|新卡|10022|tesla-k40|H06|k40|19个额定字段注明表号、NA和boost共同口径。
M40|4A|新卡|10023|tesla-m40|H06|m40|FP64/FP32用96/3072核及0.21/6.8 TFLOP/s对照。
P100|4A|新卡|10024|tesla-p100|H06 H07 X07|p100|两版带宽、内存形态和整机DGX-1分列。
V100|4A|新卡|10025|tesla-v100|H06 H07 X03|v100|早表16GB，后表16或32GB；另算83/112.7=73.65%，与125峰和4 TFLOP/s小矩阵批处理区别。
A100S|4A|新卡|10026|sxm4-40gb|H07 A03|sxm4-40gb|额定1555 GB/s，DP非Tensor9.7、Tensor19.5；NCCL文档Expected Output独列表述。
2080|4A|新卡|10027|stream-overlap|H08 H02 V03|stream-overlap|单流各1，总时1.1→45%；从卡页到本卡版图与NCU示教图四个分母。
A6000|4A|新卡|10028|rtx-a6000|H09 X01|a6000-sgemm|84 SM/102400B；21779.3/23249.6=93.68%；4092²只绑定原段。
A4500|4A|新卡|10029|reported-device|V01 V02|reported-device|区别20937506816 B可见容量与标称，进入2023.3.0.0实采。
A100P|4A|新卡|10030|pcie-40gb|X02|pcie-40gb|只写论文所列部署资源、峰值表头不清须明示；收36组形状行的本卡入口。
CUT|4A|新比较|21701|by-card|H01 H02 H03 H04 H05 A01 A02 A16 A17|layout-ratios|对照232格中213有柱19未画，逐卡链接，H100跨版、A100卷积、SM100 power另表头。
ATT|4A|新比较|21702|by-device|H10 H11 X04|attention-windows|H800图与论文、H20Z图与H20论文、T4非Forward Only及两幅相同的重标题图分开。
W4|4A|新比较|21703|shape-and-device|X02|paired-tflops|36对原表TFLOP/s；每个版型的两组M和例外行，跨条件不相除。
B200|4A|新微测|21008|full-problem|H12|full-problem|基线和算法与0.094139同值现象；1000迭代、固定频率值未知、取图数组。
H100|4A|纠错|10006|compute|H16|hopper-peak-domains|p20/39普通FP64 33.5/25.6 vs Tensor 66.9/51.2，按SXM5/PCIe；E10005也写本板值；E10004通向两页。
HGX|4A|纠错|10001|eight-gpu|H13 A12|—|现文E20049已列307/153.5；E10001:183/187恢复主语，187.5平台均摊、13.5与14分开；原厂页5再验。
NAV|4A|卡入口|21701|by-card|H14 H15 X07|—|NVIDIA硬件索引对仅有具名实验的卡直接连实表锚，5060直连E40003的原段；模型/PR仅分级。
QUA|4B|纠错与算例|20001|conditions|M01 M02 A07|—|发射网格=查询SM数，occupancy是静态上界。复算3,276,800,000 B及25,600,000 warp-inst，读写分别用max与sum。
BFF|4B|补原表|20009|bffma2-fits|M03 B10|fit-points|区分4.1238/4.3753与2.0512/2.2979及55.704/111.408。4点和回边、活动warp、GPU1同窗。
FADD|4B|补原表|20007|fadd-32-warps|M04 B10|—|90.015 lane-op/cycle，分清总unit/计时、回边、每warp。
REG|4B|补原表|20043|rejected-register-blocks|M04 B11|—|71456裸乘、74240粒度；三启动拒绝的速率格留空。
L1|4B|纠错|20043|carveout-threshold|M05 B08|carveout-working-sets|按显式百分比、<165 cyc/load给九档与上下界，E20002反链。
CP|4B|补原表|20032|moved-bytes-and-time|M06|cold-load-counts|以310378496 B、0.05072 ms重算，四格保留计数与舍入。
MLP|4B|补算例|20046|requests-in-flight|M06 B15|—|给定B、L、S复算ceil=200，说明独立地址条件；E20002反链。
CLK|4B|补条件|20045|independent-runs|M07|—|补grid148及两个独立10s记录；原时钟和SMI已有。
WARP|4B|纠错|20015|neighbor-warps|M09 B03|—|同一issuer、邻warp 1至5，固定warp集合的因果对照未完成。
WAVE|4B|补原表|20016|wave-step|M09 B09|—|148/149 CTA，1/2波，74.880/143.872 µs与各自loss。
NULL|4B|补原表|20047|null-launch-series|B09|—|grid中位，N=1/10/100/1000后各一次sync，四点和最后范围。
H200|4B|纠错|21202|measurement-conditions|M10 X04|—|四组40行显式direction，不能只依据同名键/表序；16K FP16 fwd43.11、bwd188.43ms。
SRC|4B|补张量实测|20003|operand-supply-by-form|B01 X06|operand-supply|五形态SMEM B/MMA与cyc/MMA；软max warp直接st写P，PV预算移去cp项，非端到端速率。
TARGET|4B|补张量实测|20015|accumulator-targets|B02|—|fresh-write R=8、单/四目标732.9/738.7无等待；区别issuer与积累器。
GROUP|4B|补张量实测|20030|depth-and-group-width|B04|barrier-depth-group-size|旋转深度六点cyc/组与MMA组宽n=1…32的wait/no-wait两条cyc/MMA分开；n16差18.9 cyc/MMA。
SF|4B|补张量实测|20041|scale-read-and-fp4-rates|B05 B06|—|SF共跑23.25→24.09，中性FFMA校正；独立同窗FP4/FP8各64.00cyc，K64/K32、D=144/72及bad。
TMEM|4B|纠错|20006|tmem-ilp-and-port|X08|tmem-ilp|ILP4/8中性warp的read/write各112.7/112.2、209.7/209.8 B/cyc/SM；1/2/4/8反解123/123/145/156 cyc；旧共享端口5.77 cyc不作硬上限。
PRED|4B|补原表|20007|predicated-lane-rate|X09|predicated-warp-rates|同一warp单位在16/32 lane中有效率减半，HFMA2两元素另计；从E20009/10/12按指令入口回表。
GRID|4B|补原表|20016|irregular-grid-windows|X10|irregular-grid|五个GPU5格保留wall、wall median、span及slot idle；另收148…2368 CTA、10%长任务的6点曲线，均匀M09分开。
GBAR|4B|补原表|20054|grid-barrier-crossing|X11|barrier-windows|13个grid下手写与coop同窗；296比0.863、592比1.237出现反转；分母是每barrier周期。
NIB|4B|纠错|20014|nibble-operand-order|X12|—|逻辑(1,−3)→0xD2，PTX dst,1,−3→0x2D，dst,a,b的低4位来自b。E80003由R05A补同题的PTX签名。
TMREG|4B|补导出例|20014|row-major-quant-writeback|B07|—|每warp32行、step/reg给全局地址，32个32B sector为算例；stride probe单计。layout若需规范确认R7。
CLUS|4B|交链|20028|two-cta-lifetime|B16|—|已有alloc/dealloc正确性与355/539，补full-N和split N、cluster归属，不另报测量。
PATH|4B|纠错|20027|tma-vs-lsu|X06|—|16KB时TMA写69.6 B/cyc和ld.shared无观测退化；cp.async46.8、tcgen05.cp52.0出现退化，限定同段，不外推总带宽。
STAGE|5A|补原表|60008|stages|P01 P02 A05|sm103-stage-budgets|两真实tile4/7与6/7、barrier字节；手工StageCount<4>反例；自动host实例化与GPU运行分开。
GRP|5A|补原表|60016|grouped-inputs|P03 P04 P12|—|固定16、8/40 tiles及三组具体M/N/K；host shape空和非空、device 0覆盖current device的条件。
SLICE|5A|纠错|70007|slice-canonicalization|P05 A08|predicates|改原TSV的笼统slice拒绝，复验step=1、裸冒号、嵌套ellipsis及setter，锁定版和4.4.0分开。
DL|5A|补原表|70007|packed-ffi-and-alignment|P06 P07|—|x2形状与DLPack subbyte flag，14B步幅，0x1000偏移承诺4/8/16 B和stream=-1。
MC|5A|补指令|80004|multimem-code-and-address|P08 A09|—|FP16/BF16各4×b32、sm80拒绝，与sm90/103相对PC的编译输出；unicast与multicast地址创建分开。
GREEN|5A|补原表|50012|green-partition|P09 Q05 V04|—|例95请求1/19按假设8得到8/16，整卡SM与stream范围cluster occupancy。工具门槛去E40006。
PRINT|5A|补算例|60002|legacy-capacity-and-print|P10|—|2×3、ld5容量10，最后地址7；frag[0],frag[8]与128B显示行。
CUB|5A|补算例|50030|radix-double-buffer|P11|—|Current()、partial bits在变换后、signed zero稳定；给出b,a,c,d。
DENSE|5A|纠错|60018|flashmla-dense-consumers|X05|—|固定FlashMLA 9241ae3e dense 2×128线程，两组0号发[0,4)/[4,9)，输出各64×256；历史seesaw不可移入。
DUP|5B|补反例|40006|native-method-source-metrics|Q01 Q02 A10 A11|—|同PC 3/5→行8、SASS3；缺→8，重复键末项，wide和long不同覆盖层级，双ID保留。
HREP|5B|补原表|40008|export-versus-sdk|Q03|—|同一原action SDK 1303、raw1295；8项差集，producer 2025.1.1.0 b35528883，tensor elapsed 57.9798617%，同族active无。
RANK|5B|补条件|40003|cross-rank|Q04|—|shmem gateway准入和首context，所有rank匹配，不能从launch-count=1推出每卡有样本。
GPROF|5B|补条件|40006|green-context-normalization|Q05 V04|—|2024.1/550全卡vs2024.3/560归属，L2共享单元；补2025.4.1补丁/跨pass误差。
CAL|5B|新工具例|40017|calibration|Q06 Q07 Q12 M08 B12 B13 B14|metric-calibrations|十二键中按实证答0.07610%、66.9% issue-active、2.23、69.3/72.75/76.85/76.98/77.0、0.95；详核原raw未知项。
SELF|5B|新工具例|40019|workload-preconditions|Q08 Q09 Q10 Q11 Q13|selftest-cases|active分母、near-zero分母、原子请求、两个layernorm、18与20、baseline/final分开。
B2W|5B|补原表|40003|profile-versus-harness|Q11|—|B200/CUDA13.2/dsl4.3.4的13.15对约0.9及11.58对约1.5 µs；GPU1竞争案例属E40019。
SDK|5B|新工具例|40018|samples|V01 V02|sample-actions|从已有六个报告还原实值、日期、内核参数；transpose 1.424×，double3两窗约89.7µs。
MEMFIG|5B|补具名实例|10027|profiler-memory-tables|V03|—|guide §2.11的四张RTX 2080 Ti独立图；每次读32 sector/request与shared31 extra/request等单图复算。仅R5B写此锚。
""")
aliases=collections.defaultdict(list)
task_by_id={}
for task,owner,disp,e,anchor,groups,data,answer in tasks:
    assert task not in task_by_id; task_by_id[task]=(owner,e,anchor)
    for g in groups.split(): aliases[g].append(task)
data_override={'TMEM':'E20006-tmem-ilp.tsv','PRED':'E20007-predicated-warp-rates.tsv','GRID':'E20016-irregular-grid.tsv','GBAR':'E20054-barrier-windows.tsv','2080':'','A4500':'','A100S':'','A6000':'','A100P':'','K40':'','M40':'','P100':'','V100':'','B200':'','H100':'','CUT':'E21701-layout-ratios.tsv','ATT':'E21702-attention-windows.tsv','W4':'E21703-paired-tflops.tsv','BFF':'E20009-fit-points.tsv','L1':'E20043-carveout-working-sets.tsv','CP':'E20032-cold-load-counts.tsv','SRC':'E20003-operand-supply.tsv','GROUP':'E20030-barrier-depth-group-size.tsv','STAGE':'E60008-sm103-stage-budgets.tsv','SLICE':'E70007-predicates.tsv','CAL':'E40017-metric-calibrations.tsv','SELF':'E40019-selftest-cases.tsv','SDK':'E40018-sample-actions.tsv'}
taskrows=[]
for task,owner,k,e,anchor,groups,d,answer in tasks:
    path=paths['E'+e]; file=data_override.get(task,'')
    if task=='NAV':path='hardware/nvidia/README.md'; anchor='by-measured-device'
    taskrows.append([task,'R0'+owner,k,path+'#'+anchor,'existing' if 'E'+e in base and anchor in anchors('E'+e) else 'add explicit anchor',groups,file,answer])
write('actions',['work_order','owner','adjudication','primary_wiki_path_anchor','anchor_change','inputs','data_in_same_directory','acceptance'],taskrows)
byfile=collections.defaultdict(list)
for t in taskrows:
    if t[6]:byfile[t[3].split('#')[0]].append(t[6])
byfile[paths['E21701']].append('E21701-release-baselines.tsv')
byfile[paths['E21702']].append('E21702-report-conditions.tsv')
write('reservations',['E','owner','wiki_path','same_directory_data','title','input_groups','usable_fields','affected_readmes'],[[e,'R04A' if e.startswith(('E1','E2')) else 'R05B',paths[e],','.join(byfile[paths[e]]),v[0],v[1],v[2],';'.join((x/'README.md').as_posix() for x in Path(paths[e]).parents)] for e,v in reserved.items()])
def mdrows(file):
    return [raw[2:-2].split(' | ') for raw in (D/file).read_text().splitlines() if raw.startswith('| ') and raw.endswith(' |')]
candidates={}
for r in read('gap02_a_facts.tsv'):
    k,a,q,v,b,s,l=r.values()
    candidates[k]=(q,s,b,v,l,'gap02_a_facts.tsv#'+k)
for r in read('gap01_a_questions.tsv'):
    k,a,q,s,v,b,lim,_,l=r.values()
    candidates[k]=(q,s,b,v+' '+lim,l,'gap01_a_questions.tsv#'+k)
for f in ['gap02_b_programming.md','gap02_b_profile.md']:
    for r in mdrows(f):
        key=r[0][:3]
        if not re.fullmatch('[PQV][0-9][0-9]',key):continue
        if key[0]=='P':
            _,s,v,b=r
            l='按具体文件SPDX；CuTe DSL专有文件使用有限事实及自写算例。'
        elif key[0]=='Q':
            _,s,v=r; b=v; l='内部固定代码/测量摘要，作者事实改写；报告和原始计数按实际获准范围。'
        else:
            _,v,b=r; s=r[1]; l='本机NVIDIA SDK/文档示例。源.cu和二进制报告分别审权，只写技术事实。'
        candidates[key]=(r[0][4:],s,b,v,l,f+'#'+key)
for i,r in enumerate(mdrows('gap01_b_questions.md')[1:],1):
    q,b,s,v=r
    candidates[f'B{i:02}']=(q,s,b,v,'ATH正式只读接口、公开说明或开发侧正式摘要，按款自写事实。','gap01_b_questions.md:'+str(i+6))
extras=lines("""
X01|RTX A6000每个SM可驻留哪些资源？|LeetCUDA a7d8838d PDF blob 44e5e17f p8–9 RTX A6000 resource table；p1运行汇总。|E10003的sm86预设给统一上限；E10016/17是Blackwell。|8.6、84 SM、每block/SM 1024/1536 threads，每warp32；每block与每SM寄存器均65536，寄存器每warp以256为单位；总可见48685 MB（保原单位）、每块48 KB、runtime overhead 1024 B、每SM 102400 B；资料列48 warps/SM。该值不代替每种carveout/opt-in上限。|作者发布技术文档的实际设备表，自写事实，不复刻图文。
X02|W4A16小M开split-K总比data parallel快吗？三张板卡在相同M/N/K有什么输出？|LeetCUDA a7d8838d blob 9786bfe9，Hoque等 arXiv:2402.00025v2，p3–5表1–6、p7表9，§3.1–3.5。|E10003/E10005给其他板规格，原库无这组分形状成对数据；H100表9与NVIDIA原厂单卡列冲突。|36个设备×形状，见gap03_a_w4a16.tsv。40GB PCIe M1/N512=0.01 vs 0.07，M16/N16384=2.9 vs 2.0 TFLOP/s，两组不共用速度比；表9的PCIe 40 GB、108 SM、40MB L2、约1.5 TB/s按论文环境。H100 PCIe被该论文写132 SM及HBM3，与原厂114及HBM2e矛盾，不移植其规格或为这次运行臆定激活SM数。|论文实表，保留研究范围与精度；该实现为Triton，仅为实测对象。
X03|Tesla V100 上83 TFLOP/s该除以112.7还是125？|LeetCUDA a7d8838d blob bd7473e9，Markidis等 NVIDIA Tensor Core Programmability, Performance & Precision §VI–VII、图6/7，p6–7；同树4cfd392b厂规表1。|E10003只有架构目标，硬件根无V100；额定125和本卡见不同频率。|sm70、CUDA9、E5-2690v3、1.245 GHz base/1.38 boost，作者以1.38 GHz得112.7 TFLOP/s；A/B先转FP16、α=β=1，event排除转换，N=8192 cuBLAS Tensor最大83约73.65%。另一批262144个16×16 WMMA乘得4 TFLOP/s。原文未把实验板具名为SXM2，独立于SXM2的1530MHz额定。|论文与白皮书的具名事实分别改写。
X04|H800 PCIe FFPA在论文与图片数不同；H20与H20Z、H200的16K图该如何归属？|ffpa-attn 3f960c61 docs/assets/papers/ffpa-tech-report-v1.pdf blob b702ada6，§4.1–4.5/4.7，Tables 4–7、9，图2。|E21202的BF16 H200值部分同论文，而没有H800/H20/L20整套同窗。E21301另有H=48实验。|论文给PyTorch2.11、CUDA13.0、2次预热后10次时间中位、B1 H32 D512、BF16、SDPA efficient，H800 PCIe表4自身用报告TFLOP/s反推时间。论文写H20而8K图片明写H20Z，不能认定同一个型号。Table6与Table7同一H200 BF16 nonaligned 8K backward分别6.00与6.05，现E原ms为70.83/11.81≈6.0；应注明表间不一致。H200 16K图片标题与文件名冲突，不并入真机重复。|论文事实/作者报告图；源码Apache-2.0不推定单独论文图权。
X05|FlashMLA H800 dense有第三组线程发TMA吗？|FlashMLA 9241ae3e dense traits.h:22、splitkv_mla.cuh:43,795,926,975,1345；README:35；AKA ebce3d75 旧seesaw:54–60。|E60018和旧seesaw有不同流水上下文；见R03B的原函数交叉查验。|256线程、两组128-thread WG，各WG的0号线程分别发[0,4)、[4,9) KV TMA，每组64×256输出；早期seesaw的专职WG2及192/160不能套在此dense分支，H800 SXM5/CUDA12.8。|固定代码事实，历史记录作设想对照，许可按具体文件；不复刻实现。
X06|attention中TMA写和ld.shared读必须相加扣同一份端口带宽吗？|ATH get q:arch/capacity.smem.tma_write_path_shares_lsu_read_port，经R03B真源核；R1B N128与P生产者记录。|E20003/E20027/E20049各有测值，旧recipe的笼统共享预算缺同方向/粒度约束。|同段16KB下TMA写69.6 B/cyc，ld.shared未观测退化；cp.async46.8和tcgen05.cp52.0伴随读退化；只限所测并发路径。|ATH获准只读事实，不用私有采集程序。
X07|Tesla P40和P4的具名INT8条目够支持哪种结论？|LeetCUDA a7d8838d blob 4cfd392b，Volta白皮书中Inference、PDF p54（印页49）。|E10003预设不能回答P40历史架构对比。|厂商叙述称Tesla P40约48 INT8 TOPS（nearly）；P4也支持INT8，原段没有P4的板级速率。作为Tesla代际参照进P100页显式锚，NVIDIA索引以P40定位，不开P4/P40空卡。|NVIDIA原厂历史表述，自写事实；无工况时间。
""")
extras+=lines('''
X08|TMEM的ILP轴与177.5 B/cyc旧模型哪一项可当端口硬上限？|ATH正式答复，R03B gap03_b_receipts.tsv（TMEM little-law/neutral/conflicting FFMA）；按其作者账回核键。|E20006有未给物理轴的curve、旧端口解释。|ILP4和8的读/写分别112.7/112.2、209.7/209.8 B/cyc/SM；ILP1/2/4/8反解123/123/145/156周期；5.77cyc/x8源于177.5，反例限制归因。|ATH获准事实，代码留原处。
X09|半warp谓词下，发布的op与真正活动lane能否直接互用？|gap03_b_predication.tsv 六个正式get及gap03_b_new_ids.tsv。|E20007/09/10/12有满warp及其他工况；本组16/32是实物坐标。|HFMA2 W1 ILP8报告3.012 op与6.023 elem，活动lane-op=1.506/cyc/SM；另有W1/4 FFMA、W1/4 MUFU.RCP及W1 IMAD。|ATH获准事实。
X10|2波非均匀CTA的wall与trace span差多少？|gap03_b_grid.tsv 5个GPU5正式cell。|E20016已有均匀波次/历史统计；不同工作分布。|149 CTA、2x_alternating的wall/med/span为144.96/145.76/139.072 µs，slot idle .2489；改10x_alternating为695.68/697.088/689.792 μs、.4492。|ATH获准事实，不充作独立新机器。
X12|FP4x2第一个输入是逻辑数组第0个还是PTX文本第一个？|CUTLASS e8ecfad7 include/cutlass/numeric_conversion.h:4435–4475、4507–4514；array_subbyte.h:133–137,422–427；CUDA 13.1本机cuda_fp4.hpp:246–268,433–437，由R03B主机验证。|E20014:73/130和E80003:41混用low=first。|逻辑数组[1,-3]交给PTX的顺序为dst,src1,src0，得到0xD2；同PTX文本dst,1,-3则0x2D。源数组第0项在低位。|C++头BSD，CUDA SDK例做事实佐证，转述和自写用例。
X11|手写全网格barrier何时反超coop？|gap03_b_grid_sync.tsv 共13点，同一探针的条件；正式get见B账。|E20054原有抽格；复合单轴比较需保留两条cyc/barrier。|296 CTA手写2096.3/coop2428.9=0.863，592 CTA 4003.9/3237.5=1.237。时间比随grid而变。|ATH获准事实。
''')
for key,q,s,b,v,l in extras:candidates[key]=(q,s,b,v,l,'gap03_a_candidates.tsv#'+key)
# New detail only where the original row actually changes a reader answer.
classification={
'A01':'并H01','A02':'并H03','A03':'文档示例；正式额定另有H07','A04':'截断PR自报；无结果表，暂缓','A05':'并P01','A06':'已答；同名不同锁保留限定','A07':'并M01','A08':'并P05原地纠错','A09':'并P08，保留F16/BF16两个实编输入','A10':'并Q01，缺值与重复行','A11':'并Q01，PC/源码行聚合','A12':'并H13','A13':'同条件已答','A14':'比例已答；新增计量见M02','A15':'仅target标识，缺独立规格/测量','A16':'并H02','A17':'并H03，不同软件分母',
'H01':'新具名比较；单图卡以索引到锚','H02':'并H01主表；2080 Ti有独立卡','H03':'分母不同，共用发行图比较页','H04':'增加卷积方向节','H05':'架构标签比较，SKU未给','H06':'分四个具名原表卡及整机语境','H07':'新A100 SXM4 40 GB；另补P100/V100已预留卡','H08':'新卡实机资源与共驻测法','H09':'新A6000实机卡，叠合X01资源表','H10':'具名图对照，16K身份存疑','H11':'T4单有效图；重标题双图暂停独立计样','H12':'新增微测，不写教程源码','H13':'已有额定数值，纠残句和平台/单卡分母；待复读官网','H14':'已答，补真卡导航','H15':'软件默认值/无工况自报；不作规格或实测','H16':'纠错并补两板真实FP64与boost',
'M01':'纠驻留语气、补采集条件','M02':'比例已答；补分子复算','M03':'补端点与拟合','M04':'实测与拒绝分开','M05':'纠缺物理轴','M06':'补计时并与人工MLP题分开','M07':'数字已答；只补grid/独立运行身份','M08':'别名已答；系数并Q12','M09':'纠邻居轴、补波次','M10':'纠40行丢失方向',
'P01':'补独立AB/SF资源','P02':'并P01的手工失败对照','P03':'补真实构造输入','P04':'并P03的host/null差异','P05':'纠错','P06':'补ABI、位宽、版本','P07':'同E补指针对齐与流','P08':'补实际编译及多播地址前提','P09':'五栈承担例95；工具合同交Q05/V04','P10':'补显示与实际跨度','P11':'补有符号/稳定性负例','P12':'已并P03/P04','Q01':'纠比较/聚合','Q02':'补解析层反例','Q03':'既有报告补SDK/CSV差集','Q04':'补网关合同及上下文','Q05':'并P09/V04分别承担实现/工具','Q06':'校准新页，合并R1B bank','Q07':'合并校准页','Q08':'自测新页异常','Q09':'自测新页校准反例','Q10':'自测新页前置门','Q11':'GPU1同卡竞争与B200旧文两窗口分表','Q12':'合并M08及R1B两分母','Q13':'自测新页同元素/不同形状、重复短核',
'V01':'既有样例复核，加卡与report入口','V02':'同V01新增两个配对实例','V03':'厂商图片，具名卡附自算；四图无同一action保证','V04':'既有厂商工具旁证；分区/采样版本条件',
'B01':'新增五形态/pv供数','B02':'新增fresh-write目标数','B03':'并M09','B04':'新增组深与组大小分轴','B05':'增加SF中性对照','B06':'增加FP4/FP8等时验证','B07':'增加映射算例','B08':'并M05','B09':'波次并M09；null grid中位独立','B10':'并M03/04','B11':'并M04','B12':'并Q06','B13':'并Q12/M08','B14':'并Q07','B15':'并M06，合成MLP算例','B16':'主体已答，补生命周期/工作量互链','B17':'两个已答，禁止作新测量','B18':'fence已答；LUT自报暂缓','B19':'架构名已答；纯合成8点不是他卡实测'}
for k in (x[0] for x in extras):classification[k]='新增/限定，详见原源事实和工作单'
assert set(classification)==set(candidates),(set(classification)-set(candidates),set(candidates)-set(classification))
overrides={'A06':[],'A14':[],'M08':['CAL'],'H14':['NAV'],'H15':['NAV'],'X07':['P100','NAV']}
aliases.update(overrides)
def overlay(k):
    if k=='H13':return '基线E20049末段已经给单卡307/153.5与平台375/187.5；原厂实页的再取只升级证据等级。'
    if k=='H16':return '实查V1.04 pp20、39–40与E10005/06。H100 PCIe为114 SM、HBM2e，SXM5为132 SM、HBM3。'
    if k=='H10':return 'X04论文表4的H800 PCIe行是203/77而非图222/79；Table6写H20而非H20Z。'
    if k=='P05':return '4.4.0仅验证坐标归一化；QuACK项目锁4.6.0.dev0，原生MLIR混版未通过。'
    if k=='M01':return '源代码头给SM103a及GPU_PIPE_ENABLE_REDUX_F32=1，检测网格和静态occupancy，实际配套程序权限见程序账。'
    if k in ('B01','B02','B03','B04','B05','B06','B07','B13'):return 'R03A复问相关正式get，完整返回仅留采集临时目录；本账记指纹和数值。'
    if k=='X07':return '原页定位采用gap03_a_new_sources.tsv中PDF实页。'
    return ''
candidate_rows=[[k,classification[k],','.join(aliases.get(k,[])),*candidates[k],overlay(k)] for k in sorted(candidates)]
write('candidates',['input_key','r03_disposition','work_orders','reader_question','source_or_allowed_key','baseline_answer_or_limit','source_value_and_scope','rights','detail_record','r03_override'],candidate_rows)
def pdf(oid):
    return (C/(oid+'.txt')).read_text().split('\f')
# Three-card data from the numbered physical tables in arXiv:2402.00025v2.
w4=[]
for page,text in enumerate(pdf('9786bfe9'),1):
    prev=0
    for m in re.finditer(r'Table ([1-6]): SplitK vs Data Parallel TFLOPS',text):
        ident=int(m.group(1)); part=text[prev:m.start()]; prev=m.end()
        card=['A100 PCIe 40 GB','A100 SXM 80 GB','H100 PCIe 80 GB'][(ident-1)%3]
        for n,k,split,dp in re.findall(r'^\s*(512|1024|2048|4096|8192|16384)\s+(\d+)\s+(\d+\.\d+)\s+(\d+\.\d+)\s*$',part,re.M):
            w4.append([page,ident,card,1 if ident<4 else 16,n,k,split,dp,'W4A16 fused dequant/GEMM','表内显示精度；自身图形和短评不重复计。'])
assert len(w4)==36
write('w4a16',['source_pdf_page','table','device','M','N','K','split_k_TFLOP_s','data_parallel_TFLOP_s','work','window'],w4)
ff=[]
# Same report, independent conditions: table 4 TFLOPS/latency; table 6
# variant speedups; table 7 H200 CuTe DSL; table 9 alternative H200 backend.
def ffrow(table,card,be,d,n,case,fw,bw,fx='',bx='',fms='',bms='',note=''):
    ff.append([table,card,be,'B=1,H=32,BF16 compute',d,n,case,fw,bw,fx,bx,fms,bms,note])
ffrow(4,'H200 SXM','CuTe DSL',512,8192,'self','372/135','227/46',2.75,4.94,11.8,48.4,'E21202同条件的已舍入呈现')
ffrow(4,'H200 SXM','CuTe DSL',512,16384,'self','416/123','235/47',3.39,4.99,42.3,187,'E21202同条件的已舍入呈现')
ffrow(4,'H800 PCIe','Triton',512,8192,'self','203/77','87/34',2.64,2.53,21.7,126.3,'两项FFPA时长由作者从吞吐反推')
ffrow(4,'H20','Triton',512,8192,'self','112/64','92/28',1.77,3.26,39.1,119.3,'名字与H20Z 8K原图分开')
ffrow(5,'L20','Triton',512,8192,'self (BF16 grad buffer)','','',1.65,1.83,'45.4/74.8','192.1/353.2','该行时间为FFPA/SDPA ms')
ffrow(5,'L20','Triton',512,8192,'self (FP32 grad buffer)','','','','1.49','','250.0/373.6','正文p12的两项反向时间')
variants=['Self-attn','Cross (Nq =1024)','Decode (Nq =1)','GQA (Hkv =8)','Causal','Attn mask','Dropout (p=0.1)','Non-aligned']
for i,(name,vals) in enumerate(zip(variants,['2.75 4.94 1.77 3.26 1.65 1.83 1.49','1.81 4.15 1.57 3.34 1.59 1.63 1.21','NA NA 3.31 6.05 1.03 2.20 2.20','2.98 5.18 1.74 3.26 1.65 1.79 1.47','2.64 5.15 1.81 3.15 1.49 2.00 1.55','NA NA 1.62 2.80 1.56 1.93 1.44','NA NA 1.59 3.03 1.55 1.74 1.34','2.59 6.00 1.76 3.40 1.60 1.91 1.54'])):
    a=vals.split()
    for j,c,b in [(0,'H200 SXM','CuTe DSL'),(2,'H20','Triton'),(4,'L20','Triton')]:
        ffrow(6,c,b,512,8192,name,'','',a[j],a[j+1],note=('L20反向BF16缓冲；另FP32缓冲='+a[6] if j==4 else 'NA为表内无数。'))
ffpdf=pdf('b702ada6')
for table,page,be in [(7,14,'CuTe DSL'),(9,16,'Triton (no TMA/WS)')]:
    section=ffpdf[page-1].split('Table '+str(table)+':',1)[1]
    if table==9:section=section.split('4.8 Numerical Accuracy')[0]
    dims,n=512,8192
    for row in section.splitlines():
        md=re.search(r'D=(\d+), N\s*=(\d+)',row)
        if md:dims,n=map(int,md.groups())
        m=re.match(r'^\s*(Self-attn|Cross \(Nq\s*=1024\)|Decode \(Nq\s*=1\)|GQA \(Hkv\s*=8\)|Causal|Non-aligned|Attn mask|Dropout \(p=0.1\))\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)\s*$',row)
        if m:
            case,a,b,f,c,e,g=m.groups()
            ffrow(table,'H200 SXM',be,dims,n,case,a+'/'+b,c+'/'+e,f,g,note='表内绝对吞吐和发布倍数分别保留显示精度。')
assert sum(x[0]==7 for x in ff)==20 and sum(x[0]==9 for x in ff)==8
write('ffpa_report',['source_table','device_as_reported','backend','condition','D','N_label','case','forward_FFPA_over_SDPA_TFLOP_s_pair','backward_FFPA_over_SDPA_TFLOP_s_pair','forward_published_speedup','backward_published_speedup','forward_ms_see_note','backward_ms_see_note','source_scope'],ff)
sourcefacts=lines("""
44e5e17f|p1/p3/p8–9/p18|X01 H09|表内卡名NVIDIA RTX A6000，CC8.6、84 SM、102400 B/SM；4092²例在PDF物理页3（R2索引p4偏一页）。|实验读数与作者引述额定分列。
bd7473e9|p6–7 §VI、图6/7|X03|1.38 GHz测试、112.7 Tensor理论、N8192最高83，单独batched 262144个16²计算得到4 TFLOP/s。|未具名实测形态，V100 SXM2原厂1530 MHz不能回填。
9786bfe9|p3–5表1–6，p7表9|X02|A100 40 GB PCIe是作者明确测试机，自填术语和各表的数字见gap03_a_w4a16.tsv。|论文H100 PCIe表9自填132SM/HBM3，与厂商114/HBM2e冲突。
b702ada6|p10–14 §4.1、表4/5/6/7；p16表9与10|X04 H10 M10|H200 CuTe和无TMA/WS基线、H800、H20、L20分别保留；RTX5090 D512与D320前后向倍数分别2.08/2.49和1.72/2.20。|表4 H800时长由吞吐反推，表6/7 H200 8K non-aligned bwd 6.00/6.05，不能凭近似柱高填图的dtype。
4cfd392b|p15表1、p26叙述、p43表3、p54印页49推理节|H06 H07 X03 X07|K40/M40/P100/V100具体列；早P100最大732 GB/s；P40 nearly 48 INT8 TOPS、P4支持但无量。|不同原文和板型不强合，DGX-1总功率不分摊为TDP。
4c14c369|p36–37表4与脚注1–4|H07|SXM/SXM2/SXM4；P100 720，V100 900，40GB A100 1555 GB/s。A100 Tensor cores/SM为4加脚注2（文本层显示42）；312/624的尾3为sparsity脚注。|可重算理论带宽：1215MHz×2×5120bit÷8=1555.2 GB/s。
876b2fe2|p20表1、p39–40表3|H16 X02|FP64 non-Tensor / Tensor各为SXM5 33.5 / 66.9，PCIe 25.6 / 51.2 TFLOP/s。SXM5/PCIe低精度Tensor boost 1830/1620，FP64 Tensor及普通FP32/64 1980/1755 MHz；114/132 SM分别为PCIe/SXM；HBM带宽行自注Not Finalized。|实看扫描页，早期V1.0 preliminary另注明，已有E10006旧字段须原地更正。
eebcd0b7|p3 Tables I–II, Eq.1；p7平台|H08|RTX2080Ti 68 SM/544TC；两任务(1,1,1.1)的重叠45%，满重叠按本文定义为50%。|与SDK guide四图和CUTLASS各版分开。
38b151f7|p8实验环境|H09 X01|V100 SM70及RTX A6000 SM86。|同内容的558f6f97排版版本不作第二台机器。
""")
oldcontainers={r['blob'][:8]:r for r in read('gap02_a_containers.tsv')}
write('new_sources',['origin_mount','pin','source_path','git_blob','pdf_sha256','source_coordinates','inputs','r03_check','scope'],[[oldcontainers[o]['首个本锁来源'],oldcontainers[o]['pin'],oldcontainers[o]['原件'],oldcontainers[o]['blob'],hashlib.sha256((C/(o+'.pdf')).read_bytes()).hexdigest(),pg,g,n,lim] for o,pg,g,n,lim in sourcefacts])
queries=[]
for f in sorted(C.glob('ath*.json')):
    data=json.loads(f.read_text()); assert data['found']
    queries.append([data['id'],data['kind'],data['confidence'],hashlib.sha256(f.read_bytes()).hexdigest(),str(data.get('citation','')),'正式只读get；原返回留采集区'])
write('tensor_receipts',['allowed_key','kind','grade','response_sha256','official_citation','limit'],queries)
# Assign only content-identical original witnesses across mounts. Distinct revisions
# remain version pointers until the affected field has been inspected at that pin.
A=read('gap02_a_shards.tsv'); B=read('gap02_b_shards.tsv')
def sk(r):return tuple(r[k] for k in ('mount','pin','native_top'))
a={sk(r):r for r in A}; b={sk(r):r for r in B}
assert a.keys()==b.keys()=={sk(r) for r in read('gap01_a_shards.tsv')} and len(a)==742
pinrows=json.loads((C.parent/'gap02_a/pinrows.json').read_text())
mounts=read('gap01_a_mounts.tsv')
assert len(pinrows)==len(set(r['pin'] for r in mounts))==65
evidence=collections.defaultdict(set)
for oid,pg,gs,_,_ in sourcefacts:evidence[oldcontainers[oid]['blob']].update(gs.split())
witnesses=lines("""
e8ecfad7|media/images/cutlass-3.0-gemm-peak-performance.png|H01
e8ecfad7|media/images/cutlass-2.8-gemm-performance.png|H02
e8ecfad7|media/images/cutlass-performance-plot.png|H02
e8ecfad7|media/images/cutlass-3.1-gemm-peak-performance.png|H03
e8ecfad7|media/images/cutlass-3.5.1-gemm-peak-performance.png|H03
e8ecfad7|media/images/cutlass-3.5.1-gemm-peak-performance-fp8.png|H03
e8ecfad7|media/images/cutlass-2.9-implicit-gemm-performance.png|H04
e8ecfad7|media/images/cutlass-3.8-blackwell-gemm-peak-performance.svg|H05
0735c7d4|microbenchmarks/gpu_pipe_microbench.cu|M01 M02
0735c7d4|AI/gpu_pipe_microbench_notes.md|M01 M02
0735c7d4|docs/sm120_ncu_profiling.md|H14
0735c7d4|quack/dsl/cute_tensor_indexing.py|P05
0735c7d4|tests/dsl/test_cute_tensor_indexing.py|P05
3f960c61|bench/README.md|M10
3f960c61|src/ffpa_attn/cli/_bench.py|H10
6f644f9e|assets/flashattn_speedup_t4.jpg|H11
6f644f9e|assets/flashattn_speedup_t4_fwd.jpg|H11
6f644f9e|assets/flashattn_speedup_3090.jpg|H11
1949bde8|chapter_gemm_advanced/index.md|H12
1949bde8|img/scripts/gen_gemm_perf.py|H12
e09aea9a|gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/blackwell-ultra/b300.json|H13
e09aea9a|src/aka/execution/profiling/nvidia/ncu_helpers/source_metrics.py|Q01
e09aea9a|src/aka/execution/profiling/nvidia/ncu_helpers/row_key.py|Q01
e09aea9a|src/aka/evaluation/ncu_profile.py|Q02
e09aea9a|src/aka/execution/skills/atrex-gpu-gateway/reference/collectives.md|Q04
0cb2bc9b|benchmarks/bench_ssu_sweep_sol.py|H15
2777d18f|sources/prs/sglang/PR-3148.md|H15
2777d18f|sources/prs/vllm/PR-29732.md|A04
1933fdd6|docs/examples/01_communicators/01_multiple_devices_single_process/README.md|A03
e8ecfad7|include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl|P01 P02
e8ecfad7|include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp|P01
e8ecfad7|test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_1sm_128x192.cu|P03 P12
e8ecfad7|test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp|P03 P04 P12
e8ecfad7|python/CuTeDSL/cutlass/cute/runtime.py|P06 P07
e8ecfad7|python/CuTeDSL/cutlass/utils/gemm/tensor_utils.py|P06
84d107bf|include/dlpack/dlpack.h|P06
1933fdd6|src/transport/nvls.cc|P08
e8ecfad7|include/cutlass/numeric_conversion.h|X12
e8ecfad7|include/cutlass/array_subbyte.h|X12
e8ecfad7|include/cutlass/kernel_hardware_info.h|P09
e8ecfad7|tools/util/include/cutlass/util/device_dump.h|P10
e8ecfad7|examples/03_visualize_layout/visualize_layout.h|P10
87686768|cub/cub/device/device_radix_sort.cuh|P11
87686768|cub/examples/device/example_device_radix_sort.cu|P11
1690d578|txl_fa_profile.ncu-rep|Q03
9241ae3e|csrc/sm90/decode/dense/traits.h|X05
9241ae3e|csrc/sm90/decode/dense/splitkv_mla.cuh|X05
""")
for f in read('gap02_a_ffpa.tsv'):evidence[list(f.values())[-1]].add('H10')
fix={
('e09aea9a','row_key.py'):'src/aka/execution/profiling/nvidia/ncu_helpers/row_key.py',
}
for pin,path,gs in witnesses:
    rows=next(v for k,v in pinrows.items() if k.startswith(pin))
    hits=[x for x in rows if x[0]==path]
    if not hits:
        hits=[x for x in rows if x[0].endswith('/'+Path(path).name)]
        if len(hits)!=1:raise RuntimeError((pin,path,[x[0] for x in hits]))
    evidence[hits[0][1]].update(gs.split())
shardrows=[]; bypin={}
for pin,items in pinrows.items():
    counts=collections.Counter(); match=collections.defaultdict(list)
    for pth,oid,size in items:
        top=pth.split('/')[0] if '/' in pth else '.'
        counts[top]+=1
        if oid in evidence:match[top].append((pth,oid,evidence[oid]))
    bypin[pin]=(counts,match)
origin={}
for r in mounts:origin.setdefault(r['pin'],r['mount'])
for key,row in a.items():
    mt,pin,top=key; rb=b[key]; count,items=bypin[pin]; assert count[top]==int(row['blobs'])==int(rb['blobs'])
    facts={g for _,_,gs in items[top] for g in gs}
    # R02 B's deep_read_question explicitly names verified questions or says version-only.
    bkeys=set(re.findall(r'\b[PQ]\d{2}\b',rb['deep_read_question']))
    prior_a=set(filter(None,row['verified_fact_keys'].split(',')))
    # Same evidence object stronger than R02's broad media/docs family grouping.
    # Other prior keys are preserved as version/topic cross-checks.
    verified=facts | bkeys
    versions=prior_a-verified
    owners=sorted({task_by_id[t][0] for k in verified for t in aliases.get(k,[])})
    work=sorted({t for k in verified for t in aliases.get(k,[])})
    if verified:dis='已核原件/固定实现；同OID多挂载共用证据，下列工单签收'
    elif rb['deep_read_question']:dis='版本同名或背景：按逐pin版本表限定；无逐版运行'
    elif versions:dis='R02家族关联；未配对同一原件的题只作检索指针'
    elif (int(row['local_hits']) or int(rb['text_blobs_scanned']) and rb['B_triage'].startswith('合格正文有维度命中')):dis='词命中/邻图；无签出实物结论，R06按工况复核'
    else:dis='两次范围扫描未签出独立适用题；原格式与限制保留，R06抽查'
    shardrows.append([*key,row['blobs'],origin[pin],row['read_text'],row['binary_or_container'],row['size_excluded'],rb['text_blobs_scanned'],row['triage'],rb['B_triage'],','.join(sorted(facts)),','.join(sorted(bkeys)),','.join(sorted(versions)),rb['deep_read_question'],dis,','.join('R0'+o for o in owners),','.join(work),' | '.join(pth+'@'+oi[:9]+':'+','.join(sorted(gs)) for pth,oi,gs in items[top]),'R06B复查4A/5A；R06A复查4B/5B。候选须以真源工况另建正式题。'])
assert sum(int(r[3]) for r in shardrows)==187661
write('shards',['mount','pin','native_top','physical_blob_positions','primary_mount_for_pin','R2A_text','R2A_binary','R2A_large','R2B_text','R2A_screen','R2B_screen','fixed_blob_inputs','R2B_verified_implementation','R2A_broad_family_only','R2B_version_or_raw_join','scope_decision','implementation_owners','work_orders','actual_paths_hashes_keys','remaining_review'],shardrows)
links=[]
def dest(spec):
    if spec.startswith('E'):
        e,sep,a=spec.partition('#');return paths[e]+(sep+a if sep else '')
    return spec
def link(fr,to,label,owner='R04A'):
    links.append([dest(fr),dest(to),label,owner])
for key in ['K40','M40','P100','V100','A100S','2080','A6000','A4500','A100P']:
    _,e,t=task_by_id[key]
    link('hardware/nvidia/README.md','E'+e+'#'+t,reserved['E'+e][0])
for card,anchor in [('A40','a40'),('L40','l40'),('A2','a2'),('Titan V（原图TitanV）','titan-v'),('A100，CUTLASS图未记板型','a100-release'),('H100，CUTLASS图未记板型','h100-release'),('H100 SXM5 700 W','h100-sxm5-700w'),('SM100，GPU型号未披露','sm100-at-power')]:
    link('hardware/nvidia/README.md','E21701#'+anchor,card)
link('E10027','E21701#rtx-2080-ti','RTX 2080 Ti的2.2及2.8 cuBLAS对照')
for card,an in [('H800 PCIe','h800-pcie'),('H20Z（8K图题）','h20z'),('Tesla T4','t4')]:
    link('hardware/nvidia/README.md','E21702#'+an,card)
link('hardware/nvidia/README.md','E10024#pascal-inference','Tesla P40 / P4，原厂可确认的历史INT8范围')
link('hardware/nvidia/README.md','E40003#rtx5060-rms-pingpong','RTX 5060 8 GB，原有BF16 RMS热窗')
for e,an in [('E10005','h100-pcie'),('E10003','a100-sxm-80gb'),('E10030','a100-pcie-40gb')]:
    link(e,'E21703#'+an,'本板的12个SplitK/DP工况')
for e,an in [('E10007','h200'),('E10008','h20'),('E10010','l20'),('E10014','rtx-5090')]:
    link(e,'E21702#'+an,'报告中实名'+an+'的attention方向/梯度精度')
for e,other,label in [('E10006','E21701#h100-sxm5-700w','SXM5 700W两组K及版本分母'),('E10004','E10005#hopper-peak-domains','PCIe 114SM, 两种FP64'),('E10004','E10006#compute','SXM5 132SM，两种FP64'),('E10006','E10005#hopper-peak-domains','PCIe对照'),('E10003','E10026#sxm4-40gb','40 GB与80 GB形态'),('E10026','E10030#pcie-40gb','40 GB但主机接口与证据不同'),('E10002','E21008#full-problem','单卡4096³ FP16整核'),('E10009','E21702#h800-pcie','H800 PCIe图/论文；本页为SXM5'),('E10029','E40018#samples','RTX A4500 报告生产版与原action'),('E10025','E10024#tesla-p100','两版额定与八卡系统聚合'),('E10028','E10026#sxm4-40gb','文献A100 40GB（字面SMX4）；卡档为厂规SXM4，分别标证'),('E10001','E20049','HGX与单板、SS/TS分母')]:
    link(e,other,label)
for e,other,label in [('E20003','E20049','SS/TS与P生产者'),('E20049','E20003#operand-supply-by-form','五形态及供P路径'),('E20041','E20027#tma-vs-lsu','共跑窗口和通路区别'),('E20015','E20030#depth-and-group-width','issuer/目标、组深/大小'),('E20002','E20043#carveout-threshold','显式carveout'),('E20002','E20046#requests-in-flight','requests×B/req'),('E20009','E20043#rejected-register-blocks','launch拒绝'),('E20014','E20043#rejected-register-blocks','静态regs'),('E20031','E20014#row-major-quant-writeback','TMEM量化写回sector'),('E20017','E20014#row-major-quant-writeback','寻址推导与独立带宽'),('E20016','E20047#null-launch-series','grid波次与null launch平均的分母'),('E21101','E20001#conditions','QuACK在具名H100与B300的共用采集法'),('E21102','E20001#conditions','H100 REDUX整数与B300 CREDUX浮点'),('E20007','E40017#calibration','FP32按指令与整卡分母'),('E20010','E20007#predicated-lane-rate','IMAD半warp例'),('E20012','E20007#predicated-lane-rate','MUFU.RCP半warp例'),('E20009','E20007#predicated-lane-rate','HFMA2两个元素'),('E20023','E20028#two-cta-lifetime','跨CTA生命周期'),('E21202','E21702#h200','H200方向和报告的其他D/后端')]:
    link(e,other,label,'R04B')
for e,other,label in [('E80003','E20014#nibble-operand-order','FP4x2 PTX两个输入的半字节顺序'),('E60001','E60008#stages','scale存储与barrier事务'),('E60012','E60016#grouped-inputs','真实问题构造、资源不足'),('E70002','E70007#slice-canonicalization','坐标正负例'),('E70013','E70007#slice-canonicalization','QuACK具体getter/setter'),('E60003','E60002#legacy-capacity-and-print','显示空槽与fragment'),('E80003','E80004#multimem-code-and-address','多播VA和目标守卫'),('E90001','E80004#multimem-code-and-address','同一源的FP16/BF16实编'),('E50015','E80004#multimem-code-and-address','整组multicast VA配置'),('E50012','E40006#green-context-normalization','green context测量归属'),('E40007','E40006#native-method-source-metrics','同一PC重复计数'),('E40007','E40018#samples','Sobel原报告生产者'),('E40004','E40017#calibration','2026.1校准实例'),('E40017','E40019#workload-preconditions','GPU1与GPU2窗口'),('E40019','E40009','CycleScope 2026.1.1.0的不同原表'),('E40018','E10029#reported-device','本报告设备可见资源')]:
    link(e,other,label,'R05A' if e.startswith(('E5','E6','E7','E8','E9')) else 'R05B')
for e in reserved:
    path=Path(paths[e]); owner='R04A' if e.startswith(('E1','E2')) else 'R05B'
    link(str(path.parent/'README.md'),e,reserved[e][0],owner)
    for f in byfile[paths[e]]:link(str(path.parent/'README.md'),str(path.parent/f),'同号可点击数据表',owner)
    for sub in path.parents:
        if sub==Path('.'):continue
        link(str(sub.parent/'README.md'),str(sub/'README.md'),'列出直接子层及新读者问题',owner)
for row in taskrows:
    t,ow,k,primary,st,keys,data,ans=row
    if data:
        p=Path(primary.split('#')[0]);link(primary,str(p.parent/data),'正文导入可离线复算的字段、表头和文件',ow)
        link(str(p.parent/'README.md'),str(p.parent/data),'目录列出同号数据表',ow)
for e,tail in [('E21701','E21701-release-baselines.tsv'),('E21702','E21702-report-conditions.tsv')]:
    link(e,str(Path(paths[e]).parent/tail),'主文链接第二组定义不同的实验表')
link('examples/instructions/README.md','examples/instructions/LICENSE-quack.txt','Apache-2.0原项目许可与适用源文件','R04B')
link('E20001#conditions','examples/instructions/quack_gpu_pipe_microbench.cu','原作者Apache-2.0采集程序，适用SM103a，命令与计数说明','R04B')
link('examples/instructions/README.md','examples/instructions/quack_gpu_pipe_microbench.cu','QuACK冲突自由shared与CREDUX工况','R04B')
write('crosslinks',['from_path_anchor','to_path_anchor','link_text_or_meaning','write_owner'],dict.fromkeys(tuple(r) for r in links))
schema={}
def columns(group,fields,source):
    for t in group.split():schema[t]=(fields,source)
columns('K40 M40 P100 V100 A100S','设备/形态，GPU芯片，单位每SM/每卡，Boost、显存/位宽/速率，执行单元或NA，dense/稀疏脚注，版本/页；DGX单独表头','gap02_a_specs.tsv；V100另gap03_a_new_sources.tsv:bd7473e9')
columns('2080','部署、SM/TC/寄存器/线程/SM、stream任务A/B、单项归一时长、共跑总时长、重叠定义、驱动/CUDA','H08，原论文Tables I/II')
columns('A6000','CUDA可见资源/单位，模式/版本；算法/FP32 GFLOP/s/cuBLAS比例；调参配置/对应卡/近似值','X01、H09')
columns('A4500','报告卡名，CC，SM，L2、总可见memory B、位宽、opt-in shared；报告生产版 vs 导入版','V01/V02，六样例Session')
columns('A100P W4','表号，板型，M/N/K，SplitK TFLOP/s，data-parallel TFLOP/s；另按论文环境与厂商规格分类','gap03_a_w4a16.tsv；表9冲突见X02')
columns('CUT','设备/版型，CUTLASS/CUDA、M/N/K或layer，精度、布局、beta/方向，分母及单位，比值/近似、无柱状态','gap02_a_gemm_graph.tsv；gap03_a_release_graphs.tsv')
columns('ATT H200','设备原图题/文件身份，B/H、D、Nq/Nkv、dtype或聚合，方向、后端，SDPA/FFPA ms与TFLOP/s，ratio，精度梯度缓冲与证据等级','gap02_a_ffpa.tsv，gap03_a_ffpa_report.tsv，gap02_a_h200_direction.tsv')
columns('B200','卡、M/N/K、dtype、固定时钟条件、迭代、实现、原毫秒、sweep/图数据/教学小例','H12')
columns('H100','板型、目标执行单元、输入及累加、non-Tensor或Tensor、单位、boost、dense/结构稀疏、表页脚注','gap02_a_specs.tsv；gap03_a_new_sources.tsv:876b2fe2')
columns('HGX','平台/单GPU、HGX/DGX/GB300、精度与稀疏、原显值、换算链、原单位及版本/主语','H13、E20049、G1')
columns('NAV','具名卡/原名、板型、含实物的E#card、读者能答的问题或未具名边界','gap03_a_crosslinks.tsv')
columns('QUA','设备/目标，操作、grid/CTA、warps/NITER/STEPS、动态申请/足迹、max CTA cycles、独立读写/归约各自分子、observed/max或/sum','M01/M02；gap03_a_programs.tsv')
columns('BFF FADD REG PRED','指令、GPU、chain/ILP、warp/掩码/谓词、目标units及cycles、斜率/端点、op与elem/周期/SM、有效lane、寄存器/启动拒绝','gap02_a_compute.tsv、gap03_b_predication.tsv')
columns('L1','显式carveout%、最后<165 cyc/load的工作集、转折范围、模型shared、单位','gap02_a_carveout.tsv')
columns('CP','grid/threads、tiles/CTA、stages、tile B、路径、实际moved B、ms、GB/s、占用、LDGSTS计数','gap02_a_loads.tsv')
columns('MLP','目标B（B/s）、L（s）、有效S（B/request）、ceil(BL/S)、限制条件；人工输入标签','M06/B15')
columns('CLK','GPU、grid、duty、时点/稳态、f_eff/SMI、功耗温度、重复run与污染gate','gap02_a_thermal.tsv')
columns('WARP TARGET','issuer、victim集合或目标数、scheduler、是否fresh-write/等待、实测cycles或比值、已观测与作者机制推断','B02/B03、M09、R03B')
columns('WAVE GRID NULL GBAR','GPU、grid/有效驻留、波数、工作分布、capture、wall/median/span/slot idle/波损；null N与grid统计；coop/手写cyc/barrier各自独立表头','M09/B09；gap03_b_grid.tsv、gap03_b_grid_sync.tsv')
columns('SRC SF GROUP PATH TMEM','GPU/操作数路径/kind/shape、issuer、SMEM B/MMA、group N与深度D、poll或等待、cycles/MMA或/组、active/neutral、ILP和带宽；用对应子表不用共同单位','gap01_b_questions.md B01/B04–06；gap03_b.md R4B及正式get指纹')
columns('TMREG NIB','TMEM warp/lane、step/reg→行/列、存储宽/行距/sector；逻辑元素顺序、PTX有序参数、低/高nibble、成品字节','B07、X12；gap03_b.md')
columns('CLUS','操作、发起CTA/参与CTA、释放协议、退出判据、2CTA分N/全N、独立时间窗','R1B B16')
columns('STAGE GRP','版本/例/typedef，tile/cluster/VS，AB/SF单级与余量、barrier期望B；testbed与示例的host shape和实际M/N/K另表','gap02_b_programming.md P01–04,P12')
columns('SLICE DL','版本、输入shape/dtype/packet、slice/ellipsis/stride/offset或指针对齐、规范化输出/异常、是否执行GPU','P05–P07/A08')
columns('MC','目标/ptxas、输入操作数类型、寄存器宽、屏障/order、SASS与相对PC、普通/multicast VA、汇编成功/拒绝、运行状态','P08/A09')
columns('GREEN GPROF','GPU CC、工具/驱动、申请/实际粒度、整卡/分区SM、stream、计数归属范围、共享非独占单元','P09/Q05/V04')
columns('PRINT CUB DENSE','版本、具体输入、布局/工作负载、实际路径/输出、负例与适用范围；dense另列WG、线程、TMA槽段、输出半幅','P10/P11/X05，R03B')
columns('DUP HREP RANK B2W','输入/报告生产/导入版本、process/launch/range/action、section、raw metric/suffix/单位、重复/缺值、输出面或采样窗','Q01–04、Q11；gap03_b_report_actions.tsv')
columns('CAL SELF','GPU ordinal、精确或minor版本、case/geometry、核指令、输入及工作量、event或NCU窗、分子/分母/单位、有效前提、原始值或NA','Q06–13；gap02_b_profiles.tsv，gap03_b_report_actions.tsv')
columns('SDK MEMFIG','设备名、报告或单图、producer vs导入版、action/未知、工作负载/图表、计数/指标名、分母/单位、归属是否可比','V01–V03、gap02_b_sdk_samples.tsv')
assert schema.keys()==task_by_id.keys(),set(task_by_id)-schema.keys()
write('table_contracts',['work_order','fields_when_applicable','evidence_to_transfer'],[[i,*schema[i]] for i in task_by_id])
import gzip
oldfile=D.parent/'gpu_wiki_supervisor_20261203/r18_fix_a_ath_union.tsv.gz'
hist={r['uid'] for r in csv.DictReader(gzip.open(oldfile,'rt'),delimiter='\t')}
for f in ('gap01_b_new_ids.tsv','gap03_b_new_ids.tsv'):
    with (D/f).open() as src:hist.update(row[0] for row in list(csv.reader(src,delimiter='\t'))[1:])
uids=set()
def identities(o):
    if isinstance(o,dict):
        for k,v in o.items():
            if k in ('id','uid') and isinstance(v,str) and ':' in v:uids.add(v)
            elif k!='query':identities(v)
    elif isinstance(o,list):
        for v in o:identities(v)
int8receipts=[]
for f in sorted(C.glob('*.json')):
    j=json.loads(f.read_text());identities(j)
    if f.stem.startswith(('int8','legacy_int8')):
        int8receipts.append([f.stem,j.get('id') or j.get('query'),j.get('count',int(j.get('found',False))),j.get('mode') or j.get('confidence'),hashlib.sha256(f.read_bytes()).hexdigest()])
write('int8_receipts',['source','search_or_allowed_key','returned','level','response_sha256'],int8receipts)
assert not (uids-hist) and len(hist)==4930
assert len({r[3] for r in taskrows})==len(taskrows)
assert len({v[0] for v in candidate_rows})==103
assert all(k in candidates for row in taskrows for k in row[5].split())
assert all(set(z.split(','))<=set(task_by_id) for *_,z, in [[r[2]] for r in candidate_rows] if z)
def counts(rows,i):return dict(sorted(collections.Counter(r[i] for r in rows).items()))
graph=read('gap02_a_gemm_graph.tsv');g2=read('gap03_a_release_graphs.tsv')
assert sum(bool(v['相对读数']) for v in graph)==213
metrics=dict(baseline_git='dd4836f7c2b2cbf8d8acac29bbccc5dff78292f2',existing_E=len(base),planned_E=list(reserved),input_groups=len(candidates),input_by_series=dict(collections.Counter(k[0] for k in candidates)),work_orders=len(taskrows),work_owner=counts(taskrows,1),physical_shards=len(shardrows),shard_dispositions=counts(shardrows,15),physical_blob_positions=sum(int(r[3]) for r in shardrows),mounts=len(mounts),unique_pins=len(pinrows),historical_pdfs_reread=len(sourcefacts),r03a_uid_returned=len(uids),additional_to_r1_and_r3b=len(uids-hist),identified_ath_union=len(hist),unidentified_ath=6219-len(hist),release_layout_slots=len(graph),release_layout_readable=213,release_layout_no_bar=19,other_release_slots=len(g2),other_release_readable=sum(bool(x['approx_read']) for x in g2),w4a16_shape_pairs=len(w4),ffpa_report_rows=len(ff),navigation_writes=len(set(map(tuple,links))),already_or_hold_only=[r[0] for r in candidate_rows if not r[2]],example_static_compile='nvcc 13.1.115, GCC 13, sm_103a; CREDUX.MAX.F32/LDS.128/STS.128; device not run')
(D/'gap03_a_result.json').write_text(json.dumps(metrics,ensure_ascii=False,indent=2)+'\n')
