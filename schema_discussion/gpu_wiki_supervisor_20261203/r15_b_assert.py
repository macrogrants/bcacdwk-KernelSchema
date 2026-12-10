"""Read frozen blobs and interpret source-level static shape, type and operand predicates."""
from r15_b_common import *
from r03_b_source import POOL,Objects,valid_license
from functools import lru_cache
from urllib.parse import quote
from r15_b_syntax import enclosing
import subprocess,bisect,collections
right={};locks={r['repo']:r['rev'] for r in allrows('r09_b_h1_locks.tsv')};pools={};urls={}
@lru_cache(maxsize=96)
def source(repo,blob):
 if repo not in pools:pools[repo]=Objects(POOL/repo)
 return pools[repo].read(blob).splitlines()
def url(repo,path,start,end=None):
 if repo not in urls:urls[repo]=subprocess.run(['git','-C',str(POOL/repo),'remote','get-url','origin'],capture_output=True,text=True).stdout.strip().removesuffix('.git')
 base=urls[repo]
 return base+'/blob/'+locks[repo]+'/'+quote(path,safe='/')+'#L'+str(start)+(('-L'+str(end)) if end and end!=start else '')
def translated_operand(s):
 s=s.strip().replace('cute::','')
 # Number of elements along a CuTe mode; do not erase nested coordinates.
 for a,b in [('tCsA','A 的消费分片'),('tCsB','B 的消费分片'),('tCrA','A 的寄存器分片'),('tCrB','B 的寄存器分片'),('accum','累加器视图'),('sA','A 的共享视图'),('sB','B 的共享视图')]:
  s=re.sub(r'\b(size|rank)<\s*([0-9]+)\s*>\('+a+r'\)',lambda m:b+'的 mode '+m[2]+(' 长度' if m[1]=='size' else ' 秩'),s)
 s=re.sub(r'\bsize<([0-9, ]+)>\((\w+)\)',lambda m:m[2]+' 的 mode '+m[1]+' 长度',s)
 s=re.sub(r'\brank\((\w+)\)',r'\1 的秩',s)
 s=re.sub(r'\bsizeof\s*\(([^()]*)\)',r'\1 的字节数',s)
 return s
def split_ops(s,op):
 out=[];pos=0;start=0;depth=0
 while pos<len(s):
  c=s[pos]
  if c in '([':depth+=1
  elif c in ')]':depth-=1
  if depth==0 and s.startswith(op,pos):out.append(s[start:pos]);start=pos+len(op);pos=start;continue
  pos+=1
 return [*out,s[start:]]
def strip(s):
 s=s.strip()
 while s.startswith('(') and s.endswith(')'):
  d=0;match=True
  for i,c in enumerate(s):
   d+=(c=='(')-(c==')')
   if d==0 and i<len(s)-1:match=False;break
  if not match:break
  s=s[1:-1].strip()
 return s
