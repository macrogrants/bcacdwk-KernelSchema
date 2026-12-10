from r16_b2_core import *
from r16_b2_progress import settled
from r16_b2_collective import outpage
from r16_b2_guard import htmlcode
pg='programming/cuda-cpp/atomic-resources-and-control-fixtures.md'
rules=[]
def rule(key,paths,ops,grade,title,answer,example):rules.append((key,re.compile(paths,re.I),re.compile(ops,re.I|re.S),grade,title,answer,example))
rule('atomic-matrix',r'/atomics/|atomic_helpers|atomic_fetch|atomic_(?:compare|exchange|load|store|init|is_lock_free|wait|ref_member_wait)',r'Test(?:Each|Fn|Functor|Atomic)|local_memory_selector|shared_memory_selector|global_memory_selector',ROLE,'怎样把原子测试的类型、存储选择器和线程 scope 分开','TestEach… 这一级枚举类型并调用 TestFn<T,Selector,Scope>。local/shared/global 选择对象的放置位置；thread_scope 表示同步参与者，不能用一个替代另一个。具体 load/store/exchange、预期值以及 host/device 或目标 gate 来自各个实际测试体。','强 CAS 成功时用 desired 改对象；失败时对象保持，expected 更新为当时的值。弱 CAS 允许伪失败，源测试的重试与一次强 CAS 分开。fetch_max/min 返回旧值，即使新值没有改变当前对象。')
rule('atomic-memory-order',r'cuda_ptx_generated\.h|/__atomic/types/base\.h',r'__cuda_|__atomic_|thread_scope|memorder|NV_DISPATCH',READ,'同一种原子操作为什么还有多个 fence 和访问变体','源码按 memory_order 和目标能力分别分派。seq_cst 路径可先发额外 fence 再进入 acquire/相应访问；relaxed、acquire、release、acq_rel 的访问形式和顺序必须分别看同一 switch。CAS 还将成功与失败 order 一起带入选择。_Sco 的作用域参数独立于数据位宽。','在同一 load 对照 relaxed 与 seq_cst 的 case，前置 fence 的存在不能从返回类型判断；目标早于相应原生语义的另一支也要独立读取。')
rule('atomic-align',r'atomics\.align|counting_semaphore|associate_access_property|for_each_canceled',r'atomic|least_max|[Rr]ank|access_property|static_assert',READ,'类型或线程维度的边界来自哪一个原约束','这些调用点的支持范围由实际原谓词确定：semaphore 的模板上界不超过底层实现上限；for_each_canceled 的 thread-block rank 在 1 到 3；访问属性必须是接受的 property 类型。对齐测试使用派生的原子类型去核 ABI。','rank=4 会越过已写明的上界。把 scope 或 property 名作为数值结果没有根据，应核实例化条件。')
rule('checked-completions',r'checked_receiver|error_scheduler|stopped_scheduler|impulse_scheduler|test_(?:when_all|just|write_attrs)|get_execution_policy|trampoline_scheduler|stop_token|virtual_tables',r'completion|set_(value|error|stopped)|CUDAX_|get_execution|just|[eE]xecute|callable|__unique_interfaces|erase|called',READ,'sender/receiver 的 value、error 和 stopped 能否互换','固定执行测试分别用 value、error、stopped 接收器和 scheduler 检验完成通道。CUDAX_FAIL 的诊断指出送到的是错误通道或不符的值；get_completion_scheduler/domain 只查询指定通道的环境。挂起队列中的命令在显式推进以后才可能调用 receiver，不能把一次查询当作执行。','when_all 用例会在启动某个 child 后再次核 called/cancelled 的布尔状态；“尚未被调用”与“通过 stopped/error 通道完成”不是一个断言。取消回调/擦除队列项要按源中的对象和生命周期读。')
rule('graph-stream',r'/stf/|stf\.h$|test_cuda_kernel|cuda_stream_place|stream_smoke|ensure_current_device|kernel_ref\.cu|internal_streams|timed_event|stream_ref\.(?:sync|wait)|running-min-max|bench/transform/fib|__hyperloglog/kernels',r'cuda|stream|stf_|rank|thread_block_tile|cublas|nvtx|graph|clock|chrono|state\.|float [SXTR];|shared_ptr',READ,'STF、CUDA graph 和计时对象各在什么时候执行','创建/查询 kernel handle、设 dependency、加 graph node、给 stream 命名和真正提交/等待是不同动作。C API 使用输出指针构造对象，然后给任务加依赖或参数、提交/end，最后销毁；依赖和描述符绑定不等于已经执行。计时取同一 stream/event 与相同单位；将 CUDA 毫秒换成 chrono nanoseconds 乘 1,000,000。','cublasSetStream 把后续工作与 handle 的指定流关联；cudaDeviceEnablePeerAccess(peer,0) 是从当前设备对该 peer 的方向性许可。NVTX 命名没有带宽数；用 nvbench 登记的读写元素也是模型量而不是实测 DRAM 字节。')
rule('vendor-handles',r'cublas_helpers\.h|cudnn_helpers\.h|tex_obj_input_iterator|/nvrtc/command_list|/util/errors\.cpp|/scan_tile_state\.cu|parallel/src/util/types\.h',r'cublas|cudnn|cudaCreate|cudaDestroy|nvrtc|linking|allocation|layout|program|Status',READ,'库 handle、矩阵/张量描述符、texture 和 NVRTC 程序怎样配对','create 通过输出位置返回资源，set/initialize 为指定对象给布局、dtype、步幅或 stream，destroy 释放对应 handle；描述符本身不分配整块张量或执行矩阵乘。NVRTC 的类型名、编译、链接和销毁也各有独立阶段，错误字符串只解释状态。','cuDNN 的 tensor descriptor 可先 create 再设 4-D 或 N-D 参数；只获得 descriptor 时还没有卷积结果。cuBLASLt 的 matmul descriptor、matrix layout 和 preference 各自销毁，不能互换。')
rule('library-registration',r'library_internal\.h|/operation_table\.cu|/problem_space\.cpp|util/command_line\.h|/c/types\.h',r'LayoutMap|kId|operations|preference_key|functional_key|push_back|enum|cccl_|vector|pair|compile_flags|include_dirs|struct',READ,'布局枚举、查找表与 C ABI 配置在何处真正消费','LayoutMap<Layout> 将具体 layout 对应到 LayoutTypeID；这是一种软件表示。OperationTable 先按类别找到 functional_key，再以 preference_key 将 op 登记到候选集合。工具参数或 ABI 的指针数组要与其元素数配对，登记名和 feature flag 均不产生实测结果。','ColumnMajorInterleaved<4> 和普通 ColumnMajor 的 kId 不同。build-config 的 extra_compile_flags 与 extra_include_dirs 各有自己的计数；把 include 个数当作 flags 个数会改变调用协议。')
rule('cutlass-loop',r'tensor_algorithms|axpby\.hpp|example_utils|gather_tensor|tensor_reduce|gemm_pipelined|predicated_tile_iterator_params|block_striped|sm90_implicit_gemm_tma|/detail/cluster|sm90_common\.inl|/complex\.h|full_barrier|kernel_hardware_info|activation_fusion/utils|nvrtc/kernel/thread/testbed',r'tensor_|cute::|beta|zero|wmma|conj|static|void|atomicSub|get_tile_offset|threads|Occupancy|CUTLASS_CHECK|mma|LinearToCoordinate|is_complex',READ,'迭代器、输出对齐、alpha/beta 与 cluster 应按哪个对象判断','以固定原函数的操作数和谓词为准。axpby 对复数 beta 同时检查实部和虚部为零，实标量只比较零。SM90 epilogue 对非 void 的 C、D 分别用各自 sizeof_bits×Alignment 核所需输出粒度。tile swizzle 由当前 grid 的 log_tile 解释，cluster 占用查询返回当前配置的资源上界。','复数 beta=(0,1) 不满足跳过加数的零值条件。C=void 时跳过 C 的对齐检查，不等于 D 的检查也可以跳过。打印一个 tensor 元素只观察对应位置，不能证明整输出正确。')
rule('type-only-fixture',r'movable\.h|moveconstructible\.h|format\.arg/arg_t|test_macros\.h|testframework\.h|testframework\.cu',r'operator|move_|default|VTEST|host_vector|device_vector|uint8_t|_ReadWriteBarrier|device_system_tag|cpp03|const&|volatile',ROLE,'普通类型分类与测试注册什么时候只保留来由','这些固定项通过赋值/移动构造的 cv 限定、内部格式枚举类型、特定 vector 模板或编译器屏障宏来搭测试。按原 token 保存其类型和值；一个 VTEST<T> 或 __host__ __device__ 类型声明没有独立设备结果。','同一 VTEST 可分别以 host_vector<int> 与 device_vector<int> 注册。真正被验证的操作和输出要回该测试体，不能由注册这一行推知。')
rule('iterator-property',r'iterator|copy_if|/detail/copy\.h|select_system|raw_reference_cast|is_thrust_pointer|trivial_sequence|mr_pool_options|mr_new\.cu|testing/memory\.cu|custom_temporary_allocation|device_vector\.h|cache_testbed_output|mdspan|extents|annotated_ptr|tuple|storage\.h|interfaces\.h|basic_any|traits\.h|type_deduction',r'iterator|reference|system_tag|pointer|vector|resource|pool_options|access_property|dextents|mdspan|type_|interface|true_type|false_type|_Tp|_Derived|using|static_assert|struct|enable_if|DispatchSelectIf|aligned|cuda::|auto ',READ,'iterator 类别、内存空间与资源引用分别怎样读取','类型 traits 或 selector 可决定使用连续 iterator 的快速路径、zip 元组的共同 difference type 或组合能力。最弱的组件能力可能限制组合 iterator。指针包装、mdspan 视图、resource/allocator 和 owning buffer 的责任不同；只有实际构造或调用证据才能据此判断存储与操作。','把非连续迭代器包装成 zip 不会自动得到一段可按字节复制的连续数组。类型擦除/allocator 允许的能力取实际 property 比较；引用已有设备内存不等于新分配。')
rule('small-numerics',r'ceil_div|round_down|round_up|float|complex/traits|check_results|generators\.cuh|radix_sort_helper|test_util_type|common\.cuh|discard_memory|has_property|pcg64|histogram\.cu|sparse_vector\.cu|stable_primitive_sort',r'common_type|underlying_type|floating|complex|reference|remove_cv|is_|property|engine|free|logical_not|not_equal|test_engine|seed|radix|typedef|align',READ,'数值 trait、整数/枚举提升与随机基准能证明什么','枚举参与 ceil_div 或 round_up/down 时先沿 underlying_type 取整数并由 common_type 形成计算表示。浮点/复数 trait 限定比较方式或可用调优；随机引擎的 seed/参考序列固定的是生成输入，不是核函数速度。','不要把 reusing 同一 seed 当作两次真实测量；比较浮点或复数结果时依真实选中的数值判据。两个不同 enum 的整数底层宽度可改变公共计算类型。')
rule('memory-resource',r'memory_pool_base|memory_resource/resource\.h|fwd/execution_policy|timed_event|counting_semaphore|memcpy_async|make_tma_descriptor|internal_streams|copy\.cu|resource\.rst|execution_model|standard_api',r'pool|memory|stream|policy|aligned|async|dextents|uint32_t|tma|descriptor|host|device|cuda::|resource|return|memcpy|supported',READ,'内存池、异步复制、TMA 描述符和执行策略的资格如何核','能力检查要按具体 device 和 toolkit 条件区分。固定 memory_pool_base 分别查询 device memory pool、host 或 host-NUMA 的支持；不满足时用 cudaErrorNotSupported 报出对应类型。异步 barrier 和 pipeline 持有不同的完成状态，TMA 描述符的 rank/位宽、swizzle、L2/OOB 设置要与调用者配对。','有设备内存池不自动给出 host NUMA pool；同样字节数的 descriptor 改成另一 swizzle 或 element form 要重新核实现参数。')
rule('build-support',r'ci/|disable_nvfp|stress_test|/version\.h|cdp_dispatch|test_macros|msvc_std|insert_nested_NVTX',r'CUDA|NV|version|TEST|template|target|compile|std|#|pipeline|cmake|git',ROLE,'编译特征开关与普通压力测试的作用范围','固定测试辅助、版本宏、CI 参数和关闭某类低精度隐式转换的开关只在各自构建条件下生效。保留具体原定义/被测表达式；它们不是 GPU 执行或某 dtype 在整卡均可用的证据。','打开禁用原生 FP 类型转换的测试宏时仍可能验证库自己的显式转换；不能将一个压力测试开关当作指令实现。')
def mainly():
    done=settled();rows0=list(records('r16_b2_last_inventory.tsv.gz'));out=[];cases=defaultdict(list);miss=[];refs=defaultdict(list)
    for z in rows0:
        i=int(z['member'])
        if i in done:continue
        p=z['path'];rp=z['repo'];rv=z['revision'];bl=z['blob'];a=int(z['first']);b=int(z['last']);ls=lines(rp,bl);orig=' '.join(s.strip() for s in ls[a-1:b]);ctxt=z['native_context'];raw=z['selected_statement'];cue=orig+' '+raw+' '+z['phrase']
        for key,pathrx,oprx,st,title,answer,example in rules:
            if not pathrx.search(p) or not oprx.search(cue):continue
            tag='contract-'+key;dest=pg+'#'+tag
            # Every leaf has its own actual input/result witness. A selected macro or typed fixture is only a source role, regardless of file name.
            typ=z['kind'];q=z['phrase'];scope=z['source_owner'];v=orig
            if key=='library-registration' and 'LayoutMap<' in orig:
                after=' '.join(ls[a-1:min(len(ls),a+4)]);m=re.search(r'LayoutMap\s*<(.+?)>\s*\{\s*static LayoutTypeID const kId\s*=\s*([^;]+)',after)
                if m:v=m[1]+' → '+m[2];b=min(len(ls),a+3)
            elif key=='atomic-memory-order':
                # Restore both memory-order label and branch around the callback, including case labels on preceding source lines.
                nearby=' '.join(s.strip() for s in ls[max(0,a-3):min(len(ls),b+2)])
                v=nearby;ctxt=nearby
            elif key=='atomic-matrix':
                selected=[(n+1,s.strip()) for n,s in enumerate(ls) if re.search(r'\bassert\s*\(|\bstatic_assert\s*\(|fetch_(?:max|min)|atomic_(?:compare_exchange|load|store|wait|exchange)',s) and not s.lstrip().startswith('//')]
                if selected:ctxt+=' / matched operation '+selected[0][1]+' / '+selected[-1][1]
            elif key=='type-only-fixture':
                if any(w in orig for w in ('cuda::std::uint8_t','__fmt_arg_t','operator=','VTEST<','_ReadWriteBarrier','device_system_tag')):st=ROLE
            if re.search(r'cute::print\s*\(|nvtxNameCudaStream|state\.add_global_memory_|TestEach|VTEST<',orig):st=ROLE
            if key in ('graph-stream','vendor-handles','library-registration') and z['kind']=='模板选取/显式参数' and re.search(r'shared_ptr|GemmAlgo_t|allocation<',orig):st=ROLE
            cases[key].append((p,rp,rv,a,b,scopeshort(scope),v,ctxt))
            refs[key].append((p,rp,rv,a,b))
            out.append((i,st,dest,rp,rv,p,bl,a,b,z['kind'],z['phrase'],scope,v,ctxt,z['native_control'],answer+' 该成员的实际动作/参数另见原范围。'));break
        else:miss.append((i,p,a,orig,z['phrase']))
    bodies=['[CUDA 启动、验证与 scope](launch-and-data-movement.md) · [Wiki 入口](../../README.md#by-problem)']
    for key,pr,op,grade,title,ans,example in rules:
        if key not in cases:continue
        tag='contract-'+key;group=cases[key];bodies+=['<a id="'+tag+'"></a>','## '+title,ans+'\n\n'+example]
        # Preserve the meaningful alternative effects/inputs; identical copies of one frozen condition have one visible source.
        variants=defaultdict(list)
        for p,rp,rv,a,b,sc,v,context in group:
            brief=v
            if key=='type-only-fixture':brief=re.sub(r'\s+',' ',v)
            if key=='atomic-matrix':
                mem=tuple(sorted(set(re.findall(r'(?:local|shared|global)_memory_selector|thread_scope_(?:system|device|block|thread)',v))))
                feature=Path(p).name.replace('.pass.cpp','').replace('.fail.cpp',' (预期编译拒绝)');sig=feature,mem
                brief=feature+'；'+', '.join(mem or ('按模板 Selector/Scope',));ident=sig
            elif key=='atomic-memory-order':ident=(sc,v);brief=v
            else:ident=(sc,v)
            variants[ident].append((p,rp,rv,a,b,brief))
        tab=['| 原固定输入或操作 | 原件 |','|---|---|']
        for ident,vs in sorted(variants.items(),key=lambda x:repr(x[0])):
            p,rp,rv,a,b,brief=vs[0];tab.append('| '+htmlcode(brief)+' | ['+Path(p).name+' L'+str(a)+']('+url(rp,rv,p,a,b).replace('.md#','.md?plain=1#')+') |')
        bodies+=['<details>\n<summary>查看实际存在的输入和接口位置</summary>\n','\n'.join(tab),'</details>']
    outpage(pg,'从实际调用区别原子顺序、完成通道、资源所有权和软件标签','同一个注册或模板可以被多个父锁引用。按原版本的实际调用、属性、断言或类型用途读取；原测试的期望和一次在设备上运行得到的结果分别记录。','\n\n'.join(bodies))
    patch('programming/cuda-cpp/launch-and-data-movement.md',[('r16-final-native-domains','### 原子、graph、库 handle 及 scheduler 中的源码选择\n\n用实际参与范围、存储位置、完成通道或资源所有者核调用。 [源用例和反例](atomic-resources-and-control-fixtures.md)')])
    dump('r16_b2_reviewed_tail_members.tsv.gz','member status primary repo revision path blob first last native_kind original_subject native_scope concrete_action original_verification_context branch reason',out);dump('r16_b2_left_small.tsv','member path line actual_source candidate',miss);print('reviewed',len(out),len(cases),'still',len(miss),dict(Counter(r[1] for r in miss).most_common(20)))
def scopeshort(s):return ' / '.join(p.split('(')[0] for p in s.split(' / ') if p!='detail')
if __name__=='__main__':mainly()
