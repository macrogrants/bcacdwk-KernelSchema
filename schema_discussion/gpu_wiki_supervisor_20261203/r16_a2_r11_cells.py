"""Answer independent R11 source questions by exact syntax at every declared source interval.
Preserve source-only type spellings/host helpers separately from operative calls, filters and results.
"""
import sqlite3,ast,html
from collections import defaultdict,Counter
from r16_a2_core import *
from r16_a2_db import DB
from r16_a2_r11_source import RDB
from r16_a2_r11_match import numbers,norm
from r16_a2_footprints import Visitor
from r16_a2_python_guards import gate_context,code,flat
from r16_b2_sites import cpp,clean
from r16_b2_compact_bindings import trienode
def obj_name(node,buf):return ' '.join(buf[node.start_byte:node.end_byte].decode(errors='replace').split())
def classify(s,path):
    name=s.lower();base=path.lower()
    if re.search(r'nccl|nixl|nvml|comm|rank|allgather|allreduce',name) or '/nccl/' in base:return '通信对象、插件与进程','programming/cuda-cpp/launch-and-data-movement.md'
    if re.search(r'(cute[.:]|cutlass|make_(?:shape|tensor|layout|stride|tile|coord)|partition_|tile_to_shape|local_tile|zipped_divide|^size$|^rank$|tmem|tma_|wgmma|gemm|mma_atom)',name):return '张量、tile 与操作数','programming/cute-cpp/layout-and-pipelines.md' if not path.endswith('.py') else 'programming/cute-dsl/layout-and-pipelines.md'
    if re.search(r'cuda|stream|event|device|sync|memcpy|nvrtc|cublas|cudnn|hip',name):return '设备、stream 与宿主接口','programming/cuda-cpp/launch-and-data-movement.md'
    if re.search(r'dtype|quant|fp[48]|scale|float|int[48]|weight|pack',name):return 'dtype 与量化字段','programming/cuda-cpp/grouped-and-quantized-gemm.md'
    if re.search(r'softmax|attention|decode|prefill|cache|head_dim',name):return '注意力与缓存','programming/cuda-cpp/attention-and-gemm-dispatch.md'
    return '输入条件、验证与结果','programming/cuda-cpp/stream-event-and-validation.md'
def sql_():
    c=sqlite3.connect(RDB);c.row_factory=sqlite3.Row;return c
def is_admin(path):
    return re.search(r'(^|/)(?:anonymize|generate_(?:docs|readme)|audit_(?:anti_strategy|archive)|backfill_operator_family|build_kernel_records|test_query_hardware)\.py$',path)
def relation_purpose(s,mode):
    if 'assert' in mode or 'require' in mode:return '在该旧源分支应用这一必要谓词，测试断言不是设备已运行的证据。'
    if mode=='return':return '读原函数实际返回的值与当前分支，分别标明是结果/状态、工作区还是符号信息。'
    if mode=='binding':return '该源码位置给出的是静态关联/局部赋型；向外提供的运行值仍由对应调用决定。'
    if mode=='declaration':return '此处只有接口/类型声明；签名列出关联对象，不证明一次运行或调用成功。'
    if mode=='fixture':return '参数由该具名测试实际消费；输入元组内各轴绑定在一起。'
    if re.search('same|close|equal|approx|assert',s,re.I):return '原断言涉及的实际值、参考值、误差与作用域在调用本身给出，未推出该设备已通过。'
    if re.search('stream|event|synchronize',s,re.I):return '该调用操作或观察指定的 stream、事件/设备，分配、提交、等待和计时边界不能互换。'
    if re.search('size|shape|stride|layout|coord|tensor',s,re.I):return '输入轴、stride、坐标或类型以实参所指的对象为准；shape/布局视图不是实际设备字节数。'
    return '保留作用域中的原传入值及其使用者；该处只确定源码请求，运行时选择或测量另需证据。'
