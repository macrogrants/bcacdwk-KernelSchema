from r16_b2_workset import *
from r16_b2_calls import direct,fdata
from r16_b2_collective import outpage
from r16_b2_guard import htmlcode
from r16_b2_templates import angle_fields
from r16_b2_progress import settled
from r16_b_duplicates import tree
pg='programming/cute-cpp/view-construction-and-shape-tests.md'
instructions={
'make_shape':'按输入的顺序保留各轴及其嵌套层级。各维可以是类型携带的常量，也可以是运行时值；构造 shape 不分配存储。',
'make_stride':'为每个逻辑 mode 指定步长。零 stride 使该轴的不同坐标复用同一地址；stride 的单位沿对应 tensor engine 的元素。',
'make_layout':'shape+显式 stride 直接确定映射；只给 shape 时采用该重载的紧致步序。多个 Layout 实参还可形成层级 layout，应先按实参类型选重载。',
'make_tensor':'在明确给定 iterator/pointer 时与 layout 组成 view；给元素类型和静态 layout 的 owning 重载可分配内部存储。复制非 owning view 只保留访问同一存储的方式。',
'size':'给定 shape/layout/tensor 的逻辑元素数。size<mode> 选择对应 mode，嵌套路径按层读取；它不是 padded storage 的字节数。',
'cosize':'对所选布局求 codomain footprint。带空洞的非负 stride 例中，覆盖末偏移还需再加一个元素；分配实际字节仍须按底层表示换算。',
'make_identity_tensor':'创建返回逻辑坐标的 tensor，用与数据相同的 tile/partition 得到它的原坐标，可作尾部 predication。该对象不装入原数据。',
'composition':'组合两张映射后，后一个输入坐标先经过内层再送到外层。交换两者通常改变结果。',
'tiled_divide':'按 tile 切分，并保留 tile mode 与其余坐标的组织；不要将其返回的层级直接当成 flat_divide 的轴序。',
'flat_divide':'将相应的 tile/余量部分展开成 flatter mode 序列，后续选择轴要按返回布局的实际 rank 检查。',
'zipped_divide':'把 tile 内与剩余坐标组织为对应的嵌套部分；阶段或批次轴属于哪一部分取决于实际 tiler。',
'logical_divide':'在相应原 mode 形成 tile 和 remainder 两层，原 layout 的线性映射仍参与坐标解码。',
'make_fragment_like':'按原布局的访问模式构造用于 fragment 的空间。保留需要的 mode/次序，不等同于复制原数据内容。',
'make_tensor_like':'由原布局或 tensor 建立新的相容 tensor/拥有存储的布局；元素来源与数据搬运另核。',
'make_fragment_A':'按此 MMA atom 的 A fragment 类型建立分片；有的 atom 的真正输入是描述符/已有视图，另一些需要寄存器存储。不能把它统一解释为 load。',
'make_fragment_B':'按 MMA atom 的 B fragment 类型建立分片。与 A 的存储位置、布局及寄存器数独立。',
'make_fragment_C':'按 MMA 输出/累加分片取得所需布局与元素表示；准备片段的操作不会执行 MMA。',
'partition_fragment_A':'先由该 thread slice 取 partition_A，再调用对应 MMA 的 make_fragment_A；两步的实际类型均由 atom 决定。',
'partition_fragment_B':'先取 partition_B 的线程值子域，再建立该 atom 对 B 的 fragment。',
'partition_fragment_C':'先取 partition_C 再构造输出 fragment，不能由其逻辑大小推导整 kernel 的寄存器数。',
'make_tma_copy':'根据 copy op、gmem tensor、smem 布局、tiler 和指定多播规模构造 TMA 对象；实际事务发起、barrier 地址与完成状态发生在后续调用。',
'make_rmem_ptr':'将指针标为寄存器空间接口；构造带标签指针不等于把已有数据搬进寄存器。','make_smem_ptr':'给共享内存指针建立空间标签；真实地址、bank 映射和消费者同步独立核。','make_gmem_ptr':'给全局地址建立 gmem 访问标签；指针对象本身不发起 load。','make_tmem_ptr':'为 TMEM 地址建立对应指针表示；需配对相应 allocation、写入和回收协议。',
'make_coord':'按给定 mode 顺序形成逻辑坐标，保留嵌套；坐标在何处对应 M/N/K 由被索引的 tensor 决定。',
'local_partition':'按布局/tiler 与参与者编号取子域；不直接进行数据复制。','local_tile':'以 tiler、coordinate 及可选 Step 选子 tile，参与者及完成协议另由实际消费路径决定。',
'copy':'按实际 copy atom 或所选重载解释源与目的。普通寄存器/shared 拷贝、TMA 或异步组的完成机制各异。',
'gemm':'GEMM 算法重载按分片 rank、MMA atom 和存储空间选择；累加输入/输出与乘数不得混淆。',
'coalesce':'合并可等价连续的 mode，同时保持原逻辑线性序到坐标偏移的对应；不能用它证明任意重排都不变。',
'tile_to_shape':'以基础 atom/布局铺目标 shape。按实际步序和各维兼容性检查，内层 axis 与外层循环含义不同。'}
def decl(repo,op):
    paths=['include/cute/layout.hpp','include/cute/tensor_impl.hpp','include/cute/int_tuple.hpp','include/cute/atom/mma_atom.hpp','include/cute/atom/copy_traits_sm90_tma.hpp','include/cute/algorithm/copy.hpp','include/cute/algorithm/gemm.hpp','include/cute/pointer.hpp','include/cute/tensor.hpp']
    for p in paths:
        bl=tree(repo).get(p)
        if not bl:continue
        ss=lines(repo,bl)
        for i,l in enumerate(ss):
            if re.match(r'^\s*'+op+r'\s*\(',l) and (i>0 and (re.search(r'(?:constexpr|auto|void|static|decltype|CUTE_HOST_DEVICE|Tensor|Layout|Copy)',ss[i-1]) or ss[i-1].strip()=='')):
                return p,i+1,min(len(ss),i+10)
    return None
