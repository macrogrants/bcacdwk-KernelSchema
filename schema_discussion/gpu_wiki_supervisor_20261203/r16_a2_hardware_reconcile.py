"""Reconcile source-only examples, physical resource identities and quantitatively incomplete historical hardware lines."""
from r16_a2_core import *
from collections import defaultdict
def card(model):
    vendor='amd' if model.startswith('MI') else 'nvidia'
    return 'hardware/'+vendor+'/'+model+'_hardware_datasheet.md'
rules={
'hardware_specs_mi300x':('MI300X','怎样选择 MI300X 的 dense 分母？','原表列 MI300X 的 BF16 MFMA 1307.4、FP32 vector 163.4、FP64 vector 81.7 TFLOP/s，除以 5.3 TB/s 得约 246.7、30.8、15.4 FLOP/B。按实际指令和 dtype 选峰值，在主循环、element-wise 和 epilogue 有不同比例时分阶段核。引用 MI308X 的数字沿其单独证据等级。'),
'hardware_specs_mi308x':('MI308X','gfx942 相同的两块板可以复用同一个 ridge point 吗？','旧库对 MI308X 的 80 CU/4 XCD、206 BF16 matrix TFLOP/s、43.0 FP32 vector TFLOP/s、5.3 TB/s 给的是库内参考。206/5.3≈38.9 FLOP/B；只有设备、时钟、dtype 与同条件带宽核齐才可用作板级分界。MI300X 同属 gfx942，而规模不同。gfx942 FP8/FNUZ 与 gfx950 的编码也应按具体指令和软件类型处理。'),
'hardware-comparison-cdna3-cdna4':('MI308X','怎样读跨代对照中的 MI308X 脚注？','统一 ISA 不能让设备规模、LDS 和峰值互换。MI308X 栏的约 39 FLOP/B 来自库内估计，横向表中 MI300X、MI355X 与 RDNA4 的值继续沿各自型号。'),
'hardware_specs_mi355x':('MI355X','哪些 gfx950 条件属于硬件，哪些属于编译器？','容量/银行数按该卡 LDS 资源表核。旧文给 CDNA4 160 KB/64 banks，对比 CDNA3 64 KB/32 banks。峰值 dense 与稀疏要用各自条件；dense BF16 转折约 312.5 FLOP/B。in-thread transpose 与 kpack=1 是历史 Triton/Gluon lowering 说法，DotOperandLayout 与 gl.amd.cdna4.mfma 示例属于该前端，不能据此断言芯片没有转置能力。'),
'hardware_specs_ampere':('A100-SXM-80GB','A100 80 GB SXM 的稀疏列和异步拷贝如何使用？','dense payload 选 dense 峰值，只有满足指定结构稀疏和相应指令才用 sparsity 列。原 A100 是 SM80，warp 级 MMA 与 cp.async 可作相应实现路径，SM90 的 WGMMA/TMA 和 SM100 的 tcgen05/TMEM 要回各自目标核。'),
'hardware_specs_sm120':('RTX-PRO-5000-Blackwell','RTX PRO 各 SKU 如何选计算和 GDDR7 带宽分母？','旧表按 FP32、BF16、FP8、FP4 列工作站 6000 为 126.0/503.8/1007.6/2015.2，Max-Q 为 109.7/438.9/877.9/1755.7，单位 TFLOP/s，二者列的 GDDR7 带宽为 1.792 TB/s。5000 的参考为 65/258/516/1032 与 1.344 TB/s，其中从稀疏/更窄类型折算的数字保留推导身份。不能因同为 SM120 就共用 SKU 峰值或将 SM100 的 TMEM/UMMA 当这里的实装。'),
'hardware_specs_b200':('B200','B200 旧规格中哪些数字来自系统总数？','按板级工作量对应 FP32 75、FP64 37、BF16 2250、FP8 4500、dense FP4 9000 TFLOP/s 与 8.0 TB/s 读原表。八卡总数须先除八，稀疏和 dense 保留原条件。不同精度的 ridge 分别除带宽，tensor mainloop 与 SIMT epilogue 各看自己的上限。具体同锁指令、时钟和卡档以具名证据行为准。'),
'hardware_specs_b300':('B300','B300 dense FP4、INT8 和 FP64 的分母如何分解？','历史表引用八卡系统：144/108 PFLOP/s sparse/dense FP4 各除八为 18/13.5 PFLOP/s。13,500 TFLOP/s / 8 TB/s = 1687.5 FLOP/B。600/10 TFLOP/s 系统 FP32/FP64 除八为 75/1.25；按原 HGX 3 sparse INT8 POPS/8/2 得 187.5 dense TOPS。BF16 2250、FP8 4500 与带宽需用所指来源，精度与稀疏条件不能跨列。10.3 和 10.0 的机器目标分别核工具链。'),
'hardware_specs_hopper':('H100-SXM','同为 Hopper 如何选择 H100、H200 和 H20 的分母？','旧 H100 SXM 表用 dense BF16 989.4 与 FP32 67.0 TFLOP/s，BF16 ridge 约 295 FLOP/B。旧 H20 的 148 BF16 与约 39.6 FP32 TFLOP/s 以及约 37 FLOP/B 均是材料中的参考值，缺公开型号原表时保留限制。H200 改 HBM 规格，不能仅依同一 die 沿用带宽。SM 内 256 KB 合并 L1/shared 与可配 228 KB shared 是不同层级。'),
'clc':('B200','CLC 的利用率、尾波和 GFLOP 分母来自哪种试验？','旧示例假设 132 个 SM、每 SM 一 CTA、256 个 tile，第二波 124 个，8/132≈6.06% 的空位只属第二波。CLC 接管尚未启动的工作需 try_cancel、等异步响应、检成功谓词再取 CTA 坐标；只发每 SM 一个常驻块的普通任务队列需有独立工作来源。示意的 16×16 网格不含 (0,131)。作者给 2048²/4096²/8192² 的利用率 86→98、92→98、97→99%，分别是 +12/+6/+2 个百分点；相对变化约 14.0%/6.5%/2.1%。M=32,N=K=8192 是独立 decode 例子。缺配套原卡/计数窗时只作历史示例。'),
'tcgen05-mma':('B200','如何核实教程中 255→1476 TFLOP/s 的优化序列？','同一作者序列给 255、695、940、1476 TFLOP/s，参考 cuBLAS 1507，末项约 97.94%。最后一步同时改变 persistent 与 CLC，不能把全部增益单归取消调度。1/2 CTA、A 来源、block scale、指令 kind 及 TMEM 结果与目标版本分开；elected thread 发出 MMA，commit/mbarrier 完成与可见性 fence 分开，alloc/dealloc 另有集体参与合同。示例位域与“128 B swizzle 必需”不向全部合法描述符推广。'),
'tmem':('B200','TMEM 数据列、可分配列和旧延迟读数怎样区分？','128 行×512 列×4 B=256 KiB，每列有 512 B；128×192 的 FP32 数据占 192 列，申请须按所选指令合法 nCols 取整。两份 128×256 FP32 刚好 512 列。申请/释放按集体参与与对应 CTA group，分配句柄、列偏移与真正的 ld/st 完成分开。旧表约 420/30/4 cycles 未给出同卡原件、依赖链或时钟，不能当成 TMEM/shared/register 的固定访问延迟。'),
'tma':('B200','TMA 描述符、目标地址和完成量怎样相互约束？','host tensor map 的 rank、元素类型、全局 byte stride、box 与 swizzle 共同控制寻址。32/64/128 B swizzle 选择与 MMA 的 SMEM descriptor 相符，旧文“每个元素 256 B”“所有 tcgen05 必须 128 B”不能作通则。G2S load 靠正确 barrier/phase 和期望事务字节，S2G store 按 bulk group 完成。multicast 须收件 CTA 在同 cluster、mask 和 barrier 相符。两个 CTA 共用 B tile 不保证实报 DRAM 恰好减半。'),
'2sm-cooperative':('B200','双 CTA 怎样在更大 tile 与同步代价间取舍？','cta_group::2 按指定 cluster 和配对约束协作，示例把 M=256 分成各 128 行，决定因素还包括 A/B 布局、两侧 TMEM 资源与生命周期、leader/peer 的完成握手。单 CTA 也可完成满足条件的工作。旧文“单 SM 只达约 50%”无通用同窗实证。'),
'pdl-gdc':('B200','旧笔记的“默认开启”怎样落到一次实际 launch？','对每个版本、kernel 与 stream 查 launch attribute、producer 是否调用触发、consumer 是否在第一处依赖读前等待。单条注释或架构名字不能证明这次 launch 已启用 PDL，也不能给出实际重叠时长。'),
'mbarrier':('B200','怎样确认 mbarrier 已满足本阶段的两个完成条件？','在目标 shared 地址用匹配的 expected arrivals 初始化，在发布点保证初始化可见性，每阶段分别满足到达数与异步事务的预期字节。try_wait 的 phase/parity 与当前 slot 相配后再消费，跨 CTA 还要核 cluster 可见性。'),
'nvfp4':('B200','FP4 值、块缩放和传输字节各是什么？','E2M1 的有限非负值为 0、0.5、1、1.5、2、3、4、6。NVFP4 原例每 16 个 payload 共用 E4M3 scale，MXFP4 每 32 个用 UE8M0。核两 nibbles 在字节内次序、scale 布局及累加类型，量化误差或实际流量需按输入和对齐单验。'),
'ptx-sm100':('B200','怎样将 SM100 示例拼法接到可靠的汇编形式？','示例中的 tcgen05 分配、MMA、取回与释放围绕同一 TMEM 生命周期。完整 form 要核数据类型、CTA group、地址和 predicate；FP4 打包转换另有 rounding/satfinite。缓存 hint 只表达操作请求；耗时与命中率需原报告。'),
'cuda-memory-hierarchy':('B200','定位访存瓶颈时应先查哪种流量？','global request 的 sector 合并、L2 命中、DRAM 字节与 shared-bank wavefront 属不同层。对齐同一次运行、相同请求分母和读/写方向，再选择重排、tiling、向量化或 shared swizzle。旧博客索引仅为实例来源。'),
'gpu-architecture-resource-model':('B200','降低寄存器或多加一级 stage 何时真的改变驻留？','按 CTA 的 threads/warps、寄存器和动态 shared 计算各自限制，再核实际 waves、eligible warps 与端到端时间。资源上限、MMA 型号及向其发指令的高级 API 是不同问题。')}
def run():
    allpos=list(rows('r16_a2_hardware_positions.tsv.gz'));extra={(r['path'],int(r['physical_line'])):r for r in rows('r16_a2_hardware_lines_for_semantic_join.tsv.gz')};assert len(allpos)==2290 and len(extra)==569
    sources={r['old_path'] for r in rows('r16_a2_tree_hardware.tsv.gz')};targets={};final=[];dif=[]
    for p in set(k[0] for k in extra):
        key=Path(p).stem;model,title,ex=rules[key];bl,ls=original('@old',OLD,p);pg=card(model);ad=wiki_section(pg,'historic-limits-'+tag(key),title,ex+'\n\n[旧章及其证据等级]('+ref('@old',OLD,p,1,len(ls))+')');targets[p]=ad
    for r in allpos:
        p=r['path'];a=int(r['physical_line']);bl,ls=original('@old',OLD,p);piece=ls[a-1];assert p in sources and bl==r['blob'] and digest(piece)==r['sha256']
        x=extra.get((p,a));main=r['formal_target'];reason=r['reason'];st=READ if main else ROLE
        if x:
            nr=x['original'];key=Path(p).stem;ad=targets[p]
            if re.search(r'Last Updated|^\|\s*(?:Item|Parameter|Specification|Feature|Level|Step|Metric|Precision|Type|GPU|GEMM Size|Optimization Stage)\s*\||^[-*]\s*\*\*(?:Official|PDF|Cross-Architecture|Index)|^- .?blog-',nr):st=ROLE;reason='日期、表头单位或来源导航；同一设备的数据行单独核。'
            elif key=='hardware_specs_mi355x' and 45<=a<=64:st=OUT;reason='具体的 Triton/Gluon 编译器约束及样例在原前端范围；硬件 LDS、类型及峰值单列。'
            elif key=='tmem' and a>=284:st=ROLE;reason='旧微测仅作者转述，未给同条件实物、周期链与分母。'
            elif key=='clc' and 202<=a<=224 or key=='tcgen05-mma' and 294<=a<=300:reason='原作者/示例的计算或百分比，读者段复算了参照组与工况，未升格为板卡独立测量。'
            else:reason=rules[key][1]+' 校对本行所在实物、单位、作用域和主文的适用条件。'
            main=' | '.join(dict.fromkeys([*(main.split(' | ') if main else []),ad]))
            dif.append((p,bl,a,r['sha256'],x['section'],x['numeric_difference'],st,main,reason))
        final.append((p,bl,a,r['sha256'],r['section_line'],r['section'],st,main,reason))
    save('r16_a2_hardware_semantic_delta.tsv.gz','path blob line sha256 source_section numeric_difference status primary interpretation',dif)
    save('r16_a2_hardware_final_positions.tsv.gz','path blob line sha256 heading_line source_heading status primary interpretation',final);print(len(final),len(dif))
if __name__=='__main__':run()
