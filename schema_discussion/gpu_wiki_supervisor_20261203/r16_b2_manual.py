from r16_b2_core import *
from r16_b2_collective import outpage
from r16_b2_guard import htmlcode
from r09_b_common import rows as rawrows
from r13_b_catalog import unpack
pg='programming/cute-cpp/manual-implementation-decisions.md'
methods={
'02_layout_algebra':('coalesce 后能否保持同一线性访问次序','把 shape=(2,3)、stride=(1,2) 的每个线性坐标映成 0…5；可将相容的相邻模式并成一个长度 6 的模式。composition 则将前一映射的输出作为后一映射输入，divide 与 product 还会改变 tile 层级。','coalesce'),
'03_tensor':('复制 Tensor 对象会不会移动底层数据','Tensor 由 engine 与 layout 配对。非 owning 指针视图复制的是视图状态；指向同一地址的两份视图仍能读到同一数据。要生成独立值需与目标空间匹配的 copy。owning engine 有自己的静态存储。','owning|engine'),
'04_algorithms':('相同数组大小能否直接套一个 copy 或 MMA','先用同一 atom/tiled operation 的线程和值布局分片，再按源、目的、数据位宽与各自 mode 核对应关系。若生产者先写 shared、另一 warp 再消费，应使用适合该实现的可见性与完成协议。','copy'),
'0t_mma_atom':('每个线程的 MMA fragment 从哪里来','atom 有硬件运算形状和 A/B/C 的线程—值映射，tiled MMA 才将其扩成更大的线程/值 tile。一个 m16n8k16 的形状不是某线程独占 16×8 个输出。','thread|MMA_Atom'),
'0y_predication':('边缘 tile 中哪些 lane 可以写回','对 identity tensor 做和真实数据完全相同的 tile、partition、slice，逐个用所得原问题坐标与实际边界比较。M=129、M tile=128 时，第二个完整逻辑 tile 只有原行 128 在界内。','identity|predicate'),
'building_in_windows_with_visual_studio':('配置 Visual Studio 是否已经选定设备代码','生成器、工具集、host 编译器与 CUDA 目标分开。成功生成工程只证明 host 构建配置已被接受；目标内核还需按选中的架构实际编译。','Visual Studio|cmake'),
'building_with_clang_as_host_compiler':('Clang 当 host compiler 对 device 架构有什么影响','host 编译器负责 CUDA 代码的主机部分，device 目标按 NVCC/CMake 架构参数另外决定。能编译宿主头与能生成所需 cubin 的证据不同。','clang'),
'code_organization':('库头、参考工具和测试目录应分别用来判断什么','核心 include 提供模板实现；tools/util 包含参考计算和宿主辅助；examples 和 test 提供具体输入/调用。要核算法正确性，看被选的 reference 和实际结果，不能由目录名断定已执行。','tools/util|include/cutlass|examples'),
'cutlass_3x_design':('3.x GEMM 要在哪一层改写回而不动 MMA','atom 与 tiled operation 给分片运算；collective mainloop 与 epilogue 在 kernel 层组成算法，device adapter 给调用接口。改变输出 dtype 或添加 bias 时核实际 epilogue 和 D buffer，改 A 的共享布局时核 mainloop。','collective|epilogue'),
'dependent_kernel_launch':('PDL 提前启动后，消费者可在等待前读取哪些数据','主 kernel 表示依赖可释放，次 kernel 对依赖数据的消费受等待操作约束。启动许可与数据可读点分别判断。FlashInfer 的 LayerNorm 和 GQA 的具体触发相对于 store 的顺序在各自固定实现不同。','dependent|dependency'),
'efficient_gemm':('tile 大小、流水深度和尾波为什么必须分开看','CTA、warp、instruction 的 tile 位于不同层级；K 循环可让下一 tile 的搬运与当前 MMA 重叠。加大 tile 或 stage 的资源代价可能降低驻留数量，小问题的尾波也可能主导总时间。','threadblock|pipeline'),
'fundamental_types':('packed 子字节元素的 C++ 指针加一会跨多少逻辑值','逻辑元素位宽与 C++ storage/array 元素粒度分开。两个 4-bit 值可占一个字节，从低/高 nibble 换位并不会等于把字节指针增一；取元素应按该版 subbyte reference 和布局。','subbyte|sub-byte|Array|int4b'),
'gemm_api':('2.x device GEMM 的 A/B 布局和 epilogue 怎样传递','按正式模板的 A、B、C 元素/布局、accumulator、架构、CTA/warp/instruction tile 依次核，再看 epilogue 和实际调用的 alpha、beta。C 的布局不会自动决定 A/B 的访存。','Gemm|epilogue'),
'grouped_scheduler':('持久 grouped GEMM 如何把全局 tile 归给有不同工作量的问题','按每组实际 tile 数做前缀。三组有 2、0、3 个 tile 时，编号 2 属第三组的局部 0。设备端查找与 host 预计算的成本依原问题列表和计算/传输边界。','tile|problem'),
'heuristics':('某候选被启发式推荐就一定更快吗','形状、数据类型、布局和目标架构作为筛选输入；候选还须可编译、可运行及按相同工作量与计时窗比较。启发式顺序不提供目标设备的独立性能数据。','heuristic|kernel'),
'ide_setup':('IDE 索引或代码补全可否证明模板在目标卡可执行','索引/工程配置帮助定位声明；选中的 include、宏和 device target 要在实际翻译单元查。验证正确性与性能还需真正执行。','IDE|Visual Studio|CMake'),
'layout':('ld、逻辑坐标和实际地址怎样区分','对 row-major，有效偏移为 row×ld+column；column-major 相反。shape 2×3 的两张视图若 ld 不同，逻辑元素数相同但末元素地址可不同。','stride|offset|RowMajor'),
'pipeline':('ring 的 index 回到 0 是不是就能重用共享区','流水 state 还包含 phase。idx 环回后要匹配这一轮的 full/empty barrier 与生产/消费参与者；上一轮同一 idx 的完成不能替代本轮条件。','phase|PipelineState|consumer'),
'programming_guidelines':('host/device 修饰符和真实编译目标如何对照','CUTLASS_HOST_DEVICE 的接口可在两端形成编译实例；内部受 __CUDA_ARCH__ 和工具版本保护的分支仍依具体 device 编译目标。只运行 host 参考不产生该 device 实现的结果。','device|host'),
'quickstart':('从构建示例到得到正确输出还缺哪一步','配置 include 和 CUDA target 后编译指定示例或 profiler，再按原输入运行并查看 reference 判定。只看到目标文件、help 或生成名称不能当作一次通过。','build|profiler|cmake'),
'terminology':('标注 M、N、K 的形状时必须写明哪一层','一个 threadblock tile 可以包含多个 warp tile，每个 warp 又发多条 MMA。epilogue 处理已累加的输出。比较 m16n8k16 指令形状与 128×128×64 CTA tile 时，两者的参与者和计量粒度不同。','tile|threadblock'),
'tile_iterator_concept':('访问粒度和 predication 有什么关系','iterator 的元素向量宽度、坐标步进和有效掩码共同决定一次访问。尾部只有部分元素在界内时，要检查此迭代器允许的掩码粒度和对齐，不能以完整 tile 大小替代实际范围。','predicate|iterator|access'),
'utilities':('参考计算、HostTensor 和正式计时应该怎样分开','tools/util 可以生成输入或保存 host/device tensor，用已知 reference 验输出。初始化、拷贝、参考和运行区间通常不同，报告 kernel-only 性能时核函数与实际计时边界。','reference|HostTensor|util')}
def main():
    source={r['physical']:r for r in records('r16_b2_R11_input.tsv.gz') if r['owner']=='B' and r['table']=='r11_a_cutlass_manual.tsv'};regs=defaultdict(list);evidence=[];out=[]
    for phys,r in source.items():
        p=r['path'];stem=Path(p).stem;repo=r['repo'];bl=r['blob'];ss=lines(repo,bl);inds=list(unpack(r['original_locations']));assert all(0<n<=len(ss) for n in inds)
        if stem not in methods:raise ValueError(stem)
        q,txt,token=methods[stem];hits=[n for n,line in enumerate(ss,1) if re.search(token,line,re.I) and not re.match(r'^\s*#',line)]
        assert hits,(repo,p,token)
        center=next((n for n in hits if len(ss[n-1].strip())>42 and not ss[n-1].lstrip().startswith(('[','!','https:'))),hits[0]);a=max(1,center-1);b=min(len(ss),center+2)
        anchor='manual-'+stem.replace('_','-');primary=pg+'#'+anchor
        # The R11 record selects a versioned manual and a predefined question. Its heading inventory is recorded, and its table cells have their own axis.
        regs[stem].append((repo,r['revision'],p,bl,a,b,ss[center-1]));out.append(('r11_a_cutlass_manual.tsv',phys,'catalog' if stem in ('ide_setup','code_organization','building_in_windows_with_visual_studio','building_with_clang_as_host_compiler') else 'read',primary,'原 R11 的固定手册问题已定位到此版具体主题、正文条件与对照；独立表格/其他源码问题按各自源行另算。'))
        evidence.append((phys,stem,repo,r['revision'],p,bl,packed(inds),packed(hits),a,b,hash_text('\n'.join(ss[a-1:b])),primary))
    body=['[CuTe 与 CUDA 编程](layout-and-pipelines.md) · [GPU Wiki](../../README.md#by-problem)']
    for stem,vs in sorted(regs.items()):
        q,txt,t=methods[stem];by={}
        for repo,rv,p,bl,a,b,line in vs:by.setdefault(bl,(repo,rv,p,a,b))
        sourceurls=' · '.join('['+rv[:8]+' 原章 L'+str(a)+'–'+str(b)+']('+url(repo,rv,p,a,b).replace('.md#','.md?plain=1#')+')' for repo,rv,p,a,b in by.values())
        body+=['<a id="manual-'+stem.replace('_','-')+'"></a>','### '+q,txt+' '+sourceurls]
    outpage(pg,'从 CUTLASS 手册找到可检验的实现决定','同一手册在多个父工程中可能有不同修订。以下问题按其真实含义共用答案；出处保留不同的原文对象。工具配置、静态布局、实现选择与实机运行分别解释。','\n\n'.join(body))
    patch('programming/cute-cpp/layout-and-pipelines.md',[('r16-manual-decisions','### 从手册选择布局、流水与调度的验证问题\n\n按真正要改变的输入，在手册原章节与可手算的对照之间核实。 [23 个版本化手册问题](manual-implementation-decisions.md)')])
    dump('r16_b2_R11_manual.tsv.gz','table physical status primary reason',out);dump('r16_b2_manual_witness.tsv.gz','r11_physical topic repo revision path blob original_headings actual_topic_mentions first last original_sha256 primary',evidence);print(len(out),len(regs))
if __name__=='__main__':main()
