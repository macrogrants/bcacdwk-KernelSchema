"""Reconstruct physical table columns, scoped to an actual reader question with a same-table check.
Source prose/opaque labels that cannot be fully attributed by these rules are deliberately left to the prose pass.
"""
import html,math
from r16_a2_core import *
TYPES={
'measure':('programming/cuda-cpp/attention-measurement-windows.md','计时与算法工作量','先固定同一算子、输入、数据类型、测量窗口与版本。旧表中不具名的参数保持未知。带宽、TFLOP/s、百分数分别沿作者定义读取，缺独立原报告时只作署名的历史读数。相同数值出现在另一工作负载不能合并为同一次运行。'),
'profile':('profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-capture-and-replay.md','指标选择与分母','读一列之前先确定工具、原版本及按哪一级（线程、warp、CTA、SM 或整核）计数。只有同一 action 的可加量才能累加。以下旧资料是诊断方法或作者观察，只有明确给出的生产版本与报告可以归到特定采集。'),
'layout':('programming/cute-cpp/layout-and-pipelines.md','布局、tile 与参与者','把布局/fragment 的逻辑维度、内存顺序、线程参与者和复制宽度分别读。相同 tile 大小仍可能有不同的地址步幅、方向、对齐或 predication。用原始行列共同确认采用哪一项。'),
'protocol':('programming/cute-dsl/layout-and-pipelines.md','管线、阶段及资源','先标明生产者、消费者、stage/phase、等待与释放点。增加 stage 时检查每 CTA 的实际共享内存和驻留，要区分资源上限、配置选择与端到端实测。'),
'format':('programming/cuda-cpp/grouped-and-quantized-gemm.md','元素格式、矩阵与回写','每行的精度可能分别指输入、scale、累加或输出，数值范围、打包布局和速度的分母沿原列而定。不要把一种源格式的整数编码当作另一格式的数值转换。'),
'isa':('programming/ptx/historical-techniques.md','指令、目标与作用域','先确认这是版本化指令接口、编译映射、静态 ISA 例子还是原机计量。合法拼法及与 SASS 的实际对应，都取决于目标特性与构建产物。'),
'software':('programming/cuda-cpp/historical-techniques.md','分派、接口与输入条件','同一软件选项在不同卡、工具链和调用入口可能改变实际后端。按表内的条件、输入和动作选择，再另核当前版本或原始执行记录。')}
def cell(s):
    s=re.sub(r'\[([^\]]+)\]\([^)]*\)',r'\1',s)
    return s.replace('**','').replace('`','').strip()
def columns(line):
    line=line.strip()
    if '```|' in line:line=line[line.find('```|')+3:]
    if not line.startswith('|') and '|' in line:
        line=line[line.find('|'):]
    if not line.startswith('|'):return []
    # Ignore pipe delimiters inside inline code; an escaped literal is data in one cell.
    vals=[];part=[];inside=False;esc=False
    for ch in line.strip('|'):
        if ch=='`':inside=not inside;part.append(ch)
        elif ch=='|' and not esc and not inside:vals.append(cell(''.join(part)));part=[]
        else:part.append(ch)
        esc=ch=='\\' and not esc
    vals.append(cell(''.join(part)));return vals
def group_kind(h,p,labels):
    txt=' '.join(h).lower();ctx=p.rsplit('/',1)[-1].lower()+' '+labels.lower()
    if re.search(r'(tflop|gflop|gb/s|latency|speedup|wall.clock|time\b|baseline|performance \(|measur|bandwidth \(|µs|tflops|ms/step|est.*speedup)',txt):return 'measure'
    if re.search('metric|counter|rocprof|nsight|ncu|stall|utilization|occupancy',txt):return 'profile'
    if re.search('producer|consumer|stage|sync|barrier|schedule|pipeline|smem|register|resource|thread|warp',txt):return 'protocol'
    if re.search('layout|tile|tensor|stride|lane|bank|dimension|coordinate|address|shape|block size',txt):return 'layout'
    if re.search('operand|precision|exponent|mantissa|format|data type|data format|accum|dtype',txt):return 'format'
    if re.search('instruction|sass|ptx|mnemonic',txt):return 'isa'
    if re.search('condition|purpose|parameter|function|method|option|step|optimization|effect|technique|result|algorithm|role|type|target|feature|support|property|constraint|limitation|kernel|strategy|error|pitfall|issue|approach|meaning|input|output|symptom|cause|solution|backend|description|component|aspect|benefit|architecture|hardware|value|field|use|avoid',txt):return 'software'
    return None
units_re=re.compile(r'([+-]?[\d][\d,]*(?:\.\d+)?)\s*(µs|μs|us|ns|ms|s|GB/s|TB/s|TFLOPS|TFLOP/s|GFLOPS|GFLOP/s|GHz|MHz|GiB|MiB|KiB|KB|MB|GB|TB|W|cycles?)?\Z',re.I)
def numeric(v):
    m=units_re.fullmatch(v.strip());return (float(m[1].replace(',','')),m[2] or '') if m else None
