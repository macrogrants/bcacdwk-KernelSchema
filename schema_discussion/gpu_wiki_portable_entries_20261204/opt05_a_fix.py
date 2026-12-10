"""Apply R05 source-checked prose and window corrections to the archived R04 candidate."""
from opt05_a_scan import *
import ast, io, tarfile, posixpath, difflib
before=tarfile.open(D/'opt05_a_before.tar.gz')
pages={str(q.relative_to(P)):before.extractfile(str(q.relative_to(P))).read().decode() for q in paths if q.suffix=='.md'}
headrows=tsv_file(D/'opt05_a_heading_scan.tsv')
heading_changes=[]
qchar=chr(96)
def tt(s):return qchar+s+qchar
def rel(path,target):return posixpath.relpath(target,posixpath.dirname(path))
def numpath(i): return next(k for k in pages if f'/E{i}-' in k)
def fixline(s):
    exact={
        '版本／格式／合同，数值及单位见原事实':'',
        '格式／版本信息，数值及单位见原事实':'',
        '。 ,451–485,500–509,1051–1071，保留':'。',
        '。 同文 L3,58–65，保留':'。',
        '。 same doc，corroborating cluster rows benchmarks/，保留':'。',
        '。 规格或系统对照见。':'。',
        'HGX 单 GPU 1.8 TB/s 另见，芯片端口能力':'HGX 单 GPU 的 1.8 TB/s 是芯片端口能力，',
        '，按 的双向合计并假设两向相同':'，按厂商双向总值并假设两向相同',
        '，回原子 /measured_via':'',
        '。 直接 DRAM 计数的对照另见。':'。总线字节取同次运行的 DRAM 计数。',
        '、依赖延迟主参见。':'，以逐宽度依赖链为对照。',
        '，依赖延迟主参见。':'，以逐宽度依赖链为对照。',
        '见 Fig.1 与，GB203 名称来自同文表 I。':'图 1 和第 IV.A 节给出计时定义。GB203 名称见设备表 I。',
        '流量层回原图':'流量层级未单列','流量层需回原图':'作者未单列此持续读写的实际流量层级',
        '按同步原语及线程/CTA 范围回到原行，含发射、完成和 ID 容量等不同量。':'按线程与 CTA 的参与范围分别解释发射、完成和屏障 ID 容量。',
        '频率和计数单位需逐项查原探针。':'不同传输的频率和计数单位由各自的计时窗口决定。',
        '须回具体类型和编码合同':'取决于描述符类型和编码',
        '同一研究机报告、原 CSV 与重导入一致，设备级字段 表内字段的 CSV 单位行为空。':'份报告来自同一台机器；这些设备字段没有附单位。',
        '核型号、是否取默认、可配置上限及部署条件后方可进入卡页。':'预设值依目标标签而定，实际资源还受设备与函数配置影响。',
        '查同机。':'由该机运行时确定。','须由该机运行时确定。':'由该机运行时确定。',
        '汇总见 （行 2–19 的 '+tt('mean_gbps')+'）。':'。',
        ' · '+tt('analysis/'):'','，原 样本未发布，相关 独立微测 测量按方法保留':'，该次原始样本未发布',
        '· 注册摘要 · 作者来源记录':'· 作者摘要',
        '，field also cites · ·':' ·',' field also cites · ·':' ·',' · · ':' · ',
        'same doc，corroborating cluster rows benchmarks/，保留':'同一设备说明',
        '独立微测 以':'独立冷 DRAM 微测以','原机':'实验机',
        ' · [2 cta]':' · [2 CTA]',
    }
    for a,b in exact.items():s=s.replace(a,b)
    s=s.replace('，不能直接填 peer-to-peer 有效 BW','，单个 peer 拷贝的有效带宽由运行窗口决定').replace('，，','，')
    if '其具名工具、选项或计数包括' in s:
        s=re.sub(r' 固定原节为 [^。]+。','',s)
        s=re.sub(r'其具名工具、选项或计数包括 ([^。]+)。',lambda m:'可用的采集项包括 '+', '.join(v for v in m[1].split(', ') if not re.fullmatch('-+',v))+'。' if any(not re.fullmatch('-+',v) for v in m[1].split(', ')) else '',s)
    return s.replace('。 。','。').replace('。 ，','，').replace('。 |','。 |')