decl=__import__('functools').lru_cache(600)(decl)
def run():
    c=jobsdb();done=settled();occ=[];rr=defaultdict(list);sources=defaultdict(list);H=[]
    eligible={'API','实参合同','具名 API','CuTe partition/copy','C++ 调用的实参','模板选取/显式参数','实际调用的入口'}
    for r in c.execute('select * from jobs order by repo,blob,n'):
        if r['kind'] not in eligible or not r['repo'].endswith('/cutlass'):continue
        if r['axis']=='H1' and int(r['k']) in done:continue
        nm=r['subj'].split(' ← ')[0].split('；')[0].strip();op=nm.split('::')[-1].strip()
        if op not in instructions:continue
        n=r['n'];p=r['path'];bl=r['blob'];rp=r['repo'];lines_,buf,cl,mask,br,bk=fdata(rp,bl)
        if not 1<=n<=len(lines_):continue
        cc=decl(rp,op)
        if not cc:continue
        fs=direct(rp,bl,n,op)
        if not fs:continue
        for a,b,tp,args,st,lst in fs:
            prefix=data(mask[max(bk[n-1],st-105):st]);ssrc='\n'.join(lines_[max(0,r['ua']-5):min(len(lines_),r['n']+1)])
            if re.search(r'(?:\.|->)\s*$',prefix) and op in ('size','cosize') and not re.search('Tensor|Layout|cute::',ssrc):
                # This lexical selector may see a standard container's member; do not turn it into a CuTe layout fact.
                ins='member-size';fact='源代码以对象成员调用大小，不能把它自动等同于 CuTe 自由函数的 layout/codomain 语义。';stt=ROLE
            else:
                is_member=bool(re.search(r'(?:\.|->)\s*$',prefix));ins=op;fact=instructions[op];stt=ROLE if r['axis']=='R11' and r['kind'] in ('API','具名 API') else READ
                if is_member and op not in ('make_fragment_A','make_fragment_B','make_fragment_C','partition_fragment_A','partition_fragment_B','partition_fragment_C','size','cosize'):continue
            # Classify what actually selects semantics. Literal inputs and access patterns retain all coordinates in the dossier.
            aa=angle_fields(args) if args else [];nargs=len(aa) if aa else int(bool(args))
            if ins=='make_layout':
                if nargs==1:variant='单实参；按 shape/已有 layout 类型选重载'
                elif 'stride' in args.lower() or 'Stride<' in args:variant='显式 stride'
                elif nargs>1:variant='多个输入，核它们是已有布局、shape/stride 或其他构造重载'
                else:variant='根据模板实参'
            elif ins in ('make_shape','make_stride','make_coord'):variant=str(nargs)+' 个顶层位置，嵌套保留'
            elif ins=='make_tensor':variant='显式指针/带标记 iterator' if re.search(r'ptr|pointer|data\(',args,re.I) else '构造输入由模板和 engine 类型决定'
            elif ins in ('size','cosize'):variant=tp or '不指定模板 mode'
            elif ins in ('make_fragment_A','make_fragment_B','make_fragment_C','partition_fragment_A','partition_fragment_B','partition_fragment_C'):variant='按当前 MMA / thread slice 的关联类型'
            elif ins=='make_tma_copy':variant=str(nargs)+' 个实参；copy descriptor 及布局取源构造'
            else:variant=('模板 '+tp if tp else '一般重载')+'；实参数 '+str(nargs)
            key=ins,variant;tag='algebra-'+hash_text(repr(key))[:12];primary=pg+'#'+tag
            sources[key].append((rp,r['rev'],p,bl,a,b,args,tp,r['caller'],cc,fact))
            record=(r['axis'],r['k'],r['table_name'],r['physical'],n,stt,primary,rp,r['rev'],p,bl,a,b,op,tp,args,r['caller'],r['control'],repr(cc),fact)
            occ.append(record);rr[r['axis'],r['k']].append(record)
    blocks=['[CuTe 张量与流水](layout-and-pipelines.md) · [Wiki 入口](../../README.md#by-problem)','## 一组可以换输入复算的布局','相同 shape=(2,3)，stride=(1,2) 的逻辑元素数为 6，偏移 (1,2) 为 5，所需 cosize 为 6。只把 stride 改为 (1,4)，size 仍是 6，偏移变成 9，cosize 为 10。创建非 owning tensor 后通过另一份同指针 view 写回，会修改同一 backing store。identity tensor 则返回逻辑坐标，可独立对尾块做范围比较。']
    for op in sorted({k[0] for k in sources}):
        blocks+=['## '+op,instructions.get(op,'这是成员调用，用实际容器类型区分逻辑大小和布局 footprint。')]
        tab=['| 原调用形式 | 原代码中的真实输入示例 | 固定原件 |','|---|---|---|']
        for (nm,v),entries in sorted(sources.items()):
            if nm!=op:continue
            rp,rv,p,bl,a,b,args,tp,ow,cc,why=min(entries,key=lambda x:(not bool(x[6]),len(x[6])<3,len(x[6]),x[0]!='reference-projects/cutlass'))
            # Choose a nontrivial representative when multiple simple local names contribute the same input role.
            if len(args)<=2:
                rp,rv,p,bl,a,b,args,tp,ow,cc,why=next((x for x in entries if 7<len(x[6])<110),entries[0])
            tag='algebra-'+hash_text(repr((nm,v)))[:12];tab.append('| <a id="'+tag+'"></a>'+v+' | '+htmlcode(op+tp+'('+args+')')+' | [调用]('+url(rp,rv,p,a,b)+') · [定义]('+url(rp,rv,cc[0],cc[1],cc[2])+') |')
        blocks+=['\n'.join(tab)]
    outpage(pg,'CuTe 的 shape、stride、tensor 和分片构造分别产生什么','先核返回的是坐标、layout/view、拥有存储的 tensor，还是执行算法。编译树可能在同一行嵌套多个构造；按真实实参和选择的重载逐层读。','\n\n'.join(blocks));patch('programming/cute-cpp/layout-and-pipelines.md',[('r16-algebra-entry','### 为什么同样的 shape 会有不同 cosize，构造 view 会不会搬数据\n\n[换一个 stride 复算形状、偏移与底层空间](view-construction-and-shape-tests.md)')])
    expected=defaultdict(set)
    for z in c.execute("select k,n from jobs where axis='R11'"):expected[z['k']].add(z['n'])
    projections=[]
    for (axis,k),vals in rr.items():
        if axis=='H1':
            v=vals[0];H.append((k,READ,' | '.join(dict.fromkeys(z[6] for z in vals)),*v[7:]))
        elif {v[4] for v in vals}==expected[k]:
            projections.append((vals[0][2],vals[0][3],'read' if all(v[5]==READ for v in vals) else 'catalog',' | '.join(dict.fromkeys(v[6] for v in vals)),'每个选中行的实际自由函数/成员、模板和参数个数已恢复；R11 的单符号投影只记此作用，实参/视图与完成另有源证。'))
    dump('r16_b2_cute_api_members.tsv.gz','member status primary repo revision path blob call_first call_last symbol explicit_template_args call_arguments caller original_control native_definition reason',H)
    dump('r16_b2_R11_cuteapi.tsv.gz','table physical status primary reason',projections);dump('r16_b2_cute_api_occurrences.tsv.gz','axis id table physical original_line status primary repo revision path blob first last symbol explicit_template_args call_arguments caller original_control native_definition reason',occ);print('original positions',len(occ),'H1',len(H),'R11',len(projections),'semantically different variants',len(sources))
if __name__=='__main__':run()
