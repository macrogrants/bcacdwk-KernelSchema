"""Separate generated call-site witnesses from decisions; recover independent format and algorithm parameters."""
import html,re
from collections import defaultdict
from r17_b_contracts import contract_for
clean=lambda s: re.sub(r'\s+',' ',s).strip()
def stable_scope(r):
    raw=r.cs[1] if len(r.cs)>1 else ''
    raw=re.sub(r'（原文件该名声明均取此式）','',raw)
    # Fixed line/snapshot is retained in reverse. Distinct architecture, operand, layout,
    # schedule, and type selections are shown together; the first source identifies the rest.
    pats=r'(?:\b(?:S[Mm]\d{2,3}[af]?|(?:Row|Column)Major(?:Interleaved)?(?:<\d+>)?|(?:OpClass|Kernel|Mainloop|Epilogue|Tma|Sparse|Affine|TensorOp|Simt|Gmma|Wmma)[A-Za-z0-9_]*|float(?:\d+|_[a-z0-9]+)?_t|bfloat16_t|half_t|u?int(?:8|16|32|64)_t|double)\b|Operand::k[ABCD]|GemmShape<\s*\d+,\s*\d+,\s*\d+\s*>|defined\(\w+\))'
    tags=list(dict.fromkeys(m[0] for m in re.finditer(pats,raw)))
    from pathlib import PurePosixPath
    from urllib.parse import urlsplit
    name=PurePosixPath(urlsplit(r.origins[0][1]).path).stem if r.origins else ''
    guards=re.findall(r'\[([^\[\]]*(?:defined|__CUDA_ARCH__|CUDART_VERSION|__CUDACC|NCCL_CHECK|__cplusplus)[^\[\]]*)\]',raw)
    from r17_b_compact import shorten
    tags.extend(x for x in (shorten(g) for g in guards) if x and x not in tags)
    if not tags:return name
    return name+' ['+', '.join(tags)+']'
def parent_terms(x):
    x=x.replace('::cuda::std::','cuda::std::')
    return re.sub(r'\s*([<>:,()])\s*',r'\1',x)
def tidyrhs(x):
    x=x.replace('。；','；').replace('。','').replace('返回式 ','返回 ').replace('固定实例取 ','取 ').replace('该固定实例取 ','').replace('当地输入为 ','').replace('按原声明','')
    x=re.sub(r'(?:；其中|，其中|；其中 )\s*(.+)',lambda m:'；'+m[1],x)
    ls=x.split('；')
    for i in range(1,len(ls)):
        ls[i]=re.sub(r'(?<!\w)(\w+)\s*={1}(?!\s*=)\s*\1_(?=[,，;； ]|$)[,， ]*','',ls[i])
    return '；'.join(v.strip(' ；，') for v in ls if v.strip(' ；，'))
def actual_check(r):
    from pathlib import PurePosixPath
    from urllib.parse import urlsplit
    from r17_b_compact import shorten,source_file
    q=r.codes
    args=[html.unescape(x) for x in re.findall(r'<code>(.*?)</code>',r.cells[1])]
    url=r.origins[0][1] if r.origins else ''
    file=source_file(r); algo=file.rsplit('.',1)[0].replace('.pass','')
    original=' / '.join(args)
    if ('/test/support/' in url or '/testing/unittest/' in url) and re.search(r'(?:assertion|macro|printer|verbose_assert|test_macros|test_assertions)',url,re.I) and not re.search(r'(?:cudaError|cudaSuccess|stream|atomic|barrier|__CUDA_ARCH__|sm_\d+)',original):
        return ('source','测试框架自检只验证断言/输出包装器，不规定 GPU 计算或运行合同')
    if ('/thrust/testing/' in url or '/cub/test/' in url):
        # Outputs and end iterators are separate proof obligations in Thrust.
        terms=' '.join(args)
        algorithms=list(dict.fromkeys(re.findall(r'(?<!\w)thrust::([a-z_]\w*)(?:<[^<>]*>)?\s*\(',terms)))
        if algorithms:algo=' / '.join(algorithms)
        if len(args)>1:
            result=' = '.join(parent_terms(x) for x in args)
        else:result=parent_terms(terms)
        ctx=[html.unescape(x) for x in re.findall(r'<code>(.*?)</code>',r.cells[2]) if re.search(r'\d|\{|greater|less|device|cuda|host|par_(?:nosync|noprint)',x)]
        return ('row','checks',algo,result,'；'.join(dict.fromkeys(ctx)))
    return ('row','checks',algo+' · '+r.cs[0],parent_terms(original or r.cs[1]),shorten(r.cs[2]).replace(' · 验收含义','').replace('验收含义','').replace('同一输入与控制条件','').strip(' ·'))