named_head={'lds-xor':'每一行怎样用 XOR 重排列号？','lds-bank-groups':'LDS bank 与每次读取的布局','roofline-model':'软件模型采用的计算与带宽峰值','software-device-assumptions':'库使用的容量与编译目标','fma-rn-bf16x2':'每条打包 BF16 FMA 有多少元素操作？','ex2-approx-f32':'指数近似的依赖与差分计时','fence-sc-cta':'单 warp 无争用的 fence 斜率','lds-instruction-ratio':'72.7% 的 LDS 指令比以什么为分母？','static-export':'导出 AMDGCN、MLIR 与运行时性能数据','dispatch-selection':'选择同一次 dispatch 与采集工具','validation':'固定形状的正确性与计时检查','roofline-and-utilization':'从算术强度和每 CU 工作量估计利用率','cu-utilization':'工作块、资源与 CU 利用率','instruction-trace':'按 dispatch 和 ISA 分摊采样','historical-comparisons':'同次基线、版本和计时分母','tile-roofline':'tile 的算术强度与 CU 占用','trace-identity':'系统 trace、PMC、ATT 与 NCU 的采集范围','whole-kernel-denominator':'255 至 1,476 TFLOP/s 的各阶段与分母','matrix-dependency-latency':'矩阵操作依赖链的完成周期','matrix-type-and-opcode':'各精度的 PTX 与 SASS 对照','matrix-shape-and-accumulation':'矩阵形状、累加与输出类型','stream-triad-working-sets':'STREAM triad 的工作集与字节口径','working-set-bandwidth-summary':'跨工作集的有效带宽','working-set-protocol':'缓存与 DRAM 的工作集和计时方式','leet-hgemm-summary':'同一板型上的 HGEMM 与 cuBLAS 比值','leet-attention-shapes':'按 B、H、N、D 读取 attention 速率','decompression-formats':'100 MB 输入的解压吞吐与延迟','comparison':'跨架构规格对照','architecture-comparison':'架构资源与支持的指令'}
explicit='architecture-comparison lds-bank-groups roofline-model software-device-assumptions comparison library-capacity quack-hadamard-roof inflight-bandwidth-estimate flashmla-dense-roof flashmla-published-shapes flashmla-kv-bytes dfma-launch-gate mig quack-mixed-reduction quack-service-compare leet-attention-shapes leet-hgemm leet-hgemm-summary leet-sgemm-headline comparative-precision compiler-target clock-and-peak system-and-board fp4-payload reduction-hierarchy hadamard shared-bank-mapping reduction-width shared-ceiling'.split()
for r in headrows:
    p,f,h=r['page'],r['id'],r['actual']
    choices=ast.literal_eval(r['candidate']); old=choices[0][0] if choices else ''
    if '/h100/' in p and ('E21101' in p or 'E21103' in p):continue
    use=f in explicit or f.startswith('software-target-presets-') or f in ('fma-rn-bf16x2','ex2-approx-f32','fence-sc-cta')
    if re.search(r'/E(?:2150[1-4]|2100[1267])-',p) and f not in ('measurement-conditions','paper-working-sets') and (old or f in named_head):use=True
    if not use:continue
    new=named_head.get(f,old)
    if f.startswith('software-target-presets-'):new='软件目标预设的 '+f.removeprefix('software-target-presets-').replace('-','_')
    new=new.replace('原架构对照','架构资源对照').replace('旧章','研究记录').replace('旧文','说明').replace('旧标题','报告').replace('旧笔记','技术笔记').replace('旧规格','规格表')
    if not new or new==h or ('paper ' in new and f not in named_head):continue
    pages[p]=pages[p].replace('<a id="'+f+'"></a>\n\n## '+h+'\n','<a id="'+f+'"></a>\n\n## '+new+'\n',1)
    heading_changes.append((p,f,h,new))
