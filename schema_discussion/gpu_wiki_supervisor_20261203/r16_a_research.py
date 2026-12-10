"""Bind additional published study statements to their fixed underlying physical source."""
from r16_a_measurements import *
OLD='ebce3d754c46287d8008352c0a012b12f4f0651c'
repo_old=Path.home()/'atrex-kernel-agent'
locks={r['path']:r for r in rows('r03_a_locks.tsv')}
A='reference-projects/quack';M='reference-projects/FlashMLA'
for r in (A,M):
    rev[r]=locks[r]['sha'];remote[r]=locks[r]['url'].removeprefix('https://github.com/').removesuffix('.git')
    text='\n'.join(source(r,'LICENSE')[1][:5]);rights[r]='MIT' if 'MIT License' in text else 'Apache-2.0'
f_att='kernels/flash-attn/README.md';hg='kernels/hgemm/README.md'
qsoft='media/2025-07-10-membound-sol.md';qpipe='AI/gpu_pipe_microbench_notes.md'
fmla='docs/20250929-hopper-fp8-sparse-deep-dive.md'
H='microbench/nvidia/H100/memory.md';B='microbench/nvidia/B300/'
def attach(page,tag,title,text,repo,p,lo,hi):
    original=link(repo,p,lo,hi,'作者原件')+' · '+link(repo,'LICENSE',1,4,'原项目许可')
    inject(page,'<a id="'+tag+'"></a>\n\n## '+title+'\n\n'+text+' '+original, 'id="'+tag+'"')
    return page+'#'+tag
