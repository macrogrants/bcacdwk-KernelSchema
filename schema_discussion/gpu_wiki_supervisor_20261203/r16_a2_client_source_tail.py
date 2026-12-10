"""Editorial decisions for the final nondelegated H1 chapter, script and marker questions."""
from r16_a2_core import *
from r16_a2_db import DB
import sqlite3,ast
P='programming/cuda-cpp/stream-event-and-validation.md';G='programming/cuda-cpp/grouped-and-quantized-gemm.md';C='programming/cute-dsl/copy-and-completion.md';A='programming/cuda-cpp/attention-measurement-windows.md';I='programming/ptx/operand-and-synchronization-contracts.md';N='profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-capture-and-replay.md'
def specs():return [
('11 309660 763907 784590 784617',ROLE,'','目录、样本与非性能数字','旧项目介绍、贡献或示例入口；126 是 transcript 样本数，HTML 图宽 55% 是展示属性，分布式测试的一条启动命令不证明集合通信取得实测结果。'),
('241-246 334-339 309838 309885',READ,N,'怎样用 SASS 宽度和 stall 判断下一次对照？','LDG.E.32/128、STS.32/128 与 LDS.128 描述本条指令的位宽。放宽到 128 位要有对齐、连续性和有效尾部，且应比较动态指令/sector 与时间；单看宽度不能说 128 总最优。LDSM.16.M88.4 是矩阵 shared load，HGMMA 是 Hopper 的 tensor 指令，静态存在不能定动态占比。示例 long_scoreboard 45% 只说明 L1TEX 等路径的依赖，要与同窗访问、eligible warp 和独立对照联合解释。'),
('309662 309722 309727 763621-763630',READ,P,'候选更快和当次正式验收分别看哪个记录？','原观测工具把已有 accepted commit、其完整 Evaluate、每个 shape 及 geomean 相连。coverage=0.9 表示十次调用九次有可用计时，不能作成功概率。例中 119.87 µs 的另一个通过 Evaluate 的候选虽小于已接受 123.45 µs，尚须其提交验收才能作为 winner。共享测量按原 record 去重，消费者没有本地 evaluate token 时记 null。捕获的 lineage liveness 以 captured_at 为准。README 的汇编加速声明另须形状、硬件、样本和基线。'),
('309837 309884 763860-763863',READ,N,'怎样读取历史 AMD 采集脚本中的 dispatch 和 ATT 文件？','脚本把最大的 stats_*.csv 作为候选，旧例约 115 KB、其他小于 35 KB；文件大小本身不能识别真正的 GPU kernel，须核 dispatch_id、kernel、设备和时间。原 ATT 参数指定 CU 1、SE/SIMD mask 0xf、buffer 0x6000000=96 MiB；CSV 排序代码按列名取 latency/stall/hit，不产生新采样。解码器许可及实际采集器依各自来源。'),
('687981-687991 763715 784604',READ,N,'profile_nvidia.sh 在哪些步骤只找到工具或消费现有报告？','command -v 和 whereis -b 用于定位 ncu，不把这些 shell 参数传给采集器。full 和 source 是两次不同 set，只有相应 .ncu-rep 和 helper 存在时才解析。echo 出来的 --import/--page raw 是复查建议，未执行一次新 capture。NCU_HELPERS/--ncu-helpers 选择解析工具；resources/tools 下的 extract_nvidia_asm 转发到同名实现。'),
('763542-763547 763637-763642 763807-763812 763819-763823 763826-763829 784591 784602-784603 784692',ROLE,'','项目编排、来源许可与检索元数据','核过 JSON 的字段和宿主脚本或文档的实际消费者。检索 request、预算、来源许可、候选范围、工作目录、代码所有者与评审协议形成工程记录，设备身份和运行结果须回其固定原件。'),
('784592-784594',READ,P,'vector_add 样例的语义流量怎么从 dtype 和元素数复算？','公开输入为相同 dtype 的连续一维张量，逐元素一次加法。N 个宽 w 字节的元素需要逻辑读 2Nw，写 Nw，做 N 次加法。例如 N=1 的 FP32 是读 8 B、写 4 B，N=17 的 FP16 为读 68 B、写 34 B。metadata 的 shape 域与 roofline JSON 的语义值不是 NCU 的实测 DRAM traffic。'),
('3387-3389 3522-3523 4499',ROLE,'','LeetCUDA 示例目录的选项与符号','README 的 pack、padding/swizzle、1/2 或 2–4 stages、tile MMA 以及勾选/星标均用于定位该版本示例，独立性能须查真正代码与同卡数据。'),
('313498-313499',READ,A,'FFPA 的 1.8–3× 在什么比较范围内？','旧 LeetCUDA README 以 head_dim>256 的 prefill 与 PyTorch SDPA 的 EA 后端相较，列 1.8–3×，L20 一例约 1.9×。优化路线是头维切片/warp MMA；作者引用不能外推至任意 SDPA 后端、decode 或同一机器的所有输入。'),
('688670 688717 688719 688721 688723-688729 688869-688875 688896',READ,N,'区分 bank-conflict 目录、指标查询与原二进制采集','nvcc -arch=sm_89 是编译目标，--generate-line-info 支持按行关联。nsys 跟踪 CUDA/OSRT/NVTX，ncu --query-metrics 枚举目录，真正的 --metrics 后面才是要测的程序。load、store 与 LDSM 的 l1tex/sm/smsp 名称和 rollup 不通用；1024³ 样例须核同一 binary、命令中的变体位及实际 action。grep 只过滤目录文本，没有采集 bank 冲突。'),
('12134-12145 327346-327348 327938',READ,G,'Cutex 的 GEMM 计划怎样区分目标值和当前时间？','原 Blackwell 方案表把 cuBLAS 约 1700、dense_gemm.py 约 1730、dense_gemm_4 634.07 TFLOP/s 与目标约 1100 分列（另有 620→750、其余约 620、340）。4 号方案组合 Pair-UMMA/cluster 与 SIMT store。尝试 2×2 cluster 或增 stage 都是实验输入；4 个 CTA 不等于 4×实测加速，stage=1/4 也不是芯片固定最优数。TMA 的数据、描述符和 tile 各有不同对齐要求。'),
('327327-327328 763995-763996',READ,P,'Cutex 的 trace 时间是墙钟还是设备时钟？','事件以 64 位字记录，低 32 位为 clock 低位，高半字包 clock_hi 的 11 位、8 位 scope ID 和 1 位开始/结束标志。各 warp 的环形缓冲刷到 global，宿主解码 Chrome/Perfetto JSON。换算 tick 需要对应时钟，跨 SM 对时、回卷和环缓覆盖必须独立处理。'),
('327342-327345',READ,C,'2CTA epilogue 什么时候把 warp 分组从 4×1 改为 2×2？','这个推导同时检查 cta_m==64 与 use_2cta_instrs 为真；该分支选 warp_m=2、warp_n=2，tile_m=min(cta_m,64)。其余分支默认 4×1。只知道启用了 2CTA 不能省掉 cta_m 条件。'),
('689462 763997-764003 764029-764035',ROLE,'','打包及远程 runner 的阶段验收','该计划针对少量 cutex 转发模块、挂载的 worktree、pip 安装与 RUN_TESTS 指定入口。import 或镜像成功只通过该阶段，后续 kernel 编译、数值和设备时间要按其运行单验。'),
('764004-764018 764019-764022 764023-764028 764036-764058',READ,C,'cutez.compile 怎样生成候选、辨别缓存并决定返回值？','普通 __call__ 对象按原构造参数与 config 重建候选；decorated host function 将 tile/cluster 等编译参数放进实际 kwargs，按签名解析 key。缓存命中选中既有配置，未命中才编译候选，在适配后的真实 runtime args 上比较。磁盘持久化另查 cache_path 以及所有候选的 pre_hook 均为空；不能把旧计划中的预期 pytest 失败、FakeCute 或 True 返回当 GPU 成功。以同修订 cutez/compiler.py 的 _compile_target_and_kwargs、_persistent_cache_enabled 与 compile 实际控制为准。'),
('41447 41550 41648 54257 103884',ROLE,'','mma.cuh 包含依赖','本行在预处理 #include 中，mma.cuh 是原头文件名。由 include 搜索路径解析具体头，没有这里执行的 mma.cuh PTX 指令。'),
('448529-448530 448571 461691-461694',READ,G,'CUDA_VERSION>=12080 与 microbench 的 SM103 诊断怎样区分？','TRT-LLM residual RMSNorm FP4 quant 分派同时要求非 float 与 CUDA_VERSION>=12080，MoE quant 的另一入口在 CUDA_VERSION<12080 且 QUANT 时检查失败/返回 cudaErrorNotSupported。QuACK microbench 内 compute_103a,code=sm_103a 是缺目标时打印的构建提示；字符串本身没有编译或运行该 ISA。'),
('764426 764507-764512 764646-764656 688963 697549-697550',ROLE,'','构建、容器和测试宿主','按具体 shell 流核可执行 nvcc、转发路径、编译选项与测试选择。日志里检测 nvcc 版本、生成 arch 列、PID 显存查询、超时/整组重试及打印 test_exit 都服务宿主构建或已有试验；不能视为一个设备实现已通过。'),
('764633-764636 764638-764641 784684 784686-784687',READ,G,'SM120 的 quant、head size 与 model 开关在哪里生效？','BOOL_SWITCH 将运行条件绑定成 true/false 的 constexpr，PREC_SWITCH 与 HEADDIM_SWITCH 再以真实枚举和 head size 实例化，SEQLEN_SWITCH 区分固定/变长及越界检查。ModelType 的 DSV3_2、DSV4、GLM_NSA，ScaleFormat 的 POW2_FP32、UE8M0_BYTE、ARBITRARY_FP32，与 ComputeMode FP8/BF16 属三个轴。FP4 scale 的 128×4 FP8 block 占 512 B，padding/交错布局随所选 QuantizationSFLayout。attention_sink_decl 将 fa2/fa3 映到各自声明，JIT 的 -DENABLE_FP8/FP4 是构建选择；类前置声明不证明 allreduce 已运行。'),
('765225-765227 765241 763900 763903-763906 763918-763919 763921-763929 763932-763934 764423-764425 784636 784725-784726 784792',READ,P,'哪些检查决定失败，哪些只约束调试输出？','FlashMLA/flash-attn/cuLA 分别核 CUTLASS 状态、CUDA 返回码或 FLASH_MLA_ASSERT；CHECK_CUDA_KERNEL_LAUNCH 用 cudaGetLastError 查询启动错误，不保证 kernel 已完成。ffpa 的张量检查比较实际 dtype 与四维尺寸，HALF2 是对原存储的重解释；_ffpa_attn_backward_cuda 保留旧签名，进入后无条件抛 RuntimeError，提示 triton/sdpa 后端。debug 宏可按 block、threadIdx.x==0、%32 或 %128 过滤打印；NamedBarrier 的编号须在所属 Fwd 枚举内解释，和打印选择无关。MaskMode 在 FlashMLA 源为 kNone=0、kCausal=1、kCustom=2。'),
('312322 763871-763879 763882-763884 763886 763888-763890',OUT,'','TIRx 前端局部语法与 lowering','原主体是 TVM TIRx 的 parser、meta_class、作用域类型、host/device split 或 lowering 示例，超出五个获批编程前端；其中明确对应的 CUDA/PTX 同步及指针另有单独行。'),
('763880-763881 763885 763887 763891-763899',READ,I,'CUDA/PTX 中如何核 CTA/warp 参与者和 barrier phase？','CTA __syncthreads 的参与线程要达成一致，warpgroup 专用分支不能独占一个全 CTA barrier。named barrier 的 ID 与预计人数均须一致；16 个 ID 的范围 0–15。elect.sync 在给定 warp 的活动 lane 中选一，不保证 lane 0，一个 CTA 只想要一名 issuer 时还须限制到一 warp。复用 mbarrier 跟踪 phase/parity 并核 try_wait 结果；单次 try_wait 可返回未完成。mapa 得到同 cluster 远端 shared 地址后依 PTX 空间/范围使用。CUDA C 的 half、nv_bfloat16、int、uchar 与 shared alignas 各描述表示或对象对齐，单看 dtype 不产生 barrier 或地址映射。'),
('312921 314785-314788 315504-315506 688903-688904 763908-763910',READ,A,'cuLA 的性能汇总、warp 配置和 varlen 输入各依哪组工况？','作者表列 Blackwell KDA modular 固定长/变长平均 1.33×/1.35×（后者 18 个长度分布配置）、Lightning prefill 在 B=2 最高 2.08×、varlen 在 126 配置平均 1.47×；Hopper KDA fused 平均 1.58×另算。三份管线笔记各用 256 线程/8 warp，寄存器分工仍沿本算子。cu_seqlens 要 int32。warp_idx=threadIdx.x/32、lane_idx=threadIdx.x%32 属线性 x 维示例。FlashMLA 的另一个 head128 入口对 k_dim=512 指向专门实例，另一方案模拟两次 head64，不能将它计入 cuLA 的速度。'),
('784700',ROLE,'','QuACK 跟踪入口的 import 条件','该模块在自身依赖无法导入时明确 raise ImportError，错误文案用于安装/迁移定位；无任何实测 trace。'),
('688187-688192 784610',READ,G,'DeepGEMM 的 scale layout 和输入转换如何随架构变化？','此修订规定 D=C+A@B，SM90 只支持原文的 NT 布局，SM100 的输入布局沿所选入口；LHS scale 要 TMA 对齐且转置。SM90 用 FP32 scale，SM100 将四个 UE8M0 合打包成一个 torch.int。FP8 casting、转置或 scale 重排是调用者显式工作。旧 NVCC 12.9 自动 FFMA interleaving 的说明只适用于该版的后处理。layout.py 的旧函数名是新版同一 alignment 查询的别名。'),
('688548-688549 784613',READ,N,'Mega-MoE 计数、sanitizer 与常规计时如何分开？','--ncu-profile-only 传给 tests/test_mega_moe.py，而 ncu 的采集选项、-o 路径和每个 rank 的报告另走工具参数。先保存原 rank/action/metric 单位再比较。另一个测试调用 compute-sanitizer，主要发现设备错误，不产生与常规时窗同意义的吞吐。')]
def run():
    keys={}
    for ids,st,pg,title,ex in specs():
        for token in ids.split():
            a,_,b=token.partition('-')
            for n in range(int(a),int(b or a)+1):
                assert n not in keys;keys[n]=(st,pg,title,ex)
    assert len(keys)==327,len(keys)
    skip={int(r['member']) for f in ('r16_a2_native_B_help.tsv.gz','r16_a2_docs_B_h1.tsv.gz') for r in rows(f)};assert not(skip&set(keys))
    db=sqlite3.connect(DB);db.row_factory=sqlite3.Row;gs=defaultdict(list);rec=[]
    for k,(st,pg,title,ex) in keys.items():
        r=db.execute('select * from h where i=?',(k,)).fetchone();p=r['path'];repo=r['repo'];rv=r['revision'];bl,ls=original(repo,rv,p);a=int(r['lo']);b=int(r['hi'] or a);assert bl==r['blob'] and 1<=a<=b<=len(ls)+1
        coordinate=''
        if b==len(ls)+1:
            root=LIVE if repo=='.' else POOL/repo
            assert subprocess.check_output(['git','-C',root,'cat-file','blob',bl]).endswith(b'\n')
            coordinate='原 AST 尾坐标位于最后换行后的第 0 列；有效非空行至 L'+str(len(ls));b=len(ls)
        tx='\n'.join(ls[a-1:b]);tag0='project-reading-'+digest(title)[:13];ad=pg+'#'+tag0 if pg else '';support=''
        if p.endswith('.json'):
            obj=json.loads('\n'.join(ls));assert isinstance(obj,dict);support='原 JSON 顶层字段 '+', '.join(obj)
        if 'autotune' in p and repo.endswith('/cutex'):
            cp='cutez/compiler.py';bb,ss=original(repo,rv,cp);assert any('def _persistent_cache_enabled' in x for x in ss);support=ref(repo,rv,cp,155,160)+' | '+ref(repo,rv,cp,308,424)
        if pg:gs[pg,tag0,title,ex].append((repo,rv,p,a,b,support))
        rec.append((k,st,ad,ex if st!=READ else title,repo,rv,p,bl,a,b,digest(tx),support,coordinate))
    for (pg,tag0,title,ex),xs in gs.items():
        rs=defaultdict(list);special=set()
        for rp,rv,p,a,b,s in xs:
            rs[rp,rv,p].append((a,b))
            if s.startswith('https://'):special.update(s.split(' | '))
        refs=' · '.join('['+Path(p).name+' L'+str(min(a for a,b in v))+']('+ref(rp,rv,p,min(a for a,b in v),max(b for a,b in v))+')' for (rp,rv,p),v in rs.items())
        if special:refs+=' · '+' · '.join('[固定实现]('+u+')' for u in sorted(special))
        wiki_section(pg,tag0,title,ex+'\n\n'+refs)
    save('r16_a2_client_source_tail_members.tsv.gz','member status primary reason repo revision path blob first last source_sha256 verified_consumer coordinate_qualification',rec);print(len(rec),Counter(x[1] for x in rec))
if __name__=='__main__':run()
