"""Write reader materials and the separate source-to-answer audit from the signed snapshot."""
import csv, gzip, html, io, json, os, posixpath, re, shlex
from collections import Counter, defaultdict
from pathlib import Path, PurePosixPath
from urllib.parse import unquote
from opt02_a_build import CAT, CAT_PATH, D, ANCHOR, read_sources, tsv_file, table_bytes
from opt02_a_tables import model, sgemm
from opt03_a_editing import clean_evidence, clean_paragraph
from opt03_a_table_view import cap, contexts, aggrows, problem_name, read_points

P = Path.home() / 'gpu_wiki_portable_work_20261204/gpu_wiki'
src = read_sources(None)
scopeclass=contexts(src)
entries = {v.path: v for v in CAT.values()}
leads = dict(line.split('\t',1) for line in (D/'opt03_a_leads.tsv').read_text().splitlines())
assert len(leads)==len(CAT)==111
coord = {(x['old_path'],x['old_fragment']): x for x in tsv_file(D/'opt02_a_mapping.tsv.gz')}
links_b = {(x['old_path'],x['old_fragment']): x for x in tsv_file(D/'opt02_b_mapping.tsv.gz')}
mapped = {**links_b,**coord}
titles = {**{r['path']:r['title'] for r in tsv_file(D/'opt02_b_entries.tsv')}, **{e.path:e.title for e in CAT.values()}}
ranges = tsv_file(D/'opt02_a_content.tsv.gz')
line_dest = {}
for r in ranges:
    for n in range(int(r['first_line']),int(r['last_line'])+1):
        line_dest[r['old_path'],n] = (r['new_path'],r['new_fragment'])
DATA = defaultdict(lambda:defaultdict(list))
records = {}
tab_cat = Counter()
ctxlinks=defaultdict(list)
reglinks=re.compile(r'\[([^\]\n]+)\]\(([^)\s]+)\)')
refdef=re.compile(r'^\[[^]]+\]:')
key=re.compile(r'`get ([\w-]+):([^\x60]+)`')
trule=re.compile(r'^\s*\|\s*:?-{2,}')
gathered=defaultdict(lambda:defaultdict(list))
groups_by_key={}
pcoordinates=defaultdict(list)
controls={(r['old_path'],int(r['line'])):r for r in tsv_file(D/'opt02_a_controls.tsv')}
def cols(l):
    return [v.strip() for v in l.strip().strip('|').split(' | ')]
def stripped(l):
    return ANCHOR.sub('',l).strip()
def rel(path, dest):
    return posixpath.relpath(dest, posixpath.dirname(path))
def group_id(p,n,s,oldg):
    if p.endswith('/flashinfer-operator-windows.md'):
        if n<=79: i=21003
        elif n<=186 or n>=319: i=21004
        else:i=21005
        frag=s['heading'] if s['heading'] and re.fullmatch('[a-z0-9_]+',s['heading']) else 'measurement-conditions'
        return CAT[i].path,frag.replace('_','-')
    return oldg
def tag(l):
    return re.sub(r'^(?:[^/]+/)*','',l).removesuffix('.md').replace('_',' ')
def plain_key(t,val):
    if t=='q':
        a=unquote(val).split('/',1)[-1].replace('gpu.gpc.tpc.sm.','SM.').replace('gpu.gpc.','GPC.').replace('gpu.','GPU.')
        return problem_name(a)
    if t=='n':return '`'+val.replace('gpu.','GPU.')+'`'
    return ''
def clean(s):
    s=stripped(s).replace('&#124;', ' / ').replace('-&gt;', '→')
    s=re.sub(r'\[([^\]\n]+)\]\([^\n)]*\)|\[([^\]\n]+)\]\[[^\]\n]+\]', '',s)
    s=re.sub(r'`derive ([^`]+)`',lambda m: (' '.join(m[1].replace('--','').split()).replace('peak_bandwidth','层级带宽').replace('ridge_point','脊点').replace('tensor_peak','张量峰值').replace('occupancy','理论驻留').replace('stage_count','流水级数')),s)
    s=key.sub(lambda m:plain_key(*m.groups()),s)
    s=re.sub(r'`(?:cells |get |[ipfcdntq]:|pr:|sources/|configs/|data/|/|\$A|[\w.\-]+/(?:data/|raw/|[\w-]+\.json))[^`]*`','',s)
    s=re.sub(r'(?:\b(?:f|c|p|q|i|d|pr|n):[\w-]+/[\w./%:&~-]+|\b(?:f|i):[\w.:-]+/merged)', '',s)
    s=re.sub(r'\b(?:[a-fA-F0-9]{32,64}|(?=[a-f0-9]{8}\b)(?=[a-f0-9]*[a-f])[a-f0-9]{8})\b','',s)
    s=re.sub(r'[（(]\s*[）)]|\[\s*\]','',s)
    s=re.sub(r'\b(?:H(?:0[1-9]|1[0-9])|P\d\d|M0\d\d|M9\d\d|C\d\d|PR\d{3})(?:\b|(?=[\u4e00-\u9fff]))','',s)
    s=re.sub(r'(?:\b(?:source[s]?|config[s]?|data|gpu-wiki|b300kb)/[A-Za-z0-9_./#:\[\]%=-]+|\b[\w.-]+\.(?:jsonl?|csv|py|md|txt):[\w.\-/–,]+)','',s)
    s=re.sub(r'(?<![A-Za-z])(?:L|lines?\s+)\d+[–-]\d+(?:；保留)?|\bL\d+(?=\s*(?:key=|·))','',s)
    s=re.sub(r'(?:\bS\d+(?:\.(?:SSS?|p|T|F)\d+)+\s*)','',s)
    s=re.sub(r'(?:\b(?:row|tr|td)=?\s*\d+[, ]*)+(?=$|[ ·])','',s)
    s=re.sub(r'(?:probe|探针|驱动脚本|source|runner)=[^；，·]*\.(?:cu|py|sh)(?:[:#]\S+)?[； ]*','',s)
    s=re.sub(r'(?:算法包|项目|API)的原入口','原实现',s)
    s=re.sub(r'此请求未单列其他计算量|该次只返回接口或参数说明|[（(]stored as[^)）]*[)）]|(?:来源[：:]?)?\$A(?:\s*本地)?','',s)
    for pre,to in [('前期资料 PC','早期指令采样'),('前期资料','历史'),('ATH','独立微测'),('Athanor','独立微测'),('athanor','独立微测'),('AKA','历史规格'),('原授权读者','读者'),('原键','字段'),('原格','工况'),('原返回','报告'),('原投影','该曲线'),('回源','核实'),('对拍','比对'),('同次返回','同次计算'),('原单元格','该工况'),('reference-derived','据规格推导'),('model-derived','模型推导'),('structural convention','结构约定'),('blocked','缺实测'),('原列 —','—'),('迁移后的',''),('迁移出的',''),('迁移记录中','早期汇总中'),('前史','历史'),('原 unit 未列','未注明单位'),('探针标签','测试名'),('原 unit','单位'),('get 未另列 unit','该单项未注明单位'),('本页原机','实验设备'),('原表原','表中'),('原卡','设备'),('取得方法与原定位','测量方法'),('原件未给','未给'),('原出处','来源'),('原输入','输入'),('原始原','原'),('原作者列或复算','作者计算与复算'),('原实验','实验'),('原索引','序号'),('原测','实测'),('源稿','报告'),('bit_exact','逐位一致'),('原命令','实验参数'),('原输出','输出'),('原条件','条件'),('原字段','字段'),('case 0','首个输入'),('原单位','单位'),('原结果','结果'),('原作者','作者'),('按原','按'),('源格只有状态、执行旁证或探针返回量','仅有执行状态或计数，未给该性能量'),('作者判词','作者判读'),('判词','作者判读'),('授权查询',''),('源表数组中的一个投影；须按相应轴和量名解释','仅给返回顺序，物理轴按下列条件解释'),('原机','实验机'),('旧章','技术笔记'),('旧库','软件参考'),('旧档','历史规格'),('旧文','技术说明'),('旧表','参考表')]:
        s=s.replace(pre,to)
    s=re.sub(r'(?<![\u4e00-\u9fff])(?:见|参见|读|回查|取自|拼法查|查)\s*(?:同族\s*)?(?=\s*[。，；·]|\s*$)','',s)
    s=re.sub(r'\b(?:[a-z_]+\.b300\.[\w.:-]+|mechtree\.[\w.:-]+|blackwell\.structural\.[\w.:-]+)\b','',s)
    s=re.sub(r'(?<![\w.])measured(?![\w.-])','实测',s)
    s=re.sub(r'(?<![\w.])unknown(?![\w.])','未确定',s)
    s=re.sub(r'(?:(?:来源|原)?(?:行|列)\s*\d+(?:[、–-]\d+)*[，,]?\s*)?(?:\b(?:key|line)=\S+)', '',s)
    s=s.replace('；','，').replace('; ','，').replace(' ·  · ',' · ').replace('。。','。').replace('，。','。')
    s=re.sub(r'\s*[·、，]\s*(?=[·、，。]|$)','',s)
    s=re.sub(r'\s+',' ',s).strip(' ，·、')
    s=s.replace('固定 该实验的 derive 在其','在该').replace('原方法与回查','测量或观察方法').replace('实际窗及限制','计时窗口与限制')
    return clean_evidence(s)
