from pathlib import Path
import re,tarfile,csv,io,collections
from opt09_b_trace_sources import H,D,W,P
C=H/'atrex-kernel-agent/reference-projects/cutlass'
base=Path('programming/cute-cpp')
tables={}
def slim(s):
    return re.sub(r'\s*([<>,])\s*',r'\1',' '.join(re.sub(r'//[^\n]*',' ',s).split())).strip()
def read(path):return (C/path).read_text()
def ref(path,s,offset):return path+':'+str(s.count('\n',0,offset)+1)
def structs(path,matcher):
    s=read(path)
    for m in re.finditer(r'^struct\s+('+matcher+r')\s*\{',s,re.M):
        tail=s[m.end():];stop=re.search(r'^\};',tail,re.M);assert stop
        body=tail[:stop.start()]
        fields={x[1]:slim(x[2]) for x in re.finditer(r'^  using\s+(\w+)\s*=\s*([^;]+);',body,re.M)}
        yield slim(m[1]),fields,ref(path,s,m.start()),body
def grab(path,regex):
    s=read(path);m=re.search(regex,s,re.M);assert m,(path,regex);return slim(m[1]),ref(path,s,m.start())
def table(n,head,title,description):
    rows=[];tables[n]=(head.split(),rows,title,description);return rows
def addfields(rows,path,matcher,wanted,predicate=lambda *args:True):
    for name,vals,loc,body in structs(path,matcher):
        if predicate(name,vals):
            for k in wanted:
                if k in vals:rows.append([name,k,vals[k],loc])
cpp='include/cute/atom/'
m80=cpp+'mma_traits_sm80.hpp';m90=cpp+'mma_traits_sm90_gmma.hpp';m100=cpp+'mma_traits_sm100.hpp';cp100=cpp+'copy_traits_sm100.hpp'
a100='include/cute/arch/mma_sm100_umma.hpp'
target='include/cutlass/'
addr='cutlass::layout::'
r=table(2,'consumer operation_offset offset_units source_at_e8ecfad7','矩阵主序与 GMMA 描述符如何解释坐标','按二维主序的元素地址、GMMA 的线程共享映射检索。')
for name,line in [('RowMajor',109),('ColumnMajor',202)]:
    path=target+'layout/matrix.h';v=read(path).splitlines()[line-1].strip();assert v.startswith('return ')
    r.append([addr+name+'::operator()(MatrixCoord)',v[7:-1],'元素，stride_[0] 为 leading dimension',path+':'+str(line)])
v,loc=grab(m90,r'using ABLayout\s*=\s*([^;]+)');r.append(['cute::SM90::GMMA::ABLayout<M,K>',v,'逻辑元素；128 个线程映到相同的 M×K 描述符坐标',loc])
r=table(3,'thread_map input_shape_threads_access per_thread_iterations meaning source_at_e8ecfad7','Stripmined copy 的每线程迭代数','给定连续/跨距维、线程数和每次访问元素数，计算每线程要访问几个向量。')
path=target+'transform/pitch_linear_thread_map.h';v,loc=grab(path,r'struct (PitchLinearStripminedThreadMap)\s*\{'); assert 'using Iterations = typename platform::conditional<' in read(path)
for shape,threads,access,val in [((128,16),32,4,(1,16)),((128,16),64,4,(1,8)),((256,16),32,4,(2,16))]:
    r.append(['cutlass::transform::'+v,f'PitchLinearShape<{shape[0]},{shape[1]}>, {threads}, {access}',f'PitchLinearShape<{val[0]},{val[1]}>','向量迭代数；每次访问 '+str(access)+' 个元素',loc])
r=table(4,'atom register_operand cxx_type source_at_e8ecfad7','具名 MMA 的操作数槽位','每一行对应一个 atom 的 A、B、C 或 D 寄存器声明。uint64_t 是一个操作数槽；换算到 32 位寄存器字时计两个。')
for path,pattern,cond in [('include/cute/arch/mma_sm90.hpp',r'SM90_\w+',lambda n,v:True),('include/cute/arch/mma_sm80.hpp',r'SM80_\w+',lambda n,v:n.startswith('SM80_16x8x16_F16')), (a100,r'SM10[03]_\w+',lambda n,v:n in ['SM100_MMA_TF32_SS','SM100_MMA_TF32_TS','SM100_MMA_MXF4_SS','SM100_MMA_MXF4_2x1SM_SS','SM103_MXF4_ULTRA_SS_VS','SM103_MXF4_ULTRA_2x1SM_SS_VS'])]:
    addfields(r,path,pattern,['ARegisters','BRegisters','CRegisters','DRegisters','SFARegisters','SFBRegisters'],cond)
