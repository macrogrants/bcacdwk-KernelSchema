"""Rebuild B's readable pages from the frozen R16 prose and the differentiated R17 contracts."""
from collections import Counter,defaultdict
from dataclasses import dataclass
from pathlib import Path
import csv,gzip,hashlib,html,posixpath,re,tarfile
from urllib.parse import unquote,urlsplit
from r17_b_contracts import contracts,contract_for
D=Path(__file__).resolve().parent
W=D.parent.parent/'gpu_wiki'
def h(s):return hashlib.sha256(s.encode()).hexdigest()
def tab(f):return csv.DictReader((gzip.open(f,'rt') if str(f).endswith('.gz') else open(f)),delimiter='\t')
def write(name,cols,rows):
    f=D/('r17_b_'+name)
    with (gzip.open(f,'wt') if str(f).endswith('.gz') else open(f,'w')) as o:
        wr=csv.writer(o,delimiter='\t',lineterminator='\n');wr.writerow(cols.split());wr.writerows(rows)
idre=re.compile(r'<a id="([^"]+)"></a>')
links=re.compile(r'\[([^\]\n]*)\]\(([^)\s]+)\)')
tag=re.compile('<code>(.*?)</code>')
families=set('choice call binding client-choice source client-op expect r11-native client-r11 py-guard client-guard use client-native-call usage required native-operand helper input scoped-python template-choice reviewed-native scoped-source test-axis op build target guard extra rule out embedded gate macro-source'.split())
families|={'form','client-form','option','doc-decision'}
def fam(a):
    m=re.fullmatch(r'(.+)-[a-f0-9]{7,}',a);return m[1] if m else ''
def text(s):return html.unescape(links.sub(r'\1',idre.sub('',s))).replace('<code>','').replace('</code>','').replace('<br>',' / ').strip()
def urlparts(s):return [(n,t) for n,t in links.findall(s) if t.startswith(('https://','http://'))]
def shorten(s):
    s=re.sub(r'!?defined\([A-Za-z_0-9]+(?:_H_|_HPP_|_CUH_|_H|_HPP|_CUH)\)\s*(?:&&\s*)?','',s)
    s=re.sub(r'(?:ifndef|!defined)\s+[A-Z_0-9]+(?:_H_|_HPP_|_CUH_|_H|_HPP|_CUH)\b','',s)
    for pat in ('该调用无局部 if 分支；仍满足原函数入口条件','原函数路径','原作用域','该源作用域','只确认调用端 ABI','沿该函数输入','到达该处','见原调用所在位置','按此固定重载或模板实参','无显式运行时 skip','使用本方法实参或成员','该名声明均取此式','原文件该名声明均取此式'):
        s=s.replace(pat,'')
    s=re.sub(r'(?:；| / )?条件 [0-9]+(?=；| / |$)','',s)
    s=re.sub(r'同名候选有 [0-9]+ 个不同源码位置，具体形参和调用者实参决定选择。?','需用实参类型确定重载',s)
    s=s.replace('原调用范围','').replace('进入原错误检查','返回状态交由调用者检查').replace('原作用域','').replace('写到或初始化 ','写入 ')
    return re.sub(r'\s+',' ',s).strip(' ；;，·') 
def compact_scope(s):
    # Retain the head of the specialization and the arguments that select it.
    s=s.replace('namespace ','').replace(' / ','::')
    def decl(m):
        body=m[1]
        # Forwarded template parameters carry no selection at this layer.
        items=[x.strip() for x in body.split(',')]
        choices=[x for x in items if not re.fullmatch(r'(?:typename )?[A-Z][A-Za-z0-9]*_?',x) or re.search(r'Sm\d+|SM\d+|Tma|Gmma|TensorOp|RowMajor|ColumnMajor',x)]
        return '<'+','.join(choices)+'>' if choices else ''
    for _ in range(3): 
        before=s;s=re.sub(r'<([^<>]{1,2000})>',decl,s)
        if s==before:break
    return shorten(s)
def code(s):
    if not s:return '—'
    return '<code>'+html.escape(s,quote=False) .replace('|','&#124;').replace('[','&#91;').replace(']','&#93;').replace('\n',' ')+'</code>'
def title_of(v):
    return re.split(r'（\d+ 种| · \d+ 种| · 哪| · 怎| · 设备| · 复制',text(v))[0].strip()
def base_url(url):
    ls=urlsplit(url).path.split('/');return unquote(ls[-1])
plain_host=re.compile(r'/libcudacxx/test/(?:libcudacxx|std)/.*(?:re\.results|utilities/(?:variant|tuple|optional|function\.objects)|strings/|iterators/|ranges/|numerics/complex|language\.support|containers/|algorithms/|input\.output/|meta/|time/|thread/|diagnostics/|localization/|views/(?:mdspan|span)|utilities/memory/allocator\.traits)')
host_sensitive=re.compile(r'(?:__device__|__shared__|memory_scope|thread_scope|cuda::(?:device|managed|access|atomic|barrier|stream|event|launch)|__CUDA_ARCH__|cudaError|saturat|float16|bfloat|float8|FP8|FP4|__half|cuda::ptx|CUDA_PTX|alignas|is_address_space)',re.I)
nontech=re.compile(r'(?:SPDX-License-Identifier|all rights reserved|redistribution and use in source|THIS SOFTWARE IS PROVIDED|THE SOFTWARE IS PROVIDED|limitation of liability|under the terms of the|license agreement|without warranty|Permission is hereby granted|本段的限定条件$)',re.I)
source_only=[]
# Columns contain literal predicates, casts and numerical bounds. They are not inferred from keywords.
@dataclass
class Row:
    page:str;line:int;anchor:str;family:str;detail:str;bold:str;head:str;raw:str
    @property
    def cells(self):return [x.strip() for x in re.split(r' \| ',self.raw.strip().strip('|').strip())]
    @property
    def cs(self):return [text(v) for v in self.cells]
    @property
    def codes(self):return [html.unescape(v) for v in tag.findall(self.raw)]
    @property
    def origins(self):return urlparts(self.raw)
