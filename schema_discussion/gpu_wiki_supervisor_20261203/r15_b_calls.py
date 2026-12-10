"""Explain fixed GPU call sites by primitive, operand roles and specialization."""
from r15_b_common import *
from r15_b_assert import url,source
from r03_b_source import valid_license
from collections import defaultdict
import ast
CUDA_RULE={
'cudaEventRecord':('计时／依赖事件排入指定流；时间位置在此前同流工作之后',['事件','流（省略为默认流）']),'cudaEventCreate':('创建可记录的 CUDA 事件；单独创建不启动或结束计时',['事件句柄地址']),'cudaEventCreateWithFlags':('创建带属性的事件；DisableTiming 事件可用于依赖但不可计算经过的时间',['事件句柄地址','属性']),'cudaEventElapsedTime':('取两个已记录事件之间的毫秒，须先确保结束事件已完成',['输出毫秒','起始事件','结束事件']),'cudaEventSynchronize':('主机等待该事件此前已记录的工作完成',['等待的事件']),'torch.cuda.synchronize':('等待指定设备所有流上此前提交的工作完成',['设备（省略时当前设备）']),'torch.cuda.Event':('构造事件以作跨流依赖或配对计时；计时需要启用 timing',['事件选项']),'clock64':('读取本 SM 的时钟计数器；用同一线程的前后差测区间时保留依赖与调度条件',[]),
'__syncthreads':('CTA 的参与线程会合，并使同步点之前的共享/全局写对参与线程可见。条件分支内调用须保证全块的一致参与',[]),'__syncwarp':('等待 mask 指定 lane 并为参与线程建立内存序。省略 mask 时用该 API 的默认整 warp 掩码',['参与 lane 掩码']),
'cudaDeviceSynchronize':('主机等待当前设备此前提交的工作，可能报告先前异步错误',[]),'cudaStreamSynchronize':('主机只等待指定 stream 的此前操作完成',['流']),'cudaGetDeviceProperties':('查询指定 device 实例的属性；离线编译 target 与这次查询的对象分开核',['属性结果','device ordinal']),
'cudaFuncSetAttribute':('为具体 kernel 设置函数属性。动态共享内存 opt-in 只影响具名函数，启动时还要传每 CTA 请求字节',['kernel','属性','值']),'cudaMemcpy':('API 按字节数和 direction 拷贝，主机阻塞条件依内存类型与方向',['目标','源','字节','方向']),'cudaMemcpyAsync':('将拷贝排入实际 stream，消费或复用前建立所需依赖；主机范围重叠另受内存类型限制',['目标','源','字节','方向','stream']),'cudaMemset':('以低 8 位重复填充目标字节，按 float 等类型初始化时须复查位型',['目标','字节值','字节数']),'cudaMemsetAsync':('把逐字节填充排入给定流，跨流使用时需显式依赖',['目标','字节值','字节数','流']),'cudaLaunchKernelEx':('扩展 launch 以配置对象绑定 grid、block、stream 和可选 cluster 属性',['launch 配置','kernel','参数起点']),'cudaLaunchCooperativeKernel':('协作启动要求设备与网格驻留满足 cooperative launch 约束',['kernel','grid','block','参数','动态共享字节','stream']),'cudaOccupancyMaxActiveBlocksPerMultiprocessor':('按本 kernel、每 CTA 线程数和动态共享内存计算每 SM 的可驻留块数',['输出块数/SM','kernel','threads/block','动态 shared B/block']),'cublasGemmEx':('分别绑定 A/B 元素、转置、C 的表示与计算精度；beta 决定是否需要读旧 C',['handle','transA','transB','M','N','K','alpha','A','A 类型','lda','B','B 类型','ldb','beta','C','C 类型','ldc','compute type','算法'])}
for suffix,action in [('up','较低 lane'),('down','较高 lane'),('xor','与 lane id 按位异或后的 lane')]:
 CUDA_RULE['__shfl_'+suffix+'_sync']=('在参与 mask 和 width 指定的分区内从'+action+'取寄存器值',['mask','本 lane 的值','delta 或异或掩码','可选 width'])
