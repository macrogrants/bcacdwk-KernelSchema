from r16_a2_core import *
C='programming/cuda-cpp/kernel-optimization.md';DSl='programming/cute-dsl/layout-and-pipelines.md';CC='programming/cute-cpp/selecting-a-collective.md';V='programming/cuda-cpp/vector-copy-tail.md';T='programming/ptx/historical-techniques.md';P='profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-capture-and-replay.md'
def run():
    raw=list(rows('r16_scope_arbiter_old_101.tsv'));assert len(raw)==101;known={}
    def claim(i,pg,key,question,answer,a=6,b=7):
        r=raw[i-1];p=r['path'];n=int(r['physical_line']);bid,ss=original('@old',OLD,p);lo=max(1,n-a);hi=min(len(ss),n+b)
        url=ref('@old',OLD,p,lo,hi);adr=wiki_section(pg,key,question,answer+' [旧章原位置]('+url+')');known[i]=(READ,adr,question)
    claim(1,'hardware/amd/MI308X_hardware_datasheet.md','legacy-mfma-stage-placement','MI308X 旧 GEMM 笔记的 204.7 TFLOP/s 是哪一项比较？','旧文把起始方案具名为 MI308X、BF16、256×256×64 GEMM。其后按 MFMA 与 LDS 搬运的 stage 安排依次比较；末窗报告 204.7 TFLOP/s、较上一步 +5.8%，同文的 202 是另一实现。缺样本、计时器、驱动、时钟及完整运行记录，引用时只保留作者原窗。',100,10)
    claim(4,'hardware/amd/MI300X_hardware_datasheet.md','rocprof-isa-window','同一条 MI300X 指令的 HIT 与 STALL 是什么来源？','固定旧报告标 ROCm 7.0.1、MI300X/gfx942、rocprofv3 1.0.0。作者的 chunk_gated_delta_rule_fwd_kernel_h_blockdim64 摘录在代码行 280 的 buffer_load_dwordx4 有 hit=2352、stall=507076，代码行 290 的 dwordx2 为 2352/440816，行 275 的 dwordx4 为 2352/373356。它们是原 trace 导出的两列，实际卡与生产版本来自章首；不能从源码位置标签换算 ns，或独自判定缺少哪条预取。原二进制 trace/decoder 可用性另核。',9,10)
    claim(9,'hardware/amd/MI355X_hardware_datasheet.md','gfx950-xor-column','CDNA4 教程中的行相关 XOR 如何还原列号？','对同一 row，pair=(row>>1)&7、perm=pair XOR (((pair>>1) XOR (pair>>2))&1)，mask=perm<<4。设 row=2，则 mask=16，col=48 映射为 32；对该 row 再异或一次 16 即恢复 48。16×128 tile 的这个换址公式可复算；要断言无冲突仍需 wave 内地址、指令宽度及实际 bank 组织。',10,1)
    claim(18,'hardware/amd/MI300X_hardware_datasheet.md','backend-weight-layout','切换 CK 与 ASM GEMM 后权重应按哪个布局准备？','AMD 旧说明分别给 ASM 的 32×16 重排块、Flat GEMM/CK 的 [N/128,K×128] 表示。两者都写作量化权重时也要核后端、原始 N/K 整除和消费者读址。这里保留的是旧库调用的候选表示，精确版本和兼容性取实际固定实现。',5,7)
    claim(20,'hardware/amd/MI300X_hardware_datasheet.md','cdna3-fp8-tile','读到 CDNA3 的 32×32×16 FP8 示例，哪些数指 tile？','旧章标签 32×32×16 指 M/N/K 的矩阵指令几何；示例依赖 HIP FP8 类型与 CDNA3 MFMA 的 lane 分布。它不表示线程块维数、一次内存事务宽度或实测 FLOP/s。要与另一个精度比较需另核累加类型和每 wave 的操作次数。',1,13)
    claim(21,'hardware/amd/MI300X_hardware_datasheet.md','ck-distribution-levels','CK 编码中的 4、2、8、4 分别由谁遍历？','旧 CK 笔记将 sequence<4,2,8,4> 解为每线程重复 4、每块 2 个 warp、每 warp 8 个参与线程及最内侧 4 个元素。乘积只给该轴的组合覆盖；完整坐标还要看另一维的分解和 P/RH 映射，不能把 4×2×8×4 当线程数。',10,2)
    claim(32,'hardware/amd/MI300X_hardware_datasheet.md','rocprof-buffer-defaults','rocprof 旧文的 1 GB 和 64 KB 能否当作 GPU 容量？','这两个数在 rocprofv3 的 Perfetto Integration 段，紧跟 --sys-trace -f pftrace、--perfetto-buffer-size 2097152 和 --perfetto-buffer-fill-policy ring_buffer 的示例。旧说明称 Perfetto trace buffer 默认 1 GB、此采集器的共享缓冲默认 64 KB，而 system backend 另需 traced daemon。按实际 rocprofv3 版核对默认参数；不能并入卡上 HBM 总量或每个工作组可用 LDS。',13,3)
    claim(35,CC,'legacy-mxf8-dynamic-format','混合低精度 GEMM 如何区分构建分支和运行格式？','SM100 旧示意在 kernel 参数中传 UMMA::MXF8F6F4Format，并在发射前选择相应描述符字段。相同 CTA tile 不能证明运行的格式相同，输入类型、scale 的打包和每个操作数的 descriptor 均需配对。',4,10)
    claim(38,T,'legacy-recast-fragment','half/bfloat16 的数值和 MMA/ldmatrix 的寄存器形参何时不同？','旧 CuTe DSL 内联 PTX 示例用 recast_ptr 重新解释已排好的片段，以 32-bit 寄存器携带打包的 half/bfloat16。这一步改变寄存器视图；把一个数直接做浮点转整数会改变位模式。使用具体指令的输入寄存器组、对齐和 lane 分布核对实际形状。',10,3)
    claim(39,T,'dsl-asm-coverage','什么时候需要检查内联 PTX 替代路径？','旧运行以 activemask、atom.add.noftz.f16、atom.global.add.v4.f32、tanh.approx.f32 等为例说明当时使用内联 asm 的范围。它们分属活动掩码、原子语义和近似运算；先核当前 NVVM/DSL 的对应操作所保留的类型、舍入或作用域，再按目标架构试编。',4,5)
    claim(41,DSl,'legacy-prefetch-loop','旧 CuTe DSL 自动预取循环对控制流有哪些条件？','旧文把自动生成预取/主循环列为当时 SM90+ 的实验能力，示意按 i % total_stages 选循环槽。文中还限制动态路径中 break、continue、return 和异常，并说明动态体内定义的值不能直接逃逸。该条件属于当时的编译前端；切换版本要分别构造合法循环和含早退的反例。',9,7)
    claim(43,CC,'collective-k-role','CollectiveMma 的 K 循环和 epilogue 各消费什么？','原说明把从 global 装 A/B tile 到 shared、沿 K 做 MMA 归给 mainloop，并由 DispatchPolicy 的 tag 选择不同实现。写回、缩放与激活属于 epilogue；换 mainloop 调度标记后，仍要独立验证对应 epilogue 共享内存和输出类型。',5,5)
    claim(47,CC,'tiler-per-mode','相同的 Shape 何时可当逐模 tiler？','旧 CuTe 说明区分 Layout、逐模 Tiler tuple 及被当作 stride-1 布局的 Shape。可组合的每一模需单独匹配目标布局；相同元素总数并不说明分块后内外坐标相同。',5,2)
    claim(50,CC,'visitor-computefn-arity','Visitor 的 ComputeFn 需要几路输入？','按旧 CUTLASS 说明，ComputeFn 可用 unary、binary 或多输入函数模板。ReLU 的一个值、multiplies/plus 的两路值应与 visitor 子节点的输出类型、数量及转换策略匹配。辅助输出和主输出从同一中间节点分叉时还需各自的 store 路径。',7,3)
    claim(55,CC,'umma-format-field','运行时改变 UMMA format 是否会自动改变 scale 布局？','旧示例把类型选择放进 UMMA descriptor 的 format 字段；各输入的 scale 和 scale-vector size 仍按所选 MMA 的约束准备。修改 format 位不会重排显存、补齐对齐，也不证明该目标已发射相应 SASS。',8,8)
    claim(61,DSl,'quack-config-candidates','QuACK 的 GEMM 调优候选怎样按 SM 分解？','旧章将 SM90 与 SM100 的候选分别由 _get_sm90_configs 和 _get_sm100_configs 生成。候选实体至少含 tile_m/n、cluster_m/n 和 swap_ab；同一 tile 但不同 cluster 或 A/B 交换是独立配置。枚举到一格仅能说明候选存在，最终选择需同架构、输入、合法性与计时。',7,5)
    claim(68,'hardware/nvidia/H100_hardware_datasheet.md','inflight-bandwidth-estimate','带宽目标应怎样换算成每 SM 未完成字节数？','用目标字节/秒乘加载延迟秒可得全卡需在途字节，再除实际参与的 SM 数；例如 3 TB/s、500 ns、132 个等效 SM，得到约 11.4 kB/SM。旧文的约 90% 峰值估计另给 H100 32 KB/SM、H200/B200 64 KB/SM，缺该表每项的独立实测条件，应用时按实测延迟、有效带宽和活跃 SM 重算。',6,9)
    claim(87,C,'warp-role-reg-budget','每线程平均寄存器预算能否直接给每个 warpgroup？','旧 384 threads/CTA、1 CTA/SM、65,536 个 32-bit 寄存器的纸面例子，平均预算是 65,536/384≈170.67 个/线程。按 producer 与 consumer 的真实线程数分别乘其寄存器数并求和，再核分配粒度、动态增减许可和实际占用；平均数不能直接指定所有角色。',4,11)
    claim(90,V,'static-swizzle-map','编译期选 swizzle 时，写入和读取需要共享什么？','用模板或 constexpr 决定同一布局的置换参数可省运行时参数计算。先验证写入和读取地址在同一映射上的互逆/对应关系，之后核元素宽度和不同 lane 的 bank；单独改其中一边会改变所读的逻辑元素。',8,3)
    claim(92,DSl,'hopper-stage-scratch','H100 的相同 tile 可以驻留几个 stage？','旧 FP16、tile 128×256×64 的例子把自述每 stage 48.1 KB 与 227 KB 配额相比，3、4、5 stages 分别约 144.3、192.4、240.5 KB。仅按这个预算前两项能容下 1 个 CTA，第五层已经超额；重算真实 kernel 时还要加入 barrier、padding、epilogue 与动态 shared。',9,8)
    for i,adr,why in [(33,'programming/cuda-cpp/kernel-optimization.md#source-h-merged-fence-measure','二手测量与可算地址已分开'),(46,CC+'#r16-conv-shape','真实三种方向，卷积类型与指针角色'),(51,CC+'#visitor-shared-expression','共用 Z、主输出及独立辅助输出'),(67,'programming/cute-dsl/operator-entry-points.md#source-q-topk-lowbits','联合复核低位索引与边界，不从源码名推断正确性')]:
        if i==51:
            q=next(x for x in rows('r16_scope_max2_fact_positions.tsv.gz') if False) if False else None
            for p in (W/'programming').rglob('*.md'):
                for ai in re.findall(r'<a id="([^"]+)"',p.read_text()):
                    if ai=='shared-epilogue-value':adr=p.relative_to(W).as_posix()+'#'+ai
            if ('id="'+adr.split('#')[1]+'"') not in (W/adr.split('#')[0]).read_text():
                claim(i,CC,'activation-aux-z','怎样同时输出 Z 和 activation(Z)？','旧 SM90 epilogue 示例先产生公共中间值 Z，让 Aux store 读取 Z、主输出 D 的 store 读取 activation(Z)。两条支路分属不同输出，不可用激活后的 D 回填 Aux。',5,3);continue
        known[i]=(READ,adr,why)
    excluded={5:'旧 FlyDSL V14 后端烘焙与变异缓存；原行标题损坏。',6:'旧 FlyDSL 后端补丁的返回字符串及代码围栏混杂，原前端不在编程范围。',7:'FlyDSL 的六个迭代实参数示例的连接文本；无独立设备或工具读数。',8:'FlyDSL 特定 mutable 输入重用与 results_=[] 问题，无独立 CUDA/NCU 事实。',14:'Triton 代码的 .wt/.cv/.cg 策略，原作者未给独立测法/原测。',24:'CK Tile 如何用 AMD 的变换走 GEMM 管线；此处没有新的 AMD 卡参数或工具读数。',29:'@flyc.jit/KernelLauncher 是 FlyDSL 的调用合同。',65:'旧行被错误的网页标签打断。无法用它证明每 SM 速率或得益；相邻循环只显示对相邻 f32 对的调用。',94:'二手系统案例的 7× QPS 无设备、流量定义、样本或归因事件，未取得该读数的原始测窗和独立权源。',99:'Gluon 的 BlockedLayout 中 spt/tpw/wpc 的枚举方法。按 R2 不作为准入编程前端，硬件与工具轴另看。'}
    carry=[]
    for i,r in enumerate(raw,1):
        p=r['path'];n=int(r['physical_line']);b,ls=original('@old',OLD,p);l=ls[n-1];tail=re.sub(r'^\s*(?:`{3,}|~{3,})','',l).strip();assert digest(l)==r['source_sha256'] and digest(tail)==r['tail_sha256']
        if i in known:st,primary,why=known[i]
        elif i in excluded:st,primary,why=OUT,'',excluded[i]
        else:
            st,primary=ROLE,''
            if tail.startswith('#'):
                why='同物理行是下一节的标题，提供给随后范围的主题/适用条件：'+tail.lstrip('# ').strip()+'；独立数据、示意码与技术量仍按该节的原物理区间核证。'
            elif tail.startswith('|'):
                why='下表列头，已逐列保留：'+tail+'；数据与约束在其下一原区间。'
            elif i==58:why='Runtime 引出下一行的 gemm.run(..., launch_with_pdl=true)；调用谓词由正式 PDL 主问承担。';primary='programming/cute-dsl/copy-and-completion.md#r16-dsl-norm'
            else:why='原行是后续例子/诊断的引导标签：'+tail+'；保持前后原区间及其语义，不独立计测量。'
        carry.append((i,p,b,n,r['source_sha256'],r['tail_sha256'],r['previous_r13'],r['next_r13'],st,primary,why))
    save('r16_a2_mixed_101.tsv','index path blob line source_sha256 tail_sha256 previous_r13 next_r13 status primary reason',carry)
if __name__=='__main__':run()
