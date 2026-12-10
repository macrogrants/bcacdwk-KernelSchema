from r16_a2_core import *
P='profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-capture-and-replay.md';H='profile/nsight-compute/nvidia-sm90/2025.1.1.0/h100-pcie-throughput.md';S='programming/cuda-cpp/sm120-serving-and-pipeline-controls.md';G='programming/cute-dsl/sm120-state-and-copy-controls.md'
def run():
    src={int(z['physical']):z for z in rows('r16_a2_profile_material.tsv.gz') if 'sections' in z['table']};result={}
    def take(ns,st,ad,why):
        for n in ns:
            if n in src:assert n not in result;result[n]=(st,ad,why)
    def item(ns,p,tag,title,body):
        refs=defaultdict(list)
        for n in ns:
            if n in src:r=src[n];refs[r['path']].extend([int(r['first']),int(r['last'])])
        links=' · '.join('['+Path(f).name+' 原位置]('+ref('@old',OLD,f,min(v),max(v))+')' for f,v in refs.items());ad=wiki_section(p,tag,title,body+'\n\n'+links);take(ns,READ,ad,title)
    take([245,246,261,262,263,264,267,268,269,270,271,272,273,274,275,292,293,295,308,309,311,312,313,315,318,319,321,338,345,346,353,354,355,356,361,363,374,541,542,554,558,562,568,569,572,576,577,580,581,589,592,593,594,595,602,607,613,614,615,667],ROLE,'','原句为工具、文件、版本、计划、章节或相应结果表的引导。该源坐标不含单独的采集结果；实质后继区间独立核。')
    take([357],OUT,'','论文自陈无 NCU roofline、FP8/INT8，使用单 GPU 四层代理；该句只界定没有取得的报告。')
    item([193,194,208,209,210,*range(278,292)],G,'gdn-streaming-counters','GDN decode 的高 L1/L2 命中能证明 DRAM 已饱和吗？','作者在 SM120 的 T=1 状态窗观察原路径 L1 hit 约 81%，约 411 GB/s、L2 throughput 约 96%、DRAM 仅约 34%。流式大数据和可复用的小 scale 应拆开；提高 L1 hit 不一定增加 HBM 带宽。明确 128-bit 对齐后使用合适的 cp.async GLOBAL 路径。V13 的 Max BW 约 87.7%，将 BV=8 改 16 后约 87.24%，L1 hit 33%→53%、wall 近似。旧项目的 L2 >95%、DRAM <50%、L1 >50% 属该 case 的排查条件。进一步调内联向量读取预计可多 1–3 个百分点，是待验估计。')
    item([197,198,199,247,248,249,250,251],S,'nvfp4-production-window','C2 decode 的 Split-K 如何与 vLLM 真实 CUDA Graph 对齐？','旧例 C2 为 M=1、N=5120、K=8704 或 17408。未拆 K 时有 160 个输出 CTA，拆到 640 可改善并行；另一变体保留 S=8、tile_n=8，将每个 split 的小 B TMA 改成每 K block 一个 CTA 级 3D 请求，graph 窗约 43.8 µs/call。与同次 b12x C2 比较时须计第二步 reduce、workspace 和完整输入。冷 cache 或 tight loop 的胜负不直接给出生产 token 时间。')
    item([253,254,255,256,257,258,259,260,265,266,310],S,'fa-fused-quant-traffic','融合 epilogue 的 memcpy 上界和 TMA 次数如何复算？','旧 SM120 案例 V0 读 100.66 MB、写 14.16 MB，共 114.82 MB；与同规模 D2D memcpy 1,099 GB/s 比，作者报 1,010 GB/s 即约 91.9%。M=6144、K=4096 的 event 88 µs、NCU 103.58 µs 各有时间窗。V2 的 384 CTA×8 col_chunks×2 buffers=6,144 条 TMA；global LSU load/sector 990，其中 hit 880，shared load 196,608。不能把总 L1/TEX 的约 49.92% 或 49.93% 当作 TMA 路径的命中率。另有 ≤130 µs 的计划，77 MB/1,099 GB/s 的约 70 µs 是流量下界。')
    take([276],READ,G+'#old-gdn-chunk-fwd-pitfalls-25','计数 pass 的 K1 Duration/152.45 MB 与 nsys 单次窗各自核。')
    take([277],READ,G+'#old-gdn-chunk-fwd-pitfalls-26','要核完整 output/final_state 與原时间边界。')
    item([294,296,297,298,299,300,301,302,303,304,305,306,307],S,'moe-versioned-counter-windows','同样 T=6144 时，MoE prepare 的哪个百分比对应哪个版本？','V3 只有 1/110 SM 工作，作者报 SM Busy 0.20%、No Eligible 76.68%、L1/TEX 59.80%。V6 的 NCU 合计 43.23 µs，对 V3 的 56.10 µs；其 scatter 由 8 CTA×1024 threads 争用 global_offsets，No Eligible 90.28%。V7 graph 24.62 对 V6 28.70 µs，NCU 合计另为 36.67 对 43.23 µs。V9 graph 24.61、NCU 36.86 µs。V8/V10/V11-A 分别试 warp 原子聚合、排序与 barrier 重排。27.52%、48.85%、45.27% 是规则估算，不等于 68.4% 不合并 sector 或 wall 改善。')
    take([314,326,327,328,329,330,331,332,333,334,335,587,588],READ,P+'#counter-diagnosis-map','结合原对象的 SM、DRAM、bank、spill、等待与驻留选择下一项 A/B。')
    take([316,317],READ,'programming/cuda-cpp/stream-event-and-validation.md#host-scalar-vs-shape','该 B200 原例中 GPU 标量引入串行等待而 shape 属宿主元数据。')
    item([320,322],P,'old-overlap-interpretation','compute 和 DRAM 都低时是否应该继续增加 stage？','旧文的两版 GEMM 两项吞吐同时低，需分别检查尾波、issue 和数据准备。另一个 B200 笔记在 128×256×64 tile 下 AB stages 上限 4，以供数窗 512 cycles 估 (4−1)×512=1536 cycles。该模型与实测 stall、TMA/barrier 和常驻 CTA 各有分母，新增 stage 还受每 CTA 动态 shared 限制。')
    item([323,339,340],P,'counter-permissions-and-activity','时间线可用时，PM 计数为什么仍可能空缺？','原作者在 Modal 环境可用活动/墙钟追踪，但内核驱动限制非管理员的硬件计数；Verda 的对应 B200 作业可读计数。保留真实错误与采集环境，不能从活动时间推出缺失的 PM 字段，也不可把一台机器的权限限制推成产品永久缺少该能力。')
    item([336,337,341,342,343],'hardware/nvidia/B200_hardware_datasheet.md','fa4-dual-cta-counters','双 CTA 的 shared 预算错误怎样同时影响 wall 与 NCU？','旧 Verda B200 的 LoRA shared 被多计约 16 KB，挤压主路 stage；按 CTA group 再分摊一次，作者报生产 shape 566→1685 TFLOP/s、MFU 4.2%→16.9%。相同 launch 的 NCU Duration −31.2%、SM 吞吐 +11.99 个百分点、SM Active Cycles −36.3%。UTCQMMA 的精度 ops-path 与 HMMA subpipe active cycles 是两类量；sm__pipe_tensor_subpipe_hmma_cycles_active.avg.pct_of_peak_sustained_active 并不等于某种精度的指令条数。')
    item([344],'programming/ptx/historical-techniques.md','r2p-mask-boundary','R2P 的静态列掩码怎样配到下游条件？','旧示意按 -1 << col_lim 构造列掩码，R2P 一次抽取 16 个 predicate。先按边界核对哪一位代表可见列、是否反相，再跟随使用 predicate 的 masked value。源级 mask/where 的生成顺序本身不能给出 wall。')
    item([347,348,349,539,540,543,544,545,546,547,548,549,553],H,'tool-layer-and-lineinfo','由 NVTX 的命名范围如何追到实际生成的 SASS？','Kineto 用算子、shape、分配与 activity 确定热段，NVTX 提供范围。Nsight Systems 对齐 CPU、GPU 流及传输，再用 NCU 看一个 action 的 occ/roofline/stall。CC7.0+、CC9.0/TMA 等旧表标签仍需目标版本实际查询。以 nvcc -O3 -lineinfo -arch=sm_90 为例，行号需与同一 cubin 和报告配对；Linux perf 的 fabric 事件不能取代 kernel 级 PM 字段。')
    item([358,359,360,364,365,366,367,368,369,372,373,555,556,557],H,'logical-and-physical-memory','LDL、L2 sector、DRAM 字节与模型带宽各能证明什么？','同一 launch 的物理 DRAM 读写总字节除以秒得到 B/s，再除 10⁹ 得十进制 GB/s。逻辑字节率、L2 sector 数和 dram__throughput.avg.pct_of_peak_sustained_elapsed 不能共用分母。LDL 表示线程 local 空间访问，局部数组、栈与 spilling 均可能产生，需 ptxas 和同窗流量对照。作者在 Liger N=65K 见约 3→2 TB/s，结合 SASS 提出 spill 解释。另一个 persistent case 的 L2 hit 从 61.11% 变为 52.93%，绝对差 8.18 个百分点；需同时核访问顺序和工作集。')
    item([559,560,561,563,564,565,566,567,574,575,578,579],P,'latency-timeline-hints','怎样区分无工作提交、短 launch 间隙和 kernel 内吞吐不足？','在 system timeline 查 kernel 间距、CPU 与复制活动，再看同一实际 action 的 SM/DRAM 数据。旧服务用间隙 >15%、Memory >80% 或 5–10 µs 的短 kernel 间隔作线索；阈值与 Prometheus/py-spy/PyTorch 等开销都依采集配置。nvidia-smi GPU busy 与设备内 occupancy/Tensor active 的分母不同。合并 KV store 或用 gputrc2graph 聚合时间线，仍要保留 rank、流和原始工作负载。')
    item([571,573,582,583,584,585,586,605,606,608,618,*range(623,644),645,646,647,648],H,'verified-hopper-stall-terms','Hopper 的 launch 模型、wavefront 和 warp stall 有哪些常见误读？','-o 指定 .ncu-rep，未指定 -o 的 CLI 仍可显示结果。固定 skip=10 也可能采到 aten/cat；先核实际 kernel/action。launch__registers_per_thread、静态/动态 shared 属 launch 资源，实测 occupancy 查 active warp 的原时间分母。shared load/store wavefront 是处理批次，一次请求可能产生多个。sum 指令数另除同窗时间/周期才能得率。\n\nLong Scoreboard 不唯一指向 DRAM miss，Short Scoreboard 不唯一指向 shared 冲突；Wait 是固定延迟执行依赖，Barrier 是另一类；Not Selected 是已 eligible 却没被选中，不能单凭此项推断 occupancy 不足。Math Pipe Throttle 与 MIO Throttle 是相应发射/队列背压。tile swizzle 应对齐实际 L2 sector、其 hit 子分母和 DRAM 实际读字节。 [NCU 原版 stall 定义](https://docs.nvidia.com/nsight-compute/2025.4/ProfilingGuide/index.html#warp-stall-reasons)')
    take([78],READ,'hardware/amd/MI300X_hardware_datasheet.md#rocprof-output-roles','该例请求 rocprofv3 --stats；实际是否含 kernel 统计须依该版本的输出核验。')
    take([195],READ,P+'#ncu-rule-multiple-stalls','多种 stall 的规则估值与同一形状的 wall 分开。')
    take([207],READ,G+'#old-gdn-chunk-fwd-pitfalls-25','计数 pass 与 nsys/严格基准属不同窗。')
    out=[]
    for n,(st,ad,why) in sorted(result.items()):
        q=src[n];out.append((q['table'],n,q['old_id'],q['path'],q['blob'],q['first'],q['last'],q['sha256'],st,ad,why))
    save('r16_a2_profile_tail.tsv.gz','table physical old_id path blob lo hi sha256 status primary reason',out);print(len(out))
if __name__=='__main__':run()
