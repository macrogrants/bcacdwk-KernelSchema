from r16_b2_core import *
from r16_b2_guard import htmlcode
from r16_b2_collective import outpage
from r16_b2_calls import direct,fdata
from r16_b2_source_effects import splitargs
from r09_b_common import rows as rawrows
from r13_b_catalog import unpack
import ast,html
pg='programming/cuda-cpp/interface-parameters-and-evidence.md'
def meaning(s,k,p,raw):
    if s.startswith(('EXPECT_','ASSERT_')):
        name=s.split('_')[-1];return '比较与校验：'+{'GT':'首项须严格大于第二项','LT':'首项须严格小于第二项','LE':'首项须小于等于第二项','GE':'首项须大于等于第二项','NE':'两项须不等','EQ':'两项须相等','FALSE':'谓词须为假','TRUE':'谓词须为真'}.get(name,'按源测试宏比较')+'。EXPECT 表示非致命断言，ASSERT 的失败会终止当前测试函数；要核实际被测对象和输出。'
    if re.match(r'cublas[HCSDZ]gemm',s):
        t={'H':'FP16','S':'FP32','D':'FP64','C':'复数 FP32','Z':'复数 FP64'}[s[6]];mode='按基指针与批间 stride 取各矩阵' if 'StridedBatched' in s else '按每批指针数组取矩阵' if 'Batched' in s else '提交一次矩阵乘';return t+' GEMM，'+mode+'。alpha、beta、转置、M/N/K 与 leading dimensions 由实际调用另定，不能从 cuBLAS 例程名读出实测时间。'
    if s.startswith('cudnn'):
        if 'WorkspaceSize' in s:return '只查询相应 forward、backward-data 或 backward-filter 算法所需 workspace 字节。该返回不执行卷积，也不分配返回数量的缓冲区。'
        if s.startswith('cudnnSet'):return '给现有 descriptor 设置所列的维数/stride、滤波格式、math mode 或 group count，核原函数名和各参数；这与真正执行 forward/dgrad/wgrad 分开。'
        if s.startswith('cudnnCreate') or s.startswith('cudnnDestroy'):return '创建或销毁所指 handle/descriptor；descriptor 的生命周期不替代数据 tensor/storage 的生命周期。'
        return '按确切 forward、backward-data 或 backward-filter 入口，核相应的输入/梯度、算法和工作区，再判断 status 或数值。'
    if s.startswith('cublas'):return '创建 cuBLAS handle 或将指定 stream 绑定到该 handle；后续实际调用的排队与结果另核。'
    if s.startswith('nvrtc') or s.startswith('nvJitLink'):
        if 'Size' in s:return '读取编译/链接产物或日志所需大小，再为对应 GetPTX/GetCUBIN/GetProgramLog 等调用提供缓冲。大小查询不能当作产物内容。'
        if 'Compile' in s or 'Complete' in s:return '按指定程序或 link handle 执行编译/完成链接，实际错误用原返回码和日志核实；尚非设备运行。'
        if 'Create' in s or 'Destroy' in s:return '管理原 NVRTC program 或 nvJitLink handle 生命周期，编译对象、日志与显式销毁分别核。'
        return '把指定 PTX、cubin 或编译日志写入相应输出；先用匹配的 Size 接口取得字节数。'
    if '128b_unsupported_before_SM_' in s:return '该名字是固定源为不支持的低目标保留的设备端诊断符号。后缀保留原子类别的最低名义目标；只有实际重载、目标分支与链接结果能说明是否会触发。'
    if s.startswith('__atomic') or '::__atomic_' in s or s=='atomic_i':
        if 'lock_free' in s:return '检查给定字节数/对齐的原子访问是否始终 lock-free；该性质不等于某一工作负载的吞吐。'
        if 'notify' in s or 'wait' in s:return '等待以原值/内存序为输入；notify_one/notify_all 给可等待者发通知，通知本身不是向目标值写入新数据。'
        return '该源传入底层原子对象/作用域或内存序并核其状态。atomic_ref 的实现层对已有存储操作，不能由包装名字断定另有分配。'
    if s in ('__ballot_sync','atomicOr','atomicExch','atomicMin','atomicMax','atomicInc'):
        return {'__ballot_sync':'取参与 mask 内各 lane 的谓词 bit，结果掩码不是整 CTA 的 lane 总数。','atomicInc':'返回旧值，旧值达到/超过 val 时写零，否则按 unsigned 规则加一。','atomicOr':'原子地将旧值与输入按位 OR，再返回旧值。','atomicExch':'原子地替换对象并返回旧值。','atomicMin':'以较小值更新并返回旧值。','atomicMax':'以较大值更新并返回旧值。'}[s]
    if s in ('cuTensorMapEncodeTiled','cudaLaunchKernelExC','cudaOccupancyMaxPotentialBlockSize','cuDeviceGetAttribute','cudaFuncGetAttributes','cudaMallocAsync'):
        return {'cuTensorMapEncodeTiled':'按 dtype、rank、基础地址、全局维数/步长与 box/element stride 等编码 tensor map；编码动作没有发起一次 TMA copy。','cudaLaunchKernelExC':'通过实际 cudaLaunchConfig_t、kernel symbol 和实参数组启动；cluster 等 attributes 来自 config，核 stream、动态 shared 和返回码。','cudaOccupancyMaxPotentialBlockSize':'按被选 kernel 和 shared-memory 条件给 launch grid/block 的占用建议。这个建议无需等同于实测最优 tile。','cuDeviceGetAttribute':'以显式 driver device 和属性枚举读取对应值，单个属性不是完整设备身份。','cudaFuncGetAttributes':'读取被指 kernel 的函数属性；静态 shared 与实际 launch 申请的动态 shared 各自解释。','cudaMallocAsync':'在指定 stream 上按字节申请储存；依赖与释放必须按相应顺序安排。'}[s]
    if s in ('make_shape','cosize','make_layout_like','tile_to_shape'):return {'make_shape':'构造逻辑 extent 层次，保持各轴顺序；shape 本身不分配内存。','cosize':'求给定 layout 的 codomain footprint，带 padding 时可大于逻辑 size；字节数还要按表示换算。','make_layout_like':'构造相容访问次序的布局；与创建数据副本分开。','tile_to_shape':'按源中基础 layout、目标 shape 和可选步序铺 tile；变更轴和 stage 要另外核整除与映射。'}[s]
    if 'memory_pool' in s or 'release_threshold' in s or 'memory_pools_supported' in s or s.startswith('cuda::mr::'):
        return '区分 device/host/host-NUMA 的能力查询、资源包装和 release_threshold。阈值是内存池的释放配置，不能当作一次分配/释放的字节数或吞吐。'
    if '__get_' in s or '__call_or' in s:return '按源环境/requirement 查询对应策略，包括 determinism 或 output ordering；在对象支持查询与采用 fallback 的路径中分别读取。查询不执行被配置的算法。'
    if 'is_call_possible' in s.lower():return '在类型系统内检测给定成员/表达式是否可调用；它不执行该函数。'
    if s in ('__GLIBC_PREREQ','__NV_STD_MAX'):return '这是工具链版本/标准库操作的宏展开。结合原定义和当前翻译单元读取，不能把宏拼法当设备目标。'
    if 'stream' in s.lower() and s.startswith('cuda::'):return '沿真实 stream 或其非 owning ref 核调用方向与生命周期。'
    if 'compute_capability_major' in s:return '给指定设备读 CC 的 major。能否使用 a/f 专有指令与单个 major 数值独立。'
    if 'allocation_alignment' in s:return '这里读取/传递实际分配的对齐要求，须与地址、字节数和 allocator 配对，再用于受对齐约束的 load/copy。'
    if s=='cooperative_groups::this_thread_block':return '返回当前 CTA 对应的 cooperative group；group 的大小、thread rank 和同步只在该 CTA 的参与域内。'
    if s=='cutlass::device_memory::allocation':return '设备内存辅助对象按其元素类型与个数管理存储，调用方另选初始化、copy 和 kernel。'
    if 'LinearToCoordinate' in s:return '按特定 rank 与给定 layout/extent 把线性位置恢复逻辑坐标，不能拿别的 stride 或张量域解码。'
    if 'common_type_t' in s or 'is_trivially_constructible' in s:return '编译期求公共类型或可平凡构造性质，不产生一条运行时转换或一次设备申请。'
    if k=='实参合同' and '.synchronize' in s or 'DeviceSynchronize' in s or 'deviceSynchronize' in s:return '对该设备或流的已排工作执行同步。需要与计时起止、重复数和实际 stream 配对；同步语句不返回 kernel-only 时长。'
    if 'empty_cache' in s:return '请求框架释放未使用缓存块；仍被活动 tensor 引用的内存不会因该调用变为无效。'
    if 'is_available' in s:return '查询是否存在可用 CUDA 环境，不能验证当前架构的专有 kernel 或某个输入正确。'
    if s.startswith(('cutlass','compiler.','self.gen_')) and k=='实参合同':return '原 Python 入口设置编译、生成代码或内存池等参数。保留其真实转调与返回类型，代码生成/初始化不等同于设备验数。'
    return ''
