"""固定 blob 的接口调用、模板参数及显式测试；输出自行归纳与证据坐标。"""
from collections import Counter, defaultdict
from pathlib import Path
import re, gzip
from r09_b_common import D, rows, writer, dump
from r03_b_source import Objects, POOL, CXX, valid_license

# Calls identify the role of the named primitive at this site. Existence and completion of GPU execution are separate.
RULES = [
('cuda','__syncthreads','参与 CTA 的线程在此会合并建立块内可见性；分支必须满足一致参与。'),
('cuda','__syncwarp','同步由 mask 指定的 warp lanes；收窄 mask 时须复查各参与 lane。'),
('cuda','__shfl_(?:down_|up_|xor_)?sync','warp shuffle 的 src、delta 或 XOR mask 决定取值 lane，参与掩码约束本次交换。'),
('cuda','__ballot_sync|__match_any_sync','以参与 mask 形成 warp 内的位掩码；后续计数或 leader 选择取决于哪些 lane 被置位。'),
('cuda','atomic(?:Add|Max|Min|CAS|Exch|Or|And|Inc|Sub)','对地址作原子读改写；同址争用、作用域及返回值的使用分别影响实现。'),
('cuda','cudaMemcpy(?:2D|3D|Peer)?(?:Async)?','该 CUDA runtime 调用提交数据拷贝；direction、bytes/pitch 和 stream 由调用实参决定。'),
('cuda','cudaMemset(?:Async)?','按字节填充目标区域，核初始化范围及 stream 顺序。'),
('cuda','cudaMalloc(?:Async|Host|Managed)?|cudaFree(?:Async|Host)?','本处申请或释放存储；异步版本按 stream 排序。计算热段须核申请所在位置。'),
('cuda','cudaFuncSetAttribute|cudaFuncGetAttributes','功能属性挂在具体 kernel 符号上；对动态共享内存或资源限额须核 attribute 枚举。'),
('cuda','cudaOccupancyMax(?:ActiveBlocksPerMultiprocessor|PotentialBlockSize|ActiveClusters|PotentialClusterSize)','占用率 API 的结果受函数、线程块、动态共享内存或 launch config 约束。'),
('cuda','cudaGetDeviceProperties|cudaDeviceGetAttribute|cuDeviceGetAttribute','按实际 device 与属性键查询；属性门禁可与编译 target 分别检查。'),
('cuda','cudaLaunchKernelEx(?:C)?|cudaLaunchCooperativeKernel|cuLaunchKernelEx','扩展或协作启动通过配置提交指定内核；cluster/协作门禁须核对应配置。'),
('cuda','cudaStream(?:WaitEvent|Synchronize)|cudaDeviceSynchronize','调用处建立 stream 依赖或等待完成；stream wait、host wait 和全设备等待具有不同范围。'),
('cuda','cudaEvent(?:Record|ElapsedTime|Synchronize)','用事件插入时间戳、等待或求差；窗口由同 stream 上两个记录位置确定。'),
('cuda','cuTensorMapEncodeTiled|cuTensorMapReplaceAddress','主机 tensor-map API 编码多维描述符或改地址；元素类型、维度、strides 和 box 一起决定可用性。'),
('cuda','cudaGetLastError|cudaPeekAtLastError|cudaGetErrorString','launch 返回与随后异步执行错误需分开检查；取错状态和格式化错误文字也是两种调用。'),
('cuda','__float2half(?:_rn)?|__float2bfloat16(?:_rn)?|__half2float|__bfloat162float','显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。'),
('cute','make_layout|make_shape|make_stride|make_layout_like|make_ordered_layout','shape/stride 确定逻辑坐标到偏移的映射。保持 shape 并不能证明两种 layout 等价。'),
('cute','cosize|size','逻辑 size 与存储映射 cosize 的含义不同；分配有 padding 的 buffer 需按实际 layout 核空间。'),
('cute','tile_to_shape|logical_divide|zipped_divide|tiled_divide|flat_divide|local_tile','由 tiler 或 tile 坐标把整体 layout/tensor 分成 tile；余块需按原逻辑尺寸谓词化。'),
('cute','local_partition|partition_[SDABC]|partition_fragment_[ABC]|tma_partition','按 TV 映射取线程或 TMA 分工后的子视图；输入、输出的 partition 必须属于同一 copy/MMA 映射。'),
('cute','make_tiled_copy(?:_[ABCDS])?|make_copy_atom|make_tma_atom|make_tma_copy','构造 copy atom 或 thread/value tiled copy，源目空间和 atom 的向量宽度需匹配。'),
('cute','make_tiled_mma|make_mma_atom|make_fragment_[ABC]','构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。'),
('cute','make_identity_tensor|elem_less|copy_if','边缘 tile 以逻辑坐标比较尺寸或使用相应谓词；核无效读、写及指令参与条件。'),
('cute','make_tensor_like|make_fragment_like|make_tensor|recast_tensor','构造 view、片段或重解释元素；保存的引擎、元素类型和 layout 决定存储归属与对齐。'),
('cute','composition|coalesce|complement|right_inverse|left_inverse','布局运算改变坐标空间的表示；复核所用 domain、stride 与逆映射的定义域。'),
('cute','warpgroup_arrive|warpgroup_commit_batch|warpgroup_wait|cp_async_wait|tma_store_wait','异步组发起、提交和等待有各自语义；必须核消费/覆盖 buffer 相对实际 wait 的位置。'),
('cute','producer_acquire|producer_commit|consumer_wait|consumer_release|producer_tail','pipeline 按 producer/consumer state 及 phase 轮转；满与空屏障、TMA 自到达及手动 commit 按所用类区分。'),
('cute','alloc_tmem|dealloc_tmem|relinquish_alloc_permit','处理 TMEM 生命周期；参与 CTA/warp、在飞操作与释放顺序依该组及规范核验。'),
('dsl','cute\\.(?:compile|jit|kernel)','DSL JIT 入口区分编译期参数、kernel 与宿主调用签名；持有 shape gate 和实际 target 构建两类证据。'),
('dsl','cute\\.arch\\.(?:thread_idx|warp_idx|block_idx|block_dim|elect_one|make_warp_uniform)','读取执行坐标或选择执行者；warp leader 与整个参与 warp 的集体操作需分别核对。'),
('dsl','(?:cute\\.)?(?:autovec_copy|copy_atom_call)|cute\\.(?:copy|gemm|make_copy_atom|make_tiled_mma)','DSL 按 operand 和 atom 形式发出 copy/MMA；检查 src、dst、accumulator 的分片。'),
('dsl','(?:cute\\.)?(?:from_dlpack|mark_layout_dynamic|mark_compact_shape_dynamic)','运行时张量到 DSL 类型的桥接保留对齐、动态尺寸和 layout 约束；编译输入必须能代表实参。'),
('test','(?:EXPECT|ASSERT)_(?:TRUE|FALSE|EQ|NE|NEAR|LE|GE|LT|GT)|(?:torch\\.testing|np\\.testing)\\.assert_(?:close|allclose|array_equal)','测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。'),
]
RULE_PATTERN = re.compile(r'(?<![\w.])(?:'+ '|'.join('(?P<R%d>%s)'%(i,pat) for i,(_,pat,_) in enumerate(RULES))+r')\s*(?:<[^;()\n]{1,120}>)?\s*\(')
PTX = re.compile(r'(?<![\w.])((?:tcgen05|wgmma|mma|ldmatrix|stmatrix|mbarrier|cp|barrier|clusterlaunchcontrol|redux|shfl|multimem|tensormap|setmaxnreg|fence|atom|ld|st|red|cvt|prmt|movmatrix|elect|mapa)\.[A-Za-z][A-Za-z0-9_.:]+)')
ALIAS = re.compile(r'\b(?:using|constexpr\s+(?:auto|(?:unsigned\s+)?int|bool|uint\d+_t))\s+(\w+)\s*=\s*(.+?);')
VALUE = re.compile(r'(?:[\w:]+::)*(?:Shape|Stride|GemmShape|Int|Layout|integral_constant|aligned_array|Array|tuple|ShapeMNK)?[\s<]*(?:[_]?(?:\d+)[uUlL]*|true|false)(?:(?:[<>,:_\s]|\d)+)[>]*$|(?:[\w:]+::)*(?:half_t|bfloat16_t|tfloat32_t|float_[a-z0-9]+_t|RowMajor|ColumnMajor|TensorOp|Sm\d+[af]?|OpClass\w+|Kernel\w+|float|double|int(?:8|16|32|64)_t|uint(?:8|16|32|64)_t|true|false|[0-9]+)[;]?$')
ATYPE = re.compile(r'(?:Tile|Cluster|Stage|Align|Element|Layout|Schedule|Accum|Shape|Vector|Threads|Repeat|Warp|Stride|Swizzle|Group|OpClass|ArchTag|kK|kM|kN)',re.I)
SASSERT=re.compile(r'\b(?:static_assert|CUTE_STATIC_ASSERT(?:_V)?)\s*\(\s*([^";]{1,130}?)(?:,\s*"|\)\s*;)')
PTEST=re.compile(r'\b(?:TEST(?:_F|_P)?|TYPED_TEST)\s*\(\s*(\w+)\s*,\s*(\w+)\s*\)')
ARCH=re.compile(r'(?i)(?<![a-z0-9])(?:sm[_-]?(?:[5-9]\d|1[012]\d)[af]?|compute[_-]?\d{2,3}[af]?|B200|B300|H100|H200|L20D|A100|GB300|RTX[ _-]?\d{4})(?![a-z0-9])')
NON={'actlize','hggc-samples','triton','triton-for-sail','tilelang','tvm','tvm-ffi','FlyDSL','aiter','composable_kernel','sailify','DeepGEMM-for-sail','FlashMLA-for-sail','flash-attention-for-sail','OpenCL-Headers','flash-linear-attention'}
GEN={'fmt','dlpack','libbacktrace','spdlog'}
NONGIT=re.compile(r'(^|/)(?:gluon|triton(?:_kernels)?|flydsl|tilelang|sail|aiter|rocm|amd|hip|composable_kernel|cutile|cute_tile)(?:/|$)',re.I)
ELIG={'已有结构化源码/合同或手册表，文意仍待复核','尚无结构化答复的技术候选','CUDA 标准库通用 API；GPU 专项事实待核'}
def norm(v):return re.sub(r'\s+',' ',v).strip()
def spans(v):
 seq=sorted(set(v));groups=[]
 for x in seq:
  if groups and x==groups[-1][1]+1:groups[-1][1]=x
  else:groups.append([x,x])
 return ','.join(str(x) if x==y else f'{x}-{y}' for x,y in groups)
