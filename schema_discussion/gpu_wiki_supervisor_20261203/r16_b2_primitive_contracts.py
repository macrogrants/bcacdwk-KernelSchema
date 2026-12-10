from r16_b2_workset import *
from r16_b2_calls import direct,fdata
from r16_b2_collective import outpage
from r16_b2_guard import htmlcode
from r16_b2_progress import settled
from r16_b2_symbol_index import sydb
from r16_b_duplicates import tree
rpcc='reference-projects/flashinfer/3rdparty/cccl';curev=roots()[rpcc];pg='programming/cuda-cpp/memory-scope-and-native-primitives.md'
# op -> observed interface contract, changed-input control, pinned definition candidates or official documentation.
spec={}
def put(names,ans,ex,paths):
    for n in names.split():spec[n]=(ans,ex,tuple(paths.split()))
put('__memcpy_async_check_pre','有类型指针的有效对齐取 max(alignof(T), size 类型承诺的对齐)。源和目的地址都须整除该值，两个半开字节区间不得相交。测试宏可在失败时返回 false；普通构建按该版断言配置处理。','对齐 16、大小 16，地址 0x1000 与 0x1010 刚好相邻不重叠；改成 0x1008 会违反对齐且发生重叠。','libcudacxx/include/cuda/__memcpy_async/check_preconditions.h')
put('require','cuda::execution::require 的实参必须都从 __requirement 派生且是空类型；带状态的 requirement 在这份实现尚未实现。','相同名称的普通空 struct 不满足基类门限；有基类但带非空数据也会被第二道断言拒绝。','libcudacxx/include/cuda/__execution/require.h')
put('ceil_ilog2','求整数的向上取整二进制对数，按该固定函数对输入的前提调用。','在合法的正整数域，8 得 3，9 得 4。','libcudacxx/include/cuda/__cmath/ilog.h')
put('ceil_div','计算正整数范围的上取整商。原模板类型与负数/溢出的允许范围依对应重载。','n=65，分块为 32 时需 3 个块；余下最后一块只有一个元素。','libcudacxx/include/cuda/__cmath/ceil_div.h include/cute/int_tuple.hpp')
put('is_power_of_two has_single_bit','测试值是否只含一个置位 bit；不能将任意偶数当作 2 的幂。','8 为真，6 为假，0 没有置位 bit。','libcudacxx/include/cuda/__bit/is_power_of_two.h libcudacxx/include/cuda/std/__bit/has_single_bit.h')
put('bitfield_insert','在目标的 [start,start+width) 位段写入源的相应低位，掩码之外的目标位保留。核原 unsigned 整数与区间约束。','目标 0xF0、源 3、start=2、width=2，所得 0xFC。','libcudacxx/include/cuda/__bit/bitfield.h')
put('bitfield_extract','从 start 开始抽取 width 位，源类型及区间必须满足原门限。','从 0xF4 的 bit 2 起取两位得到 1。','libcudacxx/include/cuda/__bit/bitfield.h')
put('__shfl_sync __shfl_xor_sync __shfl_up_sync __shfl_down_sync','只在所给 warp 参与 mask 和有效 width 子组内交换值；直接版指定源 lane，XOR/up/down 分别使用相应 lane 映射。它不是 CTA 的存储可见性屏障。','同一 mask 中读取已退出的 lane 没有可依赖的值；不要以 width=16 代替同步参与 mask。','@cuda')
put('__syncthreads __syncwarp','CTA barrier 与 warp 内指定 mask 的同步具有不同参与集合；所有应参与的线程必须按对应协议到达。','一个 warp 的 __syncwarp 不能使另一个 warp 生产的 shared 数据自动可读。','@cuda')
put('atomicAdd atomicCAS','返回更新前的值。atomicAdd 原子加上增量；atomicCAS 仅在旧值等于 compare 时写入替代值。满足该地址的原子性不等于任意其他地址已对另一线程可见。','旧值 7，CAS 的 compare=5、replacement=9，只返回7且保持7；compare=7 时返回7并改为9。','@cuda')
put('__float2half __float2half_rn __half2float __float2bfloat16 __bfloat162float __float2half_rz __half2int_rn __half2half2','从函数名分别核源与目标格式。_rn 是舍入到最近偶数，_rz 是向零；__half2float 是扩大已有 FP16，不能恢复之前被舍掉的位。','在 1 附近的 FP16 中点 1+2^-11，RN-even 选 1；扩大结果仍为 1。','@math')
put('cudaDeviceGetAttribute','按输出指针、指定 attribute 和 device ordinal 取得属性。不要把另一设备、当前线程恰好选中的 ordinal 或编译的 SM tag 代替这个显式输入。','同一 device 上查询 max blocks 与 multiprocessor count 返回不同物理量。','@runtime')
put('cudaFreeHost cudaHostAlloc cudaMallocHost cudaHostGetDevicePointer cudaMallocManaged cudaMemGetInfo cudaGetDeviceFlags cudaDeviceReset cudaStreamGetFlags cudaStreamQuery cudaEventQuery','按具体资源对象和返回状态使用 CUDA Runtime。页锁定 host 内存的分配/释放与 device allocation 不同；Query 只查询状态，不能当作新的性能测量。','等待事件要区分 cudaErrorNotReady 与实际失败；销毁/复位资源也不是读取 kernel duration。','@runtime')
put('warpgroup_commit_batch warpgroup_arrive warpgroup_wait','把先前发出的 WGMMA 操作提交为一组、建立寄存器操作次序和等待组退役是不同动作。commit_batch 不是 wait_group。','wait_group<0> 要求已提交组全部退役；只做 commit_batch 时保留未完成的可能。','include/cute/arch/mma_sm90_gmma.hpp')
put('cp_async_wait cp_async_fence','SM80 异步搬运使用组提交/等待。固定实现 N=0 发 wait_all，其他 N 发 wait_group N；它不代替跨线程的 shared 消费边界。','生产线程 wait 完成后，另一个 warp 要消费仍核 CTA/跨组同步。','include/cute/arch/copy_sm80.hpp')
put('right_inverse left_inverse','布局代数的逆映射遵守各自的定义域；对 right_inverse，composition(layout,result) 在 result 的域上等价于相应紧致布局。带空洞或广播时不能据此假定任意物理偏移有唯一原坐标。','先在实际 result 域内逐点复合，再检查是否为按逻辑坐标的连续映射。','include/cute/layout.hpp')
put('elem_less lex_less colex_less','按具体比较函数读取坐标关系。elem_less 递归要求对应元素均较小；lex/colex 按相应次序在首个不同元素作决定。','对 (1,5) 与 (2,4)，逐轴均小为假；按第一轴优先的字典比较为真。','include/cute/int_tuple.hpp')
put('make_ordered_layout make_layout_like make_layout_like_as_fragment','构造布局时按实际 shape 和所选 mode 顺序确定 stride；生成相容布局和复制底层元素是两回事。','shape=(2,3) 中第0轴或第1轴优先紧致会给不同 offset；先展开实际 stride。','include/cute/layout.hpp')
put('Shape Stride GemmCoord Coord TensorCoord Tuple','坐标/形状类型或它的构造实参描述逻辑轴；步幅给坐标到元素偏移的映射。类型名、坐标值和一次设备搬运分别核。','GemmCoord(2,3,4) 依此接口描述 M/N/K，不是 CUDA grid/block 三维配置。','include/cute/layout.hpp include/cutlass/gemm_coord.h include/cutlass/coord.h')
put('get','从 tuple、坐标或类似对象按实际模板索引/类型取得该成员；这个取值操作本身不是数据搬运。','对二元 (A,B) 的 get<1> 选 B；嵌套元组还要按所列各级索引。','include/cute/container/tuple.hpp libcudacxx/include/cuda/std/__tuple_dir/get.h')
put('less greater plus negate multiplies minus equal_to identity','该命名对象作为比较器/变换/归约 functor 传给消费者。less/greater 的顺序方向、加法/乘法的单位元及类型转换会改变对应算法。','将 less 换成 greater 可使同一排序范围按反向比较，构造 functor 本身不提交排序。','libcudacxx/include/cuda/std/__functional/operations.h thrust/thrust/functional.h')
put('copy_if','该形式用谓词或 stencil 决定哪些位置实际复制。Thrust 的压缩写出和 CuTe 的按元素谓词保护是不同的接口；按来源模块和形参判断。','尾 tile 的越界位置必须禁止相应访问。Thrust 的输出尾端则按返回 iterator 判断。','include/cute/algorithm/copy.hpp thrust/thrust/copy.h')
put('counting_semaphore binary_semaphore','计数型信号量的 acquire 消耗可用计数，release 增加计数；模板最大值、初始计数与同步 scope 分开。一次到零并不等同于 latch 的永久开放。','初始 1 时一次 acquire 后不能让另一个线程无条件取得；先有相应 release 才有新可用量。','libcudacxx/include/cuda/semaphore libcudacxx/include/cuda/std/__semaphore/counting_semaphore.h')
put('start_path kernel_ref graph_ref stream_ref library_ref','这些对象描述图路径或非 owning 资源引用。依实际构造保留 native handle、stream/graph 归属及所有者生命周期；引用本身不证明工作已经执行。','对同一个 native handle 包装两个非 owning ref 不等于建了两个独立执行队列。','cudax/include/cuda/experimental/__stf/graph/path_builder.cuh')
put('in_range','检查一个整数值能否由所请求目标整数类型表示；有符号负值向 unsigned 和超出上界的值均需按实际目标核。','目标 uint8_t 时 255 可表示，256 和 -1 不可表示。','libcudacxx/include/cuda/__utility/in_range.h libcudacxx/include/cuda/std/__utility/cmp.h')
def matchop(text):
    s=text.split(' ← ')[0].split('；')[0].strip().lstrip(':')
    s=re.sub(r'<.*','',s);return s.split('::')[-1].split('.')[-1].strip()