for p,t in list(pages.items()):
    t='\n'.join(fixline(s) for s in t.split('\n'))
    t=re.sub(r'原记录未给 compute_capability, sm_arch','采用 AMD 的 gfx 目标命名',t) if '/amd/' in p else t
    t=t.replace('，sm_arch=None，cc=None','')
    t=t.replace('reference-projects/FlashMLA-for-sail（库或项目条件），reference-projects/FlashMLA-for-sail','FlashMLA 的 PPU 稠密解码、稀疏解码及稀疏预填实现').replace('reference-projects/FlyDSL（库或项目条件），reference-projects/FlyDSL','FlyDSL 的 AMD 实现').replace('reference-projects/tilelang/3rdparty/tvm（库或项目条件），reference-projects/tilelang/3rdparty/tvm','TVM 目标注册函数').replace('reference-projects/composable_kernel','Composable Kernel 的 AMD 示例')
    t=t.replace('raw engine=tensor-core，provenance=architecture-analysis','历史架构表的矩阵分类').replace('raw engine=cuda-core，provenance=architecture-analysis','历史架构表的分类，具体执行路径以对应指令为准')
    t=t.replace('板型未给）（库或项目条件），Composable Kernel 的 AMD 示例','板型未给），Composable Kernel 的 AMD 示例')
    # Strip only standalone source-navigation rows whose entire answer was the acquisition process.
    t='\n'.join(l for l in t.split('\n') if not any(z in l for z in ('方法、探针或资料导航，原数字按关联探针键核。','规格内的落盘约定只说明作者内部材料的来源。','用旧探针锚点交叉检查方法偏差。',' · 旧索引导航','流水加深设计笔记，量值需回各 probe 或同机工况。')))
    t=re.sub(r'^\|[^\n]*\|\n\|(?: *[-:]+ *\|)+\n(?=\n|\Z)','',t,flags=re.M)
    # Source-only registry ID cells formerly shown as a dash; remove the column only in whole tables where every such cell is empty.
    def table(m):
        ls=m[0].splitlines(); cc=[l.strip().strip('|').strip().split(' | ') for l in ls]
        if len(cc)>2 and len(cc[0])>1 and all(len(c)==len(cc[0]) and c[0]=='—' for c in cc[2:]):
            return '\n'.join('| '+' | '.join(c[1:])+' |' for c in cc)
        return m[0]
    t=re.sub(r'^\|[^\n]+\|\n\|[ :|-]+\|\n(?:\|[^\n]+\|(?:\n(?=\|)|(?=\n|\Z)))+',table,t,flags=re.M)
    t=t.replace(' 版本／格式／合同，数值及单位见原事实','')
    t=t.replace(' | 只保留字段定位 |',' | 数值未公开 |')
    pages[p]=t
def edit(i,a,b):
    p=numpath(i);assert a in pages[p],(i,a);pages[p]=pages[p].replace(a,b)
def line(i,pattern,new):
    p=numpath(i); t,n=re.subn(pattern,lambda m:new,pages[p],flags=re.M);assert n,(i,pattern);pages[p]=t
def para(i,anch,content):
    p=numpath(i);tag='<a id="'+anch+'"></a>';assert tag in pages[p]
    pos=pages[p].index('\n\n',pages[p].index('## ',pages[p].index(tag)));pages[p]=pages[p][:pos]+'\n\n'+content+pages[p][pos:]