CUTE_RULE={
'partition_S':('以 Copy 的线程/值布局取得源端分片',['源 tensor']),'partition_D':('以同一 Copy 的目标 TV 布局取得目标分片',['目标 tensor']),'partition_A':('按所选 MMA 的 A 操作数映射取当前线程分片',['A tensor']),'partition_B':('按所选 MMA 的 B 操作数映射取当前线程分片',['B tensor']),'partition_C':('按所选 MMA 的累加器映射取 C/D 分片',['C/D tensor']),
'local_tile':('由 tile 形状和坐标选取整体 tensor 的子区域；逻辑边界仍应显式谓词化',['原 tensor','tile','tile 坐标','模式投影']),'tile_to_shape':('将已有布局按目标逻辑形状重复铺开，存储大小由最终映射决定',['原布局','目标形状','mode 顺序']),'zipped_divide':('将 tile 内坐标与余下 tile 坐标分组为两个 mode',['原布局或 tensor','tiler']),'logical_divide':('把原 mode 按给定 tiler 分解为 tile 内与剩余坐标',['原布局或 tensor','tiler']),'tma_partition':('按 TMA atom 及参与 CTA 取得 shared/global 两侧对应分片',['TMA 或 CTA 坐标','CTA 布局或分片','其余操作数']),
'local_partition':('按线程映射和线程坐标选局部分片',['tensor','tiler','线程坐标']),'make_tiled_mma':('用给定 atom、布局及可选排列建立 warp/warpgroup 到 MMA tile 的映射',['atom','线程布局','排列']),'make_tma_atom':('由全局 tensor、共享布局及 tile 形状构造 TMA 操作，后续调用使用对应描述符',['操作','global tensor','shared 布局','tile','参与者']),'warpgroup_arrive':('在所选 warpgroup 异步矩阵指令前建立需要的寄存器顺序；该点自身未宣告计算完成',[]),'warpgroup_wait':('等待此前提交的异步 MMA 组降至模板所给的在飞上限',[]),'cp_async_wait':('按模板给定未决组上限等待此前按组提交的 cp.async',[]),'tma_store_wait':('等待 TMA store 的相应已提交组，在安全时复用源缓冲',[])}
DSL_RULE={
'size':'读取所选逻辑 mode 的元素数；带 padding 时它与存储跨度可不同','make_layout':'从 shape、stride 构造坐标到偏移的映射','copy':'以具体 atom、src 和 dst 发出搬运，参与线程与完成协议由该 atom 决定','make_tensor':'把给定指针/引擎和布局组成 view','make_rmem_tensor':'按 shape 与元素类型申请寄存器 tensor','select':'按 mode 序号选择子结构，顺序影响输出坐标','group_modes':'合并指定半开区间内的 mode 并保留嵌套逻辑','make_copy_atom':'把拷贝操作与元素表示绑定成 copy atom','slice_':'固定给定 mode 的坐标获得较低秩的视图','cosize':'按布局映射求所需存储跨度，分配时要计入 stride 的空位','make_pipeline_state':'创建带 stage 位置与 phase 的 producer/consumer 游标','barrier':'参与线程在指定屏障会合','autovec_copy':'根据两侧视图可证明的连续性和对齐选择向量搬运','make_warp_uniform':'将值以 warp 一致形式供后续运算使用','CooperativeGroup':'指定 pipeline 的线程或线程块参与组，成员数要和 arrival 口径配对','size_in_bytes':'按元素类型和布局计算该缓冲需要的字节','make_identity_tensor':'生成携带逻辑坐标的 tensor，便于边缘谓词比较','ceil_div':'向上取整的商计算 tile/block 数，最后一块可能不满','block_idx':'读取当前 CTA 在 grid 的坐标','thread_idx':'读取线程在 CTA 的坐标','flat_divide':'把 tile 内和 tile 间分解后展平 mode','sym_int':'指定可在编译时保留约束的动态整数','elect_one':'在当前参与 warp 中选取一个执行者，不适用于要求整 warp 执行的指令','domain_offset':'将逻辑访问域平移指定坐标','make_fake_compact_tensor':'为编译构造紧凑布局类型的占位输入，运行时仍须满足该 dtype、shape 和对齐','prefetch_descriptor':'预取 TMA 描述符以减小使用时的等待','warp_idx':'读 CTA 内 warp 编号','gemm':'按所选 MMA atom 对分片的 A/B/C 执行乘加','make_fragment_like':'按参照 tensor 的逻辑布局创建 fragment','rank':'取得所选层级的 mode 数','make_tmem_copy':'构造匹配 TMEM 访问模式和 fragment 映射的拷贝','recast_ptr':'按目标元素及空间重新解释指针','make_ordered_layout':'按显式 mode 顺序推导紧凑 stride','append':'在嵌套 layout/shape 的指定层级增加 mode','shuffle_sync_bfly':'用与 lane id 异或的索引交换 warp 寄存器值','compile':'按提供的 host 签名、constexpr 和目标编译 DSL，可运行输入仍须满足编译时假设','filter_zeros':'去除零 stride 维所造成的重复覆盖','make_rmem_tensor_like':'按参照布局在寄存器构造工作 tensor','cp_async_commit_group':'把当前线程已发起的普通 cp.async 组成提交组','cp_async_wait_group':'等待普通 cp.async 的未完成组降到指定上限','cp_async_bulk_commit_group':'为 bulk group 完成路径提交当前线程的搬运批次','cp_async_bulk_wait_group':'按给定未完成组上限等待 bulk 搬运','setmaxregister_decrease':'参与 warpgroup 归还寄存器预算，和配套使用者核对','setmaxregister_increase':'参与 warpgroup 申请更大寄存器预算，可能因未归还资源而等待','tiled_divide':'把布局分解为 tile 内部及剩余的 tile 索引','composition':'将两个映射复合，先求内层坐标再应用外层布局','make_tiled_copy_tv':'从线程布局与每线程值布局构造 tile 的搬运映射','grid_dim':'读取启动网格的 CTA 维数','make_fragment':'为所选操作数和映射创建寄存器 fragment','producer_acquire':'等当前 stage 变为空闲，取得生产槽','producer_commit':'把本 stage 的生产完成交给消费者','consumer_wait':'等当前 stage 的满屏障达到所需 phase','consumer_release':'本组结束读取后归还槽，防止提前覆盖','mbarrier_wait':'等指定 mbarrier phase 完成后消费对应数据','mbarrier_init':'以期望到达数初始化 barrier','mbarrier_arrive':'对当前 phase 提交一次到达','sync_threads':'使 CTA 参与线程会合并建立块内可见性','sync_warp':'按 warp 成员掩码同步','make_ptr':'按地址空间与类型构造指针','create_tma_multicast_mask':'按 CTA 坐标和集群布局构造多播目标位图','make_tiled_tma_atom':'按 global、shared、tile 和多播条件构造描述符与 TMA atom'}
def cpp_call(ls,n,sym):
 s=' '.join(re.sub(r'//.*$','',v.strip()) for v in ls[n-1:n+12]);m=re.search(r'(?<!\w)'+re.escape(sym)+r'\s*(?:<([^;()]{0,80})>)?\s*\(',s)
 if not m or m.start()>len(ls[n-1])+6:return None
 ix=m.end();start=ix;args=[];depth=0
 while ix<len(s):
  c=s[ix]
  if c==')' and depth==0:
   if s[start:ix].strip():args.append(s[start:ix].strip())
   return (args,m[1] or '')
  if c in '([{':depth+=1
  if c in ')]}':depth-=1
  if c==',' and depth==0:args.append(s[start:ix].strip());start=ix+1
  ix+=1
 return None
