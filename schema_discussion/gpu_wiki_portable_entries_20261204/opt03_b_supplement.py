# Supplementary independent engineering decisions.
def before_publish():
 import ast
 # Runtime guard matrix including compound paths; if two guards share a branch each is required independently.
 gatefile=next(p for p in primary if p.endswith('/flashinfer-input-errors.md'))
 vals=[];body=lines_by_file[gatefile];group=op=''
 for line in body:
  if line.startswith('## '):group=line[3:].strip()
  opm=re.search(r'<summary>(.*?)</summary>',line)
  if opm:op=html.unescape(opm[1])
  if not line.startswith('-') or not A.search(line) or not ('须分别满足' in line or '会抛' in line):continue
  prefix=line[:A.search(line).start()]
  outerpart=prefix.split('，须分别满足')[0].split('，以下任一')[0]
  conditions=re.findall(r'<code>(.*?)</code>',outerpart)
  outer=' AND '.join('('+sn(c)+')' for c in conditions if not c.endswith('Error')) or '进入该调用'
  exc=re.search(r'会抛 <code>([^<]+)',prefix); predicate='满足时抛 '+exc[1] if exc else '必须为真'
  for frag,term in re.findall(r'<a id="([^"]+)"></a><code>(.*?)</code>',line):
   val=(group,op,outer,predicate,sn(term))
   if val not in vals:vals.append(val)
   dec[gatefile,frag]=(50032,'host-guards','data','具名 wrapper 的外层分支、失败或必须满足的独立谓词。')
 file=asset_for(50032,'flashinfer-guards')
 write_table(P/file,['routine_group','operation','active_branch','test','expression'],vals)
 add(50032,'FlashInfer 页表、稀疏索引与 dtype','FlashInfer 0cb2bc9b 的 DSv4 sparse MLA 要 head_dim=512，头数属于 {8,16,32,64,128}，稀疏索引 int32、末轴至少 128 且整除 4。宽 127 和 130 分别违反下界和对齐，132 只通过这两项。SM90 的 fp8_blockscale_gemm_sm90 还需二维 input/weight、K 对齐 BLOCK_SIZE；输入已是 FP8 时，缺 input_scale、scale 是 BF16 或位于异设备均被拒。按函数检索 '+md(50032,'完整条件矩阵',file)+'。active_branch 中各外层条件须同时满足，然后按 test 判 expression 的真假。',anchor='host-guards')
 netfile=next(p for p in primary if p.endswith('/communication-source-inputs.md'))
 env={}
 for line in lines_by_file[netfile]:
  keys=A.findall(line)
  for accessor,key,default in re.findall(r'NCCL_PARAM\(\s*(\w+),\s*["\x27]([\w]+)["\x27],\s*([^()]+?)\)',html.unescape(line)):
   if not re.fullmatch(r'[-\w\s*+()/]+',default):continue
   env[(key,default.strip(),accessor)]=None
   for a in keys:dec[netfile,a]=(50029,'environment','data','注册的环境键、默认值及访问器收在本地表。')
 file=asset_for(50029,'environment')
 write_table(P/file,['environment','default','accessor_suffix'],[('NCCL_'+k,v,a) for k,v,a in sorted(env)])
 add(50029,'环境选项的默认值','NCCL_PARAM 的三个参数是访问器后缀、环境键后缀、默认值。此版未设置 NCCL_IB_DISABLE 时取 0，NCCL_IB_MERGE_NICS=1、NCCL_IB_MERGE_VFS=1、NCCL_GIN_ENABLE=1；NCCL_GIN_TYPE 默认 −1。负值常留给后续选择，具体含义仍由消费者决定。IB merge 被禁用而要求合并多个 NIC 时不能沿该虚拟设备配置继续。'+md(50029,'网络、拓扑和协议的各键值',file),anchor='environment')
 # Actual compiler/dispatcher observations that have no convenient emitted benchmark.
 add(60019,'logical_divide 与 logical_product','以紧凑一维 A=(4:1)、B=(2:1) 作 logical_product，可构造 tile 内 4 项与外层 2 份的 8 项紧凑域，偏移 a+4b。对相同 8 项重新按 4 划分，logical_divide 的域分成 (块内,块号)。组合布局时先代入内层的坐标映射。例如把内层步长改成 2、起点取 1，再经外层步长 3，局部坐标 0,1,2 对物理位置 3,9,15。',anchor='products')
 add(60017,'主序 trait 如何改变 scale 与 pipeline','在具名 Hopper epilogue 里，是否为 major<0,NonVoidStrideScale>() 决定 SmemLayoutScale 的 Step 顺序。实际 operand stride 决定连续轴，再决定 shared 的坐标模式。另一 mainloop 的 MainloopPipelineV 仅在 !Transpose_V 且 Use_TMA_KV 时选 PipelineTmaAsync，否则取 PipelineAsync<kStages>。给 Transpose_V 单独翻值，可在相同元素类型下验证分派。',anchor='selected-traits')
 add(60020,'两个操作数的 fragment 可以采取相反主序','mma_complex_tensor_op 的 SourceFragmentLayout 在 Operand::kA 下用 ColumnMajor，在 Operand::kB 下用 RowMajor。两个 fragment 占相同数量的寄存器仍会从相反方向恢复矩阵；分别追 A、B 的 lane 内索引，再同一热坐标核乘积。',anchor='operand-major')
 add(60021,'由输出树确定副作用写入','Sm90SplitTreeVisitor 先产生公共 frg_input，所有辅助树和主输出树各读一次。输入 [-2,3]、辅助存激活前、主树 ReLU 时，Aux 应为 [-2,3] 而 D 为 [0,3]；让 Aux 的 store 订阅主树结果会丢失负数。',anchor='aux-store')
 add(70006,'数值打包的独立判例','令 x=(1.5,−2)、y=(2,4)、z=(1,10)。逐 lane 的 FMA(x,y,z) 为 (4,2)；水平归约 x·y 则是 −5。把两组数各换到另一 lane 时两项输出随之交换，归约标量保持。单个 64 位 pair 的两个 F32 槽需检查各自输出，显式 recast 不会自动执行转换或横向加法。',anchor='lane-pairs')
 add(50030,'两次调用与含初值的 scan','InclusiveSum 对 [2,3,5] 写 [2,5,10]；ExclusiveSum 将 0 作为初值写 [0,2,5]。先准备 3 项输入/输出与 stream，再以空 workspace 调用对应 DeviceScan 取得 bytes，cudaMalloc 至少该字节数，用相同参数再调用，等待 stream 后比较三个位置。元素数为 3，临时存储按字节分配。',anchor='scan')
 add(90003,'跨卡 opcode 的整数与浮点归约','SM90 的 warp 整数 AND/OR/XOR/SUM/MIN/MAX 可落 REDUX，SM100+ 整数 max/min 也可见 CREDUX。B300 的 redux.sync.max.f32 在 generic sm_103 被拒，具体支持要看 family/specific 目标、工具版和同一模块；H100 的整数 REDUX.MAX.S32 是另一目标。指令拼写、依赖链 latency 与每周期 warp 指令数须分别计量。',anchor='redux')
 add(40008,'四个关键指标未采到','该报告 raw 未给 dram__bytes.sum、dram__bytes_read.sum、dram__bytes_write.sum 和 sm__warps_active.avg.pct_of_peak_sustained_active。给自己的 .ncu-rep 可用 ncu --import my.ncu-rep --page raw --csv --units base 导出，按实际表头找键。缺键不能填 0；SM/DRAM/memory 三个 sustained 峰值百分比都不能恢复缺失的总量。',anchor='missing-counters')
 add(50002,'区别三条调用的观察对象','BF16/FP16 可用调用前填 NaN 的 out、LSE 接收缓冲。分别切 return_lse，再检查缓冲被改写和 Python 返回对象。逐 token/head FP8 只提供 out，修改第二个 token 的 V scale 只应改变相应 PV 贡献，归一化分母保持原值。对每个 head 分别改变尺度能检出错误广播。',anchor='fp8-visible-output')