def check_case(r,z):
    if not z:return z
    f=r.family
    # For a wrapped device lookup identify the operation returning the ordinal.
    # The distinct error macro still has its own published entry and ledgers.
    if f in {'call','native-operand','r11-native','client-native-call','client-r11','helper'} and re.search(r'\bcudaGetDevice\s*\(\s*&(?:amp;)?(?:save[dD]?[Dd]ev|savedev|\w+)\s*\)',html.unescape(' '.join(r.cells[:2]))):
        return ('contract','current-device')
    if z[0]!='row':return z
    _,kind,who,expr,effect=z
    if f=='expect':return actual_check(r)
    if f in {'client-choice','choice'}:
        rhs=tidyrhs(expr)
        # A type or function alone, whose identity is delegated to another template slot,
        # contributes no extra choice. Explicit layouts, arithmetic and format tests survive.
        if re.fullmatch(r'(?:typename\s+)?[A-Za-z_]\w*(?:::[A-Za-z_]\w*)*',rhs) and not re.search(r'(?i)(?:^_|\d|(?:^|::)(?:bool|half|double|float|int|unsigned|void|size_t|ptrdiff_t)$|major|atom|schedule|layout|storage|smem|tmem|rmem|gmem|alignment|pipeline|TensorOp|Simt|Wmma|Gmma|Cta|thread|warp|atomic|iterator|epilogue|mainloop|source|scale|accum|element)',rhs):
            return ('source','此原声明只从模板对象转取既有类型。没有另选 dtype、分块、执行策略、存储或输入门槛')
        return ('row','types',who,rhs,stable_scope(r))
    if f=='source' and 'source-type-and-layout-choices' in r.page:
        if re.fullmatch(r'(?:const |typename )?(?:\w+::)*\w+[\s&*]*',expr) and not re.search(r'(?:\d|float|int|bfloat|half|complex|double|device|managed|gmem|smem|tmem|warp|iterator|atomic|layout|stride)',expr,re.I):
            return ('source','单个形参/宿主别名投影没有增加设备空间、位宽、布局、选择或失败输入')
    if f in {'client-op','scoped-python','helper','r11-native','native-operand','client-r11','client-native-call','call','use'}:
        op=who.split(' · ')[-1].strip()
        if f=='use' and re.fullmatch(r'(?:call|template|expr|return|条件 \d+)(?:(?:；| / )?(?:call|template|expr|return|条件 \d+))*',effect,re.I):
            return ('source','调用标记或抽取的数字布尔值不构成被调接口的后置条件；没有能由这一处独立证明的结果')
        if f in {'native-operand','r11-native','client-r11','helper'} and re.fullmatch(r'(?:\w+::)*\w+(?:\.\w+)*\(\s*\w*(?:\s*,\s*\w+)*\s*\)',expr) and not re.search(r'(?:\d|[=<>!%+*/]|\b(?:if|else|while)\b|None|True|False|[\x27\x22]|cuda(?:Success|Error)|ncclInProgress|SM_|RANK|DEVICE|NCCL_)',expr+' '+effect) and not re.search(r'(?:sync|wait|barrier|fence|release|acquire|load|store|copy|copy|cast|mma|atom|atomic|flush|connect|register|send|recv|quant|dequant|reduce|gather|scatter|broadcast)',op,re.I):
            return ('source','原调用把未定符号交给另一个 helper；没有字面选择、输入判词、精度/形状或完成信号')
        # Match the stable name from a qualified wrapper without exposing an argument alias as an API.
        cr=contract_for(op)
        if cr and not re.search(r'(?:\d|sizeof|cudaDevAttr|cudaFuncAttr|NCCL_|defined|(?:<=|>=|!=|==))',expr+' '+effect):
            return ('contract',cr.slug)
    return z