# Source-only evidence columns, after considering those which also carry conditions.
skipcols={'原件','来源','证据','原件定位','可复核的证据','CSV 列','原行','对应原记录','原记录','授权原件','原作者列或复算：原位置','工况与回证','出处','回源','复查','固定章节','固定代码','固定原件','分析表原行','作者输出','原 JSON 路径','取得方法与原定位','对应的公开查询入口','实见来源 ID','署名来源，CC BY 4.0','源行','可复验的正式查询','正式入口','原件位置','固定 JSON 位置'}
colnames={'测量主题':'操作或负载','参数或技术问题':'属性或实验项','值与原单位':'值与单位','原卡、方法及输入':'设备、方法与输入','ATH 字段与授权查询':'物理量或条件','确切原字段':'曲线','原主题及设备':'运行配置','实际使用这些来源的机制与量':'模型分支与量','正式调用':'计算对象与参数','适用操作或分支':'匹配的操作或分支','字段证据与原分支':'字段性质','字段证据':'字段性质','字段来源':'字段性质','对照的来源':'对照条件','后端与工况':'后端','适用对象与出处':'适用对象','原操作、字段或问题':'对象或问题','原列名、数值及口径':'规格或量值','适用范围与固定来源':'设备与适用条件','本索引的读数和计量身份':'读数与性质','原条件与窗口':'条件与时间窗','回查一个实见点':'','原测窗口与静态条件':'窗口与编译条件','数值、原单位或判断':'数值或结论','旧章所述的改动或数值':'实现与限制','对应工况':'操作与工况','这些工况未给的字段':'未单列的物理量','已知条件或失败原因':'可用条件或失败原因','原记录与操作数':'操作数与指令','所选结果或答题范围':'计算结果','原操作、窗口与状态':'操作与测量窗','操作数、并发及工作集':'输入与并发','字段、单位与窗口':'观测','条件下的技术结论':'结果','观测方法':'判定方法','助记符与作者报告的 SASS':'操作与实际 SASS','原测量':'测量','量、单位及状态':'值、单位与证据等级','该工况的其他量':'拟合、对照与其他读数','原设备、单位或仍缺的证据':'适用条件与未确定项'}
status_map={'核验':'运行或静态核对','实测':'实测','experimental':'实验性','literature':'文献','structural':'结构','placeholder':'占位'}
def entryout(path,frag,p,n,kind,header,value):
    DATA[path][frag].append((kind,header,value,p,n))
    records[p,n]=('fact' if kind!='code' else 'example',path,frag,'')
def drop(p,n,reason):
    records[p,n]=('remove','','',reason)
def notice(path, p, s):
    for label,href in reglinks.findall(s):
        if '://' in href:continue
        f,_,a=href.partition('#')
        dest=posixpath.normpath(posixpath.join(posixpath.dirname(p),f)) if f else p
        rule=mapped.get((dest,a)) or mapped.get((dest,''))
        if rule and rule['new_path'] in titles and rule['new_path']!=path:
            ctxlinks[path].append((rule['new_path'],rule['new_fragment']))
def key_from(s):
    return next((v for k,v in key.findall(s) if k=='c'),None)
def normop(s):
    return s.replace('；','，').replace('<br>',' · ').replace('&#124;',' / ').replace('-&gt;','→')
def status(v):
    v=clean(v)
    return v.split(' · ')[0].strip(' ，·') or '未单列'
def derive_scope(s):
    return re.sub(r'^(?:#+\s*|\d+\.\s*)','',s)