def source_class(repo,path,stage):
 comp=repo.split('/')[-1]
 if stage not in ELIG:return stage
 if comp in GEN:return '通用依赖和互操作 ABI'
 if comp in NON or comp.startswith('actlize_') or NONGIT.search(path):return '非指定前端、平台或其编译器/测试工程'
 return '审核'
def scan(src,path,exclude):
 facts=defaultdict(list); ext=Path(path).suffix.lower()
 if ext not in CXX|{'.py','.ptx','.sass'}:return facts
 py=ext=='.py';cpp=ext in CXX;in_comment=False;docstring=None
 for n,ln in enumerate(src.splitlines(),1):
  if any(a<=n<=b for a,b in exclude):continue
  ln=ln.strip()
  if cpp:
   if in_comment:
    if '*/' not in ln:continue
    ln=ln.split('*/',1)[1];in_comment=False
   while '/*' in ln:
    a,b=ln.split('/*',1)
    if '*/' not in b:ln=a;in_comment=True;break
    ln=a+' '+b.split('*/',1)[1]
   ln=ln.split('//',1)[0]
  elif py:
   if docstring:
    if docstring in ln:docstring=None
    continue
   if ln.startswith(('"""',"'''")):
    q=ln[:3]
    if ln.count(q)<2:docstring=q
    continue
   ln=ln.split('#',1)[0]
  if not ln.strip():continue
  for m in RULE_PATTERN.finditer(ln):
   i=int(m.lastgroup[1:]);stack,pat,note=RULES[i];word=m[m.lastgroup]
   if stack=='cute' and word in ('size','cosize','composition','coalesce','complement') and 'cute' not in src[:6000].lower() and 'cute' not in path.lower():continue
   if cpp and ('"' in ln[:m.start()] and ln[:m.start()].count('"')%2):continue
   if cpp and stack=='dsl' or py and stack=='cuda':continue
   if py and stack=='cute':stack='dsl'
   facts[(stack,'API',word,note)].append(n)
  if ext=='.ptx' or '"' in ln or "'" in ln:
   for m in PTX.finditer(ln):
    op=m[1].rstrip('.:')
    if len(op)>100:continue
    facts[('ptx','PTX',op,'原 PTX 或字符串中出现该拼写。中缀、类型、地址空间与 CTA group 依此源；编译和运行另据。')].append(n)
  if cpp:
   for m in ALIAS.finditer(ln):
    key,v=m.groups()
    if ATYPE.search(key) and VALUE.fullmatch(v.strip()) and len(v)<92:
     facts[('cute' if 'cute' in path.lower() or 'cutlass' in path.lower() else 'cuda','绑定',key+' = '+norm(v),'此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。')].append(n)
   for m in SASSERT.finditer(ln):
    p=norm(m[1])
    if re.search(r'(==|!=|<=|>=|%|is_same|is_static|is_rmem|is_smem|rank|sizeof|is_base_of)',p) and '<literal>' not in p and len(p)<100:
     facts[('cuda','编译门禁',p,'该处模板要求这个布尔表达式为真。到相同作用域核约束，不推出所有硬件配置的限制。')].append(n)
   for m in PTEST.finditer(ln):
    facts[('cuda','测试定义',m[1]+'/'+m[2],'固定源码声明此测试配置；输入与预期回 test body。')].append(n)
 return facts