r=table(5,'operand_view shape_stride_or_descriptor domain source_at_e8ecfad7','SM90 GMMA 的两类 A 操作数映射','SS 共享描述符在 128 个线程上广播，RS 的 A 分片在寄存器中按 lane 与每线程元素索引展开。')
for m in re.finditer(r'^using (ALayout_64x\d+|ABLayout)\s*=\s*([^;]+);',read(m90),re.M):
    r.append(['cute::SM90::GMMA::'+m[1],slim(m[2]),'共享描述符 (M,K)' if m[1]=='ABLayout' else '寄存器 A 的 (thread,value) → (M,K)',ref(m90,read(m90),m.start())])
r=table(6,'mma_traits member declared_type source_at_e8ecfad7','Blackwell 的 scale atom 取哪个 M、N 和 VS','根据完整 MMA_Traits 名区分 SM100 和 SM103、1/2 CTA；MMA_ScaleFactor 是 scale 的内部 MMA 类型，SM103 的外层仍是 ULTRA。')
matcher=r'MMA_Traits<[^;{}]+?>'
addfields(r,m100,matcher,['Shape_MNK','ThrID','MMA_ScaleFactor','FrgTypeSFA','FrgTypeSFB'],lambda n,v:'MMA_ScaleFactor' in v)
r=table(8,'mainloop pipeline_field stages_or_formula source_at_e8ecfad7','例 77 的 Q/K/V 各占多少流水级','普通前向、MLA 与生成 kernel 的 K/V 级数依赖不同输入。先按 mainloop 类匹配，再把元素字节数或 tile 的 N 代入。')
for f in sorted((C/'examples/77_blackwell_fmha/collective').glob('*.hpp')):
    s=f.read_text()
    for m in re.finditer(r'^  static constexpr int (StageCount(?:KV|Q|V|K)) = ([^;]+);',s,re.M):
        owner=re.findall(r'^struct (\w+)',s[:m.start()],re.M)[-1];r.append([owner,m[1],slim(m[2]),ref(str(f.relative_to(C)),s,m.start())])
r=table(9,'store_atom paired_load_atom store_src_from_load_dst store_dst_from_load_src ref_layout_definition load_ref_member source_store_at_e8ecfad7 source_load_at_e8ecfad7','TMEM 的 STORE 从哪个 LOAD 取得参考布局','用 STORE 或 LOAD 的全名检索。表中两个展开式分别是寄存器侧与 TMEM 侧的 (thread,bit) 布局，按位计；_16b 变体还需用各自的 ValID 解释打包。')
pairs={n[12:-1]:(v,loc) for n,v,loc,b in structs(cp100,r'Copy_Traits<SM100_TMEM_(?:STORE|LOAD)_\w+>')}
for atom,(v,loc) in pairs.items():
    if '_STORE_' not in atom:continue
    load=atom.replace('_STORE_','_LOAD_');l,ll=pairs[load]
    for k,refk in [('SrcLayout','DstLayout'),('DstLayout','SrcLayout'),('RefLayout','RefLayout')]:assert v[k]==f'typename Copy_Traits<{load}>::{refk}'
    r.append([atom,load,l['DstLayout'],l['SrcLayout'],f'Copy_Traits<{load}>::RefLayout',l['RefLayout'],loc,ll])
assert len(r)==74 and all(z[5]=='SrcLayout' for z in r)
r=table(10,'sm80_default_mma_core smem_operand layout source_at_e8ecfad7','SM80 的 double A/B 主序怎样决定 shared layout','对同为 TensorOp 的 FP64 kernel，用 A 与 B 两个输入主序匹配完整 DefaultMmaCore 特化，再读两个 shared 布局。')
addfields(r,target+'gemm/threadblock/default_mma_core_sm80.h',r'DefaultMmaCore<[^;{}]+?>',['SmemLayoutA','SmemLayoutB'],lambda n,v:'double' in n and 'typename Base' not in v.get('SmemLayoutA','') and 'MmaComplexCore' not in v.get('SmemLayoutA',''))
r=table(11,'predicated_tile_iterator_test shape_arg1 count_arg2 threads_arg3 elements_per_access_arg4 element_bits_arg5 source_at_e8ecfad7','OutputTileOptimalThreadMap 的 shape、count 与访问参数','Shape_ 与 Count_ 分别描述 tile 形状和重复次数。随后三个模板位置为线程数、每线程一次访问的元素数、元素位数。')
path='test/unit/epilogue/threadblock/predicated_tile_iterator.cu';s=read(path)
for m in re.finditer(r'using ThreadMap = cutlass::epilogue::threadblock::OutputTileOptimalThreadMap\s*<\s*(?:cutlass::)?epilogue::threadblock::(OutputTileShape<[^>]+>),\s*(?:cutlass::)?epilogue::threadblock::(OutputTileShape<[^>]+>),\s*(\w+),\s*(\w+),\s*([^;]+?)\s*>;',s):
    pre=s[:m.start()];t=re.findall(r'TEST\(PredicatedTileIterator, (\w+)\)',pre)[-1];pre=pre[pre.rindex('TEST('):];element=re.search(r'using Element\s*=\s*([^;]+)',pre)[1]
    thr=re.search(r'kThreads\s*=\s*([^;]+)',pre)[1];ele=re.search(r'kElementsPerAccess\s*=\s*([^;]+)',pre)[1]
    r.append([t,slim(m[1]),slim(m[2]),slim(thr),slim(ele).replace('sizeof_bits<Element>','sizeof_bits<'+element+'>'),slim(m[5]).replace('sizeof_bits<Element>','sizeof_bits<'+element+'>'),ref(path,s,m.start())])