def run():
    c=jobsdb();done=settled();groups=defaultdict(list);records0=[];need=defaultdict(set)
    for z in c.execute("select k,n from jobs where axis='R11'"):need[z['k']].add(z['n'])
    known={r['table']+'@'+r['physical'] for t in ('r16_b2_R11_cuteapi.tsv.gz','r16_b2_R11_nativeapi.tsv.gz','r16_b2_R11_source_queries.tsv.gz') if (D/t).exists() for r in records(t)}
    hc=[];rr=defaultdict(list);rv=roots()
    for z in c.execute("select * from jobs where kind in ('C++ 调用的实参','模板选取/显式参数','实参合同','API','具名 API','实际调用的入口','CUDA operation','具名类型关系') order by blob,n"):
        if z['axis']=='H1' and int(z['k']) in done or z['axis']=='R11' and z['k'] in known:continue
        op=matchop(z['subj']);p=z['path'];rp=z['repo'];bl=z['blob'];n=z['n']
        if op not in spec or not n or Path(p).suffix.lower() not in ('.h','.cuh','.inl','.cu','.hpp','.cpp','.cc','.c'):continue
        ss,raw,cl,mask,br,starts=fdata(rp,bl);actual=ss[n-1];live=data(mask[starts[n-1]:starts[n] if n<len(starts) else len(mask)]);ft=re.search(r'(?<!\w)'+re.escape(op)+r'(?!\w)',live)
        if not ft:continue
        # Algebra and standard functors must be identifiable in the source's actual language family.
        if op in ('right_inverse','left_inverse','elem_less','lex_less','colex_less','make_ordered_layout','make_layout_like') and not ('cute' in p or 'using namespace cute' in '\n'.join(ss[:220]) or 'cute::' in z['statement']+' '+actual):continue
        ans,example,headers=spec[op];evi=[];site=tree(rp)
        for h in headers:
            if h.startswith('@'):evi.append((h,0,0));continue
            if h not in site:continue
            l=lines(rp,site[h]);ids=[i for i,t in enumerate(l,1) if re.search(r'(?<!\w)'+re.escape(op)+r'(?!\w)',t) and not t.lstrip().startswith(('/','*'))]
            if ids:
                j=next((n for n in ids if re.search(r'(?:struct|class|constexpr|using|inline|^\s*)\s*'+re.escape(op)+r'\s*(?:[({<=]|$)',l[n-1])),ids[0]);evi.append((h,j,min(len(l),j+9)))
        if not evi and headers and not headers[0].startswith('@'):continue
        f=direct(rp,bl,n,op);vals=[(v[2],v[3],v[0],v[1]) for v in f]
        if not vals:
            m=re.search(r'(?<!\w)'+re.escape(op)+r'\s*<([^;\n]{1,340})>',z['statement'] or actual)
            if m:vals=[(m[1],'',n,z['claim_hi'] or n)]
            elif re.search(r'\b(?:struct|class|using|typedef)\b',z['statement']) or re.search(r'(?<!\w)'+re.escape(op)+r'\s*[>{};,]',live):vals=[('','类型/声明位置',n,n)]
            else:continue
        tag='native-'+op.replace('_','-').strip('-');primary=pg+'#'+tag;grade=ROLE if z['kind']=='模板选取/显式参数' or z['axis']=='R11' and z['kind'] in ('API','具名 API') else READ
        groups[op].append((rp,z['rev'],p,bl,n,vals,evi))
        rec=(z['axis'],z['k'],z['table_name'],z['physical'],n,grade,primary,rp,z['rev'],p,bl,op,repr(vals),z['caller'],z['control'],repr(evi),ans)
        records0.append(rec);rr[z['axis'],z['k']].append(rec)
    body=['[从运行/验证入口回查](stream-event-and-validation.md) · [Wiki 入口](../../README.md#by-problem)']
    vendor={'@cuda':'https://docs.nvidia.com/cuda/archive/13.1.1/cuda-programming-guide/05-appendices/cpp-language-extensions.html','@math':'https://docs.nvidia.com/cuda/archive/13.1.1/cuda-math-api/cuda_math_api/group__CUDA__MATH__INTRINSIC__HALF.html','@runtime':'https://docs.nvidia.com/cuda/archive/13.1.1/cuda-runtime-api/group__CUDART__DEVICE.html'}
    for op,xs in sorted(groups.items()):
        ans,ex,_=spec[op];first=next((v for v in xs if v[5] and v[5][0][1] and len(v[5][0][1])<230),xs[0]);rp,rv,p,bl,n,vals,hs=first;tp,arg,a,b=vals[0]
        refs=['[真实出现点]('+url(rp,rv,p,a,b)+')']
        for h,l,m in hs:refs.append('[接口定义]('+ (vendor[h] if h in vendor else url(rp,rv,h,l,m))+')')
        body+=['<a id="native-'+op.replace('_','-').strip('-')+'"></a>','### '+op,ans+' '+ex+'\n\n原使用中的参数/类型为 '+htmlcode((tp+' '+arg).strip() or '无显式实参')+'。 '+' · '.join(dict.fromkeys(refs))]
    outpage(pg,'跨 lane、原子、位域和 CuTe 边界怎样改变可观察结果','这些名字在测试、模板和真正 kernel 中均可能出现。按具体参与者、地址/数据表示和上游输入控制结果；只登记类型、源调用、完成和计时不相混。','\n\n'.join(body));patch('programming/cuda-cpp/stream-event-and-validation.md',[('r16-scope-primitives','### 指针已对齐、lane 在 mask 内和设备已经完成分别怎样判断\n\n[原接口的参与边界与数值反例](memory-scope-and-native-primitives.md)')])
    r11=[]
    for (axis,k),vs in rr.items():
        if axis=='H1':
            v=vs[0];hc.append((k,v[5],v[6],*v[7:]))
        elif {v[4] for v in vs}==need[k]:r11.append((vs[0][2],vs[0][3],'read' if all(x[5]==READ for x in vs) else 'catalog',' | '.join(dict.fromkeys(x[6] for x in vs)),'所有原提及均核过实际语法和作用；和具体实现/权威接口的正反条件分开。'))
    dump('r16_b2_native_primitives_members.tsv.gz','member status primary repo revision path blob symbol original_arguments actual_caller control definitions reason',hc);dump('r16_b2_R11_native_primitives.tsv.gz','table physical status primary reason',r11)
    dump('r16_b2_primitive_sites.tsv.gz','axis key table physical line status primary repo revision path blob op operands caller controls originating_definitions statement',records0)
    print('evidence',len(records0),'H1',len(hc),'R11',len(r11),'tech choices',len(groups))
if __name__=='__main__':run()
