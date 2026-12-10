from r15_b_publish_core import *
from r15_b_assert import source
from r03_b_source import valid_license
import re,tempfile,subprocess,tarfile,io
def main():
 c='reference-projects/cutlass';rev='e8ecfad75b44d1ad56264f5001d877e9e47fe080';f1='include/cutlass/arch/config.h';f2='include/cute/arch/config.hpp'
 macros=['CUTLASS_ARCH_MMA_SM103_SUPPORTED','CUTLASS_ARCH_MMA_SM103_ENABLED','CUTLASS_ARCH_MMA_SM103A_ENABLED','CUTLASS_ARCH_MMA_SM103F_ENABLED','CUTE_ARCH_TCGEN05_MXF4NVF4_MMA_ULTRA_ENABLED','CUTE_ARCH_TCGEN05_TMEM_STAT_ENABLED','CUTE_ARCH_FLOAT2_MATH_ENABLED']
 code_='#include <cute/arch/config.hpp>\nextern "C" __device__ __constant__ unsigned r15_gate_word = 0u\n'+''.join(f'#ifdef {m}\n | (1u << {i})\n#endif\n'for i,m in enumerate(macros))+';\n'
 src=D/'r15_b_macro_word.cu';src.write_text(code_);out=[]
 with tempfile.TemporaryDirectory(prefix='r15b-arch-') as tmp:
  wd=Path(tmp);arc=subprocess.check_output(['git','-C',str(POOL/c),'archive',rev,'include'])
  with tarfile.open(fileobj=io.BytesIO(arc),mode='r:') as tf:tf.extractall(wd,filter='data')
  for target in ('80','90a','100a','100f','103','103f','103a'):
   f=wd/(target+'.ptx');cmd=['nvcc','-std=c++17','-O2','-I'+str(wd/'include'),'-arch=compute_'+target,'-ptx',str(src),'-o',str(f)]
   proc=subprocess.run(cmd,capture_output=True,text=True);assert proc.returncode==0,(target,proc.stderr[:400]);st=f.read_text();vv=re.search(r'\.u32\s+r15_gate_word(?:\s*=\s*(\d+))?\s*;',st);assert vv,st[:550];word=int(vv[1] or 0)
   actual=re.search(r'(?m)^\.target\s+([^,\s]+)',st)[1];out.append((target,actual,word,*['是'if word&(1<<j)else'否'for j in range(len(macros))],sh(st)))
 p=KERN;tag='compiled-architecture-flags';dst=KERN+'#target-evidence';desc='固定 CUTLASS e8ecfad7 与 nvcc 13.1.115 下，将下列宏转成一个 u32 位集，仅编译 device 常量到 PTX，再直接读取 PTX 的 .target 和初值。这样取得的是 device pass 的实际预处理分支。相同编译器能定义 SUPPORTED，仍不等于当前目标定义 ENABLED、A 或 F。其中 Ultra atom 的源码开关和最终 ptxas 按完整指令做的检查也不是同一个判断。'
 tab=table(['PTX target','工具支持 SM103','SM103 通用门限','SM103A','SM103F','Ultra atom 可见','TMEM stat 可见','float2 宏'],[(code(r[1]),*r[3:-1])for r in out])
 sub(dst,region(p,tag)+'\n\n### 为什么看到 SUPPORTED，当前 kernel 仍会被目标拒绝\n\n'+desc+'\n\n'+tab+'\n\n这版 config.h 的 SM103 工具版本门禁是非 Clang CUDA 且 nvcc ≥12.9；设备目标数值检查 __CUDA_ARCH__==1030 后才在相应条件下定义更专门的宏。README 的项目支持表另标 B300 使用 CUTLASS 3 的最低 Toolkit 为 13.0。前者回答源码中这道编译器门，后者是项目级环境要求；不要据一项代替另一项。'+orig(c,f1,175,196,'CUTLASS 的三层条件')+' · '+orig(c,f2,190,216,'三个 CuTe 功能开关')+' · '+orig(c,'README.md',166,173,'项目支持表中的 B300')+' · '+link(p,ISA+'#build-target','完整例 89 的三目标控制')+'。')
 dump('r15_b_release_arch_probe.tsv','argument_target emitted_target bitmask '+' '.join(macros)+' ptx_sha256',out)
 origins=defaultdict(list);elig={(r['repo'],r['path']):r['license']for _,r in rows('r11_a_source_files.tsv.gz')};positions=[]
 for _,r in rows('r15_b_members.tsv.gz'):
  if not r['primary'] or r['path']not in (f1,f2) or not r['line'].isdigit()or not valid_license(elig.get((r['repo'],r['path']),'')):continue
  if r['repo']!=c:continue
  z=int(r['line']);bl=r['blob'];ls=source(r['repo'],bl);line=ls[z-1]
  if not(r['path']==f1 and 175<=z<=196 or r['path']==f2 and 190<=z<=216):continue
  ms=[m for m in macros if re.search(r'(?<!\w)'+m+r'(?!\w)',line)]
  if ms and r['kind'] in ('目标或版本门禁','预处理分支生效的宏'):positions.append((r['member'],r['repo'],r['path'],bl,z,','.join(ms),p+'#'+tag))
 dump('r15_b_release_arch_members.tsv.gz','member repo path blob line active_macro primary',positions)
if __name__=='__main__':main()