assert len(r)>=8
r=table(12,'default_gemm_configuration threadblock_mnk warp_mnk instruction_mnk source_at_e8ecfad7','DefaultGemmConfiguration 的三级 tile','按算子类、架构和 A/B/C/累加元素的完整参数匹配特化。相同 Sm80 和 int32 累加对应多个指令形状，需要继续区分有符号、无符号和输入位宽。')
for n,v,loc,b in structs(target+'gemm/device/default_gemm_configuration.h',r'DefaultGemmConfiguration<[^;{}]+?>'):
    if all(k in v for k in ('ThreadblockShape','WarpShape','InstructionShape')):r.append([n,v['ThreadblockShape'],v['WarpShape'],v['InstructionShape'],loc])
r=table(14,'sparse_mma_traits member type_or_formula source_at_e8ecfad7','稀疏 MMA 如何解释元数据和 scale','同名 A 与 E 分属稀疏值和索引元数据。按完整 sparse atom 查 ValTypeA、ValTypeE、FrgTypeE 与 scale 类型，1/2 CTA 的操作数分片各有自己的定义。')
addfields(r,m100,matcher,['ValTypeA','ValTypeB','ValTypeC','ValTypeE','FrgTypeE','MMA_ScaleFactor'],lambda n,v:'SPARSE' in n)
r=table(17,'synclog_event header_id record_length_u32 emit source_at_e8ecfad7','如何按记录头解码 CUTLASS 同步日志','启用 CUTLASS_ENABLE_SYNCLOG 后，header 选择事件类型，length 按 uint32_t 字而非字节计。warpgroup_wait 比 arrive 多一个记录字。')
path=target+'arch/synclog.hpp';s=read(path)
for k in ['syncthreads','syncwarp','fence_view_async_shared','warpgroup_arrive','warpgroup_commit_batch','warpgroup_wait']:
    a,l=grab(path,'synclog_header_'+k+' = ([^;]+);');b,_=grab(path,'synclog_length_'+k+' = ([^;]+);');prefix,_=grab(path,'synclog_length_prefix = ([^;]+);')
    assert (v:='synclog_emit_'+k) in s
    r.append([k,a,b+'（prefix='+prefix+'）',v,l])
r=table(18,'example77_consumer warp_role_field value source_at_e8ecfad7','例 77 的 warp 分工如何计数','按 forward generation schedule 或 backward kernel 查各角色的 warp 数与总数。等待方的到达计数须按该 pipeline 的生产/消费角色换算成线程数。')
for path,pattern,owner in [('kernel/sm100_fmha_gen_kernel_warpspecialized.hpp','NumWarps[A-Za-z]*','Sm100FmhaGenKernelWarpspecializedSchedule'),('kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp','kNum(?:Compute|Reduce|Load)?Warps','Sm100FmhaBwdKernelTmaWarpSpecialized')]:
    path='examples/77_blackwell_fmha/'+path;s=read(path);region=s[s.index('struct '+owner):];region=region.split('\n};',1)[0]
    for m in re.finditer(r'^  static (?:const|constexpr) int ('+pattern+r') = ([^;]+);',region,re.M):r.append([owner,m[1],slim(m[2]),ref(path,s,s.index(region)+m.start())])
