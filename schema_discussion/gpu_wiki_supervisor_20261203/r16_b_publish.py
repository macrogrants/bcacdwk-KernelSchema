"""Install the reviewed R15 reader layer and join sections split by insertion at a table cell."""
from pathlib import Path
import csv, hashlib, re
D=Path(__file__).resolve().parent
W=D.parent.parent/'gpu_wiki'
S=D/'r15_stage/gpu_wiki'
rev='e8ecfad75b44d1ad56264f5001d877e9e47fe080'
old='ebce3d754c46287d8008352c0a012b12f4f0651c'
def stable(repo,commit,file,lo,hi):
    return f'https://github.com/{repo}/blob/{commit}/{file}#L{lo}-L{hi}'
def repair(lines):
    changes=[]
    # The old writer cut a row immediately before an inline HTML anchor, and inserted a standalone block.
    while True:
        found=False
        for end,line in enumerate(lines):
            if not (line.startswith('<a id="') and line.endswith('|') and ' |' in line):continue
            for start in range(end-1,-1,-1):
                if not lines[start].startswith('|') or not lines[start].endswith('|') or lines[start+1].strip(): continue
                table_head=start-1
                while table_head>=0 and lines[table_head].startswith('|') and not re.fullmatch(r'\|[|:\- ]+\|',lines[table_head]): table_head-=1
                if table_head<0 or not re.fullmatch(r'\|[|:\- ]+\|',lines[table_head]): continue
                # Only an actual missing suffix with the expected number of cell boundaries may be moved.
                cols=lines[table_head].count('|')
                full=lines[start]+' '+line
                if len(re.findall(r'(?<!\\)\|',full)) != cols:continue
                nextrow=end+1
                while nextrow<len(lines) and lines[nextrow].startswith('|') and not re.fullmatch(r'\|[|:\- ]+\|',lines[nextrow]): nextrow+=1
                insert=lines[start+1:end];rows=[full]+lines[end+1:nextrow]
                lines[start:nextrow]=rows+['']+insert
                changes.append((start+1,end+1,cols-1,line.split('</a>')[0][7:]))
                found=True;break
            if found:break
        if not found:break
    return lines,changes

def publish():
    results=[]
    for r in csv.DictReader((D/'r15_b_publication.tsv').open(),delimiter='\t'):
        f=r['path'];s=(S/f).read_bytes();assert hashlib.sha256(s).hexdigest()==r['sha256']
        lines,fix=repair(s.decode().splitlines());out=W/f;out.parent.mkdir(parents=True,exist_ok=True)
        out.write_text('\n'.join(lines).rstrip()+'\n')
        results.extend((f,*z) for z in fix)
    with (D/'r16_b_table_repairs.tsv').open('w') as o:
        w=csv.writer(o,delimiter='\t',lineterminator='\n');w.writerow(('page','prefix_line_before_edit','suffix_line_before_edit','columns','first_anchor'));w.writerows(results)
    print('rejoined',len(results))
def section(page,tag,title,body):
    f=W/page;s=f.read_text();assert 'id="'+tag+'"' not in s;f.write_text(s.rstrip()+'\n\n<a id="'+tag+'"></a>\n\n### '+title+'\n\n'+body.strip()+'\n')