# Window-specific numerator and timing dropped with the fourth (provenance) column.
edit(20004,'64 tiles/CTA | **6,181.85**','64 tiles/CTA；310,378,496 B，0.05021 ms（时长已舍入） | **6,181.85**')
edit(20004,'221 tiles/CTA | **6,319.43**','221 tiles/CTA；1,071,775,744 B，0.16960 ms（时长已舍入） | **6,319.43**')
line(20050,'^Antonio Moral 的固定发布包.*$','Moral 的单播 TMA 固定 4 stages、每 SM 在途 65,536 B。每批 30 个整核 CUDA event 样本按有效 GB/s 取中位，三批分别为 6,953.327489、6,965.338509、6,964.392601 GB/s，三者均值为 6,961.019533 GB/s。[其余 stage、在途量与实际时间](../memory/E20004-ldgsts-and-tma-pipeline-bandwidth.md#ldgsts-tma)')
line(20110,r'^\| L1 \| L1 38\.47 .*$', '| L1 | 38.47 cyc/load | 协议预设 4 KiB。该版实现为 8 KiB、4 B 步长、.ca、整环预热后 128 hops。摘要没有与运行版本配对的逐样本记录。 |')
line(20110,r'^\| L2 \| L2 320\.7 .*$', '| L2 | 320.7 cyc/load，spread 1.7% | 2 MiB、4 KiB 步长、.cg、整环预热后 128 hops。一个 block 一个 thread。该次单发 306.4、早期单发 305.4 cyc/load。预设的 8 SM near/far 双簇没有实测分组，作者标实验性。 |')
line(20110,r'^\| DRAM \| DRAM 894\.4 .*$', '| DRAM | 894.4 cyc/load，spread 6.2% | 协议为 pass 0、cache-control all、1 GiB，波动超过 5% 门槛。该版实现为 2 GiB、64 hops，4 KiB 随机页环，循环前和每样本前写 512 MiB scratch，.cg/.cv 分批。旧模型取 874.9 cyc/load。 |')
line(20110,r'^\| MUFU.RCP/SIN paired slope .*$', '| RCP/SIN 与消费者交替 | 24 cyc/step | 两块 GPU 上交替 FADD 或 FMUL，作者扣除消费者 6 cyc 推得 18 cyc。RSQ/LG2/SQRT/TANH 的纯依赖链斜率另为 18 cyc。[普通 RCP 的 FFMA 差分和 NOFTZ 复合链](../arithmetic/E20012-reciprocal-latency-and-noftz-composite.md#rcp-approx-f32) |')
line(20110,r'^(?=<a id="issue-and-result"></a>)','CycleScope r2 依赖追址协议为四轮各 1,024 hops，运行参数为每格 32 个样本、4 次热身。同一次采集缺少原始工作集、二进制以及分卡或分 SM 的逐样本对应关系。[逐层协议、实现与报告的读数](../memory/E20002-pointer-chase-latency-by-working-set.md#pointer-chase)')
para(20012,'rcp-approx-f32','另一组双 GPU 探针交替 RCP/SIN 与 FADD/FMUL 得 24 cyc/step；作者扣除消费者的 6 cyc，推得 18 cyc。下表的 20.04 使用 FFMA 差分，NOFTZ 的 42.0 则计入逐步比较、选择和乘法。[双 GPU 的原始配对分母](../measurement/E20110-sass-dependency-and-issue-calibration.md#calibration-windows)')
para(20009,'fma-rn-bf16x2','该 NCU pipe 计数按 32 个活跃 lane、每 lane 两个 BF16 元素折算。2.00 × 32 × 2 = 128 bf16-elem/cyc/SM。')
para(20035,'fence-sc-cta','同一个无争用、单 warp 的 clock64 背靠背斜率窗另测得 fence.proxy.async.global 为 4 clk、fence.acq_rel.gpu 为 265 clk；地址空间、作用域和排序语义均须匹配。')
para(21101,'half-line-regions','设备仍为 H100 80 GB HBM3。下表沿用 528 blocks、每个 8 warps、8192 轮、3 次预热、5 次取中位的请求字节口径。')
edit(20005,'| GPU / nvlink controller / bw per mechanism gbps / tma available | True GB/s 实测 | gpu=[GPU0, GPU1]，workload=[tile 成功,] |','| 两卡间的 TMA 功能 | tile 搬运成功 | GPU0 与 GPU1；此项只记录能否搬运。 |')
edit(20005,'受时延影响。 GB/s 未确定','受时延影响。')
edit(20005,'dimensions=[775GB, 56GB]','此项说明拓扑。775 GB/s 为大块 peer 传输量级，主机端点另见各方向的测量。')
edit(20005,'956.25 未确定，代码/跨架构表','956.25 GB/s，模型按 18 × 53.125 GB/s 推算')
# AMD execution classifications were copied through a vendor-neutral importer with incorrect engine tags.
if '## 每 CTA 与每 SM 的资源预算' in pages[numpath(10020)]:
    for i in (10018,10019,10020):
        edit(i,'## 每 CTA 与每 SM 的资源预算','## 每 CU 与工作组的资源预算')