def labels_context(src,a):
    header=next((s.strip('# ') for s in reversed(src[:a-1]) if re.match('^#{1,6} ',s)),'')
    prior=[q for q in src[max(0,a-12):a-1] if q and not q.startswith(('|','```','#','---'))]
    detail=[]
    for line in prior:
        if re.search(r'(?i)measured on|\bGPU\b\s*[:=]|\b(?:shape|dtype|input|version|config(?:uration)?|batch(?: size)?)\s*[:=]|\bM\s*=|\bN\s*=|warmup|\b(?:unit|benchmark)\s*[:=]',line):
            # Preserve short technical value clauses; longer explanatory prose remains in the source and does not become a guessed device.
            en=re.findall(r'(?:[A-Za-z_][\w./ -]{0,25}[:=]\s*[-+()a-zA-Z\d][\w,.+××/ _-]{0,45}|(?:NVIDIA |AMD )?(?:H800|H100|H200|B200|B300|RTX ?(?:PRO )?\d{4}|MI\d{3}X)(?: SXM[0-9]*| PCIe)?|(?:CUDA|CuTe DSL|NCU|ROCm) [\d.]+)',line)
            detail.extend(a.strip().strip('*') for a in en if len(a.strip())>2)
    return header,list(dict.fromkeys(detail))[:9]
