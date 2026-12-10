"""Record operational CuTe calls from full expressions, preserving concrete guards, typed inputs and discrete alternatives."""
import ast,sqlite3,re,html
from r16_a2_core import *
from r16_a2_db import DB
from r16_a2_sdk import inventory,R,SDK
from r16_a2_dsl_primitives import families
def codes(s):return '<code>'+html.escape(s).replace('|','&#124;')+'</code>'
def meaningful(symbol):
    s=symbol.rsplit('.',1)[-1]
    if s in families:return ('layout',families[s][2])
    rules=[
      ('layout',r'^slice_$|^get_slice$','slice_ 按所给坐标固定已索引的 mode，None 保留自由轴；get_slice 把 tiled copy/MMA 的线程或逻辑 slice 绑定到给定索引。它们不发起内存事务，消费时仍需核分片的地址和边界。'),
      ('pipeline',r'^make_pipeline_state$|^CooperativeGroup$|^NamedBarrier$|^create$|^producer_acquire$|^consumer_wait$|^producer_commit$|^consumer_release$','创建 pipeline 状态时按 producer/consumer 和 stage 数确定初始 phase/index。CooperativeGroup 的角色/人数决定记账单位；NamedBarrier 要求参与者与 barrier id 匹配。producer acquire/commit 与 consumer wait/release 传递的是对应 slot 的读写权，交换这两个角色不能凭同一整数 index 判断安全。'),
      ('mma',r'^CtaGroup$|^Repetition$|^OperandMajorMode$','构造枚举或重复数供后续 atom/描述符使用。CTA group 参数、操作数 major 和每次重复次数分别属于参与、布局和传输形状，不等于实际 CTA 运行数量或吞吐。'),
      ('layout',r'^fast_divmod_create_divisor$|^make_layout_image_mask$','给固定除数或布局构造索引辅助对象，后续取商/余数仍须使用同一有效维度，不能把辅助对象自身当作全局坐标。'),
      ('copy',r'^copy$','调用的前三个槽为 copy atom、源和目的；若携带 predicate、TMA barrier 或 multicast mask，要一起核对。异步搬运的发起不是数据已可读，消费方应按 atom 的完成协议等待。'),
      ('copy',r'autovec_copy|^basic_copy$','从真实源/目的布局求安全的 SIMT 访问宽度。向量资格取决于两端的共同连续性和对齐；标量尾部不能按最大 pack 读。'),
      ('copy',r'^make_copy_atom$|^CopyUniversalOp$','构造传输操作和承载元素/向量宽度的 atom，之后才把它与源、目分片配成实际 copy。构造成功本身没有产生流量。'),
      ('copy',r'^make_tiled_copy(?:_[A-DSTV]|_tv)?$','将 copy atom 与线程/值布局或 MMA 的 A/B/C/D 操作数配成 TiledCopy。不同后缀选择不同待配对 fragment；全局 shape 相同也不能省略 lane/value 一致性校验。'),
      ('copy',r'prefetch_descriptor|^prefetch$','对明确的描述符或数据位置发起预取。描述符预取降低首次使用元数据的开销，不能充当 tile 数据已经复制完成的证据。'),
      ('copy',r'tma_partition|make_tiled_tma_atom|^create_tma_multicast_mask$','TMA 的 atom/partition 将描述符视图、CTA/cluster 的坐标和实际 tile 配成一组。multicast mask 的参与对象和 barrier 实际到达量应与消费者一致。'),
      ('copy',r'^Copy.*Op$|^Ld\d.*Op$|^St\d.*Op$','此构造选择一类 copy 方向、传输形状或元素类型。应以传入此 atom 的后续 copy 及目标架构门控确定实际可执行指令。'),
      ('layout',r'^(flat_divide|zipped_divide|tiled_divide|logical_divide|tile_to_shape|tiled_product|zipped_product|logical_product|blocked_product)$','按指定 tiler 将域拆成 tile 内坐标和余下 tile 的坐标，或由原 tile 组织覆盖目标形状；各函数保留的层级不同。把结果传给切片操作前先核其实际 mode，末 tile 仍要按有效范围处理。'),
      ('layout',r'^(domain_offset|crd2idx|idx2crd|elem_less|elem_less_tuple|coord2idx)$','在明确 layout/shape 下处理逻辑坐标、地址偏移或逐元素边界。tile 的局部坐标与原张量边界需放在同一逻辑基准。'),
      ('layout',r'^(make_ordered_layout|make_composed_layout|make_identity_layout|make_swizzle|composition|coalesce|filter_zeros|recast_layout|complement|left_inverse|right_inverse|cosize|cosize_each)$','以原布局的域、stride、顺序或组合规则构造新的坐标关系。零步长可能代表广播；收缩 unit/零模式不等于删除物理数据。需要容量时检查陪域而不是只乘逻辑形状。'),
      ('layout',r'^(append|prepend|group_modes|dice|get|shape|rank|product_each|product|flatten|tuple_cat|wrap|repeat|repeat_as|front|back|depth)$','在嵌套形状和 mode 上取值、组合或变换顺序。模式的位置及保留的子元组是结果的一部分，不能只用元素总数判断两个布局等价。'),
      ('layout',r'^(round_up|round_down|align|gcd|max|min)$','按原实参做边界或对齐计算；向上取整所覆盖的容量与真正需要计算/写回的有效尺寸分开。'),
      ('storage',r'^(make_ptr|recast_ptr|recast_tensor|make_fragment|make_fragment_like|make_rmem_tensor_like|empty_like|full_like|zeros_like|full|zeros|TensorSSA|assume|sym_int|sym_int64)$','区分符号/对齐假设、指针或寄存器视图与有初值的实际存储。recast 改变解释方式，full/zeros 填入数值，assume 不会执行动态边界检查。依所用函数及源码参数选取相应语义。'),
      ('storage',r'^make_fake_(?:compact_tensor|tensor|stream)$|^compile$','为编译签名建立假张量/stream 或生成可调用对象。其 shape、stride、dtype 和对齐限定某个编译入口，不能替代设备上的正确性或吞吐结果。'),
      ('mma',r'^gemm$|make_tiled_mma|make_mma_atom|make_tmem_copy|make_smem_layout_atom|make_umma_smem_desc|tile_to_mma_shape|^Mma.*Op$','GEMM 接口按实际 MMA atom、D/A/B/C 或传入的 fragment 工作。构建操作/描述符只决定原语类型；还应核 A/B 来源、C/D 是否别名、group 及数据准备、commit/wait 的真实顺序。'),
      ('pipeline',r'^(?:sync_threads|sync_warp|barrier|barrier_arrive|barrier_wait|arrive|wait|mbarrier_.*|cp_async_.*|fence_.*|warpgroup_.*|setmaxregister_(?:increase|decrease))$','到达、提交、等待、可见性 fence 与寄存器配额调整各有作用域。对齐当前参与的 CTA/warp、编号/phase/group 以及受保护的 buffer；同名的 fence 不能取代数据搬运完成事件。'),
      ('warp',r'^(?:make_warp_uniform|shuffle_sync(?:_.*)?|warp_reduction.*|warp_idx|lane_idx|block_idx|thread_idx|grid_dim|block_dim|block_idx_in_cluster|elect_one|ballot_sync|warp_vote.*|warpsize|activemask|cta_rank_in_cluster|cluster_dim)$','核实际线程/warp/CTA 所属的坐标与活跃集合。广播、shuffle 与投票得到的是参与 lane 的值或掩码。warp 的一致值不能据此扩大为整个 CTA/cluster 一致。'),
      ('math',r'^(?:exp|exp2|log|log2|rsqrt|sqrt|tanh|cos|sin|fmin|fmax|max|min|where|abs|fma|fma_packed_f32x2|mul_packed_f32x2|add_packed_f32x2|rcp_approx|exp2_approx|exp_approx|rcp|approx.*)$','保留实际运算、元素/打包宽度和原输入顺序。exp2 与 exp 的底不同；f32x2 的两项是不同 lane 内元素位置，不能把打包数当作 warp 数或实际吞吐。'),
      ('meta',r'^printf$','该调用仅打印当前调试值，输出受发出它的线程与条件限制，不能当作设备计量或完成同步。')]
    for cat,rx,ex in rules:
        if re.fullmatch(rx,s) or re.search(rx,s):return cat,ex
    return None
