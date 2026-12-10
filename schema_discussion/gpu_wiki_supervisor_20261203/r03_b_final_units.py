"""Take remaining open technical units to actual authored clauses, symbols and configuration paths, in fixed source order.
First-party licensed prose is represented by subject, relation, and technical operands. Binary/out-of-license material is not read here."""
import ast,collections,csv,gzip,json,posixpath,re
from pathlib import Path
import r03_b_source as S
import r03_b_residual as R
def read(p):
 with gzip.open(p,'rt') as f:yield from csv.DictReader(f,delimiter='\t')
def names(x):
 return list(dict.fromkeys(re.findall(r'\b(?:[a-zA-Z_]\w*(?:[.:]{1,2}[a-zA-Z_]\w*)+|[A-Za-z]\w*_[a-zA-Z0-9_]\w*|cuda[A-Z][A-Za-z0-9]+|(?:CUTLASS|GPU|CUDA|SIMT|Tensor|PTX|SASS|warp|cluster|thread|register|barrier|atomic|stream|SMEM|TMEM|GEMM|tile|iterator|layout|tensor|block|cache|memory|stride|alignment|operand|scheduler|reduction|scan|accumulator|matrix|copy|kernel|device|host|scale|precision|stages?|threads?|warps?|cycles?|bytes?|elements?|forward|backward|prefetch|include|header|operator|synchronization)s?\b|sm_?\d+[af]?|bf16|fp\d+|int\d+|half|[A-Za-z]\w*(?=\s*\())',x,re.I)))
verb=re.compile(r'\b(?:must not|does not support|does not|is not|are not|cannot|can only|is only|should not|requires?|returns?|supports?|represents?|specif(?:y|ies)|selects?|maps?|takes?|contains?|corresponds? to|can be|must be|must|provides?|calculates?|computes?|stores?|loads?|used to|is used|are used|allows?|performs?|implements?|is equivalent to|is defined as|is|are)\b',re.I)
numeric=re.compile(r'(?<!\w)[+-]?\d+(?:\.\d+)?(?:\s*(?:x\s*\d+)+|\s*(?:KiB|MiB|bytes|threads?|warps?|cycles?|bits?|GB/s|TFLOPS|ms|us|ns|%))?(?!\w)',re.I)
def prose(p,s):
 ls=s.splitlines();rows=[];nav=[];head='';fence=False;paras=[];buf=[];start=None
 def flush():
  nonlocal buf,start
  if buf:paras.append((start,start+len(buf)-1,head,' '.join(buf)));buf=[];start=None
 for i,line in enumerate(ls):
  x=line.strip()
  if x.startswith((chr(96)*3,'~~~')):flush();fence=not fence;continue
  if fence:continue
  if x.startswith('#'):
   flush();head=S.safe_key(x.replace('#',''))[:115];continue
  if i+1<len(ls) and x and re.fullmatch(r'[-=~^:]{3,}',ls[i+1].strip()):flush();head=S.safe_key(x)[:115];continue
  if re.fullmatch(r'[-=~^:]{3,}',x):continue
  if not x:flush();continue
  if 'http' in x or '](' in x or ':doc:' in x or ':ref:' in x:nav.append(i+1)
  if x.startswith(('* ','- ','|','.. ')):flush()
  if start is None:start=i+1
  buf.append(x)
  if x.startswith('|'):flush()
 flush()
 for n,e,hd,para in paras:
  for sentence in re.split(r'(?<=[.!?])\s+(?=[A-Z])',para):
   clean=re.sub(r'\[([^]]+)\]\([^)]+\)',r'\1',sentence);clean=clean.replace(chr(96),'')
   m=verb.search(clean)
   if not m:continue
   lhs=names(clean[:m.start()]);rhs=names(clean[m.end():]);nums=numeric.findall(clean[m.end():])
   if not (lhs or rhs) or not (rhs or nums):continue
   # Numeric compounds are path/scalar locators; do not export proprietary measurements.
   measurements='单位/实值回原表' if re.search(r'\b(?:benchmark|measured|TFLOPS|GB/s|median|latency|speedup)\b',clean,re.I) else ', '.join(nums)
   rows.append((n,e,'作者段落中声明的关系',hd,', '.join(lhs) or '见此 section 的主语',m[0].lower(),', '.join(rhs),measurements))
 return rows,len(paras),nav
