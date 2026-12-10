"""Interpret operand projections by tensor role and consumer. Local variable spelling stays in source index."""
import re,html
from r17_b_contracts import c,contracts
MORE=[
c('cpp-layout-size',r'','size 的 mode、布局的地址跨度与缓冲区怎么配','size(t) 返回逻辑元素数，size<I>(t) 返回 mode I 的大小；多级 selector 必须匹配嵌套布局。分配底层缓冲时检查 cosize 和元素表示。','以 (2,3):(1,4) 为例，size<0>=2、size<1>=3、size=6、cosize=10。只给 6 个元素会漏掉偏移 9。','cute-cpp/layout-and-pipelines'),
c('cpp-make-view',r'','怎样判断 make_tensor 指向哪一块存储','make_tensor 组合 engine/iterator 与布局；由给定指针和 layout 得出非拥有型视图时，数据留在原空间。make_gmem_ptr、make_smem_ptr 与 TMEM 指针属于不同空间。','把同一个指针分别与 (2,3):(1,2) 和 (2,3):(1,4) 组合，坐标 (1,2) 分别写偏移 5 与 9；未执行 copy 就不会搬动原数据。','cute-cpp/layout-and-pipelines'),
c('cpp-coordinate',r'','shape、stride 和 layout 的参数顺序怎样影响地址','make_shape 构造有序的 extent 元组；make_stride 构造对应 mode 的步长；make_layout 将二者配对。保留嵌套层次，stride 的单位取决于该 view 的元素。','同样的 (M,N)，stride=(N,1) 使 N 轴连续，(1,M) 使 M 轴连续。若在 K 轴广播 scale，可用零 stride 表达重复地址。','cute-cpp/layout-and-pipelines'),
c('cpp-partition-view',r'','对同一个 CTA 怎样得到 A/B/C 各自的工作视图','tile_to_shape 将 atom 布局铺到目标 shape；local_tile 再以 tiler 与 tile 坐标选子域。MMA 或 copy 的线程分片沿各自的 TV layout 组织，边界坐标要在原问题域内检查。','按 128 个元素一块处理长度 129：tile 1 的线程分片仍是整块，只有逻辑位置 128 有效。','cute-cpp/tile-and-thread-partition'),
c('cpp-composition',r'','什么时候可以合并 mode 或复合布局','composition 把内布局给出的坐标/索引继续映到外布局；coalesce 可在保持地址映射的条件下合并 mode。变换后按逻辑坐标逐个核对偏移。','(2,3):(1,2) 的六个点可作为连续一维访问，stride=(1,4) 的空洞使同样的合并不再成立。','cute-cpp/coordinate-and-product-examples'),
c('cpp-mma-fragment',r'','创建 fragment 和建立现有数据的视图有何区别','按线程的 MMA 分区选 A、B、C 的片段或建立匹配的存储。构造 fragment 后，操作数仍要由实际 load/copy 填入；累加器的初值也要单独建立。','需要 FP32 累加时先取 C 分区及其累加类型，再置零并逐 K tile 累加；重建未初始化的 fragment 会破坏已得结果。','cute-cpp/partition-and-stage-checks'),
]
contracts.extend(MORE)
api={**dict.fromkeys('size cosize rank shape stride'.split(),'cpp-layout-size'),**dict.fromkeys('make_tensor make_tensor_like'.split(),'cpp-make-view'),**dict.fromkeys('make_shape make_stride make_layout make_ordered_layout'.split(),'cpp-coordinate'),**dict.fromkeys('local_tile tile_to_shape get_slice partition_A partition_B partition_C partition_S partition_D'.split(),'cpp-partition-view'),**dict.fromkeys('composition coalesce'.split(),'cpp-composition'),**dict.fromkeys('make_fragment_like make_fragment partition_fragment_A partition_fragment_B partition_fragment_C'.split(),'cpp-mma-fragment')}
def select(r,z):
    from r17_b_compact import title_of,ophead,source_file,shorten
    if not z or r.family not in {'call','use','native-operand','client-native-call','client-r11','r11-native','op'}:return z
    q=r.codes
    name=title_of(r.detail).split(' · ')[-1] if r.family in {'call','use'} else ophead(q[0] if q else '')
    name=re.split(r'<',name,maxsplit=1)[0].removeprefix('cute::')
    if name not in api or 'cute-dsl/' in r.page:return z
    orig=' '.join(r.cs[:-1]);cond=r.cs[1] if len(r.cs)>1 else ''
    # Size in an actual downstream equality/constraint is the entire predicate, not only an access.
    if name in {'size','cosize','rank','shape','stride'}:
        if re.search(r'(?:==|!=|>=|<=|(?<=\s)[<>](?=\s)|\s%\s)',cond) and not re.fullmatch(r'\s*\(?(?:i|m|n|k)\s*[<>=]{1,2}\s*\w+\)?',cond):
            return ('row','predicates',source_file(r),shorten(cond),'')
        if any(w in cond for w in ['sizeof','sizeof_bits','tile_to_shape']) or re.search(r'\*\s*\d|/\s*\d',cond):
            return ('row','values',source_file(r)+' · '+name,r.cs[0],shorten(cond))
        return ('contract',api[name])
    if name in {'make_tensor','make_tensor_like'}:
        if re.search(r'make_stride\s*\([^)]*\b(?:_0|Int<0>|0)\b|reinterpret_cast|recast_ptr|coord_to_position|divisibility|swizzle<',orig,re.I):
            return z
        return ('contract',api[name])
    if name in {'make_shape','make_stride','make_layout','make_ordered_layout'}:
        # Preserve the installed layout/shape when it contains a concrete selection or nested logical axes.
        if re.search(r'\b(?:[MNKZPQCTRS][_, ]|[MNKZPQCTRS]\b)|\b(?:0|1|_0|_1|_[2-9]\d*|Int\s*<\s*\d+)\b|shape\s*<|stride\s*<|stages|SFA|SFB|\[\d+\]',r.cs[0],re.I):
            if z[0]=='row':
                who=z[2];exp=z[3]
                # Definite role and nested axes are preserved, arbitrary consumer local names stay in reverse.
                if not re.search(r'if|(?:==|!=|>=|<=)|Stage|SFA|SFB|Conv|Wgrad|Dgrad|Fprop',cond,re.I):
                    return ('row','values','CuTe '+name,exp,source_file(r))
            return z
        return ('contract',api[name])
    if name in {'composition','coalesce','local_tile','tile_to_shape'} and re.search(r'\b(?:Atom|TileShape|_\d+|Int<\d+>|Step<|cluster|stage)',r.cs[0],re.I):return z
    return ('contract',api[name])