NAMES={'layout':('client-layout-transforms','布局、切片和坐标的实际输入'),'copy':('client-copy-protocols','copy atom、传输视图与完成边界'),'storage':('client-storage-views','数据指针、寄存器视图与编译形状'),'mma':('client-mma-data-paths','MMA 的输入、累加与描述符'),'pipeline':('client-barrier-and-registers','同步、异步完成与 warp 寄存器配额'),'warp':('client-warp-participation','warp 级数据交换与参与集合'),'math':('client-vector-math','数值变换、缩放与打包操作'),'meta':('client-debug-output','限定调试输出的线程与范围')}
def refshape(n,positions):
    if isinstance(n,ast.Name):
        id_=n.id
        if id_ in ('cutlass','cute','cpasync','tcgen05','pipeline','Float32','Int32','Float16','BFloat16','self','None','True','False') or re.fullmatch(r'(?:U?Int|Float|BFloat)\w*\d\w*',id_):return id_
        if id_ not in positions:positions[id_]='x'+str(len(positions)+1)
        return positions[id_]
    if isinstance(n,ast.Attribute):return refshape(n.value,positions)+'.'+n.attr
    if isinstance(n,ast.Call):return refshape(n.func,positions)+'('+','.join([refshape(v,positions) for v in n.args]+[(kw.arg or '**')+'='+refshape(kw.value,positions) for kw in n.keywords])+')'
    if isinstance(n,ast.Subscript):return refshape(n.value,positions)+'['+refshape(n.slice,positions)+']'
    if isinstance(n,(ast.List,ast.Tuple)):a,b=('(',')') if isinstance(n,ast.Tuple) else ('[',']');return a+','.join(refshape(v,positions) for v in n.elts)+b
    if isinstance(n,ast.Constant):return repr(n.value)
    if isinstance(n,ast.BinOp):return '('+refshape(n.left,positions)+type(n.op).__name__+refshape(n.right,positions)+')'
    if isinstance(n,ast.UnaryOp):return type(n.op).__name__+'('+refshape(n.operand,positions)+')'
    # Nontrivial selectors, if-expressions and named compute calls carry actual syntax, not erased markers.
    return ast.unparse(n)