def cpp(p,s):
 tree=R.parser.parse(s.encode());st=[tree.root_node];out=[];branches=collections.Counter()
 while st:
  n=st.pop();typ=n.type;start=n.start_point.row+1;end=n.end_point.row+1
  def val(a):return a.text.decode(errors='replace') if a else ''
  if typ in ('class_specifier','struct_specifier','enum_specifier','function_declarator','preproc_include','preproc_def','preproc_function_def'):
   name=n.child_by_field_name('name') or n.child_by_field_name('declarator') or n.child_by_field_name('path')
   actor=val(name).strip('<>"');txt=val(n)
   if not actor or len(actor)>135:continue
   if typ=='function_declarator':
    params=val(n.child_by_field_name('parameters'));inputs=', '.join(dict.fromkeys(re.findall(r'[\w:]+[&*]?|\b\d+\b',params)))
    if inputs:out.append((start,end,'原 API 的参数声明','',actor,'声明参数',inputs[:240],'原类型限定回源'))
   elif typ=='preproc_include':out.append((start,end,'编译依赖入口','','该编译单元','include',actor,''))
   elif typ in ('preproc_def','preproc_function_def'):
    exp=val(n.child_by_field_name('value'))
    if exp and (R.pats.search(actor+' '+exp) or re.search(r'[=<>%]',exp)):
     out.append((start,end,'宏的配置/表达式','',actor,'展开为',R.compact(exp),'只在对应宏配置内有效'))
   elif typ=='enum_specifier':
    body=n.child_by_field_name('body')
    if body:
     opts=[val(ch.child_by_field_name('name')) for ch in body.named_children if ch.type=='enumerator'];out.append((start,end,'枚举的实际选项','',actor,'枚举',', '.join(opts),''))
  branches[typ]+=1
  st.extend(reversed(n.named_children))
 return out,branches
def python(p,s):
 try:tree=ast.parse(s)
 except (SyntaxError,RecursionError):return [],'语法需按该来源运行时版本重读'
 ans=[]
 for node in ast.walk(tree):
  if isinstance(node,(ast.ImportFrom,ast.Import)):
   entries=', '.join(x.name for x in node.names);mod=str(getattr(node,'module','') or '')
   if mod.startswith(('cutlass','torch','cuda','cupy','numpy','flashinfer','quack')) or any(t in entries for t in ('cutlass','torch','numpy','flashinfer')):
    ans.append((node.lineno,node.end_lineno,'Python API 依赖','',mod or '本模块','导入',entries,''))
  if isinstance(node,(ast.FunctionDef,ast.AsyncFunctionDef)):
   params=[x.arg for x in [*node.args.posonlyargs,*node.args.args,*node.args.kwonlyargs]]
   if params and (R.pats.search(node.name+' '+' '.join(params)) or re.search('dtype|axis|dim|weight|shape|buf|scale|tensor|device|tile|stride', ' '.join(params))):
    ans.append((node.lineno,node.lineno,'Python API 入口参数','',node.name,'具名参数',', '.join(params),'默认值/引用约定回原声明'))
 return ans,'实际导入与参数声明'
def classify(p,s,items):
 q=p.lower()
 if items:return '已取有条件关系/接口或显式导航'
 if q.endswith(('cmakelists.txt','.cmake')):return '构建描述，若关系依赖生成/宏则回构建配置'
 if '/std/' in q or '/libcxx/' in q:return '通用标准库合同，GPU 特异性未建立'
 if '/.github/' in '/'+q or q.startswith(('.github/','docs/releases/')):return '发布/协作文字，原行未建立独立 GPU 事实'
 if q.endswith(('.json','.yaml','.toml')):return '配置字段的 GPU 含义待生成器证实'
 return '定向继续审读；该文件未产出上述类型的可用事实'
bs=collections.defaultdict(list)
for r in read(S.BASE/'r03_b_behaviour_review.tsv.gz'):
 if '需复核' in r['use_state'] or '需技术复核' in r['use_state']:bs[r['repo']].append(r)
seen={}
with gzip.open(S.BASE/'r03_b_final_units.tsv.gz','wt',compresslevel=3) as k,gzip.open(S.BASE/'r03_b_final_units_review.tsv.gz','wt',compresslevel=3) as v:
 push=S.tsv(k,'repo|source|blob|start|end|type|section|subject|relationship|technical_operands|condition_or_unit')
 wr=S.tsv(v,'repo|path|blob|state|rows|canonical|evidence_boundary')
 for rel,records in bs.items():
  ob=S.Objects(S.POOL/rel)
  for r in records:
   p=r['path'];oid=r['blob'];suffix=Path(p).suffix.lower();k=(oid,suffix)
   if k in seen:
    st,n,main,msg=seen[k];wr([rel,p,oid,st,n,main,msg]);continue
   s=ob.read(oid);items=[];msg=''
   if suffix in S.CXX:
    items,c=cpp(p,s);msg='语法节点 '+', '.join(key+'='+str(c[key]) for key in ('function_definition','function_declarator','preproc_include','enum_specifier') if c[key])
   elif suffix=='.py':items,msg=python(p,s)
   elif suffix in ('.md','.rst','.txt','.sh','.cmake'):
    items,n,nav=prose(p,s);msg=f'{n} 段；{len(nav)} 个导航引用行。原段中未被匹配的语义仍回源'
   else:msg='结构/原始输入须由所属工具消费后解释，未输出量值'
   st=classify(p,s,items);main=rel+' / '+p;seen[k]=(st,len(items),main,msg)
   wr([rel,p,oid,st,len(items),main,msg])
   for a in items:push([rel,p,oid,*a])
  ob.close()