r=table(20,'consumer member_or_template_position type_or_expression source_at_e8ecfad7','怎样从具名 atom 或 builder 读出 A/B 的布局','按完整 SM80 atom 查 Shape_MNK、ThrID 与 A/B/C 布局。SM100 的 1/2 CTA、SM103 ULTRA 与 Hopper 例 67/68 的 mainloop 模板位置另列。')
addfields(r,m80,matcher,['Shape_MNK','ThrID','ALayout','BLayout','CLayout','ValTypeA','ValTypeB','ValTypeC','ValTypeD'],lambda n,v:'ALayout' in v)
addfields(r,m100,matcher,['ALayout','BLayout','CLayout'],lambda n,v:'MMA_ScaleFactor' in v or n.startswith(('MMA_Traits<SM100_MMA_TF32_SS<','MMA_Traits<SM100_MMA_F16BF16_SS<')))
for example in (67,68):
    f=next((C/'examples').glob(str(example)+'*/*blockwise_scaling.cu'));s=f.read_text();m=re.search(r'using (CollectiveMainloopWith\w+) = typename cutlass::gemm::collective::CollectiveBuilder<\s*ArchTag, OperatorClass,\s*ElementA, (cute::tuple<[^>]+>), AlignmentA,\s*ElementB, (cute::tuple<[^>]+>), AlignmentB,',s);assert m
    for n,ans in [(4,m[2]),(7,m[3])]:r.append([f'CUTLASS Hopper 例 {example} '+m[1]+'::CollectiveBuilder',f'第 {n} 实参（'+('A' if n==4 else 'B')+' 的 layout 位置）',slim(ans),ref(str(f.relative_to(C)),s,m.start())])
extra={9:'例如 16dp128b1x 的 LOAD 源为 `Layout<Shape<_32,_2048>,Stride<_0,_1>>`，目的为 `Layout<Shape<Shape<_4,_8>,Shape<_32,_2>>,Stride<Stride<_32,_128>,Stride<_1,_1024>>>`，其 RefLayout 取 SrcLayout。反向 STORE 交换这两个布局，RefLayout 引用配对 LOAD 的 RefLayout。74 对均核得这种关系。LOAD_STAT 两个专用读形态没有这张表中的配对 STORE，另一个拷贝族 SM100_UTCCP_128dp256bit_1cta 以 DstLayout 为参考。',11:'用 simt_128x128x8_32x64x1 检验：Shape_ 为 OutputTileShape<128,1,4,4,1>，Count_ 为 OutputTileShape<1,4,2,1,8>，256 线程，int 的 32 位访问一次取 1 个元素。',20:'在例 67 的 SM90 CollectiveMainloopWithBlockWiseScaling，第四、七个实参依次是 cute::tuple<LayoutA,LayoutSFA> 和 cute::tuple<LayoutB,LayoutSFB>。例 68 的分组 CollectiveMainloopWithGroupWiseScaling 在同一位置给出指针 tuple，每组可以有自己的 A/SFA 与 B/SFB 布局。SM80_16x8x16_F16F16F16F16_TN 则以 32 个线程消费 16×8×16，A 每 lane 8 个 half，B、C 每 lane 4 个。'}
with tarfile.open(D/'opt09_b_before.tar.gz') as archive, (D/'opt09_b_type_coverage.tsv').open('w') as f:
    audit=csv.writer(f,delimiter='\t',lineterminator='\n');audit.writerow('old_table old_line projected_field projected_value old_key disposition new_section'.split())
    for n,(head,rows,title,description) in tables.items():
        assert rows and all(len(z)==len(head) for z in rows),n
        assert len({tuple(z[:-1]) for z in rows})==len(rows),n
        stem=f'E600{n:02}';name=stem+'-type-selections.tsv';rel=base/name
        old=list(csv.reader(io.StringIO(archive.extractfile('./'+str(rel)).read().decode()),delimiter='\t'))
        for i,(field,val,key) in enumerate(old[1:],2):
            disposition='具名 STORE/LOAD 逐对还原' if n==9 else '撤去旧三列；同名字段按新表的具名定义重新核对' if any(field in z[1:3] for z in rows) else '撤去跨实现或缺主体的投影；此处改用本节具名用例'
            audit.writerow([name,i,field,val,key,disposition,title])
        for root in (W,P):
            with (root/rel).open('w') as out:
                w=csv.writer(out,delimiter='\t',lineterminator='\n');w.writerow(head);w.writerows(rows)
            p=next((root/base).glob(stem+'-*.md'));s=p.read_text()
            if n!=2:
                a=s.index('<a id="type-selections"></a>');b=s.index('\n## 相关条目',a)
                txt='<a id="type-selections"></a>\n\n## '+title+'\n\n'+description+(' '+extra[n] if n in extra else '')+' [查看完整定义与用例（CUTLASS e8ecfad7）]('+name+')\n'
                p.write_text(s[:a]+txt+s[b:])
            p=root/base/'README.md';ls=p.read_text().splitlines();found=[i for i,l in enumerate(ls) if '('+name+')' in l];assert len(found)==1
            ls[found[0]]=f'| [{stem} 表 · {title}]({name}) | {len(rows)} 行。{description} |';p.write_text('\n'.join(ls)+'\n')
        print(n,len(old)-1,'->',len(rows))
