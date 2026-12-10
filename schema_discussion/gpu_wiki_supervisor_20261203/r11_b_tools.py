"""Scan source, tests, documentation and notebook inputs at the H1 gitlinks for explicit Nsight Compute references."""
import csv
import concurrent.futures
import re
import subprocess
from collections import Counter,defaultdict
from pathlib import PurePosixPath
from r09_b_common import rows,dump
from r09_b_h1 import ROOT
from r03_b_source import Objects
from r11_b_history import identifiers,tags

PAT=r'Nsight.Compute|(^|[^a-zA-Z0-9_])ncu([ "-]|$)|\.ncu-rep|smsp__pcsamp_|ncu_report|NCU_BIN'
GLOBS='*.py *.cu *.sh *.cpp *.h *.md *.rst *.ipynb *.cuh *.cc *.cmake *.txt *.yaml *.yml *.section *.toml *.rs'.split()
def disposition(repo,path,context):
    b=PurePosixPath(path).name
    if '/profiling/ppu/' in path:return 'history','PPU 的同名命令分派；按原平台归属，不能从命令名推定 NVIDIA 采集'
    if b.endswith('.png'):return 'history','原界面/插图；依同版文档，图像无原 Session 或数据条款，限定位'
    if b=='txl_fa_profile.ncu-rep':return 'old-h100','H100 PCIe 9.0 genuine roofline 2025.1.1.0；仅 locator'
    if 'records/' in path:return 'history','迁移对象与 index；按 R11 851 表和旧段读'
    if b=='ncu_classification.py' or b=='classify_ncu.py':return 'decision','前端与分类谓词共用，按 18 条分支台账解释'
    if 'ncu_helpers/' in path:
        tk={
        'ncu_utils.py':('launch','多 range 选 action，核 demangled 名/序号，默认第一个。模型字段与原件单位分开'),
        'disasm.py':('hotspots','按目的函数及 cubin 基址核实 fallback；附来源哈希和行图'),
        'source_metrics.py':('hotspots','逐 PC 实例 → 有可加性的量才可汇到行；保留 unassigned 与 out-of-cubin'),
        'source_evidence.py':('hotspots','按方位反查 source/PC 的结构化证据与已有分析文件'),
        'extract_stall_hotspots.py':('hotspots','按样本 correlation ID 和源行合并 stall，需真实 source counter'),
        'row_key.py':('launch','用稳定行键联查，需同模块/launch，空地址专记'),
        'warp_stalls.py':('hotspots','核样本总数 = cubin 内 + 外，行分配仍可缺失'),
        'analyze_reports.py':('read','固定 B200_KEY_METRICS 面板；读到 None 保留缺失，不能推 B300 为零'),
        'envelope.py':('read','输出总命中、已列记录与 auxiliary，截断后回原报告核'),
        }
        return tk.get(b,('read','源自外部 NCU helper；上游锁位未证同一 blob，逐文件核条件'))
    if b=='profile_nvidia.sh' and '/execution/' in path:return 'window','full 与可选 source 为两次调用；先核是否同一回放、参数、输入、几何'
    if b in {'ncu_profile.py','profile_nvidia.sh'}:return 'read',('远端宽/长表解析、带单位换算、按时长排序、限制输出；看原文件' if '/evaluation/' in path else '入口转向共享 ncu_profile 实现；不另计报告')
    if b=='source_diagnostics.py' or b=='extract_nvidia_asm.py':return 'hotspots','导入源视图或静态机器码；核模块、来源和 PC 证据层'
    if 'session-trace-mining' in path or 'opt-trace-mining' in path:return 'read','历史提取器或归因证据门槛；回同一原报告核字段、单位和窗口'
    if 'profile_guide.md' in path:return 'decision','旧版工具/症状指南回接 classifier 及原计数'
    if b=='quick_plot_pm.py':return 'scheduler','分时采样绘图，默认 gb100；先对目标卡目录核可用项'
    if b in ('test_mega_moe.py','run_ncu_mega_moe.sh'):return 'window','SM100 multi-rank 预热 JIT 后按 rank/一次 kernel 采，profile-only 跳过正确性'
    if repo.split('/')[-1] in ('FlashMLA','FlashMLA-for-sail','DeepGEMM','DeepGEMM-for-sail') and ('test' in path or b=='utils.py'):
        return 'window','查测试 harness 的 profiler 检测/组合，避免 Kineto/CUPTI 与外部采集冲突'
    if 'bench' in path and repo=='reference-projects/cuLA':return 'window','--ncu 调整 warmup 与测量迭代，bench_kda 的常规结果/校验路径需另核'
    if 'bench' in path and repo=='reference-projects/flashinfer':return 'window','bench 的 --ncu/single-run 窗按具体脚本取；无原报告数值'
    if 'hadamard_roofline' in path:return 'other-h100','H100 SXM Hadamard，EPT 与每 CTA warp 数、stall 和带宽见原表；模型排名可反转'
    if 'membound-sol' in path:return 'other-h100','作者 H100 HBM3 softmax 的已具名 DRAM 窗口与方法'
    if 'global_memory_coalescing' in path:return 'traffic','可用字节和物理事务不同，作者说明权限/小 grid 探针范围'
    if 'sm120_ncu' in path or 'benchmark_gemm_epilogues' in path:return 'old-sm120','RTX 5060 区分 timing 与 --profile-from-start off 采集窗'
    if 'bank_conflict' in path or 'hgemm' in path.lower() or 'swizzle' in path.lower():return 'traffic','读代码指向的 shared/LSU 指标或 swizzle 条件，按 load/store 与原访问宽度'
    if 'source correlation' in context.lower() or 'line-info' in context.lower():return 'hotspots','从编译调试选项取得行号；未证当前目标有逐 PC 动态计数'
    if 'gluon' in path or 'tilelang' in path or '/proton/' in path:return 'history','原前端案例的 profile 方法/工具比较，原卡旁注，不进 Programming'
    if 'cutedsl' in path.lower() or 'cute_dsl' in path.lower() or 'To collect performance with NCU' in context:
        return 'launch','示例的具体入口、形状及过滤参数须回同版路径；仅用于构造采集，不作目标卡实测'
    if b=='CMakeLists.txt':return 'read','配置期查找 profiler 工具或声明构建选项；未产生采集会话'
    if b.endswith(('.json','.yaml','.yml')):return 'read','候选路径、仪表板或 schema；未证明含可关联的 launch'
    if repo=='.' and '/execution/' in path or '/gateway/' in path:return 'read','工具选择/传输封装；原数据仍要按回显载体核对'
    return (tags(context) or ['read'])[0],'回源区分采集示例、作者局部观察、仅提及工具；记录中的指标/参数、原目标不可泛化'
