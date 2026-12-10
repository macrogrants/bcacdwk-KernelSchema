"""Resolve residual function behavior, RST inclusions and build declarations at exact locations. Routes remain provisional."""
import ast,collections,csv,gzip,os,posixpath,re
from pathlib import Path
import r03_b_source as S
import r03_b_residual as R
def read(p):
 with (gzip.open(p,'rt') if str(p).endswith('.gz') else open(p)) as f:yield from csv.DictReader(f,delimiter='\t')
def encode(src):
 # Only short operator expressions/types, never diagnostic strings, user paths or source fragments with statements.
 return R.compact(src.strip(),180)
def cpp(p,src):
 tree=R.parser.parse(src.encode());rows=[];types=set()
 def txt(nd):return nd.text.decode(errors='replace') if nd is not None else ''
 stack=[(tree.root_node,'',())]
 while stack:
  nd,name,cs=stack.pop();kind=nd.type;n=nd.start_point.row+1;e=nd.end_point.row+1
  if kind in ('function_definition','lambda_expression'):
   decl=nd.child_by_field_name('declarator')
   if decl:
    actor=decl.child_by_field_name('declarator');name=encode(txt(actor or decl)).split('(')[0]
   elif kind=='lambda_expression':name=(name+'::lambda').lstrip(':')
  if kind=='return_statement' and nd.named_children:
   value=txt(nd.named_children[0])
   if name and len(value)<750 and not re.search(r'[{};]{2,}',value):
    rows.append((n,e,'函数返回式',name,' & '.join(cs),encode(value)))
  elif kind in ('alias_declaration','type_definition') and bool(nd.named_children):
   a=nd.child_by_field_name('name') or nd.child_by_field_name('declarator')
   t=nd.child_by_field_name('type')
   if a is not None and t is not None and len(txt(t))<500:
    rows.append((n,e,'具名类型关系',encode(txt(a)),' & '.join(cs),encode(txt(t))))
  elif kind=='function_declarator' and nd.parent and nd.parent.type in ('declaration','field_declaration'):
   a=nd.child_by_field_name('declarator');params=nd.child_by_field_name('parameters')
   if a and params and len(txt(params))<400 and re.search(r'cuda|device|kernel|gemm|warp|dispatch|attention|quant|smem|grid|block|atomic|shuffle|scan|thrust|tensor',txt(a)+' '+txt(params),re.I):
    rows.append((n,e,'API 参数声明',encode(txt(a)),' & '.join(cs),encode(txt(params))))
  if kind=='if_statement':
   test=nd.child_by_field_name('condition');yes=nd.child_by_field_name('consequence');no=nd.child_by_field_name('alternative')
   if test:
    g=encode(txt(test))
    for ch in reversed(nd.named_children):
     stack.append((ch,name,cs+(g,) if ch==yes else cs+('else '+g,) if ch==no else cs))
    continue
  for ch in reversed(nd.named_children):stack.append((ch,name,cs))
 return rows
def py(p,s,mask):
 try:t=ast.parse(s)
 except (SyntaxError,RecursionError,ValueError):return []
 ans=[]
 def visit(n,sc='',cs=()):
  if hasattr(n,'lineno') and any(a<=n.lineno<=b for a,b in mask):return
  if isinstance(n,(ast.FunctionDef,ast.ClassDef,ast.AsyncFunctionDef)):sc=(sc+'.'+n.name).strip('.')
  if isinstance(n,ast.If):
   guard=encode(ast.unparse(n.test))
   for k in n.body:visit(k,sc,cs+(guard,))
   for k in n.orelse:visit(k,sc,cs+('else '+guard,))
   return
  if isinstance(n,ast.Return) and n.value and sc:
   v=ast.unparse(n.value)
   if len(v)<500:ans.append((n.lineno,n.end_lineno,'Python 的返回量',sc,' & '.join(cs),encode(v)))
  if isinstance(n,ast.ImportFrom) and p.endswith('/__init__.py') and n.module:
   ans.append((n.lineno,n.end_lineno,'包的导出关系',sc,n.module,', '.join(a.name for a in n.names)))
  for k in ast.iter_child_nodes(n):visit(k,sc,cs)
 visit(t);return ans
