from r16_b2_core import *
from r16_b2_progress import settled
from r16_b2_collective import outpage
from r16_b2_guard import htmlcode
from r09_b_common import rows as physical
from r13_b_catalog import unpack
import ast,html
pg='programming/cute-cpp/documented-constraints-and-use-cases.md'
def n0(s):
    m=re.match(r'\d+',str(s) or '');return int(m[0]) if m else 0
def cleanmd(l):
    l=re.sub(r'!\[([^]]*)\]\([^)]*\)',r'\1',l);l=re.sub(r'\[([^]]+)\]\([^)]*\)',r'\1',l);l=re.sub(r'<[^<>]*?href[^<>]*>|</?(?:b|i|p|a|div|span|summary|details)[^<>]*>','',l);return ' '.join(l.replace('**','').replace('`','').split())
def tparts(l):return [cleanmd(x) for x in re.split(r'(?<!\\)\|',l.strip().strip('|'))]
def groupname(p):
    if '/thrust/' in p or p.startswith('thrust/'):return 'Thrust 迭代器和执行策略'
    if 'libcudacxx' in p or 'cudax' in p or '/cub/' in p:return 'CCCL 资源、算法和执行接口'
    if 'cute/' in p or 'pythonDSL/' in p:return 'CuTe 张量、布局及宿主调用'
    if 'cluster' in p.lower() or 'scheduler' in p:return '调度、参与者和依赖'
    if 'profiler' in p or 'heuristic' in p:return '候选筛选与 profiler'
    return 'CUTLASS 运算、架构与构建'
@lru_cache(1200)
def contexts(repo,bl):
    ls=lines(repo,bl);head='';headers=[];tableh=[];last='';code=False;fenced=[]
    for n,l in enumerate(ls,1):
        t=l.strip()
        if re.match(r'^(?:`{3,}|~{3,})',t):code=not code
        if not code:
            if re.match(r'^#{1,6}\s+\S',t):head=cleanmd(t.lstrip('#').strip())
            if n<len(ls) and re.fullmatch(r'[=~-]{3,}',ls[n].strip()) and t and not t.startswith(('..','|')):head=cleanmd(t)
        headers.append(head);fenced.append(code)
        if '|' in t and n<len(ls) and re.fullmatch(r'[|:\- ]+',ls[n].strip()) and '|' in ls[n]:last=t
        elif not t.startswith('|') and not re.match(r'[^|]+\|[^|]+\|',t):last=''
        tableh.append(last)
    return ls,headers,tableh,fenced
def nav(s,raw):
    hit=s.strip();dst=' '.join(x.strip() for x in raw)
    if not hit or re.fullmatch(r'[\s|:=_~*.#\-]+',hit):return '只有表分隔、围栏或格式记号。'
    if all(re.fullmatch(r'\s*(?:[>*+•-]\s*)?(?:!?\[[^]]*\]\([^)]*\)|<https?://[^>]+>|https?://\S+)(?:[ .,:·]|\s)*',x) for x in raw if x.strip()):return '逐行只登记原件链接或图件，链接目标的技术义务独立。'
    if re.fullmatch(r'(?:[\s\-.*:=_\w/]+\s*)?',dst) and any(x in dst for x in ('autosummary::','automodule::','autofunction::','autoclass::','toctree::','currentmodule::','autodata::')):return 'Sphinx 的模块、对象或索引指令，检查目标对象的真正定义。'
    if re.fullmatch(r'(?:[a-zA-Z_]\w*(?:[.:/]\w+)+|[\s.,\-`~:*_])+',dst) and not re.search(r'\b(?:is|are|if|must|can|requires|return|use|supports)\b',dst,re.I):return '仅给命名对象、目标或目录拼法，没有独立行为陈述。'
    return ''
def capture(p,n,e,ss,heading,fence):
    # Extend only to complete the current source paragraph/sentence. Independent following headings or code blocks are not crossed.
    a,b=n,e
    while a>1 and n-a<4 and ss[a-2].strip() and not re.match(r'^\s*(?:#{1,6}\s|[-*+]\s|```|~~~|\||\.\.\s|\d+\.)',ss[a-2]) and not re.search(r'[.!?。;:]\s*$',ss[a-2]):a-=1
    while b<len(ss) and b-e<4 and ss[b].strip() and not re.match(r'^\s*(?:#|[-*+]\s|```|~~~|\||\.\.\s|\d+\.)',ss[b]) and not re.search(r'[.!?。;:]\s*$',ss[b-1]):b+=1
    lines0=ss[a-1:b];s=' '.join(cleanmd(l.strip().lstrip('-* ')) for l in lines0).strip();s=re.sub(r'\s+',' ',s)
    if not s:return a,b,''
    sentences=re.split(r'(?<=[.!?])\s+(?=[A-Z(\[])',s)
    core=' '.join(cleanmd(l) for l in ss[n-1:e]);found=next((t for t in sentences if core and (core in t or t in core)),None)
    if found and len(s)>500:s=found
    return a,b,s
