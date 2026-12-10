from r15_b_common import *
from r15_b_assert import source,url,area,explain
from r15_b_calls import cpp_call,CUDA_RULE,CUTE_RULE,DSL_RULE
from r15_b_extra_sites import CXX
from r15_b_residual import ops,dsl
from r15_b_conditions import contract_bool
from r15_b_alias_more import describe
from r15_b_language import codeholder
from r03_b_source import valid_license
from r13_b_routes import excluded
import ast,collections
core={'size':'对 CuTe tensor 或 layout 的所选层级求逻辑大小；padding/零 stride 会让它与实际所需存储不同','cosize':'从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代','make_stride':'按 mode/嵌套顺序构造步长对象，移动一单位逻辑坐标时地址偏移由对应 stride 给出','make_shape':'构造内容按顺序对应各个 mode 的逻辑形状','__shfl_sync':'在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值','make_tma_copy':'按目标 TMA 操作、原 tensor、共享布局和 tiler 构造描述符与拷贝映射','make_tma_atom':'将 TMA 传输方向、global tensor 和 shared 组织绑定为具体的 copy atom','coalesce':'在兼容形状/步长上合并 mode，保留原有坐标的实际地址','complement':'为原布局补充能覆盖目标空间的余布局','right_inverse':'在可逆的映射域上构造右逆，使用时需核逻辑与存储坐标所在方向','left_inverse':'为给定 layout 构造左逆，在对应定义域内恢复坐标','make_ordered_layout':'从形状与显式的维度顺序推导紧凑步长','make_tensor_like':'根据参照布局和元素表示创建对应 tensor','make_fragment_like':'按操作数分片的形状构造 fragment','make_tiled_copy':'由 atom 和 thread/value 映射指定哪条 lane 负责哪部分源/目标元素','make_tiled_mma':'把矩阵 atom 与参与线程的 tile 映射组合','make_mma_atom':'构造具名矩阵运算的基础 atom','make_copy_atom':'将拷贝操作与元素表示合为 atom','make_tensor':'把具体存储引擎/指针及逻辑布局组合为 tensor view','make_identity_tensor':'生成保存本元素逻辑坐标的 tensor，供边缘谓词比较','recast_tensor':'按目标元素重解释同一存储，访问宽度与对齐须满足新表示','elem_less':'逐分量比较逻辑坐标是否位于边界之内','copy_if':'仅对谓词为真的逻辑位置搬运，边缘处理要与实际分片对齐','__match_any_sync':'返回参与 warp 中与本 lane 值相同的成员掩码','__ballot_sync':'将参与 lane 的谓词变为掩码，后续 popc 按掩码计数','__float2half_rn':'把 FP32 舍入到 FP16 的最近偶数表示','__float2bfloat16_rn':'把 FP32 舍入到 BF16 的最近偶数表示','__half2float':'把 FP16 数值扩展为 FP32','__bfloat162float':'把 BF16 数值扩展为 FP32','cuTensorMapEncodeTiled':'编码 tiled tensor map；维数、global 地址、strides、box、swizzle 与元素类型共同限定可用输入','cudaFuncGetAttributes':'按实际 kernel 符号读取编译或加载的函数资源属性','cudaGetLastError':'读取并清除当前线程之前的 CUDA 错误状态','cudaGetErrorString':'把 CUDA status 转成可读诊断，不产生独立设备测量','ncclResult_t':'该接口用 NCCL 状态码返回成功或错误；只有当前发起语义，不等于流上通信完成'}
def rule(s):
 name=s.replace('::','.').split('.')[-1]
 x=(CUDA_RULE.get(s) or CUTE_RULE.get(s) or ('',))[0] or (CUDA_RULE.get(name) or CUTE_RULE.get(name) or ('',))[0] or core.get(name) or CXX.get(name) or ops.get(name) or DSL_RULE.get(name) or dsl.get(name)
 if not x and s.startswith('atomic') and re.search('Add|Min|Max|CAS|Exch|Or|And|Inc|Sub',s):x='对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值'
 if not x and name.startswith('make_tiled_copy'):x=CUTE_RULE.get('make_tiled_copy_'+name.rsplit('_',1)[-1],('根据对应操作数的线程分片选择 tiled copy',))[0]
 return x
