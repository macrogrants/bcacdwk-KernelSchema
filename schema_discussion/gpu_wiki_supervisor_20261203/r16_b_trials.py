"""Check the reader answers against native contracts and numerical controls without a device launch."""
from r16_b_common import *
from fractions import Fraction
from bisect import bisect_right
def run():
    baseline=list(records('r16_b_visitor_probe.tsv'));assert [z['exit'] for z in baseline]==['0','2','2','2']
    rs=[]
    def trial(q,path,words,ind):
        p,anchor=path.split('#');page=(W/p).read_text()
        bit=page.split('<a id="'+anchor+'"></a>',1)[1];m=re.search(r'\n<a id="[^"]+"></a>\n',bit)
        if m:bit=bit[:m.start()]
        for w in words:assert str(w) in bit,(q,w,path)
        rs.append((q,path,hash_text(bit),ind,'通过'))
    h='programming/cute-cpp/hopper-mma-operands.md#';k='programming/cuda-cpp/kernel-optimization.md#';g='programming/cuda-cpp/grouped-tile-scheduling.md#'
    trial('静态边表换动态 int',h+'visitor-static-edges',['is_static_v<EdgeTuple>','int'],'nvcc --std=c++17 -arch=sm_90a，真正实例化固定模板；该负例退出 2')
    trial('两节点只给一个子表',h+'visitor-node-rank',['sizeof...(Ops)','两个子表'],'同一模板 rank 断言拒编；合法两节点静态边表退出 0')
    trial('一节点加一个空子表',h+'visitor-min-nodes',['sizeof...(Ops) > 1','单节点'],'同一模板节点数断言拒编')
    Z=[-2,3];assert list(Z)==[-2,3] and [max(0,v) for v in Z]==[0,3]
    trial('同一中间 Z 的两个写口',h+'split-tree-aux',['Aux=[−2, 3]','D=[0, 3]','副作用'],'原固定 visitor 的 InputTree 参数与 Aux/Output 实际调用顺序，符号输入手算')
    p=Fraction(9,10);t=[float(1/((1-p)+p/n)) for n in (2,8)];assert [round(v,2) for v in t]==[1.82,4.71]
    trial('固定端到端时窗的上界',k+'fixed-work-speedup',['1.82','4.71','10 倍'],'按 P=9/10 有理数重算；10 来自 1/(1-P)')
    ends=[0,2,7,8];sel=[(bisect_right(ends,v)-1,v-ends[bisect_right(ends,v)-1]) for v in range(1,8,3)];assert sel==[(0,1),(1,2),(2,0)]
    trial('不等长 GEMM 的轮转边界',g+'problem-visitor-boundary',['1、4、7','问题 2 的局部 0'],'左闭右开区间独立复算含末组首 tile')
    trial('没有 K 工作的规约单元',g+'stream-k-reduction-unit',['count=0','K_idx=4','is_separate_reduction'],'重开固定 sm90_tile_scheduler_stream_k.hpp，核 separate 与 final split 的返回式')
    r=list(records('r16_b_selector_replay.tsv'));assert len(r)==10
    trial('sparse Q=128 和 160 会给同一个 M 吗','programming/cute-dsl/operator-entry-points.md#sm90-backward-shapes',['0/0；128 | 64×128','0/0；160 | 80×128','2/2/1'],'原 host 选择函数 10 个分支输入，不执行 FlashAttention GPU kernel')
    trial('Q 与 KV 头数不同的 dK 临时缓冲','programming/cute-dsl/operator-entry-points.md#sm90-backward-grad-dtype',['FP32','FP16 或 BF16','dKaccum'],'核 FlashAttention _check_type 的 qhead_per_kvhead 正反两路')
    trial('无 C 时缺几个寄存器','programming/cute-dsl/layout-and-pipelines.md#gather-register-release',['10,752','11,264','512'],'48×96+48×128 与 88×128 独立求差；作者的静态 STL/LDL 口径保留')
    trial('RTX5060 的第二小究竟在哪一层','profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-capture-and-replay.md#rtx5060-rms-pingpong',['七次','3.441 / 3.444','3.338 / 3.339'],'逐行比 QuACK docs/sm120_ncu_profiling.md 的四个 tile/pingpong 组合，核两级统计')
    trial('无法归到源代码行的停顿样本','profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-capture-and-replay.md#pc-counters-or-timed-samples',['89','out-of-cubin','100'],'100−4−7，用原 helper 的两条守恒断言分别验')
    trial('DSL 交换两轴、分组与选一轴的区别','programming/cute-dsl/layout-and-pipelines.md#dsl-mode-selection',['(4,2)','((2,3),4)','给 3'],'以相同 (2,3,4) 输入，按 CUTLASS select、group_modes 的闭开区间与 size 单 mode 三种原接口分别重算')
    assert 17226318080+5102848==17231420928
    trial('一次 LDGSTS 的全局 DRAM 字节与 ns','profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-async-copy.md#traffic-window',['17,226,318,080','5,534,048','3,113.710'],'独立复算 (17,226,318,080+5,102,848)/5,534,048；首个 campaign 的三份报告仍在同一张表')
    dump('r16_b_reader_trials.tsv','question primary section_sha256 independent_evidence result',rs)
    print('trials',len(rs))
if __name__=='__main__':run()
