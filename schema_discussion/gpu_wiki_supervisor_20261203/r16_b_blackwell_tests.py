"""Recover linked test namespaces, their complete builders, and the caller's real runtime operands."""
from r16_b_common import *
from bisect import bisect_left,bisect_right
from r16_b_gemm_fixtures import brief,clean
pg='programming/cute-cpp/blackwell-gemm-test-inputs.md'
def one():
    c=connect(); revs=roots(); rights={(r['repo'],r['path']):r['file_license'] for r in records('r15_b_release_source_positions.tsv.gz') if 'test/unit/gemm/'in r['path']};groups=defaultdict(list)
    for repo,path,bl in c.execute("select distinct repo,path,blob from items where axis like '③%' and path like 'test/unit/gemm/device/sm1%/%.cu'"):
        if not valid_license(rights.get((repo,path),'')):continue
        ls=lines(repo,bl);src='\n'.join(ls);starts=[m.start() for m in re.finditer('^',src,re.M)]
        def pos(m):return bisect_right(starts,m)
        calls={}
        for m in re.finditer(r'^TEST\(\s*(\w+)\s*,\s*functional\s*\)\s*\{\s*namespace gemm\s*=\s*(\w+);\s*EXPECT_TRUE\(\s*test::gemm::device::(TestSmall(?:Fusion)?)<gemm::Gemm>\(\s*(\d+)\s*,\s*(\d+)\s*,\s*test::gemm::device::CheckEquality::RELATIVE\s*,\s*test::gemm::device::ScalarLoc::ON_DEVICE\s*,\s*test::gemm::device::VectorScale::ENABLED\s*,\s*\{([\d, ]+)\}\s*\)\);\s*\}',src,re.M):
            if m[1]==m[2]:calls[m[1]]=(m[3],m[4],m[5],m[6],pos(m.start()),pos(m.end()-1))
        rows=list(c.execute("select i,n,e,kind,phrase from items where repo=? and blob=? and axis like '③%' and n != '' order by n",(repo,bl)));number=[x['n'] for x in rows]
        for m in re.finditer(r'^namespace (\w+)\s*\{(.+?)^\}',src,re.S|re.M):
            if m[1] not in calls:continue
            if '#' in m[2]:continue
            vals={name:clean(expr) for name,expr in re.findall(r'\b(?:using|constexpr int)\s+(\w+)\s*=\s*(.*?);',m[2],re.S)}
            wanted='LayoutA LayoutB LayoutC LayoutD ElementC ElementD kAlignmentA kAlignmentB kAlignmentC kAlignmentD ClusterShape MmaTileShape ArchTag EpilogueTile EpilogueScheduleType KernelScheduleType ElementAccumulator ElementEpilogueCompute ElementBias TileScheduler CollectiveEpilogue StageCount CollectiveMainloop GemmKernel Gemm'.split()
            if not all(n in vals for n in wanted):continue
            if 'GemmUniversalAdapter<GemmKernel>' not in vals['Gemm'] or 'CollectiveMainloop,CollectiveEpilogue,void>' not in vals['GemmKernel']:continue
            if vals['StageCount']!='cutlass::gemm::collective::StageCountAutoCarveoutEpi<CollectiveEpilogue>':continue
            if vals['kAlignmentD']!='128/cutlass::sizeof_bits<ElementD>::value' or vals['kAlignmentC']!='cute::is_same_v<ElementC,void>?kAlignmentD:128/cutlass::sizeof_bits<ElementC>::value':continue
            if not re.fullmatch(r'\d+',vals['kAlignmentA']) or not re.fullmatch(r'\d+',vals['kAlignmentB']):continue
            geos=[]
            for name in ('MmaTileShape','ClusterShape'):
                match=re.fullmatch(r'(?:cute::)?Shape<(?:cute::)?_(\d+),(?:cute::)?_(\d+),(?:cute::)?_(\d+)>',vals[name])
                if not match:break
                geos.append('×'.join(match.groups()))
            if len(geos)!=2:continue
            ep=vals['CollectiveEpilogue'];family=re.findall(r'cutlass::epilogue::fusion::(\w+)',ep);act=re.findall(r'cutlass::epilogue::thread::(\w+)',ep)
            if len(family)!=1:continue
            a,b=pos(m.start()),pos(m.end()-1);runner,alpha,beta,ks,ra,rb=calls[m[1]]
            # Keep every non-geometric declaration and actual oracle mode fixed.
            defs=tuple(sorted((k,v) for k,v in vals.items() if k not in ('MmaTileShape','ClusterShape')))
            key=(defs,runner,alpha,beta,ks)
            memb=[r for start,end in ((a,b),(ra,rb)) for r in rows[bisect_left(number,start):bisect_right(number,end)] if type(r['e']) is int and r['e']<=end and r['kind'] in ('编译期类型绑定','编译期类型门类','配置常量','测试/运行检验片段','显式特化参数','test declaration','模板选取/显式参数')]
            if memb:groups[key].append((repo,path,bl,a,b,ra,rb,m[1],tuple(geos),memb,family[0],','.join(act)))
    body=['# Blackwell GEMM 单测的输入、融合与布局','要重建测试，先从同一命名空间取 A/B 和 scale 类型、C/D 布局、mainloop 与 epilogue，再到同名 TEST 的实参核 alpha、beta、K 以及比较方式。下面各行只合并全部非几何声明及 TEST 实参一致的实例。tile 与 cluster 成对出现。','每行的 kAlignmentA/B 均以对应元素个数计。D 要求 128/sizeof_bits(D) 个元素，C 为 void 时借 D 的对齐，其余 C 自行除以其位宽。以 f16 的 D 为例是 8 个元素、16 字节。stage 自动选择会扣去具体 epilogue 占用的共享内存。GemmKernel 以 void 为最后一个模板实参，这些命名空间另声明的 TileScheduler 不能单凭声明证明已被传入。测试全为相对比较、设备标量、启用 vector scale。K 列来自实际 TestSmall 或 TestSmallFusion 的 override_problem_size_k。[测试函数签名](https://github.com/NVIDIA/cutlass/blob/'+rev+'/test/unit/gemm/device/gemm_testbed_3x.hpp#L3643-L3655) · [返回集合操作](selecting-a-collective.md#test-name) · [Wiki 入口](../../README.md#by-problem)']
    by=defaultdict(list);w=[]
    for (defs,run,alpha,beta,ks),arr in groups.items():
        v=dict(defs);repo,path,bl,a,b,ra,rb,ns,geo,memb,fam,act=arr[0];key='inputs-'+hash_text(repr((defs,run,alpha,beta,ks)))[:12];geom='；'.join(' / '.join(x) for x in sorted({q[8] for q in arr}));arch=brief(v['ArchTag'])
        pack=lambda k:brief(v.get(k,'')).replace('epilogue::','').replace('collective::','')
        dtype='/'.join(pack(k) for k in ('ElementPairA' if 'ElementPairA' in v else 'ElementA','ElementPairB' if 'ElementPairB' in v else 'ElementB','ElementC','ElementD'));layout='/'.join(pack('Layout'+k) for k in 'ABCD')
        if 'ElementSF' in v:dtype+='；输出 scale '+pack('ElementSF')+' × '+pack('SFDVectorSize')
        fusion=fam+(' / '+act if act else '')+'；acc/compute/bias '+ '/'.join(pack(k) for k in ('ElementAccumulator','ElementEpilogueCompute','ElementBias'))
        typ=' / '.join(dict.fromkeys(pack(k) for k in ('OpClassTag','OpClassMainLoop','OpClassEpilogue') if k in v))
        by[arch].append(f'| <a id="{key}"></a>{dtype} | {layout}；{v["kAlignmentA"]}/{v["kAlignmentB"]} | {typ}；{pack("KernelScheduleType")} / {pack("EpilogueScheduleType")} | {geom} | {fusion} | {run}；{alpha}/{beta}；{ks} | [模板]({url(repo,revs[repo],path,a,b)}) · [调用]({url(repo,revs[repo],path,ra,rb)}) |')
        for repo,path,bl,a,b,ra,rb,ns,geo,memb,fam,act in arr:
            for r in memb:
                # A third-party field can contain a unique fact even if it lives in a known namespace.
                wanted=r['phrase'].partition(' → ')[0].partition(' = ')[0]
                if r['kind'] in ('编译期类型绑定','编译期类型门类','配置常量') and (wanted not in dict(defs) and wanted not in ('MmaTileShape','ClusterShape')):continue
                if r['kind']=='显式特化参数':continue
                w.append((r['i'],pg+'#'+key,repo,revs[repo],path,bl,r['n'],r['e'],a,b,ra,rb,ns,' / '.join(geo),run,alpha,beta,ks,hash_text(repr(defs))))
    for arch,ls in sorted(by.items()):body+=[f'## {arch}','<details>\n<summary>按 A/B/C/D 与两条 schedule 查看对应的成组 tile 和输入</summary>\n','| A/B/C/D 类型 | A/B/C/D 布局；A/B 对齐 | 操作类；mainloop / epilogue | MMA tile / cluster | 融合与计算类型 | 驱动；alpha/beta；K | 定版原件 |\n|---|---|---|---|---|---|---|\n'+'\n'.join(sorted(ls)),'</details>']
    (W/pg).write_text('\n\n'.join(body)+'\n');dump('r16_b_blackwell_cases.tsv.gz','member primary repo revision path blob line end definition_start definition_end call_start call_end actual_namespace tile_and_cluster driver alpha beta K_values nongeometry_fingerprint',w)
    append('programming/cute-cpp/selecting-a-collective.md','blackwell-test-window','测试中的 K 是从名字还是实际调用得到','先从该命名空间取输入和 epilogue，再核同名 TEST 传给 TestSmall 的最后一个 K 列表。C 为 void 的实例还要确认 beta 是否为零。[按融合和输入重建真实 Blackwell 测试](blackwell-gemm-test-inputs.md)')
    print('witness groups',len(groups),'members',len(w),'bytes',(W/pg).stat().st_size)
if __name__=='__main__':one()
