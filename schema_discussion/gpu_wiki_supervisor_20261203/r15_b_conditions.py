from r15_b_common import *
from r15_b_assert import url,source,area,explain
from r15_b_bindings import RROLE,format_value
from r15_b_syntax import enclosing
from r03_b_source import valid_license
from collections import defaultdict
import ast,bisect
def pretty(v):
 v=' '.join(v.strip().split())
 shape=re.fullmatch(r'(?:cute::)?(?:make_shape|Shape|GemmShape)[<(]([_0-9 ,]+)[>)](?:\{\})?',v)
 if shape:return '×'.join(x.strip().lstrip('_') for x in shape[1].split(','))
 return code(v)
def meaning(k,v):
 fix={'Alignment':'对齐要求','Shape':'几何形状','Stages':'流水级数','StageCount':'流水级数','TileScheduler':'tile 调度方式','Barrier':'屏障','Group':'参与组或分组','Threads':'线程数','Thread':'线程布局','Warps':'warp 数','Warp':'warp 配置','Scale':'缩放项','Smem':'共享内存配置','Shared':'共享内存配置','Register':'寄存器项','Regs':'寄存器数','Batch':'batch 维','Size':'尺寸','Stride':'步幅','Layout':'坐标布局','Vec':'向量宽度或组织','Dtype':'数据类型','Type':'类型','Block':'块配置','Tile':'tile 配置','Count':'计数','Cluster':'cluster 配置','MMA':'MMA 组织','Mma':'MMA 组织','Pipeline':'流水模式','SF':'scale factor 配置','Stream':'流配置','Mask':'掩码或有效范围','Schedule':'调度','Swizzle':'访存 swizzle','Num':'数量','Mode':'所选模式','Head':'注意力头配置','buffer':'缓冲区','AlignmentA':'A 的元素对齐','AlignmentB':'B 的元素对齐','AlignmentC':'C 的元素对齐','AlignmentD':'D 的元素对齐','mma_sm':'MMA 的 SM 参与数','stages':'流水级数','threads':'线程数','warp_size':'warp 大小'}
 if m:=re.fullmatch(r'k?Align(?:ment)?([ABCD])',k):
  target=m[1]; z=re.search(r'(\d+)\s*/\s*(?:cutlass::)?sizeof_bits<([^>]+)>::value',v)
  if z:return f'{target} 以元素计的对齐数等于 {z[1]} 除以 '+code(z[2])+' 的逻辑位宽，即该路径按 '+z[1]+' 位访问对齐。'
  return target+' 的对齐常量 '+code(k)+' 取 '+pretty(v)+'；单位以该 builder 的元素约定核对。'
 for token in sorted(fix,key=len,reverse=True):
  if token.lower() in k.lower():return fix[token]+' '+code(k)+' 取 '+pretty(v)+'。'
 return ''
def pyctx(nn,par):
 ifs=[];scope=[]
 while nn in par:
  ch=nn;nn=par[nn]
  if isinstance(nn,(ast.FunctionDef,ast.AsyncFunctionDef,ast.ClassDef)):scope.append(nn.name)
  elif isinstance(nn,ast.If):
   cond=ast.unparse(nn.test);ifs.append(('非（'+cond+'）' if ch in nn.orelse else cond))
 return '.'.join(reversed(scope)),list(reversed(ifs))
def contract_bool(v):
 try:t=ast.parse(v,mode='eval').body
 except SyntaxError:return ''
 def fn(n):
  if isinstance(n,ast.BoolOp):return (' 且 ' if isinstance(n.op,ast.And) else ' 或 ').join('（'+fn(i)+'）' for i in n.values)
  if isinstance(n,ast.UnaryOp) and isinstance(n.op,ast.Not):return '以下条件不成立（'+fn(n.operand)+'）'
  if isinstance(n,ast.Compare):
   o={ast.Eq:' 等于 ',ast.NotEq:' 不等于 ',ast.Lt:' 小于 ',ast.LtE:' 不超过 ',ast.Gt:' 大于 ',ast.GtE:' 至少为 ',ast.Is:' 对象是 ',ast.IsNot:' 对象不同于 ',ast.In:' 属于 ',ast.NotIn:' 不属于 '}
   return code(ast.unparse(n.left))+''.join(o[type(op)]+code(ast.unparse(y)) for op,y in zip(n.ops,n.comparators))
  return code(ast.unparse(n))
 return fn(t)
