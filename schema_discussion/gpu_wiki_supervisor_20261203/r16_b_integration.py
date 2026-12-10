from r16_b_common import *
def install():
    import shutil
    shutil.copyfile(D/'r16_a_unnamed-windows.md',W/'programming/cuda-cpp/operator-timing-comparisons.md')
    append('programming/cuda-cpp/attention-measurement-windows.md','operator-timers','怎样比较未披露原卡的算子时间','同一作者日志中的形状、输出类型、热身与计时边界相符时，可以比较实现差异。各工况给出实际命令或脚本、输出行和原卡披露状况。[逐算子、逐形状的计时](operator-timing-comparisons.md) · [RTX 4090 的 attention](../../microbench/nvidia/RTX-4090/attention.md) · [L20 的 SGEMM](../../microbench/nvidia/L20/sgemm-windows.md)')
    append('programming/cuda-cpp/kernel-optimization.md','author-kernel-timers','改动访存向量宽度会不会改变同一个算子的结果','先按相同归约类型、输出 dtype 和形状选同一窗口，再用参考值核保真。原脚本的同步方式和计时迭代决定可以比较的部分。[点积、归约、转置等的作者对照](operator-timing-comparisons.md)')
    dest='programming/cute-cpp/hopper-mma-operands.md';fname=W/dest
    phrase='本版用 nvcc 13.1.115、目标 sm_90a 仅编译最小宿主可见模板：双节点静态边表成功，动态 int、单子表配双节点、单节点分别命中上述三个断言。'
    s=fname.read_text()
    if phrase not in s:s=s.replace('选择融合的写回路径还应核每个操作的输入、输出类型和资源。','选择融合的写回路径还应核每个操作的输入、输出类型和资源。'+phrase);fname.write_text(s)
    # Remove filename ambiguity in historical section citations. Match the row's own basename, range, and original parent.
    routes=defaultdict(list)
    for r in records('r15_b_release_history.tsv'):
        if r['primary']:routes[r['primary'].split('#')[-1]].append(r)
    for f in (W/'programming').glob('*/historical-techniques.md'):
        out=[]
        for line in f.read_text().splitlines():
            t=re.search(r'<a id="(history-[^"]+)".*?`([^`]+?\.md)@(\d+)-(\d+)`',line)
            if t:
                candidates=[r for r in routes[t[1]] if Path(r['original_path']).name==t[2] and r['line_interval']==t[3]+'-'+t[4]]
                paths={r['original_path'] for r in candidates}
                if len(paths)==1:
                    src=stable('alibaba/atrex-kernel-agent',old,paths.pop(),t[3],t[4]);orig=t[2]+'@'+t[3]+'-'+t[4];line=line.replace('`'+orig+'`',f'[原章 {t[3]}–{t[4]} 行]({src})')
            if '末列给文件名及行' in line:line='历史原章链接固定在 atrex-kernel-agent 的提交 `'+old+'`，按原资料的受众回查。'
            out.append(line)
        f.write_text('\n'.join(out)+'\n')
if __name__=='__main__':install()