def unit(f):return f.removeprefix('client-')
def source_file(r):
    return base_url(r.origins[0][1]) if r.origins else ''
def owner(r):
    return r.bold.split(' · ')[-1].strip() if r.bold else source_file(r)
# (key, body) are the engineering discriminator and result. Repeated sites have no identity here.
def classify(r):
    f,v,q=r.family,r.cs,r.codes
    s=r.detail; origin=r.origins[0][1] if r.origins else ''
    arg=lambda i:shorten(v[i]) if len(v)>i else ''
    tok=lambda i:q[i] if len(q)>i else ''
    def result(section,who,need,answer=''):
        return ('row',section,shorten(who),shorten(need),shorten(answer))
    def src(reason):return ('source',reason)
    if f in matrix_families:
        from r17_b_matrix import make
        return make(r)
    if nontech.search(' '.join(v[:2])) or (f=='source' and re.fullmatch(r'(?:Licensing|Copyright|License|Credits|Acknowledgements)',arg(0),re.I)):return src('许可、版权、目录或引用提示，仅确定原文使用条件')
    if plain_host.search(origin) and not host_sensitive.search(' '.join(v[:-1])):
        return src('固定路径为标准 C++ 宿主一致性测试；比较对象和预期只涉及标准库类型或值，本行没有 GPU 参与者、地址空间或设备合同')
    # The invoked callee is read from the actual operand, not every nested match.
    nm=''
    if f in {'native-operand','client-r11','client-native-call','r11-native','client-op','scoped-python','helper','op'}:
        nm=re.split(r'[\s(<]',tok(0),1)[0]
    elif f=='usage':nm=tok(0)
    elif f in {'call','use'}:nm=title_of(s).split(' · ')[-1]
    elif f=='embedded':nm=tok(0)
    contract=contract_for(nm)
    if contract:
        # If a call conveys concrete inputs, retain the testable choice in its parent scope.
        explicitly_selected=('cudaDeviceGetAttribute' in nm and len(q)>0 and re.search(r'cudaDevAttr|CU_DEVICE_ATTRIBUTE_',r.raw) or
            'cudaFuncSetAttribute' in nm and re.search(r'cudaFuncAttribute.{1,70}(?:\b[1-9]\d{2,}|NonPortable|Carveout)',q[-1] if q else '') or
            nm=='NCCL_PARAM' or ('GetEnv' in nm and re.search(r'["\x27]NCCL_',tok(1)+tok(0))))
        if not explicitly_selected:return ('contract',contract.slug)
    if f in {'client-guard','required','gate'}:
        if f=='gate':return result('predicates',source_file(r),arg(0).strip('`'), '')
        subject=compact_scope(tok(0)); condition=arg(1)
        path=' ∧ '.join(filter(None,[shorten(x) for x in tag.findall(r.cells[0])[1:]]))
        path=html.unescape(path)
        if path:subject+=' 当 '+path
        return result('predicates',subject,condition)
    if f=='py-guard':
        restriction,message,*_=arg(1).partition('；诊断')
        detail=arg(1).partition('；诊断')[2]
        if detail and ((not re.search(r'[=!<>%]|(?: in | is )',restriction)) or re.search(r'(?:[1-9]\d*|supported|require|only|divis|multiple|dtype|align|shape)',detail,re.I)):
            restriction+='；'+detail
        return result('reject',arg(0),restriction,arg(2))
    if f in {'expect','guard'}:
        if f=='guard':return result('reject',owner(r),shorten(text(r.raw).split(' 原行')[0].lstrip('- ')))
        if not q:return src('原测试包装未给独立的 GPU 输入或输出')
        return result('checks',arg(0),arg(1),arg(2) if '同一输入' not in arg(2) else '')
    if f in {'client-choice','choice'}:
        field=title_of(s); rhs=arg(0); name=tok(0) or rhs
        if re.fullmatch(r'(?:typename\s+)?(?:[A-Za-z_]\w*::)*[A-Za-z_]\w*_?',name) and not re.search(r'sm\d|int\d|float|double|half|bool|void|TensorOp|Major|mem_ptr|Stride|Layout|Storage|ElementAccumulator|ElementOutput|ComputeType|ARegisters|BRegisters|CRegisters|DRegisters|Alignment|index_type|uint|math_operator',name,re.I):
            if name.rstrip('_').lower()==field.rstrip('_').lower() or re.fullmatch(r'(?:T|T_|U|S|D|Type_|Type|Element_|ValueT|Params|Base|_Tp|_Ty|_T|Self|self_type|Derived)',name):
                return src('同名模板形参或无条件别名直传；原声明没有独立类型选择、容量或分支')
        rhs=rhs.replace('由 ','').replace(' 的表达式类型取得；更改输入布局或所选重载后应重新实例化。','').replace('。；其中','，其中').replace(' 当地输入为 ','，')
        # The source filename identifies a distinct specialization when its binding differs.
        return result('types',field,rhs,source_file(r))
    if f=='binding':
        consumed=html.unescape(' / '.join(tag.findall(r.cells[2]))) if len(r.cells)>2 else ''
        return result('values',owner(r)+' · '+arg(0),arg(1),consumed)
    if f in {'helper','client-op','op','r11-native','native-operand','client-native-call','client-r11','scoped-python'}:
        obj=tok(1) if f=='native-operand' else (tok(0)+' '+tok(1) if f=='client-r11' else (tok(1) if f=='helper' else tok(0)))
        if not obj:obj=arg(0)
        if f=='op': path=' / '.join(shorten(compact_scope(x)) for x in tag.findall(r.cells[1]))
        elif f=='helper':path=arg(2)
        else:path=arg(1)
        check=re.match(r'(?:(?:TORCH|FLASHINFER|DG_HOST|CUTE_STATIC|NIXL|ICHECK|CHECK)_?(?:CHECK|ASSERT(?:_V)?)?|static_assert|assert|EXPECT_\w+|CHECK)\s*\(',obj)
        if check:
            cond=obj[check.end():].rstrip(';)').split(', "')[0].split(',\x22')[0];return result('predicates',owner(r),cond,path)
        if f=='client-r11' and '关联类型' in s:return result('types',title_of(s).split(' · ')[-1],obj,source_file(r))
        if re.match(r'(?:nccl|pthread_|std::|cuda::std::|os\.|sys\.|py::|Py[A-Z]|logging\.|setuptools\.|argparse\.)',nm) and not re.search(r'(?:\d|nccl(?:Success|Invalid|System|Internal|Remote|InProgress|Num|Net|Cuda|Coll|Algo|Proto)|cuda(?:Error|Success)|NCCL_|FI_|NVLS|GDR|P2P|IPC|stream|dma[Bb]uf|flush|register|align|connect|send|recv|bandwidth|latency|dtype|rank|threshold|size\(\))',obj+' '+path,re.I):
            return src('内部转发或宿主服务调用；传入局部对象，该原行没有可独立选择的 GPU 格式、设备状态、字节数或同步条件')
        if f in {'client-native-call','native-operand','r11-native','client-r11'} and re.match(r'(?:nccl(?:Intru|Topo|Socket|Os|Ib|Ras|Proxy|StrongStream|Transport|Xml)|pthread_|str(?:len|cmp|dup|ncpy)|free$|malloc$)',nm) and not re.search(r'cuda|smem|device|dma[Bb]uf|flush|nvls|NVLINK|PATH_|LOC_|NCCL_(?:ALGO|PROTO|NET|P2P|ENV)|ncclInProgress|HtoD|GDR|peer|register',obj+' '+path,re.I):
            return src('内部拓扑/队列/宿主调用点只给局部传参；该原位未规定 GPU 选择、传输完成或对外 ABI')
        return result('operations',nm or title_of(s),obj,path)
    if f=='usage':
        sym=tok(0) or title_of(s); expr=tok(1) or arg(0); info=arg(1)
        if '此处本身没有函数体' in info and not re.search(r'^(?:nccl(?:Comm|All|Broadcast|Send|Recv|Reduce|Group|Mem|Net|CollNet|Tuner|GetVersion|GetUniqueId)|nixl(?:Agent|Backend))',sym):
            return src('内部前置声明仅给原型，未定义设备合同、返回状态或实现分支')
        info=re.sub(r'体内 return return ','返回 ',info)
        if '；调用 ' in info:info=info.split('；调用 ')[0]
        elif info.startswith('调用 '):info=''
        return result('interfaces',sym,expr,info)
    if f in {'scoped-source','reviewed-native','source','rule','macro-source','embedded','extra','option','template-choice','use','call','out','input','build','target','form','client-form','test-axis','doc-decision'}:
        if f=='source' and 'documented-constraints' in r.page and (len(arg(1))<55 and not re.search(r'\d|must|requires|supports|only|fails|scope|CUDA_',arg(1),re.I)):
            return src('原章节标题、过渡句或导航只给出处，没有规定算法条件、版本或测量结果')
        if f=='doc-decision':
            return None # authored paragraph directly above its scoped references
        if f in {'form','client-form'}:return result('isa',tok(0),arg(1))
        if f=='build':return result('launch',arg(0),arg(1),arg(2))
        if f=='test-axis':return result('tests',arg(0),arg(1),arg(2)+' '+arg(3))
        if f=='call':
            if '具名声明或模板槽' in arg(0) and re.search(r'^(?:NVBENCH|TEST|BENCH|TEMPLATE_TEST)',tok(0)):
                return src('测试/benchmark 的注册声明只登记名字和输入轴；声明本身没有执行或测量结果')
            own=title_of(s)
            return result('interfaces',own,arg(0).replace('实参绑定：','').replace('具名声明或模板槽：',''),('；'.join(x for x in [arg(1),arg(2)] if x and x not in {'按上文接口语义','按参数类型读返回'})))
        if f=='use':return result('interfaces',title_of(s),arg(0),'；'.join(x for x in (arg(1),arg(2)) if x and x!='template'))
        if f=='reviewed-native':
            if re.fullmatch(r'(?:typedef\s+(?:const )?(?:value_type|T|Tp)(?:\s*const)?\s*[*&]+\s*\w+|using\s+(\w+)\s*=\s*\1_?)\s*;',arg(0)):return src('透明 typedef 或同名别名只作局部拼写转发，没有不同的 GPU 选择')
            return result('predicates',source_file(r),arg(0),arg(1))
        if f=='template-choice':return result('types',title_of(s),arg(0),arg(1))
        if f in {'out','input'}:return result('values',title_of(s)+' · '+arg(0),arg(1),arg(2)+('；'+arg(3) if f=='out' and arg(3) else ''))
        if f=='extra':return result('interfaces',title_of(s),arg(0))
        if f=='source' and 'documented-constraints' in r.page:return result('manual',arg(0),arg(1))
        if f=='source':return result('values',arg(0),arg(1),arg(2))
        if f=='embedded':return result('isa',arg(0),arg(1))
        if f=='rule':return result('interfaces',arg(0),arg(1).split('。原类型')[0].split('。相同个数')[0],compact_scope(arg(2)))
        return result('values',arg(0),arg(1),arg(2) if len(v)>3 else '')
    raise ValueError(f)
