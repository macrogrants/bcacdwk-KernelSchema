from r15_b_publish_core import *
from r15_b_assert import source
from r13_b_routes import excluded
import ast
def clean(s):return re.sub(r'\[([^]]+)\]\([^)]+\)',r'\1',s.replace('**','').replace('`','')).strip()
def run():
 old={int(r['R3_source_line']) for f in ['r15_b_release_manual_cells.tsv.gz','r15_b_release_more_manual_cells.tsv.gz'] for r in allrows(f)};vs=defaultdict(list)
 for r in allrows('r03_b_manual_versions.tsv'):
  if not excluded(r['repo'],r['path']):vs[r['blob']].append(r)
 independent={r['git_blob']:r for r in allrows('r15_b_manual_independent_upstreams.tsv') if r['path']!='LICENSE.txt'}
 for blob,r in independent.items():
  if not vs[blob]:vs[blob].append({'repo':'NVIDIA/cutlass','rev':r['independent_upstream_commit'],'path':r['path'],'external':True})
 rr=defaultdict(list);out=[];cut='reference-projects/cutlass'
 for i,r in rows('r03_b_manual_cells.tsv.gz'):
  if i not in old:rr[r['section'].split('/')[-1].strip()].append((i,r))
 layout='programming/cute-cpp/coordinate-and-product-examples.md';main=CUTEOPS+'#layout';blk='programming/cute-cpp/blackwell-gemm-layout-support.md';builder='programming/cute-cpp/selecting-a-collective.md';legacy='programming/cute-cpp/layout-and-architecture-compatibility.md'
 def bind(i,r,d,why):out.append((i,r['blob'],r['source_path'],r['source_line'],r['row_key'],r['column'],d,why))
 def cite(r):
  v=min(vs[r['blob']],key=lambda x:(x['repo']!=cut,len(x['repo'])))
  if v.get('external'):return '[独立官方修订 '+v['rev'][:8]+'](https://github.com/NVIDIA/cutlass/blob/'+v['rev']+'/'+v['path']+'#L'+r['table_header_line']+'-L'+r['source_line']+')'
  return orig(v['repo'],r['source_path'],int(r['table_header_line']),int(r['source_line']),'定版示例')
 def trios(sec):
  g=defaultdict(dict);cells=defaultdict(list)
  for i,r in rr[sec]:
   k=(r['blob'],r['source_path'],r['table_header_line'],r['source_line'],r['row_key']);cells[k].append((i,r));g[k][clean(r['column'])]=clean(r['typed_value'])
  return g,cells
 o=[]
 # The two juxtaposed half-tables in this original share column labels. Their actual linear coordinate is recovered from the complete physical row.
 for i,r in rr['Coordinate Mapping']:
  n=int(r['source_line']);repo=vs[r['blob']][0]['repo'];oldline=source(repo,r['blob'])[n-1];parts=[clean(x)for x in oldline.strip().strip('|').split('|')if clean(x)]
  for pos in (0,3):
   j=int(parts[pos]);a=ast.literal_eval(parts[pos+1]);b=ast.literal_eval(parts[pos+2]);assert a==(j%3,j//3) and b==(j%3,((j//3)%2,j//6))
  if not clean(r['typed_value']):bind(i,r,'','两组坐标并列间的空分隔，未含独立值');continue
  assert clean(r['typed_value'])in parts;bind(i,r,layout+'#nested','两个并排的原表格各以独立一维坐标代入公式验证')
 o.append(add(layout,'nested','一维索引 9 在嵌套 shape (3,(2,3)) 中是什么坐标','CuTe 的 colex 次序先使最内所选 mode 的低位坐标变化。对原例 i∈[0,17]，二维写成 (i mod 3, ⌊i/3⌋)，自然坐标为 (i mod 3, (⌊i/3⌋ mod 2, ⌊i/6⌋))。i=9 给 (0,3) 及 (0,(1,1))；i=17 给 (2,5) 及 (2,(1,2))。这一步只转换逻辑坐标。最终物理偏移还要按对应 stride 作内积，不能默认它就是 i。'+cite(rr['Coordinate Mapping'][0][1])))
 formulas={'Blocked product: the intuitive tiling':('blocked',(1,16,2,4)),'Tiling example':('blocked',(1,16,2,4)),'Logical product':('logical',(1,2,16,4)),'Zipped divide':('logical',(1,2,16,4)),'Raked product':('raked',(16,1,4,2))}
 checked=defaultdict(set)
 for sec,(tag,co)in formulas.items():
  for i,r in rr[sec]:
   row=ast.literal_eval(r['row_key']);col=ast.literal_eval(r['column']);coord=(*row,*col);assert sum(a*b for a,b in zip(co,coord))==int(r['typed_value']);checked[tag].add(coord);bind(i,r,layout+'#'+tag,'用实际行、列的二维坐标代入该节四项步长，重算原表单元')
 for tag,co in dict((t,x)for t,x in formulas.values()).items():
  name={'blocked':'blocked 与重切 tile','logical':'logical product 和该次 zipped divide','raked':'raked product'}[tag];cs=checked[tag];lim=[max(z[i]for z in cs)+1 for i in range(4)];ex=next(z for z in sorted(cs,reverse=True) if z!=(0,0,0,0));val=sum(a*b for a,b in zip(co,ex));represent=next(sec for sec,(t,x)in formulas.items()if t==tag)
  o.append(add(layout,tag,'怎样重算 '+name+' 的表中任意偏移','固定示例标为 row=(r0,r1)、column=(c0,c1)，各坐标从 0 起，范围上界（不含）分别是 '+str(tuple(lim))+'。此表的偏移为 '+ ' + '.join((str(f)+'·' if f!=1 else '')+x for f,x in zip(co,['r0','r1','c0','c1']))+'。取 '+str(ex)+' 得偏移 '+str(val)+'。改变的是 tile/剩余 mode 如何组合，不能把另一布局的行列标签机械照抄。本公式在原表的 '+str(len(cs))+' 个坐标上逐格相符。'+cite(rr[represent][0][1])))
 o.append(add(layout,'complement','补布局是否就是“所有原布局没有去过的位置”','原例 4:2 的四个偏移为 {0,2,4,6}。相对于大小 24，取补布局偏移 {0,1,8,9,16,17}：它与前者只在原点重合，两者逐项作和恰覆盖 0…23 且各一次。这与直接收集其余 20 个位置不同。用这个加和检验可以复算原表的 codomain 和空格。'+cite(rr['Example worked in detail'][0][1])))
 a={0,2,4,6};b={0,1,8,9,16,17};assert {x+y for x in a for y in b}==set(range(24)) and len(a)*len(b)==24
 for i,r in rr['Example worked in detail']:bind(i,r,layout+'#complement','原 4:2 layout 与补布局在 24 上的加和验证；空格不是测量缺失')
 o.append(add(layout,'basis','TMA 的 E<0,1> 为什么显示为 1@1@0','E<> 是标量 1；E<0>、E<1> 分别选当前 tuple 的第 0、1 个方向。嵌套时 E<a,b> 先到外层 a 再到内层 b，打印从基向量的内层往外写成 1@b@a。例如 E<0,1> 令第 0 个子 tuple 内的第 1 项为 1，显示 1@1@0；E<1,0> 则为 1@0@1。这样的 stride 表达 TMA 坐标如何随逻辑索引改变，不能把它当作普通 byte stride。'+cite(rr['Basis elements'][0][1])))
 for i,r in rr['Basis elements']:bind(i,r,layout+'#basis','按原基元路径解释单位方向和显示次序')
 page(layout,'CuTe 坐标 · 把原始布局表还原为可计算的关系','先区分逻辑坐标、被选中的 tile 及真实偏移。以下把原教程各格变成可以代入新坐标检查的公式；公式仅对明列的原 shape 与 stride 有效。','\n\n'.join(o),main);sub(main,link(main,layout,'从嵌套坐标、blocked/raked product 和补布局重算偏移')+'。')
 # Compact versioned numerical formats and actual hardware-family comparison. Author throughput ratios keep their reference families.
 g,cc=trios('Blackwell Narrow Precision Data Types');groups=defaultdict(list)
 for k,z in g.items():groups[k[-1],tuple(z.items())].append(k)
 rows0=[]
 for (key,zz),ks in groups.items():
  v=dict(zz);sid='format-'+slug(key);rows0.append([region(blk,sid)+code(key),v.get('Exponent Bits','—'),v.get('Mantissa Bits','—'),v.get('Signed','—'),v.get('Bit Size','—'),cite(cc[ks[0]][0][1])])
  for k in ks:
   for i,r in cc[k]:bind(i,r,blk+'#'+sid,'同元素的指数/尾数/符号/总位数在同一行，不混 scale 和事务宽')
 append(blk,'## 选 payload 时先数逻辑位宽\n\n有符号格式的总位数包含符号位；unsigned scale 和运行时选择的类型有独立意义。数据位宽与 scale 元数据、函数对齐和物理访存分开计。\n\n'+table(['原类型','指数位','尾数位','有符号','总位数','来源'],rows0))
 for sec in ['Blackwell SM100 GEMMs','Blackwell SM120 GEMMs']:
  g,cc=trios(sec);ids=defaultdict(list)
  for k,z in g.items():ids[k[-1],z['Throughput'],z.get('Notes','')].append(k)
  rows0=[]
  for (form,ratio,notes),ks in ids.items():
   sid='relative-'+sh(sec+form+ratio+notes)[:8];ops=re.findall(r'[AB]\s*=\s*\{[^}]+\}|\b(?:TN|NT|TT|NN)\b',notes)
   rows0.append([region(blk,sid)+code(form),code(ratio),', '.join(dict.fromkeys(ops)) or '该变体按原支持范围',cite(cc[ks[0]][0][1])])
   for k in ks:
    for i,r in cc[k]:bind(i,r,blk+'#'+sid,'作者相对吞吐使用表中自己的基线及数据类型；例子链接不计设备执行')
  append(blk,'## '+sec+' 的相对 Tensor Core 口径\n\n倍率保留原比较对象及累加精度；不能把 Hopper、Ada 或另一种格式的分母移作本机 kernel 的 wall-time 速度比。\n\n'+table(['指令族','原相对基线','该行输入或布局','原表'],rows0))
 g,cc=trios('Epilogue config supported');dispatch=defaultdict(list);exceptions=[];data=[]
 for k,z in g.items():
  if 'Epilogue Dispatch Policy'in z:dispatch[k[-1],z.get('Legacy / Narrow Precision',''),z.get('1/2 SM',''),z['Epilogue Dispatch Policy']].append(k)
  elif 'PerSmTileShape_MNK'in z:
   a=z['MMA tile Shape'].replace(' ','').split('x',2);b=z['PerSmTileShape_MNK'].replace(' ','').split('x',2);sm=int(re.search(r'[12]',k[-1])[0]);ok=(len(a)==len(b)==3 and a[0].isdigit()and b[0].isdigit()and int(a[0])==sm*int(b[0]) and a[1:]==b[1:])
   (data if ok else exceptions).append((k,z))
 by=defaultdict(dict)
 for (typ,fmt,sm,pol),ks in dispatch.items():by[typ,fmt,sm][pol]=ks
 li=[]
 for (typ,dt,sz),pol in by.items():
  sd='epilogue-'+sh(typ+dt+sz)[:9];ks=[k for vr in pol.values()for k in vr];li.append([region(builder,sd)+typ,dt,sz,', '.join(code(z.split('::')[-1])for z in pol),cite(cc[ks[0]][0][1])])
  for k in ks:
   for i,r in cc[k]:bind(i,r,builder+'#'+sd,'同一输入精度、稠密性和 SM 数下的 epilogue 策略集合')
 append(builder,'## 同一个 mainloop 的 epilogue 可选哪些调度\n\n下表只把同一输入条件下真实出现的策略并列。TMA 回写与 NoSmem 代表不同输出路径，不能仅由主循环的 tile 猜出。\n\n'+table(['稠密性','精度范围','参与 SM','策略','定版原行'],li))
 if data:
  k,z=data[0];append(builder,add(builder,'per-sm','2SM 的完整 tile 如何换算每 SM 的回写形状','这张 epilogue 表中的 1SM 例保持原 M/N/K；2SM 只把 M 平分给两个 SM，N 与 K 保持原值。例如完整 (256,192,K) 对应每 SM (128,192,K)。逐原行检查这个关系再规划每 SM 的回写，不能把三个维度同时减半。'+cite(cc[k][0][1])))
  for k,z in data:
   for i,r in cc[k]:bind(i,r,builder+'#per-sm','逐行验证 M=SM数×perSM_M、N/K 相等')
 for k,z in exceptions:
  for i,r in cc[k]:bind(i,r,'','待核：该源行不能从 per-SM 公式推出')
 for i,r in rr['M-major, N-major, K-major']:bind(i,r,legacy+'#major','原用户与实现 A/B/C shape、主轴与 leading dimension 对照')
 for sec,pg,tag,heading,why in [('Mixed input data type kernels for Hopper',legacy,'mixed-hopper','Hopper 的混合输入能把 A/B 随便互换吗','原 profiler 的这张表按 A 和 B 有序读。调换 A/B 后量化一侧、布局和所需转换可能改变。'),('Making use of Tensor Cores',legacy,'conv-instr','隐式 GEMM 卷积的 TensorOp 采用什么输入与累加','这里的 M/N/K 是底层 Tensor Core 指令形状，而非一次卷积的 N/H/W/C。相同 16×8×8 half 乘数可采用不同的 C 累加表示。'),('CUTLASS GEMM Components',builder,'layers','实际要改的是 Device、Kernel 还是 collective','Device adapter 管宿主接口，Kernel 组合 mainloop、epilogue 与调度；Collective 负责协作计算/搬运；Tiled MMA/Copy 与 Atom 分别负责线程映射和最小运算单元。修改 scale 读取与更改返回对象不在同一层。')]:
  g,cc=trios(sec);gg=defaultdict(list)
  for k,z in g.items():gg[k[-1],tuple(z.items())].append(k)
  ss=[]
  for (key,z),ks in gg.items():
   if sec=='CUTLASS GEMM Components':
    # The generated physical column contains names; expose only complete API names.
    vals=sorted(set(re.findall(r'(?:cutlass|cute)::[\w:]+',dict(z).get('API Class and/or function names',''))));val=', '.join(code(x)for x in vals) or '原层级术语'
   else:val='，'.join(clean(a)+' '+code(b) for a,b in z)
   ss.append([esc(key),val,cite(cc[ks[0]][0][1])])
   for k in ks:
    for i,r in cc[k]:bind(i,r,pg+'#'+tag,'同类型、同原表角色与条件合并')
  append(pg,add(pg,tag,heading,why+'\n\n'+table(['原配置/层级','允许的搭配或接口','出处'],ss)))
 for i,r in rr['Library Organization']:bind(i,r,'','目录/头文件导航，不包含独立数值、接口约束或运行')
 assert len(old)+len(out)==len(allrows('r03_b_manual_cells.tsv.gz')),(len(old),len(out),len(allrows('r03_b_manual_cells.tsv.gz')),set(rr))
 dump('r15_b_release_final_manual.tsv.gz','R3_source_line blob path source_line subject field primary disposition',out)
 print('tail',len(out),Counter('published' if z[-2]else z[-1].split('：')[0]for z in out))
if __name__=='__main__':run()
