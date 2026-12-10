from r15_b_common import *
from r15_b_assert import source,url
from r15_b_r11_atoms import core,rule
from r15_b_residual import dsl,ops
from r15_b_calls import DSL_RULE
from r15_b_conditions import contract_bool
from r03_b_source import valid_license
import ast
def fmt(node):
 s=ast.unparse(node)
 if len(s)<200:return code(s)
 if isinstance(node,(ast.Tuple,ast.List)):return ('有序元组' if isinstance(node,ast.Tuple) else '列表')+'（'+'；'.join(fmt(q) for q in node.elts)+'）'
 if isinstance(node,ast.Call):return code(ast.unparse(node.func))+'（'+', '.join([fmt(q) for q in node.args]+[code(str(z.arg))+'='+fmt(z.value) for z in node.keywords])+'）'
 if isinstance(node,ast.BinOp):return fmt(node.left)+' '+type(node.op).__name__+' '+fmt(node.right)
 return code(s)
def funcscope(nn,pd):
 vals=[]
 while nn in pd:
  nn=pd[nn]
  if isinstance(nn,(ast.FunctionDef,ast.ClassDef,ast.AsyncFunctionDef)):vals.append(nn.name)
 return '.'.join(reversed(vals))
def run():
 pending={r['member']for _,r in rows('r15_b_reconciliation.tsv.gz')if r['state']=='需继续判读'};meta={(r['repo'],r['path']):r['license']for _,r in rows('r11_a_source_files.tsv.gz')};g=defaultdict(list);out={};answers=defaultdict(dict)
 raw={t:dict(rows(t))for t in ('r03_b_behaviour.tsv.gz','r03_b_final_units.tsv.gz')}
 dsl_more={'lane_idx':'取得当前线程的 warp lane 号','barrier_arrive':'向具名 barrier 报告到达；还需配对参与数和等待/完成机制','CopyBulkTensorTileG2SOp':'以 tensor map 从 global 向 shared 装载 tile，完成由目的端 mbarrier 记账','CopyBulkTensorTileS2GOp':'从 shared 将 tile 写入 global，跟踪 bulk group 完成后再复用源','LdMatrix8x8x16bOp':'warp 从 shared 读取 8×8 的 16 位矩阵片段到寄存器，重复数与转置取参数','StMatrix8x8x16bOp':'warp 把 8×8 的 16 位矩阵片段写入 shared，线程映射与转置取当前 atom','CopyG2SOp':'发起 global→shared 的线程级异步搬运，提交与等待由调用处显式安排','dice':'按 pattern 选择相应的嵌套 mode 以投影 tensor 或形状','warpgroup_reg_dealloc':'参与 warpgroup 降低寄存器预算，使同 CTA 其他参与角色可分配更多','warpgroup_reg_alloc':'参与 warpgroup 申请额外寄存器预算，需满足配套资源释放','recast_layout':'按新元素宽度重解释 layout，检查向量宽度和连续 mode','sym_int64':'把 64 位动态整数作为 DSL 编译签名的一部分','log2':'取以 2 为底的对数','log':'取自然对数','shape':'取得所选 tensor 或 mode 的逻辑形状','sync':'同步参与者；范围和到达契约取实际 pipeline 对象','make_swizzle':'由所选位段生成 swizzle 映射以重新分布地址','where':'对每个谓词元素从两组候选数据中选择','prefetch':'为之后的访问发出预取提示；命中率和时长必须另测','TensorSSA':'构造使用 SSA 值表示的寄存器 tensor','wait_group':'等待已提交的相应 warpgroup 异步组降至允许的在飞数','mbarrier_arrive_and_expect_tx':'在同一 phase 报告到达并增加预期事务字节，完成须满足两套计数','get':'从嵌套 shape/tuple 的指定 mode 提取子对象','fast_divmod_create_divisor':'为复用的除数预计算快速 divmod 所需参数','fence':'按所选 scope/proxy/warpgroup 建立指令顺序；该操作不等于完整线程会合','commit_group':'将本 warpgroup 此前发出的异步矩阵运算组成提交组','MmaF16BF16Op':'选择支持 FP16/BF16 的 warp 级 MMA atom，形状与累加类型由实例决定','warp_reduction_max':'在调用规定的活跃 warp 成员内求最大值','make_identity_layout':'按相同逻辑形状产生用于坐标识别的布局','E':'构造层级坐标的基向量','vote_ballot_sync':'按参与 lane 对谓词投票并返回位掩码','vote_any_sync':'只要参与 lane 中有一个谓词成立就返回真','product_each':'在每个指定层级分别求维度乘积','printf':'设备端格式化诊断，不提供计量','make_tiled_tma_atom_B':'用 B 操作数的分片、global 地址与 shared layout 构造 TMA 描述','make_tiled_tma_atom_A':'用 A 操作数的分片、global 地址与 shared layout 构造 TMA 描述'}
 field={'num_stages':'环形缓冲级数','producer_group':'生产参与组','consumer_group':'消费参与组','tx_count':'该阶段预期事务字节','barrier_storage':'屏障存储','cta_layout_vmnk':'参与 CTA 排布','defer_sync':'是否推迟初始化同步','cluster_shape':'cluster 形状','dtype':'元素表示','device':'放置设备','mode':'选择 mode','shape':'逻辑形状','stride':'步幅','assumed_align':'调用方承诺的对齐','num_threads':'参与线程数','barrier_id':'屏障编号'}
 for _,r in rows('r15_b_members.tsv.gz'):
  i=r['member'];p=r['path'];n=r['line'];k=r['kind'];v=r['normalized']
  if i not in pending:continue
  if r['input'] in raw:
   z=raw[r['input']][int(r['physical'])];p=p or z.get('source','');k=k or z.get('type','');n=n or z.get('start','')
  if not p.endswith('.py') or not n.isdigit() or not valid_license(meta.get((r['repo'],p),'')):continue
  g[r['blob'],p].append((i,r['repo'],int(n),k,r['op'],v))
 for (bl,p),rr in g.items():
  repo=rr[0][1]
  if '/prs/' in p or re.search(r'injection|jailbreak|exploit|scrubber|(?:^|/)(?:devcontainer|\.github|cmake|packaging)/',p,re.I):
   for i,*_ in rr:out[i]=('排除：宿主工程、第三方筛选或通用输出清洗，无独立 GPU 计算事实','')
   continue
  ls=source(repo,bl);nodes=defaultdict(list);parent={}
  try:tree=ast.parse('\n'.join(ls))
  except (ValueError,SyntaxError):continue
  for q in ast.walk(tree):
   if hasattr(q,'lineno'):nodes[q.lineno].append(q)
   for child in ast.iter_child_nodes(q):parent[child]=q
  for i,ri,n,k,op,v in rr:
   qlist=nodes.get(n,[]);sc='';msg='';tp='input';is_dsl=('cute' in p.lower() or k=='CuTe DSL operation' or 'quack' in p.lower());stack='cute-dsl' if is_dsl else 'cuda-cpp'
   if k in ('CuTe DSL operation','Python 工具/测试调用','reference check'):
    sym=v.split('；')[0].split(' ← ')[0].removeprefix('验证/计时入口 ');name=sym.split('.')[-1]
    astcalls=[no for no in qlist if isinstance(no,ast.Call)]
    exact=next((no for no in astcalls if ast.unparse(no.func)==sym),None)
    if exact is None:exact=next((no for no in astcalls if ast.unparse(no.func).split('.')[-1]==name),None)
    if exact:
     sc=funcscope(exact,parent);fullname=ast.unparse(exact.func);names=fullname.split('.');nm=names[-1]
     meaning=rule(nm) or dsl_more.get(nm) or (dsl.get(names[-2]) if nm=='create' and len(names)>1 else '')
     if nm=='fake_tensor':meaning='构造用于编译或测试的张量描述，实际输入仍要满足该 dtype 和 shape'
     if nm in ('randn','rand','zeros','zeros_like','ones_like','randint','tensor','empty','empty_like','arange'):meaning='生成测试输入或参照缓冲。'+{'randn':'此处使用正态随机值','rand':'此处使用均匀随机值','zeros':'此处以零初始化','zeros_like':'形状随参考 tensor 且以零初始化','arange':'以所给范围生成等差坐标'}.get(nm,'元素类型和维度按本次参数')
     if nm in ('pretty_str','printf','print_tensor','print_layout','set_name'):out[i]=('排除：此处只格式化/输出诊断名称或中间值；未形成 GPU 测量或数值合同','');continue
     if meaning:
      vv=[fmt(a) for a in exact.args]+[field.get(str(k0.arg),str(k0.arg))+' '+fmt(k0.value) for k0 in exact.keywords]
      if len(' '.join(vv))<950:msg=meaning+'。'+('本处传入 '+'，'.join(vv)+'。' if vv else '本接口在此不传数据实参。')
   elif k in ('参数或形状绑定','配置常量'):
    node=next((no for no in qlist if isinstance(no,(ast.Assign,ast.AnnAssign)) and no.value is not None),None)
    if not node:continue
    sc=funcscope(node,parent);lhs=ast.unparse(node.targets[0] if isinstance(node,ast.Assign) else node.target);val=node.value;calls=[q for q in ast.walk(val) if isinstance(q,ast.Call)]
    built=[]
    for q in calls:
     f=ast.unparse(q.func).split('.')[-1]
     if f=='MathInstruction' and len(q.args)>=5:
      a=q.args;built.append('指令形状 '+fmt(a[0])+'；A/B '+fmt(a[1])+' / '+fmt(a[2])+'，累加 '+fmt(a[3])+'，操作类 '+fmt(a[4])+('，数学操作 '+fmt(a[5]) if len(a)>5 else '')+('，scale 元素 '+fmt(a[6]) if len(a)>6 else ''))
     if f=='TileDescription' and len(q.args)>=6:
      a=q.args;built.append('CTA tile '+fmt(a[0])+'，流水级数 '+fmt(a[1])+'，warp 数 '+fmt(a[2])+'，数学指令 '+fmt(a[3])+'，计算能力区间 '+fmt(a[4])+' 至 '+fmt(a[5])+('，cluster '+fmt(a[6]) if len(a)>6 else ''))
    if built:msg='生成器将 '+code(lhs)+' 的候选配置设为：'+'；'.join(built)+'。它是可生成的配置集合；不证明每项已编译或实跑。';tp='configuration'
    elif isinstance(val,(ast.List,ast.Tuple,ast.Dict)) and re.search(r'layouts|tile_sched|alignment|scale|head_dim|cluster|tile_shape|aux_tensors|element_|dtype|data_type|extra_cuda_cflags|block_dim',lhs,re.I):
     text_=fmt(val)
     if len(text_)<500:msg='该版生成器/测试为 '+code(lhs)+' 提供的候选输入是 '+text_+'。实际分发使用其中哪一项仍要核调用者。';tp='configuration'
    elif isinstance(val,ast.Constant) and isinstance(val.value,str) and re.search('name|label|format|path|regex|pattern|link|file',lhs,re.I):
     out[i]=('排除：单纯的宿主显示名、路径或匹配串没有绑定 GPU 实参/执行结果','');continue
   elif k=='Python 的返回量':
    no=next((nd for nd in qlist if isinstance(nd,ast.Return) and nd.value is not None),None)
    if not no:continue
    sc=funcscope(no,parent);v0=no.value
    if isinstance(v0,(ast.JoinedStr,ast.Constant)) and (isinstance(v0,ast.JoinedStr) or isinstance(v0.value,str)) and re.search(r'emit|render|decl_|repr|__str__|name|format|suffix|codegen|backend/evt|schema|path|command',sc+' '+p,re.I):out[i]=('排除：该返回值生成代码拼写、文件名或宿主显示字符串；该表达式未独立规定运行时 GPU 结果','');continue
    if isinstance(v0,ast.Tuple) and all(isinstance(z,(ast.Name,ast.Attribute))for z in v0.elts) and re.search(r'gemm|tensor|attention|mma|layout|shape|cuda|scale|quant|dtype|stride|pipeline|kernel',sc+' '+p,re.I):msg='返回元组按顺序为 '+', '.join(fmt(q) for q in v0.elts)+'。解包时应保留每项的角色和次序，原位写回由相应函数合同另核。'
   if not msg:continue
   key=(sc,msg,bl,p,n);answers[stack,tp].setdefault(key,[]).append((i,ri))
 for (stack,tp),gg in answers.items():
  par=DSLOPS+'#stages' if stack=='cute-dsl' else CUDA+'#geometry'
  for j,batch in enumerate(chunks(sorted(gg.items()),80),1):
   pg='programming/'+stack+'/python-'+tp+'-and-runtime-arguments'+('-'+str(j) if len(gg)>80 else '')+'.md';o=[]
   for (sc,msg,bl,p,n),rs in batch:
    sid='python-'+sh(bl+p+str(n)+msg)[:14];o.append(region(pg,sid)+' '+code(sc or Path(p).stem)+'。'+msg+' [原调用]('+url(rs[0][1],p,n)+')')
    for i,ri in rs:out[i]=('已写：实际 Python AST 的参数、模板生成或返回合同',pg+'#'+sid)
   page(pg,'Python 调用 · '+('流水、张量和测试实参' if tp=='input' else '可实例化的 dtype 与 tile')+('（'+str(j)+'）'if len(gg)>80 else ''),'编译时类型、测试输入和设备实参具有不同作用。下列用固定源的实际参数判断可选变体。','\n\n'.join(o),par);sub(par,link(par,pg,real_title(pg))+'。')
 dump('r15_b_python_sites.tsv.gz','member disposition primary',([i,*v]for i,v in sorted(out.items(),key=lambda z:int(z[0]))))
if __name__=='__main__':run()