def prose(s):
    # Drop sentences whose sole subject is a previous evidence workflow.
    s=re.sub(r'(?<!\.)[。](?=\S)', '。 ',s)
    clauses=re.split(r'(?<=[。！？])\s*',s)
    out=[]
    for c in clauses:
        if re.search(r'(?:^|[。 ])(?:原授权读者|ATH 选|通过固定版本|可从原|原键都能|使用原|查看此题|每行可以使用|每行可查原|同一原格的正式键|用上述|本文所引资料|只回指|授权回|ATH 读数面向|ATH 选读|原四类来源|来源 UID|原页所列|发布树的同名|旧索引的地址)',c):continue
        if re.search(r'query\.sh|\bath get\b|\bcells\s+c:|csv_facts|cross_ref\.md|reconcile_report\.md|\bB300_KB|ATH_[A-Z]|/home/|/Users/',c):continue
        if re.search(r'按[^。]{0,16}授权|授权(?:者|接口|查询|读者)|通过[^。]{0,12}原键|回查各条|私有查询',c):
            c=re.split('。|；',c)[0]
            if re.search('授权|原键',c):continue
        if re.search(r'先选带类型与修饰符的变体|原键区分实测字段|下方的机制观察|选择指令和活动 warp 后|本族保留指令行为和 SASS|作者对族页赋予实测标签|原返回含 [0-9]+ 个',c):continue
        t=clean(c)
        if t and not re.fullmatch(r'[。·，、\[\]（）?* ]+',t):
            out.append(t)
    return clean_paragraph(' '.join(out).strip())
def cell_value(h,v):
    if h.startswith('PTX 9.1 输入') or h in ('sm_103','sm_103a','sm_103f'):
        t=reglinks.sub('',stripped(v))
        return re.sub(r'\s*·\s*`[0-9a-f]{16,64}`', '', t).strip(' ·')
    if h.startswith('对应工况'):
        k=key_from(v)
        return groups_by_key.get(k,'') if k else clean(v)
    if h in ('字段证据','字段来源','字段证据与原分支'):
        return status(v)
    if h in ('测量主题',):
        return tag(v).replace('gap spec v2','探针覆盖边界').replace('reconcile report','交叉测量').replace('cross ref','关联条件')
    if h=='原主题及设备':
        return clean(re.sub(r'^[\w-]+/PR\d+\s*·?\s*','',v))
    if h=='探针族':
        return clean(v.strip('`').removeprefix('c:').strip('/').replace('_',' '))
    if h in ('原方法与回查','方法与独立对照','实际窗及限制','原卡、步数、逐行出处','方法、条件和 ATH 原键','原结果与定位'):
        v=key.sub('',v)
    if h=='所查问题' or h=='原成员与精确定位':return ''
    if h=='实见来源 ID':return ''
    if h=='具名元件':return clean(v).strip(' ·，')
    if h=='原方法与回查':
        return clean(key.sub('',v))
    if h in ('原卡、方法及输入','适用范围与固定来源','适用范围'):
        v=re.sub(r'\bL\d+[–-]\d+；保留\s*·?','',v)
    if h in ('原操作、窗口与状态','操作数、并发及工作集'):v=normop(v)
    if h in ('正式调用','适用操作或分支','条件下的技术结论','变体','助记符与作者报告的 SASS') or 'get' in v and h=='ATH 字段与授权查询':
        return clean(v)
    if h=='证据能支持的判断':
        v=re.sub(r'原登记限定：.*(?:sources\.json|\.jsonl|原文件|source id).*','',v)
    return prose(v)
def cdrop(h):
    return h in skipcols or (h not in ('适用代码与修订',) and h not in colnames and re.search(r'授权|正式查询|原键|原件$|回查一个|正式原|回证号|固定来源$|原定位$|代码与修订',h))
def should_skip_prose(raw):
    if raw.startswith(('<details','</details','<summary','<!--','#','[返回','[查看','[Wiki','[原','[同一原','[已核','[固定','[更多','[维护','~~~','---')):return True
    if refdef.match(raw) or raw.startswith(('[^','https://','http://')):return True
    if re.fullmatch(r'\*\*[^*]+\*\*(?:\s*·.*)?',raw) and not re.search('[0-9].*(?:GHz|GB/s|TFLOP)',raw):return True
    if re.match(r'^适用范围：[A-Z]{1,4}[0-9]+\b',raw):return False
    return False
def get_title(p,frag,scope):
    if p.endswith('flashinfer-operator-windows.md'):return scope['heading']
    return scope['heading']
# Human labels identify the experiment when a later table contains only a private join key.
for p,ls in src.items():
    h=()
    for i,l in enumerate(ls):
        if i+1<len(ls) and trule.match(ls[i+1]):h=tuple(cols(l));continue
        if not l.startswith('|') or trule.match(l):continue
        cells=cols(stripped(l))
        if h and len(h)==len(cells) and ('授权查询' in h or '正式查询' in h or '授权原件' in h):
            k=key_from(l)
            if not k:continue
            keys=[j for j,hh in enumerate(h) if hh in ('原操作、窗口与状态','操作数、并发及工作集','指令与窗口','调度器与独立链','原始问题与实际配置')]
            if keys:
                groups_by_key.setdefault(k,' · '.join(clean(normop(cells[j])) for j in keys if cells[j]))
def mkid(path,frag):
    return frag or 'operating-conditions'
