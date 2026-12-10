"""Resolve full old frontend and test operations using the original producer's expression fingerprint."""
import ast,html,sqlite3
from r16_a2_core import *
from r16_a2_db import DB
from r16_a2_footprints import Visitor
from r16_a2_python_guards import gate_context,code,flat
from r03_b_source import shortexpr
from r16_a2_dsl_graph import NAMES,meaningful
from r16_a2_reference_cases import classify,DOCS
def encode(n):return shortexpr(ast.unparse(n))
def fingerprint(n):return encode(n.func)+'；'+shortexpr(', '.join([encode(x) for x in n.args]+[str(k.arg)+'='+encode(k.value) for k in n.keywords]))
def semantic(n):
    f=flat(n.func);k=f.split('.')[-1]
    if k in ('size','shape_div','E','flat_product','append_ones','prepend_ones','filter','is_static','_pack_shape'):
        return 'layout','沿源 shape 与传入的 mode/axis 构造或查询逻辑坐标、元素数和指示基。原参数次序和所选 mode 决定输出，用作分片/循环界时保留该层级。'
    if k in ('make_fragment','full_like','sym_int','struct','size_in_bytes','alloc_smem','get_dyn_smem','get_dyn_smem_size','Float32','Float16','Int64','to','fill','GPUArch','KeepPTX','PtxasOptions','CopyAtom','FastDivmodDivisor') or 'cute.runtime.' in f or 'cute.compile' in f:
        if k=='make_fragment':return 'storage','该项目的旧版调用用 shape/layout 和元素类型建立局部 fragment；实际赋初值、加载与消费沿同一函数。不同版本的 fragment 接口名及可接受的 layout 单验。'
        if k=='sym_int':return 'storage','编译签名用符号整数表示动态尺寸；divisibility 等参数是编译约束。此处没有据此完成一次动态输入验收。'
        return 'storage','按本行实参区分类型、编译选项、运行模块、存储或赋值；绑定的 dtype、维度、stride 与实际消费在同一源函数核对。'
    if re.search(r'cluster_(arrive|wait)|pipeline|warpgroup\.(fence|commit_group|wait_group)|tcgen05.commit|relinquish_tmem',f):
        if k in ('consumer_wait','producer_acquire','producer_try_acquire','producer_get_barrier'):return 'pipeline','该 receiver 所属管线及 phase/index 决定所等的缓冲槽。producer 请求空槽，consumer 等完整槽，try 结果/返回的 barrier 各自沿调用方处理。'
        if 'cluster_' in f:return 'pipeline','arrive/arrive_relaxed 向 cluster 的本阶段登记到达；wait 等待相应阶段。调用者仍须保证相同 cluster 和参与协议，relaxed 到达本身不能替代内存可见性操作。'
        if 'warpgroup.' in f:return 'pipeline','warpgroup fence 对寄存器操作数排序，commit_group 对在途异步 MMA 分组，wait_group 由所给未完成组数控制；各作用点在原函数内分开判断。'
        return 'pipeline','按给定 group、stage、barrier 指针与实际参与者构造或使用协议；初始化到达/等待、获取 barrier、UMMA commit 与释放分配许可各有各的消费位置。'
    if re.search(r'Tmem|tmem|LdMatrix|StMatrix|LdRed|tensormap|tma_desc|copy_atom_call|get_slice|Cp4x|make_s2t_copy|get_s2t_|TensorTile|copy_C_atom',f):
        if k.startswith(('LdMatrix','StMatrix')):return 'copy','warp 级矩阵装载/存储 atom 的 transpose、矩阵数和形状直接影响 shared 与各 lane 的寄存器映射。构造之后要沿 TiledCopy 与完整 copy 才知道实际源、目与宽度。'
        if k=='find_tmem_tensor_col_offset':return 'copy','在现有 TMEM tensor 布局上求下一逻辑列的偏移。结果按列组织，指针实际定位及后续 fragment 的分配边界依调用者；不能直接当字节数。'
        return 'copy','逐项核实际 atom、描述符/地址和分片。TMEM 分配、查询列容量、取指针、构造 S2T 或按 lane 绑定 slice 是不同阶段，不能从构造本身推一次传输已完成。'
    if re.search(r'math\.|\.(?:exp2?|log2?|rsqrt|sqrt|fmax|mul_wide|prmt|popc|mul_packed_f32x2)$',f):return 'math','按实际输入类型和实参选运算；自然对数/指数与以 2 为底的路径、fastmath 和 packed f32x2 的宽度各自保留。结果是否再做缩放、归一化或回写由该函数的真实表达式决定。'
    if re.search(r'\.(?:vote_\w+|warp_redux_sync|map_dsmem_ptr|block_in_cluster_idx|block_dim|clc_response|issue_clc_query)$',f):return 'warp','投票/归约的活跃掩码与输出、cluster rank/地址或 CLC query/response 分别在当前调用点解释，局部 lane 结果不扩大为 grid 级完成。'
    if re.search(r'\.(?:load|store|red|atomic_add|inline_ptx|mma_atom_call|SM103Mma\w+|convert)$',f):return 'mma' if 'Mma' in k or 'mma' in k else 'copy','按实际读取、写入、转换、原子更新或 MMA 的操作数与结果去向核对；参与宽度、存储空间和语义受本版本的 atom/指令约束。'
    a=meaningful(f)
    return a or ('storage','此版本的入口和原操作数、静态编译条件与真实上层消费见本行。')
