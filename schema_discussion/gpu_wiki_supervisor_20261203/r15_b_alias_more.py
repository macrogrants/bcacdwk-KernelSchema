from r15_b_common import *
from r15_b_assert import url,source,area
from r15_b_syntax import enclosing
from r15_b_bindings import format_value
from collections import defaultdict
def args(s):
 s=s.strip().replace('typename ','');m=re.match(r'([\w:]+)\s*<(.*)>\s*(?:::[\w]+)?$',s)
 if not m:return None
 d=0;start=0;vs=[]
 for i,c in enumerate(m[2]):
  if c in '<([{':d+=1
  if c in '>)]}':d-=1
  if c==',' and d==0:vs.append(m[2][start:i].strip());start=i+1
 vs.append(m[2][start:].strip());return (m[1].split('::')[-1],vs) if not d else None
def describe(k,v):
 f=args(v)
 if f:
  kind,vs=f
  if kind in ('GemmUniversal','ConvUniversal') and len(vs)>=3:
   return ('GEMM' if kind=='GemmUniversal' else '卷积')+' kernel 在此以问题形状 '+format_value(vs[0])+'、主循环 '+code(vs[1])+' 和 epilogue '+code(vs[2])+' 组成'+('，附加模板实参 '+', '.join(code(z) for z in vs[3:]) if len(vs)>3 else '')+'。'
  if kind=='CollectiveBuilder' and len(vs)>=8:
   if 'epilogue::' in v:
    return 'epilogue builder 的目标/操作类 '+code(vs[0])+' / '+code(vs[1])+'，MMA tile/cluster '+format_value(vs[2])+' / '+format_value(vs[3])+'，epilogue tile '+format_value(vs[4])+'；余下元素/布局和最终调度在这份选中模板中绑定。'
   if len(vs)>=13:return 'mainloop builder 的 A 为 '+code(vs[2])+'，布局 '+code(vs[3])+'、对齐 '+code(vs[4])+'；B 为 '+code(vs[5])+'，布局 '+code(vs[6])+'、对齐 '+code(vs[7])+'。累加 '+code(vs[8])+'，MMA tile/cluster '+format_value(vs[9])+' / '+format_value(vs[10])+'，级数 '+code(vs[11])+'、调度 '+code(vs[12])+'。'
  if kind in ('TensorRef','TensorView') and len(vs)>=2:return '张量引用将元素 '+format_value(vs[0])+' 与实际布局 '+format_value(vs[1])+' 绑定；对同一基址改变布局会改变下标所选的存储位置。'
  if kind in ('mx_float4_t','mx_float8_t','nv_float4_t'):return code(k)+' 的编码对象选择 '+code(kind)+'，其底层数据是 '+format_value(vs[0])+'；scale 的表示和分组长度仍由所选 block-scale 路径确定。'
  if kind in ('Stride','Layout','Shape','GemmShape','Int','C','cute::tuple'):return code(k)+' 的'+{'Stride':'步幅描述','Layout':'坐标映射','Shape':'形状','GemmShape':'M/N/K 形状'}.get(kind,'编译期表示')+'在该实例绑定为 '+format_value(v)+'。'
 if m:=re.fullmatch(r'([\w:]+)\[(\d+)\]',v):return code(k)+' 需要 '+m[2]+' 份 '+code(m[1])+'，即该操作数接口的数组长度。'
 roles=[('SmemLayout','共享内存映射'),('GmemLayout','全局内存映射'),('Layout','坐标到存储偏移的映射'),('Stride','坐标步长'),('TensorRef','所引用的元素和地址布局'),('TensorView','张量视图'),('MmaCore','主循环 MMA core'),('MmaTensorOp','MMA warp 级运算'),('MmaShape','MMA 几何'),('TileShape','tile 几何'),('ThreadBlockShape','CTA tile'),('CtaShape','CTA tile'),('ClusterShape','cluster 的几何'),('AtomThr','原子运算线程映射'),('WarpCount','warp 分解'),('ThreadMap','线程到元素的映射'),('Fragment','每线程片段类型'),('Element','元素或操作数表示'),('element','元素表示'),('Epilogue','回写路径'),('Mainloop','主循环路径'),('Mma','矩阵乘加路径'),('MMA','矩阵原子类型'),('GmemTiledCopy','全局搬运的 tile 映射'),('SmemCopy','共享内存拷贝'),('Copy','拷贝操作或分片'),('Pipeline','生产消费流水结构'),('Barrier','同步对象'),('Schedule','任务分发或静态调度'),('Iterator','访问器类型与遍历方向'),('TensorStorage','张量存储类型'),('SharedStorage','共享缓冲结构'),('Kernel','最终 kernel 类型'),('OpClass','运算类'),('ProblemShape','问题形状类型'),('Alignment','对齐要求'),('Stage','流水级'),('Policy','策略类型'),('ThreadShape','线程 tile'),('Iterations','迭代计数配置'),('Scalar','标量转换'),('Layout','坐标分布'),('Access','单次访问类型'),('Accumulator','累加器表示'),('Tile','tile 的表示'),('Gmem','全局内存侧类型'),('Smem','共享内存侧类型'),('Tmem','Tensor Memory 侧类型'),('Scale','缩放表示'),('Op','运算类型')]
 for token,role in roles:
  if token in k:
   ref=re.fullmatch(r'(?:typename\s+)?([\w:]+)::(\w+)',v)
   if ref and v.startswith('typename '):return role+' '+code(k)+' 随 '+code(ref[1])+' 的关联类型 '+code(ref[2])+' 改变；本处没有额外固定该类型的位宽或取值。'
   if len(v)<170:return role+' '+code(k)+' 在此特化采用 '+format_value(v)+'。'
 return ''
