from r15_b_common import *
from r15_b_assert import source,url
from urllib.parse import unquote
from functools import lru_cache
import bisect
from collections import defaultdict
MACRO=re.compile(r'^\s*(?:TYPED_TEST(?:_P)?|TEST(?:_P|_F)?|CUTLASS_TEST_L\d+)\s*\(')
URL=re.compile(r'https://github\.com/[^/)]+/[^/)]+/blob/([0-9a-f]{40})/([^ )#]+)#L(\d+)(?:-L\d+)?')
def call_at(ls,n,sym):
 st='\n'.join(ls[n-1:n+160]);m=re.search(r'\b'+re.escape(sym)+r'\s*\(',st[:len(ls[n-1])+130])
 if not m:return None
 start=m.end();d=0;quote='';escape=False;arg='';vs=[];i=start
 while i<len(st):
  c=st[i]
  if quote:
   arg+=c
   if escape:escape=False
   elif c=='\\':escape=True
   elif c==quote:quote=''
   i+=1;continue
  if c in ('"',"'"):quote=c;arg+=c;i+=1;continue
  if st[i:i+2]=='//':
   ni=st.find('\n',i)
   if ni<0:return None
   i=ni;arg+=' ';continue
  if st[i:i+2]=='/*':
   ni=st.find('*/',i+2)
   if ni<0:return None
   i=ni+2;arg+=' ';continue
  if c==')' and d==0:
   if arg.strip():vs.append(' '.join(arg.split()))
   return vs
  if c==',' and d==0:vs.append(' '.join(arg.split()));arg=''
  else:
   if c in '([{':d+=1
   if c in ')]}':d-=1
   arg+=c
  i+=1
 return None
@lru_cache(maxsize=2000)
def ranges(repo,bl):
 ls=source(repo,bl);out=[];q=None;lev=0;hit=False
 for n,l in enumerate(ls,1):
  st=l.split('//')[0]
  if MACRO.match(st):
   if q:out[-1][1]=n-1
   m=re.search(r'(?:TYPED_TEST(?:_P)?|TEST(?:_P|_F)?|CUTLASS_TEST_L\d+)\s*\(\s*([^,()]+)\s*,\s*([^,){}]+)', ' '.join(x.split('//')[0].strip()for x in ls[n-1:n+6]))
   if not m:continue
   q=[n,None,' / '.join(' '.join(x.split())for x in m.groups())];out.append(q);lev=0;hit=False
  if q:
   lev+=st.count('{')-st.count('}');hit|='{'in st
   if hit and lev<=0:q[1]=n;q=None
 if q:q[1]=len(ls)
 return [v[0]for v in out],out
def scope(repo,bl,n):
 ns,rr=ranges(repo,bl);idx=bisect.bisect_right(ns,n)-1
 return rr[idx][2] if idx>=0 and rr[idx][0]<=n<=rr[idx][1] else ''
def run():
 src={(r['rev'],r['path']):(r['repo'],r['blob']) for _,r in rows('r11_a_source_files.tsv.gz') if r['path'].endswith(('.cu','.h','.cuh','.hpp','.cc','.cpp','.inl','.cxx'))};fixed=[];allchecks=[];stats=Counter()
 for p in (W/'programming').rglob('*.md'):
  if p.name.endswith('-guide.md'):continue
  s=p.read_text();rel=p.relative_to(W).as_posix()
  if not any(t in s for t in ('::TEST','::TYPED_TEST','::CUTLASS_TEST','测试失败的条件是','入口拒绝的条件是','测试要求传入谓词','测试失败的条件','该模板的必要谓词','具体源行','近似','/test/unit/')):continue
  ls=s.splitlines();changed=False;heading=''
  for j,line in enumerate(ls):
   if line.startswith('#'):heading=line;continue
   if not line.startswith('<a id="') or (ma:=URL.search(line)) is None:continue
   repo,bl=src.get((ma[1],unquote(ma[2])),('',''));n=int(ma[3]);path=unquote(ma[2])
   if not bl:continue
   is_test=bool(re.search(r'(?:^|/)(?:test|tests|testing)/',path))
   ambiguous=bool(re.search(r'`(?:::(?:TYPED_TEST|TEST|CUTLASS_TEST)[\w:]*)`',line))
   if is_test:
    real=scope(repo,bl,n)
    if real and len(real)<210 and (ambiguous or '::TEST' in heading or 'builder-source-conditions' in p.name or 'associated-types' in p.name and line.startswith('<a id=') and ('GEMM kernel 在此' in line or 'collective builder' in line)):
     if ambiguous:line=re.sub(r'`(?:::(?:TYPED_TEST|TEST|CUTLASS_TEST)[\w:]*)`',lambda m:code(real),line)
     elif code(real) not in line:line=line.replace('</a>','</a> '+code(real)+'。',1)
     stats['scope']+=1
   original=source(repo,bl)[n-1].strip();m=re.search(r'\b(EXPECT_TRUE|ASSERT_TRUE|EXPECT_FALSE|ASSERT_FALSE|EXPECT_EQ|ASSERT_EQ|EXPECT_NE|ASSERT_NE|EXPECT_NEAR|ASSERT_NEAR|TORCH_CHECK|FLASHINFER_CHECK|DG_HOST_ASSERT)\s*\(',original)
   if m and re.search('测试失败的条件|入口拒绝的条件|断言比较|当前构建启用断言|测试需要|所需谓词|测试要求传入谓词|要求两项相等|比较前两项并采用',line):
    fn=m[1];args=call_at(source(repo,bl),n,fn);start=line.index('</a>')+4;end=line.rfind(' [')
    if args and end>=start:
     expected=1 if fn.endswith(('TRUE','FALSE'))or fn in ('TORCH_CHECK','FLASHINFER_CHECK','DG_HOST_ASSERT') else 3 if fn.endswith('NEAR')else 2
     if len(args)>=expected and sum(len(a)for a in args[:expected])<500:
      if expected==1:
       cond=args[0]
       if re.search(r'TestSmall|TestAll',cond):
        what='测试驱动 '+code(cond)+' 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。'
       elif fn.endswith('FALSE'):what='测试要求 '+code(cond)+' 为 false。'
       elif fn in ('TORCH_CHECK','FLASHINFER_CHECK','DG_HOST_ASSERT'):what='入口要求 '+code(cond)+' 为真，不满足时走原检查的拒绝路径。'
       else:what='测试要求 '+code(cond)+' 为 true。'
      elif fn.endswith('NEAR'):what='将 '+code(args[0])+' 与 '+code(args[1])+' 比较，允许的绝对偏差为 '+code(args[2])+'。'
      else:what='测试要求 '+code(args[0])+(' 不等于 ' if fn.endswith('NE') else ' 等于 ')+code(args[1])+'。'
      who=scope(repo,bl,n) if is_test else '';head=code(who)+'。' if who else ''
      line=line[:start]+' '+head+what+line[end:];stats['conditions']+=1
      allchecks.append((rel+'#'+line.split('"')[1],repo,path,bl,n,fn,sh('|'.join(args[:expected]))))
   if line!=ls[j]:ls[j]=line;changed=True
  if changed:p.write_text('\n'.join(ls)+'\n')
 dump('r15_b_test_expression_rechecks.tsv.gz','primary repo path blob source_line macro exact_argument_sha256',allchecks)
 print(stats)
if __name__=='__main__':run()