def explain(x):
 s=strip(re.sub(r'\bnot\b','!',re.sub(r'\band\b','&&',re.sub(r'\bor\b','||',x)))).strip()
 if s=='false' or 'dependent_false<' in s or 'always_false<' in s:return '进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载'
 if s=='true':return '此静态谓词恒真；本条不额外限制可用输入'
 if s.startswith('!'):
  z=strip(s[1:])
  if z.startswith('!'):return explain(z[1:])
 if 'IsRuntimeDataTypeA' in s and 'IsRuntimeDataTypeB' in s and '||' in s and '&&' in s:return 'A、B 必须同时由运行时选择数据类型，或同时由静态元素类型决定；只动态指定一侧会触发这条断言'
 for pat,msg in [('is_rmem','寄存器存储'),('is_tmem','Tensor Memory'),('is_smem','共享内存'),('is_gmem','全局存储'),('is_static','编译期静态形状或布局'),('is_integral','整型'),('is_void','void 类型'),('is_sparse','稀疏元素类型'),('is_layout','布局类型'),('is_tuple','元组类型'),('is_row_or_col_major','行或列主序'),('is_input_fp8','受这条路径支持的 FP8 输入')]:
  mt=re.fullmatch(r'(!?)\s*(?:[\w:]+::)?'+pat+r'(?:_v)?<([^;]+?)>(?:::value|\{\}|\(\))?',s)
  if mt and not any(q in mt[2] for q in ('&&','||')):return code(mt[2])+(' 必须排除' if mt[1] else ' 必须满足')+msg+'条件'
 for pat,msg in [('evenly_divides','前一形状须能按后一 tiler 整分'),('congruent','两个 mode 的嵌套结构必须相容'),('has_single_bit','输入的置位数必须为一')]:
  mt=re.fullmatch(r'(?:cute::)?'+pat+r'\((.+)\)',s)
  if mt:return msg+'，传入 '+code(mt[1])
 if '?' in s:return ''

 for tok,lang in [('||','；至少满足其一：'),('&&','；同时要求：')]:
  parts=split_ops(s,tok)
  if len(parts)>1:
   rr=[explain(part) for part in parts]
   return ('以下任选一项：' if tok=='||' else '同时满足：')+'；'.join('（'+z+'）' for z in rr) if all(rr) else ''
 m=re.fullmatch(r'(?:!\(\s*)?(.+?)\s*%\s*([A-Za-z0-9_:]+)\s*(?:==\s*0|\))',s)
 if m:return code(translated_operand(m[1]))+' 可被 '+code(m[2])+' 整除'
 m=re.fullmatch(r'(!?)(?:[\w:]+::)?is_(same|same_v|base_of|convertible)(?:_v)?\s*<\s*(.+?)\s*,\s*(.+?)\s*>\s*(?:::value|\{\})?',s)
 if m:
  action={'same':'类型相同','same_v':'类型相同','base_of':'为后者的基类','convertible':'可转换到后者'}
  return code(m[3])+'、'+code(m[4])+(' 必须不满足“' if m[1] else ' 必须满足“')+action[m[2]]+'”'
 m=re.match(r'^(.+?)\s*(==|!=|>=|<=|(?<![<:])>(?![>:])|(?<![>:])<(?![<:]))\s*(.+)$',s)
 if m:
  # protect template angle brackets by preferring unambiguous comparison tokens or spaced comparisons.
  cmp=re.search(r'==|!=|>=|<=| (?P<lt><) | (?P<gt>>) ',s)
  if not cmp:return ''
  op=cmp[0].strip();l,r=s[:cmp.start()].strip(),s[cmp.end():].strip()
  return code(translated_operand(l))+{'==':' 必须等于 ','!=':' 必须不同于 ','<=':' 最大为 ','>=':' 最小为 ','<':' 必须小于 ','>':' 必须大于 '}[op]+code(translated_operand(r))
 m=re.fullmatch(r'(!?)(?:[\w:]+::)?(is_[a-z_]+)\s*<(.+)>\s*(?:::value|\{\})?',s)
 if m:return code(m[3])+(' 必须通过 ' if not m[1] else ' 必须不满足 ')+code(m[2])+' 类型判定'
 if re.fullmatch(r'!?[\w:]+',s):return code(s.lstrip('!'))+(' 必须为假' if s.startswith('!') or s=='false' else ' 必须为真')
 return ''
def parse(lines,line):
 src=' '.join(re.sub(r'//.*','',l.strip()) for l in lines[line-1:line+18])
 m=re.search(r'\b(?:static_assert|CUTE_STATIC_ASSERT(?:_V)?|_CCCL_STATIC_ASSERT)\s*\(',src)
 if not m or m.start()>160:return None
 b=m.end();d=1;pos=b
 while pos<len(src) and d:
  c=src[pos]
  if c=='"': # diagnostic starts after comma
   break
  if c=='(':d+=1
  if c==')':d-=1
  pos+=1
 x=src[b:pos if d else pos-1].strip().rstrip(',').strip()
 if not x or len(x)>285 or '//' in x or '[complex' in x:return None
 return x
