from r15_b_publish_reader_conditions import *
from r15_b_release_benchmark_review import page_name
from r03_b_source import g
def run():
    out=allrows('r15_b_release_reader_history.tsv')
    state=DSLOPS
    place(state,'ring-phases','两级环形 pipeline 在重用第 0 槽时应等哪个 phase？',
          '固定 CuTe DSL 的 make_pipeline_state 将 producer 起于 (index,phase)=(0,1)，consumer 起于 (0,0)。每次 advance 先加 index，达到 stages 才回到 0 并异或 1。两级时 producer 依次 (0,1)、(1,1)、(0,0)、(1,0)，consumer 对应 (0,0)、(1,0)、(0,1)、(1,1)。错把 slot index 当 phase 会在第二次访问同一槽时等错世代；还要配对 producer 提交与 consumer 释放。'+orig(cut,'python/CuTeDSL/cutlass/pipeline/helpers.py',823,850,'advance 与翻相')+' · '+orig(cut,'python/CuTeDSL/cutlass/pipeline/helpers.py',896,919,'初始状态')+'。',[356])
    place(DSLOPS,'bias-and-loss','非方形输出怎样查融合 bias 的广播方向？交叉熵可选梯度又怎样验？',
          '固定 QuACK 的 RowVecLoad 长度为 N、沿 M 广播；ColVecLoad 长度为 M、沿 N 广播。取 2×3 的零矩阵，同时加 row=(1,2,4) 和 col=(10,20)，应得两行 (11,12,14)、(21,22,24)。原实现 N-major 的 col 向量可跨连续 epi_n 重用。'+orig('reference-projects/quack','quack/epi_ops.py',384,409,'实际维度及寄存器复用')+'。\n\n对不加类别权重的单行 logits=(0,ln 3)，target=1，loss=ln(4/3)，dx=(1/4,−1/4)。该发行版求 lse 后单独处理 ignore 与 target_weight，可按需写出 lse 与 dx。online 分支会依据 mdX 是否为空选择是否返回 exp_x；因此仅凭“需要梯度”不能断言一定走双遍。'+orig('reference-projects/quack','quack/cross_entropy.py',205,238,'两种归约与实际 loss')+' · '+orig('reference-projects/quack','quack/cross_entropy.py',240,264,'可选梯度与忽略行')+'。',[369,370])
    place(select,'old-sf-store','B200 的 128×128 MXFP8 量化例怎样写出 512 B scale？',
          '按作者示例，每 CTA 读一块 128×128 个 FP16/BF16，写相同形状的 FP8 payload 和 512 B 的 scale。scale 的 CuTe layout 为 ((32,4),4):((16,4),1)。对逻辑行 r 和行内元素 k，线性地址为 16×(r mod 32)+4×⌊r/32⌋+k，0≤r<128、0≤k<4。r=1 的起始 byte 是 16，r=32 是 4。全 512 个位置恰各访问一次。先在 shared 按目标次序整理，再作线性写回，比把 scale 当普通行主序更容易验证正确性；这一布局属于该量化例。'+internal('mxfp8-b200-high-performance-memory-bound-kernel.md','38–51、95–120'),[300])
    place('programming/cute-dsl/historical-techniques.md','implicit-conv-axes','卷积 fprop 与 wgrad 的隐式 GEMM 究竟沿哪个轴归约？',
          '旧文的 fprop 将 batch 与输出空间折到 i=q+Q(p+Pn)，GEMM 的 M=NPQ、N=输出通道、K=RSC。原示例的规约坐标是 s+S(r+R×c)。例如 P=2、Q=3、n=1、p=0、q=2，得 i=8；R=2、S=3、c=1、r=1、s=2 得 11。空间下标还须按卷积 stride/padding/dilation 映回有效输入。wgrad 固定一个滤波权重后跨 NPQ 收集梯度；若两个空间位置对它分别贡献 2 和 5，按空间 split 的结果须再合为 7。'+internal('cutlass-conv-implicit-gemm.md','48–66、295–306'),[360])
    assert {16*(r%32)+4*(r//32)+k for r in range(128)for k in range(4)}==set(range(512))
    assert (2+3*(0+2*1),2+3*(1+2*1))==(8,11)
    for i,v in topics.items():
        for primary,title in v:
            if not any(x['history_id']==f'H{i:03d}' and x['primary']==primary for x in out):out.append({'history_id':f'H{i:03d}','primary':primary,'question':title})
    dump('r15_b_release_reader_history.tsv','history_id primary question',([x['history_id'],x['primary'],x['question']]for x in out))
    repo='reference-projects/cuLA';f='BENCHMARK_H200.md';rows0=allrows('r03_b_cula_author_rows.tsv');known={r['R3_line']for r in allrows('r15_b_release_cula.tsv')};p=POOL/repo;l=g(p,'show','HEAD:'+f).decode().splitlines();labels=defaultdict(list);extra=[]
    for i,r in enumerate(rows0,2):
        if r['source']!=f or 'KDA Fused Forward' not in r['operator_and_regime']:continue
        n=int(r['row']);val=dict(s.rsplit('=',1)for s in r['measures_with_original_column_labels'].split(' | '));v=val['cuLA Fused (ms)'];base=val['FLA Triton (ms)'];assert v in l[n-1] and base in l[n-1]
        c=r['config'];m=re.fullmatch(r'B=(\d+), T=(\d+)',c)
        if m:key='固定 B='+m[1];x='T='+m[2]
        else:
            m=re.fullmatch(r'Config=(\w+) (\d+)seqs T=(\d+) (\[[^]]+\]) avg=(\d+)',c);assert m,c;key=f'变长 {m[2]} 请求，总 T={m[3]}，平均 {m[5]}';x=m[1]+' '+m[4]
        labels[key].append((x,base,v,n));extra.append((str(i),page_name+'#h200-fused-kda','同 H200 实测 regime 的 fused 与作者参考槽分别保留，依真实长度分布解释'))
    assert len(extra)==28
    cols=[[k,'；'.join(x+' → '+b+'/'+v for x,b,v,n in vs),orig(repo,f,min(z[-1]for z in vs),max(z[-1]for z in vs),'原表')]for k,vs in labels.items()]
    place(page_name,'h200-fused-kda','H200 的 KDA fused forward 对短序列和长序列收益相同吗？',
          'cuLA 作者 H200、BF16、H=64、D=128 这份表给出相同输入下 FLA 参考和 fused 候选的毫秒数。固定 B=1 时，T=512 为 0.556/0.224，T=16384 为 3.576/3.492。变长时序列总长相同，分布仍会改变候选时长；每个工况保留最短和最长请求。比较仅适用于此作者的实现和时窗。\n\n'+table(['实际输入','工作量 → 参考 / fused (ms)','固定原表'],cols))
    dump('r15_b_release_cula_tail.tsv','R3_line primary basis',extra)
if __name__=='__main__':run()
