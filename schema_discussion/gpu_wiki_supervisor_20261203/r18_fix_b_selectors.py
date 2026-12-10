from r18_fix_b_base import *
from collections import defaultdict
from r16_b2_core import roots,POOL
REVS=['37f3a01eeef7ac7f404343b2cc67e8f0c21018f2','e8ecfad75b44d1ad56264f5001d877e9e47fe080']
def source(rv):
 rp=next(k for k,v in roots().items() if v==rv);p=('3rd/cutlass/' if rv==REVS[0] else '')+'include/cute/arch/mma_sm90.hpp'
 return p,subprocess.check_output(['git','-C',str(POOL/rp),'show',rv+':'+p]).decode().splitlines()
def analyze(rv,src=None):
 p,ls=src or source(rv);out=defaultdict(list)
 headers=[(i+1,s.strip()[:-2]) for i,s in enumerate(ls) if re.fullmatch(r'\s*(?:ss|rs)_op_selector(?:_sparse)?\(\)\s*',s)]
 for f,(start,name) in enumerate(headers):
  end=headers[f+1][0]-1 if f+1<len(headers) else len(ls)
  frames=[]
  for n in range(start+1,end+1):
   line=ls[n-1].split('//')[0].strip()
   if line.startswith('return ') and re.search(r'(?:SM90_|MMA_)[A-Za-z0-9_]+',line):
    predicates=[v for frame in frames for v in frame]
    equal_AB=False;types={};kval=set();majors=set();nvals=set()
    for i,cond in predicates:
     for letter,value in re.findall(r'is_same_v<Element([ABC]),\s*([\w:]+)>',cond):
      if value in ('ElementA','ElementB'):equal_AB=True
      else:types[letter]=value
     if 'static_assert' in cond:
      for m in re.findall(r'Major([AB]) ==',cond):majors.add(m)
      m=re.search(r'size<2>\(TileShape_MNK\{\}\) % (\d+)',cond)
      if m:kval.add(int(m[1]))
     if m:=re.search(r'Tile_N % (\d+) == 0',cond):nvals.add(int(m[1]))
    if equal_AB and 'B' not in types:types['B']=types['A']
    assert types.keys()=={'A','B','C'} and len(kval)==len(nvals)==1,(rv,n,types,kval,nvals,line)
    mandatory=[(i,c) for i,c in predicates if 'static_assert' in c and not 'Tile_N %' in c]
    out[name,types['C'],types['A'],types['B']].append((n,tuple(sorted(majors)),next(iter(kval)),next(iter(nvals)),mandatory,start,p))
   if line.startswith('static_assert(') and frames:frames[-1].append((n,line))
   # Replace expression-level {} so TileShape{} and value-initialized return values are neutral.
   t=re.sub(r'"[^"]*"','""',line).replace('{}','')
   for ch in t:
    if ch=='{':frames.append([(n,line)] if re.match(r'(?:else )?if constexpr\s*\(',line) else [])
    elif ch=='}':
     if frames:frames.pop()
   if n>start+2 and not frames and line=='}':break
 return out
def update(s):
 tables={rv:analyze(rv) for rv in REVS};proof=[];checked=[]
 for rv,by in tables.items():
  for (name,acc,a,b),routes in by.items():
   assert len({(v[1],v[2]) for v in routes})==1
   for n,maj,k,width,conditions,start,path in routes:
    assert any('is_static<TileShape_MNK>' in st for _,st in conditions) and any('rank(TileShape_MNK{}) == 3' in st for _,st in conditions) and any('size<0>(TileShape_MNK{}) % 64' in st for _,st in conditions)
    proof.append((rv,path,name,acc,a,b,n,width,k,','.join(maj),','.join(str(i) for i,_ in conditions)))
 lines=s.splitlines()
 for i,l in enumerate(lines):
  if 'id="select-' not in l:continue
  fields=l.strip('|').strip().split(' | ');a0=re.search(r'id="([^"]+)"',fields[0])[1];name=fields[0].split('</a>')[-1];acc=fields[1];a,b=fields[2].split(' × ');rv=next(rv for rv in REVS if rv in fields[5]);known=tables[rv][name,acc,a,b];assert known,(name,acc,a,b,rv)
  _,major,k,_,conditions,start,path=known[0]
  assert int(fields[3])==k
  display='、'.join(major) if major else 'A/B 均不受此 K-major 限制'
  fields[4]=display;fields[5]=fields[5].replace('[类型与 N 选择]',f'[{rv[:8]} · 类型与 N 选择]')
  lines[i]='| '+' | '.join(fields)+' |'
  checked.append((a0,rv,name,acc,a,b,k,display,','.join(str(n) for n,_ in conditions)))
 assert len(checked)==70
 s='\n'.join(lines)+'\n';s=s.replace('分支内另要求 K-major','实际必须 K-major 的操作数')
 s=s.replace('下表“分支内另要求”叠加在入口条件上。','下表列出入口、累加类型父分支与实际 A/B 叶分支合计要求的 K-major 操作数。RS 的寄存器 A 始终取 K-major，SS 的适用范围随类型变化。')
 key='| 固定 selector |'
 extra='''以静态 (M,N,K)=(128,64,32) 选普通 INT8→INT32：A、B 的有符号/无符号四种有序组合在两版 SS 和 RS 都要求 **A、B 同为 K-major**。37f3a01e 在 INT32 父分支检查 A、B 和 K%32；e8ecfad7 在相应类型叶分支检查。A=K、B=MN 会拒绝，即使叶中没有第二条 MajorB 断言。把 A 改为 MN 也会拒绝。稀疏 selector 另按表中 K%64 的行核算。 [旧 SS 父分支](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/arch/mma_sm90.hpp#L657-L664) · [旧 RS 父分支](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/arch/mma_sm90.hpp#L1110-L1118) · [新版 RS 的 S8×U8 叶](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L6819-L6827)

'''
 s=s.replace(key,extra+key)
 write('selector_source.tsv.gz','revision source selector accumulator A B atom_return_line atom_N K_divisor effective_K_major inherited_assertion_lines',proof)
 write('selector_rows.tsv','anchor revision selector accumulator A B K_divisor effective_K_major inherited_assertion_lines',checked)
 return s
if __name__=='__main__':print(len(update(archive()[PROGRAM[1]])))
