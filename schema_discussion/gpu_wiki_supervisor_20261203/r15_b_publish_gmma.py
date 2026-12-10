from r15_b_publish_core import *
from r03_b_source import POOL,g,valid_license
from fractions import Fraction
from collections import defaultdict
from bisect import bisect_right
pat=re.compile(r'struct\s+((?:G?MMA|SM90)_64x(\d+)x(\d+)_([A-Z0-9]+)_(SS|RS)\w*)\s*\{([^}]*?)CUTE_HOST_DEVICE',re.S)
reg=re.compile(r'using\s+(\w+)Registers\s*=\s*([^;]+);')
def run():
 repo='reference-projects/cutlass';v='e8ecfad75b44d1ad56264f5001d877e9e47fe080';r=POOL/repo;names=g(r,'ls-tree','-r','--name-only',v,'include/cute/arch').decode().splitlines();names=[p for p in names if re.search('mma_sm90_gmma.*hpp$',p)];scopes=[];gates=defaultdict(set);examples={}
 for path in names:
  s=g(r,'show',v+':'+path).decode();sparse='sparse'in path;blob=g(r,'rev-parse',v+':'+path).decode().strip()
  for m in pat.finditer(s):
   sym,nn,kk,fmt,ss,body=m.groups();n,k=int(nn),int(kk);bindings=dict(reg.findall(body));lo=s.count('\n',0,m.start())+1;lns={a:s.count('\n',0,m.start(6)+z.start())+1 for z in reg.finditer(body) for a in [z[1]]};acc= 'F32' if fmt.startswith('F32') else 'S32' if fmt.startswith('S32') else 'F16'
   sreg,nreg=re.fullmatch(r'(\w+)\[(\d+)\]',bindings['C']).groups();assert bindings['A']==('uint64_t[1]' if ss=='SS' else 'uint32_t[4]') and bindings['B']=='uint64_t[1]' and bindings['D']=='void';assert bindings.get('E')==('uint32_t[1]' if sparse else None) and int(nreg)==n//(4 if acc=='F16'else 2);assert sreg==('float'if acc=='F32'else'uint32_t')
   gates[fmt,ss,sparse,k].add(n);scopes.append((path,blob,lo,sym,n,k,fmt,ss,sparse,acc,bindings,lns));examples.setdefault((ss,sparse,acc),(path,lo,sym,n))
 assert len(scopes)==2112
 p='programming/cute-cpp/hopper-mma-operands.md';par=CUTEOPS+'#atom';ss0=examples['SS',True,'S32'];rr=examples['RS',False,'F16'];p80='include/cute/arch/mma_sm80.hpp'
 o=[add(p,'ss-rs','A 的 shared descriptor 可以直接替换成寄存器指针吗','不能把相同元素的不同来源当成同一 ABI。对固定 CUTLASS 的四份 SM90 GMMA 头（常规/扩展、稠密/稀疏），逐条核对到 2,112 个 M=64 atom。SS 的 A 和 B 各传一个 uint64_t shared descriptor。RS 的 B 仍用一个 descriptor，A 改为每个参与 lane 的四个 uint32_t 寄存器。需把 A 按该 atom 的线程/值映射分片；指针的低 32 位不是四项数据。部分 RS 模板还显式要求 A 为 K-major。'+orig(repo,'include/cute/arch/mma_sm90_gmma_ext.hpp',95,111,'RS 的 A、B 与 major 断言')),
 add(p,'accumulator','N 由 16 改成 24 后，每 lane 要增加几个累加器','一个 warpgroup 有 128 个 lane。M=64 时，每个 lane 覆盖 64N/128 = N/2 个逻辑输出元素。F32 累加器需要 N/2 个 float，S32 使用 N/2 个 uint32_t 接口字，F16 把两个半精度结果打包，一个 lane 只需 N/4 个 uint32_t。N=16→24 分别从 8→12 或 4→6。上述固定 atom 的 DRegisters 为 void，fma 直接读写 C 的累加参数。这是 atom 调用的 ABI，不是 kernel 的 registers/thread；后者还包含地址、指令临时量和分配粒度。'+orig(repo,'include/cute/arch/mma_sm90_gmma_ext.hpp',100,112,'N=24 的半精度累加分片')+' · '+orig(repo,'include/cute/arch/mma_sm90_gmma_sparse_ext.hpp',20059,20076,'N=24 的整数累加')),
 add(p,'sparsity','既有稠密调用改成稀疏时还缺哪项输入','稀疏 atom 增加一个 uint32_t 的 E metadata 寄存器；SS/RS 与累加器的数量关系仍按上两段。下表 K 是这批实际指令的逻辑 K，稀疏路径在此列出的对应值为稠密的两倍。切换不只是把 K 改大，还要准备符合该变体要求的压缩数据和元数据。\n\n'+table(['乘数格式','本批累加类型','稠密 K','稀疏 K'],[('TF32 × TF32','F32','8','16'),('FP16 × FP16','F16 或 F32','16','32'),('BF16 × BF16','F32','16','32'),('E4M3/E5M2 的四种有序组合','F16 或 F32','32','64'),('有符号/无符号八位整数的四种有序组合','S32','32','64')])+'\n\n实际 N 和排列组合依该 atom。给一个实测得到的 kernel 名时，先核真正实例的输入、主序和稀疏元数据，再用 N 推寄存器数。'+orig(repo,'include/cute/arch/mma_sm90_gmma_sparse_ext.hpp',20059,20096,'S8×U8 稀疏实例')),
 add(p,'warp-control','同一套公式能拿来算 SM80 warp MMA 吗','SM80 的 SM80_16x8x16_F32F16F16F32_TN 是另一个作用域。其每个 lane 的 A/B 分别是 4/2 个 uint32_t，C 和 D 分别是 4 个 float；D 是独立目的寄存器。32 个 lane 合计 128 个输出，正好是 16×8。把 SM90 的 128-lane 和 D=void 套到这里，两处都会算错。'+orig(repo,p80,158,185,'SM80 的明确 C 与 D 参数')),
 add(p,'host-check','在编译前检验一项源码 ABI','以下断言只解析固定公开头，不执行设备指令。N=24 的 SM90 稀疏 S8×U8 SS 有 12 个累加器字，A/B 各一个 64 位 descriptor，E 是一个 32 位字。\n\n~~~cpp\n#include <type_traits>\n#include <cute/arch/mma_sm90_gmma_sparse.hpp>\n#include <cute/arch/mma_sm90_gmma_sparse_ext.hpp>\n#include <cute/arch/mma_sm80.hpp>\nusing Hopper = cute::SM90::GMMA::SPARSE::GMMA_64x24x64_S32S8U8_SS_TN<>;\nusing Ampere = cute::SM80_16x8x16_F32F16F16F32_TN;\nstatic_assert(std::extent_v<Hopper::ARegisters> == 1);\nstatic_assert(std::extent_v<Hopper::ERegisters> == 1);\nstatic_assert(std::extent_v<Hopper::CRegisters> == 12);\nstatic_assert(std::is_void_v<Hopper::DRegisters>);\nstatic_assert(std::extent_v<Ampere::DRegisters> == 4);\n~~~')]
 page(p,'SM90 GMMA · 由输入来源、N 和累加类型算每 lane 的寄存器','改 GMMA 模板时，先确认 SS/RS、稠密/稀疏与累加精度，再计算每 lane 的接口大小。下列规则从 e8ecfad7 的完整 atom 族交叉核出，旧修订只在源签名和数量同样成立时并入。','\n\n'.join(o),par);sub(par,link(par,p+'#accumulator','由 GMMA 的 N 和精度推每 lane 的累加器')+' · '+link(par,p+'#ss-rs','SS 与 RS 的输入不能互换')+' · '+link(par,p+'#warp-control','SM80 的反例')+'。')
 src0=[]
 for path,bl,lo,sym,nn,kk,fmt,ss,sp,acc,bindings,lns in scopes:
  for key,val in bindings.items():
   dest=p+'#'+('ss-rs'if key in('A','B')else'sparsity'if key=='E'else'accumulator')
   src0.append((v,path,bl,lns[key],sym,key+'Registers',val,dest))
 dump('r15_b_release_gmma_templates.tsv.gz','rev path blob line atom operand exact_type reader_rule',src0)
 # Additional original parent locks may share a blob or have their own byte-identical local type contract.
 files={(x['repo'],x['path']):x['license'] for _,x in rows('r11_a_source_files.tsv.gz')};variants=defaultdict(list);out=[]
 for _,x in rows('r15_b_members.tsv.gz'):
  if not x['primary'] or x['kind']!='编译期类型绑定' or not x['line'].isdigit():continue
  path0=x['path'];r0=x['repo'];bl=x['blob'];field,sp,xval=x['normalized'].partition(' → ')
  if not sp or field not in ('ARegisters','BRegisters','CRegisters','DRegisters','ERegisters') or not re.search(r'(?:^|/)include/cute/arch/mma_sm90_gmma[^/]*\.hpp$',path0) or not valid_license(files.get((r0,path0),'')):continue
  variants[r0,path0,bl].append((x['member'],int(x['line']),field,xval))
 from r15_b_assert import source
 for (r0,path0,bl),xs in variants.items():
  ftxt='\n'.join(source(r0,bl));bound={};starts=[0]+[m.end() for m in re.finditer('\n',ftxt)]
  for m in pat.finditer(ftxt):
   sym,nn,kk,fmt,ss,body=m.groups();is_sparse='sparse' in Path(path0).name;cc=int(nn)//(4 if fmt.startswith('F16')else 2)
   d=dict(reg.findall(body));match=(d.get('A')==('uint64_t[1]'if ss=='SS'else'uint32_t[4]')and d.get('B')=='uint64_t[1]'and d.get('D')=='void'and d.get('C')==(('float'if fmt.startswith('F32')else'uint32_t')+'['+str(cc)+']')and d.get('E')==('uint32_t[1]'if is_sparse else None))
   if not match:continue
   for z in reg.finditer(body):
    loc=bisect_right(starts,m.start(6)+z.start());f=z[1]+'Registers';dest=p+'#'+('ss-rs' if z[1]in ('A','B') else 'sparsity' if z[1]=='E'else'accumulator');bound[loc,f,z[2].strip()]=(sym,dest)
  for i,ln,field,val in xs:
   if (v0:=bound.get((ln,field,val))):out.append((i,r0,path0,bl,ln,field,val,v0[0],v0[1],'同锁实原定义满足通式，类型、稀疏性与 N 均已取自本 atom'))
 dump('r15_b_release_gmma_members.tsv.gz','member repo path blob line operand type atom primary equivalence',out)
if __name__=='__main__':run()
