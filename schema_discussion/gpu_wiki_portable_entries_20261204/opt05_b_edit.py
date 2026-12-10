from pathlib import Path
import re,csv,json
D=Path(__file__).parent
P=Path.home()/'gpu_wiki_portable_work_20261204/gpu_wiki'
S=next(Path('/tmp/r18-fix-b-cycle').glob('*/suites/blackwell/full_gpu'))
def page(e):return next(P.rglob('E'+str(e)+'-*.md'))
def change(e,old,new):
    p=page(e);t=p.read_text();assert t.count(old)==1,(p.name,old);p.write_text(t.replace(old,new))
def line(e,starts,new):
    p=page(e);ls=p.read_text().splitlines();i,=[i for i,l in enumerate(ls) if l.startswith(starts)];ls[i]=new;p.write_text('\n'.join(ls)+'\n')
# Corrections based on the fixed monitor, not on case names.
p=page(40013)
t=p.read_text().replace('，hd=', '，登记 hd=').replace('，blocksparse=true','，登记 blocksparse=true（未传稀疏掩码）').replace('共同取 varlen=true','共同登记 varlen=true').replace('，main=dkdv','，登记 main=dkdv').replace('，main=dq ','，登记 main=dq ')
t=t.replace('形状按 (B,SQ,SK,Hq,Hkv,Dq,Dv) 消费；topk MLA 会将 manifest 的 Q/KV 头数覆盖为 128/1。下表在发生覆盖时同时给出原头数。其他标记按 manifest 原名记录，尤其 blocksparse 仅是登记拼写，所引前向构造函数检查的键是 block_sparse。','''形状按 (B,SQ,SK,Hq,Hkv,Dq,Dv) 构造。topk MLA 和 MLA 反向把 Q/KV 头数改成 128/1。普通前向和反向都从最后两轴取得头维。FAF-BWD-HD192-2C-C04 的 Q 实为 (1,256,16,128)，K/V 各为 (1,1280,4,128)，登记的 hd=192 不参与张量构造。HD256-DKDV 与 HD256-DQ 两组的 main 字段也不选反向子核，须按具体采集序号判读。

普通 fwd 若 paged 为真会传页表、有效 KV 长度并调用变长入口；未分页时走稠密 Q/K/V。在本组 FAF-FWD-VARLEN-1C-C01，单独登记 varlen=true，实际走稠密入口，B=2、每个请求 SQ=1536、SK=256。FAF-FWD-BLOCKSPARSE-1C-R05 登记 blocksparse=true，运行器只在 block_sparse 为真时才构造稀疏掩码，因此该行没有传入这种掩码。''')
p.write_text(t)
p=page(40014);t=p.read_text();cases={r['id']:r for r in json.loads((S/'cases_flashinfer.json').read_text())['cases']}
ls=t.splitlines()
for i,l in enumerate(ls):
    m=re.match(r'^\| <a id="[^"]+"></a>(FIF-[^ |]+)',l)
    if not m:continue
    c=cases[m[1]];kind=c['kind'];v=c.get('params',{})
    if kind=='mla_decode':
        s=v['seq_k'];B=v.get('batch',1);H=v['heads'];D=v['latent']+v['rope']
        l=l.replace('manifest shape=', '登记 shape=').replace('SQ=1, SK='+str(s),f'实际 B={B}, SQ=1, SK={s}, H={H}, Dqk={D}')
    elif kind in ('gqa_dec','gqa_dec_paged') and c['mode']=='full' and not c.get('single_cluster'):
        l=l.replace('，kv_splits=', '，登记 kv_splits=').replace('，reduction=','，登记 reduction=').replace('，paged=', '，实际 kv_splits=None、reduction=auto，paged=')
    ls[i]=l