def ast_own(node):
    out=[]
    def visit(x):
        for child in ast.iter_child_nodes(x):
            if isinstance(child,(ast.FunctionDef,ast.AsyncFunctionDef,ast.ClassDef,ast.Lambda)):continue
            out.append(child);visit(child)
    visit(node);return out
def fkey(s):return s.split('(')[0].split('.')[-1].strip()
def run():
    r11=[r for r in records('r16_b2_R11_unresolved.tsv.gz') if r['owner']=='B'];tbs={k:dict(rawrows(k)) for k in {r['table'] for r in r11}}
    def text0(s):return re.sub(r'\s+','',s)
    groups=defaultdict(list);out=[];evidence=[];missing=[];pycache={}
    for r in r11:
        tb,i,repo,rv,p,bl=r['table'],r['physical'],r['repo'],r['revision'],r['path'],r['blob'];orig=tbs[tb][int(i)];kind=r['kind'];s=r['subject'];ss=lines(repo,bl);ids=list(unpack(r['original_locations']));this=[]
        for n in ids:
            if not 0<n<=len(ss):continue
            line=ss[n-1].strip();ext=Path(p).suffix.lower();a=n;b=n;mode=ans=term=actual=owner='';grade='read'
            if ext=='.py':
                if bl not in pycache:
                    try:tr=ast.parse('\n'.join(ss));nodes=list(ast.walk(tr));par={v:node for node in nodes for v in ast.iter_child_nodes(node)};pycache[bl]=(nodes,par)
                    except SyntaxError:pycache[bl]=([], {})
                nodes,par=pycache[bl];fs=[x for x in nodes if isinstance(x,(ast.FunctionDef,ast.AsyncFunctionDef)) and (x.lineno==n or x.lineno<=n<=x.end_lineno and x.name==fkey(s))]
                if kind in ('返回对象合同','实际调用的入口') and fs:
                    f=next((v for v in fs if v.name==fkey(s)),fs[-1]);owner=f.name;sc=ast_own(f)
                    if kind=='返回对象合同':ops=[(x.lineno,ast.unparse(x.value) if x.value else 'None') for x in sc if isinstance(x,ast.Return)];mode='函数返回';ans='从该固定函数的各 return 路径取实际返回对象/表达式，区分 code 字符串、描述符和真正运行结果。'
                    else:ops=[(x.lineno,ast.unparse(x.func)) for x in sc if isinstance(x,ast.Call)];mode='正常调用/生成';ans='从实际函数的调用节点取得正常转调对象；注册器、生成字符串和提交到设备的动作各自有条件。'
                    if not ops:continue
                    term=f.name+'('+', '.join(v.arg for v in f.args.args)+')';actual='；'.join(dict.fromkeys(v for ln,v in ops));a=f.lineno;b=f.end_lineno;grade='catalog' if kind=='实际调用的入口' else 'read'
                elif kind=='PTX' and s.startswith('cp.'):
                    imports=[x for x in nodes if isinstance(x,ast.Import) and any(v.name=='cupy' and v.asname=='cp' for v in x.names)]
                    if not imports:continue
                    mode='误归的 CuPy 名字';term=s;actual=line;ans='本文件将 cupy 导入为 cp。'+s+' 是 Python 数组分配、转换或测试 API；该出现位置没有 PTX cp.async 的拷贝/完成语义。';grade='catalog'
                else:
                    calls=[x for x in nodes if isinstance(x,ast.Call) and x.lineno<=n<=x.end_lineno and (ast.unparse(x.func)==s or ast.unparse(x.func).split('.')[-1]==s.split('.')[-1])]
                    if calls:
                        a=min(x.lineno for x in calls);b=max(x.end_lineno for x in calls);term=s;actual='；'.join(dict.fromkeys(ast.unparse(x) for x in calls));ans=meaning(s,kind,p,actual) or '按该源的真实 Python 调用和实参求值，效果以对应对象、分支及返回为准。';mode='Python API 输入'
            elif kind=='枚举接口':
                joined='\n'.join(ss[n-1:min(len(ss),n+180)]);m=re.search(r'\benum(?:\s+class|\s+struct)?\s+'+re.escape(s)+r'(?:\s*:[^{};]+)?\s*\{(.*?)\}',joined,re.S)
                if m:
                    original=dataexpr(m[1]);term=s;actual=', '.join([w.strip() for w in original.split(',') if w.strip()]);ans='该枚举列出名字与显式取值，本身不会选择设备实现。每次赋值与未指定值依 C++ 的顺序规则。';mode='枚举的实际选择值';b=n+joined[:m.end()].count('\n')
            elif kind in ('常数声明','类型关联'):
                joined=' '.join(ss[n-1:min(n+4,len(ss))]);m=re.search(r'\busing\s+'+re.escape(s)+r'\s*=\s*([^;]+);',joined) or re.search(r'\b'+re.escape(s)+r'\s*=\s*([^;]+);',joined)
                if m:
                    term=s;actual=m[1].strip();mode='类型/常量';ans='当前固定作用域的定义将该名称关联到所列类型或常量；若为 dependent false，仅当相应模板被实例化才构成拒绝。'
            elif kind=='PTX':
                joined=' '.join(ss[max(0,n-1):min(len(ss),n+3)])
                if s in joined:
                    term=s;mode='PTX 源形式';actual=joined[:330];ans='按参与 mask 和指令形式读取所选 warp 操作；mbarrier.try_wait.parity 的谓词和 phase 不能替代另一个阶段的完成。选举、shuffle、尝试等待各有不同返回。'
            else:
                leaf=s.split('::')[-1].split('<')[0];near=' '.join(ss[max(0,n-1):min(len(ss),n+4)]);arr=direct(repo,bl,n,leaf) if re.fullmatch(r'\w+',leaf) else []
                y=meaning(s,kind,p,line)
                if not y:continue
                if arr:term=s;actual='；'.join(tpl+'('+args+')' for _,_,tpl,args,*_ in arr);a=min(x[0] for x in arr);b=max(x[1] for x in arr)
                elif re.search(r'(?<!\w)'+re.escape(leaf)+r'(?!\w)',line):term=s;actual=flat(line);grade='catalog'
                else:continue
                ans=y;mode='作用域和接口'
            if not (mode and ans and term and actual):continue
            key=mode,term,actual,ans;tag='extra-'+hash_text(repr(key))[:13];dest=pg+'#'+tag
            groups[key].append((repo,rv,p,bl,a,b));this.append((n,dest,grade));evidence.append((tb,i,n,repo,rv,p,bl,a,b,mode,term,actual,ans,dest))
        if set(ids)=={v[0] for v in this} and this:
            out.append((tb,i,'catalog' if all(v[2]=='catalog' for v in this) else 'read',' | '.join(dict.fromkeys(v[1] for v in this)),'每个原行有具体 AST 返回/调用、枚举、真实 API 参数、源语句或已查实的 CuPy 误分类。'))
        else:missing.append((tb,i,kind,s,','.join(map(str,sorted(set(ids)-{v[0] for v in this}))),p))
    docs=defaultdict(list)
    for (mode,name,ex,ans),vs in sorted(groups.items()):
        tag='extra-'+hash_text(repr((mode,name,ex,ans)))[:13];rp,rv,p,bl,a,b=vs[0]
        docs[mode,name].append((tag,ex,ans,url(rp,rv,p,a,min(a+12,b)).replace('.md#','.md?plain=1#')))
    bod=['[类型、构建目标与状态](target-selection.md) · [Wiki 入口](../../README.md#by-problem)']
    for (mode,nm),rows0 in sorted(docs.items()):
        bod+=['<details>\n<summary>'+html.escape(mode+' · '+nm)+'</summary>\n',' '.join(dict.fromkeys(x[2] for x in rows0)),'| 实际参数或返回 | 原件 |\n|---|---|\n'+'\n'.join('| <a id="'+t+'"></a>'+htmlcode(ex)+' | [原行]('+u+') |' for t,ex,_,u in rows0),'</details>']
    outpage(pg,'哪些接口、返回或枚举是实际可验证的源码条件','旧选择器有时只记函数名或前缀。先按原语法区分 Python 数组接口、PTX、宿主返回、CUDA/数学库操作和 C++ 类型。真实运行依赖相应构建与调用结果。','\n\n'.join(bod));patch('programming/cuda-cpp/target-selection.md',[('r16-final-interface-choices','### 如何防止把 cp 数组名、代码生成或 workspace 查询读成设备执行\n\n[按语言、实际参数和返回读原接口](interface-parameters-and-evidence.md)')])
    dump('r16_b2_R11_remaining_answers.tsv.gz','table physical status primary reason',out);dump('r16_b2_extra_r11_evidence.tsv.gz','table physical selected_line repo rev path blob first last role subject actual_input_or_return proved_semantics primary',evidence);dump('r16_b2_R11_manual_exceptions.tsv','table physical kind subject unresolved_lines path',missing);print(len(out),len(missing),len(groups))
def dataexpr(s):return re.sub(r'/\*.*?\*/|//[^\n]*',' ',s,flags=re.S)
def flat(s):return ' '.join(s.split())
if __name__=='__main__':run()
