from r15_b_common import *
from r15_b_profile import table
from pathlib import Path
from collections import Counter
def run():
 official='https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/'
 docs=dict(rows('r03_b_cccl_ptx.tsv.gz'));tests=dict(rows('r03_b_cccl_ptx_tests.tsv.gz'));proof=[]
 for f in allrows('r11_a_cccl.tsv'):
  family=f['family'];dest=WRAP+'#'+family.replace('_','-');ds=[(i,docs[i]) for i in unpack(f['overload_table_rows'])];ts=[(i,tests[i]) for i in unpack(f['test_table_rows'])]
  groups=defaultdict(list)
  for i,r in ds:
   kind=r['ptx_spelling'];args=r['typed_arguments']
   # group register vector repeat variations; all repeated widths have exactly same suffixes and target.
   pat=re.sub(r'\.x(1|2|4|8|16|32|64|128)(?=\.|$)', '.x{R}',kind)
   if '.x{R}' in pat:args=re.sub(r'\[(?:1|2|4|8|16|32|64|128)\]','[R]',args)
   groups[pat,r['wrapper_symbol'],args,r['doc_isa_code'],r['doc_target_tokens']].append((i,r))
  o=[];xs=defaultdict(list)
  for (pat,sym,args,isa,targets),rs in groups.items():
   words=pat.split('.');key='w-'+sh('|'.join((pat,sym,args,isa,targets)))[:16];vari=[]
   if '.x{R}' in pat:
    vari=sorted({int(re.search(r'\.x(\d+)(?=\.|$)',r['ptx_spelling'])[1]) for _,r in rs})
   # Capture defining parameters by role; exact signature remains independently locatable for every retained operand.
   role=[]; flags=[]
   for a1 in args.split(','):
    a1=a1.strip()
    if not a1:continue
    if a1.startswith('cuda::ptx::') and a1.endswith('_t'):flags.append(a1.replace('cuda::ptx::','').removesuffix('_t'))
    else:role.append(a1.replace('cuda::ptx::',''))
   s=region(WRAP,key)+' **'+code(sym)+'** 选择 '+code(pat)+'。'
   if flags:s+=' 编译期标签 '+', '.join(code(a1) for a1 in flags)+'。'
   if role:s+=' 数据或立即数 '+', '.join(code(a1) for a1 in role)+'。'
   if vari:s+=' 此签名组的 R 可取 '+', '.join(map(str,vari))+'；数组长度与重复形态匹配。'
   s+=' 该版生成文档给出 PTX ISA '+(isa[:-1]+'.'+isa[-1:] if isa.isdigit() else isa)+'，目标 '+code(targets)+'。'
   a0=rs[0][1];s+=' [定版重载]('+official+a0['source_doc']+'#L'+a0['declaration_line']+')'
   o.append(s)
   for i,r in rs:proof.append(['definition',i,family,WRAP+'#'+key])
   for i,r in rs:xs[r['ptx_spelling'],r['wrapper_symbol']].append(key)
  for i,r in ts:
   matches=xs.get((r['ptx_spelling'],r['wrapper']),[])
   proof.append(['compile-test',i,family,WRAP+'#'+matches[0] if len(set(matches))==1 else dest])
  # Each group is an independent choice of type/semantics under this operation; the menu stays one per family.
  if len(o)>18:
   np=WRAP.replace('instruction-wrappers',slug(family)+'-typed-operands')
   # IDs referenced by tests and declarations need the page chosen for the long form.
   ids={item.split('id="')[1].split('"')[0] for item in o}
   for rec in proof:
    if rec[2]==family and rec[3].split('#')[-1] in ids:rec[3]=np+'#'+rec[3].split('#')[1]
   page(np,family+' · 如何按操作数和 ISA 选择重载',f['contract']+' CCCL 固定修订 87686768，按实际 operand 选择重载。标注的 ISA 码来自此版生成头和文档；函数指针测试检查实例化，选择的编译目标另需通过对应 ptxas。','\n\n'.join(o),dest)
   sub(dest,link(dest,np,'按签名选择 '+family+' 的精确变体')+'。')
  else:sub(dest,'\n\n'.join(o))
 dump('r15_b_cccl.tsv.gz','role source_line family primary',proof)
 # The matrix is a controlled experiment; report action and reject text separately.
 b=allrows('r12_a_builds.tsv');fixed=Path.home()/'gpu_wiki_collect_20261203';by=defaultdict(list);out=[]
 for i,r in enumerate(b,2):
  path=fixed/r['source_below_collection'];ptx=(path/'probe.ptx').read_bytes();assert hashlib.sha256(ptx).hexdigest()==r['ptx_sha256'];target=r['target']
  if r['cubin_sha256']:assert hashlib.sha256((path/'probe.cubin').read_bytes()).hexdigest()==r['cubin_sha256']
  by[r['toolkit'],r['form'],r['operand_example']].append((i,r,path))
 pages=defaultdict(list)
 for (tool,form,exam),sol in by.items():
  vers=tool.split()[0];p=ISA.replace('b300-blockscaled-mma','sm103-ptxas-'+slug(vers)+'-target-forms');dest=ISA+'#build-target';sec='input-'+sh(form+'|'+exam)[:12]
  tmp=[];ok=[];reject=[];summaries=[]
  for i,r,path in sol:
   tr=r['target']
   if r['cubin_sha256']:ok.append(tr);info='生成目标对象 '+code(r['cubin_sha256'][:16])
   else:
    reject.append(tr);diag=(path/'assemble.log').read_text().splitlines()
    errs=[line.split(':',1)[-1].strip() for line in diag if 'error' in line.lower() and not line.startswith('ptxas fatal')];info='汇编拒绝。'+re.sub(r"^.*?error\s*:\s*",'',errs[0],flags=re.I)[:180] if errs else '汇编拒绝'
   tmp.append((code(tr),info,code(r['ptx_sha256'][:16])));out.append([i,tool,form,tr,r['ptx_sha256'],r['cubin_sha256'],p+'#'+sec])
  reason=('三个模式均生成对象' if len(ok)==3 else '三个目标均在此版被拒' if not ok else '只在 '+', '.join(ok)+' 生成对象，'+', '.join(reject)+' 被拒')
  pages[p].append(region(p,sec)+'\n\n## '+code(form)+'\n\n'+reason+'。所测操作数为 '+code(exam)+'。\n\n'+table(['目标','构建结果','输入 PTX SHA-256 前缀'],tmp))
 for p,sections in pages.items():
  tool=next(r[1] for r in out if r[-1].split('#')[0]==p)
  page(p,tool+' · SM103 三种 target 的实际汇编结果','核对相同 probe 的具体寄存器和修饰。每项的三行按各自目标编译。对象散列绑定这一份输入和架构，静态成功后还需另验 kernel 的 launch 与数值。散列前缀用于匹配本次产物，命令和原件比较方法见例 89。','\n\n'.join(sections),ISA+'#build-target');sub(ISA+'#build-target',link(ISA,p,tool+' 逐个操作数的成功与拒绝表')+'。')
 dump('r15_b_builds.tsv','R12_line toolkit form target ptx_sha256 cubin_sha256 primary',out);assert len(out)==480
if __name__=='__main__':run()