def main():
 locks={r['repo']:r for _,r in rows('r09_b_h1_locks.tsv')}
 masks={}
 for _,r in rows('r03_b_mixed_frontends.tsv'):
  masks[r['blob']]=[tuple(map(int,k.split('-'))) for k in r['function_lines'].split(',')]
 src_cache={};group=Counter();facts_counts=Counter();byrepo=defaultdict(Counter);objects={};nextnum=2
 with gzip.open(D/'r11_a_source_files.tsv.gz','wt',compresslevel=4) as sf,gzip.open(D/'r11_a_source_facts.tsv.gz','wt',compresslevel=4) as ff:
  files=writer(sf,'r9_row repo rev path blob R3_stage R11_disposition source_facts_span physical_lines_checked target_spelling_in_path license H4_owner')
  out=writer(ff,'id stack kind technical_subject reading_rule fixed_repo path blob line_intervals license source_line_check')
  for i,r in rows('r09_b_h1_paths.tsv.gz'):
   repo,path,oid,license,stage=(r[k] for k in ('repo','path','oid','file_license','R3_stage'))
   sc=source_class(repo,path,stage);target=','.join(dict.fromkeys(ARCH.findall(path)));num=0;span='';owner='R11A';descr=sc
   if sc in ('审核','非指定前端、平台或其编译器/测试工程','通用依赖和互操作 ABI'):
    key=(oid,license,sc)
    if key in src_cache:span,num,descr=src_cache[key];descr='同 blob/许可/适用域归并；'+descr
    else:
     if repo not in objects:objects[repo]=Objects(POOL/repo)
     src=objects[repo].read(oid);num=len(src.splitlines())
     if sc=='审核':
      extract=scan(src,path,masks.get(oid,[])) if valid_license(license) else {}
      if extract:
       start=nextnum
       for (stack,kind,subject,rule),lines in extract.items():
        out.writerow([f'S{nextnum-1:07}',stack,kind,subject,rule,repo,path,oid,spans(lines),license,'原 blob（排函数 mask 与注释）；编译/实机另查'])
        nextnum+=1;facts_counts[stack,kind]+=1
       span=f'{start}-{nextnum-1}';descr='具名调用/类型/断言：可逐行查实际合同'
      elif not valid_license(license):descr='文件许可不足；仅原址';owner='R12B'
      elif Path(path).suffix.lower() in ('.md','.rst','.txt'):descr='叙述/手册/作者表；按定版专题与逐仓补记'
      elif Path(path).suffix.lower()=='.py':descr='宿主、生成器或其他 Python 实现；逐仓及关系组保留实际符号'
      else:descr='通用声明、其他实现或构建项；逐仓及关系组保留实际实参/上下文'
     src_cache[key]=span,num,descr
   if sc in {'rights-location','eula-location','locator-only','asset'}:owner='R12B'
   if sc in {'hardware-A','non-target-check'}:owner='R10A/B（独立硬件或计量）'
   if sc=='migrated-record':owner='R11A 逐记录，工具 R11B'
   group[descr]+=1;byrepo[repo][descr]+=1
   files.writerow([i,repo,r['rev'],path,oid,stage,descr,span,num,target,license,owner])
 for ob in objects.values():ob.close()
 dump('r11_a_source_stats.tsv','group kind items',[(a,b,n) for (a,b),n in sorted(facts_counts.items())]+[('文件',k,n) for k,n in group.items()])
 print('facts',nextnum-2,'entries',sum(group.values()),'distinct scopes read',len(src_cache))
if __name__=='__main__':main()