t='\n'.join(ls)+'\n'
t=t.replace('实际 kv_splits 取 None，以下 params 的数字表示登记请求。','传给 plan 的 kv_splits=None、reduction=auto，登记请求另列。MLA decode 以参数 batch（缺省 1）、heads 和 latent+rope 构造 Q，q_len 固定为 1，KV 按 seq_k 分页。FP16-C02 的登记首轴为 128，实际 batch=74、Q 形状 (74,1,128,576)。')
p.write_text(t)
p=page(40016);t=p.read_text()
t=t.replace('shape=8×1024×640，test_file=test_reduce.py，batch=16，m=1536，n=768','输入 B×M×N=8×1024×640，登记 B×M×N=16×1536×768')
t=t.replace('shape=6465×96，test_file=test_topk.py，n_rows=8192，n_cols=128','输入 行×列=6465×96，登记 行×列=8192×128')
t=re.sub(r'，test_file=test_(compaction|swiglu|topk)\.py',r'，测试运算=\1',t)
t=t.replace('这里的配置用于配对对应启动。','reduce 与 top-k 均直接用 shape 分配输入。REDUCE-R03 的 dim=0 沿长度 8 的批轴归约，输出 (1024,640)；TOPK-R03 在 6465 行的 96 列中每行选 8 项。两行登记的 batch/m/n 或 n_rows/n_cols 未传给这些张量构造。')
p.write_text(t)
# Preserve actual implementation identities without creating apparent required file references.
names={'blockwise_gemm':'分块缩放 GEMM','dense_blockscaled_gemm_persistent':'持久 block-scaled GEMM','dense_blockscaled_gemm_persistent_amax':'带 amax 的持久 block-scaled GEMM','dense_gemm':'稠密 GEMM','dense_gemm_persistent':'持久稠密 GEMM','dense_gemm_persistent_dynamic':'动态持久稠密 GEMM','dense_gemm_persistent_prefetch':'预取持久稠密 GEMM','dense_gemm_software_pipeline':'软件流水稠密 GEMM','fmha':'FMHA','grouped_blockscaled_gemm':'分组 block-scaled GEMM','grouped_gemm':'分组 GEMM','grouped_mixed_input_gemm':'分组混合输入 GEMM','masked_grouped_gemm':'掩码分组 GEMM','mixed_input_gemm':'混合输入 GEMM','mla_decode_fp16':'半精度 MLA decode','rmsnorm':'RMSNorm','sm103_dense_blockscaled_gemm_persistent':'SM103 持久 block-scaled GEMM'}
p=page(40011);s=p.read_text();s=re.sub(r'实现=([a-z0-9_]+)\.py',lambda m:'DSL 实现='+names[m[1]],s)
s=s.replace('以下参数取 full 模式','各行开头的 dtype 是登记类别，实际 A/B、scale、累加与输出类型看对应 CLI 字段。例如 DSL-FMHA-C06 登记为 f16，实际 in/qk/pv/out 均为 BFloat16。各行参数取 full 模式')
p.write_text(s)
line(40009,'CycleScope 固定','CycleScope 版本 8cc965b1 中，CUF-DSL-BS-SM103-C04 三次 active.max 的 min/median/max 为 32772/33190/33219 cycles，launch ordinal 为 17，grid 为 2×4×15，block 为 224×1×1，cluster 为 2×4×1。这里取各 SM 活跃周期的最大值；原本的逐案 NCU Session 没有随参考摘要提供。五个另行采集的 trace 仅有一组与相应参考的名字和几何同时相同，ordinal 仍不同。')
change(40004,'| E medium |','| E high | `long_sb > 3，且 dram_rd_pct 有值并 < 10` | 长 scoreboard 相对高且 DRAM 读率低，命中 E 会抑制 _mem | 核同一 action 的请求、等待与工作集，比较可隐藏延迟的独立工作 |\n| E medium |')
change(40004,'`long_sb is not None and long_sb > 3 AND else(dram_rd_pct is not None and dram_rd_pct < 10)`','`long_sb > 3，且 dram_rd_pct 缺失或 ≥ 10`')
change(40004,'真实执行 local load；','观测到 local load 或 local store；')
change(40004,'F 在高 FMA 比例','其余 19 个所需输入不在这些报告内。若 long_sb=4、DRAM read=40%，E-medium 和 M-medium 同时出现，E 会抑制 _mem。改为 9% 得 E-high；改为 10% 或不提供读率得 E-medium。F 在高 FMA 比例')
change(40001,'只有作者摘要或路径时怎样保留事实','FlashKDA 的寄存器数能解释哪种驻留差异')
change(40001,'（包内 `analysis/gemm_profile.csv` 第 8、9 行）','')
change(40005,'（包内 `analysis/memory_paths.csv` 第 2 行）','')
change(40005,'作者原 CSV 和 `campaign-1/ncu/index.json` 的 `cases[0]` 可交叉核对。取得该版本数据和导入器说明。','这一轮只有一个 range、一个 action；后续字节数、耗时和 PC 都取自它。')
change(40003,'--units base','--print-units base')
change(40008,'--units base','--print-units base')
change(60001,'单次 Ultra MMA 的 K 是 96；问题的 K 由调用者提供。','''单次 Ultra MMA 的 K 是 96，问题的 K 由调用者提供。

CUTLASS 59b61c60 的同名例使用 128×128×768 的 tile 和编译期固定的 2×4×1 cluster。其默认值同为 E2M1、UE4M3/VS16、FP32 累加和 BF16 写回。若要比较两个版本的 CTA 数与 scale，须把旧版的固定几何与 e8ecfad7 的 1SM/2SM 以及运行时 preferred/fallback 分开。''')
change(60005,'稀疏 selector 另按表中 K%64 的行核算。','稀疏 selector 另按表中 K%64 的行核算。用非对称的 uint8_t A、int8_t B 逐版实例化，两个版本的 SS 和 RS 都接受 K/K，相同 shape 改为 K/MN 都报 MajorB 断言。此项是主机模板编译结果。')
change(70001,'该检查属于这版 Python 前端。','同样的描述符在请求 sm_103 和 sm_103f 时也通过 can_implement，但 DSL 4.4.0 的 SM103MmaMXF4Op 白名单只收 sm_100a、sm_103a；两个请求均在生成 cubin 前抛 OpError。')
change(70001,'示例源码文件头采用 BSD-3-Clause，4.4.0 wheel 的条款可在安装包的 `nvidia_cutlass_dsl-4.4.0.dist-info/licenses/LICENSE` 查看。同问题的 C++ 工具链结果。','NVIDIA 的示例源码采用 BSD-3-Clause，DSL 4.4.0 二进制发行包另有其发行许可。')
change(70007,'固定 FlashInfer 的 CuTe DSL 专用 103 runner 为 None，独立厂商示例的 103a 编译产物另有自己的发布版本和输入。','FlashInfer 0cb2bc9b 的 C++ JIT 有 CC 10.3 的 FP4 候选，但同版本的 CuTe DSL 后端将专用 Sm103Kernel 设为 None。独立的 NVIDIA CUTLASS DSL 4.4.0 示例在 sm_103a 能生成 cubin，在 103/103f 的同形状描述符则被前端拒绝。[block-scaled DSL 的三个编译目标](E70001-blockscaled-gemm-reference.md#' + ('compile-target' if 'id="compile-target"' in page(70001).read_text() else 'contract') + ')')
change(90002,'`campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep`','第一轮双 stage、16 KiB 在途的 LDGSTS 报告')
p=page(90002);s=p.read_text()
for before,after in [('memory_paths/ldgsts.cu','ldgsts.cu'),('umma_throughput/umma_1sm.cu','umma_1sm.cu'),('umma_throughput/umma_2sm.cu','umma_2sm.cu'),('cccl/cuda/__ptx/instructions/generated/cp_async_bulk_tensor.h','cp_async_bulk_tensor.h')]:s=s.replace(before,after)
p.write_text(s)
change(90001,'README.md)该','README.md)。该')
change(50014,'## get\n','## 按静态下标取 tuple 的成员\n')
change(50014,'从 tuple、坐标或类似对象按实际模板索引/类型取得该成员；这个取值操作本身不是数据搬运。','CuTe 的 `get<1>` 从 (M,N,K) tuple 选出 N。它返回相应成员；是否随后发生全局访存取决于该值是否被用于实际加载或存储。')
change(50011,'候选更快和当次正式验收分别看哪个记录','不同候选的覆盖率和时长怎样比较')
line(50011,'原观测工具把','十次调用中九次有可用时长，计时覆盖率为 0.9。另一个正确性通过的候选为 119.87 µs，对照为 123.45 µs，只有在输入、计时窗口和有效样本集合相同时才能计算两者差值。缺测的输入应留空；计算跨形状几何平均时给出共同纳入的形状数。')
line(70003,'普通 __call__ 对象按原构造参数','普通可调用对象由原构造参数和 config 建立候选。修饰过的 host 函数将 tile、cluster 等编译参数放进实际 kwargs，再由签名确定缓存键。命中缓存时使用既有配置，未命中时才编译候选并在适配后的 runtime args 上比较。启用磁盘缓存还要求有 cache_path 且所有候选都没有 pre_hook。')