matrix_families={'test','cfg','case','ref','old-expr','command','origin-cell','metric-source'}
families.update(matrix_families)
def archives():
    with tarfile.open(D/'r17_b_original.tar.gz','r:gz') as t:
        return {m.name:t.extractfile(m).read().decode().splitlines() for m in t if m.isfile() and m.name.endswith('.md')}
def row_records(page,ls):
    det=bold=head=''
    for i,l in enumerate(ls):
        if l.startswith('## '):head=text(l[3:]);bold=''
        if l.startswith('<summary>'):det=html.unescape(l.replace('<summary>','').replace('</summary>',''));bold=''
        if l.startswith('</details>'):det=bold=''
        if l.startswith('**') and l.endswith('**'):bold=text(l.strip('*'))
        aa=idre.findall(l)
        if len(aa)==1 and (f:=fam(aa[0])) in families and l.startswith('| '):
            yield Row(page,i,aa[0],f,det,bold,head,l)
titles={'predicates':'哪些输入会触发编译或运行门禁','reject':'怎样从拒绝条件找出需要修改的输入','checks':'验收比较的是哪一种结果','types':'哪些类型、布局或资源随特化改变','values':'输入怎样改变输出、偏移或容量','operations':'数据传给谁，何时发生可见的效果','interfaces':'调用如何选择重载、返回值与执行范围','isa':'指令的操作数、地址空间与完成条件','launch':'哪些启动参数改变网格或资源请求','tests':'测试覆盖哪些输入和参考输出','manual':'文档对版本、输入与运行方式的限定'}
def technical(r,result):
    if not result or result[0]!='row':return result
    _,category,name,expr,effect=result
    if r.family in {'call','use','helper','r11-native','native-operand','client-r11','client-native-call','usage','source','extra','scoped-source','choice','client-choice','reviewed-native'}:
        cx=' '.join(r.cs[:-1])
        if re.search(r'libcudacxx/test/(?:std|libcudacxx)/',r.raw) and not host_sensitive.search(cx) and not re.search(r'/(?:atomics|semaphore|latch|barrier|mdspan|simd|cuda)/',r.raw):
            return ('source','固定目录内为标准 C++ 一致性测试；无独立设备、变体指令、资源或并发协议，保留测试的预期与原坐标')
    if r.family in {'client-choice','choice'}:
        n=r.codes[0] if r.codes else ''
        if re.fullmatch(r'(?:typename\s+)?(?:[a-zA-Z_]\w*::)+[a-zA-Z_]\w*',n) and not re.search(r'(?:<|\b(?:float|int|double|unsigned|void)|\b(?:true|false)\b)',expr[len(n):]) and re.search(r'(?:::value_type|::type|::Params|::Arguments|::pointer|::reference|::const_pointer|::difference_type|::iterator_category|::index_type|::element_type|::layout_type|::size_type)$',n):
            return ('source','无条件关联类型投影；此原行从给定模板对象读取既有类型，没有增加重载选择、位宽、布局、输入域或运行效果')
    if r.family in {'native-operand','r11-native','client-r11','client-native-call','helper','scoped-python'} and category=='operations':
        # The observed row can be a plain forwarding call with no numeric literal, policy, mode,
        # address-space information or range check. An enclosing branch that selects a mode is kept.
        loc=r.codes
        val=expr+' '+effect
        meaningful=re.search(r'\d|[<>!=]=?|\b(?:if|else|sizeof|alignof|assert|true|false|None|True|False|and|or|while)\b|[*/%+]|(?:SM|CUDA|NCCL|CUBLAS|DLPACK|CUTE|TORCH|NVRTC|TMEM|TMA)_[A-Z]|[\x22\x27]|cuda(?:Mem|DevAttr|FuncAttr|Error|Success)|nccl(?:Success|InProgress)|float|bfloat|half|warp|barrier|wait|sync|stream|atomic|register|cluster|align|layout|head_dim|num_heads|dtype|shape|stride|threshold|rank',val,re.I)
        if not meaningful and re.fullmatch(r'[A-Za-z_][A-Za-z_:.0-9]*(?:\s*\([^()]*(?:\([^()]*\)[^()]*)?\))?',expr):
            return ('source','该调用只转交符号化的局部实参；原位置没有分支输入、数值约束、返回值判定或独立可观测 GPU 合同')
    return result
