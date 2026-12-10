from r16_b2_core import *
from r16_b2_sites import cpp,clean
from r16_b2_ptx import ranges,decode
from r16_b2_old2_review import device,cj
from r16_b2_old_review import spans
from r13_b_catalog import unpack
import ast
scope='programming/cute-cpp/layout-and-architecture-compatibility.md'
ptx='programming/ptx/operand-and-synchronization-contracts.md'
rt='programming/cuda-cpp/runtime-status-and-buffer-calls.md'
mean={
'size':'若对象是 CuTe IntTuple 或张量布局，计算所选 mode 的元素数；模板嵌套下标保留，结果为逻辑元素而非储存字节。',
'make_shape':'按给出的轴序组成 extent 元组；不进行拷贝或分配。','make_layout':'由 shape 与显式 stride 或所选紧凑约定构造映射；显式带两个已有 Layout 时组合其 mode。','make_tensor':'从给出的 iterator/engine 与 layout 构造张量对象；传指针的形式形成视图，显式 owning 类型要按存储构造另看。','make_tensor_like':'按被传 tensor 的形状、兼容布局和选定元素类型构造相应的线程局部张量。','make_fragment_like':'按所选 fragment 的访问次序/元素类型构造新 fragment，需下游操作写入值。','cosize':'读取布局映射的 codomain footprint；空隙可能令它大于逻辑 size。','tiled_divide':'按 tiler 将原 mode 分成 tile 内和剩余 tile 坐标，并按 tiled_divide 的 mode 次序布置。','flat_divide':'用 tiler 分解后以 flat_divide 规则展开 mode。','zipped_divide':'将所有 tile 内坐标与 tile 外索引各自分组。','local_tile':'把 tiler 应用于 tensor，并取所给坐标的局部视图，通配符保留对应 mode。','local_partition':'按线程布局和选定线程/投影取该线程的逻辑分片。','make_stride':'按原顺序构造步长；不同于原 tensor 的逻辑 shape。','coalesce':'合并能维持映射的相邻 mode，受给定 profile 和静态可整除性约束。','composition':'结果对 c 先施内映射再施外映射。','cp_async_wait':'等待调用线程已提交的 cp.async 组，模板 N 表示允许仍在飞的较新组数；跨线程共享还需对应同步。','tma_store_wait':'按给定 outstanding group 上限等待该发起者的 TMA store；不代替 G2S mbarrier。','make_tma_copy':'从 copy op、GMEM tensor、SMEM layout 与 CTA tile 构造 TMA copy 描述/atom；构造不等于传输已发起。','consumer_release':'消费者对指定阶段声明已完成读取，允许生产者按该阶段的协议重新获得空槽。','producer_tail':'排空本生产者 pipeline 的尾部；需要对应消费方归还/完成。','producer_acquire':'以状态/尝试 token 取得一个可写 stage；该 stage 的上一轮读者须已释放。','consumer_wait':'等待所选 stage 与 phase 的数据可供消费。','producer_commit':'按该 pipeline 特化提交生产者阶段；TMA 自动计字节的特化须与普通 arrival 区分。','partition_fragment_C':'按该 MMA 的 C 线程/值布局为 accumulator 分片构造 fragment。','partition_fragment_A':'按该 MMA 的 A 操作数约定构造线程 fragment。','partition_fragment_B':'按该 MMA 的 B 操作数约定构造线程 fragment。','make_identity_tensor':'从 shape 构造返回逻辑坐标的张量视图。适合用与数据完全相同的分片做边界谓词。','group_modes':'按模板所指定的起止 mode 合组，保留原访问顺序。',
'cudaGetErrorString':'将给定 cudaError_t 解释成人类可读的错误字符串，不轮询设备。','cudaGetLastError':'读取并清除调用宿主线程的 runtime last error；核异步执行错误还需同步点。','getCurrentCUDAStream':'取得所选设备或当前设备的 PyTorch 当前 CUDA stream；.stream() 可继续取底层句柄。','getCurrentDeviceProperties':'取得当前设备的属性对象，其字段由实际 device 决定。','getDefaultCUDAGenerator':'取得该设备的默认 CUDA 随机数生成器；种子/offset 的锁与保留由具体调用决定。'}
def leaf(s):return re.sub(r'<.*','',s).split('::')[-1].split('.')[-1]
def flat(s):return ' '.join(s.split())
def compact(s):return re.sub(r'\s+','',s)
def short_control(s):return s[:500]
def show(src,node):
    return flat(src[node.start_byte:node.end_byte].decode(errors='replace')) if node is not None else ''