def flatten(x):return re.sub(r'\s+','',x).replace('::','.')
def root_target(n,vis):
    st=vis.until(n,lambda t:isinstance(t,ast.stmt))
    if isinstance(st,ast.Assign):return ','.join(flat(x) for x in st.targets)
    if isinstance(st,ast.AnnAssign):return flat(st.target)
    if isinstance(st,ast.Return):return '返回给调用方'
    if isinstance(st,ast.Assert):return '进入原断言'
    if isinstance(st,ast.If):return '决定真/假分支'
    if isinstance(st,ast.For):return '确定循环迭代域'
    return ''
def main():
    db=sql_();past={ (r['table'],r['physical']):r for f in ['r16_a2_R11_json.tsv.gz','r16_a2_R11_direct_native.tsv.gz'] for r in rows(f)};receipt=[];evidence=[];ds=defaultdict(list)
    for sr in db.execute('select * from sources'):
        repo,p,v,bl=sr['repo'],sr['path'],sr['v'],sr['blob'];raw=sr['raw'];ss=raw.splitlines()
        items=[r for r in db.execute('select * from q where repo=? and path=?',(repo,p)) if (r['t'],str(r['p'])) not in past]
        if not items:continue
        ext=Path(p).suffix.lower();py=ext=='.py';cc=ext in ('.cu','.cuh','.cc','.cpp','.hpp','.h','.c','.inl','.inc','.cxx','.hh')
        if not py and not cc:continue
        indexes=defaultdict(list)
        if py:
            try:tree=ast.parse(raw)
            except SyntaxError:continue
            vi=Visitor();vi.visit(tree)
            for n in ast.walk(tree):
                mode='';nm='';statement='';lo=getattr(n,'lineno',0);hi=getattr(n,'end_lineno',lo)
                if isinstance(n,ast.Call):nm=flat(n.func);mode='call';statement=flat(n)
                elif isinstance(n,ast.Assert):nm=flat(n.test);mode='assert';statement=nm
                elif isinstance(n,(ast.Assign,ast.AnnAssign)):
                    nm=(', '.join(flat(a) for a in n.targets) if isinstance(n,ast.Assign) else flat(n.target));mode='binding';statement=flat(n)
                elif isinstance(n,ast.If):nm=flat(n.test);mode='require';statement=nm;hi=n.body[0].lineno-1 if n.body else lo;hi=max(hi,lo)
                elif isinstance(n,ast.Return) and n.value is not None:nm=flat(n.value);mode='return';statement=nm
                else:continue
                if len(statement)>670 or len(nm)>410 or hi-lo>22:continue
                fn='.'.join(x.name for x in vi.scopes.get(n,())) or '<module>';cg=' ∧ '.join(gate_context(n,vi));consume=root_target(n,vi)
                if len(cg)>600:continue
                if mode=='call' and nm=='pytest.mark.parametrize':
                    if len(n.args)<2 or not isinstance(n.args[0],ast.Constant):continue
                    # Visitors see decorators in their original FunctionDef scope; check the named args are consumed in that function body.
                    f=next((u for u in reversed(vi.scopes[n]) if isinstance(u,ast.FunctionDef)),None)
                    if f is None:continue
                    names=[q.strip() for q in str(n.args[0].value).split(',')];read={q.id for q in ast.walk(f) if isinstance(q,ast.Name) and isinstance(q.ctx,ast.Load) and q.lineno>=f.lineno}
                    if not set(names)<=read:continue
                    mode='fixture';consume=f.name
                for number in range(lo,hi+1):indexes[number].append((nm,mode,statement,fn,cg,consume,lo,hi))
        else:
            rawb=raw.encode();canonical=clean(rawb);normalized=re.sub(rb'\b(?:__device__|__host__|__global__|__forceinline__|CUTLASS_HOST_DEVICE|CUTE_HOST_DEVICE)\b',lambda m:b' '*len(m[0]),canonical);root=cpp.parse(normalized).root_node;stack=[(root,(),())]
            while stack:
                n,scope,control=stack.pop();tp=n.type;ns=scope;co=control;nm='';expr='';mode='';out=''
                if tp in ('namespace_definition','class_specifier','struct_specifier'):
                    tag0=n.child_by_field_name('name')
                    if tag0:ns=scope+(obj_name(tag0,canonical),)
                if tp=='function_definition':
                    dec=n.child_by_field_name('declarator')
                    if dec:ns=scope+(obj_name(dec,canonical).split('(')[0][-95:],)
                if tp in ('if_statement','if_constexpr_statement','while_statement','for_statement'):
                    ck=n.child_by_field_name('condition')
                    if ck:co=control+(obj_name(ck,canonical),)
                if tp=='call_expression':
                    fn=n.child_by_field_name('function')
                    if fn:nm=obj_name(fn,canonical);expr=obj_name(n,canonical);mode='call'
                    parent=n.parent
                    if parent:
                        if parent.type=='return_statement':out='返回给调用者'
                        if parent.type in ('init_declarator','assignment_expression'):
                            q=parent.child_by_field_name('declarator') or parent.child_by_field_name('left')
                            if q:out=obj_name(q,canonical)
                elif tp in ('alias_declaration','type_definition','static_assert_declaration','return_statement'):
                    expr=obj_name(n,canonical);mode='binding' if tp in ('alias_declaration','type_definition') else 'assert' if tp=='static_assert_declaration' else 'return'
                    nm=expr.removeprefix('return ').removesuffix(';').strip()
                elif tp in ('type_identifier','primitive_type') and obj_name(n,canonical) in ('ncclResult_t','Tensor','TensorView','cudaStream_t','CUstream','cudaError_t','cublasStatus_t'):
                    nm=obj_name(n,canonical);parent=n.parent;up=0
                    while parent and parent.type not in ('declaration','parameter_declaration','function_definition','type_definition','field_declaration','alias_declaration') and up<6:parent=parent.parent;up+=1
                    if parent:
                        if parent.type=='function_definition':
                            decl=parent.child_by_field_name('declarator');expr=nm+' '+obj_name(decl,canonical) if decl else nm;out='函数返回类型'
                        else:expr=obj_name(parent,canonical);out='该位置的对象声明'
                        mode='declaration'
                stack.extend((ch,ns,co) for ch in reversed(n.named_children))
                if not mode or not nm or not expr or len(expr)>700 or len(nm)>420 or n.has_error:continue
                lo,hi=n.start_point[0]+1,n.end_point[0]+1;controltext=' ∧ '.join(control)
                if hi-lo>20 or len(controltext)>650:continue
                for number in range(lo,hi+1):indexes[number].append((nm,mode,expr,'::'.join(scope) or '<file>',controltext,out,lo,hi))
        for r in items:
            k=r['kind'];sub=r['subject'];ns=numbers(r['locs']);found=[]
            if not ns:continue
            eligible={'API','具名 API','实参合同','运行前提','编译门禁','条件编译','绑定','类型关联','返回对象合同'}
            if k not in eligible:continue
            want=flatten(sub);parts=want.split('.')
            for ln in ns:
                success=[]
                for item in indexes[ln]:
                    nm,mode,ex,own,guard,use,lo,hi=item;sn=flatten(nm);ef=flatten(ex)
                    if k in ('API','具名 API','实参合同'):
                        allowed=mode in ('call','fixture') or mode=='declaration' and k!='实参合同'
                        # Retain the receiver in the indexed expression even when the original question asks for the leaf spelling.
                        good=allowed and (sn==want or len(parts)==1 and re.split(r'[.>]+',sn)[-1]==want)
                    elif k in ('运行前提','编译门禁','条件编译'):
                        good=mode in ('assert','require') and (sn==want or ef==want or ef=='static_assert('+want+');')
                    else:good=mode in ('binding','return') and want in {sn,ef,ef.rstrip(';'),ef.partition('=')[0]} 
                    if good:success.append(item)
                if not success:break
                found.extend(success)
            else:
                if not found:continue
                found=list(dict.fromkeys(found));dt=classify(sub,p);area,pg=dt
                if re.search(r'^pytest\.mark\.|^self\.assert',sub):pg='programming/cuda-cpp/stream-event-and-validation.md';area='基准/测试用例'
                categories={f[1] for f in found}
                if is_admin(p) and all((len(f[2])<=250 for f in found)):
                    state='catalog';ad='';why='固定管理脚本的元数据/脱敏/迁移路径操作，完整源范围与目标对象已解析，无独立 GPU 运算、目标资源或采集结果。'
                elif categories=={'declaration'} and sub in ('ncclResult_t','cudaError_t','Tensor','TensorView','cudaStream_t','CUstream','cublasStatus_t'):
                    state='catalog';ad='';why='此具名 API 投影在全部原位置的实际作用都是返回类型/参数对象声明。未据此推具体返回码、单位、异步状态或设备能力。'
                else:
                    state='catalog' if categories<=set(('fixture','declaration')) else 'read';key=pg,area,sub,tuple(sorted((f[0],f[1],f[2],f[4],f[5]) for f in found));tag='r11-native-'+digest(repr(key))[:13];ad=pg+'#'+tag;why='全部原行均匹配这一被调用对象/结果/谓词和真实声明/调用范围，独立收录本层可判的行为。'
                    ds[pg,area,sub].append((key,tag,found,repo,v,p,bl))
                receipt.append((r['t'],r['p'],state,ad,why))
                evidence.append((r['t'],r['p'],repo,v,p,bl,sub,r['locs'],json.dumps(found,ensure_ascii=False),state,ad))
    docs=defaultdict(lambda:defaultdict(list))
    for (pg,area,sub),entries in sorted(ds.items(),key=lambda x:repr(x[0])):
        seen=set();body=[]
        for key,anc,ls,rp,v,p,bl in entries:
            if anc in seen:continue
            seen.add(anc);sample=ls[0];mode=sample[1];ins='；'.join(dict.fromkeys(f[2] for f in ls));out='；'.join(dict.fromkeys((f[4]+' → ' if f[4] else '')+(f[5] or f[3]) for f in ls));a=min(f[6] for f in ls);b=max(f[7] for f in ls)
            body.append('| <a id="'+anc+'"></a>'+code(ins)+' | '+code(out)+' | '+relation_purpose(sub,mode)+' | ['+Path(p).name+' L'+str(a)+']('+ref(rp,v,p,a,b)+') |')
        docs[pg][area].extend(body)
    for pg,by in docs.items():
        text='先区分函数实际调用、返回对象、控制判断、类型声明以及测试的输入轴。原件同一个名字可以是不同类的成员，取其完整 receiver、调用者和守卫。多处出现的原题只有全部源位置均已匹配才在这里结算；静态输入不等于运行态选择或已测吞吐。'
        for k,ls in sorted(by.items()):text+='\n\n<details>\n<summary>'+k+' · '+str(len(ls))+' 个具体原义</summary>\n\n| 原输入/表达式 | 分支与实际结果去向 | 怎么解读 | 定版证据 |\n|---|---|---|---|\n'+'\n'.join(ls)+'\n\n</details>'
        wiki_section(pg,'r11-native-source-contracts','如何把源码里出现的接口名追到完整输入、谓词和返回对象？',text)
    save('r16_a2_R11_syntax.tsv.gz','table physical status primary reason',receipt)
    save('r16_a2_R11_syntax_evidence.tsv.gz','table physical parent revision path blob subject source_intervals exact_syntax status primary',evidence)
    print(len(receipt),'independent R11 direct syntax',Counter(x[2] for x in receipt))
if __name__=='__main__':main()
