from r15_b_publish_core import *
from r15_b_assert import source
from r13_b_routes import excluded
def clean(x):return re.sub(r'\[([^]]*)\]\([^)]*\)',r'\1',x.replace('`','').replace('**','')).strip()
def run():
 version=defaultdict(list)
 for r in allrows('r03_b_manual_versions.tsv'):
  if not excluded(r['repo'],r['path']) and '/prs/'not in r['path']:version[r['blob']].append(r)
 raw=allrows('r03_b_manual_cells.tsv.gz');data=defaultdict(dict);ids=defaultdict(list);dest=[];c='reference-projects/cutlass';p='programming/cute-cpp/layout-and-architecture-compatibility.md';p0=CPP+'#versioned-sources'
 for i,r in enumerate(raw,2):
  b=r['blob'];path=r['source_path'];k=b,path,int(r['table_header_line']),int(r['source_line']),clean(r['row_key'])
  if b not in version:continue
  data[k][clean(r['column'])]=clean(r['typed_value']);ids[k].append(i)
 dvc=defaultdict(list);warp=defaultdict(list);views=defaultdict(list);dtypes=[];others=[];keyrevs={}
 for k,cols in data.items():
  bl,pa,head,n,title=k;v=min(version[bl],key=lambda z:(z['repo']!=c,len(z['repo'])));keyrevs[k]=v
  if not pa.endswith('/functionality.md'):continue
  ls=source(v['repo'],bl);nearest=next((clean(l.strip('#* ')) for l in reversed(ls[:head-1])if l.startswith('#') and len(l)>3),'');before=next((clean(l.strip(' *'))for l in reversed(ls[max(0,head-7):head-1])if l.startswith('**')),'')
  if all(x in cols for x in ('Compute Capability','CUDA Toolkit','Data Type','Layouts')):
   dvkey=(nearest,title,cols['Compute Capability'],cols['CUDA Toolkit'],cols['Layouts']);dvc[dvkey,cols['Data Type']].append(k)
  elif 'Instruction Shape'in cols and 'Warp Shapes'in cols:
   warp[(nearest,title,cols['Warp Shapes']),cols['Instruction Shape']].append(k)
  elif 'GMEM Layout'in cols and 'SMEM Layout'in cols:
   views[before,title,cols.get('Element',''),cols['GMEM Layout'],cols['SMEM Layout']].append(k)
 def cite(ks):
  v=keyrevs[ks[0]];lo=ks[0][3];return orig(v['repo'],ks[0][1],lo,lo,'原行 '+v['rev'][:8])
 def regs(ks,to):
  for k in ks:
   dest.extend((i,k[0],k[1],k[2],k[3],to)for i in ids[k])
 oo=[]
 src0='media/docs/cpp/cutlass_3x_backwards_compatibility.md';src1='media/docs/cpp/cute/0x_gemm_tutorial.md'
 oo.extend([add(p,'major','为什么旧 API 令 A/B 同为 RowMajor，到 CuTe 却不是同一主轴','旧 A 用 (M,K)，row-major 令 K 连续；旧 B 用 (K,N)，row-major 令 N 连续。但新 GEMM 以 (N,K,L) 描述 B，N 连续对应 B 的第 0 轴，而 A 的 K 连续对应其第 1 轴。C 以 (M,N,L) 描述：旧 ColumnMajor 是 M-major，RowMajor 是 N-major。按实参的实际 stride 验证，不能把字符串 RowMajor 当作恒等的 mode 编号。\n\n'+table(['输入约定','CuTe A (M,K) stride','CuTe B (N,K) stride'],[('NT','(1, ldA)','(1, ldB)'),('TN','(ldA, 1)','(ldB, 1)'),('NN','(1, ldA)','(ldB, 1)'),('TT','(ldA, 1)','(1, ldB)')])+'\n\n'+orig(c,src0,287,299,'2.x 表示与 3.x major mode')+' · '+orig(c,src1,105,113,'四种实参布局')),
 add(p,'clc-warps','一个 persistent CTA 不同 warp 要履行哪种角色','固定的 Blackwell CLC 教程示例将 warp 0 给 MMA、warp 1 给 scheduler、warp 2 给 mainloop load、warp 3 给 epilogue load，warp 4–7 给 epilogue。这个分工属于该 kernel；把 block 从 256 改为 128 线程会直接移除原定的后四个 warp，不能只改 grid 即沿用此协议。比较另一个 persistent kernel 要先从它自己的角色分配和 barrier 到达数开始。'+orig(c,'media/docs/cpp/blackwell_cluster_launch_control.md',103,116,'作者的 warp 角色表'))])
 for k in data:
  bl,pa,head,n,title=k
  if pa.endswith('/cutlass_3x_backwards_compatibility.md') and any('major' in key.lower() or 'layout' in key.lower()for key in data[k]):regs([k],p+'#major')
  if pa.endswith('/0x_gemm_tutorial.md') and title in ('NT','TN','NN','TT') and any('Majorness' in key or 'Stride' in key for key in data[k]):regs([k],p+'#major')
  if pa.endswith('/blackwell_cluster_launch_control.md') and set(data[k])=={'Warp'}:regs([k],p+'#clc-warps')
 # Factor all operand expressions sharing the *same* CC, toolkit, opcode class, output-layout, and original table.
 grouped=defaultdict(list)
 for (dv,dt),kk in dvc.items():grouped[dv].append((dt,kk))
 rows0=[]
 for key,xs in sorted(grouped.items()):
  family,op,cc,tk,lay=key;sid='device-'+sh(str(key))[:10];ks=[];tx=[]
  for dt,ls0 in sorted(xs):tx.append(code(dt));ks+=ls0
  rows0.append([region(p,sid)+esc(family)+' / '+esc(op),cc+' / '+tk,', '.join(tx),code(lay),cite(ks)]);regs(ks,p+'#'+sid)
 oo+=['## 哪些输入组合在该版 device GEMM 或卷积表中有依据','这里按原 opcode class、CC、工具包与布局相同的项合并。dtype 表达式保留哪些表示一起出现；表内给的是 CUTLASS 对应版本的支持范围。具体编译结果和运行仍需另外核。',table(['原层级 / 运算类','CC / Toolkit','A × B、累加与输出选择','布局','定版技术行'],rows0)]
 grouped=defaultdict(list)
 for (key,instr),kk in warp.items():grouped[key].append((instr,kk))
 rows0=[]
 for key,xs in sorted(grouped.items()):
  section,op,ws=key;sid='warp-'+sh(str(key))[:10];ks=[];ss=[]
  for instr,ls0 in sorted(xs):ss.append(instr);ks+=ls0
  rows0.append([region(p,sid)+op,', '.join(ss),ws,cite(ks)]);regs(ks,p+'#'+sid)
 oo+=['## 指令形状和一个 warp 覆盖多少输出是两个问题','同样的 warp tile 可由不同指令 shape 重复组成。选择一项 WMMA 或 TensorOp 时，先用其指令 M/N/K 查同一行，再取该行列出的 warp 形状。可得到相同输出 tile 并不代表每 lane 的寄存器分片一致。',table(['运算类','可共享这组 warp tile 的指令形状','warp shapes','来源'],rows0)]
 p2='programming/cute-cpp/shared-layout-for-tensor-operands.md';tab=[]
 # Group A/B/C only when source/dest layouts & scalar type actually agree; keep the originating instruction shape.
 vv=defaultdict(list)
 for (cap,which,dt,gm,sm),kk in views.items():vv[cap,dt,gm,sm].append((which,kk))
 for key,xs in sorted(vv.items()):
  cap,dt,gm,sm=key;sid='layout-'+sh(str(key))[:10];ks=[]
  for role,ls0 in xs:ks+=ls0
  tab.append([region(p2,sid)+esc(cap) if cap else region(p2,sid)+'见原表所列 WMMA/TensorOp',','.join(sorted(set(role for role,_ in xs))),code(dt)if dt else '由原运算类型给定',code(gm),code(sm),cite(ks)]);regs(ks,p2+'#'+sid)
 page(p2,'TensorOp · 从全局行列主序选择 shared 的实际布局','不能仅根据 GMEM 是 row-major 认定 shared 也是普通 row-major。矩阵乘数 A/B 可因加载指令形状与位宽选择 Congruous 或 Crosswise，累加输出 C 则可保持不同的布局。以下只在同一指令形状、元素和映射下合并角色。',table(['该版指令形状','操作数','元素','GMEM layout','SMEM layout','原表'],tab),p+'#major')
 oo.append(link(p,p2,'查对应 TensorOp 的 A/B/C 从 GMEM 到 SMEM 的具体映射')+'。')
 page(p,'CUTLASS · 按逻辑主轴、数据格式及架构选择接口','先把 A、B、C 的逻辑维度写全，再核 stride、数据类型和运行目标。旧版 row/column 标签只是布局的一种表示；它不会替你检查目标卡或哪一个 tensor core atom 能用。','\n\n'.join(oo),p0);sub(p0,link(p0,p+'#major','旧 RowMajor/ColumnMajor 到 CuTe 的主轴转换')+' · '+link(p0,p2,'按 TensorOp 选取 shared 布局')+'。')
 dump('r15_b_release_more_manual_cells.tsv.gz','R3_source_line blob path header source_line primary',dest);print('native cells',len(dest),'support groups',len(dvc),len(warp),len(views))
if __name__=='__main__':run()