def around(node,buf):
    last=node;extra=[];ret='';scope0=''
    for _ in range(17):
        par=last.parent
        if par is None:break
        if not ret and par.type in ('init_declarator','return_statement','assignment_expression','if_statement','for_statement','while_statement','binary_expression','field_expression','call_expression','type_descriptor','alias_declaration'):
            if par.type in ('if_statement','while_statement','for_statement'):r=par.child_by_field_name('condition')
            elif par.type=='call_expression':r=par.child_by_field_name('function')
            else:r=par
            if r is not None:ret=show(buf,r)
        if par.type=='if_statement':
            cond=par.child_by_field_name('condition');alt=par.child_by_field_name('alternative')
            if cond:extra.append(('否则 ' if alt and alt.start_byte<=node.start_byte<alt.end_byte else '')+show(buf,cond))
        if par.type=='function_definition':
            scope0=show(buf,par.child_by_field_name('declarator'));break
        last=par
    return ret[:420],short_control(' / '.join(reversed(extra))),scope0
def collect_cpp(raw,needed):
    buf=raw.encode();mask=clean(buf);mask=re.sub(rb'\b(?:__device__|__host__|__global__|__forceinline__|CUTLASS_HOST_DEVICE|CUTE_HOST_DEVICE)\b',lambda m:b' '*len(m[0]),mask)
    root=cpp.parse(mask).root_node;ii=defaultdict(list);stack=[root];ns=sorted(needed)
    while stack:
        n=stack.pop();lo=n.start_point[0]+1;hi=n.end_point[0]+1;j=bisect.bisect_left(ns,lo)
        if j>=len(ns) or ns[j]>hi:continue
        if n.type in ('alias_declaration','type_definition'):
            nm=show(buf,n.child_by_field_name('name') or n.child_by_field_name('declarator'))
            expr=show(buf,n.child_by_field_name('type'));wh=show(buf,n)
            if nm and expr and len(wh)<1100:
                for ln in ns[j:bisect.bisect_right(ns,hi)]:ii[ln,nm].append(('type',nm,expr,wh,*around(n,buf),lo,hi))
        if n.type=='call_expression':
            f=n.child_by_field_name('function');ar=n.child_by_field_name('arguments');term=show(buf,f);args=show(buf,ar)
            if f and ar:
                short=term.split('(')[0];nm=re.findall(r'\b([A-Za-z_]\w*)(?=\s*(?:<.*>)?$)',re.sub(r'\btemplate\s+','',short))
                candidates=[nm[0]] if nm else []
                t=re.match(r'^.*(?:[.:>]|^)\s*([A-Za-z_]\w*)\s*(?:<.*?>)?$',term)
                if t and t[1] not in candidates:candidates.append(t[1])
                for name in candidates:
                    if name not in mean:continue
                    for ln in ns[bisect.bisect_left(ns,f.start_point[0]+1):bisect.bisect_right(ns,f.end_point[0]+1)]:
                        ii[ln,name].append(('call',term,args,show(buf,n),*around(n,buf),lo,hi))
        stack.extend(reversed(n.named_children))
    return ii
def collect_python(raw):
    ii=defaultdict(list)
    try:root=ast.parse(raw)
    except SyntaxError:return ii
    nodes=list(ast.walk(root));par={v:n for n in nodes for v in ast.iter_child_nodes(n)}
    for v in nodes:
        if not hasattr(v,'lineno'):continue
        if isinstance(v,ast.Call):
            f=ast.unparse(v.func);nm=leaf(f);term=ast.unparse(v);targets={nm}
            if 'argparse' in f or f.endswith('add_argument'):targets|={'size'}
            for n in range(v.lineno,min(v.end_lineno,v.lineno+8)+1):
                for sym in targets:ii[n,sym].append(('pycall',f,', '.join([ast.unparse(z) for z in (*v.args,*v.keywords)]),term,ast.unparse(par[v])[:280] if isinstance(par.get(v),(ast.Assign,ast.Return,ast.Compare,ast.Assert)) else '','','',v.lineno,v.end_lineno))
        elif isinstance(v,(ast.Name,ast.Attribute,ast.Constant)) or isinstance(v,ast.arg):
            term=ast.unparse(v)
            if re.search('size',term,re.I) and len(term)<200:ii[v.lineno,'size'].append(('pytoken','size',term,term,'','','',v.lineno,v.end_lineno))
    return ii
