from r15_b_publish_core import *
from r15_b_assert import source
from r15_b_calls import cpp_call
from r03_b_source import valid_license
import ast
from collections import defaultdict
def run():
 p='programming/cute-cpp/tile-and-thread-partition.md';par=CUTEOPS+'#layout';c='reference-projects/cutlass';s='include/cute/algorithm/gemm.hpp'
 o=[add(p,'layout-view','何时只是换看法，何时才真的搬数据','make_shape 保存层级维数；make_stride 指定对应坐标前进一步的元素偏移；make_layout 组合两者。make_tensor 将现有存储引擎和布局组成 view，构造 view 不会把 global 数据搬进 shared。size 计逻辑点，cosize 对应可达存储跨度；以两行、三列、列步长 4 为例，元素数 6 而所需空间是 10。若 recast 到更宽元素，还要检查物理对齐及能否完整分组，不能仅按逻辑数量整除就发出向量读。分配 register fragment 与创建对已有 buffer 的 view 是两个动作。'+link(p,'programming/cute-cpp/selecting-a-collective.md#layout','可运行的 6 与 10 的 host 断言')),
 add(p,'divide','local_tile 与按线程 partition 的输入坐标有何区别','把 M×N 的 tensor 分成 TM×TN 的 tile，tile 坐标 (bm,bn) 和 tile 内坐标 (u,v) 合成原逻辑坐标 (bm·TM+u,bn·TN+v)。logical_divide 对各 mode 形成 tile 内/外分解；zipped_divide 将这些内、外 mode 分别打包，便于分开传给 thread mapping 和 CTA scheduler。flat_divide / tiled_divide 的区别在 mode 如何展开和分组，不能只比较元素总数。local_tile 按 tile 坐标及投影取当前 tile，可保留通配维以遍历 K。不满的末块仍可能占同一 tile 形状，使用源/目的前要按原逻辑边界做谓词。\n\n例如 M=5、TM=4，第二个 M tile 的 u=0 对原第 4 行，u=1 对第 5 行、已越界。把 tile 数上取整只解决调度覆盖，不能让该地址合法。'+link(p,'programming/cuda-cpp/vector-copy-tail.md','真实向量化尾块的分支与反例')),
 add(p,'roles','同一个 tensor 怎样按 copy 或 MMA 分给各 lane','TiledCopy 的线程切片对 src 用 partition_S、对 dst 用 partition_D，两侧应有与同一 atom 相容的 value mode。TiledMMA 则用 partition_A/B/C 匹配该矩阵操作的乘数和累加器；A 通常组织为 M×K，B 为 N×K，C 为 M×N。local_partition 依据 tile 的线程映射和当前线程坐标选 view。它们只建立分工，不实际执行算术或搬运。叫 A 的局部变量也可能采用 B 的 TV 排列，必须以被调用的 partition 为准。'+orig(c,s,203,250,'MMA 逻辑操作数的明确形状')+' · '+link(p,'programming/cute-dsl/copy-and-completion.md#kda-retiling','A_tiled_copy 名称与 B 分片不一致的实际例子')),
 add(p,'predicate','边缘谓词应该比较线性线程号还是逻辑坐标','make_identity_tensor 让每个元素携带本来的逻辑坐标，partition_D 后的坐标应与实际输出使用同一线程/值布局。用这些坐标和原问题界限比较，再交给 copy_if/相应 pred；当数据 view 带 padding、swizzle 或重新排列时，单用 lane id 或最后一个 thread 的线性位置不足以证明地址有效。具体 atom 的谓词 profile 还须去掉它一次消费的 V 分量。'+link(p,'programming/cute-dsl/copy-and-completion.md#predicated-tail','同一 Hadamard 真实目的分区的末列屏蔽'))]
 page(p,'CuTe · 从逻辑 tile 到线程分片，何时才会发生搬运','按布局、tile 坐标、线程/值映射和具体执行操作四步检查。改变一个局部 view 名字不会改变这些合同。','\n\n'.join(o),par);sub(par,link(par,p,'从逻辑 tile 选到 copy/MMA 的实际线程 view')+'。')
 dp=DSLOPS;sub(dp+'#stages',region(dp,'pipeline-handoff')+' **环形 stage 的一轮交接。** producer_acquire 等待当前槽空闲，producer_commit 或与该 pipeline 配套的 TMA 完成记账使数据可用；consumer_wait 等本 phase，consumer_release 在最后一次读/算术使用完成后归还槽。对于同一 stage，tx_count 是字节，CooperativeGroup 表述参与者，num_stages 是不同槽数，三者不能互换。若 consumer 过早 release，下一轮 producer 可覆盖仍在用的片段；漏掉 release 则可能在复用时停住。带 UMMA 的 pipeline 还要按异步 MMA 的完成协议选配套类型。'+link(dp,'programming/cute-dsl/copy-and-completion.md#kda-stages','真实 KDA 的 G/K/V 和 accumulator 对应不同 stage')+'。')
 sub(dp+'#dispatch',region(dp,'which-thread')+' **当前 lane、warp leader 与 CTA。** thread_idx、warp_idx、lane_idx 和 block_idx 回答的是不同层级的位置。elect_one 只选当前参与 warp 中一个执行者；它不会为整个 cluster 选择唯一线程。make_warp_uniform 用于需要 warp 内一致的值。单线程发起的 TMA 和要求整个 warp 或 warpgroup 一致参与的矩阵操作要按各自的指令粒度使用，即使源码都由同一个 helper 调入。'+link(dp,WRAP+'#elect-sync','选举指令的具体参与者')+'。')
 reads={'make_shape':'layout-view','make_stride':'layout-view','make_layout':'layout-view','make_ordered_layout':'layout-view','make_tensor':'layout-view','size':'layout-view','cosize':'layout-view','rank':'layout-view','recast_tensor':'layout-view','make_fragment_like':'layout-view','make_rmem_tensor_like':'layout-view','logical_divide':'divide','zipped_divide':'divide','flat_divide':'divide','tiled_divide':'divide','local_tile':'divide','local_partition':'roles','partition_S':'roles','partition_D':'roles','partition_A':'roles','partition_B':'roles','partition_C':'roles','make_identity_tensor':'predicate','elem_less':'predicate','copy_if':'predicate'}
 # Accept only argument lists made of local identifiers/attributes: when a concrete shape, separate stage, mask, constant or atom changes the answer, leave that source for its own decision.
 syms={'thread_idx','lane_idx','block_idx','warp_idx','elect_one','make_warp_uniform'};pipe={'producer_acquire','producer_commit','consumer_wait','consumer_release'}
 rights={(r['repo'],r['path']):r['license']for _,r in rows('r11_a_source_files.tsv.gz')};g=defaultdict(list);out=[]
 for _,r in rows('r15_b_members.tsv.gz'):
  if r['kind']not in ('CuTe partition/copy','CuTe DSL operation')or not r['primary']or not r['line'].isdigit()or not valid_license(rights.get((r['repo'],r['path']),''))or '/prs/'in r['path']:continue
  sym=r['normalized'].split('；')[0].strip();name=sym.replace('::','.').split('.')[-1]
  if name not in reads and name not in syms and name not in pipe:continue
  g[r['repo'],r['path'],r['blob']].append((r['member'],int(r['line']),sym,name))
 for (repo,path,bl),rs in g.items():
  ls=source(repo,bl);py=path.endswith('.py');nodes=defaultdict(list)
  if py:
   try:
    for nd in ast.walk(ast.parse('\n'.join(ls))):
     if isinstance(nd,ast.Call):nodes[nd.lineno].append(nd)
   except SyntaxError:continue
  for i,n,sym,name in rs:
   if py:
    nd=next((z for z in nodes[n] if ast.unparse(z.func)==sym),None)
    if not nd:continue
    parts=[ast.unparse(z)for z in nd.args];kw=[(str(zz.arg),ast.unparse(zz.value))for zz in nd.keywords]
    if any(k!='loc'and k!='ip'for k,v in kw):continue
   else:
    if ls[n-1].lstrip().startswith(('//','/*','*','"')):continue
    got=cpp_call(ls,n,name)
    if not got or got[1]:continue
    parts=got[0]
   if any(not re.fullmatch(r'(?:[a-zA-Z_]\w*)(?:(?:\.|->)\w+)*',a)for a in parts):continue
   d=p+'#'+reads[name]if name in reads else dp+'#which-thread'if name in syms else dp+'#pipeline-handoff'
   out.append((i,repo,path,bl,n,sym,' / '.join(parts),d,'只含具名原语和局部对象引用。操作类别、分区/线程/阶段含义已写；该源码行未提供独立运行、具体形状或新完成协议'))
 dump('r15_b_release_view_members.tsv.gz','member repo path blob line primitive operands primary source_role',out);print(len(out))
if __name__=='__main__':run()
