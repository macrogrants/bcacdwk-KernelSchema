"""Find target references throughout every locked tree. Guards/returns are structured from Python AST separately."""
import ast,bisect,collections,concurrent.futures,csv,gzip,os,re,subprocess,warnings
from pathlib import Path
import r03_b_source as S
warnings.filterwarnings('ignore')
# Keep case-insensitive SKU and compute target distinct; ignore arbitrary versions like Python 3.10.3.
pat=r'(?<![A-Za-z0-9])(?:L20D|G?B300)(?![A-Za-z0-9])|(?:sm_?103[af]?|compute_103[af]?)(?![0-9])|(?<![0-9])10\.3[af](?![a-z0-9])|(?:CC|SM|compute[ _-]?capability)\s*[:=]?\s*10\.3(?![0-9])|(?:__CUDA_ARCH__[^;\n]{0,15}1030)|(?:sm_version|sm_arch|cc|compute_capability|device_capability|arch)\s*(?:==|>=|in)\s*(?:103|\(\s*10,\s*3\s*\))' 
tok=re.compile(pat,re.I)
def handler(row):
 rev=row['sha'];rel=row['path'];key='aka' if rel=='.' else S.safe_key(rel)
 srcfile=S.OUT/(key+'.'+rev[:12]+'.files.tsv.gz')
 if not srcfile.is_file():return []
 with gzip.open(srcfile,'rt') as f:by={x['path']:x for x in csv.DictReader(f,delimiter='\t')}
 repo=S.POOL/rel
 proc=subprocess.Popen(['git','-C',str(repo),'grep','--threads=1','-z','-I','-n','-i','-E',r'(^|[^[:alnum:]])(l20d|g?b300)([^[:alnum:]]|$)|sm_?103|compute_103|10\.3[af]|compute[ _-]?capability.{0,4}10\.3|__CUDA_ARCH__.{0,15}1030|(sm_version|sm_arch|cc|compute_capability|device_capability|arch).{0,6}(103|\( *10, *3 *\))',rev,'--', '*.py','*.cu','*.cuh','*.cpp','*.h','*.hpp','*.inl','*.c','*.md','*.rst','*.sh','*.json','*.cmake','*CMakeLists.txt','*.ptx','*.sass'],stdout=subprocess.PIPE,stderr=subprocess.DEVNULL)
 grouped=collections.defaultdict(list)
 for raw in proc.stdout:
  parts=raw.split(b'\0',2)
  if len(parts)!=3:continue
  ref,n,l=parts;p=ref.decode(errors='replace').split(':',1)[-1];q=l.decode(errors='replace');ts=list(dict.fromkeys(x[0] for x in tok.finditer(q)))
  if not ts:continue
  grouped[p].append((int(n),','.join(ts),q.strip()))
 if proc.wait() not in (0,1):raise RuntimeError(rel)
 result=[];obj=S.Objects(repo)
 for p,rows in grouped.items():
  rec=by[p];oid=rec['blob'];status=rec['disposition'];lic=rec['license']
  allowed=status in ('pending-technical','partial-derived') and S.valid_license(lic)
  suffix=Path(p).suffix.lower();tree=None
  if allowed and suffix=='.py':
   try:tree=ast.parse(obj.read(oid))
   except (SyntaxError,ValueError,RecursionError):pass
  indexed=collections.defaultdict(list)
  if tree:
   line_numbers={a[0] for a in rows}
   def visit(node,context=''):
    if isinstance(node,(ast.FunctionDef,ast.AsyncFunctionDef,ast.ClassDef)): context=(context+'.'+node.name).strip('.')
    if isinstance(node,ast.If) and node.test:
     a=node.lineno;b=node.test.end_lineno
     touched=[n for n in line_numbers if a<=n<=b]
     if touched:
      cond=S.shortexpr(ast.unparse(node.test)); ops=[]
      for stat in node.body:
       if isinstance(stat,ast.Return) and stat.value:
        ops.append('return '+S.shortexpr(ast.unparse(stat.value)))
       elif isinstance(stat,ast.Raise) and stat.exc:
        ops.append('raise '+(ast.unparse(stat.exc.func) if isinstance(stat.exc,ast.Call) else ast.unparse(stat.exc)))
       elif isinstance(stat,(ast.Assign,ast.AnnAssign)):
        val=stat.value
        if val is not None and isinstance(val,(ast.Name,ast.Call,ast.Constant,ast.Attribute)):ops.append('assign '+S.shortexpr(ast.unparse(stat),110))
      for n in touched:indexed[n].append((context,cond+' => '+', '.join(ops)))
    for c in ast.iter_child_nodes(node):visit(c,context)
   try:visit(tree)
   except RecursionError:pass
  for n,token,l in rows:
   context='';cond='';kind='原句/入口尚待身份和适用性核验'
   if not allowed:kind='仅定位；'+status
   elif indexed[n]:kind='可执行分支';context,cond=indexed[n][-1]
   elif l.startswith(('#if','#elif')):kind='预处理目标门禁';cond=S.shortexpr(l[1:])
   elif re.search(r'(?:-gencode|arch=compute_|-arch=sm_|ARCH_LIST|CUDA_ARCHITECTURES)',l,re.I):kind='命令或构建目标';cond=','.join(dict.fromkeys(re.findall(r'(?:sm_|compute_)\d+[af]?|\d+\.\d+[af]?',l)))
   elif re.search(r'\b(?:struct|class|def|using)\s+\w*sm_?103\w*',l,re.I):kind='声明/名称';cond='声明本身只证明命名'
   elif 'todo' in l.lower() or l.startswith(('#','//','/*','*')):kind='注释/文档，需与可执行分支对比'
   elif suffix in ('.md','.rst'):kind='作者资料的定位；原机/构建/规范区分'
   result.append([rel,rev,p,oid,n,token,lic,kind,context,cond])
 obj.close()
 return result
if __name__=='__main__':
 rs=list(csv.DictReader(open(S.BASE/'r03_a_locks.tsv'),delimiter='\t'))
 dest=S.BASE/'r03_b_target_mentions.tsv.gz'
 with gzip.open(str(dest)+'.tmp','wt',compresslevel=3) as f:
  w=S.tsv(f,'repo|commit|path|blob|line|observed_target_spelling|license|status|symbol|derived_condition')
  with concurrent.futures.ThreadPoolExecutor(4) as pool:
   for rows in pool.map(handler,rs):
    for row in rows:w(row)
 os.replace(str(dest)+'.tmp',dest)
