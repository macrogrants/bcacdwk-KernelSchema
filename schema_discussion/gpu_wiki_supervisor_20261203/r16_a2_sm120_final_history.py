"""Apply a bounded review of the remaining RTX PRO 5000 case chapters to their original positions."""
from r16_a2_core import *
G='programming/cute-dsl/sm120-state-and-copy-controls.md'
M='programming/cuda-cpp/moe-routing-and-combine.md'
A='programming/cuda-cpp/attention-measurement-windows.md'
T='programming/cute-dsl/copy-and-completion.md'
facts={}
def define(key,pg,title,body):facts[key]=(pg,title,body)
define('fa-delivery',A,'SM120 的两个注意力阶段合起来实际快多少？','RTX PRO 5000 的原例使用 causal GQA，Q=(6144,16,256)，K/V=(6144,2,256)，下游乘 BF16 sigmoid gate，再按 16 元素打包 e2m1 与 e4m3 scale。按旧表的两段相加，SDPA+V0 为 1824.88 µs，vLLM+V2 为 1734.85 µs，前者除以后者为 **1.052×**；注意力单段为 1736.83/1645.72≈1.055×。旧表把总体写成 1.07×。结案修订 acf6e79 明确保留 V0 独立量化，混合路径 0412f33 列作历史试验。')
define('fa-traffic',A,'改用 cp.async 和 TMA 后，独立量化的瓶颈移到哪里？','V0 每个线程处理一个 scale block，向量读 attn/gate，求 amax 后写打包 FP4 与 swizzled scale。计数窗报读 100.66 MB、写 14.16 MB，工具列 1010 GB/s，除以另测 D2D 1099 GB/s 为 91.9%。三个计数窗 V0/V1/V2 时长为 103.58/105.02/103.94 µs；V0 的 event 窗另为 88.05 µs。V1 单 stage commit/wait；V2 2 stages、1 producer + 8 consumer，等待约从 42 减至 10 周期，achieved occupancy 从 83.59% 降至 18.58%。以活跃 warp 除以每指令周期只能作归因估算。输入/输出实际字节合计与不同来源列的速率、时间不能强行互算；另查该 action 的计时与分母。')
define('fa-l1',A,'怎样查 TMA 流是否真在 LSU 全局读路径命中？','V2 的历史记录有 6144 次 TMA、990 次 global load 和 196608 次 shared load，LSU global load 为 990 sectors、lookup hit 为 880（88.89%），对应少量标量等路径。headline L1/TEX 49.92% 的分母与这两个窄计数不同。不能只由这组数断言所有地址/所有架构上的 shared 命中如何计入总体指标。查原指标的单位、pipe、space、op 与 sector，再归因给传输。')
define('fa-vendor',T,'移植旧 flash_attn.cute 时哪些导入阻断了编译？','在该 4.4.2 集群，依次缺 ampere_helpers、get_smem_capacity_in_bytes、PipelineUserType 的 utils 导出，再遇私有 _PipelineOp，而该版本在原位置用 PipelineOp。项目在三个 shim 后停止；后续需多少改动并未测出。旧 checkout 有 15 个 Python 文件，后来的示例还引入 quack/helpers 等依赖；两处行数 3186 与 2908 的计数范围不明。先核确切修订和 wheel 的 Python/Torch/CUDA 组合，或共同固定 CUTLASS 与 FA 并试导入及编译；单一 pip 镜像当时无匹配包只说明该环境。')
define('fa-dispatch',A,'vLLM 的 SM120 调用为何需要另查实际分派？','该 BF16 causal GQA 样例的 vLLM 调用完成并产生对应形状，可作数值参考。约 99 µs 是作者把约 100 MB 除以 1010 GB/s 的内存估算，未计 attention 计算；1645.72 µs 与该数的比值约 16.6，不能证明选中了通用 fallback。需要固定二进制、实际 kernel 名与 ISA/调度路径才能确定。SM120 这条实现按 warp MMA 和本卡可用 shared 做 tile 选择，不能直接搬 SM90 WGMMA 或 SM100 TMEM 的实现。')
define('fa-plan',T,'将量化移进 attention epilogue 还需要验证哪些条件？','原方案保留主循环，从 FP32 acc_O 得到 BF16，再加载 gate、逐组取 amax、打包 e2m1 并写 scale。计划在 sV 死亡后复用空间放 32 KB sGate；宣称活跃峰值 64 KB 须用真实生命周期、对齐及 per-block 限额验证。约 130/200 µs、9–14× 都是估算。独立 non-warp-spec 方案假定 16 warp 共享一个 pipeline，或各用自己的 barrier storage。group 大小按线程解释；是否能到齐须用实际 producer、consumer、phase 与 expect_tx 字节核对。另一 GDN 实验中的单 pipeline 全员方案发生挂起，不能作为本算子的运行结果。')
define('fa-sweep',A,'固定 K 的六个长度分别通过了什么验收？','Stage 4 在 512/1024/2048/4096/8192 报 bit-exact，6144 报 rel_err≈1.6e−4，门限 5e−3。原表的 event P50 为 56.4/54.7/61.0/67.4/129.1/163.0 µs，各行 end-to-end 为 1.26/1.65/1.85/1.61/1.55/1.43×，全窗跨度是 **1.26–1.85×**。单独 epilogue 在 512 仅 0.90×；“Stage 0 sum”与“fused-epilogue speedup”分母不同，不能互除代替相应对照。计数带宽 566→1031 GB/s，相对 1099 GB/s 为 51.5%→93.8%。原先另提的变 K、M=1/128 和非整齐尾部并无这六项的验收。')
define('dsl-annotations',T,'4.4.2 的 SharedStorage 如何进入 kernel 作用域？','该例的 @cute.struct 依赖真实 MemRange 类型注解，延迟字符串注解导致类定义时拒绝。使用在函数执行时建立的 struct 工厂，保留 MemRange 的长度和 Align，随后经词法作用域/实例字段供设备 kernel 引用；直接把 struct 类作为 Constexpr 实参仍在动态 SSA 转换处失败。此观察限定原 4.4.2、driver 580.105.08、SM120 路径。')
define('dsl-staticargs',T,'4.4.2 的 tile 除数和编译后实参怎样区分？','原 cute.ceil_div(padded_M, Int32(N)) 在 derefine 合法化失败；静态 tile 大小给 Python 整数，动态 M 继续传动态值。另一个错误是把 11 个编译输入全带入只收 8 个动态输入的 warm callable。原 launcher 中三项 Constexpr 已固化；调用编译产物时传 tensor/动态 Int32，并在新库版本重验。')
define('moe-input',M,'INT32 路由的验收要同时检查哪些输出？','原 RTX PRO 5000 路径用 topk_ids[T,8]，E=256，−1 表示空槽，输出包括专家前缀、分组 GEMM 尺寸、blockscale offsets 与 a_map/c_map。对每个有效原槽 i 核 a_map[c_map[i]]==i/8（整数商），另按专家比较无序 token 多重集，允许原子调度改变同专家的排列。不同章节的 48/72 GB 卡容标签须回到各自实验；此例的 INT32 scatter 无 MMA 或集群指令的硬件覆盖含义。')
define('moe-dispatch',M,'topk_length 在 32768 两侧使用哪种 histogram？','该版 graph 捕获路径用 load_inline 的 CUDA C++。T×8≤32768 走单 CTA 1024 线程，大于该值走两个 8 CTA×1024 线程 kernel。早期 128 线程私有计数约 66 KB，改为 256 个 32 位 shared 计数后减少合并；当时的 CuTe 调用捕获到空图，不能据此外推所有 DSL 版本。T=6144，V6 graph 28.70 µs，对照 vLLM graph 34.85 µs；其 25.98+17.25=43.23 µs 是 NCU 两个 kernel 的另一窗口。V4 全局原子方案回退，V5 int4 加载仅写过、未验证。')
define('moe-offsets',M,'如何让 a_map 与 c_map 使用同一次 rank？','V7 把 0–255 留给专家计数，256 给 arrival，257 给 ntok，258 起放 8×256 个 CTA/expert base。scatter 的 local_rank 用 shared atomicAdd，global_rank=base[cta,e]+local_rank，再以同一个 rank 写 a_map 与 c_map。T=6144，V6→V7 graph 28.70→24.62 µs，缩短约 14.2%。排序方案若分别沿竞态顺序与稳定排序写两个 map，会破坏 roundtrip。')
define('moe-hist',M,'四份直方图为何让可发射 warp 增加、总时长却接近不变？','V9 的副本索引为 warp_id & 3，先分别累加，再将四项合回 local_cnts[e]；4×256×4 B=4 KiB，加合并缓冲 1 KiB。四份逻辑数组不是四组互不冲突的物理 bank，32 个硬件 bank 与 256 个专家也是不同量。Eligible warps/scheduler 0.31→0.47，warp cycles/issued instruction 49.33→44.11，issued instructions 多 19.8%，Barrier 仍约 45%；graph 24.62→24.61 µs。')
define('moe-tradeoffs',M,'Warp 聚合、排序、提前退出各在哪个量上退化？','T=6144 的试验中，V8 聚合同 warp 少量重复 key 后，wavefront 比率 68.52%→68.57%，耗时 30.65 µs。V10 让 a_map 连续却使 c_map 分散，issued instructions 101888→590288，未合并 sectors 41083→42996，耗时 34.83 µs。V11-A 让 warp 1–31 在首个 barrier 后退出，occupancy 64.59%→20.77%，long scoreboard 48.42%，耗时 30.78 µs。老 NCU 的规则估计不能相加推导收益；16/32 CTA、另拆 histogram 和混合重构均未验收。已测 T 集含 1 到 6144 的十二个离散值，并非该区间的每个整数。')
define('gdn-decode',G,'T=1 的 GDN 为什么按 V 分给 warp？','每 CTA 取 n、hv 和 V chunk，归一化 Q/K，状态乘 exp(g)，算 hk=stateᵀk 及 v_new=β(v−hk)，以 k⊗v_new 更新状态后输出 stateᵀq 和 ht。FP32 状态每次均读写。V3→V5 分 K 后寄存器降到 40、占用从 38% 升到 96%，但三次跨 warp shared 归约使时间达 409 µs。V6 按 V 分离使归约留在 warp 内，约 389 µs；V1/V2/V3 为 396/395/395 µs。')
define('gdn-cache',G,'T=1 时何种地址与等待顺序满足 V13 的 128 位 cp.async？','V7 连续 2 个 FP32 只有 8 B，V8 的 4 个有 16 B。先核真实指针与行步长的 16 字节对齐，再对 from_dlpack 声明 assumed_align=16；切片偏移仍要单验。CopyG2SOp 的 GLOBAL 模式用 128 位 cp.async，commit 后做独立 Q/K/V 加载与 L2 norm，再 wait_group(0)、CTA barrier、shared→register。V9 的 64 位形式被该版本拒绝，V10 的手动 mbarrier 挂起，V11 标量 cg 却耗 637 µs，V12 遇 IR 索引约束。L1 旁路仍允许 L2 服务，不保证流量全来自 DRAM。')
define('gdn-window',G,'GDN decode 在哪些 batch 与 FLA 相当？','V13 在 B=32/64/128 报 122/246/491 µs，对照 FLA 为 120/247/494 µs；在 B=1/8 则为 55/54 对 29/30 µs。约 1040 GB/s 除以独立拷贝 1032 GB/s 可略超 100%，NCU 的 Speed-of-Light memory throughput 百分数用另一个分母，也不能代替具名 DRAM 指标。V14 抽象 CopyOp 未完成，V15 改 ht store 仍为 246 µs，V16 加倍 BV 为245 µs，V17 改归约为246 µs，V18 在向量提取后遇非法指令。改宿主启动或全量 TMA 是后续设想；该表只验收作者所列工况。')
define('chunk-input',G,'chunk GDN 的三段工作和状态比较如何定义？','B=1,T=6144,H=16,HV=32,K=V=128，BF16 输入与输出、FP32 累加与状态。基线每次执行 K0 的 Q/K 归一化与 KK、K_inv 的 Neumann inverse 与 gated QK、K1 的顺序 chunk 扫描并融合输出。directional 输入、output_final_state=True、同进程 FLA、无预处理缓存；输出和 final_state 分别核。V113 P50 0.5316 ms 对 FLA 约 0.804 ms，rel_err 0.009174309，state_rel_err 0.00399448。旧 V31 或无 final_state 的读数不能代替这个窗口。')
define('chunk-feeders',G,'K1 的访存、活期与 Neumann 运算怎样配合？','先将 t 外置减少跨 v 的 K/decay 活区，chunk-O 融入 K1 保留 acc_qS；BF16 的 128 位 cp.async 每组 8 元素，K=128 加 8 的 stride 保持行首对齐，使用 (B,H,T,K) 子视图。小 tile 的 TMA/warp-specialization 增加协议成本。M 与 GQK 成对 staging，V 也继续 staging。V19 用 LDSM 喂 MMA，随后四个 state fragment 驻寄存器，R2S/STSM 逐步替代标量 store，直接输出 32-bit 通过，原布局的 64/128-bit 未通过。V29 0.6859 ms，V30 改直接全局 V 虽正确却为 0.7200 ms。')
define('chunk-reuse',G,'何时可改乘法结合顺序、复用 B 并使用 Bx2？','V31 将 Σ(K·decay)·v_new 改写为 ΣK·(decay·v_new)，保留状态累加与 FP32 参考检查，省掉 K-decay scratch；转置 sK 须匹配 transpose=True LDSM atom。V113 对同一 kk 的 K*S/Q*S 复用 sS 的 B，对四个 state 片段复用 sNK_A 的 B。T=6144 非尾用 Bx2，尾部/STATE_SPLIT 用独立 B4 launcher；把两种 atom 放入同一条件选择时 T=50000 出错。GLOBAL→STREAMING 的 rel_err=0.01662843 超过 0.01。')
define('chunk-time',G,'剩余延迟能从 NCU 和 nsys 分别读出什么？','K1 的 256-block 网格、128 threads、72 regs/thread、30.46 KiB 动态 shared、0.78 waves/SM 配合串行 chunk 扫描。V122 计数窗 K0 的 DRAM 带宽约 908.50 GB/s，K1 的 L2 流量 1.62 GB、命中 91.32%、约 2.87 TB/s。NCU 重放时长不能代替严格 P50 或 nsys 的同次调用时长。TMA 后续 harness 在计时前因 misaligned address 失败且缺 final_state；为 M/GQK 改 L2 access window 的三个正确试验为 0.5737/0.5805/0.5759 ms，均慢于接受版本。更宽写回和跨 chunk 的前缀算法尚需另验。')
cases={
'sm120-fused-fa-epilogue-nvfp4-bf16-optimization':[(25,'fa-delivery'),(56,'fa-traffic'),(73,'fa-l1'),(85,'dsl-annotations dsl-staticargs'),(103,'fa-vendor'),(112,'fa-delivery'),(124,'fa-dispatch'),(143,'fa-plan fa-vendor'),(166,'fa-plan'),(181,'@fa-plan'),(216,'fa-delivery fa-traffic fa-plan'),(237,'fa-sweep'),(246,'@fa-sweep'),(286,'fa-sweep'),(999,'@fa-sweep')],
'cute-442-vendor-flash-attn-pitfalls':[(71,'fa-vendor'),(999,'@fa-vendor')],
'sm120-flash-attn-vllm-no-fast-path':[(51,'fa-dispatch'),(999,'@fa-dispatch')],
'sm120-tma-warp-spec-pitfalls':[(105,'dsl-annotations'),(171,'dsl-staticargs'),(999,'dsl-annotations dsl-staticargs')],
'sm120-moe-data-prep-optimization':[(49,'moe-input'),(74,'moe-dispatch moe-hist'),(133,'moe-dispatch'),(157,'moe-offsets'),(175,'moe-tradeoffs'),(200,'moe-hist'),(293,'moe-tradeoffs'),(314,'moe-dispatch moe-offsets moe-hist moe-tradeoffs'),(999,'@moe-input')],
'sm120-moe-data-prep':[(21,'moe-input moe-dispatch'),(44,'moe-dispatch'),(73,'moe-offsets'),(104,'moe-hist'),(126,'moe-tradeoffs moe-dispatch'),(999,'@moe-input')],
'sm120-moe-data-prep-pitfalls':[(999,'moe-tradeoffs moe-dispatch')],
'gdn-decode-pitfalls':[(999,'gdn-decode gdn-window')],
'sm120-gdn-decode-cpasync-cache-mode':[(4,'@gdn-cache'),(66,'gdn-cache'),(86,'gdn-window gdn-cache'),(999,'@gdn-cache')],
'sm120-gdn-decode-fp32state-bf16qkv-optimization':[(56,'gdn-decode gdn-window'),(89,'gdn-decode'),(146,'gdn-cache'),(218,'gdn-window'),(242,'gdn-cache gdn-window'),(999,'@gdn-window')],
'sm120-gdn-chunk-fwd-bf16-neumann-optimization':[(56,'chunk-input chunk-reuse'),(128,'chunk-input chunk-time'),(202,'chunk-feeders'),(223,'chunk-reuse'),(242,'chunk-input'),(289,'chunk-reuse'),(332,'chunk-time'),(351,'chunk-feeders chunk-reuse chunk-input'),(999,'@chunk-input')],
'gdn-chunk-fwd-pitfalls':[(14,'chunk-input'),(999,'chunk-feeders chunk-reuse chunk-time')],
'ncu-rule-est-speedup-meta-rules':[(999,'@moe-tradeoffs')]}
def run():
    outfile='r16_a2_old_sm120_final.tsv.gz'
    todo={int(r['r13_line']) for n in ['r16_a2_old_open.tsv.gz',outfile] if (D/n).is_file() for r in rows(n)}
    accepted=[];links=defaultdict(set);skip=delegated_old()
    for q in rows('r16_scope_max2_old_tasks.tsv.gz'):
        k=int(q['r13_id']);p=q['path'];f=Path(p).stem
        if k not in todo or k in skip or f not in cases:continue
        a,b=int(q['start']),int(q['end']);bl,ls=original('@old',OLD,p);piece='\n'.join(ls[a-1:b])
        assert bl==q['blob'] and digest(piece)==q['source_sha256']
        mapped=next(names for end,names in cases[f] if a<=end);syms=mapped.lstrip('@').split()
        role=mapped.startswith('@') or (bool(re.search(r'\]\(.*\)',piece)) and bool(re.match(r'^\s*(?:[-*]|\[)',piece)) and b-a<4)
        targets=[]
        for key in syms:
            pg,title,body=facts[key];targets.append(pg+'#sm120-source-'+key);links[key].add((p,a,b))
        if f=='gdn-chunk-fwd-pitfalls' and 644<=a<=663:
            ns=[1,2,3,4,6,7,8,2,9,10,12,13,14,16,17,18,21,22,23,25]
            targets=[G+'#old-gdn-chunk-fwd-pitfalls-'+str(ns[a-644])]
        accepted.append((k,p,bl,a,b,q['source_sha256'],ROLE if role else READ,' | '.join(targets),'本章的版本、工况与原作者证据：'+'／'.join(facts[x][1] for x in syms) if not role else '作者版本、文件/试验登记或导航；主问题另有完整测窗与来源。',ref('@old',OLD,p,a,b)))
    for key,rs in links.items():
        pg,title,body=facts[key];by=defaultdict(list)
        for p,a,b in sorted(rs):by[p].append((a,b))
        src=' · '.join('['+Path(p).stem+']('+ref('@old',OLD,p,min(t[0] for t in v),max(t[1] for t in v))+')' for p,v in by.items())
        wiki_section(pg,'sm120-source-'+key,title,body+'\n\n'+src)
    assert len(accepted)==495,len(accepted)
    save(outfile,'r13_line path blob lo hi sha256 status primary reason source_url',accepted)
    print(len(accepted))
if __name__=='__main__':run()
