from r16_b_common import *
from r16_b_gemm_fixtures import clean
pg='programming/cute-cpp/diagnosing-instantiation-errors.md'
def decode(pr):
    s=pr.replace('cute::','')
    if m:=re.fullmatch(r'(is_([rts])mem)<(\w+)>::value',s):
        space={'r':'寄存器','t':'TMEM','s':'共享内存'}[m[2]]
        return 'space',f'传入 {m[3]} 的 engine 必须表示{space}。即使逻辑 shape 相同，改为其他地址空间也会在这项检查拒绝。'
    if m:=re.fullmatch(r'(not )?is_void_v<(SmemCopyAtom[AB])>',s):
        return 'space',f'此路径的 {m[2]} 必须'+('提供实际 copy atom，void 会拒绝。' if m[1] else '为 void。另设一个 shared→register copy atom 与该分支的供数方式不兼容。')
    if m:=re.fullmatch(r'Int<DispatchPolicy::Stages>\{\} == size<(\d)>\((s[AB])\)',s):return 'stages',f'对 {m[2]} 取 mode {m[1]}，该长度必须等于 DispatchPolicy::Stages。若策略为 3、该 mode 长度为 2，此处拒绝。'
    if s=='DispatchPolicy::Stages >= 2':return 'stages','当前 mainloop 策略至少两级。单级实例化会被拒绝；3 级通过此项后仍须核 shared 容量。'
    if s=='not (DelayTmaStore and ReuseSmemC and StagesC <= StagesD)':return 'stages','延迟 TMA store 且 D 复用 C 的 shared 区时，C 的 stage 数必须严格大于 D。若 C=D=2，两项开关都为真会拒绝。'
    if m:=re.fullmatch(r'rank\((\w+)(?:\{\})?\) == (\d+)(?: (?:or|\|\|) rank\(\1(?:\{\})?\) == (\d+))?',s):
        return 'rank',f'{m[1]} 的顶层 rank 要为 {m[2]}'+(' 或 '+m[3] if m[3] else '')+'。合并两个 mode 即便元素乘积不变也会改变 rank。'
    if m:=re.fullmatch(r'(?:is_static<(\w+)>::value|is_static_v<(\w+)>)',s):return 'rank',f'{m[1] or m[2]} 的值需由类型静态给出；将一个静态维度换成 runtime int 即可能失去这项条件。'
    if m:=re.fullmatch(r'\(size<(\d)>\((\w+)\{\}\) % size<(\d)>\((\w+)\{\}\)\) == 0',s):
        return 'geometry',f'{m[4]} 的 mode {m[3]} 应整除 {m[2]} 的 mode {m[1]}。例如 16 可铺满 64，不能整铺 72。用各自主轴的元素长度核算。'
    if m:=re.fullmatch(r'!\((\w+::k\w+) % (\w+(?:::\w+)*)\) && !\((\w+::k\w+) % (\w+(?:::\w+)*)\)',s):return 'geometry',f'两个方向分别整除。{m[2]} 整除 {m[1]}，{m[4]} 整除 {m[3]}。任一方向留尾就不满足这一层静态分块；逻辑问题边界的 predication 不能消掉两个 tile 层之间的不整除。'
    if m:=re.fullmatch(r'size<([\d,]+)>\((\w+)\) == size<([\d,]+)>\((\w+)\)',s):
        return 'view',f'按相应 view 分别取 {m[2]} 的 mode {m[1]} 与 {m[4]} 的 mode {m[3]}。两值必须相等。若一边为 2、另一边为 4，仅仅保证整个张量元素总数相等仍会拒绝。'
    if m:=re.fullmatch(r'is_same_v<(GmemTiledCopy[AB]), SM90_TMA_LOAD> \|\| is_same_v<\1, SM90_TMA_LOAD_MULTICAST>',s):
        return 'space',f'{m[1]} 只接收 SM90_TMA_LOAD 和 SM90_TMA_LOAD_MULTICAST 两种类型。若改为普通寄存器 load/copy 或 TMA store，须找相应的另一条路径。'
    if s=='(IsRuntimeDataTypeA && IsRuntimeDataTypeB) || (!IsRuntimeDataTypeA && !IsRuntimeDataTypeB)':return 'types','A/B 必须同为运行时类型或同为静态类型。A 为动态 FP4、B 为静态 FP4 就不满足这项配对条件。'
    if s=='is_same_v<ElementAMma, ElementBMma>':return 'types','本特化要求传给 MMA 的 A、B 元素类型相同；核转换后的 ElementAMma 和 ElementBMma。'
    if m:=re.fullmatch(r'sizeof_bits_v<a_type> == sizeof_bits_v<b_type> && sizeof_bits_v<b_type> == (\d+)',s):return 'types',f'送入该 atom 的 A/B 位宽必须相等且均为 {m[1]} bit；位宽相同只满足本项，数值格式和布局仍由同一特化约束。'
    if s=='sizeof_bits_v<a_type> <= 8 && sizeof_bits_v<b_type> <= 8':return 'types','两个乘数的表示各不超过 8 bit，16-bit 输入需要改选 atom 或先按合约转换。'
    if m:=re.fullmatch(r'ArchTag::kMinComputeCapability >= (\d+)',s):return 'target',f'此模板的 ArchTag 最低计算能力编号至少 {m[1]}，例如 Sm80 的 80 在这道分支会被拒绝。编译目标通过仍需独立确认实卡与 dispatch。'
    if s=='SharedStorageSize <= cutlass::arch::sm100_smem_capacity_bytes':return 'stages','统计静态 shared-storage 大小，不得超过该库 SM100 容量常量。增加 stage 或 epilogue storage 后用同一实例重新求值，并单独检查实际 launch 的 opt-in 配额。'
    if s=='AdvanceRank == 0 || AdvanceRank == 1':return 'rank','该二维迭代器的 AdvanceRank 只可取 0 或 1。取 2 无法实例化，随后递增哪个物理 stride 仍由对应布局决定。'
    if s=='Mma::IteratorA::kConvDim == Mma::IteratorB::kConvDim':return 'types','此卷积 MMA 的 A/B 迭代器必须声明同一卷积维数；将 2D 激活与 3D 滤波迭代器配在同一实例会拒绝。'
    if s=='LayoutA::kRank == 2 && LayoutB::kRank == 2 && LayoutC::kRank == 2':return 'rank','A/B/C 三种旧式矩阵布局都必须是 rank 2。一维仿射布局不能仅凭连续元素数代入此重载。'
    if s=='evenly_divides(TileShape{}, tile_shape(TiledMma{}))':return 'geometry','检查工作 tile 能否被 TiledMma 对应的 tile 整铺。必须按对应 mode 成组比较，单看面积不够。'
    return None