def write():
    v='programming/cute-cpp/hopper-mma-operands.md';p='include/cutlass/epilogue/fusion/sm90_visitor_tma_warpspecialized.hpp'
    src=lambda a,b:stable('NVIDIA/cutlass',rev,p,a,b)
    hs=lambda p,a,b:stable('alibaba/atrex-kernel-agent',old,'gpu-wiki/docs/'+p,a,b)
    section(v,'visitor-static-edges','SM90 epilogue 能否在运行时决定节点依赖',f"""从节点到其子节点编号的边表由类型 `EdgeTuple` 编码。将两个节点按拓扑顺序记作 0、1，0 读取片段，1 消费 0 并给出返回值，可以用 `cute::tuple<cute::seq<>, cute::seq<0>>` 表示两个子表。第一个为空是因为节点 0 没有子节点。把静态索引换成可写的 `int` 会触发 `is_static_v<EdgeTuple>`。这是模板实例化条件，无法只靠运行时检查修复。[定版类型与断言]({src(814,823)})""")
    section(v,'visitor-node-rank','三个依赖索引、两个节点，顶层 rank 如何计数',f"""顶层每个子表描述一个节点的输入，`cute::rank(EdgeTuple{{}}) == sizeof...(Ops)`。对两个节点仅给一个子表，即使其中有两个索引，也会拒绝。顶层给两个子表才通过这道门。执行访问时按当前节点的子表取先前片段，所以排好拓扑序后另核各索引指向已产生的结果。最后一项作为主输出返回。[边表的定义]({src(814,824)}) · [中间节点缓存和输出]({src(835,868)})""")
    section(v,'visitor-min-nodes','只有一个叶节点时怎么选 visitor',f"""即使给单节点配好一个静态空子表，`sizeof...(Ops) > 1` 仍会拒绝这个 `Sm90TopologicalVisitor`。两个节点与静态的两个子表满足这里的三道基础门禁。纯叶操作可直接用相应操作的回调。选择融合的写回路径还应核每个操作的输入、输出类型和资源。[节点数限制]({src(819,825)})""")
    section(v,'split-tree-aux','一个公共输入怎样同时写激活前 Aux 和激活后 D',f"""在 `Sm90SplitTreeVisitor<InputTree, OutputTree, AuxOutTrees...>` 中，回调先用 accumulator 与当前 epilogue 坐标算出一份 `frg_input`，再把同一片段分别传给各个辅助树和主输出树。辅助树的访问依靠副作用输出，返回给上层的是主树的结果。令共享树给出的 Z 为 [−2, 3]，辅助树写 Z，主树取 ReLU，则 Aux=[−2, 3]、D=[0, 3]。若两者都是 [0, 3]，检查辅助存储是否接到了激活之后。固定头的辅助回调次序和返回下标可以独立复核。[SM90 回调]({src(770,796)}) · [历史原章中的双输出用例]({hs('nvidia/common/ref-docs/cutedsl/cutlass-epilogue-visitor-tree.md',365,389)})""")
    section('programming/cuda-cpp/kernel-optimization.md','fixed-work-speedup','只加速 kernel 时，端到端时延最多能降低多少',f"""先在同一个固定工作量、同一端到端窗量出可加速部分占基线时间 P。设这部分局部加速 N 倍，其余时间不变，新的归一化时长为 (1−P)+P/N，总加速为其倒数。P=0.9 时，局部 2 倍给全程约 1.82 倍，局部 8 倍给约 4.71 倍，即使该段耗时趋零，全程也最多 10 倍。copy、排队或通信留在未加速的 10% 时，应在原端到端窗重新测它们随改动的变化。若随处理器数增加输入规模，分母已改变。弱扩展的并行部分占比取自扩容后的运行，按该模型算 S=N−(1−P)(N−1)，不可直接套用固定工作量的 P。[旧章的两个模型]({hs('generic/ref-docs/gpu-application-optimization.md',5,21)})""")
    section('programming/cuda-cpp/grouped-tile-scheduling.md','problem-visitor-boundary','跨 GEMM 边界时哪个 tile 属于本 CTA',f"""在旧 grouped `ProblemVisitor` 的轮转循环中，CTA 的工作序号从 `blockIdx.x` 开始，`advance(gridDim.x)` 跳至下一轮。三个 GEMM 若各有 2、5、1 个 tile，前缀为 [0,2,7,8]。gridDim.x=3 时，CTA 1 取全局编号 1、4、7，依次是问题 0 的局部 1、问题 1 的局部 2、问题 2 的局部 0。判断采用左闭右开区间，因此全局编号 7 已转到最后一组，8 结束。随后按该 GEMM 的排布拆局部 M/N 坐标。[调度逻辑与查找]({hs('nvidia/common/ref-docs/cutedsl/cutlass-tile-scheduling.md',227,250)}) · [CUTLASS 轮转算法]({stable('NVIDIA/cutlass',rev,'media/docs/cpp/grouped_scheduler.md',37,91)})""")
    section('programming/cuda-cpp/attention-measurement-windows.md','by-original-device','同一份示例里怎样找到原设备和同窗输入','FlashInfer 的 B200 样例按运行例程、backend、形状和计时模式查。LeetCUDA 输出中同名 attention 可能来自不同设备，分别读各原设备的命令和作者窗口。[B200 FlashInfer](../../microbench/nvidia/B200/flashinfer-operator-windows.md) · [L20 attention](../../microbench/nvidia/L20/attention.md) · [RTX 3080 Laptop attention](../../microbench/nvidia/RTX-3080-Laptop/attention.md)')
    f=W/'README.md';s=f.read_text().rstrip();f.write_text(s+'\n\nSM90 融合 epilogue 要同时写 Aux 与 D 时，可按节点的输入和输出逐个试算，再核静态边表。分组 GEMM 改 CTA 数时，可手算跨问题的预期 tile。[双输出与静态边表](programming/cute-cpp/hopper-mma-operands.md#split-tree-aux) · [分组边界](programming/cuda-cpp/grouped-tile-scheduling.md#problem-visitor-boundary) · [端到端时延上界](programming/cuda-cpp/kernel-optimization.md#fixed-work-speedup)\n')
if __name__=='__main__':publish();write()
