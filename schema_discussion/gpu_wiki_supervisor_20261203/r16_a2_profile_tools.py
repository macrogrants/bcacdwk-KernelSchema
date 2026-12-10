from r16_a2_core import *
P='profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-capture-and-replay.md'
G='profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-resource-and-rollup-checks.md'
H='profile/nsight-compute/nvidia-sm90/2025.1.1.0/h100-pcie-throughput.md'
A='programming/cuda-cpp/attention-measurement-windows.md'
V='programming/cuda-cpp/vector-copy-tail.md'
def main():
    rr={int(r['physical']):r for r in rows('r16_scope_max2_profile_661.tsv.gz') if 'history' not in r['table']};assert len(rr)==45
    out=[];seen=set()
    def group(keys,page,key,title,text,state=READ,existing=''):
        ev=[];tested=[]
        for i in keys:
            r=rr[i];b,ls=original(r['parent'],r['commit'],r['path']);assert b==r['blob'];loc=r['intervals']
            nums=list(map(int,loc.split(','))) if re.fullmatch(r'\d+(?:,\d+)*',loc) else list(range(1,len(ls)+1))
            assert nums and all(0<n<=len(ls) for n in nums);d=digest('\n'.join(str(n)+' '+ls[n-1] for n in nums))
            ev.append('['+Path(r['path']).name+' L'+str(nums[0])+']('+ref(r['parent'],r['commit'],r['path'],nums[0],nums[-1])+')')
            tested.append((i,r,loc,d))
        assert not set(keys)&seen;seen.update(keys)
        adr=existing
        if text:
            adr=wiki_section(page,key,title,text+'\n\n'+' · '.join(dict.fromkeys(ev)))
        for i,r,loc,d in tested:
            out.append((r['selector'],r['table'],i,r['parent'],r['commit'],r['path'],r['blob'],loc,d,state,adr,title,r['rights']))
    group([51,86],P,'historical-metric-import','旧运行日志的 ns、µs 与时钟控制应怎样配对？','AKA 固定版的 trace-mining 解析器只在原行或独立单位栏已标明单位时转换。NCU 的 gpu__time_duration.sum 读本行单位，decode 表另用 ms，行首单位声明的 digest 可沿用到同一块。shape、mode、统计窗和 kernel 名都需保留。该网关的 NCU 固定传 --clock-control none，运行时锁频由 Agate 的 --lock-clocks 负责。非必需指标无权限时保留已有 kernel；整次空采集应保留工具退出状态与诊断。网关对 NCU 2026.1+ 的 rank 排序或 context 约束不能移给旧采集器。')
    group([89,57,60,91,94],P,'','schema 占位、CLI 工具枚举、转发器及工作端文本导出只指向实现；缺少报告 action 或独立计量。','',ROLE)
    group([66,74],G,'report-sass-lookup','源文件和捕获报告哪一个能标识运行过的 SASS？','AKA 报告模式通过 ncu_report 在对应 action 按 PC 读出 SASS；同名源码重新组装可能改变实例化目标、寄存器分配和地址。读取端延迟导入 ncu_report，允许从安装路径发现 .py 或 Python 扩展；只处理既有汇编文本的模式不需要报告模块。用报告自身或原 cubin 对代码地址；CPU 上解析成功只证明能解码。')
    group([77],G,'','同一 action 的 source counter 和不可加指标分别区分。','',existing=G+'#source-p-axes')
    group([139],V,'','该 CUDA 扩展仅在编译参数中启用行号和调试信息；没有相应报告、设备或性能差。','',ROLE)
    group([424,425],P,'nvbench-stf-profiles','怎样保留 NVBench 的 source 和 STF 的 NVTX kernel 名？','CCCL 示例用 NVBench 的 --profile 与 -d 0 选择单设备工作，再让 ncu 使用 --set full --import-source yes -o base.ncu-rep。-f 会覆盖同名输出，宜用唯一报告名。固定文档要求打开报告的 ncu-ui 至少能读取生产端版本。STF 示例用 --section=ComputeWorkloadAnalysis --nvtx --print-nvtx-rename=kernel 以任务名定位 launch。两者是可复现采集方法，原命令没有提供某次 B300 实跑结果。')
    group([125,126,128,129],P,'profile-only-mode','启动器切到 profiling 模式后，正确性和进程范围如何核对？','DeepGEMM 的 mega-MoE --ncu-profile-only 跳过 correctness test；--local-rank-idx 让单进程对应指定本地 rank。另两套工具脚本按 dev==gpu 选 ncu，其余设备选 acu，并分别传 kernel 名/筛选条件、metric 和输出路径。kernelkit 从 profiler 或 sanitizer 环境判断当前运行模式。环境检测和输出文件名均不能证明采集对象存在，正确性应使用相同输入在正常分支另核。')
    group([144,145,146,147,148,149,150,151],A,'cula-timing-vs-launch','cuLA 的 --ncu 如何改变计时与正确性判断？','chunk_delta_h、fwd_o、intracard_cp、KDA 和其前后向用 --ncu 缩短热身、计时到 1/1。各脚本独立处理 mode；KDA 及部分端到端脚本在 --ncu/--sanitizer 时跳过常规汇总。decode 的 timed() 在每次 start event 之前重置输入或 state，intracard_cp 以单对事件围住 n_iters。应检查实际 invocation 和输出，单点不提供分布。')
    group([198,199,201,202],P,'flashinfer-profile-range','SSU 和 Mamba 的单次计量怎样从 profile 标志中定位？','MTP/SOL 的 NCU 单次调用分支同步后返回 0.0 控制值，跳过常规汇总。Mamba SSD combined 的 NCU 模式要求给 --batch 和 --nchunks，针对这对配置发起一次 kernel。checkpointing_ssu 的 --profile 则在外层参数遍历前后调用 cudaProfilerStart/Stop，可覆盖多项配置。一次 profiler 区间、一次 GPU action 和返回占位值是三种不同对象。')
    group([131,132,133,134,135,136,138,141,142],V,'ldsm-control-windows','怎样用 load/store 两侧的 bank 指标对照 swizzle？','LeetCUDA 固定版示例同时出现采集命令注释、bank 计数和计时。先在采集端 --query-metrics 确认支持的 l1tex 指标名，分开读 shared load、store 和 LDSM 的冲突子项，再依 kernel/launch 的 grid、block、dtype 核计数。同一名称的 load 和 store 聚合列不可代换。保留注释或源码目标 sm_89 的示例没有独立测量值。1024³ 的 CC 8.9 冲突输出和另一个 RTX 3080 Laptop 4096³ 的 W=1、R=10 计时分别解读。')
    group([215],P,'coalescing-requested-vs-actual','QuACK 的 1 CTA×1 warp 对照改变了什么？','--blocks 1 --warps-per-block 1 是便于逐 warp 分析的低占用设置。脚本以 requested useful bytes 除以时间报告带宽；要追到真实 cache/DRAM 事务，另外选择 SpeedOfLight、MemoryWorkloadAnalysis 及本机可采指标，保留具体 pattern、向量宽度和命中条件。这个小 launch 不能代替满设备峰值。')
    group([123],P,'pm-sampling-axis','PM 采样曲线与某个 kernel 的整段平均怎样区分？','DeepGEMM quick_plot_pm 先按 chip 查询可用指标（脚本默认 gb100），再从所选 .ncu-rep 提取采样序列。按实际测量单位和时间戳比较同一窗口，绘图 PNG 是派生物。--chip、默认报告文件名及脚本中的候选指标本身不能确定报告由哪张卡或哪版 NCU 产生。')
    group([212],P,'sm120-profiling-range','已有 RTX 5060 指导为什么从 --profile-from-start off 开始？','QuACK 的原说明让宿主先做准备，将 ncu --profile-from-start off 与程序的采集范围配对。比较不同 tile 或 persistent/非 persistent 时固定输入、排除预热，按单 action 查看资源、每线程寄存器和时间。该固定源码的 SM120 操作说明和 RTX 5060 窗口保持原卡身份。')
    group([217,218,222],H,'','作者称与另一 kernel 相当，或会议问答只点名一个 profiler/stall 示例。原位置无匹配工作负载、报告、版本或原始计数。','',ROLE)
    r=rr[465];b,lines=original(r['parent'],r['commit'],r['path']);j=json.loads('\n'.join(lines));changes=[]
    for z in rows('r16_scope_max2_inspector_panels.tsv'):
        v=j
        for k in z['json_pointer'].strip('/').split('/'):v=v[int(k)] if isinstance(v,list) else v[k]
        assert v==z['actual_promql'];matches=re.match(r'avg by\((.*?)\)\s*\((\w+)\{(.*?)\}\)',v);assert matches
        fields=matches[3];m=re.search(r'(?:p2p_operation|collective)="(\w+)"',fields);node=re.search(r'n_nodes(!?=)"1"',fields)
        changes.append('| '+' | '.join((z['panel_id'],m[1],node[1]+'1',matches[2],matches[1].strip()))+' |')
    group([465],H,'nccl-inspector-source-panels','NCCL Inspector 的通信时间按哪个通信对象和节点条件求均值？','这些是 NCCL 工作导出器定义的 PromQL，作用域还包含 cluster 和 slurm_job_id。时间量单位 µs，bus bandwidth 沿导出器原名 gbs；同一 operation 应核节点过滤和聚合标签。schemaVersion=42 表示 Grafana schema。节点数=1 只选择单节点作业；跨节点限制也不能证明某条消息实际使用哪种链路。\n\n| Panel | 消息/collective | n_nodes | 实际指标 | 取 avg 的分组 |\n|---|---|---|---|---|\n'+'\n'.join(changes))
    assert set(rr)==seen
    save('r16_a2_profile_tool_dispositions.tsv','selector table physical repo commit path blob intervals source_sha256 status primary reason rights',out)
if __name__=='__main__':main()