def reading(p,s,h):
    if re.search(r'architecture|compute capability|sm_?\d+|Blackwell|Hopper|Ampere|CUDA [0-9]',s,re.I):return '先核该版 source tag、编译目标或文档支持表。产生目标对象与在该设备实际运行另有证据。'
    if re.search(r'pipeline|barrier|producer|consumer|synchro|PDL|schedule',s,re.I):return '确认参与者、前置依赖及允许重用的条件；区分算法调度与完成/可见性。'
    if re.search(r'align|stride|register|tile|layout|shape|dtype|precision|bit|tensor',s,re.I):return '将原单位、各轴或数据表示代入同一接口；不要把逻辑元素数、底层字节与其他类型的布局等同。'
    if re.search(r'profiler|benchmark|speedup|TFLOP|GB/s|TB/s|ms|kernel.?time',s,re.I):return '该数字或命令只归原作者/原配置。未给报告、显式 device 与时间窗的示例不新增独立测量。'
    if re.search(r'CMake|nvcc|make |install|requires|version|support|build',s,re.I):return '该条件属于指定版本的构建或接口，要同实际选项和产物核对。'
    return '按此固定章节的输入、动作和适用范围使用；程序中的真实选择或输出由对应实现与运行证明。'
def run():
    c=sql();done=settled();h1=[];r11=defaultdict(list);extras=defaultdict(list);docs=defaultdict(list)
    man=defaultdict(list)
    for z in records('r15_b_release_manual_coverage.tsv.gz'):man[z['blob'],n0(z['source_line'])].append(z)
    cc=defaultdict(list)
    for i,z in physical('r03_b_cccl_ptx.tsv.gz'):
        dest='programming/ptx/instruction-wrappers.md#'+Path(z['source_doc']).stem.replace('_','-')
        cc[z['doc_blob']].append((int(z['heading_line']),int(z['declaration_line']),z['ptx_spelling'],z['wrapper_symbol'],dest,i))
    owned={z['table']+'@'+z['physical']:z for z in records('r16_b2_R11_unresolved.tsv.gz') if z['owner']=='B'}
    sq=defaultdict(list)
    for r in c.execute('select * from corpus'):
        if r['i'] in done:continue
        ext=Path(r['path']).suffix.lower()
        if ext not in ('.rst','.md','.txt','.sh','.cmake'):continue
        a=n0(r['lo']);e=n0(r['hi']) or (int(str(r['lo']).split('-')[1]) if re.fullmatch(r'\d+-\d+',str(r['lo'])) else a)
        if a:sq[r['repo'],r['path'],r['blob'],a,e].append(('H1',str(r['i']),r['kind'],r['phrase']))
    for k,z in owned.items():
        if Path(z['path']).suffix.lower() not in ('.md','.rst','.cmake','.txt','.sh') or z['table'] in ('r11_a_cutlass_manual.tsv','r11_a_project_docs.tsv','r11_a_targets.tsv.gz'):continue
        try:ns=list(unpack(z['original_locations']))
        except ValueError:continue
        if ns:
            for n in ns:sq[z['repo'],z['path'],z['blob'],n,n].append(('R11',k,z['kind'],z['subject']))
    revisions=roots();facts=defaultdict(list);unhandled=[]
    for (repo,p,bl,n,e),ids in sorted(sq.items()):
        ss,headers,tables,fence=contexts(repo,bl)
        if not (1<=n<=e<=len(ss)):continue
        native=ss[n-1:e];s=' '.join(cleanmd(x) for x in native).strip();rv=revisions[repo];h=headers[n-1];table=tables[n-1];cohort=man.get((bl,n),[]);role=nav(s,native);state=READ;dest='';basis='';arity='';shown='';a=n;b=e
        if table and ss[n-1].strip().startswith('|') and n==e and cohort:
            cells=tparts(ss[n-1]);allrows=[z for z in cohort if z['reader_primary']]
            if allrows and len(cells)>1:
                dest=' | '.join(dict.fromkeys(z['reader_primary'] for z in allrows));basis='同一固定表头、同一 source_line 的实际字段已在原手册逐格签收。'
            else:state=ROLE;basis='此前已核的原手册结构格。'
        elif p.endswith('.rst') and bl in cc:
            cg=cc[bl];choices=[d for d in cg if d[0]<=n and (n<=d[1]+3)];c2=[(a0,b0,sp,w,dest0,i) for a0,b0,sp,w,dest0,i in choices if sp in s or w in s]
            choice=(c2 or choices)
            if choice:
                d0=choice[-1];dest=d0[4];basis='该版生成文档的同一 PTX/cuda::ptx 重载、ISA/target 头；原始签名和目标条件仍保留。';state=ROLE
        if not basis and (role or p.endswith('PUBLICATIONS.md') and (re.search(r'\[[^]]+\]\(https?://|doi:|arxiv|IEEE|ACM|In Proceedings', ' '.join(native),re.I))):
            state=ROLE;basis=role or '该原段是论文/发表信息和链接；此位置不构成论文中的独立测量或接口。'
        if not basis and re.search(r'\b(?:toctree|autosummary|automodule|autofunction|autoclass|currentmodule|autodata)::',s):
            if len(native)<=5 and not re.search(r'\b(?:must|requires|supports|performance|latency|returns|tiled)\b',s,re.I):
                state=ROLE;basis='Sphinx 目标文档/函数入口标签及它的生成选项；固定目标实现另判。'
        if not basis:
            if table and ss[n-1].strip().startswith('|') and n==e:arity='数据行';shown='；'.join(k+'='+v for k,v in zip(tparts(table),tparts(ss[n-1])) if v);a=max(1,n-1);b=n
            elif fence[n-1] or any(re.search(r'\b(?:ncu|nsys|nvcc|cmake|cutlass_profiler)\s|--[\w-]+',x) for x in native):
                arity='命令/源码示例';shown=s
            else:a,b,shown=capture(p,n,e,ss,h,fence);arity='作者的限定或比较'
            if not shown or len(shown)>1400:unhandled.append((p,n,len(shown)));continue
            if len(shown)>680 and arity!='数据行':
                # Avoid a lossy truncation: keep the original interval as an evidence-only pending obligation for separate hand treatment.
                unhandled.append((p,n,len(shown)));continue
            key=arity,h,shown,reading(p,shown,h);facts[key].append((repo,rv,p,bl,a,b,ids));dest=pg+'#source-'+hash_text(repr(key))[:13]
            basis='原表真实列与值，或已在该技术段给出的原限定、命令和证据上下文。'
        for axis,i,kind,sub in ids:
            if axis=='H1':h1.append((i,state,dest,repo,rv,p,bl,n,e,h,s,basis))
            else:r11[i].append((n,state,dest,basis))
    for key,vs in facts.items():
        arity,h,s,interp=key;repo,rv,p,bl,a,b,ix=vs[0];tag='source-'+hash_text(repr(key))[:13];gr=groupname(p);u=url(repo,rv,p,a,b).replace('.md#','.md?plain=1#');docs[gr].append('| <a id="'+tag+'"></a>'+htmlcode(h or Path(p).stem)+' | '+htmlcode(s)+' | '+interp+' | [原件 L'+str(a)+']('+u+') |')
    bdy=['[回到 CUTLASS 手册的实现问题](manual-implementation-decisions.md) · [Wiki 入口](../../README.md#by-problem)']
    for g,vs in sorted(docs.items()):bdy+=['## '+g,'<details>\n<summary>按原章节、数据列或限制查看</summary>\n','| 原主题 | 实际输入、值或限定措辞 | 应用边界 | 固定出处 |\n|---|---|---|---|\n'+'\n'.join(vs),'</details>']
    outpage(pg,'版本化的构建、布局、操作支持与工具用例','原厂文档中能够改变使用方式的命令、条件或数据单列；仅为目录、文献索引或同一表格列的重复位置有独立来源记录。英文字段和必要的短原句保留原作者意义，按实际版本和条件阅读。','\n\n'.join(bdy))
    patch('programming/cute-cpp/manual-implementation-decisions.md',[('r16-manual-source-conditions','### 如何从原章节的条件回到这份实现\n\n先按原列名、单位和架构，再应用到真实输入。 [原作者限定、命令与支持数据](documented-constraints-and-use-cases.md)')])
    d2=[]
    for key,vs in r11.items():
        z=owned[key]
        try:expect=set(unpack(z['original_locations']))
        except ValueError:continue
        if {v[0] for v in vs}!=expect:continue
        st='read' if all(v[1]==READ for v in vs) else 'catalog';d2.append((z['table'],z['physical'],st,' | '.join(dict.fromkeys(v[2] for v in vs if v[2])),'逐原定位复核版本、表列/技术原段或纯来源用途。'))
    dump('r16_b2_doc_members.tsv.gz','member status primary repo revision path blob first last section original_scope reason',h1);dump('r16_b2_R11_docsource.tsv.gz','table physical status primary reason',d2);print('doc H1',len(h1),'R11',len(d2),'material',len(facts),'needs',len(unhandled))
if __name__=='__main__':run()
