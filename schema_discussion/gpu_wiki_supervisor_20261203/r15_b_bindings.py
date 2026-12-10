"""Restore the operand and layout contract of the concrete source specialization, joining named attributes at that source site."""
from r15_b_common import *
from r03_b_source import valid_license
from r15_b_assert import source,url,area
from r15_b_syntax import enclosing
from collections import defaultdict,Counter
import bisect
RROLE={'DRegisters':'D 结果的寄存器接口','ARegisters':'A 输入的寄存器接口','BRegisters':'B 输入的寄存器接口','CRegisters':'C 累加输入的寄存器接口','ERegisters':'E 元数据寄存器','SRegisters':'源端寄存器','Shape_MNK':'MMA 逻辑 M/N/K','ALayout':'A 的 lane 与值映射','BLayout':'B 的 lane 与值映射','CLayout':'累加器的 lane 与值映射','ELayout':'稀疏元数据映射','SLayout':'源端布局','DLayout':'目标布局','SrcLayout':'源端视图','DstLayout':'目标视图','RefLayout':'参照视图','ElementAccumulator':'累加元素','ElementAcc':'累加元素','ElementCompute':'计算元素','ElementOutput':'输出元素','ElementEpilogueCompute':'epilogue 的计算元素','ElementSF':'scale 元素','LayoutA':'A 的存储布局','LayoutB':'B 的存储布局','LayoutC':'C 的存储布局','LayoutD':'D 的存储布局','InstructionShape':'单条指令形状','WarpShape':'warp tile','ThreadblockShape':'CTA tile','ClusterShape':'cluster 形状','ClusterShape_MNK':'cluster 的 M/N/K','MmaTileShape':'MMA tile','MmaTileShape_MNK':'MMA tile 的 M/N/K','EpilogueTile':'epilogue tile','StageCount':'流水级数选择','TileScheduler':'tile 调度器','ArchTag':'目标架构','ElementA':'A 元素','ElementB':'B 元素','ElementC':'C 元素','ElementD':'D 元素','ElementOut':'输出元素','ElementAct':'激活元素','ElementFlt':'滤波器元素','ElementBias':'偏置元素','Shape':'形状','TensorCoord':'张量坐标类型','precision':'本实例的数值类型','ProblemShape':'问题形状类型','Element':'元素类型','StrideA':'A 的 stride','StrideB':'B 的 stride','StrideC':'C 的 stride','StrideD':'D 的 stride','KernelScheduleType':'mainloop 调度','EpilogueScheduleType':'epilogue 调度','EpilogueSchedule':'epilogue 调度','GmemLayoutA':'A 全局存储布局','GmemLayoutB':'B 全局存储布局','EpilogueOutputOp':'epilogue 的输出运算'}
def format_value(v):
 if v=='void':return 'void（此别名无该类型的值）'
 if m:=re.fullmatch(r'([\w:]+)\s*\[(\d+)\]',v):return m[2]+' 个 '+code(m[1])
 if m:=re.fullmatch(r'(?:[\w:]+::)?(?:Shape|GemmShape)<\s*([_\d\s,]+)\s*>',v):return '×'.join(y.strip().lstrip('_') for y in m[1].split(','))
 if v.endswith('::RowMajor'):return '行主序'
 if v.endswith('::ColumnMajor'):return '列主序'
 if m:=re.fullmatch(r'(?:cutlass::)?(?:arch::)?Sm(\d+[af]?)',v):return 'SM'+m[1]
 return code(v.replace('cutlass::','').replace('cute::',''))
def isconcrete(v):
 return len(v)<=185 and not any(x in v for x in ['…','[complex','[truncated','<literal>','；','[continued'])
