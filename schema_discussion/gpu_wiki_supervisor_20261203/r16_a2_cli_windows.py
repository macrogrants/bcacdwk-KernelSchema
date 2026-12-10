"""Read CLI examples as versioned examples with actual selectors, output and missing run evidence."""
from r16_a2_core import *
import shlex,sqlite3,html
from r16_a2_db import DB
P='profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-capture-and-replay.md'
AMD='hardware/amd/MI300X_hardware_datasheet.md'
supported={}
def tokenize(s):
    lines=[x.strip() for x in s.splitlines() if x.strip() and not x.strip().startswith(('#','```','~~~'))]
    if not lines:return []
    joined='\n'.join(lines);joined=re.sub(r'\\\s*\n\s*',' ',joined);out=[]
    for l in joined.splitlines():
        if not l:continue
        l=re.sub(r'^(?:\$\s+|sudo\s+)','',l)
        try:args=shlex.split(l,comments=False,posix=True)
        except ValueError:return []
        if not args:return []
        if args[0]=='env':
            args=args[1:]
            while args and re.fullmatch(r'[A-Z_0-9]+=[^\n]+',args[0]):args=args[1:]
        if not args:return []
        tool=Path(args[0]).name
        if tool not in ('ncu','rocprofv3','rocprof','nsys','ncu-ui'):return []
        if len(args)>100 or re.search(r'sk-[a-z\d]{10}|(?:https?://|PRIVATE KEY)',l,re.I):return []
        opts=[];rest=[]
        for x in args[1:]:
            if x in ('|','&&',';','||','>>','>','2>&1'):break
            if x.startswith('-'):opts.append(x)
        if not opts and tool!='ncu-ui':return []
        out.append((tool,args,opts,l))
    return out
def explain(tool,opts,args):
    opts0={a.split('=')[0] for a in opts};h=[]
    if tool in ('ncu','ncu-ui'):
        if opts0&{'--query-metrics','--list-sections','--list-sets','--list-chips','--query-metrics-mode'}:h.append('查询候选名字或采集能力，不产生 kernel 运行值')
        if opts0&{'--import','-i'} or tool=='ncu-ui':h.append('读取已有报告，读取器版本与报告生产端分开')
        if opts0&{'--csv','--page','--print-units','--print-details','--print-summary'}:h.append('选择报告页/导出格式，保留原 metric 单位和聚合范围')
        if opts0&{'-k','--kernel-name','--kernel-name-base','-c','--launch-count','-s','--launch-skip','--launch-skip-before-match','--nvtx','--nvtx-include','--target-processes','--kernel-id'}:h.append('过滤 kernel、NVTX 或进程/launch，须确认最终实际命中的 action')
        if opts0&{'--metrics','--section','--set','--sampling-interval','--sampling-max-passes'}:h.append('按列举的计数器、section 或采样配置收集；缺值和权限失败另记')
        if opts0&{'--export','-o','-f'}:h.append('选择报告路径；-f 时会覆盖同名输出')
        if opts0&{'--replay-mode','--cache-control','--clock-control','--profile-from-start','--app-replay-match','--app-replay-mode'}:h.append('控制 replay、缓存/时钟或采集范围，独立时间窗应相应注明')
        if opts0&{'--communicator','--communicator-num-peers','--communicator-tcp-num-peers','--lockstep-kernel-launch','--communicator-shmem-num-peers'}:h.append('多进程参数按 2025.4.1.0 的实际帮助验证；旧 tcp peer/共享内存拼法可能被拒')
        if opts0&{'--source-folders','--import-source','--print-source'}:h.append('关联 source/SASS，要求匹配同一次构建的行号或 cubin')
    elif tool=='nsys':
        if 'profile' in args:h.append('采集时间线，按被捕获的进程、CUDA/NVTX 与时间范围判断主机/设备是否重叠')
        if 'stats' in args or 'export' in args:h.append('读取时间线统计或导出；API wall、kernel duration 和 gap 的分母不同')
    else:
        if '--att' in opts0:h.append('采集 AMD Thread Trace；decoder 与 ROCm SDK/库需匹配，命令不证明已有可解码 .att')
        if opts0&{'--kernel-trace','--sys-trace','--runtime-trace','--hip-trace','--hsa-trace','--memory-copy-trace'}:h.append('按指定系统/API/dispatch 类别记录 trace，单 kernel 窗与端到端 wall 分开')
        if opts0&{'-i','--input','--pmc','--list-avail','--extra-counters','--list-metrics'}:h.append('读取 counter 配置、查询可用性或按指令/硬件事件计数，保留原设备和单位')
        if opts0&{'--pc-sampling','--pc-sampling-beta-enabled','--pc-sampling-unit','--pc-sampling-method','--pc-sampling-interval'}:h.append('按取样方法、单位和间隔定位 PC；不要把命中次数直接当单条延迟')
        if opts0&{'--output-format','-f','--output-directory','-d','--output-file','-o','--perfetto-backend','--perfetto-buffer-size'}:h.append('导出格式及缓冲属于采集器设置，不是目标 GPU 的资源数')
    return '；'.join(h) or None