def run():
    c=connect();rights={(r['repo'],r['path']):r['file_license'] for r in records('r15_b_release_source_positions.tsv.gz')};locks=roots();agg=defaultdict(list)
    for r in c.execute("select * from items where axis like '③%' and kind='compile assertion' and n>0 and n!='' order by repo,blob,n"):
        repo,pa,bl,n=r['repo'],r['path'],r['blob'],r['n']
        if not valid_license(rights.get((repo,pa),'')) or not re.search(r'include/(?:cutlass|cute)/',pa):continue
        pr=r['phrase'].removeprefix('该实例通过编译的必要断言 ');desc=decode(pr)
        if not desc:continue
        ls=lines(repo,bl);window=''.join(l.split('//')[0] for l in ls[n-1:n+6])
        if not re.search(r'(?:static_assert|CUTE_STATIC_ASSERT_V|CUTE_STATIC_ASSERT)\('+re.escape(clean(pr))+r'[,)]',clean(window)):continue
        k=pr.replace('cute::','');agg[k,desc].append((r['i'],repo,pa,bl,n,r['scope'],pr))
    sections={'geometry':'CTA、warp 与 MMA 三层 tile 怎样整除','space':'哪一个 operand 必须在寄存器、shared 或 TMEM','rank':'静态形状、stride 和坐标各要求几个 mode','stages':'等待、存储容量与配置的 stage 数怎样对齐','view':'两个分片的哪一轴必须相等','types':'数值类型、位宽和卷积维数怎样配对','target':'架构标签在何处拦下这组参数'}
    report=['# 定位 CUTLASS 实例化失败的原条件','先在诊断中找到第一个触发断言的文件和模板特化，对照该源中的实参。以下用例说明对应谓词怎样判断，表中条件仅适用于实际含该约束的代码路径。相同类型名在不同代的 producer/consumer 或迭代器中可以有不同含义。','[按更上层的 mainloop、epilogue、kernel 选择条件](selecting-a-collective.md) · [Wiki 入口](../../README.md#by-problem)'];w=[]
    for group,title in sections.items():
        arr=['| 该特化的条件 | 输入及诊断 | 定版实例 |','|---|---|---|']
        for (pr,(cat,msg)),xs in sorted(agg.items()):
            if cat!=group:continue
            tag='gate-'+hash_text(pr)[:12];sample=sorted(xs,key=lambda z:z[1]!='reference-projects/cutlass')[0];_,repo,pa,_,n,scope,_=sample
            arr.append(f'| <a id="{tag}"></a>`'+pr.replace('|','&#124;')+f'` | {msg} | [{Path(pa).name} L{n}]({url(repo,locks[repo],pa,max(1,n-3),n+2)}) |')
            w.extend((i,pg+'#'+tag,rr,locks[rr],path,bl,ln,scp,p,msg) for i,rr,path,bl,ln,scp,p in xs)
        if len(arr)>2:report+=['## '+title,'\n'.join(arr)]
    (W/pg).write_text('\n\n'.join(report)+'\n');dump('r16_b_actual_gates.tsv.gz','member primary repo revision path blob line original_scope predicate reason',w);print(len(w),len(agg))
    append('programming/cute-cpp/selecting-a-collective.md','template-diagnostics','第一条 static_assert 应该改输入还是换特化','先核地址空间、tile 整除、stage 轴或运行时类型配对，特别是 A/B 分片视图的相应 mode。找到首个不成立的源谓词后，按实际 mainloop、epilogue 或 iterator 重选。[按报错的源条件查边界与反例](diagnosing-instantiation-errors.md)')
if __name__=='__main__':run()
