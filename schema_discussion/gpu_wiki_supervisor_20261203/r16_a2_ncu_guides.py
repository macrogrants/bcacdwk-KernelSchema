"""Publish bounded sections from three historical profiler manuals, checking switches against the installed NVIDIA CLI."""
from r16_a2_core import *
from r16_a2_db import DB
import sqlite3,html
PG='profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-capture-and-replay.md';SASS='programming/sass/reading-built-code.md'
def main():
    old=list(rows('r16_scope_max2_old_tasks.tsv.gz'));pf=list(rows('r16_a2_profile_material.tsv.gz'));oo=[];pr=[]
    helptext=subprocess.check_output(['ncu','--help'],text=True);flags=set(re.findall('--[A-Za-z][\w-]*',helptext))
    specs={
    'ncu-profile-driven-optimization-workflow.md':[
    (1,56,'baseline-evidence','开始优化前要保存哪一个可比较的基线？','先确定输出/容差与 shape，用同一输入、同一 harness、一次具名 kernel launch 对齐正确基线和候选。把报告、raw、details、可用的 source/PM 导出、PTX/SASS、构建命令与独立计时分别关联到同一次实验；只在正确性本身依赖采集失败时，单开故障调查。改进或回退应由同口径 A/B 和独立性能窗支持。'),
    (57,148,'capture-baseline-candidate','怎样避免将预热、另一个进程或另一个 shape 当作候选？','固定 kernel 正则、launch skip/count、device/rank 与驱动参数，基线/候选仅替换目标实现。先小范围采集必要 sections，完整指标可能触发多轮 replay；保存本版报告和原单位 CSV。若导出命令允许失败，空 source 或 sampling 输出应记为不可用，不能填零。'),
    (149,209,'sample-map-source','PM/SourceCounters 指到一条热点语句时怎么复核实际指令？','记录实际采样配置和时间/PC 轴，选择同 action 的源码与 SASS 映射，查 inline PTX 或生成物的完整指令，不按函数名或代码行猜 PC。no_instruction/imc_miss 只提示前端/取指压力；对照实际代码大小、spill、标量化、barrier、TMA 或 MMA 指令与另一构建的同一热点。若缺 --page source 或关联信息，保留能证的聚合层。'),
    (210,281,'counter-diagnosis-map','先看哪几级计数，才能把低吞吐归到一个可检验假设？','先核 grid/block/cluster、寄存器和动态 shared，再读各自 sustained-peak 分母下的 SM、Tensor、L1/L2、DRAM；occupancy、active/eligible/issued warp 与 stall 比例各有不同分母。long scoreboard 提示未满足的依赖，不能直接证明 HBM miss；short scoreboard、MIO/pipe throttle、barrier、not_selected 等与 SASS、global/shared 的拆分计数对齐。Hopper/Blackwell 的 TMA、mbarrier 和消费 MMA 分属不同阶段；先判断哪个真实生产者/消费者被挡。'),
    (282,310,'test-one-mechanism','怎样把一个 profile 结论变成下一项最小 A/B？','记录“观察→假设→唯一改变量→预期受影响的计数→同输入 wall/正确性”。例如 global 访问合并先核每请求的 sector 和真实字节；barrier 等待要核参与者、stage 与资源。原稿约 85% 相关峰值为其经验性暂停线，不能宣布普适上限。链接、目录结构与输出格式只服务这条证据链。')],
    'ncu-profiling-guide.md':[
    (1,42,'cli-pages','session、details、raw 和 source 各能确认什么？','session 用于核生产/运行会话；details 给 section 解读，raw 给原 metric 的值、单位和聚合，source/SASS 还要有行号或 PC 关系。--import 读取既有报告，--csv/--print-units/--page 决定展示，-o/-f 决定输出与覆盖；打印出 CLI 结果不等于另一次硬件运行。'),
    (43,97,'exact-launch-filter','该如何同时锁定进程、GPU、kernel 与第几次调用？','原例涉及名称及名称表示、正则 kernel-id、NVTX include/exclude、设备选择与数量限制。每进程/上下文/设备的过滤作用域要单列；--launch-skip、--launch-skip-before-match 与 --launch-count 对已匹配或未匹配 launch 的顺序不可互换。Python 调用栈过滤只对具备相应栈信息的记录有效，先对一次已知 launch 校验实际 action。'),
    (98,160,'metric-suffix','选 section 时怎样区分原始量、派生后缀和峰值口径？','--list-sets、--list-sections、--query-metrics 和可用 chip 查询先确认本版能力。raw、ratio、throughput 各有单位与分母；sum/avg/min/max 是不同 rollup，per_cycle_active 与 per_cycle_elapsed 不能替换。pct_of_peak_sustained_elapsed 等百分数应标明哪一个单元/时间窗，sustained 与 burst 峰值分别参考工具定义。多个指标相加前检查是否可加，短窗口超过某个 sustained 参照不等于实际速度超过物理极限。'),
    (161,198,'replay-reproducibility','选择 kernel、application、range replay 时要保持哪些输入？','kernel replay 在动作间保存/恢复可见设备内存，可能增加时间和存储；application replay 重新启动应用，需要可再现的 kernel 序列、上下文和输入。range replay 捕获一组相关 API/launch，application-range 重跑整应用再配对范围。匹配可按 name/grid/all、strict/balanced/relaxed；旧例具体条件以版本化帮助和本页 communicator/匹配实测为准。'),
    (199,272,'sol-resources','从 Roofline 与 occupancy 到 stall，应怎样辨别分母？','Roofline 的上界是 min(峰值 FLOP/s, 带宽×FLOP/byte)，带宽需注明 HBM、L2 或别的层。请求、32 B sector 和 wavefront 是不同层；命中率是特定流量的 比例。理论 occupancy 取 warp/CTA、寄存器、SMEM 等上限的最小值，实测 active warp 又受 grid 均衡与尾波影响。先看有无可发射 warp，再解释 selected/not_selected、scoreboard、barrier、math 或 memory throttling。单指标无法证明专用 Tensor/LDST/SFU 的实际饱和。'),
    (273,294,'whole-session-clock-cache','缓存和时钟控制要随哪些实验材料保存？','记录实际 clock-control、cache-control、采集权限、温度/功率/频率、replay 与预热。清缓存得到冷窗，保持 cache 可能让前次工作影响后次。单独核报告生产端的选项是否生效，尤其外部锁频与 NCU 内部时钟控制不能混算。'),
    (295,365,'mpi-worker-replay','多进程或 graph 捕获时为何要逐 rank 查报告？','独立 kernel 与需要跨进程/设备并发才能前进的 NCCL/NVSHMEM kernel 的 replay 条件不同。记录目标进程、rank、设备、匹配次序和每个唯一报告名；成组的 lockstep launch 还需要匹配的 communicator。2025.4.1.0 接收 --communicator tcp --communicator-tcp-num-peers 4，此处的旧 --communicator-num-peers 和 shmem 形式不能当本版可用。图模式另查图节点/整图的计量边界；参数解析验证不等于完成 MPI 或 Slurm 实跑。'),
    (366,432,'pm-warp-samples','PM 采样和 PC 级 warp 采样应怎样比较？','PM sampled metric 是随采样时间的值；warp/PC 抽样给归属地址及 stall 原因的样本数。固定采样间隔、作用域和原报告，核对是否支持目标 chip。文件名宏只控制名称，不能替代 rank/进程与 action 身份；导出显示、环境控制和采集开关各有独立作用。'),
    (433,510,'cli-import-repro','远程采集、导入与配置文件是同一个步骤吗？','区分采集机 ncu 的设备权限/版本、远程应用和本地 ncu-ui/ncu_report 的读取能力。配置文件改变默认设置，应保存其版本和最终 argv。短 kernel 多次 replay 可能扩大统计误差，应按同输入独立计时复核。counter 接口只接受本版及本机可用的指标；说明中的一次查询、帮助例子、远程连接或文件名都不证明已经产生某张卡的报告。')],
    'nsight-profiling-practice.md':[
    (1,116,'nsys-vs-ncu','时间线上的空隙应由哪个工具回答？','Nsight Systems 以系统时间线对齐 CPU、CUDA、NVTX 与多流通信；NCU 深挖单 launch 的计量。nsys 的启动/延迟/时长和 NVTX range 选择会改变被观察区间，命令中的训练脚本和终端路径仅是示例。区分一次性采集和后来打开/统计 .nsys-rep，比较 memcpy、launch、同步和 CPU 断续是否在同一时间范围。'),
    (117,205,'roofline-and-occupancy','高算术强度但 FLOP/s 低时怎样进一步分辨？','先确认算术强度的工作和字节，检查 SM 与 DRAM 各自的峰值分母。旧例 kernel_B 的 2 个活跃 warp/最大 32 个算成 6.25%，并给每 block 48 KB shared 的限制；它不是所有 GPU 的最大驻留 warp 数。看读写方向、L1/L2/DRAM 事务、合并粒度和带宽，再区分 register 与 shared 的资源上限。'),
    (206,269,'warp-stall-classification','如何区分 long/short scoreboard、barrier、throttle 与 not selected？','先看 scheduler 的 active、eligible 和 issued，每种 stall 是对特定采样/周期的分类。long scoreboard 要结合访存来源；short scoreboard、barrier、math/memory throttle 要核对应依赖和资源。已 eligible 但未 selected 表示本次选择了别的 warp。只在参与线程和依赖全部限制为一个 warp 时才能用 warp 级同步替代更广的 barrier。'),
    (270,317,'profile-build-evidence','调试构建、GPU 活动百分比和有效吞吐如何区分？','用同编译目标核 ptxas 资源与行号，保留原 cubin；-G 等 debug 优化差异会改变性能。nvidia-smi 的 GPU 利用率近 100% 只说明时间窗内有工作，不等价于每周期有用吞吐饱和。采集前先通过数值验证，再按同形状、相同进程/rank、相同 cache/clock 选择基线；确认收益大小超过当前基线噪声。'),
    (318,348,'external-instrumentation-bound','第三方动态观测框架的开销能作当前 NCU 报告的数值吗？','旧文汇编的另一观测框架与 CUPTI/NVBit 比较缺同卡可复查的生产报告和独立权源。其表中的框架开销和功能描述不能换成 B300 或 NCU 的测量；仅保留该出处与工具类别。')]
    }
    for name,parts in specs.items():
        p=next(r['path'] for r in rows('r16_scope_arbiter_old_446.tsv') if r['path'].endswith('/'+name));b,ls=original('@old',OLD,p);targets=[]
        for lo,hi,tag,title,txt in parts:
            high=min(hi,len(ls));ctx='\n'.join(ls[lo-1:high]);refs=re.findall(r'(?<!\w)--[A-Za-z][A-Za-z0-9_-]*',ctx);opts=sorted(set(refs))
            units=sorted(set(re.findall(r'\b(?:smsp|sm|gpu|dram|l1tex|lts|launch|sass)__[A-Za-z0-9_.]+',ctx)));units=[q.rstrip('.') for q in units]
            extra=''
            if opts:
                yes=[q for q in opts if q in flags];other=[q for q in opts if q not in flags]
                if yes:extra+='\n\n原节中与本机 NCU 2025.4.1.0 帮助相符的长选项为 '+', '.join('`'+q+'`' for q in yes)+'。'
                if other:extra+=' 其余原拼法（可属于 nsys、应用参数、后续版本或旧写法）为 '+', '.join('`'+q+'`' for q in other)+'，未据此核准本版 NCU。'
            if units:extra+='\n\n该节明确写出的 metric 名包括 '+', '.join('`'+q+'`' for q in units)+'；可采性另取目标 chip 的 query。'
            ad=wiki_section(PG,tag,title,txt+extra+'\n\n[固定原章]('+ref('@old',OLD,p,lo,high)+') · [Nsight Compute CLI 2025.4](https://docs.nvidia.com/nsight-compute/2025.4/NsightComputeCli/index.html)')
            targets.append((lo,high,ad,title))
        for typ,src in [('old',old),('profile',pf)]:
            for r in src:
                if r['path']!=p:continue
                a=int(r['start'] if typ=='old' else r['first']);e=int(r['end'] if typ=='old' else r['last']);ms=[t for t in targets if t[0]<=e and t[1]>=a]
                if not ms:continue
                text='\n'.join(ls[a-1:e]);ad=' | '.join(t[2] for t in ms);why='；'.join(t[3] for t in ms)
                limited=name=='nsight-profiling-practice.md' and a>=318;reference=('Related Doc' in (r.get('heading') or r.get('heading_path','')) or re.match(r'^[*-]?\s*\[([^]]*)\]\(',text) is not None)
                st=OUT if limited else ROLE if reference else READ
                if limited:why='第三方仪器比较，未得同工况原生产件或独立权源；不能归入当前采集结果。'
                if typ=='old':oo.append((r['r13_id'],p,b,a,e,r['source_sha256'],st,ad,why,ref('@old',OLD,p,a,e)))
                else:pr.append((r['table'],r['physical'],r['old_id'],p,b,a,e,r['sha256'],st,ad,why))
    save('r16_a2_old_ncu_guides.tsv.gz','r13_line path blob lo hi sha256 status primary reason source_url',oo)
    save('r16_a2_profile_ncu_guides.tsv.gz','table physical old_id path blob lo hi sha256 status primary reason',pr)
    print('guides',len(oo),'old',len(pr),'profile')
if __name__=='__main__':main()
