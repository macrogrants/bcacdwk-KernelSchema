from r16_b2_casegraph import *
from r16_b2_templates import angle_fields
from r16_b2_guard import htmlcode
from r16_b2_scope import known
from r16_b2_release_helpers import * 
repo='reference-projects/flashinfer/3rdparty/cccl';rv=roots()[repo];pg='programming/cuda-cpp/stream-event-and-validation.md'
exps={'empty':('空对象与默认 allocator','默认构造一个大小为零的向量；显式 allocator 构造可能同样为空，但存储策略来自传入对象。'),
      'count':('按个数构造','已确定的整数 size_type n 选择计数重载。本版 Parent(n) 调用 value_init(n)，不能把只看起来像大小的泛型参数当作已确定计数。'),
      'fill':('个数与填充值','计数和值构成 n 个 T，其值由第二个实参初始化。例如 (3,7) 产生三个 7；同型元素的 {3,7} 则会优先匹配初始化列表。'),
      'range':('两个迭代器','起点和终点给出半开区间 [first,last)；迭代器系统与输入相应，目标存储系统由 vector 类型和 allocator 决定。'),
      'copy':('向量复制或转换','由另一向量拷贝给目标向量，长度和元素来自源；host/device 跨系统的构造与简单指针包装是不同的操作。'),
      'move':('移动与 allocator','右值重载可接管底层存储；若同时指定 allocator，还要按该版 allocator 相等/传播条件决定是否需要搬运元素。'),
      'no_init':('no_init 与 default_init','no_init 的底层 static_assert 要求 trivially constructible；分配后不写初值。default_init 对平凡类型可跳过初始化，非平凡类型仍走构造。基准若在读取前覆盖全域才可据此排除未初始化输入。'),
      'list':('花括号的静态重载','当花括号各项能构成 initializer_list<T> 时，它们是实际元素；若是另一个向量对象且不能转为单个 T，需要按向量复制/转换重载判断。'),
      'generator':('基准 generator 转设备向量','nvbench_helper 用目标向量的 T 来选择实际 operator device_vector<T>()。大小、分布或 segment 参数来自生成器；对象构造本身不证明某个 kernel 或计时已发生。'),
      'ref':('引用形参和返回类型','参数为 vector 的引用只约束调用契约，并不在这处重新分配同样长度的 buffer。const 还限制通过该参数的写入。返回类型或模板实参只选择类型，创建/复制/计时在实现中另核。'),
      'typed':('嵌套、显式 allocator 和类型列表','一参 host_vector<T>/device_vector<T> 分别使用 std::allocator<T>/thrust::device_allocator<T>；显式给 Alloc 时必须沿该类型，不能从 vector 名推断全部存储性质。嵌套在 pair、type_list 或泛型形参中的向量类型本身不发生分配。'),
      'assign':('由现有表达式初始化','等号右端提供源对象或转换表达式。检查右端真实类型、值类别及被选转换；左端 device_vector<T> 不能独自给出元素个数、拷贝方向或时窗。'),
      'dependent':('一参或二参表达式还依赖实参类型','只有证明单参可作 size_type、另一向量、allocator 或相应转换对象时才能选中相应构造；两个同型迭代器表示区间，size+value 表示填充，size+allocator 则只给容量来源。源上的具体实参与其定义决定选项。')}