if __name__=='__main__' and __import__('sys').argv[1:]==['stats']:
    totals=Counter()
    for page,ls in archives().items():
        sub=Counter()
        for r in row_records(page,ls):
            z=technical(r,classify(r));sub[(z or ('prose',))[0]]+=1
        totals+=sub
        if sum(sub.values())>1200:print(page,sub)
    print(totals)
def source_only_links(r):
    return [x[1] for x in r.origins]
def ophead(s):return re.split(r'\s*[(< ]',s,maxsplit=1)[0].strip(' :')
def dimensional(r):
    return re.search(r'(?:\b\d+\b|\btile_shape\b|dtype|fp[468]|bf16|float|Stride|Layout|SM\d\d|is_causal|varlen|block_scale|vector_size|sizeof|<|>=|==|!=|[%+*/])',r.codes[0] if r.codes else '')
def reroute(r,z):
    if not z:return z
    if z[0]=='contract' and r.family in {'client-op','scoped-python','op'} and z[1] in {'layout-modes','shape-stride','tile-view','warpgroup-commit','async-copy','mma-call','size-span','domain'} and dimensional(r):
        # Literal selector, memory mode or actual static shape may change the selected operation.
        expr=r.codes[0]
        if (re.search(r'\b(?:select|take|group_modes|make_ordered_layout|tile_to_shape|composition|tma_store_wait|warpgroup_wait)\b',expr) and re.search(r'\b\d+\b',expr)) or re.search(r'(?:SM(?:90|100|103|120)|CopyBulkG2S|CopyBulkS2G|Stride<)',expr):
            return ('row','operations',ophead(expr),expr,shorten(r.cs[1]))
    if z[0]!='row':return z
    _,t,who,e,v=z
    scope=source_file(r)
    if r.family in {'client-choice','choice','template-choice'}:
        raw=r.codes[0] if r.codes else e
        if re.fullmatch(r'(?:typename\s+)?(?:\w+::)*\w+',raw) and not re.search(r'(?:\b\d+\b|\b(?:float|half|int|double|size_t|bool|void)\b|float\d|int\d|Sm\d\d|SM\d\d|TensorOp|Major|Simt|Strid|Row|Column|Registers|gmem|smem|tmem|rmem|Policy\d|Shape\d|Tma|GMMA|CpAsync|Schedule)',raw,re.I) and not re.search(r'\b(?:float|half|int|double|bool|void)\b|\b\d+\b|\?',e[len(raw):]) and (' ' not in raw or raw.startswith('typename ')):
            return ('source','原声明把已有符号或嵌套类型直接换名，未规定它的具体格式、几何、构建门槛或额外消费操作')
    if r.family=='embedded' and ('旧源出现该 API' in e or '旧源出现该 API' in v):
        return ('source','Doxygen 行只证明该头出现此标识，未单独限定实际调用或设备结果')
    if r.family in {'client-r11','native-operand','r11-native','helper','scoped-python'} and t=='operations':
        if re.match(r'(?:torch\.(?:randn?|randint|empty|zeros|ones|tensor|arange|empty_like|randn_like|zeros_like)|np\.(?:zeros|empty|array|arange)|print|getattr|setattr|len|list|tuple|dict|range|enumerate|zip|isinstance|asdict|copy\.deepcopy|pathlib|os\.|pytest\.|logging\.)\b',who) and not re.search(r'(?:torch|cutlass|cute)\.(?:b?float|half|int|uint)|\d|abs|tol|contigu|stride|align|scale|dim\(|shape\[|\.is_cuda',e+' '+v,re.I):
            return ('source','宿主容器、日志或通用造数调用只传局部对象，未指定设备格式、形状、分布、验收门槛或数值结果')
    if r.family=='use':
        # A syntax-only declaration only proves availability; the actual implementation variants remain.
        if ('类型原声明 struct ' in v or '类型原声明 class ' in v or '类型原声明 using ' in v) and not re.search(r'(?:\d|\?|\b(?:true|false|void|float|half|double|int)\b|CUDA_|SM\d+|Sm\d+|Warp|Stage|Layout|Alignment|Thread|Scope|TensorOp|RowMajor|ColumnMajor|OpClass|Schedule|Tma|atomic|async|stream|dtype|mma|scope)',e,re.I):
            return ('source','符号化实参只用来构造原类型，原定义见证止于 class/struct 声明，没有实例结果或设备选择')
    if r.family=='source' and 'documented-constraints' in r.page and not re.search(r'(?:\d|\b(?:must|should|requires?|cannot|only|return|asynchronous|synchron|select|restrict|support|default|align|throw|expect|between|precondition|instead|wrap|order|memory|iterator|cuda|device|host|thread|block|layout|stream|resource|collective|atom|GEMM|tensor)\w*\b)',e,re.I):
        return ('source','该固定文档片段属于一般叙述；没有给出可区分的调用约束、架构、资源或输出')
    if r.family in {'reviewed-native','scoped-source','source'} and re.match(r'^\s*(?:typedef\s+(?:\w+::)*\w+\s+\w+;|using\s+(\w+)\s*=\s*(?:typename\s+)?(?:\w+::)*\1_?\s*;?)$',e):
        return ('source','相同标识的无条件别名只为该作用域提供拼写，原位没有额外 GPU 约束')
    return z