def run():
    seq=[];tables=defaultdict(list);old=[];prof=[]
    material=[]
    for r in rows('r16_a2_profile_material.tsv.gz'):
        if r['table']=='r11_b_history_sections.tsv.gz':material.append(('pf',r['physical'],r['path'],r['blob'],int(r['first']),int(r['last']),r['original'],r['sha256'],r['old_id']))
    db=sqlite3.connect(DB);material+=list(('old',str(i),p,b,lo,hi,s,sh,'old:'+str(i)) for i,p,b,lo,hi,s,sh in db.execute('select i,path,blob,lo,hi,source_text,digest from old'))
    seen={}
    for kind,i,p,b,lo,hi,text,sh,oid in material:
        cli=tokenize(text)
        if not cli:continue
        parts=[]
        for tool,args,options,native in cli:
            ex=explain(tool,options,args)
            if not ex:break
            pg=AMD if tool.startswith('rocprof') else P
            # The displayed method is a re-expression of command selection. Never publish executable shell expansion or a private input.
            values=' '.join(html.escape(x).replace('|','&#124;') for x in args[1:])
            tagid='command-'+digest(tool+repr(args[1:]))[:13];ad=pg+'#'+tagid
            if ad not in seen:
                observed=tool
                if tool=='ncu':
                    absent=[]
                    for q in [o.split('=')[0] for o in options if o.startswith('--') and o!='--']:
                        if q not in supported['ncu']:absent.append(q)
                    observed+='；本机 2025.4.1.0 帮助未列 '+', '.join(absent) if absent else '；具名长选项已与本机 2025.4.1.0 帮助对照，未运行目标'
                else:observed+='；固定旧章示例'
                row='| <a id="'+tagid+'"></a>'+observed+' | <code>'+values+'</code> | '+ex+' | [原章]('+ref('@old',OLD,p,lo,hi)+') |'
                tables[pg,tool].append(row);seen[ad]=True
            parts.append(ad)
        if len(parts)!=len(cli):continue
        addr=' | '.join(dict.fromkeys(parts));why='原范围含完整命令，已核参数、选择的工具动作及其用途。没有由命令推定生产版或实测输出。'
        if kind=='pf':prof.append(('r11_b_history_sections.tsv.gz',i,oid,p,b,lo,hi,sh,READ,addr,why))
        else:old.append((i,p,b,lo,hi,sh,READ,addr,why,ref('@old',OLD,p,lo,hi)))
    for pg in {p for p,t in tables}:
        body='从要获取的 evidence 选择命令。下面保留旧例中实际出现的参数以及缺件：占位的应用、过滤正则和输出文件必须在真实环境填写。查询/导出、请求采集和已有某次报告是三个不同状态；仅接受参数不会验证设备或应用已执行。'
        for (p,t),ls in sorted(tables.items()):
            if p!=pg:continue
            body+='\n\n<details>\n<summary>'+t+' 旧命令的选择条件</summary>\n\n| 工具/版本边界 | 原参数（数据，不直接执行） | 能检查什么 | 来源 |\n|---|---|---|---|\n'+'\n'.join(ls)+'\n\n</details>'
        wiki_section(pg,'legacy-tool-option-semantics','如何辨别旧命令选择了哪次采集、哪些指标，还是只导出或查询？',body)
    save('r16_a2_old_tool_calls.tsv.gz','r13_line path blob lo hi sha256 status primary reason source_url',old);save('r16_a2_profile_cli.tsv.gz','table physical old_id path blob lo hi sha256 status primary reason',prof)
    print(len(seen),'valid forms',len(old),'old',len(prof),'profile')
if __name__=='__main__':
    helptext=subprocess.check_output(['ncu','--help'],text=True);supported['ncu']=set(re.findall(r'--[A-Za-z0-9_-]+',helptext));run()