edit(10020,'| fp16 dense | 157.3 TFLOPS | dtype=fp16，历史架构表的矩阵分类 |','| FP16，非矩阵路径 | 157.3 TFLOPS | 同一规格表将它标为 FP16 non-Matrix。BF16/FP16 Matrix 的 dense 峰值另为 2.5 PFLOPS。 |')
edit(10020,'| fp4 dense | 10100.0 TOPS | mi355x，arch=cdna4，dtype=fp4，历史架构表的分类，具体执行路径以对应指令为准 |','| MXFP4 | 10.1 PFLOPS | CDNA4 规格表以浮点运算计；同一历史软件条目写成 10100.0 TOPS，量纲标签不一致。 |')
for i,anchor,body in [(10003,'software-target-presets-arch','TVM 的目标标签规定编译器默认资源。A100 的目标是 sm_80，L2 预算 41,943,040 B，默认 shared 为 49,152 B/block。'),(10018,'software-target-presets-architecture','Composable Kernel 1.2.0 将 gfx942 归入 CDNA3、gfx9，取每 CU 64 KB LDS 和 64 threads/wave。gfx950 则为 CDNA4、160 KB，仍取 64 threads/wave。')]:
    name=numpath(i); s=pages[name]
    def target(m):
        f=m[1]; field=m[3]
        if f==anchor:return m[0].replace(m[2],body)
        if f=='software-target-presets-warp-size-32': return m[0].replace(m[2],'TVM 的通用注册函数和 Jetson 注册函数都用 32 threads/warp；下表区分两类软件默认。')
        data={'l2_cache_size_bytes':'A100 的 L2 预设为 41,943,040 B。','max_shared_memory_per_block':'A100 每 block 默认 shared 预设为 49,152 B。','max_threads_per_block':'A100 每 block 线程上限预设为 1,024。','registers_per_block':'A100 每 block 的寄存器预算为 65,536 个 32 位寄存器。','thread_warp_size':'A100 每 warp 有 32 threads。','family':'gfx942 与 gfx950 分属 CDNA3、CDNA4。','lds_capacity_kb':'gfx942 与 gfx950 的 LDS 预算分别为 64、160 KB/CU。','target_family':'gfx942、gfx950 均走 gfx9 目标族；gfx1100、gfx1200 分属 gfx11、gfx12。','warp_size':'gfx9 表中的 wave 宽为 64，gfx1100、gfx1200、gfx1201 的预设为 32。'}
        return m[0].replace(m[2],data[field]+'[同一版本中各 target 的完整参数](#'+anchor+')')
    pages[name]=re.sub(r'<a id="(software-target-presets-[^"]+)"></a>\n\n## [^\n]+\n\n(按 target 在同版完整参数表中定位 \x60([a-z0-9_]+)\x60。 不同 target 只有在各列完全相同时才共用一行。)',target,s)
