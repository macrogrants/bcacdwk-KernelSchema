from r15_b_publish_core import *
from r15_b_assert import source
from r03_b_source import valid_license
from bisect import bisect_right
from functools import lru_cache
import ast
def expr(l,n):
 s=' '.join(z.split('//')[0].strip()for z in l[n:n+12]);m=re.match(r'(?:static_assert|CUTE_STATIC_ASSERT_V)\s*\(',s)
 if not m:return ''
 d=1;v=''
 for a in s[m.end():]:
  if a==',' and d==1:break
  if a=='(':d+=1
  if a==')':d-=1
  if not d:break
  v+=a
 x=' '.join(v.replace('&&',' and ').replace('||',' or ').split())
 return x if re.fullmatch(r'[\dMN%()\s<>=!aondr]+',x) and re.search(r'\b[MN]\b',x) else ''
@lru_cache(maxsize=128)
def scope_data(bl,repo):
 ls=source(repo,bl);cur='';positions=defaultdict(list)
 for i,line in enumerate(ls):
  if m:=re.match(r'\s*(?:struct|class)\s+(SM\d{2,3}_[A-Za-z0-9_]+)\b',line):cur=m[1]
  if cur and 'static_assert' in line:
   x=expr(ls,i)
   if x:positions[cur].append((i+1,x))
 return positions
@lru_cache(maxsize=512)
def grid(p):
 if not p or not any(re.search(r'\bM\s*==\s*\d+',x) for x in p) or not any('N' in x for x in p):return None
 # The recognized conjunctions have explicit finite ranges/choices on both axes; do not infer global limits from a sampling grid.
 nlimit=any(re.search(r'\bN\s*<=\s*256\b|\b256\s*>=\s*N\b',x) for x in p)
 nexact=any('N' in x and not re.search('[<>%]',x) and re.search(r'N\s*==\s*\d+',x) for x in p)
 if not nlimit and not nexact:return None
 trees=[]
 for x in p:
  try:t=ast.parse(x,mode='eval')
  except SyntaxError:return None
  if any(not isinstance(z,(ast.Expression,ast.BoolOp,ast.And,ast.Or,ast.Compare,ast.BinOp,ast.Mod,ast.Eq,ast.NotEq,ast.Gt,ast.GtE,ast.Lt,ast.LtE,ast.Constant,ast.Name,ast.Load)) or isinstance(z,ast.Name) and z.id not in ('M','N') for z in ast.walk(t)):return None
  trees.append(compile(t,'<shape predicate>','eval'))
 ms=set(int(v) for x in p for v in re.findall(r'M\s*==\s*(\d+)',x));result=[]
 for m in sorted(ms):
  ns=tuple(n for n in range(1,257) if all(eval(t,{'__builtins__':{}},{'M':m,'N':n}) for t in trees))
  if ns:result.append((m,ns))
 return tuple(result) or None
def dims(vals):
 if len(vals)>2 and len(set(b-a for a,b in zip(vals,vals[1:])))==1:return f'{vals[0]}–{vals[-1]}，步长 {vals[1]-vals[0]}'
 return '、'.join(map(str,vals))
def run():
 repo='reference-projects/cutlass';rev='e8ecfad75b44d1ad56264f5001d877e9e47fe080';path='include/cute/arch/mma_sm100_umma.hpp';bl=g(POOL/repo,'rev-parse',rev+':'+path).decode().strip();canon=scope_data(bl,repo);p='programming/cute-cpp/blackwell-mma-shape-constraints.md';par=CUTEOPS+'#atom'
 by=defaultdict(list);named={};source_rows=[];scope_map={}
 for sc,ps in canon.items():
  allowed=grid(tuple(x for _,x in ps))
  if not allowed:continue
  by[allowed].append((sc,ps));scope_map[sc]=allowed
 tbl=[]
 for a0,types in sorted(by.items(),key=lambda z:str(z[0])):
  sid='geometry-'+sh(str(a0))[:8];units=defaultdict(list)
  for sc,sp in types:
   gate= ('双 CTA' if '2X1SM' in sc.upper() or '2SM'in sc.upper() else '单 CTA');side='TS' if '_TS' in sc else 'SS' if '_SS' in sc else '具名特化';kind=sc.split('MMA_',1)[-1].split('_')[0]
   suffix=' sparse' if 'SPARSE' in sc else '';variant=kind+suffix
   if 'SCALED'in sc and not 'BLOCKSCALED' in sc:variant+=' scaled'
   units[gate+' / '+side].append(variant);named[sc]=p+'#'+sid
   source_rows.extend((sc,ln,x,p+'#'+sid)for ln,x in sp)
  shape='；'.join('M='+str(m)+'：N='+dims(ns)for m,ns in a0);sample=types[0];src=orig(repo,path,sample[1][0][0],sample[1][-1][0]+1,'具体门槛')
  desc='；'.join(k+' 的 '+', '.join(dict.fromkeys(val))for k,val in units.items())
  tbl.append([region(p,sid)+desc,shape,src])
 body='SM100 头把 M/N 作为模板形参。相同数值谓词且同一份源能证实的家族并列；表只回答几何门槛，dtype、主序、scale 和指令目标仍按具体 atom 验证。\n\n'+table(['实际参与范围、A 的来源与运算家族','允许的 M 和相应 N','代表特化'],tbl)
 c1=scope_map['SM100_MMA_F16BF16_SS'];c2=scope_map['SM100_MMA_F16BF16_TS'];assert 24 in dict(c1)[128] and 24 not in dict(c2)[128]
 example='取相同的 F16/BF16、单 CTA 和 M=128，令 N=24。SS 几何接受 24；A 改成 TMEM 的 TS 特化后，M=128 这一支要求 N 为 16 的倍数，因此 24 被拒，32 可过这条检查。改到两 CTA 的 TS 后最小/步长按对应行再核。这个差别解释了为什么不能把所有 M=128 的 atom 合并成一个“宽度不超过 256”条件。'+orig(repo,path,80,98,'SS 的两个几何条件')+' · '+orig(repo,path,167,188,'相同 M、不同 A 来源的 TS 条件')
 page(p,'Blackwell MMA · M/N、SS/TS 和 CTA 数怎样共同决定编译门槛',example,body,par);sub(par,link(par,p,'同为 M=128，N=24 为何在 SS 与 TS 下得到不同答案')+'。');dump('r15_b_release_shape_predicates.tsv','atom line predicate primary',source_rows)
 rights={(r['repo'],r['path']):r['license']for _,r in rows('r11_a_source_files.tsv.gz')};s=defaultdict(list);out=[]
 for _,x in rows('r15_b_members.tsv.gz'):
  if x['kind']!='compile assertion' or not x['primary'] or not x['path'].endswith('/mma_sm100_umma.hpp') or not x['line'].isdigit() or not valid_license(rights.get((x['repo'],x['path']),'')):continue
  s[x['repo'],x['path'],x['blob']].append((x['member'],int(x['line'])))
 for (r0,filename,blob),rows0 in s.items():
  meta={}
  for sc,ps in scope_data(blob,r0).items():
   if sc not in scope_map or grid(tuple(x for _,x in ps))!=scope_map[sc]:continue
   for ln,x in ps:meta[ln]=(sc,x,named[sc])
  for i,ln in rows0:
   if ln in meta:out.append((i,r0,filename,blob,ln,*meta[ln]))
 dump('r15_b_release_shape_members.tsv.gz','member repo path blob line native_specialization original_predicate primary',out)
if __name__=='__main__':run()