def run():
 look={}; g=defaultdict(list);out={}
 for _,r in rows('r11_a_source_files.tsv.gz'):look[r['repo'],r['path']]=r['license']
 for _,r in rows('r15_b_members.tsv.gz'):
  if r['kind']!='编译期类型绑定' or not r['primary']:continue
  i=r['member'];p=r['path'];loc=(r['repo'],p);good=valid_license(look.get(loc,''))
  if not good or not r['line'].isdigit():out[i]=('待核：未得可独立使用的源码和许可','');continue
  if re.search(r'(?:^|/)(artifacts|sources)/prs/',p):out[i]=('排除第三方 PR 转录；另从独立上游核对','');continue
  pair=r['normalized'].split(' → ',1)
  if len(pair)!=2 or not isconcrete(pair[1]):out[i]=('待核：原索引只给局部模板参数或复杂类型，需沿调用解析','');continue
  k,v=pair
  g[(r['blob'],p,look[loc])].append((i,r['repo'],int(r['line']),r['scope'],k,v))
 packs=defaultdict(list)
 for (bl,path,lic),rr in g.items():
  repo=rr[0][1];ls=source(repo,bl);test=[]
  for rn,l in enumerate(ls,1):
   if m:=re.match(r'\s*(?:TEST|TEST_F|TYPED_TEST|CUTLASS_TEST_L\d+)\s*\(\s*([^,]+),\s*([^)]*)\)',l):test.append((rn,m[1].strip()+' / '+m[2].strip()))
  by=defaultdict(dict)
  for i,ri,n,sc,k,v in rr:
   l=' '.join(ls[n-1:min(len(ls),n+8)])
   if not re.search(r'\b'+re.escape(k)+r'\b',l):out[i]=('待核：可读别名与原物理行不同','');continue
   # An unbound type _ is a forwarding alias; it fixes no static type/value in isolation.
   if re.fullmatch(r'(?:typename\s+)?[\w:]*[a-zA-Z0-9]_',v) and ('::' not in v) and k.rstrip('_')==v.rstrip('_'):
    out[i]=('归并语法：同名模板形参转为局部 public 别名；本处没有绑定具体元素、形状或目标','');continue
   if k not in RROLE:
    if re.fullmatch(r'(?:typename\s+)?[\w:]+::'+re.escape(k),v):
     out[i]=('归并语法：从上一级公开类型投影同名别名；具体参数在所选上级实例','');continue
    out[i]=('待核：具名构建器或自定义类型需解析该特化对调用者的影响','');continue
   if len(v)>135:
    out[i]=('待核：递归 builder 参数过长，不能仅据缩写归类','');continue
   fallback=sc.split(' / ')[0].strip()
   # For generated assembly atom names, the source generated names fully encode the source specialization.
   if re.fullmatch(r'(?:SM\d{2,3}|GMMA|MMA|SM90|SM100|SM120)_[\w]+',fallback):scope=fallback;guard=''
   else:scope,guard=enclosing(repo,bl,n)
   if test and path.startswith(('test/','unittest/')):j=bisect.bisect_right(test,(n,chr(0x10ffff)))-1;scope=(test[j][1] if j>=0 else scope)
   scope=scope if scope and len(scope)<165 else fallback
   if not scope:scope=Path(path).stem
   dst=by[scope,guard];dst.setdefault((k,v),[]).append((i,ri,n))
  arch,cat=area(path,repo)
  for (sc,guard),ks in by.items():
   aliasvec=tuple(sorted(ks))
   # Unrelated alternatives with the same alias at different sites don't describe one simultaneous layout.
   conflict=len({k for k,v in ks})!=len(ks);tag=arch,cat
   packs[tag].append((sc,guard,bl,path,lic,ks,repo,conflict))
 for (arch,cat),groups in sorted(packs.items()):
  # Same origin blob, path, role and alias vector; vendored parents retain their distinct locations in ledger.
  groups.sort(key=lambda h:(h[3],h[0],h[2],h[1]))
  parent=CUTEOPS+'#atom' if cat in ('mma','gemm','epilogue','collective','conv','copy','pipeline') else CUDA+'#types'
  parentpg=parent.split('#')[0];stack=parentpg.split('/')[1]
  for j,batch in enumerate(chunks(groups,75),1):
   p='programming/'+stack+'/'+arch+'-'+cat+'-operand-bindings'+('-'+str(j) if len(groups)>75 else '')+'.md';o=[]
   for sc,guard,bl,path,lic,ks,repo,conflict in batch:
    id_='binding-'+sh('|'.join((sc,guard,bl,path,lic)))[:16];ls1=[n for vs in ks.values() for i,r,n in vs];first=min(ls1)
    lead='；'.join(RROLE[k]+'采用 '+format_value(v)+(('（源 '+str(ks[k,v][0][2])+' 行）') if conflict else '') for k,v in sorted(ks))
    if any(k.endswith('Registers') for k,v in ks):purpose='这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。'
    elif any('Shape' in k or 'Layout' in k or 'Stride' in k for k,v in ks):purpose='按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。'
    else:purpose='输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。'
    o.append(region(p,id_)+' '+code(sc)+'。'+(esc(guard)+'。' if guard else '')+('下列对应各自行号的局部作用域。' if conflict else '')+lead+'。'+purpose+' ['+Path(path).name+'，'+str(first)+' 行起]('+url(repo,path,first,max(ls1))+')')
    for k,v in ks:
     for i,ri,n in ks[k,v]:out[i]=('已写：固定源码内的操作数/几何/类型角色，父锁与原行独立可追',p+'#'+id_)
   page(p,arch.upper()+' '+cat+' · 操作数、布局与 tile 的绑定'+('（'+str(j)+'）' if len(groups)>75 else ''),'从报错或反汇编对应的模板名查本实例。寄存器类型表示源接口，布局描述逻辑映射，静态配置与运行时实际选择各有不同的证据。','\n\n'.join(o),parent)
   sub(parent,link(parent,p,arch.upper()+' '+cat+' '+batch[0][0][:34]+' 等实例'+('（'+str(j)+'）' if len(groups)>75 else ''))+'。')
 dump('r15_b_bindings.tsv.gz','member disposition primary',([i,*o] for i,o in sorted(out.items(),key=lambda z:int(z[0]))))
if __name__=='__main__':run()