def doc(p,s,paths):
 ans=[];heads='';lines=s.splitlines();dep=False;links=0
 for i,l in enumerate(lines):
  x=l.strip()
  if x.startswith('#'):heads=S.safe_key(x)[:100]
  inc=re.match(r'^\.\.\s+(?:include|literalinclude|doxygenfile)::\s+([^ ]+)',x)
  if inc:
   a=inc[1];q=posixpath.normpath(posixpath.join(posixpath.dirname(p),a));resolved=q in paths
   ans.append((i+1,i+1,'文档导入的源/独立段',heads,'同固定库可找到' if resolved else '相对路径或构建期 include 待核',q));dep=True
  m=re.match(r'(?i)^(add_library|add_executable|target_link_libraries|target_compile_definitions|target_compile_options|cutlass_example_add_executable|cutlass_test_unit_add_executable|add_subdirectory|find_package|target_include_directories|set_target_properties|find_dependency)\s*\((.*)',x)
  if m:
   j=i;args=m[2]
   while ')' not in args and j+1<len(lines) and j-i<50:
    j+=1;args+=' '+lines[j].strip()
   args=args.partition(')')[0].replace('\t',' ')
   ans.append((i+1,j+1,'构建目标/依赖关系',heads,m[1],encode(args)));dep=True
  if x.startswith(('* -','- ','* ')) and ('http' in x or '](' in x or ':ref:' in x):links+=1
 return ans,dep,links
masks={r['blob']:[tuple(map(int,a.split('-'))) for a in r['function_lines'].split(',')] for r in read(S.BASE/'r03_b_mixed_frontends.tsv')}
bs=collections.defaultdict(list);seen={}
for r in read(S.BASE/'r03_b_residual_review.tsv.gz'):
 if '待' in r['state']:bs[r['repo']].append(r)
with gzip.open(S.BASE/'r03_b_behaviour.tsv.gz','wt',compresslevel=3) as f,gzip.open(S.BASE/'r03_b_behaviour_review.tsv.gz','wt',compresslevel=3) as v:
 w=S.tsv(f,'repo|path|blob|start|end|evidence|symbol|condition|value');review=S.tsv(v,'repo|path|blob|use_state|observations|main|detail')
 for rel,rs in bs.items():
  ob=S.Objects(S.POOL/rel); paths={x.decode() for x in S.g(S.POOL/rel,'ls-tree','-r','--name-only','-z','HEAD').split(b'\0') if x}
  for r in rs:
   p=r['path'];oid=r['blob'];q=p.lower();suf=Path(p).suffix.lower();addr=(oid,suf)
   if addr in seen:
    st,n,main,msg=seen[addr];review([rel,p,oid,st,n,main,'相同 blob '+msg]);continue
   s=ob.read(oid);ans=[];msg=''
   if Path(p).name.lower().startswith(('eula','license','copying','citation','contributors')):
    st='许可/引用/贡献说明';msg='版权或引用入口不单列 Programming 知识'
   elif re.search(r'(?:^|/)(?:triton|tilelang|flydsl|gluon|ppu|openai-triton)(?:/|$)',q) or re.search(r'(?:^|[._/-])triton(?:[._/-]|$)',q):
    st='非目标前端文件';msg='独立报告仍按报告表回核'
   elif suf in S.CXX:
    ans=cpp(p,s);st='已取具体声明、类型或返回式' if ans else '剩余实现条件需技术复核';msg='源声明/返回量有可复读代码证据，GPU 特有结论另须技术复核'
   elif suf=='.py':
    ans=py(p,s,masks.get(oid,[]));st='已取返回量或明确导出' if ans else '剩余 Python 逻辑需复核';msg='源函数本身的返回关系，不升格为硬件约束'
   elif suf in ('.rst','.md','.txt','.cmake','.sh'):
    ans,dep,links=doc(p,s,paths);st='已取导入或构建目标关系' if ans else '无上述结构的叙述/操作需复核';msg='明确的依赖与源段；原稿另外含有的文意仍按其内容核对'
    if not ans and links>=2 and len(s.splitlines())<18:st='短导航页';msg='主要为条目链接；回具体来源确认内容'
   else:st='生成器/配置/其余格式需复核';msg='定位正常，缺少可独立解释的代码或数据合同'
   main=rel+' / '+p;seen[addr]=(st,len(ans),main,msg);review([rel,p,oid,st,len(ans),main,msg])
   for a in ans:w([rel,p,oid,*a])
  ob.close()
