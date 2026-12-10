from r15_a_common import *
from r10_a_common import ROOT as LOCK
from functools import lru_cache
import subprocess
@lru_cache(maxsize=None)
def source(repo,blob):
    return subprocess.check_output(['git','-C',str(LOCK/repo),'cat-file','blob',blob]).decode('utf8',errors='replace').splitlines()
ww={r['row_id']:(r,RAW[r['row_id']]) for r in REC if r['formal_anchor'].startswith(('programming/','profile/')) and r['source_line'].startswith('r10_a_secondary')}
wanted={x['source_coordinate'].rsplit(':',1)[0] for r,x in ww.values()}
files={}
for f in tab('r11_a_source_files.tsv.gz'):
    at=f['rev']+':'+f['repo']+'/'+f['path']
    if at in wanted:files[at]=f
rows=[]
for rid,(r,x) in ww.items():
    at,number=x['source_coordinate'].rsplit(':',1);f=files[at];num=int(number);ss=source(f['repo'],f['blob']);line=ss[num-1].strip()
    rows.append((rid,r['formal_anchor'],f['repo'],f['path'],f['rev'],f['blob'],num,f['license'],line))
raw=[dict(zip('id planned repo path rev blob line rights source'.split(),z)) for z in rows]
# Interpret each distinct source statement in its original project; recurring matches inherit
# that statement only if the original source role and its context agree.
bytext={}
for q in raw:bytext.setdefault(q['source'],q['id'])
explain={
'CONST-7':'H100 的层级归约示例把 peak_bandwidth_TBps=3.35 传给带宽上界估算，分母为该工作负载的模型输入。',
'CONST-58':'局部声明把 num_sms、tc_util 初始化为 0；SM 数需要后续查询或赋值。',
'CONST-87':'QK 点积中每四个 lane 作一组 reduce max。4 是算法子组宽度。',
'CONST-88':'softmax 求和沿每四个 lane 的子组做归约；用组宽计算交叉 lane 的交换步数。',
'CONST-145':'TiledCopy、BlockM、BlockK 的模板把 WARP_SIZE 的缺省值设为 32。',
'CONST-146':'该特化可由调用者显式给 WARP_SIZE，省略时取 32。',
'CONST-147':'此 kernel 采用 block(32,4)。K 为 32 的整数倍时每次内迭可整段覆盖，否则按 NUM_WARPS 循环补齐。',
'CONST-148':'ROW_PER_WARP=2 且 K_WARP_SIZE=16，一 warp 的前后两组 16 个 lane 分别处理一行。',
'CONST-149':'K_WARP_SIZE=16 时分成两组求和，各组的 k==0 lane 写回。',
'CONST-150':'Q×Kᵀ 的 warp max 使用 4-lane 子组，操作的归约宽度是 4。',
'CONST-151':'该 warp sum 用与 max 同样的 4-lane 子组。',
'CONST-259':'调用者保留正数 sm_count；传入零或负数时此处回退为 148。',
'CONST-264':'cluster 容量例使用 max_sm_per_gpc=20、cluster_size=8、sm_count=148 三个假设来说明按 GPC 放置。',
'CONST-268':'内核列表生成器以 sm_count=16 枚举不足半波的 stream-K／单独 reduction 情形。',
'CONST-270':'fake mode 返回 132；正常运行通过 torch.cuda.get_device_properties(device).multi_processor_count 查询当前设备。',
'CONST-273':'num_sms 的局部初值为零。决定实际并发数需要查看随后设备查询或调用者回填。',
'CONST-280':'仅在 sm_count<=0 的分支回退到 188。此常量用于该工作路径的调度。',
'CONST-282':'barrier 初始化的第一个参与参数依 isHeadPadded 选择 warp_size 或 1，另一参数为 nbMathWarps×warp_size。',
'CONST-299':'kLOG2_WARP_SIZE=5 是 32-lane 分组的二进制位数。',
'CONST-306':'num_blocks_per_sm、num_sms 和 dev_id 在此处均初始化为零；运行值需要接下来的查询。',
'CONST-652':'这条 traits 赋值将当前 warp_size 配成 32。',
'CONST-676':'单节点为网络发送分配 0 个线程；跨节点已注册网络缓冲使用 1 个 warp，其余用 6 个 warp。',
'CONST-677':'MaxSend>0 且 nthreads 达到 NCCL_SIMPLE_EXTRA_GROUP_IF_NTHREADS_GE 时，nworkers 扣除一个 warp。',
'CONST-678':'单节点为网络接收分配 0 个线程；跨节点按 netRegUsed 选择 1 或 6 个 warp。',
'CONST-679':'函数缺省分片起点 sm_id=0、分片数 num_sms=1，另有 offset=0。',
'CONST-681':'调用可覆盖参数 sm_id 和 num_sms，省略时分别为 0 和 1。',
'CONST-682':'该实例在编译期固定 num_sms=1，反映这里的工作分片数。',
'HIT-6':'AMD 计数 TCP_TOTAL_READ 是所引资料的 L1 cache read 计数，用来调查缓存访问。',
'HIT-7':'AMD 计数 TCP_TCC_MISS 用于观察通往 L2 的 miss；解释前核具体 GPU 与计数范围。',
'HIT-10':'测试先访问 256 MB 数据刷 L2；比较测量时应复现这个预处理工作集。',
'HIT-15':'作者按 512 个元素及四类原生指令的倒吞吐 1/64、1/64、1/16、1/256 相加，估得约 50 cycles。该式是吞吐下界估算。',
'HIT-123':'该实例将静态 shared 分配控制在 48 KB 以下。',
'HIT-124':'128×128 tile、MMA 4×2 与 warp 2×4 (32,64) 的实现请求 98,304 B 动态共享内存。',
'HIT-125':'256×256 tile、MMA 4×4 与 warp 4×4 (64,64,16) 的实现请求 98,304 B 动态共享内存。',
'HIT-126':'256×128 tile、warp 4×4 的配置申请 98,304 B 动态共享内存。',
'HIT-127':'此教学估算以每 SM 65,536 个 32-bit 寄存器计算 256 KiB。',
'HIT-128':'此教程按 Hopper 共享内存/L1 的 carveout 解释约 228 KB 的每 SM 资源预算。',
'HIT-129':'教程给出的 L2 模型为跨 SM 共享的 50 MB、约 12 TB/s；该文件未给同窗实测。',
'HIT-130':'教程的 L1/SMEM 对照假设约 19 TB/s、约 228 KB/SM，用于分析层级带宽。',
'HIT-131':'s_a[BM][BK] 与 s_b[BK][BN] 各以 float 分配；单个 32×32 float tile 需要 4 KiB。总量应加上两数组。',
'HIT-155':'128×128 的该配置需要动态共享内存 98,304 B (96 KiB)。',
'HIT-256':'BV=64、occupancy 目标为 1、预算 228 KB 时，源实现预定 pipeline stage 分配。',
'HIT-257':'该实现按 occupancy 目标 1 给共享存储留约 228 KB。',
'HIT-258':'以 persistent 执行时模型共享用量约 192 KB，非 persistent 配置约 120 KB。',
'HIT-259':'启用 TMA store 的 epilogue 将数据分为 8 KB 块，按这一块的字节数估算每个 stage 的 buffer。',
'HIT-262':'1SM cluster MMA mainloop 可与 direct-store 的 no-smem epilogue 配对。',
'HIT-263':'2SM cluster MMA mainloop 的这里也支持 direct-store 的 no-smem epilogue。',
'HIT-264':'此 Blackwell 样例展示两个 SM 协同的张量计算模式。',
'HIT-265':'样例将 TMEM 组织表为 128 lanes×512 columns×4 B，即 256 KiB。',
'HIT-266':'主循环先用 multicasted TMA.2SM 将 A 和 B 从 global 搬入共享内存。',
'HIT-272':'SM100 例申请最大共享内存，源注释估为约 232 KB；实际函数仍需用设备资源配置核准。',
'HIT-273':'这些 SM100 集合式 kernel 将 barrier 放进 shared memory 的低 8 KiB，布局时为它保留这段地址。',
'HIT-278':'CUTLASS KernelScheduleAuto 按 MMA tile、dtype 与 layout 选择 mxf8f6f4、mxf4 或 nvf4mxf4，以及 1/2 SM 的 tcgen05.mma(.sp)。',
'HIT-279':'CUTLASS 例用 16816 Tensor Core 类型筛选 Ampere 卷积 kernel。',
'HIT-280':'fprop 筛选例另要求 FP16 输入、FP32 累加和 Ampere 16816。',
'HIT-291':'SM86/89 的这条 99 KB 路径关闭 dropout，V 驻寄存器，且关闭双缓冲。',
'HIT-292':'SM86/89 的源注释将 causal 的 64×64 与 non-causal 的 128×32 区分；后者耗 48 KB，可让 2 CTA/SM 驻留。',
'HIT-293':'A100 上该分支选择 128×64、128 KB shared 的 tile。',
'HIT-295':'该模块复用 SM80 算法时把 163 KB 预算收紧至 99 KB。',
'HIT-296':'此处在 SM120 上沿用 SM80 逻辑，以 99 KB 的 shared 预算选择可用配置。',
'HIT-297':'hd_padded=16 推出 52 stages 会超过 227 KB；实现按每 stage 的 KV 大小与余量取商，并把 stage 数截到 32。hd_padded≥32 时源注释给至多 26。',
'HIT-300':'SM120 的 tile 表按 99 KB SMEM 配置选择。',
'HIT-301':'SM120 此路径使用 SM80 MMA，按 99 KB SMEM、128 threads（四 warp）布置。',
'HIT-302':'hdim=128、80×128 时对齐可把 shared 总量从 227 推至 228 KB。实现沿用 non-GQA epilogue 的对齐以避免多占空间。',
'HIT-303':'源注释将 shared 总用量由 227 到 228 KB 的变化与该 launch 的 invalid argument 联系。',
'HIT-309':'测试池远大于所估 SM120 L2（约 96 MB），随机 top-k 索引用于产生 DRAM 工作集。',
'HIT-312':'gated-delta-net 的固定布局预算合计 225.5 KB；其中 Q 槽为 32,768 B、1 stage。',
'HIT-313':'D≤64 这一支以 KV_BUF=3 估 16+96+96≈208 KB，以约 228 KB 作本实现上限。',
'HIT-314':'D=128 这一支用 KV_BUF=2，32+64+64≈160 KB。',
'HIT-315':'D=192 时三个 48 KB 区段合计约 144 KB。',
'HIT-316':'D=256 时三个 64 KB 区段合计约 192 KB。',
'HIT-317':'该 dtype 支的 D≤64 取 KV_BUF=4，四区段 8+64+64+16≈152 KB。',
'HIT-318':'同一支 D≤128 取 KV_BUF=2，16+64+64+32≈176 KB。',
'HIT-319':'KV_BUF=2 的该基础布局为 32+64+64+32≈192 KB。',
'HIT-321':'Hopper 路径若取 kv_step=128 会需 256 KB，超过该实现采用的 228 KB/SM 预算。',
'HIT-331':'固定分配 32 行，约多用 2 KB shared，避免 D=64、V_TILE=16 的越界；读写仍依据有效行数。',
'HIT-332':'此处保留 ties 时的稳定 behavior；强制额外 tie-break 约需 128 KB/block。',
'HIT-333':'head_dim=512 单个或 ragged kernel 的 K/V tiles 要在 99 KB SKU 上放下，实现有条件共享 K/V 布局。',
'HIT-334':'99 KB shared 且 NUM_WARPS_KV=2 时也让 FP8 使用这条布局。',
'HIT-336':'SG 的编译期断言要求 TOTAL≤101,376 B（99 KiB/block）。',
'HIT-337':'MG 的编译期断言同样要求 TOTAL≤101,376 B。',
'HIT-338':'此布局允许多个 CTA 为 SM100 的 2SM MMA 共享相应的操作数布局。',
'HIT-339':'当 NPREDICTED≤ATOM_ROWS 时，行 tile 模式可省至多 2 KB shared；多出的输出行在写 global 时屏蔽。',
'HIT-340':'另一行 tile 优化用 stride 0 复用首行，可省至多 1 KB，NPREDICTED>ATOM_ROWS 时无该收益。',
'HIT-341':'K_BIG 处按 warp 切 B，降低每次 replay 的 shared 读取 18→12 KB（约 33%），并允许 D_PER_CTA<64。',
'HIT-396':'PTX 的 redux.sync.* 同时涵盖会降成 REDUX 与 CREDUX 的形式；看操作类型和实际目标。',
'HIT-397':'SM90 的整数 AND/OR/XOR/SUM/MIN/MAX 对应 REDUX 类。',
'HIT-398':'作者将 SM100+ 的 min/max 集合式归约与 CREDUX 对应；浮点形态另受架构目标约束。',
'HIT-399':'使用 --redux-op 选择操作；别名只能指示测量意图，还要核实际 SASS。',
'HIT-400':'C++ 入口的整数和选择 --single --redux 4 --redux-op sum_s32。',
'HIT-401':'Python 驱动的整数和选择 --no-suite --redux --redux-op sum_s32。',
'HIT-402':'同一个 --cred 在 H100/SM90 降为 REDUX.MAX.S32。',
'HIT-403':'SM100+ 的整数 max/min 可降成 CREDUX；浮点对应指令依赖 family/specific 目标。',
'HIT-404':'B300 的通用 -arch=native 可选成 sm_103，该目标被 ptxas 拒浮点 CREDUX。',
'HIT-405':'该构建的准确失败条件是 .target sm_103 上的 redux.f32。',
'HIT-406':'本记录识别 CREDUX.MAX.F32，保存 MAX 操作与 F32 类型。',
'HIT-407':'本例的绝对值最大归约拼作 CREDUX.MAXABS.F32。',
'HIT-408':'本例的最小值归约拼作 CREDUX.MIN.F32。',
'HIT-409':'本例的绝对值最小归约拼作 CREDUX.MINABS.F32。',
'HIT-410':'CUDA 的浮点 CREDUX 样例所标目标为 B300/SM103a。',
'HIT-411':'调用测试时以 --single --smem none --cred-f32 4 选独立的四链浮点归约。',
'HIT-412':'该命令的附加条件为 rep=1、warmup=0、每 block 另预留 1 KiB shared。',
'HIT-413':'先在生成的 PTX 中计数精确 redux.sync.max.f32。',
'HIT-414':'再反汇编同一对象并计数 CREDUX.MAX.F32，验证后端指令是否出现。',
'HIT-445':'SM12x 宽度≥32 的分支对 16K/32K/64K/128K 元素分别选 cluster 1/2/4/8，以满足 99 KB 预算。',
'HIT-446':'SM12x 的 residual 配置对 FP32 采用更保守的 cluster 阈值以控制共享存储。',
'HIT-447':'Blackwell、FP32 且 N≥64K 时，4 个 SMEM stage 将双倍于 2 个 stage 的缓冲推过 227 KB；此 autotune 只尝试 2、3。',
'HIT-449':'FP32 backward 需两份共享张量，因此 SM12x 的 99 KB 路径收紧 cluster 门槛。',
'HIT-493':'发行记录的修复针对超过 48 KB 的动态共享申请，需显式为函数 opt in。',
'HIT-524':'d_chunk=256 使每个 stage 字节数加倍，A 的 stages 从 3 改成 2，以把 shared 预算控制在 228 KB 内。',
'HIT-526':'该分支先用 128 KiB 最小 shared 容量筛出可把 chunk 加宽的设备，举 A100 约 164 KB、server Blackwell/Hopper 约 228 KB 为例。',
'HIT-527':'该工作负载在约 100 KB/SM 的架构上扩大 chunk 会占据更多 shared、降低驻留；作者比较了 D=640 的 L20。',
'HIT-528':'部署选保守 chunk 的 SM89/86/120/121 与可加宽的 SM90/100/103/110 分开；L20 backward 的较宽选择在作者微测约慢 45%。',
'HIT-568':'该实现构建时限制静态 shared memory/block≤48 KB。',
'HIT-571':'在此路径超过可移植的 48 kB shared 需要开启 opt-in。',
'HIT-572':'NCCL Inspector 的 P2P Recv 图按接收方向展示 bus 带宽和执行时间，区分 NVLink-only 和多节点。',
'HIT-573':'NCCL Inspector 的 P2P Send 图按发送方向展示 bus 带宽和执行时间，区分 NVLink-only 和多节点。'}
from r13_b_routes import blocked
fragments=defaultdict(list);account=[];duplicates=defaultdict(set);locpages=defaultdict(list)
for z in raw:
    txt=z['source'];master=bytext[txt];r,x=ww[z['id']];orig=z['planned'];pg,frag=orig.split('#');f=files[x['source_coordinate'].rsplit(':',1)[0]]
    why=blocked(z['repo'],z['path'],z['rights'],f['R11_disposition'])
    if master=='CONST-152':why='同段明示 triton_fused_softmax.py 的工具输出；不将该执行位置写为指定栈的程序条件。'
    if why:
        account.append([z['id'],orig,'','排除 · '+why,z['blob'],z['line'],z['rights']]);continue
    if master in explain:human=explain[master]
    elif re.search(r'(?:warp_size|WARP_SIZE|kWARP_SIZE)\s*=\s*32',txt,re.I):
        human='此类或函数的实现选择 32 lanes 作为一组，相关索引、归约或数据搬运按该组宽计算。'
    elif re.match(r'(l1tex__|sm__|smsp__)',txt):
        metric=txt.split()[0];suffix=metric.split('bank_conflicts_pipe_lsu')[-1];unit={'sm':'每 SM','smsp':'每 SMSP','l1tex':'L1TEX'}[metric.split('__')[0]]
        what={'':'LSU 总计','_cmd_read':'LSU 读命令','_cmd_write':'LSU 写命令','_mem_global':'global 路径','_mem_global_op_atom':'global 原子操作','_mem_global_op_ld':'global load','_mem_global_op_red':'global reduction','_mem_global_op_st':'global store','_mem_shared':'shared 路径','_mem_shared_op_atom':'shared atomics','_mem_shared_op_ld':'shared load','_mem_shared_op_ldgsts':'LDGSTS 共享目的访问','_mem_shared_op_st':'shared store','_mem_shared_op_ldgsts_cache_access':'LDGSTS 的 cache-access 变体','_mem_shared_op_ldgsts_cache_bypass':'LDGSTS 的 cache-bypass 变体','_mem_shared_op_ldsm':'矩阵 shared load (LDSM)'}[suffix]
        human=metric+' 是所引指标名称表中 '+unit+' 口径的 '+what+' bank-conflict 计数。需在实际报告确认该原键与后缀可用。'
    else:raise ValueError((master,txt))
    if master in ('CONST-259','CONST-270','CONST-280','CONST-273','CONST-58','CONST-306'):
        st='分支或运行时参数'
    elif txt.lstrip().startswith(('//','#','*','-')) or Path(z['path']).suffix.lower() in ('.md','.rst'):st='作者对该实现的说明'
    else:st='固定源中的构建或调用条件'
    key=(pg,frag,human,st)
    loc=z['rev']+':'+z['repo']+'/'+z['path']+':'+z['line']
    ref=cite(loc);short=Path(z['path']).name+':'+z['line']
    duplicates[key].add((ref,z['rev'][:8],short))
    a=pg+'#impl-'+uid('|'.join(key))
    account.append([z['id'],orig,a,st,z['blob'],z['line'],z['rights']])