points=read_points(src,key_from,cols,trule,stripped,(clean,normop))
probe_metadata=tsv_file(D.parent/'gpu_wiki_supervisor_20261203/r18_fix_a_probe_sources.tsv.gz')
probe_coords={(r['page'],r['reader_anchor']):r for r in probe_metadata}
probe_by_key={r['uid'].removeprefix('c:'):r for r in probe_metadata}
section_labels=defaultdict(dict)
for p,ls in src.items():
    header=(); heading=''; in_code=False; validcode=False; block=[]; ctx=''
    for n,raw in enumerate(ls,1):
        if raw.startswith('#'):heading=derive_scope(raw)
        path,frag=group_id(p,n,{'heading':heading},line_dest[p,n])
        if not path or path=='README.md':
            drop(p,n,'旧入口由根目录导航统一编写。' if path=='README.md' else '鉴权、原版编辑操作或定位，不含独立技术结论。');continue
        frag=mkid(path,frag); pair=(path,frag); s=stripped(raw)
        if heading and frag not in section_labels[path]:section_labels[path][frag]=heading
        if s.startswith(('~~~','```')):
            if in_code:
                if validcode and block:
                    entryout(path,frag,p,n,'code','', '\n'.join(block+[s]))
                else:drop(p,n,'代码是依赖原采集环境的复查或重复日志，事实并入同题。')
                in_code=False
            else:
                in_code=True;block=[s];validcode=p.endswith('/warp-collectives.md') and 64<=n<=105
                drop(p,n,'代码片段与结束行合并。')
            continue
        if in_code:
            if validcode:block.append(raw)
            drop(p,n,'与同一代码块合并；其余为原环境命令或日志。');continue
        if not s or trule.match(s) or refdef.match(s):
            drop(p,n,'排版、原锚或原出处定义。');continue
        if n<len(ls) and trule.match(ls[n]):
            header=tuple(cols(s)); drop(p,n,'表头随实际数据重构，保留单位和语义。');continue
        notice(path,p,s)
        if (p,n) in controls:
            c=controls[p,n]
            if not c['new_target']:drop(p,n,'原分类表表头，四种技术问题在正文分别解释。');continue
            path,_,frag=c['new_target'].partition('#')
            v=c['retained_observation_or_boundary']
            v=re.sub(r'旧 (?:instruction_measured|memory_bandwidth|tensorcore|sync_async) 类','本类',v)
            v=v.replace('M033 自身','专门测量的两次往返').replace('旧系统汇总','另一系统汇总')
            entryout(path,frag,p,n,'prose','',v)
            for tar in c['related_targets'].split():
                target,_,anchor=tar.partition('#')
                if target!=path:ctxlinks[path].insert(0,(target,anchor))
            continue
        if p.endswith('sgemm-windows.md') and s.startswith('| out_'):
            entryout(path,frag,p,n,'dataset','','SGEMM 的每一形状、实现、平均 ms、作者 TFLOP/s 和 swizzle 在同名 TSV 按 M/N/K 查。');continue
        if 'model-tensor-' in p and raw.startswith('| <a id="n-'):
            vals=cols(s)
            # The full N curves are in TSV. Keep one worked row per guard family in Markdown.
            desc=vals[0]+'：'+vals[1]
            entryout(path,frag,p,n,'curve','',desc);continue
        if s.startswith('|'):
            vs=cols(s); hs=header
            if len(hs)!=len(vs):
                tab_cat['inconsistent']+=1
                vs=[stripped(v) for v in re.split(r'(?<!\\)\|',s.strip(' |'))];hs=header
                if len(hs)!=len(vs):
                    drop(p,n,'非规则 Markdown 表分隔或装饰行。');continue
            rawvals=dict(zip(hs,vs))
            if vs[0] in ('summary','usage_notes') and not re.search(r'\d|structured sparsity|dominant compute',vs[1]):
                drop(p,n,'通用表名或软件介绍，卡档已列实际属性和预算。');continue
            probe_row=next((probe_coords[p,a] for a in ANCHOR.findall(raw) if (p,a) in probe_coords),None)
            if hs[0]=='探针族':
                for val in aggrows(vs,points):
                    entryout(path,frag,p,n,'table',('物理量或状态','报告最大值','单位/类型','有效数/命中数','取值性质','同族已列工况中的同字段同值示例'),val)
                continue
            if hs[0]=='指令、访存或模型分支' or hs==('所查问题','原成员与精确定位'):
                drop(p,n,'原页中转链接或物理定位；实质结果在相关操作条目。');continue
            if '给定工况及原索引' not in hs and re.search(r'csv_facts|cross_ref\.md|授权回查|query\.sh|\$ATH',s) and hs[0] in ('测量主题','所查问题'):
                drop(p,n,'旧授权入口或交叉索引；具体实测关系由已核对的正文接收。');continue
            if hs[0]=='实际使用这些来源的机制与量' and len(hs)==2:
                entryout(path,frag,p,n,'table',('模型字段','字段性质'),(clean(vs[0]),clean(heading)));continue
            if hs[0]=='正式调用' and ('--list' in vs[0] or '该次只返回接口' in vs[1]) and not any('各算' in v for v in vs):
                drop(p,n,'仅列旧命令能力，无独立输入或计算结果。');continue
            # Operational facts and execution metadata are joined on source identity before de-identification.
            if hs[0]=='对应工况' and key_from(vs[0]):
                k=key_from(vs[0])
                vv=[]
                for h,v in zip(hs[1:],vs[1:]):
                    if h=='状态' and v=='核验':continue
                    if not cdrop(h):
                        val=cell_value(h,v)
                        if val and val!='—':vv.append((clean(h),val))
                if vv:gathered[p][k].extend(vv)
                records[p,n]=('secondary',path,frag,k)
                continue
            new=[]
            for j,(h,v) in enumerate(zip(hs,vs)):
                if cdrop(h):continue
                value=cell_value(h,v)
                name=colnames.get(h,clean(h)).replace('provenance/clean_raw token ','').replace('provenance/','')
                if not name: continue
                new.append((name,value))
            if not new or not any(v not in ('','—','未单列') for _,v in new):
                drop(p,n,'仅有出处、程序索引或空的定位字段。');continue
            if hs[0]=='对应工况' and not new[0][1]:
                drop(p,n,'无可识别工况，执行状态冗余。');continue
            if hs[0]=='测量主题':
                if not new[-1][1] or re.search(r'本族保留|单项区分编译、运行、推断|查键|导航|原索引|^\d+$|工作流|原来的文档|覆盖率审计',new[-1][1]):
                    drop(p,n,'旧工作流程或重复范围提示。'); continue
            if key_from(s) and (hs[0] in ('原操作、窗口与状态','操作数、并发及工作集') or probe_row):
                entryout(path,frag,p,n,'measurement',(tuple(new),key_from(s)),'')
            else:entryout(path,frag,p,n,'table',tuple(a for a,_ in new),tuple(b for _,b in new))
            continue
        if s.startswith('[扫描曲线上的单点怎样归入实际工况]') or should_skip_prose(s):
            drop(p,n,'旧标题、索引或标签；以新条目和段落编排。');continue
        t=prose(s)
        if len(t.strip('.。 '))<4:
            drop(p,n,'仅含旧链接、排版或保管说明。');continue
        if t.startswith(('适用范围：','固定条件：','原条件与窗口：','本表各工况的共同条件：','共同值：','共同 CSV 参数','同行变更','同次输入、中间量')) and not t.rsplit('：',1)[-1].strip('— ，。'):
            drop(p,n,'无额外输入。');continue
        entryout(path,frag,p,n,'prose','',t)
# Reconstruct local full-operation calibration facts with physical inputs, including SASS counts.
histograms = {}
for s in tsv_file(D.parent/'gpu_wiki_supervisor_20261203/r18_fix_a_probe_sources.tsv.gz'):
    if s['loop_hist'] and s['loop_hist'] not in ('null','{}'):
        histograms[s['uid'].removeprefix('c:')]=json.loads(s['loop_hist'])
