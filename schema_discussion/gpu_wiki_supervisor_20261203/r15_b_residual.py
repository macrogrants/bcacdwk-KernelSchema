from r15_b_common import *
from r15_b_assert import source,url,area
from r15_b_calls import CUDA_RULE,DSL_RULE,cpp_call
from r15_b_conditions import contract_bool
from r15_b_extra_sites import CXX
from r15_b_syntax import enclosing
from r03_b_source import valid_license
from collections import defaultdict
import ast
ops={'sort':'按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序','stable_sort':'按比较器稳定排序，等价元素保持原先的相对次序','sort_by_key':'按 key 重排并同步移动配对 value','stable_sort_by_key':'保持等价 key 原序并同步重排 value','transform':'按输入迭代范围逐元素应用操作，写到对应输出范围','transform_reduce':'先映射各输入，再用指定初值与二元运算归约','reduce':'以当前初始值和运算归约输入范围','reduce_by_key':'将连续相等 key 的 value 分段归约并写出结果 key/value','inclusive_scan':'做包含当前位置元素的前缀扫描','exclusive_scan':'输出当前位置之前元素的累积值，首项取显式或默认初值','sequence':'从 init 按步长填充序列','equal':'按元素比较给定的两个范围','count':'计算与给定值相等的元素数','count_if':'统计满足谓词的输入数','copy':'按原输入范围次序搬到目标起点','copy_if':'只将满足谓词的元素转入输出范围','copy_n':'复制从源起点开始的指定数量元素','fill':'用给定值填充整个目标范围','fill_n':'从目标起点填充指定数量','for_each':'把给定操作应用到范围内每个输入','generate':'按给定生成器填入输出范围','lower_bound':'定位首个不小于目标值的元素','upper_bound':'定位首个大于目标值的元素','unique':'将相邻相等的元素压缩成一项','remove_if':'保留不满足去除谓词的元素，返回新的逻辑尾部','scatter':'按索引把输入各项写入输出','gather':'按索引从源范围收集并依次写出','reverse':'将范围内元素按逆序排列','partition':'按谓词划分输入范围','merge':'合并两段已排序范围','find':'在范围中查找首个匹配元素','min_element':'返回最小元素的迭代器','max_element':'返回最大元素的迭代器','all_of':'要求范围内全部元素满足谓词','any_of':'检查是否至少有一项满足谓词','adjacent_difference':'计算相邻输入的差','inner_product':'按所选算术组成内积','counting_iterator':'生成按步长递增的逻辑下标，不需要存储整张序列','discard_iterator':'接收并丢弃输出值，算法本身仍可返回计数','transform_iterator':'按需对被解引用的底层值应用 unary 函子','zip_iterator':'按同一逻辑下标组成多个底层元素的引用元组','permutation_iterator':'以索引迭代器选择底层元素','DoubleBuffer':'用 selector 标识两个交替缓冲中的当前结果；排序后应读当前指针','TensorRef':'将元素类型和具体 layout 绑定到存储引用','TensorView':'将存储表示、布局与可访问边界组合成张量视图','GemmCoord':'以 M、N、K 顺序保存 GEMM 的三维坐标','Coord':'以模板 rank 描述定维整数坐标','complex':'以模板标量类型表示实部和虚部，精度由该类型决定','Int':'将整数编码为 CuTe 的编译期常量','barrier':'按模板中的 thread scope 建立参与范围；初始化时须给期望到达数','counting_semaphore':'按最大计数及线程范围管理可用许可；acquire 与 release 配对','atomic':'按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核','atomic_ref':'以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求','ncclSymPtr':'表示本团队中的对称内存地址，换 rank 时解释同一逻辑位置','ncclCalloc':'分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用','ncclCudaCalloc':'在 CUDA 设备侧取得并初始化供 NCCL 使用的缓冲','NCCL_PARAM':'声明具名 NCCL 配置及默认值，运行环境覆盖时以选中值为准','NVBENCH_TYPE_AXES':'为 benchmark 生成编译期类型轴，轴内组合只代表供执行的候选','_CCCL_ASSERT':'在断言启用情况下检查传入布尔条件','range':'指定 benchmark 扫描轴的上下限、步长或取值集合','cuda_safe_call':'检查内部 CUDA 操作返回状态，把失败传播到调用者','CHECK_CUDA':'检查传入表达式的运行时条件或 CUDA 状态，精确定义由该文件的宏决定','test':'在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核','TestEachAtomicType':'按列出的 atomic 类型和地址空间选择器实例化测试','device':'选择库的 device 系统策略','host':'选择库的 host 系统策略'}
dsl={'fence_view_async_shared':'在共享内存的普通视图与 async proxy 间建立该形式规定的排序','CopyUniversalOp':'使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参','fence_proxy':'在指定 scope 的两个访问 proxy 间建立顺序','fma_packed_f32x2':'将两个 FP32 lane 各自做一次 fused multiply-add','mul_packed_f32x2':'对两个 FP32 lane 分别乘法','add_packed_f32x2':'对两个 FP32 lane 分别加法','NamedBarrier':'绑定 CTA 内具名 barrier 编号和参与线程数','exp2':'计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配','exp':'计算自然指数','Repetition':'选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配','fence_view_async_tmem_load':'在 TMEM 异步读的相应视图上建立需要的先后顺序','fence_view_async_tmem_store':'在 TMEM 异步写的相应视图上建立需要的先后顺序','block_idx_in_cluster':'取得本 CTA 在 cluster 中的坐标','make_tiled_tma_atom_B':'按 B 操作数的 global/shared 布局及 MMA 分片构造 TMA atom','make_tiled_tma_atom_A':'按 A 操作数的 global/shared 布局及 MMA 分片构造 TMA atom','assume':'向编译器声明输入满足此约束，调用端应保证谓词真实成立','full_like':'按参照 tensor 的形状和表示构造给定填充值的对象','shuffle_sync':'按当前 warp 参与掩码从给定 lane 选取寄存器值','round_up':'向上对齐到给定粒度后再分配或切块','crd2idx':'按对应 layout 将逻辑坐标映成线性偏移','idx2crd':'按 layout 将偏移解释成相应的逻辑坐标','make_fake_stream':'为编译签名创建占位 stream，实际提交使用调用端 CUDA stream','make_fake_tensor':'为编译/测试创建描述 shape、dtype 与对齐的占位输入','PipelineTmaAsync':'以 TMA 完成记账衔接生产者和消费者','PipelineTmaUmma':'用双侧阶段状态连接 TMA 数据就绪与 UMMA 使用','PipelineUmmaAsync':'让 UMMA 完成与异步消费者通过 pipeline 阶段协调','PipelineAsyncUmma':'按阶段连接普通 producer 到 UMMA consumer','PipelineAsync':'按指定组的到达/释放轮换缓冲 stage','PipelineTmaStore':'通过已提交 store 组完成协议控制 epilogue 输出缓冲复用','printf':'向设备调试输出格式化数据，留意调试代码改变时序','make_composed_layout':'组合外/内布局及偏移形成新的坐标映射','coalesce':'在兼容的形状与 stride 上合并相邻 mode','get_max_tmem_alloc_cols':'查询该接口用于 TMEM 分配的最大列数','elem_less':'对逻辑坐标/界限做逐分量比较，供边缘谓词使用','find_tmem_tensor_col_offset':'把目标 tensor 的 TMEM 列范围映射到所需列偏移','griddepcontrol_wait':'等待先行依赖 grid 的相应执行阶段','griddepcontrol_launch_dependents':'允许依赖的后续 grid 在协议允许时开始启动','rsqrt':'计算倒平方根','rcp_approx':'计算近似倒数，精度须以实际误差对照','fmax':'按所选浮点规则取较大值','cluster_wait':'等待与本 cluster barrier 对应的到达','cluster_arrive_relaxed':'以 relaxed 形式到达 cluster barrier，所需可见性另按相应语义安排','mbarrier_init_fence':'对 mbarrier 初始化与后续观察建立所需的排序','warp_reduction_sum':'在选定 warp 参与范围内归约和','make_fake_tensor':'为编译或测试构造张量描述','to_underlying':'取枚举的底层表示，枚举值本身不证明目标已执行'}
def run():
 pending={r['member'] for _,r in rows('r15_b_reconciliation.tsv.gz') if r['state']=='需继续判读'};meta={(r['repo'],r['path']):r for _,r in rows('r11_a_source_files.tsv.gz')};g=defaultdict(list);out={};results=defaultdict(dict);tabs={}
 specs={('r03_b_ncu_rules.tsv',str(i)):(BF.replace('b300-bf16-gemm','b300-classifier-rules')+'#rule-'+slug(r['rule'])+'-'+str(i-1)) for i,r in rows('r11_b_rules.tsv')}
 for _,r in rows('r15_b_members.tsv.gz'):
  i=r['member'];k=r['kind'];n=r['line'];p=r['path'];repo=r['repo']
  if i not in pending:continue
  if (r['input'],r['physical']) in specs:out[i]=('已写：同分类器分支、实际阈值与测试',specs[r['input'],r['physical']]);continue
  if r['input']=='r03_b_target_actions.tsv.gz':continue
  if not n.isdigit() or not p or (repo,p) not in meta or not valid_license(meta[repo,p]['license']):continue
  g[r['blob'],p].append((i,repo,int(n),k,r['normalized'],r['op'],r['scope']))
 for (bl,p),rr in g.items():
  repo=rr[0][1];ls=source(repo,bl);py=p.endswith('.py');tree={}
  if py:
   try:
    root=ast.parse('\n'.join(ls));tree=defaultdict(list)
    for z in ast.walk(root):
     if hasattr(z,'lineno'):tree[z.lineno].append(z)
   except (SyntaxError,ValueError):pass
  for i,ri,n,k,v,op,sc in rr:
   msg='';cat='api';stack='cute-dsl' if py and re.search('cute|quack',p,re.I) else 'cute-cpp' if re.search(r'(?:^|/)cute/',p) else 'cuda-cpp';ln=ls[n-1].strip();sc=sc.split(' / ')[0].strip()
   if '/prs/' in p or re.search(r'(injection|exploit|jailbreak|/scrubber|lit\.local|/docker/|/devcontainer/|/\.github/)',p,re.I):
    out[i]=('排除：原处属于第三方材料、通用工程或宿主工具，无本范围内独立知识','');continue
   if k in ('C++ 调用的实参','模板选取/显式参数','CuTe DSL operation','Python 工具/测试调用','reference check','CuTe partition/copy','CUDA operation'):
    sym=(op if k in ('C++ 调用的实参','模板选取/显式参数') else v.split('；')[0].partition(' ← ')[0].removeprefix('验证/计时入口 ').removeprefix('调用 ')).strip();name=sym.split('.')[-1].split('::')[-1];zobj=None;args='';pre=''
    if py:
     cand=[node for node in tree.get(n,[]) if isinstance(node,ast.Call)]
     for obj in cand:
      zval=ast.unparse(obj.func)
      if zval==sym or zval.split('.')[-1]==name:zobj=obj;break
     if zobj is not None:args=', '.join([ast.unparse(q) for q in zobj.args]+[str(q.arg)+'='+ast.unparse(q.value) for q in zobj.keywords])
    elif k=='模板选取/显式参数':
     tail=v.partition(' ← ')[2];args=tail[1:-1] if tail.startswith('<') and tail.endswith('>') else ''
    else:
     ss=cpp_call(ls,n,name)
     if ss:args=', '.join(ss[0]);pre=ss[1]
    if '\n' in sym or len(name)>65:name=name.split('(')[0].strip()
    if name in ('pretty_str','print_tensor','print_layout') or name in ('set_name','set_type_axes_names') and ('NVBENCH' in ln or 'nvbench' in p):
     out[i]=('排除：只执行调试显示或 benchmark 命名，未改变 GPU 数值/同步合同','');continue
    if name in ('_CCCL_CUDA_COMPILATION','_CCCL_CUDA_COMPILER','_LIBCUDACXX_HAS_NVBF16','_LIBCUDACXX_HAS_NVFP16') and (ln.startswith('#') or name in ln):
     msg='本处由 '+code(name)+(' 对 '+code(args)+' 的预处理判断' if args else ' 的编译环境判定')+' 决定候选分支是否可见。运行时 GPU 特性另看所选目标。';cat='target'
    if name in ('type_list','tuple','make_pair','plus','to_underlying','make_index_sequence','remove_cvref_t','__basic_any','THRUST_PP_ARITY','integral_constant','bool_constant','is_same_v','bool_cast','underlying_type_t','type_identity','declval','void_t'):
     out[i]=('排除：此处只定义普通类型列表/语言辅助、枚举底层类型或模板展开，未给独立的 GPU 使用条件','');continue
    msg0=CXX.get(name) or ops.get(name) or dsl.get(name) or DSL_RULE.get(name) or ((CUDA_RULE.get(name) or ('',))[0])
    if py and name=='create':
     group=sym.split('.')[-2] if '.' in sym else '';msg0=dsl.get(group)
    if 'assert_close' in sym or 'assert_allclose' in sym:
     msg0='比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果'
    if not msg0 and py and name in ('randn','rand','randint','zeros','zeros_like','ones','ones_like','arange','empty','empty_like','full','tensor'):
     msg0='构造'+({'randn':'正态随机','rand':'均匀随机','randint':'整数随机','arange':'等差坐标','empty':'无已定义初值','empty_like':'同形状且无已定义初值','full':'指定填充值','tensor':'由输入数据初始化'}.get(name,'按该初值或参照布局'))+'的输入张量，保留显式形状、device 与 dtype'
    if not msg0 and 'tcgen05' in sym and re.search(r'(?:Ld|St|Cp)\d+',name):msg0='选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片'
    if not msg0 and 'atomic' in sym.lower() and name.startswith('Test'):msg0='按实际 atomic 类型、地址空间选择器和测试操作实例化编译/数值对照'
    if not msg0 and name in ('make_gemm_real_canonical_layouts','make_block_scaled_gemm') or name.startswith('make_block_scaled_gemm'):
     lines=ls[n-1:n+30];options=[]
     for z in lines:
      if '>(manifest' in z:break
      for t0,role in re.findall(r'([\w:]+)\s*[,]?\s*(?://\s*(Element\w+)|/\*\s*\w+\s*\*/)',z):options.append((role,t0))
     if options:msg='向 manifest 注册数值参考实现，'+', '.join((k2+' ' if k2 else '')+code(v2) for k2,v2 in options)+'。该登记不能证明相同算术在设备 kernel 中已选用。';cat='reference'
    if msg0 and len(args)<180 and '<literal>' not in args and not (not args and not zobj and k=='模板选取/显式参数'):
     msg=msg0+'。'+('实参 '+code(args)+'。' if args else '本处没有已恢复的显式数据实参。')+(' 模板 '+code(pre)+'。' if pre else '')
    if not msg and name in ('static_cast','reinterpret_cast','const_cast','operator','operator()') and 'reinterpret_cast' not in ln and not re.search(r'cuda|warp|tile|mma|global|shared',ln,re.I):out[i]=('排除：孤立的 C++ 转换或重载装配没有独立设备语义','');continue
   elif k=='预处理分支生效的宏':
    if re.search(r'(?:_H\b|_H_\b|_HPP\b|_CUH\b|_INCLUDED\b)',v) and re.search(r'#\s*(?:ifn?def|define)',ln):out[i]=('排除：头文件重复包含保护，未给特殊架构路径','');continue
    macros=re.findall(r'\b(?:CUDA|CUTLASS|CUTE|NCCL|NV|FLASH|SM)\w*',v)
    if macros and len(v)<140:msg='该预处理段中的具名配置为 '+code(v)+'。原行 '+code(ln[:145].split('//')[0])+' 限定其编译期可见性，运行时实值不在该宏记录中。';cat='target'
   elif k=='Python 测试谓词':
    z=next((q for q in tree.get(n,[]) if isinstance(q,ast.Assert)),None)
    if z:
     expr=ast.unparse(z.test)
     if re.match(r'(os\.path\.(?:isfile|exists)|Path\()',expr):out[i]=('排除：只查本机文件存在，未检验 GPU 行为','');continue
     if len(expr)<190:msg='测试断言要求 '+contract_bool(expr)+'。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。';cat='reference'
   elif k=='NCU metric key':
    rawkey=v.replace('读取或提及精确指标 ','').strip()
    if re.fullmatch(r'[\w][\w.:]+',rawkey):msg='固定工具源码在此读取或命名 '+code(rawkey)+'。后缀 '+code(rawkey.split('.')[-1])+' 属原键的一部分；采集时需在当前目标核支持，在 raw 单位行核量纲。';cat='metric'
   elif k=='reference check':
    if 'assert' in ln and len(ln)<120:msg='该验证入口在选中测试中检验 '+code(ln)+'，与每个实际 case 的通过状态分开登记。';cat='reference'
   if not msg:continue
   arch,fl=area(p,ri);zkey=(sc,p,bl,n,msg);results[stack,arch,cat].setdefault(zkey,[]).append((i,ri))
 for (stack,arch,cat),gs in results.items():
  par=BF+'#metrics' if cat=='metric' else KERN+'#target-evidence' if cat=='target' else CUDA+'#validation' if cat=='reference' else DSLOPS+'#layout' if stack=='cute-dsl' else CUTEOPS+'#layout' if stack=='cute-cpp' else CUDA+'#dispatch'
  for j,batch in enumerate(chunks(sorted(gs.items()),110),1):
   pg='programming/'+stack+'/'+arch+'-'+cat+'-additional-operands'+('-'+str(j) if len(gs)>110 else '')+'.md';o=[]
   for (sc,p,bl,n,msg),its in batch:
    a='operand-'+sh(bl+p+str(n)+msg)[:15];o.append(region(pg,a)+' '+(code(sc)+'。' if sc else '')+msg+' [源中调用或条件]('+url(its[0][1],p,n)+')')
    for i,ri in its:out[i]=('已写：具名调用或条件、有效实参与限制',pg+'#'+a)
   page(pg,arch.upper()+' · '+dict(metric='工具的指标原键',api='算法实参和分发对象',reference='参考实例与测试条件',target='预处理与工具链条件')[cat]+('（'+str(j)+'）' if len(gs)>110 else ''),'结合所选修订和函数查实际使用条件。它们描述源码的调用、测试或适用前提；静态定义与一次实机结果需分别核实。','\n\n'.join(o),par);sub(par,link(par,pg,arch.upper()+' '+cat+' · '+stack+('（'+str(j)+'）' if len(gs)>110 else ''))+'。')
 dump('r15_b_residual.tsv.gz','member disposition primary',([i,*v]for i,v in sorted(out.items(),key=lambda z:int(z[0]))))
if __name__=='__main__':run()
