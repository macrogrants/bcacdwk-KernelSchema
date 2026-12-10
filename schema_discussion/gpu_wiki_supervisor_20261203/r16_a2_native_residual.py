import sqlite3,ast,html
from r16_a2_core import *
from r16_a2_db import DB
from r16_b2_sites import cpp,perline_guard
from r03_b_residual import compact
from r03_b_behaviour import encode
from r16_a2_python_guards import code
from r16_a2_cpp_symbols import SDB
def val(n):return n.text.decode(errors='replace') if n else ''
def one(n):return ' '.join(val(n).split())
why={
'C++ 调用的实参':'此处以完整 receiver 及有序实参向被调函数交付对象。外层表达式显示它是输入、赋值、返回值还是无返回动作；相邻相同函数名不能代替同一调用。',
'模板选取/显式参数':'此作用域给该模板提供精确的类型/shape 槽和常量；能否选到特化由版本、完整实参和编译条件决定。',
'预处理分支生效的宏':'仅在该预处理条件及包含路径下引入所列替换。宏的已有定义、禁用与 fallback 会改变实际展开。',
'API 参数声明':'入口声明中的实际参数顺序与类型决定传参接口；workspace、indptr、plan、stream 或 optional 的存在性各自独立。单靠声明不能判请求已执行。',
'PTX spelling':'保留内联汇编指令、约束、同一 C++ 包装和守卫。acquire/release、scope、数据宽度与地址空间必须同时一致；仅出现的字符串和省略的宏片段须回下一层封装。',
'CUDA timing':'clock64 读本 SM 周期计数，差值表示该区间的设备周期，换算时核时钟状态；event/stream 的完成和同步取决于该处实际 API。',
'CUDA operation':'warp shuffle 按 mask、源 lane 或 delta 和可选 width 交换寄存器值。同 warp 对结果的下一步归约与 CTA/设备同步分开。',
'测试/运行检验片段':'此宏的检查谓词与输入参数完整展开才决定拒绝条件。TORCH_CHECK 对 optional tensor 或形状的条件须保留原短路次序。',
'目标或版本门禁':'读原预处理比较符，__CUDA_ARCH__ 的数值是设备编译目标。分支内实际 trap/后备/支持路径与宿主真实设备不同。',
'compile assertion':'按同一构建特化的 helper 判断元素类型/对齐。sizeof_bits、模板 alignment 与 TMA 要求的字节数同单位后再作整除；未实例化处的断言并未执行。',
'CuTe partition/copy':'区分包装的声明与内部 forwarding call。warpgroup_arrive 和发起 MMA 的正式作用域要按后续 commit/wait 判；TMA atom 的建立与加载完成分开。',
'具名枚举的声明值':'该 NamedBarrier 枚举的名称按原类的 enum.auto() 顺序分配。它供调用者指定 barrier ID，各偏特化/枚举类的同名项不能互换。'}
def run():
    name='r16_a2_native_residual_members.tsv.gz';ids={int(r['member']) for f in ('r16_a2_h1_open.tsv.gz',name) if (D/f).exists() for r in rows(f)}-{int(r['member']) for r in rows('r16_a2_native_B_help.tsv.gz')}
    db=sqlite3.connect(DB);db.row_factory=sqlite3.Row;sym=sqlite3.connect(SDB);sym.row_factory=sqlite3.Row
    groups=defaultdict(list);pub=defaultdict(lambda:defaultdict(dict));proof=[];result=[]
    for r in db.execute('select h.*,s.before,s.control,s.lexical_guard from h left join sites s using(i)'):
        if r['i'] in ids and r['kind'] in why:groups[r['repo'],r['path'],r['blob']].append(r)
    for (rp,p,blob),rs in groups.items():
        rev=rs[0]['revision'];bl,ls=original(rp,rev,p);assert bl==blob
        data='\n'.join(ls).encode();tr=cpp.parse(data);stack=[tr.root_node];idx=defaultdict(list)
        while stack:
            n=stack.pop();idx[n.start_point.row+1].append(n);stack.extend(reversed(n.named_children))
        for r in rs:
            a=int(r['lo']);hi=int(r['hi'] or a);kind=r['kind'];hint=r['phrase'];found=[];aux=[];o=r['before'] or r['scope'] or '';guard='；'.join(x for x in (r['lexical_guard'],r['control']) if x)
            def put(n,expr,usage='',support=''):
                if not usage:
                    parent=n.parent
                    if parent and parent.type=='argument_list' and parent.parent and parent.parent.type=='call_expression':usage='传给 '+one(parent.parent.child_by_field_name('function'))
                    elif parent and parent.type=='field_expression':usage='取成员 '+one(parent.child_by_field_name('field'))
                    elif parent and parent.type=='init_declarator':usage='初始化 '+one(parent.child_by_field_name('declarator'))
                    elif parent and parent.type=='return_statement':usage='函数返回'
                    else:usage=o or '本文件接口'
                found.append((n.start_point.row+1,n.end_point.row+1,expr,usage,support))
            if kind=='具名枚举的声明值' and p.endswith('.py'):
                tree=ast.parse(data)
                for cls in (n for n in ast.walk(tree) if isinstance(n,ast.ClassDef)):
                    for entry in cls.body:
                        if isinstance(entry,ast.Assign) and entry.lineno==a and isinstance(entry.value,ast.Call) and ast.unparse(entry.value.func)=='enum.auto':
                            prev=[ast.unparse(w).split('=')[0].strip() for w in cls.body if isinstance(w,ast.Assign) and w.lineno<=a]
                            found.append((a,entry.end_lineno,cls.name+'.'+ast.unparse(entry.targets[0])+' = enum.auto()',hint+'；同类声明顺序 '+','.join(prev),''))
            elif kind in ('C++ 调用的实参','模板选取/显式参数','API 参数声明'):
                for n in idx[a]:
                    if n.end_point.row+1!=hi:continue
                    if kind=='C++ 调用的实参' and n.type=='call_expression':
                        f=val(n.child_by_field_name('function'));args=val(n.child_by_field_name('arguments'))
                        if f+' ← '+compact(args)==hint:put(n,' '.join((f+args).split()))
                    elif kind=='模板选取/显式参数' and n.type in ('template_type','template_function'):
                        nm=val(n.child_by_field_name('name') or n.named_children[0]);args=val(n.child_by_field_name('arguments'))
                        if n.parent and n.parent.type=='qualified_identifier':nm=val(n.parent.child_by_field_name('scope'))+'::'+nm
                        if nm+' ← '+compact(args)==hint:put(n,nm+args)
                    elif kind=='API 参数声明' and n.type=='function_declarator':
                        args=n.child_by_field_name('parameters');f=n.child_by_field_name('declarator')
                        if args and encode(val(args))==hint:put(n,one(n),one(f))
            elif kind=='预处理分支生效的宏':
                for n in idx[a]:
                    if n.type in ('preproc_if','preproc_ifdef'):
                        ds=[q for q in n.named_children if q.type in ('preproc_def','preproc_function_def')]
                        if ', '.join(val(q.child_by_field_name('name')) for q in ds)==hint:
                            for q in ds:put(q,one(q),'守卫 '+ls[a-1].strip())
            elif kind=='compile assertion':
                for n in idx[a]:
                    if n.type=='static_assert_declaration':
                        cond=n.child_by_field_name('condition') or n.named_children[0];ex=one(cond);func=re.search(r'(is_\w+)\s*<',ex);sup=''
                        if func:
                            ds=list(sym.execute('select * from symbols where repo=? and symbol=?',(rp,func[1])))
                            # Preserve all body-distinct definitions with different namespaces or parent locks.
                            sup=' · '.join('['+func[1]+' '+Path(x['path']).name+']('+ref(rp,rev,x['path'],x['a'],x['b'])+')' for x in { (x['path'],x['a']):x for x in ds }.values())
                        put(n,ex,'静态断言须为真',sup)
            elif kind in ('CUDA operation','CUDA timing','CuTe partition/copy'):
                needle=hint.partition('；')[0].removeprefix('调用 ').strip()
                for n in idx[a]:
                    if n.type=='call_expression' and re.split(r'::|\.',one(n.child_by_field_name('function')))[-1]==needle:put(n,one(n))
                if not found and re.search(r'\b'+re.escape(needle)+r'\s*[(<]',ls[a-1]):
                    found.append((a,hi,' '.join(ls[a-1:hi]).strip(),o or '原始调用/包装所在行',''))
            elif kind=='目标或版本门禁' and re.match(r'\s*#\s*(?:if|elif)',ls[a-1]):
                follow=' '.join(x.strip() for x in ls[a:min(a+5,len(ls))] if x.strip() and not x.strip().startswith('//'))
                found.append((a,a,ls[a-1].strip(),follow[:240],''))
            elif kind=='PTX spelling':
                needle=hint.split('；')[0];line=ls[a-1].strip()
                if needle in line:
                    b=a
                    while b<len(ls) and b<a+17 and ';' not in '\n'.join(ls[a-1:b]).split('"')[-1] and not re.search(r'\);\s*$',ls[b-1]):b+=1
                    context='\n'.join(ls[a-1:b])
                    if 'asm' in '\n'.join(ls[max(0,a-5):a]) or re.search('"(?:wgmma|atom|mbarrier|tcgen05|cp\\.)',line):
                        found.append((a,b,needle+'；'+line,o or 'inline PTX wrapper',context[:600]))
            elif kind=='测试/运行检验片段' and re.search(r'TORCH_CHECK|ASSERT_|EXPECT_',ls[a-1]):
                b=a
                while b<len(ls) and ls[b-1].endswith(chr(92)):b+=1
                found.append((a,b,' '.join(' '.join(ls[a-1:b]).split()),o or '检查宏',''))
            if not found:continue
            if kind=='PTX spelling':pg='programming/ptx/operand-and-synchronization-contracts.md'
            elif kind in ('compile assertion','CuTe partition/copy','模板选取/显式参数'):pg='programming/cute-cpp/diagnosing-instantiation-errors.md'
            elif kind=='具名枚举的声明值':pg='programming/cute-dsl/copy-and-completion.md'
            else:pg='programming/cuda-cpp/sm-specific-library-preconditions.md'
            sg=(kind,tuple((x[2],x[3],x[4]) for x in found),guard);anc='native-operand-'+digest(repr(sg))[:14];ad=pg+'#'+anc
            if anc not in pub[pg][kind]:
                effects='<br>'.join(code(x[3]) for x in found);ex='<br>'.join(code(x[2]) for x in found)
                support=' '.join(x[4] for x in found if x[4] and x[4].startswith('['))
                pub[pg][kind][anc]='| <a id="'+anc+'"></a>'+ex+' | '+code(guard or '原函数入口')+' | '+effects+' | [L'+str(a)+']('+ref(rp,rev,p,a,max(x[1] for x in found))+') '+support+' |'
            proof.append((r['i'],rp,rev,p,bl,a,hi,kind,hint,o,guard,json.dumps(found,ensure_ascii=False),digest('\n'.join(ls[a-1:hi])),ad));result.append((r['i'],READ,ad,why[kind]))
    for pg,gs in pub.items():
        body='各版本按原声明、发出的操作及结果的实际去向读取。'
        for k,v in gs.items():body+='\n\n<details>\n<summary>'+k+'</summary>\n\n'+why[k]+'\n\n| 原调用或谓词 | 编译与局部条件 | 操作数去向 | 定版源 |\n|---|---|---|---|\n'+'\n'.join(v.values())+'\n\n</details>'
        wiki_section(pg,'native-source-operands-and-consumers','如何核对嵌套调用、宏守卫和源接口的真实操作数？',body)
    save(name,'member status primary reason',result);save('r16_a2_native_residual_witness.tsv.gz','member repo revision path blob lo hi role hint owner guard expressions_and_consumers sha256 primary',proof);print(len(result),Counter(x[7] for x in proof))
if __name__=='__main__':run()