# Consecutive rows of one question share a small set of substrates. Scope is retained where
# reversing the answer requires a specific type/algorithm rather than a bare operation name.
def target_page(r,z):
    p=r.page
    if p=='programming/cuda-cpp/launch-and-data-movement.md':
        name,e,ans=z[2:];s=(name+' '+e+' '+ans).lower()
        if re.search(r'nccl|nixl|ibv|mlx|verbs|doca|rdma|gpunetio',s):
            fn='communication-build-and-error-paths' if re.search(r'check|assert|error|invalid|success',name,re.I) else 'communication-source-inputs'
        elif z[1] in {'predicates','reject','checks'}:fn='sm-specific-library-preconditions'
        elif re.search(r'kernel|shfl|cluster|occupancy|dim3|cudafunc|cudadev',s):fn='launch-geometry-and-status'
        elif re.search(r'torch|tensor|gemm|cublas|dtype|stride|qkv|softmax',s):fn='library-call-and-template-inputs'
        else:fn='runtime-status-and-buffer-calls'
        return 'programming/cuda-cpp/'+fn+'.md'
    if p.endswith('/diagnosing-instantiation-errors.md'):
        blob=(source_file(r)+' '+z[2]).lower()
        if re.search(r'epilogue|visitor|evt|fusion',blob):fn='epilogue'
        elif re.search(r'copy|atom|barrier|tmem',blob):fn='atom'
        elif re.search(r'layout|tensor|stride|coord|iterator|shape',blob):fn='layout'
        elif re.search(r'mma|gemm|conv|mainloop|collective|warp|fmha',blob):fn='mma-collective'
        else:fn='example'
        return 'programming/cute-cpp/'+fn+'-compile-conditions.md'
    return p