def run():
 kinds={'配置常量','参数或形状绑定','测试/运行检验片段','测试参数或设备查询','Python assertion','Python rejection','Python boolean gate','CUDA launch','目标或版本门禁','编译期类型门类'}
 lic={(r['repo'],r['path']):r['license'] for _,r in rows('r11_a_source_files.tsv.gz')};gr=defaultdict(list);out={};packs=defaultdict(dict)
 tests={}
 for f in ['r15_b_test_cases.tsv.gz','r15_b_assertions.tsv.gz','r15_b_additional_assertions.tsv.gz']:
  for _,r in rows(f):
   if r['primary']:tests[r['member']]=r['primary']
 lookup={}
 for _,r in rows('r15_b_members.tsv.gz'):
  i=r['member'];p=r['path'];repo=r['repo'];kind=r['kind'];n=r['line']
  if i in tests and n.isdigit():lookup[repo,p,int(n)]=tests[i]
  if kind not in kinds or not r['primary']:continue
  if '/prs/' in p or (repo=='.' and re.search(r'agent|gateway|schema/|docs/|eval/|skills/|protocol|injection|scrub|workflow|dashboard',p,re.I) and not re.search('cuda|ncu|profil',p,re.I)):
   out[i]=('排除：工程编排／通用验证或第三方 PR 摘录，没有本源可发布的 GPU 专属操作','');continue
  if not n.isdigit() or not valid_license(lic.get((repo,p),'')):out[i]=('待核：原锁与许可分开处理，当前索引非可发布调用','');continue
  gr[r['blob'],p].append((i,repo,int(n),kind,r['scope'],r['normalized']))
 for (bl,path),rr in gr.items():
  repo=rr[0][1];ll=source(repo,bl);pp=path.endswith('.py');tree={};pd={}
  if pp:
   try:
    root=ast.parse('\n'.join(ll)); tree=defaultdict(list)
    for z in ast.walk(root):
     for child in ast.iter_child_nodes(z):pd[child]=z
     if hasattr(z,'lineno'):tree[z.lineno].append(z)
   except (SyntaxError,ValueError):pass
  testlocations=sorted((n,lookup[repo,path,n]) for n in set(q[2] for q in rr) if (repo,path,n) in lookup); scope_cache={}
  for i,ri,n,k,sc,v in rr:
   sc=sc.split(' / ')[0]
   if any(re.search(r'(?:^|/)'+s+r'(?:/|$)',path) for s in ['libcudacxx/test/libcudacxx/std','libcudacxx/include/cuda/std']) and not re.search(r'atomic|cudaMalloc|global memory|__shared__|alignment|warp|thread_scope',v,re.I):
    out[i]=('排除：通用标准库的对象/类型/运算测试，未约束 GPU 执行环境','');continue
   guard='';txt='';a=area(path,ri);cat=''
   if k in ('配置常量','参数或形状绑定'):
    split=v.split(' = ',1)
    if len(split)!=2:out[i]=('待核：绑定的对象或右值缺失','');continue
    key,x=split
    if pp:
     z=next((z for z in tree.get(n,[]) if isinstance(z,(ast.Assign,ast.AnnAssign)) and z.value is not None),None)
     if z:
      x=ast.unparse(z.value);sc,cond=pyctx(z,pd);guard='；'.join(cond)
    if len(x)>150 or '<literal>' in x or '...' in x:out[i]=('待核：配置分支或枚举需要按调用者判读','');continue
    txt=meaning(key,x);cat='configuration'
   elif k=='编译期类型门类':
    key,sep,x=v.partition(' → ')
    if not sep:out[i]=('待核：类型操作对象缺失','');continue
    if 'CollectiveBuilder' in x:
     tags=[t.strip() for t in x.split(',') if 'CollectiveBuilder' not in t];words=[]
     for token in tags:
      if 'StageCountAutoCarveout' in token:words.append('自动级数在为 epilogue 预留共享内存后求得')
      elif 'ScheduleAuto' in token:words.append('由 '+code(token.split('::')[-1])+' 选择调度')
      elif 'TileAuto' in token:words.append('epilogue tile 由 builder 自动选取')
      elif token.endswith('::SharedStorage'):continue
      else:words.append('选项 '+code(token))
     txt=code(key)+' 由 '+('epilogue' if 'epilogue::' in x.split(',')[0] else 'mainloop')+' collective builder 决定。'+('；'.join(dict.fromkeys(words))+'。' if words else '接口的具体选择仍由元素、布局、形状和架构组成的实参决定。')
    cat='builder'
   elif k in ('Python assertion','Python rejection','Python boolean gate'):
    cls={'Python assertion':ast.Assert,'Python rejection':ast.Raise,'Python boolean gate':ast.Return}[k];z=next((v for v in tree.get(n,[]) if isinstance(v,cls)),None)
    if z:
     sc,cc=pyctx(z,pd);cond=' and '.join('('+c+')' for c in cc);guard=''
     if k=='Python assertion':cond=ast.unparse(z.test);guard='；'.join(cc);action='断言要求'
     elif k=='Python rejection':action='抛出 '+code(ast.unparse(z.exc).split('(')[0] if z.exc else '既有异常')+' 的分支条件为'
     else:action='返回 '+code(ast.unparse(z.value))+' 的分支条件为'
     if cond and len(cond)<220 and not re.search(r'password|token_url|/home/|api_key',cond,re.I):
      txt=action+' '+(contract_bool(cond) or code(cond))+'。'
    cat='validation'
   elif k=='测试/运行检验片段':
    fn,sep,expr=v.partition('；');fn=fn.strip()
    if (ri,path,n) in lookup and fn.startswith(('CUTLASS_TEST','TEST','TYPED_TEST','CUTE_STATIC_ASSERT')):out[i]=('已写：同一源码的测试定义或静态条件',lookup[ri,path,n]);continue
    if fn in ('EXPECT_TRUE','ASSERT_TRUE') and expr.strip().rstrip(')') in ('passed','pass','result','success') and testlocations:
     pos=bisect.bisect_right(testlocations,(n,chr(0x10ffff)))-1
     if pos>=0 and n-testlocations[pos][0]<420:
      dest=testlocations[pos][1];out[i]=('已写：该测试体要求原运行结果成立，链接其实际输入',dest);continue
    if len(expr)<165 and sep and '<literal>' not in expr:
     if fn in ('EXPECT_TRUE','ASSERT_TRUE','TORCH_CHECK','CUTE_STATIC_ASSERT','CHECK','AT_ASSERTM'):
      txt=('入口拒绝' if fn=='TORCH_CHECK' else '测试失败')+'的条件是该谓词不成立：'+code(expr.rstrip(');'))+'。'
     elif fn in ('EXPECT_EQ','ASSERT_EQ','EXPECT_NE','ASSERT_NE','EXPECT_NEAR','ASSERT_NEAR'):
      txt=('要求两项相等：' if fn.endswith('EQ') else '要求两项不同：' if fn.endswith('NE') else '比较前两项并采用末项给出的绝对容差：')+code(expr.rstrip(');'))+'。'
    cat='validation'
   elif k=='测试参数或设备查询' and pp:
    fn=v.split('；')[0].strip();nodes=tree.get(n,[])
    if fn.startswith(('torch.manual_seed','torch.random.manual_seed')):out[i]=('归并语法：该行只为测试随机数发生器赋种子，未给独立 GPU 形状、指令或验收结果','');continue
    if fn.startswith('pytest.mark.parametrize'):
     z=next((zz for zz in nodes if isinstance(zz,ast.Call) and ast.unparse(zz.func).endswith('parametrize')),None)
     if z and len(z.args)>=2:
      name=ast.unparse(z.args[0]);value=ast.unparse(z.args[1])
      if len(value)<140:txt='测试把 '+code(name)+' 轮换为 '+code(value)+'；这些是定义中的参数组合，是否在该设备执行另核。'
    elif fn.startswith('torch.cuda.get_device_capability'):txt='在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。'
    elif fn.startswith('torch.cuda.get_device_properties'):txt='读取当前目标设备的属性，用于本函数的资源判定；该处查询本身没有记录属性实值。'
    cat='validation'
   elif k=='CUDA launch':
    m=re.match(r'kernel=(.+?); launch operands=(.+)',v)
    if m and len(m[2])<180 and '原行表达式' not in m[2]:
     txt='启动 '+code(m[1])+'。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 '+code(m[2])+'；省略后两项时采用默认设置。';cat='launch'
   elif k=='目标或版本门禁':
    if v and len(v)<180 and '<literal>' not in v:txt='此处的编译或版本选择条件为 '+code(v)+'。该条件决定源分支可见性，实际链接和设备执行需分别检查。';cat='target'
   if not txt:
    out[i]=('待核：需要结合真实表达式、作用域或被调实现判定独立问题','');continue
   if not guard and not pp and sc and sc not in ('main','TEST'):
    # Known lexical owner from original proof; distinguish multiple source branches by exact physical location in key.
    if n not in scope_cache:scope_cache[n]=enclosing(repo,bl,n)
    owner,guard=scope_cache[n];sc=owner if owner and len(owner)<120 else sc
   if len(guard)>250:guard='该源位置选中的条件分支'
   target=(a[0],cat,('cute-dsl' if pp and re.search('cute|quack',path,re.I) else 'cuda-cpp'))
   key=(sc,guard,txt,path,bl,n);packs[target].setdefault(key,[]).append((i,ri))
 for (arch,cat,stack),gg in sorted(packs.items()):
  parent=(DSLOPS+'#dispatch' if stack=='cute-dsl' else CUDA+'#geometry' if cat in ('configuration','launch') else KERN+'#target-evidence' if cat=='target' else CPP+'#versioned-sources' if cat=='builder' else CUDA+'#validation')
  ls=sorted(gg)
  for j,batch in enumerate(chunks(ls,100),1):
   pg='programming/'+stack+'/'+arch+'-'+cat+'-source-conditions'+('-'+str(j) if len(ls)>100 else '')+'.md';oo=[]
   for key in batch:
    sc,guard,txt,path,bl,n=key;items=gg[key];sid='rule-'+sh(str(key))[:13];oo.append(region(pg,sid)+' '+code(sc or Path(path).stem)+'。'+('分支 '+code(guard)+'。' if guard else '')+txt+' [原条件]('+url(items[0][1],path,n)+')')
    for i,ri in items:out[i]=('已写：具体输入、参数或校验谓词与原源码位置',pg+'#'+sid)
   page(pg,arch.upper()+' · '+{'configuration':'内核配置如何取值','launch':'实际启动几何','validation':'输入与测试条件','builder':'collective 的选择','target':'目标分支'}[cat]+('（'+str(j)+'）' if len(ls)>100 else ''),'按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。','\n\n'.join(oo),parent);sub(parent,link(parent,pg,arch.upper()+' '+cat+' 条件'+('（'+str(j)+'）' if len(ls)>100 else ''))+'。')
 dump('r15_b_conditions.tsv.gz','member disposition primary',([i,*v] for i,v in sorted(out.items(),key=lambda z:int(z[0]))))
if __name__=='__main__':run()
