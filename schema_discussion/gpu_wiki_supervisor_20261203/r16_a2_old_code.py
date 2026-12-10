"""Interpret short, complete actions/expressions in historical code examples within their original fence.
Never credit an unrecognised technical statement, or infer that an example compiled or ran.
"""
from r16_a2_core import *
from r16_b2_sites import cpp,clean
import html,ast,textwrap
from collections import defaultdict
TOP={
'layout':('programming/cute-cpp/layout-and-pipelines.md','地址、形状与线程分片','先从原 tensor/iterator 的 shape、stride、线程标识与坐标确定结果。静态布局关系不搬运数据，也不提供吞吐。'),
'pipeline':('programming/cute-dsl/layout-and-pipelines.md','流水槽、barrier 与异步完成','记录原 producer/consumer、slot、phase、group 或等待边界。发出一个异步操作不等于所有参与者已经完成；退出前还需覆盖尾部。'),
'memory':('programming/cuda-cpp/launch-and-data-movement.md','数据移动、共享访问与资源','分别核 src、dst、元素宽度、字节数、stream 和可见范围。接口/布局的名字不能代替实际 DRAM 计数。'),
'math':('programming/cuda-cpp/kernel-optimization.md','数值更新、归约和运算量','沿原式看乘加的操作数、规约位置、类型与分母。工作量估值和实际 GPU kernel 时间需要不同证据。'),
'launch':('programming/cuda-cpp/target-selection.md','启动、分派和资源上限','先分清条件是在宿主、编译器还是设备分支求值；原图/代码缺构建或运行证据时仅能说明代码表达的选择。'),
'isa':('programming/ptx/historical-techniques.md','PTX/SASS 的操作数与参与范围','按原助记符、类型后缀、地址空间、参与 warp 和实际目的寄存器查。示意拼法未独立汇编或确认相同目标时，不能充作目标指令或实测延迟。'),
'profile':('profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-capture-and-replay.md','报告窗、事件与计量','核原工具、单位、起止事件和被计的工作。只展示命令/计数表达式时需要另取对应生产报告。')}
rules=[
('pipeline',r'\b(?:mbarrier|barrier|warpgroup|cp_async|cp\.async|async_store|async_copy|fence|pipeline|producer|consumer|__syncthreads|__syncwarp|Semaphore|ClusterBarrier|tma_store_(?:wait|arrive)|arrive_and_expect_tx|wait_group|commit_group)\w*','按源参数选择参与者、等待/提交或相应 phase；读写方须操作同一槽。'),
('profile',r'\b(?:cudaEvent\w*|cudaProfiler\w*|nvtx\w*|perf_counter|time\.time|torch\.cuda\.synchronize|synchronize_stream|duration_ns|warp_stall|sm__[\w.]+|smsp__[\w.]+|dram__[\w.]+|lts__[\w.]+|l1tex__[\w.]+)\b','此动作改变或观察计时/采集窗口，保留同一 stream 和被测分子。'),
('isa',r'\b(?:ldmatrix|stmatrix|tcgen05|wgmma|mma\.sync|shfl\.sync|cuda::ptx|ld\.(?:global|shared)|st\.(?:global|shared)|cvt\.(?:rn|rz)|atom\.|redux\.sync|mov\.b|setp\.|lop3\.b|prmt\.b|shf\.|fma\.r|mul\.l|bar\.sync|__shfl_\w+|__ballot_sync|__ldg|asm\s+volatile)','保留实际操作数宽度、方向与目标守卫；看到单条指令不能推断整核完成。'),
('layout',r'\b(?:make_(?:shape|stride|layout|tensor|coord)|Shape<|Stride<|Layout<|TiledCopy|TiledMma|local_tile|logical_divide|zipped_divide|tile_to_shape|partition_[A-Z]|retile_[A-Z]|recast|swizzle|Swizzle|tensor_map|threadIdx|blockIdx|blockDim|gridDim|lane_id|warp_id|warp_idx|tile_idx|thread_idx|cta_coord|tiled_copy|row_idx|col_idx|\w+_stride)\b','以此处的实际轴、stride 或线程/块索引形成坐标；先确认完整 lane/CTA 覆盖再解释访存效果。'),
('memory',r'\b(?:cudaMem\w*|cudaFree\w*|cudaMalloc\w*|make_tiled_tma|make_tmem_copy|copy|load|store|__shared__|smem\w*|tmem\w*|ldg|buffer_load\w*|ds_read\w*|ds_write\w*|alignas|reinterpret_cast|data_ptr|copy_atom|memcpy|memset|atomicAdd)\b','按显式输入、目的对象和形状读写；对齐、资源与生命周期依原上下文。'),
('math',r'\b(?:gemm|mma|fmma|matmul|softmax|exp2?|log2?|rsqrt|sqrt|sum|max|min|scale|alpha|beta|accumulator|accum|acc|flops|bytes_per_elem|arithmetic_intensity|bandwidth|latency|ceil_div|round_up|cdiv|sum_exp|reduce|reduction)\b','工作量、缩放、累加或规约都按这里的实际分子、精度和轴求值。'),
('launch',r'\b(?:cudaLaunch\w*|cudaFunc\w*|launch|can_implement|__launch_bounds__|asm_target|arch|sm_version|__CUDA_ARCH__|cudaGet\w*|CUDART_VERSION|CUTLASS_ARCH\w*|include|dispatch|KernelSchedule\w*|cluster_shape|num_stages|block_size|num_warps|num_threads|regs_per_thread)\b','该源位置设置或选择当前入口的配置，须与此版本编译目标及实际 launch 配对。')]
def classify(t):
    for cat,rr,why in rules:
        if re.search(rr,t,re.I):return cat,why
    return None