def main():
    c=sqlite3.connect(DB);c.row_factory=sqlite3.Row;ss,symbols,lookup=inventory()
    covered={int(r['member']) for r in rows('r16_a2_dsl_members.tsv.gz')};bundle=defaultdict(list);receipts=[];detail=[]
    for r in c.execute('select * from pycalls order by callee,repo,path,lo'):
        if r['i'] in covered:continue
        callee=r['callee'];info=meaningful(callee)
        if not info:continue
        fq=r['fq'] if 'fq' in r.keys() else 'cutlass.'+callee
        if '(' in fq:continue
        parts=fq.split('.');resolved=[]
        for split in range(len(parts)-1,0,-1):
            mod0='.'.join(parts[:split]);tail=parts[split:]
            if mod0 not in ss:continue
            tmp=lookup(mod0,tail[0])
            for each in tail[1:]:
                tmp=[(mo,sub) for mo,ob in tmp if isinstance(ob,ast.ClassDef) for sub in ob.body if isinstance(sub,(ast.ClassDef,ast.FunctionDef)) and sub.name==each]
            resolved=tmp;break
        if len(resolved)!=1:continue
        mod,n=resolved[0];sdkfile,sdkblob,sdktext=ss[mod];text=sdktext.splitlines()
        sd=ref(R,SDK,sdkfile,n.lineno,n.end_lineno);full=ast.parse(r['expression'],mode='eval').body
        if not isinstance(full,ast.Call) or len(r['expression'])>690 or len(r['guards'])>520:continue
        vals={};norm=refshape(full,vals);category,blurb=info
        # Keep atom identity and source/target class explicit where a memory or arithmetic operation consumes a typed object.
        if category in ('copy','mma'):prods=tuple(ast.unparse(v) for v in full.args[:3]);typed=repr(prods)
        else:typed=''
        # Schematic substitution is admitted only for plain operands. Control, attribute slots, memory role, concrete constants and all options remain distinct.
        key=category,callee,norm,typed,r['guards']
        bundle[key].append((dict(r),sd,blurb,vals,sdkblob,n.lineno,n.end_lineno))
    blocks=defaultdict(lambda:defaultdict(list));expanded=defaultdict(dict)
    for (cat,op,form,typed,guard),xs in sorted(bundle.items(),key=lambda z:repr(z[0])):
        r,sd,desc,subst,sdkblob,sl,sh=xs[0];base,title=NAMES[cat];pg='programming/cute-dsl/'+base+'.md';ident='client-op-'+digest(repr((cat,op,form,typed,guard)))[:14];ad=pg+'#'+ident
        # The case records preserve exact source-role/variable substitutions, with one concrete caller for the reader.
        ex=r['expression'];examples=','.join(dict.fromkeys(v['repo'].split('/')[-1] for v,_,_,_,_,_,_ in xs))
        if guard:ct=codes(guard)
        else:ct='该调用无局部 if 分支；仍满足原函数入口条件'
        use=json.loads(r['consumers']);nearest=r['assigned'] or (use[0][1][:65] if use else '')
        summary='<a id="'+ident+'"></a>'+codes(ex)
        if nearest:summary+=' → '+codes(nearest)
        orig=ref(r['repo'],locks[r['repo']]['rev'],r['path'],r['lo'],r['hi']);last='['+html.escape(r['scope'][:110])+']('+orig+')'
        blocks[cat][op].append('| '+summary+' | '+ct+' | '+last+' |')
        expanded[cat][op]=(sd,desc)
        for v,_,_,subs,_,_,_ in xs:
            kind=ROLE if cat=='meta' else READ
            reason='完整调用的原语、形状/操作数、作用域及控制条件，与正式 API + 该工况主行相符。只约束静态调用，不推断设备执行。'
            if kind==ROLE:reason='原函数里是调试 printf；格式与实参、调用线程/分支已保留，不另计运算。'
            receipts.append((v['i'],kind,ad,reason,v['repo'],locks[v['repo']]['rev'],v['path'],v['blob'],v['lo'],v['hi'],v['scope_sha']))
            detail.append((v['i'],ad,op,form,typed,v['expression'],v['guards'],v['assigned'],v['consumers'],v['scope'],v['start'],v['end'],v['scope_sha'],json.dumps(subs,ensure_ascii=False),sd,sdkblob,sl,sh))
    for cat,ops in blocks.items():
        stem,name=NAMES[cat];pg='programming/cute-dsl/'+stem+'.md';file=W/pg
        with (D/'r16_b2_publish.lock').open('a') as lock:
            fcntl.flock(lock,fcntl.LOCK_EX)
            if not file.exists():file.write_text('# '+name+'\n')
            else:assert file.read_text().startswith('# '+name+'\n')
        desc='按实际操作选择。API 解释查固定 CUTLASS 参考版本，各项目的实参及控制条件回各自父修订。读者行给一例真实拼法；只有局部名字替换、操作数槽、索引/常量、关键字及控制条件一致时才合并，copy/MMA 另外区分真实 atom 和源/目的。按静态调用得不到延迟、并行度或正确性通过。'
        for op,rs in ops.items():
            sdk,ex=expanded[cat][op];desc+='\n\n<details>\n<summary>'+html.escape(op)+'（'+str(len(rs))+' 种实参和控制形态）</summary>\n\n'+ex+' [固定 API 原件]('+sdk+')\n\n| 真实调用与局部结果（如有） | 生效路径 | 例子所在原函数 |\n|---|---|---|\n'+'\n'.join(rs)+'\n\n</details>'
        wiki_section(pg,'caller-operands','怎样判断这里的实际输入、作用域及结果？',desc+'\n\n[CuTe DSL 入口](layout-and-pipelines.md) · [Wiki](../../README.md)')
    root='programming/cute-dsl/layout-and-pipelines.md';wiki_section(root,'client-dsl-operations','从实际算子的哪个 CuTe 操作返回输入与消费位置？',' · '.join('['+NAMES[k][1]+']('+NAMES[k][0]+'.md)' for k in sorted(blocks)))
    save('r16_a2_dsl_graph_members.tsv.gz','member status primary reason repo revision path blob lo hi function_sha256',receipts)
    save('r16_a2_dsl_graph_evidence.tsv.gz','member primary operation checked_form typed_slots actual_expression branch assigned actual_consumers native_scope scope_start scope_end function_sha256 isomorphism sdk_source sdk_blob sdk_start sdk_end',detail)
    print('native positions',len(receipts),'different operand/guard forms',len(bundle),'categories',len(blocks))
if __name__=='__main__':main()