line(10021,'^按 target 在同版完整参数表中定位 .*$','FlashMLA 的 PPU 解码、稀疏解码和预填实现将软件调度使用的 SM 数设为 20。该常量只说明这些内核的编译假设。')
edit(21503,'取末 5 次，','取末 5 次 P50（中位数），')
edit(21503,'分别给一组 3.327254 ms','分别给一组 P50 3.327254 ms')
edit(21503,'有限正确性和 同时通过','有限正确性和 P50 时延同时通过')
edit(21001,'3928.5 TFLOPS，11.2–12.6 cycles','INT8 3928.5 TOPS，11.2–12.6 cycles')
edit(21001,'时延的批量和 /median','时延的批量和 P99/median')
edit(20044,'同一 12.9 主次号包含不同工具修订，/ 不合并为同一二进制。','CUDA 12.9 GA 与 Update 1 的工具修订不同，单看主次版本无法确定具体二进制。')
edit(21501,'LD_LIBRARY_P独立微测','LD_LIBRARY_PATH')
edit(21501,'先核 与实际 shader data','将内核源码、对应 HSACO 与采集到的 shader data 配对')
edit(20022,'UTMALDG.2D.G独立微测ER4','UTMALDG.2D.GATHER4')
edit(20024,'其中 H2D 注明 64 GB','该 PCIe 5.0 ×16 路径的理论参考约为 64 GB/s，传输缓冲区大小未列')
edit(20024,'其中 H2D 行注明 64GB','其中约 64 GB/s 是 PCIe 5.0 ×16 单向理论参考')
edit(20024,'dimensions=[64GB]','PCIe 5.0 ×16，理论参考约 64 GB/s')
edit(20024,'dimensions=[56GB, 450GB]','作者以 H2D/D2H 约 56 GB/s 辨别本机 PCIe 连接，另以约 450 GB/s 的 Grace C2C 链路作对照')
edit(20005,'775 GB/s 为大块 peer 传输量级，主机端点另见各方向的测量。','实验机 device–device 约 775 GB/s、host–device 约 56 GB/s，分别走 NVLink 和 PCIe 5。')
edit(20005,'gpu=[GPU0, GPU1]，dimensions=[2GB]','GPU0 用 ld.global.cg 读 GPU1 的 2 GB 缓冲区')
edit(20005,'dimensions=[4.3GB]','148 CTA，各有 2 个 TMA 在途，传输 4.3 GB')
edit(20018,'dimensions=[4GB]','ld.cg sum-reduce 的 4 GB 工作集')
edit(20040,'dimensions=[2GB, 2MB]','使用 2 MB 页，作者观察到约 512–1,024 页起延迟逐渐上升，估计可覆盖约 1–2 GB')
for i in (20043,20028):
    edit(i,'，probe=[async_occupancy_probe]，dimensions=[1GB]','，并发访存与资源占用对照')
per_row={
20017:{
'T=16384、H=4096、top4':'gather / gather-reduce 为 6,297 / 6,452 GB/s，DRAM SOL 约 80%–82%。',
'连续 512 MB，1184':'对应的 DRAM 利用率为 51.4%、73.9%、80.7%，load 指令约 4.19M、2.10M、1.05M。',
'真正 256-bit 单指令':'128/256 bit 在 4,736 blocks 时分别为 6,320/6,450 GB/s；每请求 16/32 sectors，均完整合并。',
'标量负载约饱和':'高并发 v4 约 6,300 GB/s；148 blocks 时 v8/v1 分别 3,587/655 GB/s。',
'.nc 和普通读':'两者的 L2 hit 分别为 33.21% 与 33.20%。',
'512 MB 流式写':'该写入窗的 DRAM 利用率为 27.3%。',
'16384×4096 的逐行':'v1 顺序为 3,654 GB/s；v4 顺序的 DRAM 利用率 82.3%。',
'1600 万元素逐 lane':'顺序/随机的 DRAM 利用率为 66.4%/57.7%，随机的 L2 hit 为 46.1%。',
'无复用 v4 gather':'顺序行到寄存器/SMEM 为 6,297/6,316 GB/s。',
'随机双射 v4 scatter':'输出通过随机双射的逐元素校验。',
'top-k 合并':'同一测量中 gather-reduce 与逐行原子的有效带宽比约 2.76。',
'v4 经寄存器再写':'前者以 LDG.E.128.CONSTANT 和 STS.128 传送，后者用 LDGSTS.E.BYPASS.128 直接写 shared。'},
20032:{'1 GiB、4 stages':'以同一工作集和流水深度比较四条路径。','该探针用 2/3/4/6/8/12':'最后一个数字是 12 stages 的实测 GB/s。'},
20022:{'512 MB 大于 L2':'同一组 512 MB 数据，RMW 的读写字节分别计入分子。','256 MB 流式搬运':'16 KB / 32 KB tile 的带宽分母均为同一 256 MB 流式窗口。','4 stages 持续搬运':'离散访问粒度为 512 B，三种次序都约为 1.9 TB/s。'},
20021:{'此实例报告 148 SM':'DDR 的双沿时钟和 7,680-bit 数据总线用于理论折算。','4 stages、64×128 box':'2/4/8/16/32 KB 的 tile 分别达到约 34%/58%/77%/81–83%/80%；分母是 7,672 GB/s，输入张量 256 MB。'},
20029:{'148 SM、每 SM 1/2/4':'单 warp 单 SM 约 99 GB/s，grid=8 约 806 GB/s，扩大到 148 SM 后分别取各自 warp 数的整卡读数。','单 warp 单 SM 的 128x256b':'以 1.8 GHz 折算，59.8 B/cyc 对应该 SM 约 108 GB/s。'},
}
for i,changes in per_row.items():
    p=numpath(i);out=[];hits=set()
    for l in pages[p].splitlines():
        for prefix,text in changes.items():
            if l.startswith('| '+prefix):
                assert re.search(r'dimensions=\[[^]]+\]',l), (i,l)
                l=re.sub(r'(?:，| · )?dimensions=\[[^]]+\]',lambda m:'。'+text,l).replace('。 。','。')
                l=l.replace(' · [n=16]','').replace('[single warp, single SM, SM: 1, SM=14.6, 2 warp, SM=18.0, 4 warp, SM=18.6]，workload=[warp single, grid linear]，','').replace('workload=[tile 3732, tile 3966]，','').replace('workload=[tile 3732, tile 3966]','128-bit 载荷逐 tile 测量' if False else '线性搬运')
                hits.add(prefix)
        out.append(l)
    assert hits==set(changes),(i,set(changes)-hits);pages[p]='\n'.join(out)+'\n'