# Semantic group names for navigable matrices. A heading is assigned by the condition/effect,
# never used as a replacement target on its own.
TOPICS=[
('schedule','调度、目标与后端',r'(?:sm[_ ]?\d{2,3}|arch(?:itecture|tag)|schedule|backend|dispatch|compute.capability|OpClass)'),
('storage','存储空间、地址与对齐',r'(?:is_[gstr]mem|(?:gmem|tmem|smem|rmem|shared|register|workspace|allocat|address|address_space|align)|sizeof|sizeof_bits|recast)'),
('stage','生产者、消费者与完成',r'(?:barrier|commit|fence|wait|acquire|release|phase|stage|pipeline|stream|atomic|thread_scope|cluster)'),
('format','元素类型、数值与转换',r'(?:dtype|element|bfloat|float|int(?:4|8|16|32|64)|int_t|half|complex|is_same|cast|accum|scale|round|quant|precision)'),
('tile','坐标、布局与分块',r'(?:layout|stride|tile|warp|shape|rank|size[<(]|dim(?:ension)?|ceil_div|select<|local_partition|offset|thread|stride|iterator|stride|swizzle)'),
('oracle','参考值与误差',r'(?:eps|tol(?:erance)?|approx|test|assert|equal|expected|nan|finite|error|status|throw|skip)'),
('communication','通信端点、请求与连接',r'(?:nccl|nixl|connect|recv|send|remote|peer|channel|transport|rdma|nvlink|socket|gdr|plugin)'),
('state','返回值、状态与作用域',r'.*')]
titles.update({'fixtures':'哪些配置确实进入了这个测试驱动','historic':'更换输入会怎样改变旧例的计算','capture':'哪些采集设置影响实际选中的 launch','history':'原工况的假设与结果','metrics':'怎样区分所请求的指标与实际采到的值'})
def topic(z):
    # Prefer actual compared expression over filenames of unrelated specializations.
    x=' '.join(z[3:])+' '+z[2]
    for slug,title,pat in TOPICS:
        if re.search(pat,x,re.I):return slug,title
def where(n):
    return n.replace(' · ',' / ').strip(' /')
def label_for(f):
    return f.removesuffix('.md').split('/')[-1]
def label(p):return re.sub(r'^[#\s]+','',heads[p]).strip()
def select_refs(rr,count=2):
    linksums=defaultdict(list)
    for r in rr:
        for name,url in r.origins:
            if url not in linksums:linksums[url]=[name,0]
            linksums[url][1]+=1
    chosen=sorted(linksums,key=lambda u:(bool(re.search(r'/docs/.*_source\.html|/docs/.*_8h',u)), -linksums[u][1],u))
    out=[]
    for u in chosen:
        if len(out)>=count:break
        name=base_url(u)
        loc=urlsplit(u).fragment
        if loc.startswith('L'):name+=' '+loc
        out.append(f'[{name or linksums[u][0]}]({u})')
    return ' · '.join(out)
def trim_links(l):
    many=urlparts(l)
    if len(many)<=2:return l
    # Distinct reports, measurements, hardware specifications, or source roles retain independent links.
    seen=set();out=[]
    for n,t in many:
        match=re.search(r'github\.com/([^/]+/[^/]+)/blob/[^/]+/(.*?)(?:\?|#|$)',t)
        if not match:continue
        key=match[1],match[2],re.sub(r'\s*(?:L\d+(?:[-–]L?\d+)?|[0-9a-f]{8})','',n)
        if key in seen:out.append(f'[{n}]({t})')
        seen.add(key)
    for a in out:l=l.replace(' · '+a,'',1) if ' · '+a in l else l
    return l
def assemble(page,ls,omitted):
    # Source rows can be embedded in a generic table or a <details> container.
    # Delete empty tables, empty reveal controls, and their generated repetition. Authored prose survives.
    drop=set(omitted)
    for i in sorted(omitted):
        lo=i
        if i-1 in omitted:continue
        while lo>0 and ls[lo-1].startswith('|'):lo-=1
        hi=i
        while hi<len(ls) and ls[hi].startswith('|'):hi+=1
        if all(x in omitted or re.match(r'^\|(?:[\s:\-|]+)\|$',ls[x]) or x==lo for x in range(lo,hi)):
            drop.update(range(lo,hi))
    stack=[]
    for i,l in enumerate(ls):
        if l.startswith('<details>'):stack.append(i)
        if l.startswith('</details>') and stack:
            start=stack.pop()
            if any(j in omitted for j in range(start,i)) and not any(idre.search(ls[j]) and j not in drop for j in range(start,i)):
                drop.update(range(start,i+1))
    # Source-function subheads introduce the next generated table. Remove only when that actual table went.
    for i,l in enumerate(ls):
        if l.startswith('**') and l.endswith('**'):
            j=i+1
            while j<len(ls) and not ls[j].strip():j+=1
            if j in drop and ls[j].startswith('|'):drop.add(i)
    retained=[trim_links(l) for i,l in enumerate(ls) if i not in drop]
    empty=re.compile(r'^\s*(?:<a id="[^"]+"></a>\s*)+$')
    # Unqualified provenance-only filler appearing on public pages is removed; keep actual rights labels.
    return retained