def short_stmt(st):
    if isinstance(st,(ast.If,ast.While)):return '条件 '+flat(st.test)
    if isinstance(st,ast.For):return flat(st.target)+' in '+flat(st.iter)
    if isinstance(st,(ast.FunctionDef,ast.AsyncFunctionDef)):return '修饰 '+st.name
    return flat(st)
def disposition(n,v,tree):
    fs=v.scopes[n];own='.'.join(f.name for f in fs) or '<module>';fn=next((x for x in reversed(fs) if isinstance(x,(ast.FunctionDef,ast.AsyncFunctionDef,ast.ClassDef))),tree)
    st=v.until(n,lambda x:isinstance(x,ast.stmt));out=''
    par=v.parents.get(n)
    if isinstance(par,ast.Call):out='传给 '+flat(par.func)
    elif isinstance(par,ast.Attribute):out='取成员 '+par.attr
    elif isinstance(st,(ast.Assign,ast.AnnAssign)):
        targets=st.targets if isinstance(st,ast.Assign) else [st.target];out='写入 '+', '.join(flat(x) for x in targets)
        if len(targets)==1 and isinstance(targets[0],ast.Name):
            name=targets[0].id
            uses=sorted((z for z in ast.walk(fn) if isinstance(z,ast.Name) and z.id==name and z.lineno>st.end_lineno and v.scopes.get(z)==fs),key=lambda z:(z.lineno,z.col_offset))
            if uses and isinstance(uses[0].ctx,ast.Load):
                consume=v.until(uses[0],lambda x:isinstance(x,(ast.Call,ast.stmt)));out+='；后续 L'+str(uses[0].lineno)+' '+(flat(consume.func) if isinstance(consume,ast.Call) else ('返回' if isinstance(consume,ast.Return) else type(consume).__name__))
    elif isinstance(st,ast.Return):out='由 '+own+' 返回'
    elif isinstance(st,ast.If):out='决定 '+flat(st.test)
    elif isinstance(st,ast.Assert):out='进入断言'
    elif isinstance(st,(ast.FunctionDef,ast.AsyncFunctionDef)):out='修饰 '+st.name
    else:out=type(st).__name__ if st else '模块'
    return own,' ∧ '.join(gate_context(n,v)),out