def host(repo,path,expr):
 if '/libcudacxx/std/' in path or path.startswith('libcudacxx/include/cuda/std/'):
  if re.search(r'__CUDA_ARCH__|threadIdx|warp|__syncthreads|cudaMalloc|atomic_ref|thread_scope_|__shared__|__global__',expr):return ''
  return 'libcu++ 标准库类型、表达式或语言一致性测试；此断言自身未约束 kernel、GPU 地址空间或执行范围'
 if re.search(r'(?:cuda/iterators|thrust/(?:testing|thrust)/.*iterator|cute/container/tuple)',path) and re.search(r'(?:iterator|tuple|swappable|trivial|convertible|::value_type|is_same|is_constructible|declval|sizeof\.\.\.)',expr) and not re.search('thread|device_ptr|device_system|shared|global|warp',expr,re.I):return '迭代器或 tuple 的通用 C++ 接口一致性，原断言无设备独有条件'
 return ''
def area(path,repo):
 a=re.search(r'(?:sm|SM)[_-]?([56789]\d|1[012]\d)[af]?',path)
 arch=('sm'+a[1]) if a else ('blackwell' if 'blackwell' in path.lower() else 'hopper' if 'hopper' in path.lower() else 'portable')
 where=next((v for k,v in [('epilogue','epilogue'),('collective','collective'),('gemm','gemm'),('mma','mma'),('copy','copy'),('cuda/__ptx','ptx'),('attention','attention'),('flash_attn','attention'),('fmha','attention'),('conv','conv'),('reduce','reduce'),('pipeline','pipeline'),('thrust','thrust'),('cub/','cub'),('nccl','nccl')] if k in (path+' '+repo).lower()),'primitives')
 return arch,where
