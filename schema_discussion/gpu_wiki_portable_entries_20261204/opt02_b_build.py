"""Freeze R02 editorial routes. Run against the immutable, verified 8d6cf9b tree."""
import csv
import gzip
import hashlib
import html
import io
import re
import subprocess
from collections import Counter, defaultdict
from pathlib import Path

D = Path(__file__).resolve().parent
ROOT = D.parents[1]
REV = "8d6cf9bf66f76dd45dfa20a05550e67f7d04c3af"
A = re.compile(r'<a\s+(?:id|name)="([^"]+)"')
H = re.compile(r'^(#{1,6}) (.+)')
TAG = re.compile(r'<[^>]+>')
CODE = re.compile(r'<code>(.*?)</code>|\x60([^\x60]+)\x60')
HASH = re.compile(r'(?:^|-)[a-f0-9]{7,16}$')
SECS = {}
PRIMARY = {}
ROWS = {}


def stack(n):
    if n < 50000:
        return 'profile'
    return ['cuda-cpp','cute-cpp','cute-dsl','ptx','sass'][n // 10000 - 5]


def directory(n):
    if n >= 50000:
        return 'programming/' + stack(n)
    if n == 40008:
        return 'profile/nsight-compute/nvidia-sm90/2025.1.1.0'
    version = '2025.4.1.0' if n == 40002 else '2026.1.1.0' if n >= 40009 else '2025.4.0.0'
    return 'profile/nsight-compute/nvidia-sm103/' + version


for line in (D/'opt02_b_topics.txt').read_text().splitlines():
    if not line or line.startswith('#'):
        continue
    num, slug, title, question, keywords, scope, pages = line.split('|')
    num = int(num)
    path = f'{directory(num)}/E{num}-{slug}.md'
    assert num not in ROWS
    ROWS[num] = [f'E{num}', path, title, question, keywords, scope]
    for old in pages.split():
        key = (stack(num), old)
        assert key not in PRIMARY
        PRIMARY[key] = num


def rules(raw):
    """Substantive families. Match the actual subject first, then its arguments."""
    return [(int(num), anchor, re.compile(pattern, re.I)) for num, anchor, pattern in
            (line.split('|', 2) for line in raw.splitlines() if line.strip())]


CUDA = rules(r"""
50005|quantized-experts|(?:fp8|mxfp8|nvfp4|mxfp4)[_-].{0,22}moe|fused[_-]moe|moe[_-]|expert[_-](?:id|offset|map|indices)|routing[_-]|(?:a|c)_map
50009|state-update|gdn[_-]|gated[_-]delta|kda[_-]|recurrent[_-]|conv[_-]state|state[_-]slot|selective[_-]state
50006|group-and-tile|grouped[_-](?:gemm|problem|tile|masked)|gemm[_-]grouped|tile[_-]scheduler|group[_-]offset
50003|page-addressing|page[_-](?:table|size|idx|indices)|block[_-](?:table|size[_-]kv)|kv[_-]cache|cache[_-](?:k|v|stride)|paged[_-](?:kv|decode|latent)|cu[_-]seqlen|sparse[_-]attention
50008|dispatch-and-merge|flashmla|flash[_-]?attn|fmha|ragged|prefill|split[_-](?:kv|lse)|attention|softmax[_-]lse
50007|scale-and-output|block[_-]?scale|scaled[_-]gemm|groupwise|mxfp[48]|nvfp4|e8m0|e2m1|group[_-]scale|a_scale|b_scale
50016|request-lifecycle|nixl|nvshmem|ibv_|commwindow|cudaipc|ncclComm(?:Abort|GetAsyncError|Finalize|Register|Deregister|Window)|ncclResult|ncclGetError
50015|transport-arguments|nccl|regMr|deregMr|iflush|ibvReg|ncclNet|(?:^|\W)(?:isend|irecv)\b
50019|iterator-overloads|thrust::|iterator_traits|zip_iterator|transform_iterator|counting_iterator|execution_policy|par_nosync
50014|order-and-scope|atomic|memory_order|thread_scope|compare_exchange|fence|__threadfence
50011|stream-status|cudaEvent|cudaStream|cudaGraph|cudaGetLastError|cudaPeekAtLastError|cudaDeviceSynchronize|cuda_error|event_t|elapsed[_-]?time
50012|launch-geometry|occupancy|registers[_-]per|shared[_-](?:mem|storage)|cudaFuncSet|cudaLaunch|blockDim|gridDim|clusterDim|MaxThreadsPerBlock
50013|access-and-tail|vectorized|float4|alignment|kElementsPerAccess|tail[_-]|aligned[_-](?:size|ptr)|__ldg
50021|conversion-boundaries|half_t|__half|__float2half|numeric_converter|satfinite|subnormal|round_to_nearest
50022|expected-results|assert(?:_close|_allclose)|assertAlmostEqual|allclose|atol|rtol|max_mismatch|torch.testing|EXPECT_(?:NEAR|FLOAT_EQ)|relative_error
50017|target-and-registration|KernelSchedule|DispatchPolicy|manifest|OperationKind|CUTLASS_ARCH|CUDACC_VER|can_implement|register_operation|kernel_schedule
""")
CUTE = rules(r"""
60001|scale-layout|tile_atom_to_shape_sf|sm103blockscaledconfig
60007|scale-granularity|granularity|ScaleM[sn]?PerTile|ScaleNsPerTile|ScaleK|ScaleTile|blockwise[_:]|tile_atom_to_shape_sf
60014|sparse-metadata|sparse|sparsity|metadata(?:element|iterator|layout)|meta[_ ]?data|mma_sp|OpMultiplyAddSparse
60018|fmha-paths|fmha|flash[_-]?attention|head_dim
60015|convolution-iterators|conv2?d|conv3d|convolution|fprop|dgrad|wgrad|im2col|col2im
60009|tmem-width|tcgen05[_:.].*(?:ld|st)|tmem[_:]|tmem(?:load|store|allocator)|SM100_TMEM
60005|hopper-descriptors|wgmma|gmma::|SM90[_:]|sm90[_:]gmma|warpgroup_mma
60004|register-fragments|(?:A|B|C|D)Registers|Fragment(?:[ABCED]|Iterator)|mma_sync|warp::Mma|WarpMma|SM[78][05]_[0-9]|mma_traits_sm[78]
60011|epilogue-selection|epilogue|Element(?:Accumulator|Compute|Output)|LinearCombination|OutputOp|FragmentIterator|accumulator|Epilogue|TileIterator(?:Source|Destination)|kOutputAlignment|fusioncallbacks
60008|pipeline-resources|pipeline|StageCount|MainloopPipeline|kStages|producer_|consumer_|mbarrier|cp_async_wait|NamedBarrier|SharedStorage|SmemStorage
60010|shared-swizzle|swizzle|SMEMLayout|SmemLayout|Crosswise|Congruous|SmemAtom|SharedLayout|SharedMemoryLayout|LayoutAtom
60003|copy-partition|partition_[SDABC]|TiledCopy|CopyAtom|Copy_Atom|ThreadMap|ThreadLayout|kElementsPerAccess|Alignment[ABCDE]|copy_if|retile|local_tile|TileIterator
60006|blackwell-shapes|tcgen05|umma::|SM(?:100|103|120|121)[_:]|sm(?:100|103|120|121)[_:]|CtaGroup|2CTA|UMMA
60012|collective-selection|CollectiveBuilder|CollectiveMainloop|CollectiveMma|Mainloop|KernelSchedule|DispatchPolicy|OpClass
60002|coordinate-mapping|(?:[ABCDE]Layout|Layout[ABCDE])\b|(?:^|\W)(?:stride|shape|cosize|size|layout|compose|coalesce)\b|stride_[mnopk]|ShapeInAccesses|make_layout
60013|compile-predicates|static_assert|is_valid_|valid_layout|requires\b|enable_if
""")
DSL = rules(r"""
70009|recurrent-and-sparse|gdn[_ .-]|kda[_ .-]|qsa[_ .-]|gated[_-]delta|state[_-]slot
70010|reduction-contracts|rms[_-]?norm|layer[_-]?norm|cross[_-]?entropy|\btopk\b|top_k|quack.*reduc|softmax[_-](?:merge|reduce)
70008|attention-abi|BlackwellFusedMultiHead|flash[_-]?att|\bfmha|fa4[_-]|d[kq]d[vq]|cu[_-]seq|seqlen|forward.*attention|attention.*backward|paged[_-]kv
70011|validation-and-debug|assert[_-]?(?:allclose|close)|atol|rtol|assertRaises|pytest|cute.printf|cuda.Event|elapsed_time
70013|stage-and-phase|producer_acquire|consumer_wait|consumer_release|producer_commit|PipelineState|PipelineTma|PipelineAsync|num_stages|stage_count|persistent_scheduler
70003|copy-completion|tma[_-]|copy_atom|cp_async|copy_async|async[_-]copy|fence_proxy|store[_-]wait|tmem[_-]load
70004|warp-participation|warpgroup|warp_group|shfl|ballot|elect_one|warp_idx|setmaxnreg|reg_(?:alloc|dealloc)|mbarrier|barrier
70005|mma-operands|tiled_mma|mma_atom|make_fragment_[ABC]|partition_fragment|tcgen05|wgmma
70006|packed-arithmetic|fma_packed|mul_packed|exp2|rcp_approx|rsqrt|cvt|silu|sigmoid
70002|layout-and-storage|make_layout|make_tensor|compose|domain_offset|select\b|group_modes|recast|stride|cosize|rmem|smem_ptr
70007|compilation-inputs|jit|dlpack|ffi|cute.compile|nvcc|arch[_-](?:name|target)|can_implement
""")
PTX = rules(r"""
80001|scale-vector|block_scale|blockscale|block16|block32|mxf4|scale[_-]vector|\.ashift|K96
80007|tmem-lifecycle|tcgen05[._-](?:alloc|dealloc|relinquish|ld|st|cp|wait|commit|shift)|tmem[_-](?:alloc|load|store)
80004|synchronization|mbarrier|fence|clusterlaunchcontrol|barrier|__.*atomic|(?:^|[^a-z])atom[._-]|(?:^|[^a-z])red[._-](?:global|shared)|bar[.]sync
80003|copy-operands|cp[._-]async|cp[._-]reduce|ldmatrix|stmatrix|tensormap|prefetch|multimem|(?:^|[^a-z])(?:ld|st)[._-](?:global|shared|async|relaxed|acquire|release|weak|volatile)|address[_-]space
80005|mma-descriptors|wgmma|mma[._-](?:sp|sync|cta)|tcgen05[._-]mma|mma[_-]traits|fragment|descriptor
80006|numeric-and-lane-operands|redux|shfl|cvt[._-]|vote[._-]|prmt|lop3|fma[._-]|(?:add|mul|sub|max)[._-](?:f|rn)
""")


EXTRA = rules(r"""
50029|transport-topology|nccl(?:topo|Param|GetEnv|Socket|Transport|NetPlugin|Nvls|Algo|Protocol|Channel|CollNet)|NCCL_(?:PARAM|ALGO_|PROTO_|IB_|NET_|TOPO_)
50030|device-wide-collectives|cub::|cub[ _]·|Device(?:RadixSort|Scan|Reduce|Select|Segmented|Histogram)|Block(?:Load|Store|Scan|RadixSort|Reduce)|Warp(?:Reduce|Scan)
50031|shape-and-target-selection|run_mha_(?:fwd|bwd)|FLASHATTENTION_DISABLE|Flash_(?:fwd|bwd)_params|head_dim.*(?:fp8|bf16)|set_params_fprop
50032|device-and-dtype|TORCH_CHECK|(?:^|[.])(?:is_cuda|is_contiguous|scalar_type)\s*\(|CHECK_(?:CUDA|INPUT|SHAPE|CONTIGUOUS|DEVICE|DIM)|CHECK_LAST_DIM_CONTIGUOUS
60019|layout-products|logical_(?:divide|product)|tiled_(?:divide|product)|zipped_(?:divide|product)|tile_to_shape|composition|complement|right_inverse|left_inverse
60020|matrix-operand-layouts|(?:^|[^a-z])(?:[ABCD]Layout|Layout[ABCD]|SrcLayout|DstLayout|SrcTensorView|DstTensorView|Stride[ABCD]|CLayout|LayoutSrc|LayoutDst|kElementsPerAccess|Alignment[ABCD])(?:_|\b)
60021|builder-and-store-policy|CollectiveEpilogue|Epilogue(?:Builder|Schedule|Fusion)|FusionCall[Bb]ack|(?:Tree|Sm90)Visitor|DirectStoreEpilogue|Sm[0-9]+EVT
""")
DETAIL = defaultdict(list)
for line in (D/'opt02_b_subsections.txt').read_text().splitlines():
    if line and not line.startswith('#'):
        n,anchor,pattern = line.split('|',2)
        DETAIL[int(n)].append((anchor,re.compile(pattern,re.I)))

def refine(dst, sec, subj, body):
    for part in (subj,body):
        for name,pattern in DETAIL[dst]:
            if pattern.search(part):
                return name
    return sec

def subject(line, h4, after):
    codes = CODE.findall(line)
    if not codes:
        return ''
    first = html.unescape(codes[0][0] or codes[0][1])
    return (first + ' ' + h4).strip()


def matched(family, subj, rest):
    for part in (subj, rest):
        if not part:
            continue
        for num, anchor, pattern in family:
            if pattern.search(part):
                return num, anchor


def family_section(key, plain):
    clean = (key + ' ' + plain).lower()
    bands = (
        ('alignment-and-width', r'align|width|vector|elementsperaccess|字节对齐|对齐粒度'),
        ('shapes-and-coordinates', r'shape|stride|layout|coordinate|tileoffset|维度|索引'),
        ('scale-and-precision', r'dtype|element|scale|numeric|round|half|float|精度|舍入'),
        ('compile-and-dispatch', r'select|arch|builder|compile|dispatch|schedule|static_assert|实例化'),
        ('resources-and-synchronization', r'pipeline|stages|thread|block|warp|fence|wait|sync|barrier|资源'),
        ('output-and-validation', r'call|assert|return|expect|output|error|status|reject|返回|验证'),
    )
    for name, pattern in bands:
        if re.search(pattern,clean):
            return name
    return 'api-conditions'


def drop_reason(frag, subj, plain):
    if frag == 'ath-source-keys' or frag.startswith('keys-'):
        return '内部回查 UID、受限命令或返回链接。其可读技术结论另在相邻正文锚。'
    # These exact symbols and strings implement historical remote execution, not GPU runtime.
    candidate = subj.split(' · ')[0].strip().lower()
    if re.fullmatch(r'(remote_abba_script|session_root|startup_token|selected_ssh|reserved_paths|runtime_resource_registry|connection_settings)(?:\s*·\s*return)?', candidate):
        return '旧执行平台的会话/租户/工作目录/驱动入口；此行不定义 GPU 输入、输出、资源或测量。'
    if re.search(r'\b(?:remote_abba\.py|startup_token|ssh_private_key|sandbox(?:_controller|_mount)|selected_execution\(\)\.get\([\x27"]profile)',plain,re.I) and not re.search(r'cuda|\.cu\b|tma\.|mbarrier|clock64',plain,re.I):
        return '宿主远程调度或认证/挂载参数；不属于 kernel 调用和结果。'
    if frag.startswith(('decision-','guard-')):
        # The incoming plain string has no markup. Exact "symbol | () -> see source" rows
        # contain neither input, result, value nor a state transition.
        if re.fullmatch(r'\s*\|[^|]+\|\s*\(\s*\)\s*→\s*见所列原定义/使用条件\s*\|\s*',plain):
            return '空实参调用只说“见原定义”，没有默认值、返回语义或生效条件；实际 transport/API 合同另述。'
        if re.fullmatch(r'\s*\|[^|]+\|[^|→]+→\s*该原行无单独 ABI 字段。?\s*\|\s*',plain):
            return '孤立章节标签、标题或工具名；原行也明确无 ABI 字段，没有独有可执行条件。'
    return ''


def resolve(p, num, f, line, headings, after, pos):
    area, name = stack(num), p.stem
    plain = html.unescape(TAG.sub('',line))
    subj = subject(line, headings[4], after)
    local = (plain if plain.strip() else after)[:1800]
    reason = drop_reason(f, subj, plain)
    if reason:
        return None,'',reason
    if area == 'profile':
        if num >= 40010 or num == 40002 or num == 40004 or num == 40008:
            return num, f, '原 case、规则、采集条件或方法保留在相应实际版本。'
        if f == 'active-cycles' or f.startswith(('source-cyc','case-ordinal','cyclescope')):
            return 40009, 'active-cycles', '七套 case 的 active.max 单位、ordinal/时窗集中至实际采集版本。'
        if f in ('classifier','occupancy','scheduler','metrics','hotspots','identities'):
            dest = {'classifier':40004,'occupancy':40006,'scheduler':40006,'metrics':40006,'hotspots':40007,'identities':40006}[f]
            return dest, f, '指标或诊断方法按判定对象归并。'
        if f in ('report-pages','select-action','pc-counters-or-timed-samples','sampling-subject'):
            return 40007 if f in ('pc-counters-or-timed-samples','sampling-subject') else 40003, f, '按选定 action/指标观察边界归并。'
        if name == 'b300-report-provenance':
            return (40001 if 'gemm-profile-hot' in f else 40005),f,'同一文件 SHA、采集/发布身份归并到实际 launch，不重新计量。'
        return num, f, '保留实际报告行、区间、名字和计数口径。'
    if area == 'sass':
        if pos < 54:
            dst = 90001
        elif pos < 106: dst = 90002
        elif pos < 464: dst = 90003
        elif pos >= 538 and pos < 562: dst = 90004
        elif pos in range(495,538): dst = 90003
        else: dst = 90001
        if f in ('same-cubin','report-source','report-limits','opcode-model') or not HASH.search(f):
            return dst, f, '按函数、报告 PC 或机器指令口径区分。'
        # Facts in the old mirror have readable engineering answers; the private UID is dropped separately.
        return dst, f, '保存具名指令、来源类别、缺项和条件；原指令模型与实测分开。'
    if area == 'cuda-cpp':
        if name.startswith('communication-') and (f in ('net-connect-status','net-registration-and-flush') or re.search(r'GIN put|GIN.{0,8}(?:完成|通知)|ncclGin[._]|nixl.stream.attached|GPUNetIO 使用调用者 stream|监听者、对端与传输请求',f+' '+subj,re.I)):
            if f in ('net-connect-status','net-registration-and-flush'):
                return 50015,f,'从 net v11 正文还原重试、request、test 与可选 flush 的不同步骤。'
            return 50016, 'nixl-stream-attached' if re.search(r'nixl.stream.attached|gpunetio',f+' '+subj,re.I) else 'gin-put-signal-and-flush','追公开固定实现中的流、窗口、signal、wait 和 release，旧转介由可读合同承接。'
        if name == 'attention-cache-contracts' and re.fullmatch(r'(?:acceptance-)?fmha-(?:bf16|fp16|fp8-per-token-head)',f):
            anchor = 'fp8-visible-output' if 'per-token' in f else 'lse-sink'
            return 50002, anchor, '已用固定正常 forward 逐入口核过，按 ABI 重写底数、sink、输出、误差门限。'
        if re.fullmatch(r'(?:acceptance-)?bf16-fused-moe',f):
            return 50004, 'weighted-activation', '保 FC1、带 score 的激活、FC2 三处 BF16 边界和人工反例。'
        if name == 'moe-routing-and-combine' and not HASH.search(f) and re.search(r'fp[48]|nvfp|expert|moe-(?:offsets|hist|tradeoffs)',f):
            return 50005, f, '低精度 expert 的路由、scale、存储表示或同窗观察。'
        if name == 'operator-timing-comparisons':
            dst = 50027 if re.search(r'dot-product|layer-norm|rms-norm|softmax|reduce',f) else 50028 if re.search(r'gem[v|m]|transpose|embedding|rope|nms',f) else 50026
            if f.startswith('leet-'):
                kind = re.sub(r'-[0-9]+$', '', f[5:])
                anchor = 'timings-' + kind
            else:
                anchor = f
            return dst, anchor, '逐 variant×shape 数值移至本地同题矩阵，保坐标、单位和机型未知。'
        if num in (50001,50021) and not f.startswith('decision-'):
            return num,f,'保主合同与具体数值实例。'
        family = CUDA
    elif area == 'cute-cpp':
        if num in (60001,60005,60009,60014,60018) and not f.startswith(('decision-','binding-','variant-')):
            return num,f,'保原实例、操作数表示和实证适用域。'
        family = CUTE
    elif area == 'cute-dsl':
        if num == 70001 and not f.startswith('decision-'):
            return num,f,'保参考输入、精度、target 和静态模块条件。'
        family = DSL
    else:
        if num in (80001,80002):
            return num,f,'保某个 PTX 变体、精确版本与接受/拒绝条件。'
        family = PTX
    auto = re.match(r'(?:decision|binding|variant|guard|returns|expect-setup)-',f)
    marker = re.sub(r'-[a-f0-9]{7,16}$','',f)
    # In mixed extraction pages the operand/function field wins over a generic H3 or entire source chapter.
    chosen = None
    if auto:
        candidates = [(d,a,rx) for d,a,rx in EXTRA if (d < 60000 and area in ('cuda-cpp','cute-cpp','cute-dsl')) or (d >= 60000 and area == 'cute-cpp')]
        chosen = matched(candidates,subj,'')
        if not chosen and area == 'cute-cpp' and re.search(r'thrust::|cuda::std::|cuda::atomic|NCCL|nvshmem|nixl', subj,re.I):
            chosen = matched(CUDA,subj,'') or (50020,'api-conditions')
        if not chosen and area == 'cute-cpp' and re.search(r'@cute[.]jit|cute[.]compile|typing[.]NamedTuple', local):
            chosen = (70007,'compilation-inputs')
    chosen = chosen or matched(family, subj if auto else marker, local)
    if chosen is None:
        dst = num
        sec = family_section(subj, local) if auto else f
    else:
        dst, sec = chosen
        if not auto:
            sec = f
    if auto:
        return dst, refine(dst,sec,subj,local), '按实际具名操作/字段与适用特化归并原实参、返回、门禁或布局；删除重复声明文字。'
    return dst, sec, '保同一原工况、数据、表或技术小节；与该条目内同题归并。'


def table(path, header, rows, gzip_output=False):
    data = io.StringIO()
    w = csv.writer(data,delimiter='\t',lineterminator='\n')
    w.writerow(header); w.writerows(rows)
    raw = data.getvalue().encode()
    path.write_bytes(gzip.compress(raw, compresslevel=9,mtime=0) if gzip_output else raw)


def main():
    inventory = {r['path']:r['sha256'] for r in csv.DictReader((D/'opt01_a_inventory.tsv').open(),delimiter='\t')}
    seen = set()
    mapping = []
    blocks = []
    targets = defaultdict(Counter)
    pieces = defaultdict(Counter)
    pending = []
    pathset = set()
    for k in sorted(inventory):
        p = Path(k)
        if p.parts[0] not in ('programming','profile'):
            continue
        area = p.parts[1] if p.parts[0] == 'programming' else 'profile'
        initial = PRIMARY[(area,p.stem)]
        pathset.add((area,p.stem))
        body = subprocess.check_output(['git','show',f'{REV}:gpu_wiki/{k}'],cwd=ROOT)
        assert hashlib.sha256(body).hexdigest() == inventory[k]
        lines = body.decode().splitlines()
        mapping.append([k,'','entry',ROWS[initial][1],'','旧页主问题。独立的问题另有小节去向。'])
        headings = [''] * 7
        named = None
        for i, line in enumerate(lines):
            heading = H.match(line)
            if heading:
                level = len(heading[1])
                headings[level:] = [heading[2]] + [''] * (6-level)
            for f in A.findall(line):
                assert (k,f) not in seen
                seen.add((k,f))
                nxt = ' '.join(lines[i+1:i+4])
                dst, anchor, reason = resolve(p, initial, f, line, headings, nxt, i+1)
                next_heading = bool(re.match(r'\s*#{2,4} ',nxt))
                if not HASH.search(f) and not f.startswith(('source-', 'keys-', 'ath-', 'old-', 'decide-','arch-case-')) and (
                        next_heading and not line.startswith('|') or f in ('same-cubin','report-source','report-limits')):
                    named = (dst,f)
                if dst and area != 'profile' and (HASH.search(f) or f.startswith(('source-', 'old-','decide-','ath-'))) and anchor == f:
                    if named and named[0] == dst:
                        anchor = named[1]
                    else:
                        anchor = refine(dst, family_section(f,html.unescape(TAG.sub('',line))),'',nxt+' '+line)
                    reason = '可发布事实并入具名合同，保真实输入、变体、状态与度量；旧摘录号只作编辑定位。'
                if dst is None:
                    mapping.append([k,f,'remove','','',reason])
                    continue
                pending.append((k,f,dst,anchor,reason))
                blocks.append((k,i+1,f,initial,dst,anchor))
                targets[dst][anchor] += 1
                pieces[k][dst] += 1
    assert len(pathset) == 142
    assert pathset == set(PRIMARY), set(PRIMARY) - pathset
    assert set(ROWS) == {n for _,_,n,_,_ in pending}|set(PRIMARY.values()), set(ROWS) - {n for _,_,n,_,_ in pending}
    for k,f,dst,anchor,reason in pending:
        mapping.append([k,f,'section',ROWS[dst][1],anchor,reason])
    mapping.sort(key=lambda row:(row[0],row[1]))
    table(D/'opt02_b_entries.tsv','id path title question keywords conditions'.split(),(ROWS[n] for n in sorted(ROWS)))
    table(D/'opt02_b_mapping.tsv.gz','old_path old_fragment action new_path new_fragment reason'.split(),mapping,True)
    source_counts = Counter(k for k, f in seen)
    removed_counts = Counter(row[0] for row in mapping if row[2]=='remove')
    table(D/'opt02_b_page_splits.tsv',['old_path','primary','old_anchors','removed','entry_receivers_and_coordinate_counts'],
          ([p,f'E{PRIMARY[("profile" if p.startswith("profile/") else p.split("/")[1],Path(p).stem)]}',
            source_counts[p],removed_counts[p],
            ' '.join(f'E{n}={v}' for n,v in pieces[p].most_common())] for p in sorted(pieces)))
    group_rows=defaultdict(list)
    for k,f,dst,frag,_ in pending:
        group_rows[ROWS[dst][1],frag].append((k,f))
    table(D/'opt02_b_sections.tsv',['path','fragment','old_pages','old_explicit_anchors','first_editor_coordinate'],
          ([k,frag,len({x[0] for x in vals}),len(vals), '#'.join(vals[0])] for (k,frag),vals in sorted(group_rows.items())))
    print('entries',len(ROWS),'old pages',len(pathset),'old fragments',len(seen),'actions',Counter(r[2] for r in mapping))
    print('largest coordinate groups',sorted(((n,k,v) for n,c in targets.items() for k,v in c.items()),key=lambda t:-t[2])[:12])
    print('distinct target fragments',sum(map(len,targets.values())))
    print('largest old page split',max(pieces.items(),key=lambda r:len(r[1])))

if __name__=='__main__':
    main()
