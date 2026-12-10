from r16_a2_core import *
P='profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-capture-and-replay.md';H='profile/nsight-compute/nvidia-sm90/2025.1.1.0/h100-pcie-throughput.md';X='hardware/amd/MI300X_hardware_datasheet.md';MI='hardware/amd/MI308X_hardware_datasheet.md';CD='hardware/amd/MI355X_hardware_datasheet.md'
def run():
    rs={int(r['physical']):r for r in rows('r16_a2_profile_material.tsv.gz') if 'sections' in r['table']};result={}
    def take(nums,st,ad,why):
        for n in nums:
            if n not in rs:continue
            if n in result:raise ValueError(n)
            result[n]=(st,ad,why)
    def note(nums,page,tag,title,body):
        docs=defaultdict(list)
        for n in nums:
            if n in rs:
                q=rs[n];docs[q['path']].extend([int(q['first']),int(q['last'])])
        links=['['+Path(p).name+' L'+str(min(ns))+']('+ref('@old',OLD,p,min(ns),max(ns))+')' for p,ns in docs.items()]
        ad=wiki_section(page,tag,title,body+'\n\n'+' · '.join(links));take(nums,READ,ad,title)
    take([2,4,6,7,8,9],OUT,'','rocprof decoder 旧章给 develop/latest 或平台 SDK 资源创建例。空字符串可搜 LD_LIBRARY_PATH、nullptr 与空串不同，且 header 的 MIT 不授予另一个 decoder 二进制的权利。缺该解码器的固定上游、可许可原件和生产 trace；不把方法写成已执行的 AMD/B300 报告。')
    take([10,13,14,27,31,40,41,42,44,46,47,52,57,60,61,62,63,64,75,76,77,81,82,91,94,96,97,98,100,101,102,103,104,105,107,160,164,165,168,169,170,172,173,175,176,177,178,179,180,181,182,183,187,188,191,192],ROLE,'','逐源原句是平台/作者、采集流程图、工具用途或具名文件/章节的导航。仅凭这行无法确定一次 kernel 的计量结果，附属段与真正的条件另有原物理地址。')
    take([15,26],READ,MI+'#pmc-dkdv-loads','同一 MI308X dK+dV 的 dO 重复 VMEM、真实调序、PMC 计数。')
    take([16,17,18,19,20,21,22,28,29,30,32,34,35,36,37,38,39,43],READ,MI+'#gdn-trace-window','实际 profiler 的 back-half 窗、BDV/CTA 工作量、large-T 正确性与计数的不同作用；外卡重新核准。')
    take([23,24,25],READ,MI+'#lds-counter-denominators','LDS 按指令与按 GPU 时间的不同分母，s_nop 消除仍可能退化。')
    note([33],MI,'gdn-p50-trace','MI308X 的 397B-TP2 时间窗怎样定义？','作者原形状 (B,Hg,H,K,V)=(1,8,32,128,128)，预先算好 a/g_cumsum。调用 rocprofv3 --kernel-trace -f csv，2 次 warmup、5 次 target，取末 5 次 P50；比较前要将基线的 recompute_w_u_fwd、chunk_gated_delta_rule_fwd_kernel_h、fwd_o 对齐到同一后半段。')
    note([45,48,49,50,51,53,54,55,56],MI,'gfx942-ck-att','CK 与手写 D64 的 ATT、ISA 和 P50 分别可证明什么？','gfx942 的无 mask 路径要以同 dtype 和同 D 的 CK 实际 ATT 为对照，以对应 HSACO 的 llvm-objdump 确认 ISA。FP16 文档分别给一组 P50 3.327254 ms 和另一组 3.5877335 ms；输入及版本在原段分别列明，不能混为一份 BF16 的基线。该文规范 10 次热身、50 次被测 dispatch，另一个 BF16 无 mask 轮次的可见收益约 0.7%，须看噪声。pairpack、K dword-to-LDS、K chunk32 和 swizzle 等开关应在有限正确性和 P50 同时通过后才改变默认值。')
    note([65,66,67,68,69,70,71,72,73,74],X,'rocm-att-and-pmc','ATT 与 PMC 应在同一 YAML 里合并成一次测量吗？','该 MI300X 资料使用 ROCm 7.0.1、rocprofv3 1.0.0。ATT 需要可加载的 decoder 动态库和匹配的 AQL Profile；检查 LD_LIBRARY_PATH 与 --att-library-path，先核 source/HSACO 与实际 shader data。原例中的相对 output_directory 依赖工作目录。两个 YAML job 可能各自运行整个脚本，不能视作同次内核同时采集。可单独采 ATT，再用 PMC 读 SQ_LDS_BANK_CONFLICT、读/写的 VMEM 与 SPI 资源计数，注明运行、采样和字段单位。出现 INVALID_SHADER_DATA 或从 Bazel 的隔离环境运行时，先核 AQL/decoder 版本及传给 worker 的库和可见 GPU，保留原退出错误；命令本身不是可二次导入的 trace。')
    take([83,84,85],READ,MI+'#rocprof-library-pair','配置期 SIGABRT 与进程曾加载的 rocprofiler 库配对。')
    note([92,99,106,140,161,162,163],X,'rocprof-output-roles','系统 trace、PMC、ATT 和 NCU 文件怎样各归原件？','rocprofv3 的 --hip-trace 或 --sys-trace 采集 API 或系统时间线，--pmc 可请求 SQ_LDS_BANK_CONFLICT 等硬件事件，ATT 的原二进制还要用版本匹配的 decoder。旧指南称 --stats 的默认内容与旧 rocprof 的 kernel 统计不同，需实际检查输出是 dispatch 列还是汇总。旧表列 CSV/JSON/pftrace/OTF2/rocpd、Perfetto UI 等输出；NVIDIA 的报告则为 .ncu-rep 或导出的 CSV，另用 Nsight Systems 读系统级时间线。跨工具同名字段和时间单位不能合并。')
    note([167,184,190],P,'host-waits-vs-stall','什么时候应从 Nsight Systems 时间线转向 kernel 内部的 stall？','若 cudaDeviceSynchronize 在宿主线程视图占很大比例（旧例以 50% 为排查线），它可能只在等待此前提交的 GPU 工作。先查调用前的 GPU 活动、隐式读回、训练迭代与 NVTX 界线，再判断是否能移除同步。Megatron 的 --profile 是应用开关，需从实际采集按 rank/iteration 定位。smsp__average_warp_latency_issue_stalled_dispatch_stall.pct 属 warp 调度层；这个百分比不是宿主线程的等待占比。')
    note([185,186],P,'old-rope-bw-counter','一个有效 GB/s 与工具的 throughput 百分比能否互相替代？','固定旧 cookbook 将某个 shared/float4/XOR 转置版本记为 323.6 GB/s、相对起点 2.73 倍；作者另给“理论带宽的 84.2%”和 NCU compute memory throughput 92%。不同列不共用分母。RTX 5060 的另一 RoPE 记录给有效 325 GB/s、所列物理参照 337 GB/s，原文印为 96.4%，另报 NCU 的 97%；先逐字段对齐有效读写字节与时间，不能把两个百分比当实际 DRAM 字节。')
    save('r16_a2_profile_reviewed_groups.tsv.gz','table physical old_id path blob lo hi sha256 status primary reason',[(rs[n]['table'],n,rs[n]['old_id'],rs[n]['path'],rs[n]['blob'],rs[n]['first'],rs[n]['last'],rs[n]['sha256'],st,ad,why) for n,(st,ad,why) in sorted(result.items())])
    print(len(result))
if __name__=='__main__':run()