# Table / title cleanup with optional source links removed at publication, preserving measured fields and the versioned API.
before_publish()


# Hold the suite's input-interpretation rules beside the measured cases.
for p,ls in lines_by_file.items():
 n=primary[p]
 if 40011<=n<=40016:
  for j in ([6,43] if n==40015 else [6]):
   if j>=len(ls):continue
   l=ext.sub('',ls[j]);l=re.sub(r'原测量器','测量器',l).replace('原 manifest','实验配置').replace('公开 manifest','候选集合').replace('自己的 manifest','该项实验配置').replace('作者的测量','对应启动').replace('表内','以下')
   add(n,'形状轴、默认参数与测量器',l.strip(' ·。')+'。',anchor='suite-inputs' if j==6 else 'asymmetric-lengths')
# Preserve calibrated historical model fields as model inputs, with no source lookup keys.
modelpath=next(p for p in primary if p.startswith('programming/sass/'))
modelrows=[];on=False;heading=''
for l in lines_by_file[modelpath]:
 if l.startswith('#'):
  heading=l.lstrip('# ').strip();on=False
 if l.startswith(('| 输入或具名对象','| 对象 |')):on=True;continue
 if not l.startswith('|'):on=False;continue
 if not on or not A.findall(l):continue
 v=split(l)
 if len(v)!=2:continue
 v=[ext.sub('',noanchors(x)).strip().replace('`','') for x in v]
 v[1]=re.split('作者交叉来源|原键|q:|关联回查',v[1])[0].strip(' ·、；')
 if len(v[1])<2 or bad.search(' '.join(v)) or re.search(r'query|DAG|推导入口|reader_cmd',v[1],re.I):continue
 # The public table distinguishes classified operands / architecture model and units from observations.
 modelrows.append([heading,*v])
 for a in A.findall(l):dec[modelpath,a]=(90003,'model-fields','data','保留具名模型字段、原值与其量纲； private key 和程序查询删除。')
