from pathlib import Path
import re,csv,os
P=Path.home()/'gpu_wiki_portable_work_20261204/gpu_wiki'
def pg(n):return next(P.rglob('E'+str(n)+'-*.md'))
def ref(n,to,label,ank=''):
    return '['+label+']('+os.path.relpath(pg(to),pg(n).parent)+(('#'+ank) if ank else '')+')'
def body(n,prefix,text):
    p=pg(n);ls=p.read_text().splitlines();i,=[i for i,l in enumerate(ls) if l.startswith(prefix)];ls[i]=text;p.write_text('\n'.join(ls)+'\n')
def replace(n,old,new):
    p=pg(n);s=p.read_text();assert old in s,(n,old);p.write_text(s.replace(old,new))
def tail(n,starts,end):
    p=pg(n);ls=p.read_text().splitlines();i,=[i for i,l in enumerate(ls) if l.startswith(starts)];s=ls[i];assert '。' in s;ls[i]=s.rsplit('。',2)[0]+'。'+end;p.write_text('\n'.join(ls)+'\n')
for n,trigger,target,label in [
    (40005,'如果问题变成',40007,'同一 action 的 PC 与 metric 关联'),
    (50010,'FlashInfer 的 B200 样例',50028,'带设备披露、形状和校验状态的计时'),
    (50012,'FP8 与 INT8 的紧凑',50007,'量化数据与尺度的不同布局'),
    (50012,'SM103 的离线 occupancy 模型',40006,'同一 launch 的理论驻留限制'),
    (50017,'这版 config.h',80002,'按指令和目标查汇编结果'),
    (50024,'旧笔记把 PDL',70003,'PDL 触发与等待'),
    (60013,'在诊断栈保留',50018,'具名原生模板的失败条件'),
    (70001,'这个接口计算缩放后的',50001,'CUDA 接口的 alpha、C 与 D 写回'),
    (80003,'对普通 cvt，',50021,'窄化舍入的中点对照'),
    (80007,'ld 把 TMEM',60009,'TMEM 传输的寄存器字数'),
    (60012,'先看终端传给',60016,'测试驱动的输入与实际 tile'),
]:
    tail(n,trigger,ref(n,target,label))