def source_witnesses(D,tab):
    global definition,oracles,samecases,template_rows
    definition=defaultdict(set)
    for r in tab(D/'r16_b2_checked_definition_sites.tsv.gz'):definition[r['anchor']].add((r['class'],r['use'],r['result'],r['branch'],r['conclusion']))
    oracles={r['anchor']:r['reader_result'] for r in tab(D/'r16_b2_oracle_result_controls.tsv.gz')}
    cg=defaultdict(set);sg=defaultdict(list)
    for r in tab(D/'r16_b2_collective_witness.tsv.gz'):cg[r['repo'],r['blob'],r['first'],r['last']].add(r['primary'])
    for r in tab(D/'r16_b2_native_test_witness.tsv.gz'):sg[r['primary']].append(cg[r['repo'],r['blob'],r['first'],r['last']])
    samecases={k:next(iter(set.union(*v))) for k,v in sg.items() if all(v) and len(set.union(*v))==1}
    template_rows=defaultdict(list)
    for r in tab(D/'r16_b2_binding_domains.tsv.gz'):
        template_rows[r['compressed_primary']].append((r['field'],r['expression'],r['branch'],r['domain_proof']))
def subexpr(s):
    s=re.sub(r'\s*,\s*',', ',s)
    s=s.replace('cutlass::','').replace('cute::','')
    return s
def archfacts(r,z):
    from r17_b_compact import source_file
    if not z or z[0]!='row':return z
    _,kind,who,exp,fx=z
    if r.family=='use' and r.anchor in definition:
        proofs=definition[r.anchor]
        if all(c=='tuple' for c,_,_,_,_ in proofs):
            if not re.search(r'\b\d+\b|Shape|shape|size|tile|Stride|stride|align|Stages|batch|sfa|sfb|block|head|dim|split',exp,re.I):
                return ('source','构造器只按传入次序收集符号化参数；原构造位置未给出轴的含义、具体范围或新的行为')
            return ('row','values','make_shape 的 mode 从 0 起依序对应',exp,source_file(r))
    if r.family=='use' and r.anchor in definition:
        proofs=definition[r.anchor]
        uncertain=all(c=='multiple' for c,_,_,_,_ in proofs)
        generic=not re.search(r'\b\d+\b|__CUDA_ARCH__|cuda(?:Error|Success)|cuda::mr|thread_scope|Layout(?:Right|Left)|RowMajor|ColumnMajor|Sm\d+|SM\d+|(?:float|int|uint)\d+|bfloat|half_t|stage|shared|smem|tmem|align|specia|cache|stream|CUDART',exp,re.I)
        if uncertain and generic and all(not branch or re.fullmatch(r'\d+',branch.strip()) for _,_,_,branch,_ in proofs) and not re.search(r'%|\?|sizeof|alignof|static_cast|convert|warp|mma|tile|dtype|shape|stride|atomic|device|async|policy',exp,re.I):
            return ('source','原定义检索有数个同名候选；该处只给未定局部实参，又没有确定重载的类型、分支或独立结果，保留调用见证')
    if r.family=='use' and len(r.cs)>2:
        a,b=r.cs[1],r.cs[2]
        if b.startswith('同名候选有') and not re.search(r'\b(?:return|cuda|thrust|cutlass|cute)\b|\d|[=<>!%+*/]|成员|验证|拒绝|作用域',a+' '+exp):
            return ('source','存在多个同名候选且此行只有局部形参，未从实际类型或上下文判定独立返回/副作用')
    if r.family=='expect' and r.anchor in oracles:
        hint=oracles[r.anchor]
        kinds=[('discard_iterator','discard 输出端点'),('返回迭代器','返回端点'),('类型相等','编译期类型'),('宿主侧','host/device 值'),('返回的状态','提交状态'),('驱动返回真','测试驱动返回'),('绝对容差','绝对容差')]
        name=next((name for k,name in kinds if k in hint),'结果')
        return ('row','checks',who+' · '+name,exp,fx)
    if r.family=='choice':
        pr=template_rows.get(r.page+'#'+r.anchor,[])
        if pr and len({(a,b) for a,b,_,_ in pr})==1:
            nm,rhs,_,_=pr[0]
            # These rows document an alias to the incoming slot, not an independently chosen format.
            if re.fullmatch(r'(?:typename\s+)?(?:\w+::)*\w+_?',rhs) and rhs.rstrip('_').lower()==nm.rstrip('_').lower():
                return ('source','逐成员同域表达式等于同名输入形参，原位没有改写选择')
    return z
def pretty(a):
    return str(a)
MERGES={
 'programming/cute-cpp/client-'+n+'.md':'programming/cute-cpp/'+n+'.md' for n in ('element-and-output-bindings','fragment-storage-bindings','operator-selection-bindings','pipeline-and-resource-bindings','template-association-bindings','view-and-access-bindings')
}
def merge_dest(p):return MERGES.get(p,p)