mfile=asset_for(90003,'instruction-model')
write_table(P/mfile,['scope','operand_or_field','model_value_and_units'],modelrows)
add(90003,'模型输入、单位与边界','例如 M128/N128/K64 的 block-scale 模型项为 64.0 cyc/MMA，scale 占 4 个 TMEM 列，读 scale 与读 accumulator 争用的模型标志为 false。它们分别度量 issue 周期、存储列和模型开关。'+md(90003,'按指令或字段查模型值',mfile)+' 保留吞吐、关联指令、资源、标志与已知缺项。模型的 stall 分类与 NCU 的动态采样应按各自分母解释。',anchor='model-fields')
# Standalone metric aliases: exact key is required even where a real report has a missing value.
textsrc=(D/'opt01_b_ncu_classifier.py').read_text()
import ast
dictionary=next(ast.literal_eval(x.value) for x in ast.parse(textsrc).body if isinstance(x,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='METRICS' for t in x.targets))
names={'blocks':'grid','sms':'sm_count','load_sectors':'sectors','load_reqs':'requests','store_bytes_per_sector':'st_bytes_ratio','long_scoreboard':'long_sb','dram_read':'dram_rd_pct','fma':'fma_pct','tensor':'tc_pct','atom_sectors':'atom','red_sectors':'red','short_scoreboard':'short_sb','theoretical_occ':'theoretical_occ','achieved_occ':'achieved_occ','barrier':'barrier','regs':'regs','fp64':'fp64','active_lanes':'active_per_warp','sm':'sm_throughput','mem':'mem_throughput','local_loads':'local_ld','local_stores':'local_st'}
add(40004,'输入名与计数范围','各谓词的简写与下列 raw metric 对应。查询工具返回的缺项应保留缺失状态。\\n\\n'.replace('\\n','\n')+tabletext(['指标含义 / 规则简写','NCU metric 名'],[[k+(' / '+names[k] if k in names else ''),'`'+v+'`'] for k,v in dictionary.items()]),anchor='metric-names')

