from opt09_b_trace_sources import W,P,D
import csv
sections={
1:('SM103 scale 布局由哪个配置生成','CUTLASS e8ecfad7 的 SM103 block-scaled mainloop builder 用 `detail::Sm103BlockScaledConfig<SFVectorSize>` 确定 scale 分组。例 89 在为 SFA/SFB 分配空间前，分别调用 `tile_atom_to_shape_SFA(problem_shape)` 与 `tile_atom_to_shape_SFB(problem_shape)`，把同一问题的 M/K/L 与 N/K/L 映到各自的物理布局。'),
7:('K 粒度取自 SFA 还是 SFB','CUTLASS e8ecfad7 的 SM100 blockwise builder 在 `sm100_make_simt_gmem_tiled_copy_SFA` 中用 size<0,0>(LayoutSFA{}) 读 M 粒度、size<1,0>(LayoutSFA{}) 读 K 粒度。构造 B 的对应 copy 时从 LayoutSFB 的 mode 0、1 取 N、K 粒度。按 CtaShape 的 K 除以对应粒度得到该侧每 tile 的 scale 块数。'),
15:('SM50 的复数 dgrad 单测怎样选元素类型','CUTLASS e8ecfad7 的 SM50 Device Conv2d Dgrad Analytic 与 Optimized 两个 cf32 NHWC SIMT 用例，把 A、B、C、累加器及 epilogue 计算型均显式选作 cutlass::complex<float>。它们在同一类型工况下切换 iterator 算法，故比较输出时需同时核复数实部和虚部。'),
21:('例 75 的 epilogue tile 位于哪个模板位置','CUTLASS e8ecfad7 例 75 的 grouped block-scaled GEMM 给 epilogue CollectiveBuilder 的开头五项依次为 ArchTag、OperatorClass、MMA1SMConfig 或 MMA2SMConfig 的 MmaTileShape、ClusterShape、`Shape<_128,_64>`。第五项指定 epilogue tile。末端 schedule 随 1SM/2SM 选 PtrArrayTmaWarpSpecialized1Sm/2Sm，C 与 D 的 layout 均以指针形式传入。')
}
for root in [W,P]:
    for n,(title,body) in sections.items():
        p=next((root/'programming/cute-cpp').glob(f'E600{n:02}-*.md'));s=p.read_text();a=s.index('<a id="type-selections"></a>');b=s.index('\n## 相关条目',a)
        p.write_text(s[:a]+'<a id="type-selections"></a>\n\n## '+title+'\n\n'+body+'\n'+s[b:])
    selected=0
    for r in csv.DictReader((D/'opt09_a_link_repairs.tsv').open(),delimiter='\t'):
        if r['article'].split('/')[-1][:6] not in ('E60003','E60012','E60013','E60014','E70010'):continue
        p=root/r['article'];s=p.read_text();old=r['before'];new=r['after']
        if new not in s:
            assert s.count(old)==1,(p,old);p.write_text(s.replace(old,new))
        selected+=1
    assert selected==9
