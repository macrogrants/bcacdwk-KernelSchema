"""Verify independent study conditions at the authored rows, including equal mirrors."""
from r16_a_research import *
import sqlite3,tempfile
bmap={}
def reg(r,p,ns,adr):
    for n in ns:bmap[(r,p,n)]=adr
def tableparts(l):return [s.strip().replace('**','').replace('`','') for s in l.strip(' |').split('|')]
def run():
    ff='reference-projects/LeetCUDA/ffpa-attn';rev[ff]=locks[ff]['sha'];remote[ff]=locks[ff]['url'].removeprefix('https://github.com/').removesuffix('.git')
    assert 'Apache License' in ' '.join(source(ff,'LICENSE')[1][:5]);rights[ff]='Apache-2.0'
    fp='bench/README.md';fp2='docs/bench/README.md';aa=source(ff,fp)[1];bb=source(ff,fp2)[1]
    page='microbench/nvidia/H200/ffpa-attention.md'
    body=['# H200 · FFPA 用 CuTe DSL 对照 SDPA 的前向和反向','', '同一 H200 原表用 PyTorch 2.11、CUDA 13.0、D=512，同时报告 FP16 和 BF16。TFLOP/s 的分子只计作者定义的 attention 主矩阵乘，前向和反向各自求速率；LeetCUDA MMA 的默认分子另计 softmax 等操作。每格依次是 FFPA 和 SDPA 的平均或汇总口径按作者报告的时间（ms）、主矩阵乘速率（TFLOP/s）及作者给的 SDPA/FFPA 倍数。原表没有每行的重复次数与离散度。','',
          '<a id="ffpa-metric"></a>','', '8K 的 FP16 self-attention 前向是 11.42 对 33.10 ms；反向是 48.67 对 239.57 ms。8K 的 BF16 GQA 前向为 10.92 对 32.52 ms。non-aligned 使用 8191 或 16383 的实际长度，复现时须同时核 batch、head 数与 mask。','',link(ff,fp,18,24,'作者环境与分母')+' · '+link(ff,'LICENSE',1,4,'FFPA Apache 2.0')+' · [H200 卡档](../../../hardware/nvidia/H200_hardware_datasheet.md) · [各实现计时口径](../../../'+ATTP+'#laptop-stages)','']
    for ph,lo,hi,title in [(67,71,80,'8K 前向'),(82,86,95,'8K 反向'),(97,101,110,'16K 前向'),(112,116,125,'16K 反向')]:
        body+=['## '+title,'',*mdtable(['输入','精度','Q / KV 长度','FFPA / SDPA (ms)','FFPA / SDPA (TFLOP/s)','速度比'])]
        assert aa[ph-1]==bb[ph-1] and 'CuTeDSL, NVIDIA H200' in aa[ph-1]
        for n in range(lo,hi+1):
            assert aa[n-1]==bb[n-1];cols=tableparts(aa[n-1]);tag='ffpa-'+str(n)
            cols[0]='<a id="'+tag+'"></a>'+cols[0];cols[3]=cols[3].removesuffix(' ms');cols[4]=cols[4].replace('T','');body+=['| '+' | '.join(cols)+' |']
            for p in (fp,fp2):reg(ff,p,[n],page+'#'+tag)
        body+=['',link(ff,fp,ph,hi,'作者表与具体形状')+' · '+link(ff,fp2,ph,hi,'同版文档的同窗'), '']
    for p in (fp,fp2):reg(ff,p,[20],page+'#ffpa-metric')
    # The operator page is supplemental and only created in this module.
    dest=W/page;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_text('\n'.join(body).replace('FFPA 和 SDPA 的平均或汇总口径按作者报告的时间','FFPA 和 SDPA 各自的报告时间').strip()+'\n')
    inject('hardware/nvidia/H200_hardware_datasheet.md','[H200 的 FFPA 前向和反向窗口](../../'+page+'#ffpa-metric)','ffpa-attention.md')
    p='AI/hadamard_roofline_analysis.md';s=source(A,p)[1]
    com='作者对 N=2ᴸ 的每行计 N×L 个加减，BF16 输入输出共搬 4N B。假定 SM-local 屋顶 128 B/clk/SM。每个 staged shared 交换要 8N B；8K/16K 的尾部直接写回使 S=2，32K 下 S=3。旧 shuffle-heavy 路径需 48N B，每个点的预测取 GMEM、SM-local 等上界的最小值。'
    for j,card in enumerate(('A100-SXM-80GB','H100-SXM','B200','RTX-5090')):
        ch='hardware/nvidia/'+card+'_hardware_datasheet.md';pieces=[]
        ns=[48+j,179+j,199+j,263+j]
        vals=[tableparts(s[n-1]) for n in ns];v=vals[0]
        pieces.append(f'该模型对 {v[0]} 取 {v[1]} SM、{v[2]}、GMEM {v[3]}，即 {v[4]} B/clk/SM；全设备 SMEM 估计 {v[5]}，SMEM/GMEM={v[6]}。')
        for k,title in [(1,'staged-SMEM'),(2,'旧 shuffle-heavy')]:pieces.append(title+' 在 N=8K、16K、32K 的预测依次为 '+' / '.join(vals[k][1:])+' op/clk/SM；标签指出限制该点的资源。')
        pieces.append('同顺序预测速度比为 '+' / '.join(vals[3][1:])+'。这些是模型结果，真实时间还受驻留、依赖和末段可行性影响。')
        adr=attach(ch,'quack-hadamard-roof','Hadamard 屋顶随最后一次 shared 交换怎样变化？',com+' '+''.join(pieces),A,p,42,266);reg(A,p,ns+([268] if j==2 else []),adr)
    ch='microbench/nvidia/H100/memory.md'
    desc='H100 SXM，M=16,384、N=32,768、BF16，动态 shared 每 CTA 132 KB，使各方案均为 1 CTA/SM。每行按 EPT（每线程元素数）的真实时窗比较。\n\n'
    desc+='| EPT | 线程/CTA、寄存器/线程 | 平均活跃 warp / 上限 | 有效 S | DRAM 峰值占比、GB/s | long_scoreboard、mio_throttle |\n|---|---|---|---|---|---|\n'
    for n in (284,285,286):
        v=tableparts(s[n-1]);desc+='| '+' | '.join([v[0],v[1]+'、'+v[2],v[3],v[4],v[5]+'、'+v[6],v[7]+'、'+v[8]])+' |\n'
    desc+='\n在另一组 GPU 7 的测量中，torch.clone 的 BF16、FP32 有效带宽为 3,003、3,029 GB/s，即 89.6%、90.4% 的 3,350 GB/s 单向 HBМ 峰值。默认 EPT=32 的 Hadamard 分别为 2,530、3,005 GB/s，约为对应 clone 的 84.2%、99.2%，每行每 SM 多 1.08、0.09 µs。\n\n重测 EPT=32/64/128、清理 JIT cache 后，BF16 各为 2,529/2,006/2,147 GB/s，每行每 SM 超出 clone 的时间为 1.07/2.85/2.28 µs；FP32 为 3,005/2,998/2,982 GB/s，差 0.08/0.11/0.17 µs。此时 BF16 的 EPT=64 未通过 tail-direct 条件，用 S=3；较早主动关闭 tail 时得 2,002 GB/s，原先开启 tail 的 2,102 GB/s 则属旧窗。将 BF16 copy_vecsize 改为 4 的另一次实验是 2,486 对基线 2,519 GB/s。作者规划的 persistent CTA 加 cp.async 预取目标 ≥2,900 GB/s 仍是改造目标。'
    adr=attach(ch,'quack-hadamard-ept','H100 上减少一次 shared 交换，为何整核反而慢？',desc.replace('HBМ','HBM'),A,p,275,401)
    reg(A,p,[284,285,286,307,325,326,337,338,340,350,351,352,353,372,379,400],adr)
    p='AI/sm120_hardware.md';s=source(A,p)[1];ch='hardware/nvidia/RTX-5090_hardware_datasheet.md'
    adr=attach(ch,'quack-sm120-limits','QuACK 的 RTX 5090 reduction 何时受 shared memory 限制？','作者的 SM120 实例列 170 SM、32 GB GDDR7、约 1.8 TB/s；每 block 99 KB shared。cluster 尺寸 1/2/4/8 对应作者查询的 max_active_clusters 170/85/41/19。该库的 warp MMA 用 32 线程和 16×8×16 的 MmaF16BF16Op，经 ldmatrix 从 SMEM 读入寄存器。原表中，1 张量归约的 FP32 最大 N 为 131072、BF16 标为 unlimited（只限此实现的表项）；两张量归约为 65536/131072；双张量、双 stage 的 RMSNorm backward 为 32768/65536。先按每 CTA 动态 shared 验证目标路径，再调整 FP32 的 cluster 阈值。',A,p,3,68)
    reg(A,p,[4,5,17,24,60,64,65,66,68],adr)
    p='AI/global_memory_coalescing_notes.md';s=source(A,p)[1];ch='microbench/nvidia/H100/memory.md';body=(W/ch).read_text()
    num=[*range(99,103),*range(116,122),*range(145,152),*range(179,189)]
    for n in num:
        v=tableparts(s[n-1]);matches=[x for x in body.splitlines() if f'global_memory_coalescing_notes.md L{n}]' in x];assert len(matches)==2,(n,len(matches))
        assert any(v[-1]+' useful GB/s' in x for x in matches) and any(v[-2]+' ms' in x for x in matches)
        reg(A,p,[n],' | '.join(ch+'#'+re.search(r'<a id="([^"]+)"',x)[1] for x in matches))
    adr=attach(ch,'quack-warp-regions','sector 数相同的地址映射为何还能有不同时长？','H100 80 GB HBM3，streaming、8192 次迭代、3 次热身、5 次重复。warp 负载量以 requested bytes / time 计。A/B/C 保留较连续的 stream；D 向更多独立区域扇出，即使 sector、half-line、line 计数相同，作者观察约慢 8%。J_16pages 会跨迭代改变每个 4 KiB 页内的 sector 偏移。store 的 128 线程置换都写相同 2 KiB 数据，identity 让相邻八个线程写同一个 128 B line。sector_striped 虽使相邻线程对覆盖 32 B，各八线程却跨四条 line，较 identity 约慢 8%。各块总 sector 数、warp 计数和地址顺序分别保留。计数器权限受限时，实际 DRAM 事务次数仍未验证。',A,p,28,209)
    reg(A,p,[28,54,78,128,131,195,197,209],adr)
    conn=sqlite3.connect('file:'+str(Path(tempfile.gettempdir())/('kernel-wiki-r16-b-'+str(os.getuid())+'.sqlite'))+'?mode=ro',uri=True)
    found=[]
    for (r,p,n),adr in bmap.items():
        b,ls=source(r,p)
        for i,tab,pos,blob in conn.execute("select i,tab,pos,blob from items where blob=? and n=? and repo=? and path=? and axis like '③%'",(b,n,r,p)):
            b,ls=source(r,p);assert b==blob
            found.append((i,tab,pos,r,rev[r],p,b,n,hashlib.sha256(ls[n-1].encode()).hexdigest(),rights[r],adr,'固定原件逐行核工况、量纲或模型；正文中保留输出适用范围'))
    out('r16_a_more_study_members.tsv','member table physical repo revision path blob original_line sha256 rights reader_primary disposition',found)
    print(Counter(x[5] for x in found))
if __name__=='__main__':run()