specials={}
pf=next(p for p in primary if p.endswith('/attention-and-gemm-dispatch.md'))
for i,l in enumerate(lines_by_file[pf]):
 if not l.startswith('|') or not A.search(l):continue
 vv=[html.unescape(v) for v in re.findall(r'<code>(.*?)</code>',l)]
 if not vv or not re.fullmatch(r'run_mha_(?:fwd|bwd)[\w_]*',vv[0]):continue
 fn=vv[0]
 for v in vv[1:]:
  if ' @ ' not in v:continue
  arg,guard=v.split(' @ ',1)
  if '；x 取 ' in guard:
   guard,nums=guard.split('；x 取 ',1);args=[arg.replace('〈x〉',num) for num in nums.split('、')]
  else:args=[arg]
  for ar in args:
   if any(x in ar for x in ('…','〈','〉')) or len(guard)>380:continue
   specials[(fn,ar.replace('、',', '),guard)]=None
   for a in A.findall(l):dec[pf,a]=(50031,'instantiations','data','主机或设备编译分支所列的模板输入与开关。')
ff=asset_for(50031,'flashattention-specializations')
write_table(P/ff,['entry','template_operands_in_order','active_compile_condition'],sorted(specials))
add(50031,'可编译的形状与宏组合','在 '+md(50031,'FlashAttention 特化矩阵',ff)+' 中按 entry 的 fwd/bwd 和模板实参筛选。run_mha_fwd_ 的有序输入包含架构、元素类型、QK/V 两个 head_dim，以及该签名的 split、paged、softcap、PackGQA 开关。宏谓词中所有条件要同时满足，变量 Arch 或 Split 仍是该层模板参数。SM90 的 QK=64 配 V=256 或 512 是两种形状，不能只按 64 查到一行就将 V 固定为 64。',anchor='instantiations')

# Compact lookup for concrete integer/type choices in named public template specializations.
# Distinct receiver sets stay attached to their original field and value.
bindings=defaultdict(lambda:defaultdict(lambda:[set(),set()]))
for p,ls in lines_by_file.items():
 if not p.startswith('programming/'):continue
 srcset=''
 for i,l in enumerate(ls):
  if not l.startswith('|') or not A.search(l):continue
  vv=[html.unescape(v) for v in re.findall('<code>(.*?)</code>',l)]
  if len(vv)!=3 or len(split(l))!=3:continue
  a=A.search(l)[1]
  if not a.startswith(('binding-','variant-')):continue
  field,value,rcv=vv
  if not re.search(r'align|width|stage|register|thread|cta|warp|instructionshape|mma|tile|major|layout|scale|stride|shared|elementsperaccess|iterations|kcount|element[abcd]|epilogue|opclass|vector|mask',field,re.I):continue
  if len(field)>64 or len(value)>125 or len(rcv)>500 or re.search(r'〈|〉|…|\bdecltype|\.\.|::type$|^typename |若 |原|^〈',value):continue
  if not re.search(r'\d|RowMajor|ColumnMajor|Array|Transpos|TileShape|kElementsPerAccess|OpClass|Pipeline|DirectStore|LinearCombination|false|true|Stride|Layout|half_t|float|int32',value,re.I):continue
  if not rcv or not re.search('[a-zA-Z][a-zA-Z_]',rcv) or any(bad.search(x) or sensitive.search(x) for x in (field,value,rcv)):continue
  n=paths.get(M[p,a]['new_path'])
  if not n or n<50000:continue
  a1,a2=bindings[n][(field,value)];a1.update(rcv.split('；'));a2.add((p,a))
for n,bins in sorted(bindings.items()):
 if not bins:continue
 rows=[[f,v,' / '.join(sorted(st[0]))] for (f,v),st in sorted(bins.items())]
 fn=asset_for(n,'type-selections')
 if len(rows)>=10:
  write_table(P/fn,['field','value_or_expression','implementations'],rows)
  b='按 '+md(n,'字段、值和具名实现',fn)+' 的三列一起检索。每项只适用于 implementations 所列的特化；例如元素数需乘元素位宽才能换成字节，stride 的单位随该视图的元素解释。相同字段名在别的 kernel 可取其他值。'
 else:b=tabletext(['字段','值或计算式','具名实现'],[['`'+y.replace('|','&#124;')+'`' for y in row] for row in rows])
 add(n,'特化中的字段取值',b,anchor='type-selections')
 for _,(_,ks) in bins.items():
  for k in ks:dec[k]=(n,'type-selections','data','该字段值与所列 receiver 的组合被保留；同值接收者汇合。')

