"""Read every generated libcudacxx PTX overload and reconcile its family with implementation/test locations."""
import csv,gzip,re
from pathlib import Path
import r03_b_source as S
rel='reference-projects/flashinfer/3rdparty/cccl';rev='876867684f7f'
lock=next(r for r in csv.DictReader(open(S.BASE/'r03_a_locks.tsv'),delimiter='\t') if r['path']==rel)
assert lock['sha'].startswith(rev);rev=lock['sha'];repo=S.POOL/rel
names={p.decode():m.split()[-1].decode() for entry in S.g(repo,'ls-tree','-r','-z',rev).split(b'\0') if entry for m,p in [entry.split(b'\t',1)]}
obj=S.Objects(repo)
header='libcudacxx/include/cuda/__ptx/instructions/generated/'
test='libcudacxx/test/libcudacxx/cuda/ptx/generated/'
with gzip.open(S.BASE/'r03_b_cccl_ptx.tsv.gz','wt',compresslevel=3) as f:
 w=S.tsv(f,'source_doc|doc_blob|heading_line|declaration_line|ptx_spelling|doc_isa_code|doc_target_tokens|wrapper_symbol|typed_arguments|header_path|header_blob|wrapper_definition_lines|test_path|test_blob|evidence')
 for path,oid in names.items():
  if not path.startswith('docs/libcudacxx/ptx/instructions/generated/') or not path.endswith('.rst'):continue
  family=Path(path).stem;h=header+family+'.h';t=test+family+'.h';hc=obj.read(names[h]).splitlines() if h in names else []
  defs={}
  for j,l in enumerate(hc,1):
   m=re.search(r'_CCCL_DEVICE[^()]*?\b(\w+)\s*\(',l)
   if m:defs.setdefault(m[1],[]).append(j)
  hc_text='\n'.join(hc)
  for m in re.finditer(r'(?m)^\s*_CCCL_DEVICE[^;{}()]{1,450}?\b(\w+)\s*\(',hc_text):
   pos=hc_text.count('\n',0,m.start(1))+1
   if pos not in defs.setdefault(m[1],[]):defs[m[1]].append(pos)
  src=obj.read(oid);lines=src.splitlines();heads=[i-1 for i,l in enumerate(lines) if i>0 and re.fullmatch(r'\^+',l.strip())]
  for i,start in enumerate(heads):
   stop=heads[i+1] if i+1<len(heads) else len(lines)
   block='\n'.join(lines[start:stop]);met=re.search(r'PTX ISA[ \t]+(\d+(?:\.\d+)?)(?:[ \t]*,([^\n]+))?',block)
   sig=re.search(r'__device__\s+static\s+inline\s+[^;{]*?\b(\w+)\s*\(\s*([^;]*?)\s*\)\s*;',block)
   sm=','.join(re.findall(r'SM_\d+[a-z]?',met[2],re.I)) if met and met[2] else ''
   fn=sig[1] if sig else '';dg=start+1+block[:sig.start()].count('\n') if sig else ''
   args=' '.join(sig[2].split()) if sig else ''
   hlines=defs.get(fn,[])
   w([path,oid,start+1,dg,lines[start].strip(),met[1] if met else '',sm,fn,args,h,names.get(h,''),','.join(map(str,hlines)),t if t in names else '',names.get(t,''),'该固定 CCCL wrapper 的发行元数据；实现原门禁、可用目标与实卡另分；同名重载按参数区分'])
# Expand every exact class of test target separately; preserve original predicate rather than assuming generic architecture compatibility.
with gzip.open(S.BASE/'r03_b_cccl_ptx_tests.tsv.gz','wt',compresslevel=3) as f:
 w=S.tsv(f,'source_test|blob|source_line|target_guard|ptx_spelling|wrapper|test_kind')
 for p,oid in names.items():
  if not (p.startswith(test) and p.endswith('.h')):continue
  ls=obj.read(oid).splitlines();guards=[i for i,l in enumerate(ls) if 'NV_IF_TARGET(' in l]
  for j,a in enumerate(guards):
   b=guards[j+1] if j+1<len(guards) else len(ls);block='\n'.join(ls[a:b])
   guard=re.search(r'NV_IF_TARGET\(\s*(NV_[A-Z_]+(?:\([^)]+\)|\d+[af]?))',block)
   ins=re.search(r'(?m)^\s*//\s+([a-z][\w.:]+)(?=[\s;])',block)
   calls=re.findall(r'cuda::ptx::([A-Za-z_0-9]+)\)\)',block)
   w([p,oid,a+1,guard[1] if guard else '详见原行',ins[1] if ins else '',calls[-1] if calls else '','函数指针实例化检查；须拿测试执行记录另证'])
obj.close()