for (pg,f,text,st),refs in duplicates.items():
    a='impl-'+uid('|'.join((pg,f,text,st)));rs=sorted(refs,key=lambda p:p[2]);ref=' · '.join(w[0] for w in rs)
    fragments[pg,f].append('| <a id="'+a+'"></a>'+md(text)+' | '+st+' | '+ref+' |')
# Independently assembled old syntax assertions, one complete concrete statement at a time.
stat=groupby(tab('r12_a_h1_syntax.tsv'),lambda z:z['record']);lim={x['key']:x for x in tab('r12_a_h1_limits.tsv')}
for r in REC:
    if r['row_id'] not in stat or not r['formal_anchor'].startswith(('programming/','profile/')):continue
    rid=r['row_id'];x=RAW[rid];orig=r['formal_anchor'];pg,f=orig.split('#');a='spelling-'+uid(rid);v=lim[rid]
    obs=[]
    for z in stat[rid]:
        obs.append(code(z['complete_tested_statement'])+' · '+md(z['target']+' rc='+z['ptxas_rc']+' '+z['diagnostic']))
    fragments[pg,f].append('| <a id="'+a+'"></a>'+md(v['historical_spelling'])+' | '+md(v['use'])+' | '+'<br>'.join(obs)+'<br>'+cite(x['source_coordinate'])+' |')
    account.append([rid,orig,pg+'#'+a,'历史拼法与独立汇编',v['sha256'],'',x['rights']])