# Replace old navigation-only sentences with an answer at the anchor.
body(50024,'同一原观察若同时涉及本题与其他题，可从 cuda-cpp 在已有旧卡案例中的适用条件 交叉阅读','分组 GEMM 要逐组检查有效行与 padding 的写回边界。软件 exp 则用同样输入比较舍入后的输出，另核特殊值和每段近似误差。')
body(50024,'同一原观察若同时涉及本题与其他题，可从 cuda-cpp 在已有旧卡案例中的适用条件 ·','TMA 发出后可以处理另一个已就绪 stage；消费当前 stage 之前，该 phase 仍要满足预期字节与到达条件。')
body(70012,'同一原观察','在 GDN 连续处理两个 chunk 时，第二个 chunk 应从第一个的最终 state 开始。尾行不满 tile 时，逐元素比较输出与最终 state，可发现只在 padding 或跨 chunk 交接发生的错误。')
body(80008,'同一原观察','将 `add.rn.f32` 改写成 packed 操作后，两条 lane 各自的结果都要与标量参考比较。若改了 store 或 barrier，同时核访问宽度、地址对齐和读者等待范围。')
body(60012,'按物理语句读各自的结果','静态编译可定位最先失败的 atom、collective 或 epilogue。例如底层 Ultra atom 和 builder 接受的 N=64 仍过不了例 89 的 collective。'+ref(60012,60001,'例 89 的 N 粒度','atom-selection'))
replace(60012,'原章与源码选择器还对应哪些具体类型、拒绝条件与 PTX','底层 atom 接受的 tile 能否直接用于 collective')
body(60008,'变量名相近时先核声明所在的模板/函数，再看是固定类型、直接转发、条件选择还是由布局操作求得。可以沿实际消费处定位后续使用。原生','流水的 stage 数属于具体模板。生产者和消费者配对时要核同一 SharedStorage、stage index 和 phase。'+ref(60008,60017,'主循环如何选择 pipeline 类型'))
body(60008,'变量名相近时先核声明所在的模板/函数，再看是固定类型、直接转发、条件选择还是由布局操作求得。可以沿实际消费处定位后续使用。算子','Scale 与 accumulator 拷贝可以用不同的 pipeline。选定 collective 后，读取其具体 PipelineStorage 与 barrier 数，再核共享空间。'+ref(60008,60012,'从 mainloop 输入选择实际 collective'))
body(60008,'先核形状如何得到','warpgroup wait 约束 WGMMA group；cp.async.wait_group 等待本线程相应的 copy group；TMA 通过指定 mbarrier 的 phase 与交易字节通知读者。三种等待对应的操作和参与者不同。')
body(50017,'变量名相近时先核','生成的 schedule 及 tile 要和实际 collective 对上：同一个 epilogue 类别可以因输出类型、指针对齐而构成不同 operation。'+ref(50017,60012,'构造 mainloop 的选择条件'))
body(50012,'先核它是执行','函数指针、实际 block 大小及动态 shared 字节决定 occupancy 查询。即使数据类型和 launch grid 相同，换成另一个 kernel 也可能改变寄存器/线程，改变每 SM 的理论驻留。')
body(70013,'保留逐调用的实际输入','Python 的布局构造得到编译期对象。后续向 kernel 传递张量时，真实的 stride、dtype 和对齐承诺仍须与特化一致。'+ref(70013,70007,'JIT 目标与 DLPack 形参'))
body(50010,'同一作者日志中的形状','在作者没有披露显卡时，表中毫秒数只比较同一算子、形状和计时方法。先排除验证失败；不同设备和框架计时各自选基线。'+ref(50010,50026,'逐格计时和校验状态'))
body(40008,'原 SM120 GDN','SM120 GDN 的 global LSU load lookup_hit 与 lookup_miss 可计算该类请求的命中率，分母小于综合 L1 sector 的统计范围。Jetson Orin 的 SM8.7 decode 另用单 kernel 与框架累计时间；这两类观测不能填入 H100 报告的缺失字段。')
replace(40001,'设备预算和 B300 各实例 · 参考函数。','作者还登记了 B300 的六组冷/热计数，输入 n=1 或 128，各有 pos49 cold、pos49 warm、pos63 cold。三份公开修订都缺这六个计数文件，现有记录能确认 occupancy API 的数值，不能给出这些窗口的实际 byte、stall 或 PC。')
replace(40005,'作者 .cu 第 67 行','单 SM kernel 的源码第 67 行')
replace(50021,'原使用中的参数/类型为 `Base::convert_fp8_to_float(x.storage)`。','先用 `Base::convert_fp8_to_float(x.storage)` 从 FP8 位型取得 float，再传入 `__float2half`。第二步按目标 FP16 取值，幅值和特殊值由对应转换决定。')
changes={
 'tile_m, tile_n, split_k_slices':'以 (tile_m,tile_n,split_k_slices) 构造 GemmCoord 时，第三槽是 K 的分片数。同一操作的逻辑 K 长度仍须另给。',
 '_1, _1, TP_':'CuTe 二维 stride=(1,0) 让第二轴广播，多个逻辑坐标可落在同一位置。这样的 layout 描述逻辑坐标映射，不能用每轴长度之积推算独立写槽数。',
 '_1, _0>>, cute':'以基址 o 为起点，stride=(1,−1) 把坐标 (i,j) 映为 o+i−j，stride=(0,0) 把整块映为 o。反向步幅需给出能覆盖最小偏移的起点。',
 '::cuda::std::lgammaf':'`__bfloat162float(__x)` 先把现存 BF16 精确扩大到 float，再将该 float 交给 `lgammaf`。',
 '0xffffffff, threadIdx':'在一维整 warp 中，`__shfl_sync(0xffffffff, threadIdx.x / 32, 0)` 取 lane 0 的 warp 编号并广播。若改用 `__shfl_down_sync`，第三个参数解释为向下偏移，0 会读取各 lane 自己的输入。',
 'num_items, sm_count':'若每轮容量为 sm_count×block_threads×max_occupancy 个元素，所需轮数是 num_items 除以该容量向上取整。例如 129 项、每轮 128 项需两轮。',
 'atom, tZpE':'CuTe 的这种 copy_if 让 predication tensor 与按同一 vec 分块的源、目的片段配对。最后一块的越界坐标应关闭相应槽。',
 'cuda::thread_scope_system':'系统内存作用域约束哪些观察者与该原子操作同步。对于带条件的复制，仍要对每个位置判定复制条件；内存作用域本身不会生成筛选掩码。',
 '&max_SMs':'`cudaDeviceGetAttribute(&max_SMs, cudaDevAttrMultiProcessorCount, devid)` 接收设备序号；检查返回状态后，max_SMs 给出该设备可见的 SM 数。',
 '&addr, sz':'`cudaHostAlloc(&addr, sz, cudaHostAllocMapped)` 申请 sz 字节的页锁定、可映射主机内存。成功后通过 addr 取得宿主地址，释放使用 cudaFreeHost。',
 'composition(tv_layout':'将线程/值布局 tv_layout_mma 与 warp tiler 组合后，再以所得布局为输入创建类似形状的新布局。须分别核两次变换后的 shape 与 stride。',
 'Shape<_128,_16>':'按 Shape<128,16> 和 Step<2,1> 构造有序紧凑布局，第二轴优先连续：stride 为 (16,1)，坐标 (1,1) 的元素偏移为 17。',
 'cuda::execution::determinism':'向执行环境请求 run_to_run 时，约束的是重复运行结果的一致性；换不同 GPU 的一致性须看该算法接受的 determinism 要求。'
}
p=pg(50014);ls=p.read_text().splitlines()
for i,l in enumerate(ls):
 if not l.startswith('原使用中的参数/类型为'):continue
 x=next(v for k,v in changes.items() if l.split('`')[1].startswith(k))
 ls[i]=x