def deliver():
 existing=W/KERN
 existing.write_text('\n'.join(l for l in existing.read_text().splitlines() if not ('-compile-constraints' in l and l.strip().startswith('[')))+'\n')
 for f in (W/'programming/cuda-cpp').glob('*-compile-constraints*.md'):f.unlink()
 for _,r in rows('r11_a_source_files.tsv.gz'):right[r['repo'],r['path']]=r['license']
 chosen=defaultdict(list);out={};counts=Counter();approved={int(r['r3_and_r11_member_row']):r for r in allrows('r14_b_group8.tsv')}
 for _,r in rows('r15_b_members.tsv.gz'):
  if r['kind']!='compile assertion' or not r['primary']:continue
  i=int(r['member']);repo,path=r['repo'],r['path'];lic=right.get((repo,path),'')
  if i in approved:
   x=approved[i];out[i]=[r['group'],r['primary'],repo,path,r['blob'],r['line'],x['decision'],x['r14_primary']];continue
  if not valid_license(lic) or not r['blob'] or not r['line'].isdigit():out[i]=[r['group'],r['primary'],repo,path,r['blob'],r['line'],'待核：抽取索引未提供可独立使用的父锁、行或文件许可',''];continue
  chosen[repo,path,r['blob'],lic].append(r)
 groups=defaultdict(dict);seen={}
 for (repo,path,blob,lic),items in chosen.items():
  ll=source(repo,blob);arch,cat=area(path,repo);scopefile=Path(path).stem
  for r in items:
   i=int(r['member']);ln=int(r['line']);x=parse(ll,ln);decision='';target=''
   common=host(repo,path,x or r['normalized'])
   if re.search(r'(?:^|/)(artifacts|sources)/prs/',path):decision='排除：第三方 PR 摘录在此父来源不单独发布；独立上游修订另证'
   elif common:decision='排除：'+common
   elif not x:decision='待核：断言跨句、宏或条件表达式需专门语义判定'
   elif (note:=explain(x)):
    # One physical predicate can belong to multiple parent revisions. Same object, path, predicate and license are required.
    scope=r['scope'].split(' / ')[0].strip();scope=scope if scope and len(scope)<100 else ''
    if not scope or scope in ('Params','TC','ProblemShape_MNK','ClusterShape_MNK','ResidueMNK','CopyPolicy','KTileIterator','TmemShape_MN'):
     ss='\n'.join(ll[max(0,ln-500):ln]);oc=re.findall(r'\b(?:class|struct)\s+([\w]+)(?=[\s:<{])',ss);typ=next((n for n in reversed(oc) if n not in ('Params','Arguments','SharedStorage') and len(n)>2),None)
     scope=typ or scope or scopefile
    # Structural context: file-qualified and original assertion. The reader chooses this specialization from its concrete source site.
    actual,cond=enclosing(repo,blob,ln)
    scope=actual if actual and len(actual)<120 else scope
    gid=(arch,cat,scopefile,scope,x,lic,blob,str(ln),cond); ident=('gate-'+sh('|'.join(gid))[:16])
    groups[arch,cat].setdefault(gid,{'id':ident,'note':note,'source':[],'indices':[]})
    item=groups[arch,cat][gid];loc=(repo,path,ln,blob)
    if loc not in item['source']:item['source'].append(loc)
    item['indices'].append(i);decision='已写：具名源码断言与参数关系';target=ident
   else:decision='待核：条件有专用位运算、失败特化或复合模板类型'
   out[i]=[r['group'],r['primary'],repo,path,blob,r['line'],decision,target];counts[decision.split('：')[0]]+=1
 for (arch,cat),g in sorted(groups.items()):
  rr=sorted(g.items(),key=lambda v:v[0][2:5]);p0=KERN+'#libraries'
  for j,batch in enumerate(chunks(rr,110),1):
   pagepath='programming/cuda-cpp/'+arch+'-'+cat+'-compile-constraints'+('-'+str(j) if len(rr)>110 else '')+'.md';o=[]
   for (file,scope),items in __import__('itertools').groupby(batch,key=lambda z:(z[0][2],z[0][3])):
    o.append('## '+esc(file)+' · '+code(scope))
    for gid,item in items:
     orig=item['source'][0];repo,path,ln,blob=orig
     upstreams=defaultdict(set)
     for rep,path_,ln_,bl in item['source']:upstreams[rep.split('/')[-1]+'@'+locks[rep][:8]].add((rep,path_,ln_))
     # presence in any specific revision is verifiable from the per-location ledger; do not imply all file versions share unrelated members.
     cite=' · '.join('['+label+' 第 '+str(loc[2])+' 行]('+url(*loc)+')' for label,locs in sorted(upstreams.items()) for loc in [sorted(locs)[0]])
     loc=sorted(item['source'],key=lambda z:(z[0]!='reference-projects/cutlass',len(z[0]),z[0]))[0]
     cite='['+loc[0].split('/')[-1]+'@'+locks[loc[0]][:8]+' 第 '+str(loc[2])+' 行]('+url(loc[0],loc[1],loc[2])+')'
     condition=('当 '+code(gid[-1])+' 生效时，' if gid[-1] else '')
     o.append(region(pagepath,item['id'])+' '+condition+item['note']+'。 '+cite)
     for i in item['indices']:out[i][-1]=pagepath+'#'+item['id']
   page(pagepath,arch.upper()+' '+cat+' · 编译时的形状与类型条件'+('（'+str(j)+'）' if len(rr)>110 else ''),'以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。', '\n\n'.join(o),p0)
   sub(p0,link(p0,pagepath,arch.upper()+' '+cat+' · '+rr[0 if j==1 else (j-1)*110][0][2]+' 等模板'+('（'+str(j)+'）' if len(rr)>110 else ''))+'。')
 dump('r15_b_assertions.tsv.gz','member group prior_primary repo path blob line disposition primary',([i,*v] for i,v in sorted(out.items())))
 print(counts,flush=True)
if __name__=='__main__':deliver()