def run():
 pending={r['member'] for _,r in rows('r15_b_bindings.tsv.gz') if r['disposition'].startswith('待核')};out={};g=defaultdict(list)
 for _,r in rows('r15_b_members.tsv.gz'):
  if r['member'] not in pending:continue
  i=r['member'];val=r['normalized'];key,sep,x=val.partition(' → ')
  if not sep or not r['line'].isdigit() or not r['path']:out[i]=('待核：缺原物理行或可核的类型','');continue
  g[r['blob'],r['path']].append((i,r['repo'],int(r['line']),key,x,r['scope']))
 packs=defaultdict(dict)
 for (bl,path),rr in g.items():
  ls=source(rr[0][1],bl)
  for i,repo,n,k,v,sc in rr:
   if '[complex' in v or '原行' in v or '…' in v or '<literal>' in v or len(v)>175:
    # Recover continued template type from source, not truncated ledger text.
    ss=' '.join(l.split('//')[0].strip() for l in ls[n-1:min(n+18,len(ls))]);m=re.search(r'\busing\s+'+re.escape(k)+r'\s*=\s*(.+?);',ss)
    if m:v=' '.join(m[1].split())
   text=describe(k,v)
   if not text:
    if re.search(r'(?:iterator|type_traits|algorithm|std/)',path,re.I) and re.fullmatch(r'(?:typename\s+)?[\w:]+',v) and not re.search(r'(?:device|warp|cuda|smem|tmem)',v,re.I):
     out[i]=('排除：该通用 C++ 关联类型不固定 GPU 操作数、调用阶段或地址空间','')
    else:out[i]=('待核：原类型关系需要具体调用者或复杂模板实参的复解','')
    continue
   sc=sc.split(' / ')[0];pgkey=area(path,repo);scope,guard=enclosing(repo,bl,n)
   key=(scope or sc,guard,bl,path);group=packs[pgkey].setdefault(key,{});group.setdefault(text,[]).append((i,repo,n))
 for (arch,cat),gs in packs.items():
  parent=CUTEOPS+'#atom'
  for j,items in enumerate(chunks(sorted(gs.items()),75),1):
   pg='programming/cute-cpp/'+arch+'-'+cat+'-associated-types'+('-'+str(j) if len(gs)>75 else '')+'.md';o=[]
   for (sc,guard,bl,path),facts in items:
    k='type-'+sh(bl+path+sc+guard)[:14];ri=next(iter(facts.values()))[0][1]
    o.append(region(pg,k)+' **'+code(sc or Path(path).stem)+'**。'+('条件 '+code(guard)+'。' if guard else ''))
    for txt,vs in facts.items():
     n=vs[0][2];sid=k+'-'+sh(txt)[:6];o.append(region(pg,sid)+' '+txt+' [具体特化]('+url(ri,path,n)+')')
     for i,repo,line in vs:out[i]=('已写：按 builder 构件、类型及条件复核原行',pg+'#'+sid)
   page(pg,arch.upper()+' '+cat+' · 构建器与关联类型'+('（'+str(j)+'）' if len(gs)>75 else ''),'先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。','\n\n'.join(o),parent);sub(parent,link(parent,pg,arch.upper()+' '+cat+' 构建器'+('（'+str(j)+'）' if len(gs)>75 else ''))+'。')
 dump('r15_b_alias_more.tsv.gz','member disposition primary',([i,*v] for i,v in sorted(out.items(),key=lambda z:int(z[0]))))
if __name__=='__main__':run()