def rendered_tables(page,sub):
    from r17_b_readers import GUIDES,INTRO
    from r17_b_factor import alternatives
    result=[];nav=[]
    for category,topics in sorted(sub.items()):
        section_id='decide-'+category
        result+=['',f'<a id="{section_id}"></a>','',f'## {titles[category]}','',('' if label_for(page) in INTRO else GUIDES[category][0]),'']
        for (tpc,title),items in sorted(topics.items()):
            if category=='types':
                from r17_b_choices import emit as bind_choices
                merged,items=bind_choices(page,items,bound)
                if merged:result+=['',f'### {title}的同值特化','']+merged
                if not items:continue
            from r17_b_templates import emit as template_matrix
            matrix,items=template_matrix(page,category,items,bound)
            if matrix:
                result+=['',f'### {title}的模板选择','']+matrix
            if not items:continue
            ordered=defaultdict(list)
            # One main row for precisely the same decision. Different results in the same scope
            # share the field and retain their actual paired condition/output. Inverse queries
            # use the visible variant text as well as the main anchor.
            for z,r in items:
                _,_,who,expr,effect=z
                if category=='fixtures':key=who;variant=expr+('；'+effect if effect else '')
                elif category=='predicates':key=expr;variant='，'.join(filter(None,[who,effect]))
                elif category=='types':key=who;variant=expr+(' @ '+effect if effect else '')
                elif category=='isa':key=effect or expr;variant=who
                else:key=who or '当前调用';variant=expr+(' → '+effect if effect else '')
                ordered[key].append((variant,r))
            result+=['',f'### {title}','']
            result+=['| '+({'predicates':'需满足的条件','types':'字段','isa':'操作与效果'}.get(category,'接口或输入'))+' | '+({'predicates':'生效的特化或路径','types':'实例中的选择','isa':'有此效果的指令形式'}.get(category,'条件、实参与结果'))+' |','|---|---|']
            for key,values in sorted(ordered.items()):
                per=defaultdict(list)
                for val,r in values:per[val].append(r)
                by_member={r.page+'#'+r.anchor:v for v,rr in per.items() for r in rr}
                observations=per;per={}
                for factored,originals in alternatives(sorted(observations)):
                    per[factored]=[r for original in originals for r in observations[original]]
                # Each visible row holds a tractable set of actual alternatives; never an anchor-only destination.
                batch=[];width=0
                def flush():
                    nonlocal batch,width
                    if not batch:return
                    aid='decision-'+h(page+'#'+category+'#'+tpc+'#'+key+'#'+batch[0])[:12]
                    variants=' <br> '.join(code(v) for v in batch if v)
                    result.append('| <a id="'+aid+'"></a>'+code(key)+' | '+(variants or '该式直接决定结果')+' |')
                    for v in batch:
                        for r in per[v]:bound[r.page+'#'+r.anchor]=('正文',page+'#'+aid,'条件与结果逐项相同；成组替换时 x 只取本行明列的值',by_member[r.page+'#'+r.anchor])
                    batch=[];width=0
                for v in sorted(per):
                    if batch and (width+len(v)>470 or len(batch)>=7):flush()
                    batch.append(v);width+=len(v)
                flush()
            refs=select_refs([r for _,r in items]);result+=['',('固定源码示例。'+refs) if refs else '']
    return result
def remap_link(m,src):
    name,uri=m.groups()
    if ':' in uri or uri.startswith('/'):return m.group(0)
    u=urlsplit(uri)
    k=posixpath.normpath(posixpath.join(posixpath.dirname(src),unquote(u.path))) if u.path else src
    from r17_b_language import MERGES
    if not u.fragment:
        return f'[{name}]({posixpath.relpath(MERGES[k],posixpath.dirname(src))})' if k in MERGES else m.group(0)
    old=k+'#'+unquote(u.fragment)
    if old not in bound:return m.group(0)
    st,new,reason,part=bound[old]
    if not new:
        return name
    if new==old:return m.group(0)
    dest,_,a=new.partition('#')
    rel=posixpath.relpath(dest,posixpath.dirname(src)) if dest!=src else ''
    return f'[{name}]({rel}#{a})' if a else f'[{name}]({rel})'