entries=defaultdict(list)
def resolve():
    from r16_b2_progress import settled
    done=settled();c=sql();out=[];rich=[];target=list(records('r16_scope_max1_vectors.tsv.gz'))
    for r in target:
        i=int(r['member'])
        if i in done:continue
        z=c.execute('select s.*,u.a ulo,u.b uhi,u.name uname,c.phrase,c.revision from sites s join corpus c on c.i=s.i left join units u on u.uid=s.uid where c.i=?',(i,)).fetchone()
        if not z:continue
        ls=lines(repo,r['blob']);n=int(r['start']);ob=r['vector'];stmt=z['statement'];un=z['uname'] or z['before'] or Path(r['path']).stem
        # Always select the named occurrence from the actual physical line; recover the full source statement and keep container type and initializer in separate fields.
        l=ls[n-1].strip();m=re.search(r'\b(?:thrust::)?'+ob+r'\s*<',l)
        if not m:continue
        text=' '.join(s.strip() for s in ls[n-1:min(n+9,len(ls))]);m=re.search(r'\b(?:thrust::)?'+ob+r'\s*<',text)
        d=m.end()-1;lev=1;j=d+1
        while j<len(text) and lev:
            lev+=(text[j]=='<')-(text[j]=='>');j+=1
        if lev:continue
        args=angle_fields(text[d+1:j-1]);tail=text[j:].strip();before=text[:m.start()];decl=re.match(r'(?:(const)\s+)?([&*]+\s*)?(\w+)\s*(.*)',tail)
        var='';init='';cls='typed'
        if len(args)>1 and args[1]:explicit=args[1]
        else:explicit='std::allocator<T>' if ob=='host_vector' else 'thrust::device_allocator<T>'
        if re.search(r'\busing\s+\w+\s*=|\btypedef\b|__type_list<|pair<|vector<',before):cls='typed'
        elif tail.startswith(('&','const&','const &','&&')) or re.search(r'\b(?:return|operator)\b',before):cls='ref'
        elif decl:
            var=decl[3];rest=decl[4]
            if rest.startswith(('&','const &','const&')):cls='ref'
            elif rest.startswith(';'):cls='empty'
            elif rest.startswith('='):
                init=rest[1:].split(';',1)[0].strip()
                if re.search(r'\bgenerat(?:e|or)\b',init):cls='generator'
                elif re.search(r'\bmove\(',init):cls='move'
                elif re.fullmatch(r'[A-Za-z_]\w*',init) and vector_var(ls,n,init):cls='copy'
                elif init.startswith('{'):cls='list'
                else:cls='assign'
            elif rest.startswith(('(','{')):
                ch=rest[0];cl=')' if ch=='(' else '}';dep=1;q=1
                while q<len(rest) and dep:
                    dep+=(rest[q]==ch)-(rest[q]==cl);q+=1
                if dep:continue
                init=rest[1:q-1].strip();slots=angle_fields(init) if init else []
                if 'no_init' in init or 'default_init' in init:cls='no_init'
                elif 'move(' in init:cls='move'
                elif ch=='{':cls='copy' if len(slots)==1 and vector_var(ls,n,slots[0]) else 'list'
                elif not slots:cls='empty'
                elif len(slots)==2 and any(re.search(r'\b(?:begin|end)\s*\(|(?:cbegin|cend)\b',f) for f in slots):cls='range'
                elif len(slots)==1 and vector_var(ls,n,slots[0]):cls='copy'
                elif len(slots)==1 and integral(ls,n,slots[0]):cls='count'
                elif len(slots)==2 and integral(ls,n,slots[0]) and re.fullmatch(r'[0-9.]+[fFuUlL]*|(?:T|KeyT|ValueT|[\w:]+_t)\s*\{[^}]*\}',slots[1]):cls='fill'
                else:cls='dependent'
            else:cls='ref' if rest.startswith((',',')')) else 'typed'
        if 'operator' in before and 'device_vector' in text:cls='ref'
        l0=max(1,z['ulo'] or n-30);hi=min(len(ls),z['uhi'] or n+45);uses=[]
        if var:
            rx=re.compile(r'\b'+re.escape(var)+r'\b')
            for a in range(n+1,min(hi,n+120)+1):
                if rx.search(ls[a-1]) and not ls[a-1].lstrip().startswith('//'):uses.append((a,flat(ls[a-1])))
        earlier=[]
        for nm in set(field_tokens(init)):
            if len(nm)<2 or nm in ('thrust','std','begin','end','no_init','size_t','const','static_cast'):continue
            p0=next(((a,flat(ls[a-1])) for a in range(n-1,max(l0,n-130)-1,-1) if re.search(r'\b'+re.escape(nm)+r'\b',ls[a-1]) and not ls[a-1].lstrip().startswith('//')),None)
            if p0:earlier.append((nm,*p0))
        # Separate benchmark setup from measured body; a lexical state.exec call elsewhere never proves an observation.
        execs=[a for a in range(l0,hi+1) if re.search(r'\bstate\.exec\s*\(',ls[a-1])];phase='源函数不含 state.exec' if not execs else '在首个 state.exec 调用之前' if n<min(execs) else '与 state.exec 的相对位置须核其 lambda 边界'
        full=(i,repo,rv,r['path'],r['blob'],n,un,ob,repr(args),explicit,var,init,cls,repr(earlier),repr(uses),phase)
        rich.append(full);entries[cls].append(full)
        key=pg+'#r16-thrust-vector-'+cls
        # This axis is the selected vector type/constructor occurrence. The enclosing algorithm/measurement has its own member or owned source entity.
        out.append((i,ROLE,key,repo,rv,r['path'],r['blob'],n,cls,ob,init,'根据实际构造/引用/类型上下文保留该向量的位置和实参，真实算法、覆盖或计时另按其消费者；此项不产生 GPU 运行结果。'))
    sections=[]
    for cls,vals in sorted(entries.items()):
        title,body=exps[cls];e=next((x for x in vals if x[10] and x[11] and len(x[11])<70),vals[0]);_,_,_,p,bl,n,fc,ob,tys,al,nm,init,_,_,usage,phase=e
        f= 'thrust/thrust/detail/vector_base.inl' if cls in ('count','no_init','fill') else 'nvbench_helper/nvbench_helper/nvbench_helper.cuh' if cls=='generator' else 'thrust/thrust/'+('device_vector.h' if ob=='device_vector' else 'host_vector.h')
        a,b=(60,96) if cls in ('count','no_init','fill') else (266,308) if cls=='generator' else (74,160) if cls in ('copy','move','empty') else (245,314) if ob=='device_vector' else (297,365)
        example=' 在 '+htmlcode(Path(p).name)+' 的原用例'+('，'+htmlcode(nm)+' 的源实参为 '+htmlcode(init)+'。' if nm and init else '中可核这种写法。')
        if cls in ('typed','ref'):example=' 例如固定用例中的模板元素/allocator 为 '+htmlcode(tys)+'；类型/引用的出现和一条真实的运行语句分别查看。'
        body+='\n\n'+example+' [实际使用位置]('+url(repo,rv,p,n,n)+') · [定版构造/转换定义]('+url(repo,rv,f,a,b)+')'
        sections.append(('r16-thrust-vector-'+cls,'### '+title+'怎样影响向量来源\n\n'+body))
    patch(pg,sections)
    dump('r16_b2_vector_sources.tsv.gz','member parent revision path blob line caller container actual_template_arguments selected_allocator variable actual_initializer constructor_or_type_context bound_input_origins following_uses benchmark_boundary',rich)
    dump('r16_b2_vector_members.tsv.gz','member status primary parent revision path blob line constructor_role container actual_input reason',out)
    print('vectors',len(out),Counter(v[8] for v in out))
def vector_var(ls,n,x):
    if not re.fullmatch(r'\w+',x):return False
    src=' '.join(ls[max(0,n-120):n-1]);return bool(re.search(r'(?:host_vector|device_vector|std::vector)\s*<[^;\n]{1,110}>\s*[&*]?\s*'+re.escape(x)+r'\b',src))
def integral(ls,n,x):
    if re.fullmatch(r'(?:0x[\da-fA-F]+|\d+)[uUlL]*',x) or re.search(r'(?:\.|->)size\s*\(\s*\)|(?:static_cast<)?(?:size_t|std::size_t|int64_t|unsigned|int)>?\(',x):return True
    if not re.fullmatch(r'\w+',x):return False
    src=' '.join(ls[max(0,n-130):n-1]);return bool(re.search(r'\b(?:std::|::)?(?:size_t|u?int(?:32_t|64_t)?|unsigned|long|ptrdiff_t)\s+(?:const\s+)?'+re.escape(x)+r'\b|\b'+re.escape(x)+r'\s*=\s*state\.get_int',src))
if __name__=='__main__':resolve()