def tidy(s):return ' '.join(s.strip().split())
def remove_comments(s):
    # These are syntax views only. Identifiers, literals, conditions and exact unaltered original fingerprints remain separately.
    return clean(s.encode()).decode(errors='replace')
def py_nodes(lines,start):
    try:tree=ast.parse(textwrap.dedent('\n'.join(lines)))
    except (SyntaxError,ValueError):return []
    out=[]
    for n in ast.walk(tree):
        if isinstance(n,(ast.Assign,ast.AnnAssign,ast.AugAssign)):
            targ=', '.join(ast.unparse(x) for x in n.targets) if isinstance(n,ast.Assign) else ast.unparse(n.target);val=ast.unparse(n.value) if n.value else ''
            expr=targ+' ← '+val;kind='赋型/赋值'
        elif isinstance(n,ast.Return) and n.value:expr='返回 '+ast.unparse(n.value);kind='返回'
        elif isinstance(n,ast.Assert):expr=ast.unparse(n.test);kind='要求该条件为真'
        elif isinstance(n,(ast.If,ast.While)):expr=ast.unparse(n.test);kind='受此判断控制的分支'
        elif isinstance(n,ast.For):expr=ast.unparse(n.target)+' ∈ '+ast.unparse(n.iter);kind='迭代域'
        elif isinstance(n,ast.Expr) and isinstance(n.value,ast.Call):expr=ast.unparse(n.value);kind='调用'
        elif isinstance(n,(ast.Import,ast.ImportFrom,ast.Pass,ast.Break,ast.Continue)):expr=ast.unparse(n);kind='来源/控制辅助'
        else:continue
        if kind in ('受此判断控制的分支','迭代域'):hi=n.body[0].lineno-1 if n.body else n.lineno
        else:hi=n.end_lineno
        out.append((start+n.lineno-1,start+max(hi,n.lineno)-1,kind,tidy(expr)))
    return out
def cpp_nodes(block,start):
    code='\n'.join(block);out=[];s=remove_comments(code);raw=('void wiki_example() {\n'+s+'\n}').encode()
    root=cpp.parse(raw).root_node;stack=[root]
    while stack:
        z=stack.pop()
        if z.start_point[0]==0 or z.end_point[0]>len(block):
            stack.extend(reversed(z.named_children));continue
        lo=start+z.start_point[0]-1;hi=start+z.end_point[0]-1
        if z.has_error:stack.extend(reversed(z.named_children));continue
        if z.type in ('declaration','expression_statement','return_statement','alias_declaration','static_assert_declaration','preproc_call','preproc_def','preproc_function_def','type_definition'):
            st=tidy(raw[z.start_byte:z.end_byte].decode(errors='replace'));out.append((lo,hi,{'static_assert_declaration':'编译要求','return_statement':'返回','alias_declaration':'关联类型','type_definition':'关联类型','declaration':'声明值/类型'}.get(z.type,'调用或更新'),st));continue
        if z.type in ('if_statement','while_statement','for_statement'):
            cond=z.child_by_field_name('condition')
            if cond:out.append((start+cond.start_point[0]-1,start+cond.end_point[0]-1,'分支/循环谓词',tidy(raw[cond.start_byte:cond.end_byte].decode(errors='replace'))))
        stack.extend(reversed(z.named_children))
    return out