def content_title(page):return heads[page].lstrip('# ').strip()
def run():
    global heads,bound
    from r17_b_readers import SPECIAL
    from r17_b_language import check_case,archfacts,source_witnesses,MERGES,merge_dest
    from r17_b_views import select as view_contract
    from r17_b_oracles import qualify as test_contract
    from r17_b_docs import qualify as doc_contract
    from r17_b_operands import selector as selected_operands,render as operand_tables
    from r17_b_topics import route as issue_route,discard as site_role
    qualifiers=defaultdict(lambda:defaultdict(list))
    from r17_b_device_decisions import load as device_sites,article as device_article
    _,device_by_url=device_sites()
    source_witnesses(D,tab)
    from r17_b_language import samecases
    base=archives();heads={p:ls[0] for p,ls in base.items()}
    protected=set()
    for rr in tab(D/'r13_b_anchors.tsv'):protected.add(rr['page']+'#'+rr['anchor'])
    for rr in tab(D/'r16_scope_arbiter_accepted_candidates.tsv'):protected.add(rr['primary'])
    # Hardware/microbench links are outside B's editorial ownership.
    for f in sorted([*W.glob('hardware/**/*.md'),*W.glob('microbench/**/*.md')]):
        src=f.relative_to(W).as_posix()
        for _,u in links.findall(f.read_text()):
            if '.md#' in u and ':' not in u:
                target=posixpath.normpath(posixpath.join(posixpath.dirname(src),u));protected.add(target)
    rows_by_page=defaultdict(list);tables=defaultdict(lambda:defaultdict(lambda:defaultdict(list)))
    omit=defaultdict(set);bound={};contracts_used=defaultdict(list);allrows=[];protected_rows=set();ordinary={};counts=Counter()
    for p,ls in base.items():
        for i,l in enumerate(ls):
            m=re.search(r'<a id="(test-[a-f0-9]+)"></a>',l)
            if m and (a:=p+'#'+m[1]) in samecases and a not in protected:
                r=Row(p,i,m[1],'test','','','',l)
                allrows.append(r);omit[p].add(i)
                bound[a]=('正文',samecases[a],'同原仓、blob、起止行的全部测试用例均由此 collective 主行给出已解析的输入、调度与验证动作','')
        for r in row_records(p,ls):
            a=p+'#'+r.anchor
            if a in samecases and a not in protected:continue
            if a in protected:protected_rows.add(a);continue
            z=site_role(r,doc_contract(r,test_contract(r,view_contract(r,archfacts(r,check_case(r,reroute(r,technical(r,classify(r)))))))))
            if not z:continue
            allrows.append(r);omit[p].add(r.line)
            if r.family in {'choice','client-choice'} and title_of(r.detail)=='MMA_N_SFB' and ('NonPow2N' in r.cs[0] or 'ceil_div' in r.cs[0] and 'Blk_MN' in r.cs[0]):
                dst='sfb-width-sm103' if 'NonPow2N' in r.cs[0] else 'sfb-width-chunk'
                bound[a]=('正文','programming/cute-cpp/operator-selection-bindings.md#'+dst,'原式按 N=192 的特例或按 chunk 向上取整分别定位',dst)
                continue
            if z[0]=='source':bound[a]=('来源','',z[1],'')
            elif z[0]=='contract':
                cr=next(c for c in contracts if c.slug==z[1])
                contracts_used[cr].append(r)
                chosen=selected_operands(r,cr)
                if chosen:qualifiers[cr][chosen].append(r)
                device_slug=next((device_by_url[u] for _,u in r.origins if u in device_by_url),None) if cr.slug=='current-device' else None
                bound[a]=('正文','programming/'+cr.page+'.md#'+(device_slug or cr.slug),'按实际消费者、默认分支和退出路径合并' if device_slug else '重复调用按真实操作合并',device_slug or cr.heading)
            elif z[0]=='row':tables[merge_dest(issue_route(r,z,target_page(r,z)))][z[1]][topic(z)].append((z,r))
    pageout={}
    for p,ls in base.items():
        if p in MERGES:continue
        if p=='programming/cuda-cpp/iterator-arguments-and-policy.md':
            from r17_b_thrust import article
            out=article(p,ls)
        else:out=assemble(p,ls,omit[p])
        parts=[]
        if p in SPECIAL:parts+=['',SPECIAL[p],'']
        from r17_b_readers import INTRO
        if label_for(p) in INTRO:
            sentence,example,link,label=INTRO[label_for(p)]
            if p.startswith('programming/cuda-cpp/') and label_for(p).endswith('bindings') and not (W/p).parent.joinpath(link.split('#')[0]).exists():
                link='../cute-cpp/'+link
            parts+=['',sentence,'',example+' ['+label+']('+link+')','']
        crs=[c for c in contracts if 'programming/'+c.page+'.md'==p and c in contracts_used]
        if crs:
            for c in crs:
                refs=select_refs(contracts_used[c],2)
                parts+=['',f'<a id="{c.slug}"></a>','',f'### {c.heading}','',c.answer,'',c.example+(' '+refs if refs else ''),'']
        if crs:
            parts+=operand_tables({c:qualifiers[c] for c in crs},bound)
        if p=='programming/cuda-cpp/launch-and-data-movement.md':parts+=device_article()
        # Reader guidance goes immediately after the page title. Original R13/R14 entry anchors remain stable.
        if parts:out=out[:1]+['']+parts+out[1:]
        out+=rendered_tables(p,tables[p])
        pageout[p]=out
    for p,ls in base.items():
        if p in MERGES:
            dest=MERGES[p]
            for l in ls:
                for a in idre.findall(l):
                    if (old:=p+'#'+a) not in bound:
                        assert old not in protected,(old,'protected')
                        bound[old]=('导航',dest+'#decide-types','同主题的客户端与上游选择合并到一个类型问题，原入口为导航','')
            continue
        exist=set(idre.findall('\n'.join(pageout[p])))
        for i,l in enumerate(ls):
            for a in idre.findall(l):
                k=p+'#'+a
                if k not in bound:
                    if a in exist:bound[k]=('正文',k,'既有具名答案或交叉入口','')
                    else:raise ValueError(('lost',k,i))
    from r17_b_edit import clean_page
    for p,out in pageout.items():
        pageout[p]=clean_page(p,out,base,bound,protected)
    for old,(role,dest,why,part) in list(bound.items()):
        visited={old}
        while dest in bound and dest!=old and bound[dest][1]!=dest:
            if dest in visited:raise ValueError(('redirect cycle',old,dest))
            visited.add(dest)
            _,dest,more,variant=bound[dest]
            if not part:part=variant
        bound[old]=(role,dest,why,part)
    for p,out in pageout.items():
        data='\n'.join(out)
        data=links.sub(lambda m:remap_link(m,p),data)
        data=re.sub(r'\n{3,}','\n\n',data).strip()+'\n'
        if p=='README.md':
            from r17_b_home import content
            data=content()
        redirects=D/'r17_a_stage_crosslink_updates.tsv'
        if redirects.exists():
            for change in tab(redirects):
                if change['page']==p:data=data.replace(change['old_url'],change['new_url'])
        (W/p).write_text(data)
    for p in MERGES:(W/p).unlink(missing_ok=True)
    write('anchor_map.tsv.gz','R16_primary role R17_primary decision visible_variant',((k,*v) for k,v in sorted(bound.items())))
    write('source_rows.tsv.gz','old_primary original_line original_row_sha256 old_scope exact_source_urls R17_role R17_primary reason visible_variant',((r.page+'#'+r.anchor,r.line+1,h(r.raw),r.bold or r.detail,' | '.join(source_only_links(r)),*bound[r.page+'#'+r.anchor]) for r in allrows))
    print('transformed',len(allrows),'original anchors',len(bound),Counter(v[0] for v in bound.values()),'new primaries',len({v[1] for v in bound.values() if v[1]}),flush=True)
if __name__=='__main__' and __import__('sys').argv[1:]==['publish']:run()