# Replace broken historical command strings with valid examples and the input each option selects.
p=numpath(21501);z=pages[p];a=z.index('从要获取的 evidence');b=z.index('<a id="att-and-pmc">',a)
cmdtable="""根据要解决的问题选择采集项。以下参数用于 rocprofv3。采集应用时将目标命令放在独立的 ARGSEP 之后。APP、DECODER、JOB 和 PID 分别代表本机可运行的程序、与 ROCm 匹配的解码库目录、采集配置文件和进程号。

| 问题 | 参数或示例 | 输出的范围 |
| --- | --- | --- |
| 采集指令轨迹 | CODE--att ARGSEP ./appCODE；指定解码器时用 CODE--att-library-path "$DECODER"CODE，按 job 运行时另加 CODE-i "$JOB"CODE | ATT 记录须与同版本解码库及 HSACO 匹配，配置文件可限定 dispatch。目标用 Python 启动时保留独立的 CODEARGSEP python "$APP"CODE。 |
| 计数器是否可用 | CODE--list-availCODE；用 CODE--extra-counters "$JOB"CODE 加载自定义事件 | 可列出可用事件；计数需要选择事件并执行相应 kernel。 |
| 取指定窗口的计数 | CODE--kernel-iteration-range 5-10 --pmc SQ_LDS_BANK_CONFLICT ARGSEP ./appCODE | 按指定迭代窗口统计。其他曾用事件包括 SQ_INSTS_VMEM_RD、SQ_INSTS_VMEM_WR、SPI_RA_VGPR_SGPR_FULL_CSN 和 TCP_TCC_MISS。用 CODE-dCODE 选择输出目录。 |
| 对齐系统与 kernel 时间窗 | CODE--runtime-trace --output-format csv ARGSEP ./appCODE；附加已有进程用 CODE--attach "$PID" --sys-traceCODE 或 CODE-p "$PID" --kernel-traceCODE | CSV 内分别读取运行时调用、系统时间线或指定 dispatch。 |
| 定位 PC 采样 | CODE--pc-sampling-beta-enabled --pc-sampling-unit time --pc-sampling-method host_trap --pc-sampling-interval 1000 ARGSEP ./appCODE | 样本的单位、方法和间隔决定 PC 命中数的含义。 |

""".replace('ARGSEP','--').replace('CODE',qchar)
pages[p]=z[:a]+cmdtable+z[b:]
p='examples/instructions/README.md'
pages[p]=pages[p].replace('是同一 CTA 预热一次后五次设备窗口总周期的中位数','对相同配置先独立启动一次预热，再取五次独立启动的设备总周期中位数；每次启动只有一个 CTA')
p=numpath(21504)
pages[p]=re.sub(r'## Step 1: Bottleneck Analysis and Utilization Evaluation \(Roofline Model\) 的原测法适用于什么范围？','## 算术强度与 CU 利用率',pages[p])
p=numpath(20022);pages[p]=pages[p].replace('## 相关实验与规格','[PTX 的异步 bulk copy 与地址空间](../../../../programming/ptx/E80003-async-bulk-copy-and-address-spaces.md)\n\n## 相关实验与规格')
p=numpath(20110);pages[p]=pages[p].replace('## calibration windows','## 依赖链、空窗和推断的分母').replace('## issue and result','## 独立指令发起间隔和依赖结果时延')

