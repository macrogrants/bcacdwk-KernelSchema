from r15_b_publish_core import *
from r15_b_assert import source
from r03_b_source import valid_license
from bisect import bisect_right
from functools import lru_cache
def fmt3(f):
 t=re.findall(r'TF32|BF16|F32|F16|E4M3|E5M2|S32|S8|U8',f)
 assert len(t)==3,(f,t)
 return t
@lru_cache(maxsize=80)
def parse(repo,path,bl):
 ls=source(repo,bl);s='\n'.join(ls);starts=[0]+[m.end()for m in re.finditer('\n',s)];result={};native=[];is_traits='mma_traits_sm90_gmma' in path
 if is_traits:
  for m in re.finditer(r'struct\s+MMA_Traits\s*<([^{}]+?)>\s*\{([^}]*?)\};',s,re.S):
   name=m[1];mm=re.search(r'(?:G?MMA|SM90)_64x(\d+)x(\d+)_([A-Z0-9]+)_(SS|RS)',name)
   if not mm:continue
   n,k,fmt,ss=mm.groups();sp='sparse' in path;regs={};rest=m[2]
   for z in re.finditer(r'using\s+(\w+)\s*=\s*([^;]+);',rest):
    key,val=z[1],''.join(z[2].split());line=bisect_right(starts,m.start(2)+z.start());regs[key]=(val,line,z[2].strip())
   allowed={'Shape_MNK':f'Shape<_64,_{n},_{k}>','ThrID':'Layout<_128>','BLayout':f'GMMA::ABLayout<{n},{k}>','CLayout':f'GMMA::CLayout_64x{n}','ALayout':f'GMMA::ABLayout<64,{k}>'if ss=='SS' else f'GMMA::ALayout_64x{k}'}
   if sp:allowed['ELayout']=f'GMMA::ELayout_64x{k}'
   if not all(key in regs and regs[key][0]==v for key,v in allowed.items()):continue
   for key in allowed:
    val,line,src=regs[key];result[line,key,val]=(name,'programming/cute-cpp/hopper-mma-operands.md#trait-layout')
   native.append((name,ss,sp,n,k))
 else:
  for m in re.finditer(r'struct\s+(SM100_TMEM_(LOAD|STORE)_(\d+)dp(\d+)b(\d+)x(_16b)?)\s*\{([^}]*?)CUTE_HOST_DEVICE',s,re.S):
   sym,side,dp,bits,rep,pack,block=m.groups();regs={};dp,bits,rep=map(int,(dp,bits,rep))
   for z in re.finditer(r'using\s+(\w+)Registers\s*=\s*([^;]+);',block):
    line=bisect_right(starts,m.start(7)+z.start());regs[z[1]]=(''.join(z[2].split()),line)
   addr,vals=('S','D')if side=='LOAD'else('D','S');expected=(dp*bits*(2 if (dp,bits)==(16,32)else 1)*rep)//(32*32)
   if regs[addr][0]!='uint32_t[1]'or regs[vals][0]!=f'uint32_t[{expected}]':continue
   for key,(rv,ln) in regs.items():result[ln,key+'Registers',rv]=(sym,'programming/cute-cpp/tmem-transfer-width.md#register-count')
   native.append((sym,side,dp,bits,rep,pack or '',expected))
 return result,native