metricnames = {'throughput_op_per_cyc_sm':'操作率','elem_per_cyc_sm':'元素率','issue_occupancy_cyc_per_unit_per_warp':'单 warp 占用','cyc_per_loop_instr':'回边均摊','pct_of_structural_limit':'结构上限比例','useful_lane_op_per_cyc_sm':'有效 lane 操作率','latency_cyc':'返回延迟','bw_gbps':'带宽','txn_bytes':'事务大小','sector_util_pct':'sector 利用率','scale_overhead_pct':'scale/payload','conflict/contention_C':'争用度','conflict/sectors_per_req':'sectors/request','conflict/Gatom_s':'争用下的原子率','fixed_us':'固定开销','occupancy_pct':'占用率','启动资源/regs_per_thread':'每线程寄存器','启动资源/regs_used_of_65536':'全块寄存器','启动资源/threads':'每块线程数','sass/loop_instr_total':'回边指令数','sass/target_opcode_in_backedge':'回边目标指令','sass/expected':'期望目标指令','sass/expected_if_on_uniform_pipe':'假设 uniform 路径的期望指令','provenance/clean_raw token ':'','provenance/':'','共存/':'共跑 ','sass/measured_inst':'动态指令计数','fit/slope_cyc_per_warp_instr':'独立链斜率','fit/slope_cyc_per_op':'依赖链斜率','fit/intercept_loop_overhead_cyc':'循环截距','fit/intercept_cyc':'拟合截距','fit/physical_floor':'物理下限','fit/r2':'拟合 R²'}
def pretty(s):
    for a,b in sorted(metricnames.items(),key=lambda it:-len(it[0])):s=s.replace(a,b)
    def cc(m):
        vals=list(map(int,m[1].split(', ')))
        if len(vals)>4 and all(b-a==1 for a,b in zip(vals,vals[1:])):return '['+str(vals[0])+'…'+str(vals[-1])+']'
        return m[0]
    s=re.sub(r'\[(\d+(?:, \d+){4,})\]',cc,s)
    pairs=r'fit/points_(chain|nacc)_vs_cyc_per_iter/(\d+)/0=([\d.]+) (?:dependent-chain instructions|independent accumulators)[，；]\s*fit/points_\1_vs_cyc_per_iter/\2/1=([\d.]+) cyc/iteration'
    s=re.sub(pairs,lambda m:('依赖长度' if m[1]=='chain' else '独立累加器')+m[3]+'→'+m[4]+' cyc/iter',s)
    s=s.replace(' / —',' / —').replace('(counter native count)','(count)').replace('(code instruction count)','(条)').replace('sass/','SASS ')
    return s
def measrow(srcpath,n,data):
    fields,k=data; inputs=[];results=[]; meta=[]
    for h,v in fields:
        if not v or v=='—':continue
        if h in ('操作与测量窗','输入与并发','指令与窗口','调度器与独立链'):inputs.append(v)
        elif h=='拟合、对照与其他读数' or h=='所测量与读数':results.append(pretty(v))
        else:results.append(pretty(h)+' = '+v)
    for h,v in dict.fromkeys(gathered[srcpath].get(k,[])):
        if h=='执行条件或工况未给的量':meta.append(pretty(v))
        else:meta.append(pretty(h)+' = '+pretty(v))
    if k in histograms:
        meta.append('静态回边：'+', '.join(f'{op}×{ct}' for op,ct in histograms[k].items()))
    base=' · '.join(inputs) or groups_by_key.get(k,'')
    if k in probe_by_key:
        pr=probe_by_key[k]
        label={'ilp':'独立累加器数扫描','sched':'warp 与调度器放置','chain':'依赖链长度扫描','div':'谓词与分歧','coex':'混合负载','table':'汇总工况'}.get(pr['phase'],pr['phase'])
        base=pr['tested']+' · '+label+' · '+base
        if pr['confirmed']=='False':meta.append('未通过回边目标指令核对')
    base=re.sub(r'(?:，|；)\s*阶段=table|(?:，|；)\s*探针族=[\w/-]+','',base)
    return ('操作、路径与输入条件','实测、拟合或缺项（随量标单位）','执行资源、计数及静态 SASS'),(pretty(base),'；'.join(results) or '未列性能标量','；'.join(meta) or '—')