def run():
    bind={}
    def put(repo,p,ns,pg,tag,title,text,lo,hi):
        address=attach(pg,tag,title,text,repo,p,lo,hi)
        for n in ns:bind[repo,p,n]=address
    pg='hardware/nvidia/H800-SXM5_hardware_datasheet.md'
    put(M,fmla,[9,17,25,40,48,50],pg,'flashmla-sparse-decode','H800 SXM5 的稀疏 MLA 为何让两个 CTA 交换已解量化的 KV？','每个 token 有 512 个 E4M3、4 个 FP32 scale 和 64 个 BF16 RoPE 元素，共 656 B。每个 CTA 管 64 个 query head。按作者 132 SM、1.83 GHz 和 989 TFLOP/s 的工作模型，MMA 每 token 约 34 cycles，而对全 512 个量独立转换约需 50 cycles。两者均按指令吞吐推算。作者把两个 CTA 放在同一 cluster，各以 128-bit load 取一半 KV、解量化并用 st.async 写入对方的 shared memory，完成后用 cluster transaction barrier 同步。\n\nB=128、128 heads、s_q=2、topk=2048 时，作者报告 crossover 版本 410 TFLOP/s，先前的 FP8 sparse kernel 为 250 TFLOP/s。topk=32768 的另一次报告上至 460 TFLOP/s。640 TFLOP/s 属此前 BF16 dense 路径，输入工作量另计。',7,50)
    put(A,qsoft,[431,433,448,505,512,525],H,'quack-softmax-traffic','H100 softmax 的模型带宽与采集 DRAM 带宽如何区分？','原机为单张 H100 80 GB HBM3，CPU 为 Xeon Platinum 8468。原 NCU 图的 FP32 softmax 有 16,384 行、每行 131,072 元素，cluster 为 4 CTA，每 CTA 256 线程，每条向量访问取 128 bit。作者在此窗报 3.01 TB/s，按 3.35 TB/s 硬件峰值约 89.7%。PyTorch 2.7.1 对照给行最大值与指数和、最终输出多一次全局读取，每两个逻辑操作字节需要搬三个，模型带宽约 2.0 对 3.0 TB/s。\n\n另一个归约轴 262k 的 FP32 softmax 对照给 3.01 与 1.89 TB/s。Liger 在 32k→65k 时约从 3.0 降至 2.0 TB/s，作者据 NCU 和 SASS 怀疑寄存器溢出，未给逐项因果对照。',429,525)
    put(A,qsoft,[55,79,93,109],H,'quack-hierarchy','归约为何先在低层级合并，再跨 CTA 交换？','作者在 Hopper 的说明中给 shared 约 10–20 ns、L2 约 150–200 ns、DRAM 约 400 ns，和整卡 shared 约 20–30 TB/s、L2 约 5–10 TB/s、HBM3 标称 3.35 TB/s。这些是教学估计，原段未给逐级指针链的工作集和计时窗。具体 softmax 提供 cluster 内 DSMEM 的 CTA 间交换，128-bit 连续访问一次承载 4 个 FP32 或 8 个 BF16。实际每 CTA 的 SMEM 上限、cluster 大小与占用率须由设备与 kernel 的 launch 查询。',53,109)
    for card,n,pg,tag in [('H100',129,'microbench/nvidia/H100/warp-collectives.md','quack-mixed-reduction'),('B300',132,B+'warp-collectives.md','quack-mixed-reduction')]:
        if n==129:desc='H100 / SM90 的独立 REDUX.SUM.S32 约 0.50 warp-inst/clk/SM。作者的成对循环显示它与无 bank conflict 的 shared 读大多重叠，与 shared 写有部分干扰。'
        else:desc='B300 / SM103a 的独立 CREDUX.MAX.F32 约 1.70–1.71 warp-inst/clk/SM，与同一探针的无 bank conflict shared 读、写都可重叠。'
        put(A,qpipe,[n],pg,tag,'混合发射时归约是否完全占用 shared 的服务时间？',desc+' 这些比例来自每 SM 一 CTA 的 clock64 热循环，按最慢 CTA 的周期归一。成对循环的竞争不能直接给相依 warp 指令的周期数。',90,134)
    cards=[('L20','作者以 L20 的 119.5 TFLOP/s 作理论 FP16 Tensor Core 参照。WMMA 约 105–113 TFLOP/s，对照 cuBLAS 105–115；MMA 可达 115，带 block 与 SMEM swizzle 的 CuTe 大矩阵可达 116–117。各区间是作者不同 shape 的归纳。NN 使用 SMEM padding，TN 使用 CuTe swizzle。',194,205),('RTX-4090','在 RTX 4090 上，作者报告大部分设置达默认 Tensor Core cuBLAS 的 95%–99%。作者对大矩阵的描述为“MNK >= 8192”，并称 WMMA m16n16k16 较优，小矩阵下 MMA m16n8k16 较优；原句没有逐轴定义阈值，移植时按实际 M、N、K 复核。',223,235),('RTX-3080-Laptop','Windows WSL2、RTX 3080 Laptop 的例子用 mma4x4_warp4x4、64×64 warp tile、16 次 WMMA m16n16k16 和 thread-block swizzle。作者称多数 shape 接近或超过默认 Tensor Core cuBLAS，图外没有给逐点时长。',242,250)]
    for card,desc,lo,hi in cards:
        pg='microbench/nvidia/'+card+'/attention.md' if card=='RTX-3080-Laptop' else f'hardware/nvidia/{card}_hardware_datasheet.md'
        ns=([6,17,194,196,198,199,200] if card=='L20' else [223,226] if card=='RTX-4090' else [])
        put(L,hg,ns,pg,'leet-hgemm','同卡 HGEMM 的选择随 shape 怎样变化？',desc+' 这里的 cuBLAS 比较设置是 CUBLAS_GEMM_DEFAULT_TENSOR_OP。',lo,hi)
    put(L,hg,[293],'hardware/nvidia/L20_hardware_datasheet.md','leet-bank-mapping','HGEMM 的 shared memory padding 针对哪种 bank 访问？','作者以 32 lanes、32 banks、每个 bank 每周期 4 B 的模型解释 warp 中不同地址落同一 bank 的额外服务。padding 和地址 swizzle 改变同一 warp 的映射；是否发生冲突取决于访问地址和单次事务。',289,301)
    bind[L,f_att,27]='microbench/nvidia/RTX-3080-Laptop/attention.md#leet-attention-shapes'
    added=[]
    for r in rows('r15_b_release_members.tsv.gz'):
        if not r['editorial_state'].startswith('③') or not r['code_line'].isdigit():continue
        key=(r['repo'],r['path'],int(r['code_line']));adr=bind.get(key)
        if not adr:continue
        repo,p,n=key;b,lines=source(repo,p)
        assert b==r['blob']
        added.append((r['member'],r['underlying_table'],r['physical'],repo,rev[repo],p,b,n,hashlib.sha256(lines[n-1].encode()).hexdigest(),rights[repo],adr,'具名工况或作者估计；正文列适用设备与分母'))
    out('r16_a_research_members.tsv','member table physical repo revision path blob original_line sha256 rights reader_primary disposition',added)
    print('research member positions',len(added))
if __name__=='__main__':run()