# PTX typed enums are input lists, not code excerpts.
wrapper_path=next(p for p in primary if p.endswith('/wrapper-parameter-checks.md'))
enumrows=defaultdict(list)
for l in lines_by_file[wrapper_path]:
 if not l.startswith('|') or not (af:=A.findall(l)):continue
 v=split(l)
 if len(v)<3 or not af[0].startswith('allow-'):continue
 a=af[0];name,par,allowed=[cell(y).strip('`').strip() for y in v[:3]]
 if not name or not par or not allowed:continue
 if re.search('tcgen05_(?:mma|mma_ws)',name):n=80001 if 'block' in name else 80005
 elif re.search('tcgen05_(?:alloc|dealloc|ld|st|cp|commit|wait)',name):n=80007
 elif re.search('fence|barrier|bar_sync|mbarrier|atom|red_|clusterlaunchcontrol',name):n=80004
 elif re.search('cvt|redux|multimem_red',name):n=80006
 else:n=80003
 enumrows[n].append((name,par,allowed))
 for a in af:dec[wrapper_path,a]=(n,'enum-operands','data','该具名 wrapper 的参数与准入枚举字面值保留。')
for n,rows in enumrows.items():
 fn=asset_for(n,'wrapper-enums');write_table(P/fn,['wrapper','argument','accepted_values'],sorted(set(rows)))
 add(n,'包装器接受的操作数枚举','按 '+md(n,'具名 wrapper、参数与允许值',fn)+' 同时匹配函数名和 argument。只有该特化接受的值才可代入；例如目的空间、CTA group、kind 或 scope 是各自独立的约束。这里的 C++ 枚举集合不代替对应目标 ptxas 对整条指令的检查。',anchor='enum-operands')

# Context for non-square and variable-length comparison tables.
for p,ls in lines_by_file.items():
 if Path(p).stem!='attention-measurement-windows':continue
 hs=''
 for i,l in enumerate(ls):
  if l.startswith('## '):hs=l[3:].strip()
  if i>38:break
  if hs=='Wrapper 与 kernel-only' and l.startswith('以下均是'):
   add(50010,'Lightning Attention 的两种计时','H=64、D=128、BF16、T=1 的 decode 比较中，数对前项为 kernel-only、后项为完整 wrapper，单位均为 µs。GB300 的 B=1 约从 11 到 15 µs；B=256 时独立计时的读数可反向，不可用逐格差定义固定 host 开销。',anchor='wrapper-window')
  if hs.startswith('K-last') and ('V-last' in l and '##' not in l):
   para=blockclean(l)
   if para:add(50010,hs,pronounce(para),anchor='state-major')

add(40002,'从自己的 CSV 恢复五个 capture','先按设备、context、算子和输入形状选中一个 case。若原 CSV 是“一行一个 metric”，先只保留 gpu__time_duration.sum；若是“一行一个 kernel 多个指标”，取该列并读单位行。将 ns 原样、µs 乘 1000、ms 乘 1,000,000，整理成三列 capture、launch、ns。launch 用本 capture 内唯一的 (range_id,action_id) 编码，当同一请求需要包含多个 range 时两项都要保留。每个 launch 只出一行，重复指标或另次运行不能叠加。\\n\\n'.replace('\\n','\n')+'```python\n'+"""import csv
from collections import defaultdict
from decimal import Decimal
from statistics import median

def median_capture(rows):
    totals, seen = defaultdict(Decimal), set()
    for row in rows:
        key = row["capture"], row["launch"]
        ns = Decimal(row["ns"])
        if key in seen or not ns.is_finite() or ns < 0:
            raise ValueError("duplicate launch or invalid duration")
        seen.add(key)
        totals[key[0]] += ns
    if len(totals) != 5:
        raise ValueError("select exactly five captures of one case")
    return median(value / 1000 for value in totals.values())

# selected.csv 的第一行是 capture,launch,ns
with open("selected.csv", newline="") as source:
    print(median_capture(csv.DictReader(source)), "µs")
""" +'```',anchor='user-csv')