# A section may have been a pure link cluster in the old edition.
# Map aliases to actual headings; do not fabricate content just to preserve a fragment.
planned=tsv_file(D/'opt02_a_sections.tsv')
by_frag = {(r['path'],r['fragment']):r for r in planned}
topic_titles={'operating-conditions':'设备与工况','specifications':'规格与适用边界','identity':'型号、设备与板型','toolchain':'编译目标与运行环境','execution-limits':'每 CTA 与每 SM 的资源预算','compute':'计算吞吐与精度','tensor-core':'Tensor Core 精度与峰值','numeric-behavior':'数值宽度、舍入与编码','memory':'显存、带宽与缓存','interconnect':'互联与传输方向','on-chip-memory':'片上存储','roofline':'运算强度与屋顶线','power-thermal':'功耗、温度与运行频率','eight-gpu':'八卡系统与单卡折算','synchronization':'线程组与同步','moral-source':'B300 SXM6 AC 设备字段','workloads':'已测负载','measurement-conditions':'设备、计时与输入','model-guards':'分支选择与来源等级','field-status':'字段等级与未测项','axis-and-unit':'横轴、单位与可比较的点','pointer-chase':'依赖链、工作集与时钟','ldgsts-tma':'按方向、在途量与时窗比较','dependency-and-issue':'等待结果与连续发射','mma-issue':'发起间隔、成组等待与完成','credux-max-f32':'单链结果与独立归约','load-wait':'读回、wait 与寄存器足迹','store-issue':'写入发射与尾端等待','load-issue':'加载发射与尾端等待','p2p':'发起端、目标端与数据方向','local-and-remote':'本地与远端依赖访问','multicast':'源载荷、目标数与多播完成','atomic-return':'返回旧值与 RMW 往返','persistence-window':'工作集与 persisting 窗','copy-pipeline':'每线程搬运流水','alignment':'自然对齐、偏移与事务','copy':'SMEM 供数与复制通知','gather-scatter':'离散行与连续行','completed':'完成与可见','rcp-approx-f32':'普通 RCP 的 FFMA 差分','last-wave':'完整波次与尾部','repeated-measurements':'汇总回引与独立实验','unknown-coverage':'带宽与时延各自的覆盖范围','aggregate-metrics-conditions':'按有效样本独立取极值','timings-sgemm':'同形状的 SGEMM 时间与速率','ptx-probe':'静态验证 CREDUX.MAX.F32','att-and-pmc':'ATT 采样与 PMC 计数','participants-and-bytes':'到达数、字节与代翻转','fma-rn-f32':'FFMA 的单链斜率','ss-ts-peak':'操作数供给与整卡峰值','stage-count':'所需在途数及每级预算','occupancy':'寄存器、shared 与常驻上限','ridge-point':'选择计算与带宽分母','dependencies':'依赖路径','shared-vector':'向量 shared 访问','sm-and-gpc':'SM 与 GPC','address-sectors':'活动地址与 sector','issue-and-completion':'发起、预取与完成'}
suffixes={'-missing-fields':'缺测字段及工况数','-coverage':'逐指标的最大值与有效数','-conditions':'测量与输入条件','-variants':'助记符、SASS 与时间窗','-machine-code':'机器码与编译条件','-invalid-inputs':'失败输入与运行边界','-dependency-latency':'依赖与结果时延','-operands-and-participants':'操作数及参与者','-issue-rate':'发射率与独立负载'}
def sectitle(path,g):
    if g in topic_titles:return topic_titles[g]
    if re.fullmatch(r'(?:f16|tf32|f8f6f4|mxf4|mxf4nvf4|mxf8f6f4)-cg[12]',g):
        return g.split('-')[0]+'，CTA group '+g[-1]
    for suffix,t in suffixes.items():
        if g.endswith(suffix):return g[:-len(suffix)].replace('-',' ')+' · '+t
    if path in [CAT[x].path for x in [21003,21004,21005]]:return g.replace('-','_')
    if g.startswith(('blackwell-tmem-','memory-','storage-','instruction-','control-','register-','tensor-')):
        return g.replace('-','.')
    if g in ('fadd','fmul','ffma','dadd','dmul','dfma','hfma2','hadd2','bfadd2','bffma2','shf','flo','lop3','popc','prmt','imad') or g.startswith(('mufu-','cvt-')):return g.replace('-','.').upper()
    if g in ('shared-memory','registers','instance-query','texture-and-surface','resident-warps','device-observations','gpc-and-cluster','accumulation','cta-group-and-clock','handshake','operand-supply','limits','workload-observations'):
        return {'shared-memory':'shared 容量、档位与限制','registers':'寄存器数量、粒度与取整','instance-query':'同一实例的设备与查询字段','texture-and-surface':'数组、纹理及 surface 的维度上限','resident-warps':'常驻 warp 的资源分母','device-observations':'设备实测与软件模型','gpc-and-cluster':'GPC 放置与 CTA cluster','accumulation':'累加、写回及依赖关系','cta-group-and-clock':'CTA group 与发起 SM 的时钟','handshake':'提交、等待与握手','operand-supply':'A/B 操作数供给','limits':'复现与归因边界','workload-observations':'输入、报告者观察与计时'}[g]
    old=prose(section_labels[path].get(g,''))
    if not re.search(r'[一-鿿]',old) and not re.search(r'B=|M=|H=|regs|TFLOP',old):old=''
    if old and not re.search(r'返回|读指令|读数与使用|原键|复查|选取的读数|可直接|按原|^B300|^读者|本页|^可移植|^怎样从同一|^CycleScope|^同一来源|^硬件|^NVIDIA',old) and len(old)<71:
        if old not in ('测量工况','执行旁证与缺项','模型参数','模型结构约定','登记为实测依据','原表','实验条件','按 N 查发布模型'):
            return old
    return g.replace('-',' ')
def labels(path,g,header):
    return '｜'.join(header[:2])
def mdcell(s):
    return re.sub(r'(?<!\\)\|','&#124;',str(s).replace('\n',' ')) or '—'
def rowline(vals):
    return '| '+' | '.join(mdcell(x) for x in vals)+' |'
def pubrefs(i):
    if i in (10005,10013,21104,21403,21001,21002,21201):
        paper='2507.10789v2' if i in (10005,10013,21104,21403) else '2512.02189v3'
        return f'实验与规格表据 Aaron Jarmusch 等的论文改编，按设备、精度与计时窗重新编排。[论文与原表](https://arxiv.org/html/{paper}) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)'
    if i==10001:return '厂商 HGX 单 GPU 和平台规格分别列在产品表。[NVIDIA Blackwell Ultra 规格，第 5 页](https://dam-cdn.nvd.orangelogic.com/AssetLink/1k0p832eq8r5ca0u5383ie5o4tp3bst1.pdf#page=5)'
    if i in (20101,20102):
        leaf='tensor.pipe' if i==20101 else 'tensor.completion'
        return f'本表按 CycleScope Blackwell 发布模型重新组织形状与曲线。[CycleScope {leaf} 模型原件](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/configs/mechanism_tree/blackwell/leaves/{leaf}.json)'
    return ''
assets={i:CAT[i].path[:-3]+'.tsv' for i in (20101,20102,21302)}
for i,func in [(20101,lambda:model(src,'pipe')),(20102,lambda:model(src,'completion')),(21302,lambda:sgemm(src))]:
    header,rows,groups=func()
    fn=P/assets[i];fn.parent.mkdir(parents=True,exist_ok=True);fn.write_bytes(table_bytes(header,rows))