def run():
    files=['r16_a2_h1_open.tsv.gz','r16_a2_tail_python_members.tsv.gz'];ids={int(r['member']) for n in files if (D/n).exists() for r in rows(n)}-{int(r['member']) for r in rows('r16_a2_native_B_help.tsv.gz')}
    db=sqlite3.connect(DB);db.row_factory=sqlite3.Row
    wanted=('CuTe DSL operation','Python boolean gate','Python rejection','reference check','测试参数或设备查询','具名枚举的声明值','Python 工具/测试调用')
    bins=defaultdict(list)
    for r in db.execute('select h.* from h where path like "%.py"'):
        if r['i'] in ids and r['kind'] in wanted:bins[r['repo'],r['path'],r['blob']].append(r)
    ds=defaultdict(lambda:defaultdict(dict));proof=[];members=[]
    for (repo,p,bl),rs in bins.items():
        rev=rs[0]['revision'];blob,ls=original(repo,rev,p);assert blob==bl;raw='\n'.join(ls)
        try:tr=ast.parse(raw)
        except SyntaxError:continue
        v=Visitor();v.visit(tr);idx=defaultdict(list)
        for n in ast.walk(tr):
            if hasattr(n,'lineno'):idx[n.lineno].append(n)
        for r in rs:
            kind=r['kind'];lo,hi=int(r['lo']),int(r['hi'] or r['lo']);ns=[];hint=r['phrase'];dest,key,why='','',''
            if kind=='CuTe DSL operation':
                ns=[n for n in v.calls[lo] if n.end_lineno==hi and fingerprint(n)==hint]
                if not ns:continue
                cat,why=semantic(ns[0]);dest='programming/cute-dsl/'+NAMES[cat][0]+'.md';key=flat(ns[0].func).rsplit('.',1)[-1]
            elif kind in ('Python boolean gate','Python rejection'):
                ns=[n for n in idx[lo] if n.end_lineno==hi and (isinstance(n,ast.Raise) if kind=='Python rejection' else isinstance(n,ast.Return) and isinstance(n.value,ast.Constant) and str(n.value.value)==hint.replace('返回 ',''))]
                if not ns:continue
                why='依原函数和嵌套条件返回此布尔值或抛出本异常。布尔值的意义取决于调用者将它用作允许、跳过、匹配还是报错。';key=kind;dest='programming/cute-dsl/python-dispatch-and-rejection-conditions.md'
            elif kind in ('reference check','测试参数或设备查询','Python 工具/测试调用'):
                ns=[n for n in v.calls[lo] if n.end_lineno==hi and ((flat(n.func) in hint or flat(n.func).rsplit('.',1)[-1] in hint) or ('parametrize' in flat(n.func) and 'parametrize' in hint))]
                if not ns:continue
                key=flat(ns[0].func);dest=DOCS[classify(p)][0];why='核实际候选、参考和误差参数或被测试函数消费的输入轴。装饰器注册的是独立/成组参数，运行通过仍需对应该输入的结果。'
            elif kind=='具名枚举的声明值':
                ns=[n for n in idx[lo] if isinstance(n,(ast.Assign,ast.AnnAssign)) and n.end_lineno==hi];key='enum';dest='programming/cute-dsl/python-generation-inputs.md';why='成员由此枚举的真实声明及顺序赋值。auto() 的解释依本枚举和 Python 版本，不能用别类同名成员的整数代换。'
                if not ns:continue
            xs=[]
            for n in ns:
                who,guard,out=disposition(n,v,tr);fn=v.scopes[n][-1] if v.scopes[n] else tr
                # Include earlier terminating guards for final fallback returns.
                before=[]
                if isinstance(n,(ast.Raise,ast.Return)):
                    child=n
                    while child in v.parents:
                        par=v.parents[child]
                        for body in (getattr(par,'body',[]),getattr(par,'orelse',[])):
                            if not isinstance(body,list) or child not in body:continue
                            for q in body[:body.index(child)]:
                                if isinstance(q,ast.If) and q.body and isinstance(q.body[-1],(ast.Return,ast.Raise)):before.append('前支 '+flat(q.test)+' → '+flat(q.body[-1]))
                        if isinstance(par,ast.FunctionDef):break
                        child=par
                ov=short_stmt(n) if isinstance(n,ast.stmt) else flat(n)
                xs.append((who,guard,out,ov,'；'.join(before),getattr(fn,'lineno',1),getattr(fn,'end_lineno',len(ls)),digest('\n'.join(ls[getattr(fn,'lineno',1)-1:getattr(fn,'end_lineno',len(ls))]))))
            ident='scoped-python-'+digest(repr((dest,key,kind,[(a,b,c,d,e) for a,b,c,d,e,*_ in xs])))[:15];ad=dest+'#'+ident
            lines=[];loc=ref(repo,rev,p,lo,hi)
            for who,guard,out,expr,prev,_,__,___ in xs:lines.append((expr,guard,prev,out,who))
            if ident not in ds[dest][key]:
                ds[dest][key][ident]='| <a id="'+ident+'"></a>'+'<br>'.join(code(x[0]) for x in lines)+' | '+'<br>'.join(code('；'.join(q for q in (x[1],x[2]) if q) or '函数入口') for x in lines)+' | '+'<br>'.join(code(x[3]) for x in lines)+' | ['+html.escape(who)+']('+loc+') |'
            proof.append((r['i'],dest+'#'+ident,hint,repo,rev,p,bl,lo,hi,digest('\n'.join(ls[lo-1:hi])),json.dumps(xs,ensure_ascii=False)));members.append((r['i'],READ,ad,why))
    for pg,gs in ds.items():
        body='下列各行用当前项目的修订区分原调用、静态条件及结果。嵌套函数/同一行多个表达式经实参区分，编译参数与硬件实跑分开。'
        for k,it in sorted(gs.items()):
            reason=next(x[3] for x in members if x[2]==pg+'#'+next(iter(it)))
            body+='\n\n<details>\n<summary>'+html.escape(k)+'</summary>\n\n'+reason+'\n\n| 完整表达式 | 生效条件及更早的拒绝 | 结果去向 | 原函数 |\n|---|---|---|---|\n'+'\n'.join(it.values())+'\n\n</details>'
        wiki_section(pg,'older-python-source-choices','固定前端版本在这里接收什么、返回给谁？',body)
    save('r16_a2_tail_python_members.tsv.gz','member status primary reason',members);save('r16_a2_tail_python_proof.tsv.gz','member primary original_hint repo revision path blob lo hi source_sha256 actual_expressions_and_consumers',proof);print(Counter(r['kind'] for rs in bins.values() for r in rs),len(proof))
if __name__=='__main__':run()