from opt05_a_scope import recover
recover(pages)
edit(20110,')<a id="issue-and-result"></a>',')\n\n<a id="issue-and-result"></a>')
edit(10015,'## 显存、带宽与缓存','## 显存、带宽与缓存\n\n工作站参考分别列容量 48 或 72 GB（GDDR7 ECC）、总线宽 512 bit、带宽 1,344 GB/s。512 bit 是这份历史表的列值，原记录没有识别某台现有 OEM 板卡。')
edit(20005,'GPU / nvlink controller / bw per mechanism gbps / note','并发大块传输与单发请求')
# A static loop may contain non-target work. Put the measured target count next to that same histogram.
hist_rows=defaultdict(list)
mapping={(r['old_path'],r['old_fragment']):r for r in tsv_file(D/'opt03_a_mapping.tsv.gz')}
for r in tsv_file(D.parent/'gpu_wiki_supervisor_20261203/r18_fix_a_probe_sources.tsv.gz'):
    if r['loop_hist'] in ('','null','{}'):continue
    loc=mapping[r['page'],r['reader_anchor']]
    hist_rows[loc['new_path'],loc['new_fragment']].append((r['page'],int(loc['source_line']),r))
hist_add=[]
for (path,frag),rows in hist_rows.items():
    b=sections(pages[path])[frag]
    it=iter(sorted(rows));ls=[]
    for ll in b.splitlines():
        if '静态回边：' in ll:
            srcp,n,v=next(it)
            if '回边目标指令' not in ll:
                phrase='回边指令数 (条) = '+v['loop_total']+'；'
                if v['target']:phrase+='回边目标指令 (条) = '+v['target']+'；'
                else:phrase+='该工况没有单列目标计数；'
                if v['expected']:phrase+='期望目标指令 (条) = '+v['expected']+'；'
                ll=ll.replace('静态回边：',phrase+'静态回边：')
                hist_add.append((path,frag,srcp,n,v['tested'],v['loop_total'],v['target'],v['expected']))
        ls.append(ll)
    assert next(it,None) is None
    pages[path]=pages[path].replace(b,'\n'.join(ls)+'\n\n',1)
write_tsv('opt05_a_sass_expanded.tsv',['article','fragment','frozen_page','line','operation','total','targets','expected'],hist_add)
# Keep only nonempty standalone tables and their captions.
for p,t in pages.items():
    t=re.sub(r'\n\n\*\*(?:给定实例的参数，实测、规格推导与未知按值标示|软件参数与选择条件|软件实现或预算条件)\*\*\n+(?=(?:\*\*|<a id=))','\n\n',t)
    t=re.sub(r'\n{3,}','\n\n',t)
    pages[p]=t.rstrip()+'\n'
    q=P/p
    if q.read_text()!=pages[p]:q.write_text(pages[p])
write_tsv('opt05_a_headings_changed.tsv',['path','fragment','before','after'],heading_changes)
print(len(heading_changes),'section headings')