def run():
 lic={(r['repo'],r['path']):r['license'] for _,r in rows('r11_a_source_files.tsv.gz')};g=defaultdict(list);out={}
 for _,r in rows('r15_b_members.tsv.gz'):
  k=r['kind'];i=r['member'];repo,p,bl,ln=r['repo'],r['path'],r['blob'],r['line']
  if k not in ('CUDA timing','CUDA operation','CuTe partition/copy','CuTe DSL operation') or not r['primary']:continue
  if not p or not ln.isdigit() or not valid_license(lic.get((repo,p),'')):out[i]=('按旧版生成原件/权源另处置','');continue
  if re.search(r'(?:^|/)(artifacts|sources)/prs/',p):out[i]=('排除：第三方 PR 定位材料','');continue
  sym=r['normalized'].split('；')[0].removeprefix('验证/计时入口 ').removeprefix('调用 ').strip()
  g[(bl,p,k)].append((i,repo,int(ln),sym,r['scope'],r['normalized']))
 emit=defaultdict(dict)
 for (bl,p,k),rs in g.items():
  repo=rs[0][1];ls=source(repo,bl);tree={};py=p.endswith('.py')
  if py:
   try:
    root=ast.parse('\n'.join(ls));tree=defaultdict(list)
    for nn in ast.walk(root):
     if isinstance(nn,ast.Call):tree[nn.lineno].append(nn)
   except (ValueError,SyntaxError):pass
  for i,ri,n,sym,scope,v in rs:
   short=sym.split('.')[-1];stack='cute-dsl' if k=='CuTe DSL operation' else 'cute-cpp' if k=='CuTe partition/copy' else 'cuda-cpp';rule=CUDA_RULE.get(sym) or CUTE_RULE.get(short)
   if not rule and short.startswith('make_tiled_copy'):rule=('按 '+short.removeprefix('make_tiled_copy').lstrip('_')+' 操作数或线程映射构造 tiled copy',['copy atom','目标分片/映射','值或线程布局'])
   if not rule and (txt:=DSL_RULE.get(short)):rule=txt,[]
   if not rule:out[i]=('待核：此具名 DSL primitive 的独立语义须按定义和实参解析','');continue
   args=None;templ=''
   if py:
    for nn in tree.get(n,[]):
     try:call=ast.unparse(nn.func)
     except ValueError:continue
     if call==sym or call.rsplit('.',1)[-1]==short:
      args=[ast.unparse(x) for x in nn.args]+[str(kw.arg)+'='+ast.unparse(kw.value) for kw in nn.keywords];break
   else:
    z=cpp_call(ls,n,sym)
    if z is not None:args,templ=z
   if args is None:out[i]=('排除检索误命中或待核：该原行未还原同名完整调用；源字符串/诊断不作真实执行','');continue
   if any(len(s)>170 or '"' in s or "'" in s and len(s)>55 for s in args):
    out[i]=('待核：实际参数包括长表达式、动态字符串或复杂源关系，不能仅凭调用名','');continue
   # Empty calls have a common contract; non-empty calls remain attached to the source's concrete implementation and control role.
   sc=scope.split(' / ')[0] if args else ''
   key=(short,tuple(args),templ,sc) if args or templ else (short,(),'', '')
   em=emit[stack,sym].setdefault(key,[rule,[],set()])
   em[1].append((i,ri,p,bl,n));em[2].add((ri,p,bl,n))
 for (stack,sym),gs in sorted(emit.items()):
  short=sym.split('.')[-1];parent=BF+'#replay-controls' if sym in ('cudaEventElapsedTime','cudaEventRecord','cudaEventCreate','cudaEventCreateWithFlags','cudaEventSynchronize','torch.cuda.Event','torch.cuda.synchronize','clock64') else (CUDA+'#copy' if stack=='cuda-cpp' else CUTEOPS+'#layout' if stack=='cute-cpp' else DSLOPS+'#layout')
  group=sorted(gs.items(),key=lambda z:(z[0][3],z[0][1]));root=('programming/cuda-cpp' if parent.startswith('profile/') else parent.split('#')[0].rpartition('/')[0]);pref=slug(sym)
  for j,items in enumerate(chunks(group,65),1):
   p=root+'/call-'+pref+('-'+str(j) if len(group)>65 else '')+'.md';oo=[]
   for (op,args,templ,sc),(rule,ms,locs) in items:
    id_='args-'+sh(str((op,args,templ,sc)))[:14];who=sorted(locs,key=lambda z:(z[0]!='reference-projects/cutlass',len(z[0]),len(z[1]),z[3]))[0];ri,q,bl,ln=who
    display='，'.join((rule[1][n]+'为 ' if n<len(rule[1]) else '')+code(a) for n,a in enumerate(args))
    if not display:display='调用未传显式数据参数'
    oo.append(region(p,id_)+' '+(code(sc)+'：' if sc else '')+display+'。'+(' 模板参数 '+code(templ)+'。' if templ else '')+' ['+q.rsplit('/',1)[-1]+' 第 '+str(ln)+' 行]('+url(ri,q,ln)+')')
    for i,*_ in ms:out[i]=('已写：实际具名 API 与此处实参/模板，未把静态调用计作运行',p+'#'+id_)
   page(p,sym+' · 调用时的参数与作用域'+('（'+str(j)+'）' if len(group)>65 else ''),items[0][1][0][0]+'。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。','\n\n'.join(oo),parent)
   sub(parent,link(parent,p,sym+('（'+str(j)+'）' if len(group)>65 else ''))+'。')
 dump('r15_b_calls.tsv.gz','member disposition primary',([i,*v] for i,v in sorted(out.items(),key=lambda x:int(x[0]))))
if __name__=='__main__':run()