# Companion hand-calculations precede wide measurements.
extras={
  20001:'静态检查。在 PTX 9.1 中编译 sm_103a 的 redux.sync.max.f32，检查同一函数是否生成 CREDUX.MAX.F32。下面的独立 PTX 输入与汇编命令只检查编码，时间取自各自的测量窗口。',
  20002:'自建索引环：一个线程把若干个 uint32 索引打乱成单一环，先整环预热，然后在 clock64 两次读数之间反复执行 ld.global.cg.u32 并使用返回值寻址。固定工作集后扫步数，验证终点再比较七次样本的 min/median/max。该示例的 4 B 元素、.cg 策略和 SM 时钟三者都写在程序中。',
  20012:'可以直接验证复合链的斜率。依赖步数 4、8、16、32 对应 175.0116、343.012、679.0112、1351.0112 cyc/iteration。末两点之差除以 16 约为 42.0。32 是回边中 RCP 次数；每次输入还穿过选择、比较与乘法。',
  20020:'若消费返回旧值，依赖会包含 RMW 结果回程。共享 atom 约 48 cyc、全局 red 背靠背约 48 cyc 的两个观察分别是共享原子和丢弃返回值的连续发起。仅凭相近数字无法替代 532.7 cyc 的单线程全局返回链。',
  20046:'按资源估算流水时使用 ceil(完成周期/发射间隔)+1，容量预算使用 floor(可分配 shared B/stages)。峰值除以带宽时 TFLOP/s 与 TB/s 同取十进制，商的单位为 FLOP/B。',
  20049:'每条 SASS 的逐精度字段中，FP16→FP32 记 2291、两种 FP4 为 4582/9164、DMMA 的 FP64 为 1.1，单项未另注 unit，父字段使用 TFLOP/s。FP4 同时在整卡推导中明确标为 TFLOP/s。FP16 的 2291 与整卡 BF16 模型 2290.0 分列；INT8→INT32 没有标量。BF16 每 SM 的 MAC/cycle 由整卡值反算，重新乘 2×148×1.902/1000 回到整卡值只验证单位换算。',
  20050:'四种问题使用不同的读数。单指令选依赖 latency、独立 throughput、SASS 与正确性；Tensor Core 选精度、CTA group、操作数来源和 MAC/SM/cycle；数据移动按层级、有效或物理字节、工作集和并发计带宽；屏障、选举和异步资源按发起、到达、完成与可见性计时。',
  20053:'复核逐列极值：六种连续读格式均有带宽与元素率，字节率最高的 BF16 为 6704.85 GB/s，元素率最高的 MXFP4 为 11732.32 Gelem/s。DSMEM 四窗中 2 个有时延，较大值为远端 201.01 cyc。每线程 cp.async 的 13/13 个带宽中最大为 6181.85 GB/s。算术全族统计以 985 个工况为分母，逐操作核查覆盖其中 392 个工况，326 个有回边直方图。',
  21101:'地址复算：对激活 lane 枚举 [addr,addr+15]，分别以 32、64、128 B 作整除并取块号集合。A/B/C/D 的 sector/half-line/line 为 16/8/4；E 和 J_16lines 为 16/16/16；F 为 32/32/32。每 CTA 的置换固定覆盖连续 2048 B。硬件实验使用 8192 次 streaming 迭代、3 次热身、5 次重复，测请求字节/时间。',
  20101:'曲线以 kind、cta_group、a_source、M 和 K、normal/sp/ws/ws_sp、允许的 (major,max_shift) 对及 N 唯一定位。2730 点中 2729 点是字段级发布值；一处发布点与登记的 beat 80 冲突，表内单列状态，实际以该坐标及其标示解释。',
  20102:'表中 4359 个 N 点归入 338 组曲线，其中 4022 个为字段级发布值，337 个为 unmeasured-structural-fallback。遇到零先看 field_status；未测回退的零不能作为完成周期使用。',
  21302:'逐实现查询覆盖 27 个 M/N/K 与 14 种实现，键为 (m,n,k,reported_math_path,implementation)。mean_ms 是平均时间，reported_tflops 是作者速率，swizzle 保留其整型参数或 NOOP。框架 FP32 输出行未给内部数学模式，无法仅凭输出类型判定用 TF32。'
}
explicit={
  10001:[20042,20043,20044,20049,20046],20001:[20015,20050,20103],20002:[20018,20040],20003:[20029,20030,20049],20004:[20021,20032],20006:[20029,20030,20109],20012:[20007,20013,20050],20020:[20022,20053],20023:[20021,20030],20025:[20011,20014],20049:[20003,20046,20048],20050:[20001,20003,20004,20036],20053:[20020,20025,20023,20032],20101:[20102,20003],20102:[20101,20109],21101:[21102,21103],21003:[21004,21005],21004:[21003,21005],21005:[21003,21004]}