def scan(lock):
    repo=lock['repo'];rev=lock['rev'];proc=subprocess.run(['git','-C',str(ROOT/repo),'grep','-I','-in','-E',PAT,rev,'--',*GLOBS],capture_output=True)
    assert proc.returncode in (0,1)
    by=defaultdict(list)
    for line in proc.stdout.decode(errors='replace').splitlines():
        m=re.fullmatch(r'.{40}:([^:]+):(\d+):(.*)',line)
        if m:by[m[1]].append(int(m[2]))
    return repo,by
def main():
    locks=[v for _,v in rows('r09_b_h1_locks.tsv')]
    hits={}
    with concurrent.futures.ThreadPoolExecutor(4) as ex:
        for repo,rr in ex.map(scan,locks):
            for p,lines in rr.items():hits[repo,p]=lines
    raw_n=len(hits); extra={}
    for i,r in rows('r03_b_reports.tsv.gz'):
        ident=r['repo'],r['path'];extra[ident]=f'r03_b_reports.tsv.gz:{i}';hits.setdefault(ident,[])
    indexed={}
    for ix,r in rows('r09_b_h1_paths.tsv.gz'):
        k=r['repo'],r['path']
        if (r['repo']=='.' and '/profiling/nvidia/' in r['path']) or re.search(r'(?:^|[_.-])ncu(?:[_.-]|$)|\.ncu-rep$|nsight.compute',PurePosixPath(r['path']).name,re.I):hits.setdefault(k,[])
        if k in hits:indexed[k]=r
    assert hits.keys()==indexed.keys()
    output=[];unique={}; bin_report='txl_fa_profile.ncu-rep'
    for l in locks:
        repo=l['repo']; reader=Objects(ROOT/repo)
        for rp,p in sorted(k for k in hits if k[0]==repo):
            r=indexed[rp,p];nums=sorted(set(hits[rp,p]));ip=extra.get((rp,p),'');context=''
            if p!=bin_report and not ('records/' in p or p.endswith(('.ipynb','.png'))):
                lines=reader.read(r['oid']).splitlines()
                for n in nums:context+='\n'+'\n'.join(lines[max(0,n-2):n+6])
            label,note=disposition(rp,p,context)
            scope='原代码/文档工具条件；原卡和采集版本仍依原调用' if r['file_license'] else '仅索引，具体文件权利待查'
            if p==bin_report or re.search('unknown|unresolved|unestablish|unclear|不明|未明|未定',r['file_license'],re.I):scope='仅索引；源字节/原表不转存'
            primary=unique.setdefault((r['oid'],label),len(output)+2)
            output.append([rp,r['rev'],p,r['oid'],','.join(map(str,nums)),ip,len(nums),r['file_license'],r['file_rights_row'],label,note,identifiers(context) if scope[:3]!='仅索引' else '',str(primary),scope])
        reader.close()
    dump('r11_b_tools.tsv.gz','repo revision path blob matching_lines earlier_report_locator source_line_hits file_license license_source main_question usable_or_limit source_metric_names_or_flags first_identical_blob_same_question rights',output)
    print('git grep explicit',raw_n,'union',len(output),'matched lines',sum(x[6] for x in output),'distinct blobs',len(set(x[3] for x in output)))
if __name__=='__main__':main()