# Fragment files carry the full destination path. B decides how to append them to its mutable tree.
DRAFT=D/'r15_a_cross_sections'
for (pg,f),rr in fragments.items():
    fpath=DRAFT/(pg+'--'+f+'.fragment');fpath.parent.mkdir(parents=True,exist_ok=True)
    header='## '+{'resources':'具体实现怎样处理资源预算','geometry':'几个 lane、warp 或 CTA 共同工作','metrics':'哪些原键区分读、写与 shared 冲突','other-tools':'其他采样器如何命名端点和缓存事件','operands':'固定历史拼法与已实编的操作数','opcode-model':'源码如何区分操作形态与实际指令','same-cubin':'源操作、编译目标与静态编码如何对应'}.get(f,'固定实现如何使用 '+f)+'\n\n'
    fpath.write_text(header+'按实际源文件核对调用条件。归约子组、库内部缺省 SM 数、工作负载资源估算与真实设备查询分别使用。工程注释和源码分支各保留自身证据层。\n\n| 条件和事实 | 证据类型或适用范围 | 固定修订的出处或编译结果 |\n|---|---|---|\n'+'\n'.join(rr)+'\n')
out('r15_a_cross_published.tsv','id R13_anchor primary disposition source_blob_or_sha line rights',account)
print('B 对接',len(account),'独立正文行',sum(map(len,fragments.values())),'分段',len(fragments),'排除',sum(not x[2] for x in account))