def run():
 c='reference-projects/cutlass';cr='e8ecfad75b44d1ad56264f5001d877e9e47fe080';found=g(POOL/c,'ls-tree','-r','--name-only',cr,'include/cute/atom').decode().splitlines();traits=[p for p in found if 'mma_traits_sm90_gmma' in p];records=[];one=[]
 for f in traits:
  b=g(POOL/c,'rev-parse',cr+':'+f).decode().strip();loc,items=parse(c,f,b);records.extend(items)
  h='GMMA_64x24x64_S32S8U8' if 'sparse' in f else 'MMA_64x24x16_F16F16F16'
  row=next(((key,v) for key,v in loc.items()if h in v[0]),None)
  if row:one.append((f,row[0][0],row[1][0]))
 assert len(records)==2112,len(records)
 dest='programming/cute-cpp/hopper-mma-operands.md';append(dest,add(dest,'trait-layout','如何从 atom 的值布局得到 A/B/C 的不同分区','这组 2,112 个 SM90 traits 对同一个 M=64 warpgroup 采用 Shape_MNK=(64,N,K)、ThrID=128。B 在其共享描述符下使用 ABLayout<N,K>，累加器使用 CLayout_64xN。SS 的 A 使用 ABLayout<64,K>；RS 的 A 改为对应的 ALayout_64xK 去布置寄存器 fragment。稀疏形式还以 ELayout_64xK 给 E metadata 做独立映射。比如 N=24、K=64 的稀疏 S8×U8：B 布局的形状参数是 (24,64)，C 取 64×24，E 随 K=64。三者不能用同一个布局代替。先按此 traits 分片，再用上一段的每 lane 寄存器数核调用接口。'+orig(c,'include/cute/atom/mma_traits_sm90_gmma_sparse_ext.hpp',one[-1][1],one[-1][1]+13,'稀疏扩展 atom 的定义')))
 file='include/cute/arch/copy_sm100.hpp';bl=g(POOL/c,'rev-parse',cr+':'+file).decode().strip();loc,items=parse(c,file,bl);nreg=defaultdict(set)
 for sym,dire,dp,bi,rep,pack,amount in items:nreg[dp,bi].add((rep,amount))
 p='programming/cute-cpp/tmem-transfer-width.md';parent=CPP+'#atom-selection';rows_=[]
 for (dp,bi),vals in sorted(nreg.items()):
  rs=sorted(vals);factor=rs[0][1]//rs[0][0];assert all(a==r*factor for r,a in rs)
  rows_.append([str(dp),str(bi),', '.join(str(r)for r,a in rs),str(factor)+' × R'])
 core='在固定 SM100 CuTe 头中，src/dst 的寄存器别名是 32 位接口字。对 LOAD，S 是一个 32 位 TMEM 地址，D 是读出的字；对 STORE，D 是地址，S 是写入的字。下表是该版 '+str(len(items))+' 个 LOAD/STORE 模板中实际验证的组合，R 为重复数。\n\n'+table(['datapath 数','每模式位宽','此头里的 R','每 lane 的数据寄存器字数'],rows_)+'\n\n16dp×32b 是要注意的反例：实际 PTX 为 16x32bx2，小半片有两份，R=1 仍是一个数据字而不是半个字。16dp×256b 的 R=1 则给四个字。同规格名尾带 _16b 的 pack/unpack 会改变 16 位分量如何装进字，不能仅凭字数判断元素解释。完整图块的逻辑 dtype、lane 参与、TMEM 地址与 wait::ld/wait::st 各自核验。'+orig(c,file,2652,2670,'16x32bx2 的真实 PTX 和立即数')+' · '+orig(c,file,4124,4150,'16dp×256b 的 store')+' · '+orig(c,file,6158,6175,'反向 store 的地址与数据')
 page(p,'TMEM load/store · 由访问形状和重复数确定寄存器字数','先区分地址寄存器和数据寄存器。把实际 atom 的重复数加倍时，地址仍然只有一个接口字；数据分片的长度会变，16b 打包方式也不能靠源变量名判断。',add(p,'register-count','每个参与 lane 需要几个 32 位数据字',core),parent);sub(parent,link(parent,p+'#register-count','TMEM 地址、16b 打包与数据寄存器数量')+'。')
 rights={(r['repo'],r['path']):r['license']for _,r in rows('r11_a_source_files.tsv.gz')};out=[]
 for _,r in rows('r15_b_members.tsv.gz'):
  if not r['primary']or r['kind']!='编译期类型绑定'or not r['line'].isdigit():continue
  rep,pa,n,blob=r['repo'],r['path'],int(r['line']),r['blob']
  if not (('mma_traits_sm90_gmma' in pa and 'include/cute/atom/' in pa) or pa.endswith('include/cute/arch/copy_sm100.hpp')) or not valid_license(rights.get((rep,pa),''))or '/prs/' in pa:continue
  key,sep,val=r['normalized'].partition(' → ')
  if sep:
   to=parse(rep,pa,blob)[0].get((n,key,''.join(val.split())))
   if to:out.append([r['member'],rep,pa,blob,n,key,val,to[0],to[1]])
 dump('r15_b_release_trait_members.tsv.gz','member repo path blob line field value atom primary',out);print(len(out),len(items))
if __name__=='__main__':run()
