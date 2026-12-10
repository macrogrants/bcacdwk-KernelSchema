from r15_b_common import *
from r15_b_assert import source,area,url,explain
from r15_b_syntax import cpp,enclosing,tx
from r15_b_source_qc import original,builder
from r15_b_alias_more import args,describe
from r15_b_conditions import contract_bool
from r03_b_source import valid_license
import ast,bisect
def cppnode(repo,bl,n,typ):
 tr,ls=cpp(repo,bl);ln=ls[n-1];pos=next((i for i,c in enumerate(ln) if c>32),0);node=tr.root_node.descendant_for_point_range((n-1,pos),(n-1,pos))
 while node:
  if node.type in typ:return node
  node=node.parent
 return None
def natural(expr):
 if len(expr)>190:return ''
 if m:=re.match(r'(reinterpret_cast|static_cast|bit_cast)\s*<([^>]{1,100})>\s*\(([^;]{1,100})\)$',expr):return {'reinterpret_cast':'保留已有地址/位表示，将','static_cast':'按 C++ 标量或类型转换规则将','bit_cast':'保留原比特表示，将'}[m[1]]+code(m[3])+' 解释为 '+code(m[2])
 if m:=re.fullmatch(r'(max|min)\(\1\((\w+)\.x,\s*\2\.y\),\s*\1\(\2\.z,\s*\2\.w\)\)',expr):return '在 '+code(m[2])+' 的 x/y/z/w 四个分量中取'+('最大值' if m[1]=='max' else '最小值')
 if m:=re.fullmatch(r'([\w.\->:]+)\s*([+*/%]|<<|>>)\s*([\w.\->:]+)',expr):
  return code(m[1])+{'/':' 除以 ','*':' 乘以 ','+':' 加上 ','%':' 取模 ','<<':' 左移位数 ','>>':' 右移位数 '}[m[2]]+code(m[3])
 if '?' in expr and ':' in expr:
  c,_,ab=expr.partition('?');a,_,b=ab.rpartition(':')
  if c and a and b and len(c)<85:return '条件 '+code(c.strip())+' 成立时选 '+code(a.strip())+'，否则选 '+code(b.strip())
 return ''
def type_rule(k,v):
 v=v.removeprefix('typename ').strip()
 if f:=args(v):
  nm,par=f
  if nm in ('conditional_t','conditional','Conditional') and len(par)==3:return '类型 '+code(k)+' 由 '+code(par[0])+' 选择。条件为真用 '+code(par[1])+'，为假用 '+code(par[2])+'。'
  if nm in ('tuple','type_list','TypeList') and all(re.fullmatch(r'[\w:]+(?:\.\.\.)?',a) for a in par):return code(k)+' 依次持有以下类型，用于模板组合：'+', '.join(code(a) for a in par)+'。'
  if nm.startswith(('SM','MMA','GMMA')) and len(par)<=14 and max(len(a) for a in par)<72:
   return '矩阵/存储 atom 选 '+code(nm)+'，其参与范围、元素、几何或主序的参数依此版顺序绑定 '+', '.join(code(a) for a in par)+'。其是否执行仍取决于上层 dispatch。'
  if nm in ('Array','AlignedArray','array') and len(par)>=2:return code(k)+' 的每个数组包含 '+code(par[1])+' 个 '+code(par[0])+'。'+('显式对齐参数 '+code(par[2])+'。' if len(par)>2 else '')
 if v.startswith('decltype('):
  tok=re.findall(r'\b(?:[\w:]+::)?(?:make_tiled_mma|make_mma_atom|make_tiled_copy\w*|make_layout|tile_to_shape|tile_to_mma_shape|make_tensor|make_shape|append|size|rank|make_stride|composition|coalesce|partition_[SABCD]|logical_divide)\b',v)
  atom=re.findall(r'\b(?:SM_?\d{2,3}|GMMA|MMA|OpClass)[\w:]+',v)
  if tok and atom:return '关联类型 '+code(k)+' 取 '+', '.join(code(x) for x in dict.fromkeys(tok))+' 构成的结果。此特化绑定 '+', '.join(code(x) for x in dict.fromkeys(atom))+'，由 atom 和 tiler 共同决定线程的矩阵/复制分片。'
 if re.fullmatch(r'u?int(?:8|16|32|64)_t|half_t|float|double|void|bfloat16_t|float_(?:e\dm\d|ue\dm\d)_t',v):return code(k)+' 绑定 '+code(v)+'。'+('整数下标的可表示范围取决于该位宽与有无符号。'if 'index' in k else '当前实例后续读写/类型转换必须保留此表示。')
 return ''