def main():
    arr=defaultdict(list);old=list(rows('r16_scope_max2_old_tasks.tsv.gz'))
    prev={r['r13_line'] for r in rows('r16_a2_old_signed.tsv.gz') if r['witness']!='r16_a2_old_code_dispositions.tsv.gz'}
    for r in old:
        if r['r13_id'] in prev or r['input_shape']!='代码围栏内分片':continue
        arr[r['path'],int(r['fence_start']),int(r['fence_end']),r['fence_language']].append(r)
    prep=defaultdict(lambda:defaultdict(list));members=[];proof=[]
    for (p,fs,fe,lang),records in arr.items():
        if not fs or fe<=fs or lang.startswith('未闭合') or lang.lower() in ('bash','yaml','mojo','mlir','ini'):continue
        bl,ss=original('@old',OLD,p);block=ss[fs:fe-1];j='\n'.join(block)
        if len(j)>13000 or re.search(r'@triton\.jit|@gluon|\btl\.(load|store|dot)|@flyc\.jit|CVE-\d|trampoline|shellcode',j,re.I):continue
        st=py_nodes(block,fs+1) if lang.lower() in ('python','py') else cpp_nodes(block,fs+1)
        if not st and lang=='':st=py_nodes(block,fs+1)
        for r in records:
            n=int(r['start']);h=int(r['end']);orig='\n'.join(ss[n-1:h]);secure=remove_comments(orig)
            loct={k for k,l in enumerate(secure.splitlines(),n) if l.strip().strip('(){}[];,\\ \t') and not l.strip().startswith(('# ','#\t'))}
            vals=[];touched=set();valid=True
            for a,b,t,ex in st:
                if a>h or b<n:continue
                if len(ex)>450 or '...' in ex:valid=False;break
                label=classify(ex); 
                if not label:
                    if t=='来源/控制辅助' and re.match(r'^(?:pass|break|continue|import (?:math|torch|numpy|cutlass)|from (?:torch|cutlass|math|numpy))',ex):
                        touched.update(range(a,b+1));continue
                    valid=False;break
                cat,why=label;vals.append((a,b,t,ex,cat,why));touched.update(range(a,b+1))
            if not vals or not valid or not loct.issubset(touched):continue
            cate=vals[0][4];page,title,guidance=TOP[cate];hdr=r['heading_path'].split(' / ')[-1];anc='old-expr-'+digest(p+str(n)+r['source_sha256'])[:13];ad=page+'#'+anc
            ctx='；'.join(dict.fromkeys(v[5] for v in vals));ex='；'.join(t+' '+html.escape(x).replace('|','&#124;') for _,_,t,x,_,_ in vals)
            prep[page][(Path(p).stem,hdr)].append('| <a id="'+anc+'"></a>'+ex+' | '+ctx+' | [原例]('+ref('@old',OLD,p,n,h)+') |')
            members.append((r['r13_id'],p,bl,n,h,r['source_sha256'],READ,ad,'完整可解析的旧示例语句按实际条件/源操作数/结果表达；没有给出完整构建与运行时作为原教学示意。',ref('@old',OLD,p,n,h)))
            proof.append((r['r13_id'],p,bl,fs,fe,digest(j),lang,n,h,json.dumps(vals,ensure_ascii=False),ad))
    for pg,sections in prep.items():
        text='按原问题选择示意。下表把一个可解析语句中的实际赋值、谓词、内存或数据流动作列在一起；局部表达式可以按所列轴和参与者复算。源例可能省略 include、构建参数或运行输入，因而不能用作新目标的已执行证书。'
        for (doc,hdr),ls in sections.items():text+='\n\n<details>\n<summary>'+html.escape(doc)+' · '+html.escape(hdr)+'</summary>\n\n| 原例的具体关系 | 如何应用 | 证据 |\n|---|---|---|\n'+'\n'.join(ls)+'\n\n</details>'
        wiki_section(pg,'old-executable-relationships','这些旧例里的输入、结果和控制关系能够复核到哪一步？',text)
    save('r16_a2_old_code_dispositions.tsv.gz','r13_line path blob lo hi sha256 status primary reason source_url',members)
    save('r16_a2_old_code_evidence.tsv.gz','r13_line path blob fence_first fence_last fence_sha256 language lo hi syntax_relations primary',proof);print(len(members))
if __name__=='__main__':main()
