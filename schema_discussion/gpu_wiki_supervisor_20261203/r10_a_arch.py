"""读回 21 个 JSON 指针背后 11 个原稿；按原节说明资源、约束及不能成立的推断。"""
from r10_a_common import *
M={
'2sm-cooperative':[
'SM100 文档以双 SM 分摊 MMA 描述 CTA group::2。','两个 CTA 在 cluster 中协作以增大 M tile；两边的 TMEM 生命周期与完成协议需一致。','原 PTX 为示意，两个 CTA 的实际指令发行及操作数合同按 P12–P15。','cluster 与 CTA 配对须满足原目标的 launch 与布局条件；任务实例 10.3a 按另一个目标核。','示例 m256×n256×k16 把累加结果分给两 SM，减轻单 SM 的列预算。','为此增加双边协议、片上通信与不能任意混用 group 的限制。','当单 SM 可放下且受同步限制时，双 SM 不必然加速；比较负载和总窗。','同一主题导航。'],
'clc':['持久 kernel 尝试接管尚未派发的工作以缓和尾波。','静态块分配遇到每 tile 时长不齐时可能留下空 SM；动态分派有自身成本。','成功取消后才可按返回的工作索引执行，失败要保留结束分支。','try_cancel 请求和结果查询是异步协议，代码须经相应 PTX、目标和 barrier 复核。','CUTLASS 的调度器、共享响应缓冲区及 pipeline 需要互相配合。','原表三个 GEMM 的利用率和教程整核 TFLOPS 只有二手案例；不作 CLC 硬件开销或卡峰值。','双 CTA 必须对接管的工作 tile 和退出决定保持一致。','tile 遍历顺序影响 L2 局部性；着眼于实际邻接 tile 的访问和 hit/miss。','硬件取消与全局原子工作队列的接口不同；作者的“零开销、最优”没有独立测法。'],
'cuda-memory-hierarchy':['把单位有效元素所需 sectors、shared bank conflicts、长 scoreboard 与 async wait 分开查，分别尝试布局或预取改动。','代码片段用于比较资源分配；编译产物、目标和输入另核。','博文代码指针不提供独立结果。'],
'gpu-architecture-resource-model':['Hopper WGMMA、数据中心 Blackwell 的 tcgen05/TMEM 以及 SM120 的寄存器 fragment 是比较对象；同代架构名不足以共享资源假设。','从主瓶颈选路径：改变 operand/accumulator 位置时一并重新核 SMEM、寄存器和驻留。','报告应区分流量、执行和尾效应；例子不能作为实际 kernel 限制。'],
'mbarrier':['共享内存中的 64-bit barrier 可把异步事务与线程到达关联起来。','区分 init、arrive/expect_tx、try_wait。参与者、事务字节和对象范围决定阶段能否完成。','多阶段复用时跟踪 parity，避免将旧阶段的完成认作新 tile 到达。','TMA load 将预期事务量挂在匹配阶段，消费者按该 barrier 等待。','初始化可见性、目标地址空间和 cluster/CTA 范围需核；不能只靠同名屏障。','同一主题导航。'],
'nvfp4':['FP4 payload、block scale 和累加 dtype 单列。','E2M1 表示值含符号，有限非负值 0、0.5、1、1.5、2、3、4、6；有符号零与 block scale 需分别处理。','原表把两类 block-scale 路径同列“4× Hopper”，缺操作数、被除数和测量窗，不作通用加速。','打包转换需按实际 PTX 目标核 lane 与低/高 nibble；示意语法本身不证 lowering。','此资料列 NVFP4 16 元素 E4M3 scale、MXFP4 32 元素 UE8M0 scale。两种尺度精度不同，误差仍随量化输入。','同一主题导航。'],
'pdl-gdc':['程序化依赖 launch 可让后一 kernel 的独立准备部分与前一 kernel 尾部重叠。','生产者发出触发与消费者等待前驱数据是两件事，读依赖数据须完成相应等待。','原稿对 Blackwell 默认行为的叙述依 CUTLASS/launch 属性和版本，不能写成所有应用自动开启。','存在足够独立指令、资源和重叠窗口时才有获益空间。','同一主题导航。'],
'tcgen05-mma':['原稿的 A 只从 SMEM 读取概括过宽；真实 PTX 的 SS 与 TS 分别支持不同 A 来源。累加目标在 TMEM。','SM100 各 dtype 的例形状不是 SM103 指令支持清单。P07 限定 i8；f8f6f4 基本型与明示 block-scale 型分开。','单/双 SM 扩大 M 的候选 tile 受具体 kind、group 和 tile 约束。','elected thread 发出 MMA 不代表 alloc/dealloc 等集体操作也由一个线程完成。','原 PTX 小段供寻找同源实现，P27 与同目标 cubin 用于复核实际形状及编码。','阶段完成、scope fence 和线程同步分别满足可见性与顺序要求。','wgmma 使用 warpgroup；迁移时重新安排寄存器累加、TMEM staging 和发行者。','SMEM descriptor、swizzle、stride 和基址需同时满足所选 MMA/数据类型。不能概括为所有形状一律 128 B。','整核教程的阶段性 TFLOPS 混合多个改动；排除作硬件或单条指令实测。'],
'tma':['tensor map 让硬件按布局执行异步 tile 搬运。','原表的“256 B/元素”“所有 tcgen05 需 128B swizzle”和任意 FP32↔BF16/FP16 转换缺少 CUDA API 依据；以 P21 的 dtype 与 box/stride 条件为准。','host 编码 tensor map，把 rank、base、byte strides、box 和 interleave/swizzle 一并核。','load 与 store 的完成机制不同，不能互换 arrival 和 bulk group 等待。','为正确的 barrier 阶段登记字节并等待。','multicast 要求同 cluster 确定收件者、rank mask 和各自完成条件；输入 tile 被共享不蕴含固定 DRAM 节省倍数。','Blackwell 的 cluster/CTA-group 变体按支持表、rank 与 operand 检查。','原稿建议 3–5 stages 是策略假设，随 SMEM、延迟和并发变化；128B/swizzle 或固定节省倍数无通用保证。','示例属于 CuTe DSL 代码，R11 以真实包和 kernel 核生效路径。'],
'tmem':['TMEM 是独立的累加及 operand 地址空间，生命周期和 shared memory 分开。','原模型 128 行×512 列×4 byte=256 KiB/SM，每列 512 B；lane 对应仍取决于实际数据布局。','资源申请以列为单位；合法 nCols 与释放确认查 P12、P13。','tcgen05.ld/st 对寄存器与 TMEM 搬运；cp 等指令的源空间和可发表语法按各自 PTX。','双缓冲容量例：128×128 FP32 占 128 列；128×256 占 256 列，两份占满 512，余量为零。128×192 的 192 个数据列不等于可按 192 调用 alloc；P13 要求合法分配粒度。','原稿称约 420/30/4 cycles，没给链、操作、时钟、缓存工作集或独立原始采样，排除作层级延迟。','CUTLASS 中对象布局与 TMEM 地址的生命周期相配合；占位代码移交 R11 查固定源。','过量分配须看 API/真实返回，不能把作者“静默损坏或崩溃”当确定硬件行为。'],
'ptx-sm100':['SM100 归纳表服务语义检索，目标编译由实际工具判定。','通过 alloc、MMA、ld/st、dealloc 理解生命周期；cp 的原稿示意不作为可装配的精确 form。','FP4 打包转换的 rounding/satfinite 与源/目标类型必须同完整 form 读取。','cache hint 表示请求或策略，不能从助记符推出实测流量和周期。','取消请求、成功状态和工作编号是不同阶段。','张量搬运按维度、方向、scope、事务 barrier 选匹配 form。','同一主题导航。']}
def main():
    allz=defaultdict(list);out=[]
    for i,r in read('r03_a_historical_sources.tsv'):
        if '.spec-sheet.' not in r['record']:allz[r['path']].append((i,r))
    for path,ls in allz.items():
        _,r=ls[0];name=Path(path).stem;s=blob(ROOT,r['commit'],path).splitlines();heads=[(i,t[3:]) for i,t in enumerate(s,1) if t.startswith('## ')];assert len(heads)==len(M[name]),name
        for j,((start,header),msg) in enumerate(zip(heads,M[name])):
            end=heads[j+1][0]-1 if j+1<len(heads) else len(s);a='已有架构事实';sect={'2sm-cooperative':'execution-limits','clc':'execution-limits','gpu-architecture-resource-model':'architecture-comparison','cuda-memory-hierarchy':'on-chip-memory','mbarrier':'synchronization','nvfp4':'numeric-behavior','pdl-gdc':'synchronization','tcgen05-mma':'tensor-core','tma':'memory','tmem':'on-chip-memory','ptx-sm100':'synchronization'}[name]
            if header in ('Related','Blog-Code Anchors'):a='导航'
            if header in ('Microbenchmark Data','Performance Impact','Performance Progression (from tcgen05-for-dummies)'):a='排除作实测'
            out.append(row('ARCH-'+name+'-'+str(start),' | '.join('r03_a_historical_sources.tsv:'+str(i) for i,_ in ls),r['commit']+':'+path+f':{start}–{end}','SM100 / Blackwell（依原稿）','前史；示例与更正按不同版本核',header,msg,'∅；具体量纲见本行说明','原稿仅据 SM100，B300 须有 10.3 的版本化合同。','AKA 原作者技术分析',msg,route('B200',sect),a,rights='AKA 自写事实与来源；底层二手图或博客原件另核。'))
    dump('arch_sections',HEAD,out)
if __name__=='__main__':main()