def run():
    old=list(rows('r16_scope_max2_old_tasks.tsv.gz'));grp=defaultdict(list)
    for r in old:
        if r['input_shape']=='表数据行，列头已还原':grp[r['path'],int(r['table_head']),int(r['table_end'])].append(r)
    already={int(v['r13_line']) for fn in ('r16_a2_old_case_dispositions.tsv','r16_a2_old_profile_chapters.tsv') for v in rows(fn)}
    result=[];model=defaultdict(lambda:defaultdict(list));data=[]
    for (p,h,e),rs in grp.items():
        blob,src=original('@old',OLD,p);cols=columns(src[h-1]);heading,context=labels_context(src,h);kind=group_kind(cols,p,heading)
        if not cols or not kind:continue
        pg,tit,why=TYPES[kind];title=src[0].lstrip('# ').strip()
        if title.startswith('---') or not title: title=Path(p).stem
        selected=[];meta=[]
        if len(cols)<2 or len(cols)>14 or any(len(x)>120 for x in cols):continue
        # A comparison board without admissible original measurement/identity is kept as source metadata. Do not turn aggregate leaderboards into machine ceilings.
        stmt=' '.join(src[:14]);assembled=bool(re.search('Zhihu|community articles|SOTA.*survey|compiled from .*articles',stmt,re.I))
        if assembled and kind=='measure':continue
        for r in rs:
            i=int(r['r13_id']);a=int(r['start']);b=int(r['end'])
            if i in already or a!=b:continue
            vals=columns(src[a-1])
            if len(vals)!=len(cols) or not vals[0] or any(len(x)>135 or len(x.split())>20 for x in vals):continue
            if any(re.search(r'PRIVATE KEY|sk-[A-Za-z0-9]{20}|/home/|/tmp/',x) for x in vals):continue
            if not any(x.strip() for x in vals[1:]):continue
            # Preserve rows of quantitative results as original claims. Citation-only cells are not technical data.
            if all(x in ('/','-','—','') for x in vals[1:]):continue
            if re.search(r'^(?:materials?|documentation|related docs?|file path)$',cols[0],re.I):continue
            fg=digest(repr((p,h,cols,vals)))[:13];anc='origin-cell-'+fg
            branch='；'.join(html.escape(k or '（原列标题空）')+'='+html.escape(v or '（原格为空）') for k,v in zip(cols[1:],vals[1:]))
            deriv=''
            vals0=[(k,v,numeric(v)) for k,v in zip(cols[1:],vals[1:])]
            if len(vals0)>=2:
                before=next(((k,v,j) for k,v,j in vals0 if j and re.search('(?i)^(?:before|pre.fix|baseline)',k)),None);after=next(((k,v,j) for k,v,j in vals0 if j and re.search('(?i)^(?:after|post.fix|optimized)',k)),None)
                if before and after and before[2][1]==after[2][1] and before[2][0]>0:deriv='；后/前按原二列算为 '+format(after[2][0]/before[2][0],'.4g')+'（无量纲）'
            err=''
            signature=' '.join(vals).lower()
            corrections=[('warp_issue_stalled_wait_per','wait 表示等待固定时延依赖等，不能据其单列归为 CTA barrier；同步另查 barrier 分类。'),('warp_issue_stalled_not_selected','not_selected 表示 warp 已具备发射资格但未被选中，不能据此独判 occupancy 不足。'),('warp_issue_stalled_long_scoreboard','长 scoreboard 是对 L1TEX 等操作的依赖，原列不能区分 DRAM miss、L2 命中和其他路径。'),('warp_issue_stalled_short_scoreboard','短 scoreboard 涉及 MIO 路径依赖，单独这一项不能定位到 shared bank 冲突。'),('wavefronts_mem_shared_op_','单位是 shared 路径的 wavefront，不是 load/store 指令条数。一请求可需要多次 wavefront。'),('sass_inst_executed_op_ldl','LDL 访问线程 local 空间，局部数组或显式栈存储也会产生 LDL。寄存器溢出须以编译资源、SASS 与同窗流量交叉证明。'),('launch__occupancy','launch__ 系列资源/占用模型是理论 launch 量；实测 occupancy 使用相应 active warps 指标及时间分母。'),('inst_executed.sum','sum 是整段计数，求发射率或吞吐需另除同窗周期、时间及相应 SM/warp 分母。')]
            for term,explanation in corrections:
                if term in signature:err+=explanation
            if 'sm120-fused-fa-epilogue-nvfp4-bf16-optimization' in p:
                if a in (16,195,208):err+='按同表端到端时间 1824.88/1734.85=1.052×。结案 acf6e79 交付 V0；混合路径归档。16 倍是对字节数估算的比值，实际分派未证。'
                if a in (17,18,209,210):err+='此项为作者未执行的计划估算。'
                if 262<=a<=267:err+='按本表各行列值，完整六个长度的端到端范围是 1.26–1.85×。Stage 0 sum 与单 epilogue 加速比分母不同。'
            if 'sm120-flash-attn-vllm-no-fast-path' in p and 'ceiling' in signature:err+='作者仅以字节数和带宽估算理想时间，未由此观测实际后端分派。'
            if 'sm120-gdn-decode' in p and ('87.7%' in signature or '87.68%' in signature):err+='Speed-of-Light 汇总有自己的峰值分母。独立 memcpy 比值和具名 DRAM 指标需分别读取。'
            if err:branch='原表记载：'+branch+'。复核原义：'+err
            case='历史汇编列值，未取得相应卡/独立样本。' if assembled and kind=='measure' else ''
            selected.append('| <a id="'+anc+'"></a>'+html.escape(vals[0]).replace('|','&#124;')+' | '+branch.replace('|','&#124;')+deriv+' | [L'+str(a)+']('+ref('@old',OLD,p,a)+') |')
            meta.append((r,anc))
            data.append((i,p,blob,a,h,e,digest(src[h-1]),json.dumps(cols,ensure_ascii=False),json.dumps(vals,ensure_ascii=False),heading,json.dumps(context,ensure_ascii=False),deriv,case))
        if not selected:continue
        label=(heading or title);text='**'+html.escape(label)+'**。原表首列为 '+html.escape(cols[0] or '配置/实现（旧表未命名）')+'，其他原列按各自原始字段配对。'
        if context:text+=' 表前明确写出的工况或标签包括 '+html.escape('；'.join(context))+'，多设备对照仍以本行/列自己的设置为准。'
        if assembled and kind=='measure':text+=' 这是旧社区汇编，缺同窗原卡/独立样本时仅作原作者列值，不能给 B300 补测。'
        text+=' [固定表头与原节]('+ref('@old',OLD,p,h,e)+')\n\n| 原问题、对象或输入 | 各列的值或有条件的技术判断 | 原行 |\n|---|---|---|\n'+'\n'.join(selected)
        model[pg][p].append(text)
        for r,anc in meta:result.append((r['r13_id'],p,blob,r['start'],r['end'],r['source_sha256'],READ,pg+'#'+anc,'固定表头、原行/列语义、原始窗口和归属明示；独立数据字段可回源，同名量不能跨工况合并。',ref('@old',OLD,p,int(r['start']))))
    for pg,files in model.items():
        kind=next(k for k,v in TYPES.items() if v[0]==pg);intro=TYPES[kind][2]
        for p,sections in sorted(files.items()):
            first=next((x.strip('# ') for x in original('@old',OLD,p)[1][:18] if x.startswith('# ')),Path(p).stem)
            intro+='\n\n<details>\n<summary>'+html.escape(first)+' · '+str(len(sections))+' 张有独立条件的表</summary>\n\n'+'\n\n'.join(sections)+'\n\n</details>'
        wiki_section(pg,'legacy-evidence-rows','旧资料的'+TYPES[kind][1]+'在同一张原表中怎样核对？',intro)
    save('r16_a2_old_table_dispositions.tsv.gz','r13_line path blob lo hi sha256 status primary reason source_url',result)
    save('r16_a2_old_table_context.tsv.gz','r13_line path blob line header table_end header_sha256 columns row_values source_heading surrounding_conditions independent_ratio scope',data)
    print('paired',len(result),'eligible table rows',len(grp),'original tables')
if __name__=='__main__':run()
