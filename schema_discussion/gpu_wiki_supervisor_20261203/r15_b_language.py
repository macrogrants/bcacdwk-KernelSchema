from r15_b_common import *
from r15_b_assert import source,url,area
from r15_b_syntax import cpp,enclosing,tx
from r15_b_conditions import contract_bool
from r15_b_source_qc import original,builder
from r15_b_alias_more import args,describe
from r03_b_source import valid_license
import ast,bisect
classroles={'Layout':'用逻辑坐标计算实际偏移','Stride':'指定各坐标轴单位步长','Shape':'构造层级的形状','Thread':'选择 CTA/warp 内的参与者映射','Tile':'计算或选择参与的 tile','Copy':'选择 global/shared/TMEM 搬运及目标 fragment','Mma':'选择阶段中的矩阵乘加组成','MMA':'选择阶段中的矩阵指令','Tensor':'将元素、存储和布局组合成 tensor','Output':'选择回写表示和访问方式','Input':'绑定消费的输入表示','Scale':'决定缩放表示或分组','Element':'决定输入、中间或输出的元素类型','Accumulator':'持有累加值','Iterator':'选择相邻与跨步访问方式','Fragment':'选择每线程/warp 寄存器片段','Schedule':'设置任务调度','Kernel':'封装可发射的 kernel 类型','Policy':'选择主循环或 epilogue 策略','Stage':'选择缓冲级数','Cluster':'固定或推导 cluster 维数','Barrier':'为生产/消费阶段选择屏障','Pointer':'绑定地址空间或指针表示','Coord':'保持多维逻辑坐标','Desc':'描述缓冲区或矩阵描述符','Functor':'确定调用的数值操作','Epilogue':'控制回写和归约','Mainloop':'控制乘加主循环','op_type':'选择运算类型','Params':'将 host 参数转换为本 kernel 可消费的配置'}
def attrs(q):return [z for z in ast.walk(q) if isinstance(z,ast.Call)]
def signature(line):
 return re.findall(r'\b(?:cutlass::|cute::|cuda::|std::)?[A-Za-z_][\w:]*',line)
def codeholder(k,v):
 if '::' in v and len(v)<100 and re.fullmatch(r'(?:typename\s+)?[\w:]+',v):
  a=v.removeprefix('typename ').split('::');return code(k)+' 在编译时由 '+code('::'.join(a[:-1]))+' 的 '+code(a[-1])+' 决定，当前声明没有再固定布局或元素数。'
 fn=next((x for x in ['tile_to_mma_shape','tile_to_shape','make_tiled_copy','make_layout','make_shape','partition','make_tensor','composition','logical_divide','size','recast_layout','append'] if x+'(' in v),'')
 if fn:
  sm={'tile_to_mma_shape':'把基础 atom 布局铺到选定的 MMA 几何','tile_to_shape':'重复基础布局直至给定 shape','make_tiled_copy':'由 atom 和线程/值布局构造搬运映射','make_layout':'组合坐标嵌套、原布局与步长','make_shape':'组装嵌套 shape','partition':'按映射取分片','make_tensor':'把存储与布局合成 view','composition':'复合坐标映射','logical_divide':'将布局按给定 tiler 分解','size':'计算所选 mode 大小','recast_layout':'对新的元素表示重解释布局','append':'追加层级或阶段维'}[fn]
  # Keep the values on which the expression actually depends; the complete spelling stays in the fixed source.
  ar=list(dict.fromkeys(re.findall(r'\b(?:SmemLayoutAtom\w*|CtaShape\w*|TileShape\w*|ClusterShape\w*|Stages\w*|StageCount\w*|_\d+|Stride\w*|TiledMma\w*|Element\w*|MmaTile\w*|Swizzle|Shape\w*|Layout\w*|[A-Z]\w*_[A-Z]+)\b',v)))
  if ar:return code(k)+' 通过 '+code(fn)+' '+sm+'。参与该映射的实参包括 '+', '.join(code(z) for z in ar)+'；它们改变时须重新检查分区与底层空间。'
 z=args(v)
 if z and any(t in k for t in classroles) and len(v)<500:
  cls,par=z;use=next(n for t,n in classroles.items() if t in k);vals=[code(a) for a in par if a.strip() and len(a)<95]
  if vals and len(vals)==len(par):return code(k)+' 通过 '+code(cls)+' '+use+'，模板实参按此版声明的顺序为 '+', '.join(vals)+'。'
 return ''