hw_map={210:10002,211:10004,212:10007,213:10010,216:10021}
for i,e in CAT.items():
    if 20000<i<20200:card=10001
    elif i in (21104,21401,21402,21403,21404,21501,21502,21503,21504):
        card={21104:10005,21401:10011,21402:10012,21403:10013,21404:10014,21501:10018,21502:10018,21503:10019,21504:10020}[i]
    else:card=hw_map.get(i//100)
    if card:
        explicit.setdefault(i,[]).append(card)
        if card!=10001:explicit.setdefault(card,[]).append(i)
# Human-centered table and section names take precedence over stale hub labels.
def compact_string(s):
    s=re.sub(r'\s*\[未报告字段\]\([^)]*\)','',s)
    return re.sub(r'\s+[·，]\s*(?=$|[。])','',s).strip(' ·，')
def render_section(path,frag,blocks):
    body=[];last_header=None;seen=set();curves=0;dedup=0;last_cap=''
    for kind,h,v,p,n in blocks:
        is_meas=kind=='measurement'
        if is_meas:h,v=measrow(p,n,h);kind='table'
        if kind=='curve':
            curves+=1
            if curves>1:continue
            kind='prose';v='曲线例：'+v+'。完整 N 点及状态在本页的 TSV 中。'
        if kind in ('prose','dataset','code'):
            u=compact_string(v)
            if not u or u in seen:dedup+=1;continue
            seen.add(u);body.extend(['',u,'']);last_header=None;continue
        if kind!='table':continue
        u=(h,v)
        if u in seen:dedup+=1;continue
        seen.add(u)
        if h!=last_header:
            caption=cap(p,h,scopeclass[p,n],'measurement' if is_meas else kind)
            if caption and caption!=last_cap:body.extend(['','**'+caption+'**',''])
            last_cap=caption
            body.extend(['',rowline(h),rowline(['---']*len(h))])
            last_header=h
        body.append(rowline(v))
    return re.sub(r'\n{3,}','\n\n','\n'.join(body).strip()),dedup
actual={}; saved={};dupcount=0
for path,groups in DATA.items():
    content={}
    for frag,block in groups.items():
        q,d=render_section(path,frag,block);dupcount+=d
        if q:content[frag]=q
    saved[path]=content
    for frag in content:actual[path,frag]=frag
for r in planned:
    path,frag=r['path'],r['fragment']
    if path not in saved or frag in saved[path]:continue
    # Empty sections were navigation only; use the closest real section for local/cross-domain links.
    fchoices=list(saved[path]);related=[g for g in fchoices if frag.startswith(g+'-') or g.startswith(frag+'-')]
    actual[path,frag]=max(related,key=len) if related else ''
def linkto(path,t,f=''):
    a=actual.get((t,f),'') if t in entries else (f if f and (P/t).is_file() and ('id='+chr(34)+f+chr(34)) in (P/t).read_text() else '')
    return '['+titles[t]+']('+rel(path,t)+(('#'+a) if a else '')+')'
for i,e in CAT.items():
    path=e.path;idx=e.id;out=P/path;out.parent.mkdir(parents=True,exist_ok=True)
    lines=['# '+idx+' '+e.title,'',leads[idx],'','**'+e.question+'**','']
    if i in extras:lines.extend([extras[i],''])
    if i in [20002,21101]:
        nm='pointer_chase.cu' if i==20002 else 'warp_addresses.py'
        lines.extend([f'[{"CUDA 索引环与终点校验" if i==20002 else "Python 地址枚举与 CTA 置换"}]('+rel(path,'examples/memory/'+nm)+')',''])
    if i in assets:lines+=['[按工况查询完整 TSV]('+PurePosixPath(assets[i]).name+')','']
    if i in [21003,21004,21005]:lines+=['时间取 30 次迭代的中位数，表中同时给出标准差与作者按问题规模计算的 TFLOP/s 或 TB/s。每个问题的有用字节并不直接给出实际 HBM 读写量。采样后端默认启用 CUPTI。','']
    
    groups=saved[e.path]; rank={'identity':0,'operating-conditions':1,'execution-limits':2,'compute':3,'tensor-core':4,'memory':5,'on-chip-memory':6,'interconnect':7,'roofline':8}
    # For microbench bring the directly answering section before narrower evidence.
    def order(g):
        if i<20000:return (rank.get(g,10),list(groups).index(g))
        if g in ('occupancy','registers','instance-query','shared-memory','architecture-and-limits','model-guards','pointer-chase','credux-max-f32','rcp-approx-f32','load-wait','ss-ts-peak','ridge-point','atomic-return','ldgsts-tma','mma-issue','issue-and-completion','local-and-remote','alignment','measurement-conditions'):return (0,list(groups).index(g))
        return (1,list(groups).index(g))
    for frag in sorted(groups,key=order):
        lines.extend([f'<a id="{frag}"></a>','','## '+sectitle(path,frag),'',groups[frag],''])
        for r in controls.values():
            if r['new_target'] != path+'#'+frag:continue
            targets=[]
            for dest in r['related_targets'].split():
                t,sep,a=dest.partition('#');real=actual.get((t,a),'')
                if (path,frag)==(t,real):continue
                label=sectitle(t,real) if real else titles[t]
                name=PurePosixPath(t).name[:6]+' '+label
                addr=(rel(path,t) if t!=path else '')+(('#'+real) if real else '')
                if addr:targets.append('['+name+']('+addr+')')
            if targets:lines.extend([' · '.join(dict.fromkeys(targets)),''])
    chosen=[]
    for j in explicit.get(i,[]):chosen.append((CAT[j].path,''))
    for j,f in ctxlinks[path]:
        if j not in [k for k,g in chosen] and len(chosen)<8:chosen.append((j,f))
    if chosen:
        lines+=['## 相关实验与规格','',' · '.join(linkto(path,j,f) for j,f in dict.fromkeys(chosen)),'']
    reference=pubrefs(i)
    if reference:lines +=[reference,'']
    out.write_text(re.sub(r'\n{3,}','\n\n','\n'.join(lines)).strip()+'\n')
def dump(file,header,rows):
    raw=table_bytes(header,rows)
    (D/file).write_bytes(gzip.compress(raw,mtime=0) if file.endswith('.gz') else raw)
def resolve_source(p,n,anchor):
    rule=coord[p,anchor]
    if p.endswith('/B300/instructions.md') and anchor=='mma-operand-supply':return ('group',CAT[20049].path,'ss-ts-peak','旧中转首链只给命令名称；改直达 SS/TS 实际供数与峰值。')
    if p=='README.md':
        return (rule['action'],rule['new_path'],rule['new_fragment'],'根入口由主管在 R6/R7 合并。')
    if rule['action']=='remove':
        return ('remove','','',rule['reason'])
    if anchor=='':
        return ('article',rule['new_path'],actual.get((rule['new_path'],rule['new_fragment']),''),'入口直达同题。')
    job,path,g,reason=records.get((p,n),('','','',''))
    if job in ('fact','example','secondary') and (path,g) in actual:
        return ('fact' if job!='secondary' else 'joined',path,actual[path,g],'按同一工况合并执行条件和计数。' if job=='secondary' else '实际可读正文或表。')
    if ANCHOR.fullmatch(src[p][n-1]) or '](#' in src[p][n-1] or '](opcode-' in src[p][n-1] or rule['new_fragment'] in saved.get(rule['new_path'],{}):
        return ('group',rule['new_path'],actual.get((rule['new_path'],rule['new_fragment']),''),'按操作、形状或证据等级归入同一答题段/表。')
    return ('remove','','',reason or '纯索引、重复流程，实质结论在接收题。')
audit=[]
for (p,a),r in coord.items():
    if not a:n=1
    else:
        if p not in pcoordinates or not isinstance(pcoordinates[p],dict):pcoordinates[p]={k:j for j,l in enumerate(src[p],1) for k in ANCHOR.findall(l)}
        n=pcoordinates[p][a]
    action,path,f,reason=resolve_source(p,n,a);audit.append((p,a,n,action,path,f,reason))
dump('opt03_a_mapping.tsv.gz',['old_path','old_fragment','source_line','action','new_path','new_fragment','reason'],audit)
lineaudit=[]
for (p,n),(action,path,f,reason) in sorted(records.items()):
    if action=='secondary':reason='按相同操作和输入与观测行合并，静态和动态计数随表。'
    lineaudit.append((p,n,action,path,actual.get((path,f),f),reason))
dump('opt03_a_lines.tsv.gz',['old_path','source_line','action','new_path','new_fragment','reason'],lineaudit)
summary={'articles':len(CAT),'source_pages':len(src),'coordinate_count':len(audit),'resolved_lines':len(lineaudit),'source_lines':sum(map(len,src.values())),'published_sections':sum(map(len,saved.values())),'table_rows_deduplicated_or_prose':dupcount,'article_sizes':{e.id:(P/e.path).stat().st_size for e in CAT.values()},'coordinate_actions':dict(Counter(row[3] for row in audit)),'line_actions':dict(Counter(row[2] for row in lineaudit)),'table_specials':tab_cat,'data_rows':{str(i):sum(1 for l in (P/asset).open())-1 for i,asset in assets.items()},'sass_full_histograms':len(histograms)}
(D/'opt03_a_counts.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
mains={(p,k) for groups in DATA.values() for rows in groups.values() for kind,h,v,p,n in rows if kind=='measurement' for k in [h[1]]}
orphans=[(p,k) for p,cases in gathered.items() for k in cases if (p,k) not in mains]
summary['supplement_condition_keys']=sum(map(len,gathered.values()))
summary['supplement_keys_without_primary']=orphans
summary['exact_aggregate_links']=sum(1 for groups in DATA.values() for rows in groups.values() for kind,h,v,p,n in rows if kind=='table' and len(h)>0 and h[-1]=='同族已列工况中的同字段同值示例' and v[-1]!='—')
(D/'opt03_a_counts.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
print({k:v for k,v in summary.items() if k not in ('article_sizes','supplement_keys_without_primary')},'orphans',len(orphans))
