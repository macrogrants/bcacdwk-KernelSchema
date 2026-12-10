"""Add held-out hardware studies and tie every treated relation to its fixed, verified source line."""
from r16_a_studies import *
def main():
    regmap={};mk=lambda r,p,ns,a:regmap.update({(r,p,n):a for n in ns})
    p='benchmarks/sm120_cluster_benchmark.md';s=source(A,p)[1];ch='hardware/nvidia/RTX-5090_hardware_datasheet.md';tag='quack-cluster-bench'
    txt=['M=4096。固定提交用 triton.testing.do_bench 计时 QuACK reduction，换算的是算法有用 GB/s。以 b 表示每个 dtype 的字节数，softmax 前向/反向分别计 2MNb / 3MNb；RMSNorm 前向、加残差前向、反向分别计 2MNb+4N、4MNb+4N、3MNb+4N；交叉熵前、反向分别计 MNb+12M 和 2MNb+16M。SMEM 表示即使 cluster_n=8 也超出 99 KB/block 的原条件。','',*mdtable(['dtype、N','RMSNorm 前向 / 含残差 / 反向 (GB/s)','softmax 前向 / 反向 (GB/s)','交叉熵 前向 / 反向 (GB/s)'])]
    for n in [*range(27,33),*range(38,44)]:
        v=tableparts(s[n-1]);txt+=['| '+('BF16' if n<33 else 'FP32')+' '+v[0]+' | '+' / '.join(v[1:4])+' | '+' / '.join(v[4:6])+' | '+' / '.join(v[6:])+' |']
    txt+=['','FP32 的调度阈值按 (N,cluster_n) 配对。作者的 32K、64K 等写法按原表保留。','',*mdtable(['算子','默认阈值','SM12x 阈值','shared 用途'])]
    for n in range(53,57):txt+=['| '+' | '.join(tableparts(s[n-1]))+' |']
    txt+=['','cluster size 为 1/2/4/8 时 max_active_clusters 分别 170/85/41/19。本实现的 FP32/BF16 最大 N，CE、softmax 和 RMSNorm 前向为 131072/all；softmax 反向与带残差 RMSNorm 前向为 65536/131072；RMSNorm 反向为 32768/65536。all 指原表列的测试范围。']
    ad=attach(ch,tag,'RTX 5090 的归约在什么宽度会达到 shared 上限？','\n'.join(txt),A,p,3,78);mk(A,p,[3,8,45,49,53,54,55,56,73,74,75,76,77,78],ad)
    p='docs/20250422-new-kernel-deep-dive.md';ch='hardware/nvidia/H800-SXM5_hardware_datasheet.md'
    ad=attach(ch,'flashmla-dense-roof','H800 稠密 MLA 在什么条件下从带宽转为计算受限？','对 BF16、KV 长度大于活跃 query 数很多时，作者取运算量约 2h_q s_q s_k(d_k+d_v)，主要读量约 2s_k d_k B，算术强度为 h_q s_q(d_k+d_v)/d_k。若 K、V 维度近似，可用约 2h_q s_q FLOP/B 初筛。H800 SXM5 标称 3.35 TB/s、990 TFLOP/s；作者该机降频约 1,600 MHz，将理论算力改为约 865 TFLOP/s，分界约 h_q s_q=128。应按实际运行时钟和维度复算。\n\n老版 compute-bound 约 580 TFLOP/s、带宽受限约 3,000 GB/s。新排程将占 32,768 寄存器的输出拆成两个 64×256 块交给不同 warpgroup，新版计算窗可达 660 TFLOP/s。作者按降频理论峰值称最高约 80%，带宽窗仍约 3 TB/s，较旧 ping-pong 版约慢 2%。两组极值分别属于不同输入。',M,p,3,57);mk(M,p,[3,13,25,57],ad)
    p='README.md';dense=ad
    ad1=attach(ch,'flashmla-published-shapes','同一项目的稀疏预填、稠密解码和稀疏解码该选哪组数据？','FlashMLA 在 H800 SXM5 / CUDA 12.8 的不同报告中，稠密解码的带宽窗可达 3,000 GB/s、计算窗可达 660 TFLOP/s；稀疏 decode 的 FP8 cache、BF16 MMA 计算窗为 410 TFLOP/s，稀疏 prefill 前向另报 640 TFLOP/s。2025-04-22 版的 5%–15% 仅是开发者对该版计算受限负载的报告。前向/反向、稀疏/稠密和数据类型应分别保留。',M,p,21,51)
    ch2='hardware/nvidia/B200_hardware_datasheet.md'
    ad2=attach(ch2,'flashmla-prefill','FlashMLA 在 B200 的稀疏与稠密报告分别用了什么？','未充分优化的 FP8 cache 稀疏 decode 作者报告可达 350 TFLOP/s；稀疏 MLA prefill 前向在 B200 / CUDA 12.9 报 1,450 TFLOP/s。另有 NVIDIA 所报的稠密 MHA prefill 前向/反向 1,460/1,000 TFLOP/s，源码入口和结果都属于不同任务。该汇总没有列这些最大值对应的逐点形状，不能直接当同形状的速度比。',M,p,29,51)
    mk(M,p,[21,24],ad1);mk(M,p,[35,51],ad1+' | '+ad2);mk(M,p,[43],ad2)
    sem=attach(ch,'flashmla-kv-bytes','稀疏 MQA 的 FP8 cache 每 token 为什么恰为 656 B？','该版本将稀疏 decode 的架构支持写为 SM90/SM100、MQA、带 scale 的 FP8 KV。按 token 顺序先存 512 B 的未加 RoPE 的 E4M3，再存 16 B、4 个 FP32 scale（每 128 个量一个），最后 128 B 存 64 个保持 BF16 的 RoPE 元素。合计 656 B；载入后才解量化为 BF16 参与矩阵乘。',M,p,64,121);mk(M,p,[64,118,119,120,121],sem)
    p='AI/gpu_pipe_microbench_notes.md';ch='microbench/nvidia/H100/warp-collectives.md'
    a=attach(ch,'quack-service-compare','同一热循环该选哪种 B/clk/SM？','H100/SM90 的独立无冲突 shared 读和写均报 128 B/clk/SM，是实搬的 shared 字节。SHFL.BFLY.B32 报 1.00 warp-inst/clk/SM，乘 32 lanes×4 B 得 128 useful B/clk/SM，是寄存器间交换。REDUX.SUM.S32 报 0.50 warp-inst/clk/SM。B300/SM103a 的 CREDUX.MAX.F32 另报 1.70–1.71 warp-inst/clk/SM，217–218 是 input B/clk/SM。[B300 同族窗口](../B300/warp-collectives.md#reading-credux)',A,p,39,56)
    mk(A,p,[52,53,54,55],a);mk(A,p,[56],'microbench/nvidia/B300/warp-collectives.md#reading-credux')
    p='kernels/sgemm/README.md';ch='microbench/nvidia/L20/sgemm-windows.md'
    ad=attach(ch,'leet-sgemm-headline','L20 的 SGEMM 中 FP32 和 TF32 应与哪一个基线比较？','作者在 L20 的性能说明中估计其 CUDA Core FP32 版本约为相应 cuBLAS 的 85%–90%，TF32 Tensor Core 路径约 80%；文中给 FP32/TF32 额定参照 59.8 TFLOP/s。下方每种 shape 的原窗口可独立检验。源表列 WMMA m16n16k16、MMA m16n8k16、128-bit 打包读取及 padding 作为实现能力对照；warp 的冲突需分别检查不同地址的 bank。',L,p,8,42)
    mk(L,p,[8,33,41],ad)
    for rr,p,ns,ad in [(A,'media/2025-07-10-membound-sol.md',[73],'microbench/nvidia/H100/memory.md#quack-register-cap')]:
        # Add the original scoped register limit to the reader paragraph.
        pp=ad.split('#')[0];inject(pp,'<a id="quack-register-cap"></a>\n\n作者的 Hopper 层级表给每线程至多 255 个寄存器，实际可驻留 warp 还受每 SM 总配额和分配粒度约束。 '+link(A,p,71,75,'原层级表'), '原层级表')
        mk(rr,p,ns,ad)
    ch='microbench/nvidia/RTX-3080-Laptop/attention.md'
    aa=attach(ch,'leet-hgemm-summary','该项目的跨卡 HGEMM 汇总范围如何回到原卡？','仓库总介把 L20、RTX 4090 与 RTX 3080 Laptop 放在一起，称相对默认 Tensor Core cuBLAS 约 98%–100%。各卡同一修订的详细测试有不同区间和 shape 依赖；L20 的 WMMA、MMA、CuTe 数和 RTX 4090 的尺寸条件分别回原卡细节。',L,'README.md',104,110)
    mk(L,'README.md',[106],aa);mk(L,'README.md',[141],ch+'#leet-attention-shapes')
    z=[];db=sqlite3.connect('file:/tmp/kernel-wiki-r16-b-1000.sqlite?mode=ro',uri=True)
    for (repo,p,n),ad in regmap.items():
        b,ls=source(repo,p)
        for i,t,pos in db.execute("select i,tab,pos from items where blob=? and n=? and repo=? and path=? and axis like '③%'",(b,n,repo,p)):
            z.append((i,t,pos,repo,rev[repo],p,b,n,hashlib.sha256(ls[n-1].encode()).hexdigest(),rights[repo],ad,'实读原章、设备/模型条件与同窗量纲'))
    out('r16_a_card_case_members.tsv','member table physical repo revision path blob original_line sha256 rights reader_primary disposition',z)
    print('bound',len(z))
if __name__=='__main__':main()