def run():
 pend={r['member'] for _,r in rows('r15_b_reconciliation.tsv.gz') if r['state']=='需继续判读'};test={r['member']:r['primary'] for f in ['r15_b_test_cases.tsv.gz','r15_b_test_bodies.tsv.gz'] for _,r in rows(f) if r['primary']};idx=defaultdict(dict);gr=defaultdict(list);out={};pub=defaultdict(dict)
 lic={(r['repo'],r['path']):r['license'] for _,r in rows('r11_a_source_files.tsv.gz')};raw={t:dict(rows(t)) for t in ('r03_b_behaviour.tsv.gz','r03_b_final_units.tsv.gz')};special={r['r03_line']:r for _,r in rows('r15_b_target_evidence.tsv.gz')}
 for _,r in rows('r15_b_members.tsv.gz'):
  i=r['member'];repo,p,bl,n,k,v=r['repo'],r['path'],r['blob'],r['line'],r['kind'],r['normalized']
  if i in test and n.isdigit():idx[bl,p][int(n)]=test[i]
  if i not in pend:continue
  z={}
  if r['input'] in raw:
   z=raw[r['input']][int(r['physical'])];p=p or z.get('source');k=k or z.get('type');n=n or z.get('start');v=v or z.get('technical_operands','')
  if not p or not n or not n.isdigit() or not valid_license(lic.get((repo,p),'')):continue
  gr[bl,p].append((i,repo,int(n),k,v,r['op'],r['scope'],z)); 
 for (bl,path),rr in gr.items():
  repo=rr[0][1];ls=source(repo,bl);pyl=path.endswith('.py');tree={};parent={};tests=idx[bl,path];tstart=sorted(tests);ends={}
  if pyl:
   try:
    mod=ast.parse('\n'.join(ls));tree=defaultdict(list)
    for nn in ast.walk(mod):
     if hasattr(nn,'lineno'):tree[nn.lineno].append(nn)
     for ch in ast.iter_child_nodes(nn):parent[ch]=nn
   except (ValueError,SyntaxError):pass
  for i,ri,n,k,v,op,sc,z in rr:
   ln=ls[n-1].strip();msg='';tp='api';sc=sc.split(' / ')[0].strip();stack='cute-dsl' if pyl and re.search('cute|quack',path,re.I) else 'cute-cpp' if re.search(r'(?:^|/)cute/',path) else 'cuda-cpp'
   if '/prs/' in path or re.search('exploit|jailbreak|injection|scrubber',path,re.I):out[i]=('排除：非 GPU 的工程或第三方物料','');continue
   if k in ('测试/运行检验片段','test declaration','配置常量') and tstart:
    j=bisect.bisect_right(tstart,n)-1
    if j>=0:
     start=tstart[j]
     if start not in ends:
      level=0;hit=False;ee=start-1
      for o1 in ls[start-1:min(len(ls),start+650)]:
       line=o1.split('//')[0];level+=line.count('{')-line.count('}');hit|='{' in line;ee+=1
       if hit and level<=0:break
      ends[start]=ee
     if start<=n<=ends[start] and (k=='test declaration' or (k=='测试/运行检验片段' and (n==start or re.search(r'EXPECT_TRUE\s*\(\s*(?:passed?\b|pass\b|test::|test[bB]ed|[Tt]estAll|.*?run\()',ln)))):
      out[i]=('同一测试体相同驱动/布尔预期；已核体区间 '+str(start)+'–'+str(ends[start]),tests[start]);continue
   if k=='测试/运行检验片段':
    f,_,v=v.partition('；');f=f.strip();actual=' '.join(l.split('//')[0].strip() for l in ls[n-1:n+15]);m=re.search(r'\b'+re.escape(f)+r'\s*\((.+?)\)\s*(?:<<|;|\{)',actual)
    if m and len(m[1])<180:
     expr=m[1]
     if f.startswith(('TYPED_TEST','CUTLASS_TEST_L','TEST','EXPECT_','ASSERT_','TORCH_CHECK')):
      if f.startswith(('TYPED_TEST','CUTLASS_TEST','TEST')):msg='注册测试 '+code(expr)+'，此行决定 suite 和用例身份；其执行状态仍由对应测试运行给出。'
      elif f.endswith('EQ'):msg='断言比较 '+code(expr)+' 的两项是否相等，额外流式诊断文本只在失败时显示。'
      elif f.endswith('NE'):msg='断言要求 '+code(expr)+' 的两个值不同。'
      elif f.endswith('TRUE') or f=='TORCH_CHECK':msg=('调用拒绝' if f=='TORCH_CHECK' else '测试失败')+'的条件是 '+code(expr.split(', "')[0])+' 不成立。'
      elif f.endswith('FALSE'):msg='测试要求 '+code(expr)+' 为假。'
      tp='validation'
   elif k in ('配置常量','参数或形状绑定'):
    key,_,v= v.partition(' = ')
    if not pyl and key:
     sr=' '.join(l.split('//')[0].strip() for l in ls[n-1:n+15]);m=re.search(r'\b'+re.escape(key)+r'\s*=\s*([^;]+);',sr)
     if m:v=m[1]
    if pyl:
     node=next((nd for nd in tree.get(n,[]) if isinstance(nd,(ast.Assign,ast.AnnAssign))),None)
     if node and node.value is not None:
      key=ast.unparse(node.targets[0] if isinstance(node,ast.Assign) else node.target);v=ast.unparse(node.value)
    if not v:continue
    if re.search('ElementsPer|OrderLoad|NumLoad|BatchTile|Epilogue|Load|Store|Smem|Shared|Align|TMA|group|kMax|NumberOf|kNum|Step|Chunk|Thread|Stride|warp|Shape',key,re.I) and len(v)<170:msg='配置 '+code(key)+' 在本体取 '+(natural(v) or code(v))+'。'+(' 该项给单次向量操作的元素数，换算字节应再乘元素位宽/8。' if 'ElementsPer' in key else ' 其取值属于所选实现或模板，不能解释为设备固有上限。');tp='config'
    elif re.fullmatch(r'[\w.]+',v) and key.split('.')[-1].lstrip('_')==v.split('.')[-1].lstrip('_'):out[i]=('归并语法：仅保留同名参数的对象属性，原行未重新计算或具体约束值','');continue
   elif k in ('编译期类型门类','编译期类型绑定','具名类型关系'):
    key=rkey=v.partition(' → ')[0] if ' → ' in v else (z.get('symbol') or sc);v=original(repo,bl,n,key,ls) or z.get('value',v.partition(' → ')[2])
    if not v:continue
    msg=type_rule(key,v)
    if not msg and v.startswith(('typename ','decltype(')):
     v0=v.removeprefix('typename ')
     if m:=re.fullmatch(r'([\w:]+)::(\w+)',v0):msg='关联类型 '+code(key)+' 由 '+code(m[1])+' 提供的 '+code(m[2])+' 决定，调用者须以被选中的基类/策略实例为准。'
    if not msg and (f:=args(v)) and len(v)<330:
     nm,vs=f;signal=re.search('cutlass|cute|Mma|Tensor|Device|SM\d|Tile|Layout|Cluster|Epilogue|Warp|Stride|Conv|Rank|Gemm|Policy',v)
     if signal and all(len(x)<90 for x in vs) and len(vs)<=20:msg='模板 '+code(key)+' 选择 '+code(nm)+'；实例参数依此版声明顺序为 '+', '.join(code(x)for x in vs)+'。这些类型或几何只限于本具名实例。'
    if not msg and re.fullmatch(r'[a-zA-Z_]\w*',v) and '::' not in v and re.fullmatch(r'[a-zA-Z_]\w*',key):out[i]=('归并语法：两个模板内局部/占位类型名称之间的转发，未施加具体类型、位宽或设备条件','');continue
    tp='types'
   elif k in ('Python 的返回量','函数返回式'):
    val=z.get('value',v);fn=z.get('symbol',sc)
    if pyl:
     nn=next((nd for nd in tree.get(n,[]) if isinstance(nd,ast.Return) and nd.value),None)
     if nn:
      val=ast.unparse(nn.value)
      if isinstance(nn.value,(ast.JoinedStr,ast.Dict,ast.List,ast.Tuple)) and re.search(r'render|format|report|serializer|to_dict|template|schema|doc|str\b',fn+' '+path,re.I):
       out[i]=('排除：此返回值负责宿主格式化或编排，未实现独立 GPU 数据变换','');continue
    else:
     node=cppnode(ri,bl,n,{'return_statement'})
     if node and node.named_children:val=tx(node.named_children[0])
    if val and len(val)<180:
     vnat=natural(val)
     if vnat:msg='函数 '+code(fn)+' 返回的量是：'+vnat+'。'
     elif (m:=re.fullmatch(r'(?:[\w:]+::)?(max|min|ceil_div|round_up|div_up|abs|clamp)\(([^;]{1,125})\)',val)):msg='返回 '+{'max':'较大值','min':'较小值','ceil_div':'向上整除值','round_up':'向上对齐值','div_up':'向上整除值','abs':'绝对值','clamp':'限制到给定上下界的值'}[m[1]]+'，实际输入 '+code(m[2])+'。'
     elif re.fullmatch(r'(?:self\.|[\w]+(?:->|\.))[a-zA-Z_]\w*(?:\(\))?',val):
      out[i]=('归并语法：原 return 只透传既有字段/零参 getter；该返回句自身不改变 GPU 数据或调度合同','');continue
   if not msg:continue
   arch=area(path,ri)[0];key=(sc,msg,bl,path,n);pub[stack,arch,tp].setdefault(key,[]).append((i,ri))
 for (stack,arch,tp),gg in pub.items():
  par=CUDA+'#validation' if tp=='validation' else CUTEOPS+'#atom' if stack=='cute-cpp' else DSLOPS+'#layout' if stack=='cute-dsl' else CUDA+'#types'
  for j,batch in enumerate(chunks(sorted(gg.items()),90),1):
   pg='programming/'+stack+'/'+arch+'-'+tp+'-additional-contracts'+('-'+str(j) if len(gg)>90 else '')+'.md';o=[]
   for (sc,msg,bl,p,n),rs in batch:
    sid='contract-'+sh(bl+p+str(n)+msg)[:15];o.append(region(pg,sid)+' '+(code(sc)+'。' if sc else '')+msg+' [源中定义]('+url(rs[0][1],p,n)+')')
    for i,repo in rs:out[i]=('已写：按原完整表达式核验具体作用域与结果',pg+'#'+sid)
   page(pg,arch.upper()+' · '+dict(api='返回值和适用条件',types='被选中的实际类型',validation='测试预期与拒绝条件',config='配置与计算方式')[tp]+('（'+str(j)+'）' if len(gg)>90 else ''),'以函数、类型或宏的固定定义为依据，检查哪一项输入或配置会改变本次选择。','\n\n'.join(o),par);sub(par,link(par,pg,arch.upper()+' '+tp+' 的具体条件'+('（'+str(j)+'）'if len(gg)>90 else ''))+'。')
 dump('r15_b_concrete.tsv.gz','member disposition primary',([i,*v]for i,v in sorted(out.items(),key=lambda z:int(z[0]))))
if __name__=='__main__':run()
