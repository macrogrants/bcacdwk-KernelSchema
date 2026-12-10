from r16_b_common import *
from r16_b_history import P
from r16_b_release import READ,ROLE,OUT,UNK
K='programming/cuda-cpp/grouped-tile-scheduling.md'
BF=P.replace('b300-capture-and-replay','b300-bf16-gemm')
def run():
    base='src/aka/execution/profiling/nvidia/ncu_helpers/';rev0=roots()['.']
    src=lambda f,a,b:url('.',rev0,base+f,a,b)
    append(P,'pc-counters-or-timed-samples','为什么同一报告的源码行停顿数与 timed-warp 样本表会不同',f"""从每种 stall 指标的实例读热点时，固定 helper 只接收有 correlation ID 的计数，把 ID 当 PC 并累加非零值；找不到 source_info 的 PC 放到 `("?", 0)`。另一条 timed-warp 路径逐条按实际 PC 与 stall reason 计数，并把 out-of-cubin 样本分开。其完整性检查要求 in-cubin + out-of-cubin = 总样本数，且有源码行的 in-cubin + 无行归属的 in-cubin = in-cubin 数。例如 100 个样本中 4 个在模块外，另 7 个模块内无源行，则行表只应解释 89 个。两个 helper 处理的源字段及筛选条件不同，比较前核对报告、action、采样集合及丢失归属。[逐 PC stall counters 与未知行]({src('extract_stall_hotspots.py',64,106)}) · [逐 timed sample 与模块边界]({src('warp_stalls.py',54,91)}) · [两条守恒式]({src('warp_stalls.py',203,216)})""")
    append(P,'tagged-reports','批量比较两个 NCU 报告时为什么要给每份文件独立 tag',f"""固定批处理工具接收重复的 --report 和 --tag，从每份报告选择 action，为 tag 单独保存完整指标归档及筛选后的量。比较输出根据 tag 取对应的指标集合，比对之前仍应复核具体 action、kernel、单位与工作量。两个路径只给一个 tag 会被命令行数量检查挡住。两个指向同一文件的 tag 也不形成两次独立运行。[实际取值与输出文件]({src('analyze_reports.py',48,94)}) · [输入数目检查]({src('analyze_reports.py',95,120)})""")
    append(K,'stream-k-reduction-unit','Stream-K 调度遇到没有 K 乘加的工作，应该结束还是继续','SM90 的 WorkTileInfo 用 k_tile_count 表示当前计算量，k_tile_remaining 跟踪整个工作单元剩余的 K tile。is_valid 在 count>0 或 is_separate_reduction 为真时成立。普通工作若 K_idx=4、count=2、每输出 tile 的 K tile 数为 6，则 is_final_split 为真；改为 count=1 就为假。独立规约单元 count=0 仍有效，此时 K_idx 被重用为 epilogue subtile 编号。主循环若只以 count==0 为结束条件，会跳过应进行的规约和写回。[SM90 真实结构与判断](https://github.com/NVIDIA/cutlass/blob/'+rev+'/include/cutlass/gemm/kernel/sm90_tile_scheduler_stream_k.hpp#L91-L154) · [历史调度原章](https://github.com/alibaba/atrex-kernel-agent/blob/'+old+'/gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/cutlass-tile-scheduling.md?plain=1#L173-L194)')
    operators={r['r13_line']:r for r in records('r16_b_old_dispositions.tsv.gz')};orig=defaultdict(list)
    for r in operators.values():
        orig[r['path'],r['start'],r['end']].append(r)
    pending=[r for r in records('r15_b_release_profile_sources.tsv.gz') if r['state']=='pending'];tt={k:dict(enumerate(records(k),2)) for k in {r['table'] for r in pending}};pout=[];sampleout=[];used=defaultdict(list);cmdreg=re.compile(r'^\s*(?:\$\s*)?ncu\s+(?:--[^\n]+?\s+)?python(?:3)?\s+(.+)',re.I)
    for z in pending:
        tb=z['table'];i=int(z['physical']);x=tt[tb][i];pg='';st='pending';why=''
        if tb=='r11_b_history_sections.tsv.gz':
            ms=orig[x['old_path'],x['start'],x['end']]
            if ms and all(m['status']==READ and m['primary'] for m in ms):pg=' | '.join(dict.fromkeys(m['primary'] for m in ms));st='read';why='源章、指纹区间与可回答事实逐一匹配'
        if tb=='r11_b_h3.tsv.gz' and x['source_key'] in ('OBS.audit','E11','NCU.manual'):
            if x['source_key']=='E11':pg=BF+'#other-captures';why='确有作为默认决策依据的作者文档；三个固定树缺六个原始附件，不能重算每次 launch'
            elif x['source_key']=='OBS.audit':pg=BF+'#one-launch';why='同公开原件的复查视图，固定报告与 action 保留一次观测身份'
            else:pg=P+'#report-pages';why='三份 2025.4 官方文档是版本化来源登记；原理、CLI 和发布说明分别保留证据类型'
            st='catalog'
        if tb=='r11_b_tools.tsv.gz':
            ls=lines(x['repo'],x['blob']);text0='\n'.join(ls);repo=x['repo'];pa=x['path'];rv=x['revision']
            if i in (92,96) and 'from aka.evaluation.ncu_profile import main' in text0 and not re.search(r'^def\s+\w+',text0,re.M):
                st='catalog';why='入口脚本只导入同一 aka.evaluation.ncu_profile.main 并执行，未引入其自身的采集指标、参数或时窗'
            elif i==70:pg=P+'#tagged-reports';st='read';why='原 helper 独立 tag、重复 report、数量不符与同 action 的边界'
            elif i==73 or i==78:pg=P+'#pc-counters-or-timed-samples';st='read';why='按原 helper 的分析路径比较 source_info、PC 或 timed samples，保留未归属样本'
            elif pa.endswith('CMakeLists.txt') and 'CUTLASS_ENABLE_PROFILER' in text0 and not re.search(r'\bncu\b|nsight compute|\.ncu-rep',text0,re.I):
                st='catalog';why='源码实际开关构建 CUTLASS 自带可执行 profiler；该 CMake 文件没有 NCU 调用、报告或计数。'
            elif valid_license(x['file_license']):
                for j,l in enumerate(ls):
                    if not cmdreg.match(l):continue
                    k=j;frags=[]
                    while k<len(ls):
                        t=ls[k].strip();frags.append(t.rstrip('\\').strip())
                        if not t.endswith('\\'):break
                        k+=1
                    cmd=' '.join(frags)
                    if len(cmd)>700 or '`' in cmd or 'examples/' not in cmd:continue
                    # Retain only the author's NCU method; no measured value or implementation is inferred from a CLI example.
                    tag='sample-'+hash_text(cmd)[:11];used[tag].append((repo,rv,pa,j+1,k+1,cmd));pg=P+'#'+tag;st='catalog';why='完整源码实际给 ncu 调用示例，使用者可核原参数；示例本身没有原始 NCU 采集版本、报告或设备结果'
                    sampleout.append((tb,i,rv,pa,x['blob'],j+1,k+1,cmd,pg));break
        pout.append((z['selector'],tb,i,z['subject'],st,pg,why or z['decision']))
    if used:
        tbl=['| 工程中的 NCU 示例 | 原位置 |','|---|---|']
        for t,v in sorted(used.items()):
            repo,rv,pa,a,b,cmd=v[0];tbl.append(f'| <a id="{t}"></a>`{cmd.replace("|","&#124;")}` | [{Path(pa).name}]({url(repo,rv,pa,a,b)}) |')
        append(P,'repo-cli','重跑作者 CuTeDSL 示例时应保留哪些形状与迭代参数','原件给出 ncu 命令、被调用的脚本和示例参数。移植命令时保留 dtype、tile/cluster、实际 M/N/K 与 --iterations，另记自己运行的 NCU 版本和 GPU；--skip_ref_check 的采集需要另窗做数值校验。\n\n'+'\n'.join(tbl))
    dump('r16_b_profile_review.tsv','selector table physical subject state primary decision',pout);dump('r16_b_profile_commands.tsv','table physical revision path blob first last real_command primary',sampleout);print(Counter(z[4] for z in pout))
    hist=[]
    for n in records('r15_b_release_old_intervals.tsv.gz'):
        if n['path'].endswith('cutlass-tile-scheduling.md') and 173<=int(n['start'])<=int(n['end'])<=193 and operators[n['r13_line']]['status']==UNK:
            hist.append((n['r13_line'],old,n['path'],n['start'],n['end'],n['digest'],K+'#stream-k-reduction-unit','原章示意与固定实现核工作单元的字段、工作有效性、最终 split 判词'))
    dump('r16_b_additional_history.tsv','r13_line rev path start end source_fingerprint primary decision',hist)
if __name__=='__main__':run()