p.write_text('\n'.join(ls)+'\n')
# Tighten a declaration: true/false must not contain the implementation's supplementary selectors.
for p in (P/'programming').rglob('*-predicates.tsv'):
 with p.open() as f:
    rr=csv.DictReader(f,delimiter='\t');fields=rr.fieldnames;rs=list(rr)
 touched=False
 for r in rs:
    if ' @ ' not in r['outcome'] or 'implementation' not in r:continue
    out,impl=r['outcome'].split(' @ ',1)
    if r['implementation'] and impl.startswith(r['implementation']+' ['):
        r['outcome']=out;r['implementation']=impl;touched=True
 if touched:
    with p.open('w') as f:
        cw=csv.DictWriter(f,fields,delimiter='\t',lineterminator='\n');cw.writeheader();cw.writerows(rs)
# Visible executable code fragments are displayed as such, without editing punctuation in identifiers.
p=pg(60005);s=p.read_text()
first=s.index('<a id="detail-10">');last=s.index('<a id="trait-layout">',first)
old=s[first:last];anchors=re.findall(r'<a id="[^"]+"></a>',old);code=[x[:-1] for x in old.splitlines() if x.endswith(';。')]
assert len(code)==6 and len(anchors)==6
p.write_text(s[:first]+'\n'.join(anchors)+'\n\n```cpp\n'+'\n'.join(code)+'\n```\n\n'+s[last:])
for p in (q for k in ['programming','profile'] for q in (P/k).rglob('*.md')):
    s=p.read_text()
    for old,new in {
        '各固该版本本':'各版本','该固该版本本':'该版本','固该版本本':'该版本','该该示例':'该示例',
        '各项目原调用的完整函数、表达式和实参以各自父修订为准。':'',
        '超出编程前端范围的调用只保留来源角色或原范围边界。':'','旧版设计动机和代码导航只登记来源。':'',
        '综述、语言评价和系列导航只登记为出处。':'','文中对可移植性和未来硬件的判断只保留为作者意见。':'',
        '多个父锁中同一检查可能位于 sm1xx_common 或较早的 SM100 builder。':'不同 CUTLASS 修订在 SM1xx 的共用 builder 或早期 SM100 builder 中施加此项约束。',
        '设备上限归原卡页':'每 SM 的资源上限须按实际设备取值',
        '报告取得方法。':'','报告 PC 的 PTX 与源码落在哪里。':'','同卡不同拷贝协议。':'','B300 的 stage 对照。':'',
        '原 P2P 工况。':'','固定键与运行导入结果。':'','CPU 重放的候选数和 SM103 边界。':'',
        'CUB FindIf 的独立输入与计时区。':'','warp MMA 的每 lane 参数。':'','卷积的实际消费槽。':'',
        '独立实数 FP64 编译对照。':'','H100 的完整原窗。':'','例 89 的类型与 tile。':'',
        'CuTe DSL 实际门禁。':'','按 wrapper 的具体参数核准入值。':'','不同的输入组合各有自己的驱动与验证条件。':'',
        '原位写指定输出，返回 None。':'原位写指定输出，返回 None。',
        '（同一组字段全部相同才并行）':'（相同字段值合并列示）',
        '源码。·  · ':'源码。','原采样没有随章节提供':'该测量没有公开原始样本',
        '可合并该测试体中相同输入拼写，各自驱动能力须保留。':'测试驱动若不同，仍需分别检查其输出与参考。',
        'for (int i = 0; i < repetitions; ++i) run_conv(stream);。':'例如，两个 CUDA event 之间依次向同一 stream 提交 repetitions 次卷积。',
        'float microseconds_per_call = 1000.0f * total_ms / repetitions;。':'若记录区间为 total_ms 毫秒，单次均值为 1000 × total_ms / repetitions 微秒。',
    }.items():s=s.replace(old,new)
    s=s.replace('源码。·  ·','源码。').replace('先修复合接触','先修复合接触')
    if s!=p.read_text():p.write_text(s)
replace(80002,'静态接受不等于在 GPU 得到正确值。','随附教学模块的 VS16 组 1 指令以 CUDA 13.1.115 测试：只改模块 .target 并匹配 ptxas -arch，sm_103 被拒，sm_103f 和 sm_103a 均生成一个 UTCOMMA.BLOCK16，函数相对偏移 0xb0。相同 family 目标在 CUTLASS DSL 4.4.0 中会先触发 Python 前端白名单。'+ref(80002,70001,'DSL 的 103f/103a 选择','compile-target'))