def compile_fixture(ls,n,namespace):
 snippet=''
 for i,l in enumerate(ls[n-1:n+75]):
  snippet+=' '+l.split('//')[0]
  if ';' in l and i>0:break
 m=re.search(r'\b'+re.escape(namespace)+r'(?:_[A-Za-z]+)?\s*<([^;]*?)>\s*\(',snippet)
 if not m:return ''
 return ' '.join(m[1].split())
def run():
 pend={r['member'] for _,r in rows('r15_b_reconciliation.tsv.gz') if r['state']=='需继续判读'};info={(r['repo'],r['path']):r['license']for _,r in rows('r11_a_source_files.tsv.gz')};raw={t:dict(rows(t))for t in ['r03_b_residual_facts.tsv.gz','r03_b_final_units.tsv.gz','r03_b_behaviour.tsv.gz']};gr=defaultdict(list);out={};shelf=defaultdict(dict)
 for _,r in rows('r15_b_members.tsv.gz'):
  i=r['member'];p=r['path'];repo=r['repo'];n=r['line'];k=r['kind'];v=r['normalized'];z={}
  if i not in pend:continue
  if r['input'] in raw:
   z=raw[r['input']][int(r['physical'])];k=k or z.get('type','');p=p or z.get('source','');n=n or z.get('hit_line');v=v or z.get('technical_operands','')
  if not n or not n.isdigit() or not p or not valid_license(info.get((repo,p),'')):continue
  gr[r['blob'],p].append((i,repo,int(n),k,v,r['op'],r['scope'],z))
 for (bl,p),rr in gr.items():
  repo=rr[0][1];ls=source(repo,bl);tree={};parent={};py=p.endswith('.py')
  if py:
   try:
    tree=defaultdict(list);root=ast.parse('\n'.join(ls))
    for z in ast.walk(root):
     if hasattr(z,'lineno'):tree[z.lineno].append(z)
     for child in ast.iter_child_nodes(z):parent[child]=z
   except (SyntaxError,ValueError):pass
  for i,repo,n,k,v,op,sc,z in rr:
   text1='';ln=ls[n-1].strip();sc=sc.split(' / ')[0];type_='implementation';stack='cute-dsl' if py and re.search('cute|quack',p,re.I) else 'cute-cpp' if re.search(r'(?:^|/)cute/',p) else 'cuda-cpp'
   if '/prs/' in p or re.search(r'injection|jailbreak|exploit|/scrubber',p,re.I):out[i]=('排除：第三方转述或独立于 GPU 实现的工程材料','');continue
   if k in ('编译期类型绑定','编译期类型门类'):
    key=v.partition(' → ')[0];ex=original(repo,bl,n,key,ls)
    if ex:
     text1=builder(ex,key) or describe(key,ex) or codeholder(key,ex);type_='types'
     if not text1 and (re.fullmatch(r'(?:typename\s+)?[a-zA-Z_]\w*_?',ex) and re.search(r'(?:_type|Type|type|Result|Self|self|base|T_|value_type|reference|pointer|iterator)',key)):
      out[i]=('归并语法：声明仅为未实化的模板形参或普通类内关联命名；没有新的设备数值/空间约束','');continue
   elif k=='具名类型关系':
    key=z.get('symbol') or sc;ex=z.get('value') or v
    if any(s in p for s in ('libcudacxx/std/','cuda/std/')) and not re.search('atomic|barrier|thread_scope|global|shared|warp',ex,re.I):out[i]=('排除：C++ 标准类型的别名、算术/比较类型，无设备特有条件','');continue
    text1=describe(key,ex) or codeholder(key,ex);type_='types'
   elif k in ('函数返回式','Python 的返回量'):
    val=z.get('value',v);fn=z.get('symbol',sc)
    if re.fullmatch(r'(?:self\.)?[A-Za-z_]\w*|\*?this|[&*]?[_A-Za-z]\w*|!?\d+[uUlL]*',val) or ('return' in ln and re.match(r'return\s+(?:self\.)?[A-Za-z_]\w*\s*[;]?(?:\s*//|$)',ln)):
     out[i]=('归并语法：此抽取项只把既有局部变量、成员、布尔或状态码返回；返回前的计算/门禁单独审定，裸 return 不新增 GPU 命题','');continue
    if len(val)<135 and '<literal>' not in val and re.search(r'(?:\*|/|%|>>|<<|\+|\[|>=|<=|==)',val):
     if re.search('warp|tile|stage|elem|thread|batch|grid|smem|cluster|mbarrier|iter|stride|layout|offset|align|reg|cast|half|float|f16|int4|row|column|col|idx|index|address',fn+' '+val,re.I):text1='返回 '+code(fn)+' 中的 '+code(val)+'。'+('该表达式计算地址/下标，改变步幅、坐标或元素表示应重新检查访问边界。' if re.search('offset|idx|stride|index|address',fn+' '+val,re.I) else '调用者消费的是此函数返回的表示，在后续阶段发生的类型转换或取整另核。')
   elif k in ('显式特化参数','API 参数声明','原 API 的参数声明'):
    subj=(z.get('symbol') or z.get('subject') or sc);num=re.findall(r'\b\d+[uUlL]*\b',ln)
    if k=='显式特化参数':
     key,_,val=v.partition('；');val=compile_fixture(ls,n,key.rstrip('_')) or val
     if val and '<literal>' not in val and len(val)<195:text1='在 '+code(key)+' 实例中显式绑定 '+code(val)+'。'+('对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。' if 'mha' in key or 'attn' in key else '选择到其他模板参数会得到不同实例，实际构建与运行须分别核。');type_='types'
    elif '=' in ln:
     defaults=re.findall(r'\b(\w+)\s*=\s*(nullptr|true|false|\d+[UuLl]*|\([^;=]{1,38}\))',ln)
     if defaults:text1='接口 '+code(subj)+' 在省略对应参数时使用 '+', '.join(code(k2)+'='+code(val) for k2,val in defaults)+'。显式调用值优先。'
    if not text1 and re.fullmatch(r'[\w\s,:<>*&()]+',v or '') and k!='显式特化参数' and not num:
     out[i]=('归并语法：原处为一般参数声明，未给额外值、默认参数、设备资源或前置条件','');continue
   elif k in ('C++ 调用的实参','模板选取/显式参数'):
    name=op.strip().split('::')[-1]
    if re.fullmatch(r'(THRUST_FWD|THRUST_MOVE|THRUST_PP_\w+|_CCCL_(?:MOVE|FORWARD|STD_VER|HAS_\w+)|THRUST_PROCLAIM_TRIVIALLY_RELOCATABLE|bit_cast|bitcast|advance|extents|__as_\w+|[\w]*[Tt]o[Ss]tring|log(?:ger|ging)?|printf|fprintf|GTEST_SKIP|STATIC_ASSERT|CUDAX_STATIC_ASSERT)',name):
     out[i]=('归并语法/排除：该原行仅作语言转发、通用位型/迭代器辅助、日志或宿主诊断；未另给 GPU 合同','');continue
    if 'std::' in (ln+' '+v) and re.search(r'(iterator_traits|numeric_limits|std::ratio|std::is_|std::move|std::forward|std::same_as|unique_ptr|std::array|std::tuple|std::complex|std::integral|index_sequence|std::less|std::greater)',ln) and not re.search(r'cuda::atomic|thread_scope|warp|__shared__|__device__|GMMA|SM[0-9]',ln):
     out[i]=('排除：本行只操作标准整数/元组/迭代器/所有权或分发类型，未另外限定设备行为','');continue
    if name in ('make_gemm_real_canonical_layouts','make_block_scaled_gemm') or name.startswith('make_block_scaled_gemm'):
     val=compile_fixture(ls,n,name)
     if val:
      vals=val.split(',');vals=[code(x.strip())for x in vals if len(x)<90]
      text1='在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 '+', '.join(vals)+'；作为 oracle 的计算与目标 kernel 的实现分别选择。';type_='reference'
   elif k in ('Python 工具/测试调用','参数或形状绑定','Python 的返回量') and py:
    objs=tree.get(n,[]);ins=[obj for obj in objs if isinstance(obj,ast.Call)];ass=[obj for obj in objs if isinstance(obj,(ast.Assign,ast.AnnAssign))]
    at=[]
    for node in ins:
     f=ast.unparse(node.func);last=f.rpartition('.')[2];left=f.split('(')[0]
     if f in ('torch.randn','torch.rand','torch.randint','torch.randn_like','torch.rand_like','torch.zeros','torch.zeros_like','torch.ones','torch.ones_like','torch.full','torch.empty','torch.empty_like','torch.tensor','torch.arange','self.fake_tensor','torch.cuda.Event','torch.cuda.synchronize'):
      pos=', '.join(ast.unparse(v) for v in node.args);kw={str(zz.arg):ast.unparse(zz.value) for zz in node.keywords}
      if len(pos)<100 and all(len(s)<85 for s in kw.values()):
       use=('生成只用于编译或测试的占位 tensor' if f=='self.fake_tensor' else '等待目标设备先前提交的工作完成' if f=='torch.cuda.synchronize' else '创建 CUDA 事件' if f=='torch.cuda.Event' else '构造测试 tensor，数据分布或初值取 '+code(last))
       at.append(use+'。'+(' 规模或参照对象 '+code(pos)+'。' if pos else '')+(' 显式属性 '+', '.join(code(kk)+'='+code(vv) for kk,vv in kw.items())+'。' if kw else ''))
    if at:text1=' '.join(dict.fromkeys(at));type_='reference'
    elif ass:
     a0=ass[0];val=a0.value;key=ast.unparse(a0.targets[0] if isinstance(a0,ast.Assign) else a0.target)
     if isinstance(val,(ast.Name,ast.Constant,ast.Attribute)) and not re.search('align|tile|head|dtype|stride|scale|warp|stage|stream|device|size|mask|cluster|layout|shape|smem',key,re.I):
      out[i]=('归并语法：普通局部名、属性别名或空初值，未在本行建立新的 GPU 参数合同','');continue
     if val is not None and (expr:=ast.unparse(val)) and len(expr)<150 and re.search('tile|head|dtype|stride|scale|warp|stage|stream|device|size|mask|cluster|layout|shape|smem',key,re.I):
      text1='该输入/中间配置 '+code(key)+' 从 '+code(expr)+' 得到。'+('若变更 shape 或 stride，须按本次逻辑坐标重新核验。' if re.search('shape|layout|stride|tile',key,re.I) else '这是本次函数的取值路径，不能转作硬件额定上限。')
   if not text1:continue
   arch,cat=area(p,repo);key=(sc,text1,bl,p,n);shelf[stack,arch,type_].setdefault(key,[]).append((i,repo))
 for (stack,arch,tp),gg in sorted(shelf.items()):
  par=CUDA+'#types' if tp=='types' else CUDA+'#validation' if tp=='reference' else DSLOPS+'#dispatch' if stack=='cute-dsl' else CUDA+'#dispatch'
  for ix,batch in enumerate(chunks(sorted(gg.items()),90),1):
   p='programming/'+stack+'/'+arch+'-'+tp+'-body-contracts'+('-'+str(ix) if len(gg)>90 else '')+'.md';o=[]
   for (sc,text1,bl,path,n),rs in batch:
    a='body-'+sh(bl+path+str(n)+text1)[:14];o.append(region(p,a)+' '+(code(sc)+'。' if sc else '')+text1+' [具体调用点]('+url(rs[0][1],path,n)+')')
    for i,repo in rs:out[i]=('已写：结合真实作用域重新恢复配置或数据关系',p+'#'+a)
   page(p,arch.upper()+' · '+dict(types='类型如何绑定到实现',reference='数值参考和测试输入',implementation='配置、输入和返回的关系')[tp]+('（'+str(ix)+'）' if len(gg)>90 else ''),'本页仅使用可回原固定对象的源码事实。先在本地构建找到相同模板和配置，随后检查输入范围与输出。','\n\n'.join(o),par);sub(par,link(par,p,arch.upper()+' '+tp+' 作用域'+('（'+str(ix)+'）' if len(gg)>90 else ''))+'。')
 dump('r15_b_language.tsv.gz','member disposition primary',([i,*v] for i,v in sorted(out.items(),key=lambda z:int(z[0]))))
if __name__=='__main__':run()