def run():
 pending=defaultdict(dict)
 for _,r in rows('r15_b_selector_sources.tsv.gz'):
  if r['state']=='需继续判读':pending[r['source_table']][int(r['physical'])]=r['prior_primary']
 rights={(r['repo'],r['path']):r['license']for _,r in rows('r11_a_source_files.tsv.gz')}
 out={};gg=defaultdict(list);shelf=defaultdict(dict)
 ath={r['original'].split('@')[0]:r['primary'] for r in allrows('r15_b_ath_published.tsv')};atby={r['uid']:r['primary'] for r in allrows('r15_b_ath_published.tsv')}
 for t in ('r11_a_source_facts.tsv.gz','r11_a_remaining_facts.tsv.gz','r11_a_r10_resolution.tsv','r11_a_last_facts.tsv.gz'):
  for n,r in rows(t):
   if n not in pending[t]:continue
   if t=='r11_a_r10_resolution.tsv':
    rv=r['source'].split('@')[0].removeprefix('b300kb://')
    if rv in atby:out[t,n]=('正文或实证归并','冻结 UID 与现场结论相同',atby[rv])
    elif r['id'] in ('HIT-442','HIT-443','HIT-444'):out[t,n]=('正文或实证归并','具体 H100 作者方法、范围和原证',H100+'#other-cards')
    continue
   repo=r.get('repo') or r.get('fixed_repo');p=r['path'];bl=r['blob'];k=r['kind'];val=r.get('technical_subject') or r.get('operand') or r.get('subject','');ls0=r.get('line_intervals') or r.get('original_line') or r.get('line');nums=unpack(ls0);descr=r.get('reading_rule') or r.get('usable_statement') or r.get('scoped_fact','')
   if excluded(repo,p) or '/prs/' in p or not valid_license(rights.get((repo,p),'')):
    out[t,n]=('已排除或仅定位','原父仓或文件权源限制','');continue
   if val.startswith(('cuda::std::','std::')) and not re.search(r'atomic|barrier|thread_scope_|memory_order_|memcpy',val):
    out[t,n]=('已排除或仅定位','原记录只识别通用 C++ 标准接口/类型 '+val+'，该名字没有独立的设备架构、运行、同步或地址空间合同','');continue
   if k=='文档接口/导入':out[t,n]=('已排除或仅定位','Sphinx 的导入/声明或目录指令只重复实体名称；技术含义由接口本体决定','');continue
   if re.search('host_mdspan|/\.github/|/devcontainer|/contributing|/docs/developer|/cmake/',p,re.I) and not re.search('CUDA_ARCH|cudaMalloc|gencode|warp|__shared__|barrier|atomic',val,re.I):
    out[t,n]=('已排除或仅定位','该原位是纯宿主验证/工程装配，未形成 GPU 义项','');continue
   gg[repo,p,bl].append((t,n,k,val,list(nums),descr,r))
 for (repo,p,bl),rr in gg.items():
  ls=source(repo,bl);py=p.endswith('.py');tree={}
  if py:
   try:
    root=ast.parse('\n'.join(ls));tree=defaultdict(list)
    for q in ast.walk(root):
     if hasattr(q,'lineno'):tree[q.lineno].append(q)
   except (SyntaxError,ValueError):pass
  for t,n,k,val,nums,desc,r in rr:
   explanations=[];sources=[];typ='api'
   if not nums:continue
   for nn in nums:
    l=ls[nn-1].strip();msg='';name=val.replace('::','.').split('.')[-1]
    if k in ('API','具名 API','实参合同'):
     if name in ('size','rank','copy','get','end','begin') and not val.startswith(('cute::','cute.')) and re.search(r'(?:\.|->)'+re.escape(name)+r'\s*\(',l) and not (p.startswith('include/cute/') or 'cute' in p.lower()):
      if len(nums)==1:out[t,n]=('已排除或仅定位','对象成员的普通容器查询，缺 CuTe 布局或独立 GPU 访问合同','')
      continue
     why=rule(val)
     if not why and r.get('stack') in ('cuda','cute','dsl','test') and k=='API':why=desc
     if not why:continue
     args='';template=''
     if py:
      obj=next((o for o in tree.get(nn,[]) if isinstance(o,ast.Call) and (ast.unparse(o.func)==val or ast.unparse(o.func).split('.')[-1]==name)),None)
      if not obj:continue
      args=', '.join([ast.unparse(z) for z in obj.args]+[str(z.arg)+'='+ast.unparse(z.value) for z in obj.keywords])
     elif val=='ncclResult_t':
      if l.startswith(('ncclResult_t ','static ncclResult_t ','typedef','NCCL_API','extern','using')):msg='接口以 ncclResult_t 作为状态返回或声明。成功表示此 API 在其规定的提交点通过检查；判断 GPU 通信完成还需要流的完成条件。'
      else:continue
     else:
      f=cpp_call(ls,nn,name)
      if f is None:continue
      args=', '.join(f[0]);template=f[1]
     if not msg:
      if len(args)>185:continue
      msg=why+'。'+('实际传入 '+code(args)+'。' if args else '本调用没有显式数据实参。')+('模板选择 '+code(template)+'。' if template else '')
    elif k in ('编译门禁','运行前提'):
     if py and k=='运行前提':
      x=next((obj for obj in tree.get(nn,[]) if isinstance(obj,ast.If)),None)
      if x:
       e=ast.unparse(x.test)
       if len(e)<180:msg='当 '+contract_bool(e)+' 成立时，'+desc.split('；')[0]+'。'
     else:
      a=explain(val)
      if a:msg='该模板的必要谓词：'+a+'。'
     typ='validation'
    elif k in ('绑定','类型关联'):
     key,_,v=val.partition(' = ')
     if v:msg=describe(key,v) or codeholder(key,v)
     typ='types'
    elif k=='常数声明':
     m=re.search(r'原文件定义值 (\w+)',desc)
     if m:msg='此处 '+code(val)+' 的定义为 '+code(m[1])+'。常数只在当前模板、文件和编译条件中有效。'
    if not msg:continue
    explanations.append(msg);sources.append(nn)
   if not explanations:continue
   if len(set(sources))!=len(nums):continue
   text=' '.join(dict.fromkeys(explanations));stack=r.get('stack','')
   stack={'ptx':'ptx','cute':'cute-cpp','dsl':'cute-dsl','cuda':'cuda-cpp','test':'cuda-cpp'}.get(stack,'cute-dsl' if py and re.search('cute|quack',p,re.I) else 'cute-cpp' if re.search(r'(?:^|/)cute/',p) else 'cuda-cpp')
   if len(text)>4600:continue
   slugarch=area(p,repo)[0];atom=(val,text,bl,p,tuple(sources));shelf[stack,slugarch,typ].setdefault(atom,[]).append((t,n,repo))
 for (stack,arch,tp),cases in shelf.items():
  par=(DSLOPS+'#layout' if stack=='cute-dsl' else CUTEOPS+'#layout' if stack=='cute-cpp' else CUDA+('#validation' if tp=='validation' else '#dispatch'))
  for ix,batch in enumerate(chunks(sorted(cases.items()),90),1):
   pg='programming/'+stack+'/'+arch+'-'+tp+'-reader-contracts'+('-'+str(ix) if len(cases)>90 else '')+'.md';o=[]
   for (name,msg,bl,p,ns),rs in batch:
    sid='read-'+sh(bl+p+str(ns)+name+msg)[:14];o.append(region(pg,sid)+' '+code(name)+'。'+msg+' ['+Path(p).name+' 第 '+str(ns[0])+' 行'+('等 '+str(len(ns))+' 处' if len(ns)>1 else '')+']('+url(rs[0][2],p,ns[0])+')')
    for t,n,repo in rs:out[t,n]=('正文或实证归并','重读该记录所有原始位置，与当前 API/谓词匹配',pg+'#'+sid)
   page(pg,arch.upper()+' · '+dict(api='读具名调用的输入',validation='调用与编译的必要条件',types='专用类型的来源')[tp]+('（'+str(ix)+'）'if len(cases)>90 else ''),'固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。','\n\n'.join(o),par);sub(par,link(par,pg,arch.upper()+' '+tp+' 的具名调用'+('（'+str(ix)+'）'if len(cases)>90 else ''))+'。')
 dump('r15_b_R11_atoms.tsv.gz','table physical status reason primary',([*k,*v]for k,v in sorted(out.items())))
if __name__=='__main__':run()