def run():
    rem=list(records('r16_b2_a_R11_residual_keys.tsv.gz'));work=defaultdict(list)
    for r in rem:
        k=r['kind'];s=r['subject'];nm=leaf(s)
        if k in ('类型关联','PTX') or k in ('API','具名 API') and nm in mean:work[r['repo'],r['path'],r['blob']].append(r)
    forms=defaultdict(list);out=[];proof=[];missing=[]
    for (repo,p,bl),qs in work.items():
        ss=lines(repo,bl);raw='\n'.join(ss);py=p.endswith('.py');cc=Path(p).suffix.lower() in ('.hpp','.cuh','.cu','.h','.cc','.c','.cpp','.inl','.hh','.cxx');needed={i for q in qs for i in unpack(q['original_locations']) if 0<i<=len(ss)};ii=collect_python(raw) if py else collect_cpp(raw,needed) if cc else {};rv=qs[0]['revision']
        for q in qs:
            s=q['subject'];nm=leaf(s);k=q['kind'];req=list(unpack(q['original_locations']));found=[];mis=[]
            for ln in req:
                if not 0<ln<=len(ss):mis.append(ln);continue
                l=ss[ln-1];ev=[];items=ii.get((ln,nm),[]);pg=scope
                if k=='PTX':
                    pg=ptx;short=s;where='';desc='';lo=hi=ln;inp=flat(l);use='';ctl='';st='read'
                    if s not in l:mis.append(ln);continue
                    if re.match(r'\s*#\s*include',l) or s.lower().endswith(('.cuh','.hpp','.h','.py')):where='头或路径';desc='该串指 include/文件或模块名称；此处不发出同名前缀的 PTX 指令。';st='catalog'
                    elif cc:
                        _,starts,objects=ranges(repo,bl);j=bisect.bisect_right(starts,ln)-1;ob=objects[j] if j>=0 and ln<=objects[j][1] else None
                        if ob and s in ob[3]:
                            lo,hi,asm,code=ob;sp=re.search(re.escape(s)+r'[A-Za-z0-9_.:]*',code);short=sp[0] if sp else s;_,desc=decode(short,code);desc=desc or device.get(short.split('.')[0],'')
                            if desc:
                                where='C++ 内联指令';ab=re.search(re.escape(short)+r'\s+([^;]{0,350});',code);inp=flat(ab[0]) if ab else flat(code[:300]);use='C++ asm 的操作数约束与目的由原调用绑定。'
                        elif re.search(r'//|/\*|\*/|^\s*\*',l):where='作者注释';desc='该位置是注释对指令的描述，未建立当前发起者实际执行。';st='catalog'
                        elif re.search(r'["\']',l):where='文本常量';desc='指令名出现在固定字符串或输出内容，单凭文本不能作为发出此指令的依据。';st='catalog'
                    elif py or p.endswith(('.md','.rst','.txt','.json')):
                        where='文档/测试字符串';st='catalog';desc='源位置把拼法用作说明、测试输入、查找键或生成文本；需由实际汇编及调用链确认设备指令。'
                        if py and re.search(r'inline_asm|asm_string', '\n'.join(ss[max(0,ln-12):ln])):where='Python 生成的指令模板';_,y=decode(s,l);desc=(y+' 该出现属于 Python 生成模板。') if y else desc
                    if desc and where:ev.append((where,short,inp[:700],use,ctl,desc,st,lo,hi))
                elif k=='类型关联':
                    for typ,nm2,rhs,full,outer,co,owner,a,b in items:
                        if typ=='type':
                            alias='关联名 '+nm2+' 在这里等于 '+rhs
                            if nm2.startswith('AccessType') and 'AlignedArray' in rhs:alias+='。AlignedArray 的第一个槽是元素类型，第二个槽是每次访问的元素数，不能当成字节。'
                            elif nm2 in ('bf16','half') or 'bfloat16' in rhs:alias+='。这是数值类型的别名，尚无数据转换。'
                            else:alias+='。模板参数未实例化时保留其依赖表达式。'
                            ev.append(('C++ 关联类型',nm2,rhs,owner,co,alias,'read',a,b))
                    if not ev:
                        mm=re.search(r'\busing\s+'+re.escape(s)+r'\s*=\s*(.*?);',flat(' '.join(ss[ln-1:min(ln+8,len(ss))])))
                        if mm and len(mm[1])<600:ev.append(('C++ 关联类型',s,mm[1],'','','当前名字绑定到所列原类型或依赖选择，具体元素/布局按完整模板输入确定。','read',ln,min(ln+8,len(ss))))
                else:
                    pg=rt if nm.startswith('cuda') or nm.startswith('getCurrent') or nm=='getDefaultCUDAGenerator' else scope
                    exact=[j for j in items if j[0]=='call' or j[0]=='pycall' and leaf(j[1])==nm]
                    for ty,fn,ar,full,outer,co,owner,a,b in exact:
                        if ty=='pycall' and pg==scope and nm=='size':msg='Python 方法 size 根据对象返回长度/各维形状或指定维度；需要原接收者和实参判别，不能据名字转为 CuTe 布局的 size。'
                        elif nm=='size' and re.search(r'(?:\.|->)size\s*(?:<.*>)?$',fn):msg='该源调用接收对象的 size 方法；无显式 mode 的容器通常返回元素数，张量对象还需按其方法与实参解释。'
                        else:msg=mean[nm]
                        ev.append(('Python 调用' if ty=='pycall' else 'C++ 调用',fn,ar,outer,co,msg,'read',a,b))
                    if not ev and nm=='size' and py:
                        y=next((x for x in items if x[0]=='pycall' and x[1].endswith('add_argument') and 'size' in x[2]),None) or next((x for x in items if x[0]=='pytoken' and 'size' in x[2]),None)
                        if y:ev.append(('Python 标识或选项',y[1],y[2],y[4],y[5],'源中是名带 size 的 Python 字段、形参或命令行选项。该位置没有 CuTe size<I> 的运算合同。','catalog',y[-2],y[-1]))
                if not ev and k in ('API','具名 API') and nm in mean:
                    from r16_b2_client_fallback import extra
                    ev=extra(raw,ss,p,ln,s,nm,py)
                if not ev:mis.append(ln);continue
                for ty,word,ar,use,co,msg,st,a,b in ev:
                    key=(pg,ty,word,ar,use,co,msg);tag='client-r11-'+hash_text(repr(key))[:13];dest=pg+'#'+tag;forms[key].append((repo,rv,p,bl,a,b));found.append((ln,st,dest));proof.append((q['table'],q['physical'],ln,repo,rv,p,bl,a,b,ty,word,ar,use,co,msg,st,dest))
            if req and not mis and set(req)=={x[0] for x in found}:
                out.append((q['table'],q['physical'],'read' if all(z[1]=='read' for z in found) else 'catalog',' | '.join(dict.fromkeys(x[2] for x in found)),'逐个固定物理来源核对真实语法、输入、所属作用域与不同操作角色；所有原位置均已对应。'))
            else:missing.append((q['table'],q['physical'],k,s,p,','.join(map(str,mis))))
    pages=defaultdict(lambda:defaultdict(list))
    for key,arr in forms.items():
        pg,ty,nm,ar,us,co,msg=key;tag='client-r11-'+hash_text(repr(key))[:13];rp,rv,p,bl,a,b=arr[0];uri=url(rp,rv,p,a,b).replace('git@github.com:','https://github.com/').replace('//blob/','/blob/').replace('.md#','.md?plain=1#')
        pages[pg][ty,leaf(nm) or nm,msg].append('| <a id="'+tag+'"></a>'+cj(nm)+' '+cj(ar)+' | '+(cj(us) if us else '见原调用所在位置')+('；'+cj(co) if co else '')+' | [原位]('+uri+') |')
    for pg,groups in pages.items():
        chunks=['### 同名接口在调用方到底使用了哪个输入、mode 或类型？']
        for (ty,nm,msg),ls in sorted(groups.items()):chunks+=['<details>\n<summary>'+html.escape(ty+' · '+nm)+'</summary>\n',msg,'| 操作与有序参数 | 消费位置和分支 | 来源 |\n|---|---|---|\n'+'\n'.join(ls),'</details>']
        patch(pg,[('client-r11-concrete-calls','\n\n'.join(chunks))])
    dump('r16_b2_R11_client_interfaces.tsv.gz','table physical status primary reason',out);dump('r16_b2_client_r11_proofs.tsv.gz','table physical selector_line repo revision path blob first last role subject inputs consumer conditions semantics status primary',proof);dump('r16_b2_client_r11_exceptions.tsv.gz','table physical kind subject path unresolved_lines',missing);print(len(out),len(missing),len(proof),len(forms))
if __name__=='__main__':run()
