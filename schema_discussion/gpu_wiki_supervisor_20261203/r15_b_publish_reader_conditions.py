"""Refresh only the independently authored sections in existing pages."""
from r15_b_publish_core import *
from math import exp2,log2,log,isclose
from r15_b_assert import source
from r03_b_source import valid_license
cut='reference-projects/cutlass'
flash='reference-projects/FlashMLA'
deep='reference-projects/DeepGEMM'
builder='include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl'
dense='include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp'
array=dense.replace('_mma_warp','_mma_array_warp')
select='programming/cute-cpp/selecting-a-collective.md'
gqa='programming/cuda-cpp/attention-and-gemm-dispatch.md'
oldcuda='programming/cuda-cpp/sm120-serving-and-pipeline-controls.md'
olddsl='programming/cute-dsl/sm120-state-and-copy-controls.md'
sw='programming/cute-cpp/shared-layout-for-tensor-operands.md'
topics={}
def place(page,anchor,title,body,ids=()):
    f=W/page
    tag=region(page,anchor)
    section=tag+'\n\n### '+title+'\n\n'+body.strip()
    marker='<!-- end '+anchor+' -->'
    s=f.read_text().rstrip()
    if tag in s:
        before,rest=s.split(tag,1);_,after=rest.split(marker,1);s=before+section+'\n\n'+marker+after
    else:s+='\n\n'+section+'\n\n'+marker
    put(page,s)
    for i in ids:topics.setdefault(i,[]).append((page+'#'+anchor,title))
def internal(file,lines):
    return '内部授权旧树 '+code('ebce3d75')+'，原文件 '+code(file)+'，第 '+lines+' 行。'
def run():
    gates=allrows('r15_b_release_sm103_reader_probe.tsv')
    assert any('refused' in r['outcome'] for r in gates)
    place(CPP,'host-shape-and-vector','普通矩阵能检查形状时，分组矩阵为什么仍可能漏掉坏的 K？',
    '普通 SM103 mainloop 把 A 的 (M,K,L) 与 B 的 (N,K,L) 分别按元素对齐检查。指针数组路径只有取得 host_problem_shapes 才逐组检查几何。我们用固定 CUTLASS 头与 nvcc 13.1.115 编译并在宿主调用实际谓词。保持 M=N=128，固定 E2M1/UE8M0、VS32，普通路径对 K=768、769 分别返回 true、false；两个形状同组且主机数组可见时返回 false；移除主机数组后该 mainloop 返回 true。上线前把逐组形状、真实基址与 stride 带回完整 adapter 和数值测试。'+orig(cut,dense,512,542,'普通矩阵的谓词')+' · '+orig(cut,array,624,659,'指针数组的逐组条件')+'。\n\n同一工具链下，把两侧 A/B 改成 type_erased_dynamic_float4_t，VS16 可实例化并重现上述四个结果。VS32 在底层 Ultra atom 的 static_assert 就被拒绝。上层 can_implement 虽写着运行时 VS32 要求两侧 E2M1、scale 为 UE8M0，这个构建到不了该分支。32 是 scale vector 的长度；实验显式选 1SM。'+orig(cut,'include/cute/arch/mma_sm100_umma.hpp',1901,1916,'实例化时先执行的 atom 断言')+'。')
    result=[]
    for item in gates:
        w=item['outcome'].split()
        if w[0] in ('dense128','dense256','ptr128'):result.append([item['build'].split(' / ')[-1],{'dense128':'普通 / 128','dense256':'普通 / 256','ptr128':'指针数组 / 128'}[w[0]],*w[1:]])
    place(select,'independent-stage-depths','改 tile N 时，A/B、scale、scheduler 和 accumulator 各有几级？',
    'SM103 auto builder 先扣内核控制对象和 epilogue 占用，从剩余字节取能放下的完整 A/B+SF 级数，再用余量增加只容纳 scale 和它自己的 pipeline 的级数。指针数组路径额外为 A、B、SFA、SFB 预留四份 TMA descriptor。scheduler 为三级，MMA_N=256 时 accumulator 为一级，其他支持的 N 为两级。下表由真实模板在 host 上打印，cluster=(2,2,1)、显式 1SM、tile M=128、K=768、epilogue carveout=0。\n\n'+table(['表示 / vector','布局 / tile N','A/B','scale','scheduler','accumulator'],result)+'\n\n换成生产 epilogue 的 SharedStorage 大小后须重新实例化。'+orig(cut,builder,69,88,'两种级数的整除预算')+' · '+orig(cut,builder,463,510,'四份描述符及独立 pipeline')+'。')
    f='csrc/smxx/decode/combine/combine.cu'
    place(gqa,'split-lse','同一行拆成两份 KV，如何合并，attention sink 会改变哪个输出？',
    'FlashMLA 这个 combine 以 base-2 局部 LSE 为输入。对每个分片已归一化的输出 Oᵢ，先算 G=log₂(Σ2ᴸⁱ)，再用权重 2^(Lᵢ−G) 加权。例：两份局部 LSE 为 0 和 1，标量 O 为 3、9，合成 7；直接平均会得 6。返回的 LSE 转为自然对数 ln(3)。若另给自然对数为 0 的 sink，只在输出权重的分母加 1，合成 21/4=5.25。源码先写返回的 LSE 再处理 sink，返回值仍为 ln(3)。所有局部 LSE 都为 −∞ 时，原分支写入 +∞ 哨兵，分片权重为零。只有一个 split 时 combine 跳过，由前一 kernel 写出结果。'+orig(flash,f,36,41,'单 split 退回')+' · '+orig(flash,f,73,117,'底数、全空约定和 sink 顺序')+' · '+orig(flash,f,126,145,'分片积加')+'。\n\n调度器的 dense 路径取真实 KV 长度；sparse 路径优先用每请求的 topk_length，若有额外 top-k 集合，先补齐前一组的 block 边界。多请求共用一次发射要按记录的请求和 block 区间取局部结果。'+orig(flash,'csrc/smxx/decode/get_decoding_sched_meta/get_decoding_sched_meta.cu',28,54,'两种实际长度')+' · '+orig(flash,'csrc/smxx/decode/get_decoding_sched_meta/get_decoding_sched_meta.cu',62,101,'请求区间与前缀')+'。',[819,820,821])
    place(gqa,'promotion','Hopper 的一组 FP8 部分和何时乘上两个操作数的 scale？',
    'DeepGEMM 的 SM90 1D×2D 路径固定 BLOCK_K=128。一个 K block 内按 WGMMA::K 发多条指令，commit 后 wait<0>，只对需写入的片段乘 A 行 scale 与 B block scale，加到独立的 FP32 final_accum。B 跨 granularity 边界时，按片段选择两组 B scale。两个 K block 未缩放和为 1、2，scale 乘积为 1、4 时，结果应为 9；到末尾统一乘 4 会得 12。累加器内部有效位数需要另外设计数值实验。'+orig(deep,'deep_gemm/include/deep_gemm/impls/sm90_fp8_gemm_1d2d.cuh',53,61,'每 128 通道的 gate')+' · '+orig(deep,'deep_gemm/include/deep_gemm/impls/sm90_fp8_gemm_1d2d.cuh',301,346,'WGMMA 与 promotion')+'。',[322,551,577,725])
    place(gqa,'grouped-axes','专家 token 数不在主机上，怎么选择 contiguous、masked 或 K-grouped？',
    '固定 DeepGEMM 的 M-grouped contiguous 沿 M 拼不同专家的 token，各段按库的 M 对齐补齐，N/K 固定。若两专家各有 3/5 行，第二段起点须按第一段补齐后的长度计算。masked 在预分配内按 mask 计算有效部分，适合 graph 复放时主机不知道各专家 token 数的情形。训练权重梯度另有 K-grouped，沿 K 分组、固定 M/N。比较两种实现要分别核专家索引、填充行和每组有效输出。'+orig(deep,'README.md',78,88,'M-grouped、K-grouped 与 masked')+'。',[554,605,610])
    place(olddsl,'streaming-state','SM120 的 GDN decode 怎样查“L2 忙，DRAM 尚有余量”？',
    '旧作者在 RTX PRO 5000、B=64、FP32 recurrent state 下用一次性读取的 state 作对照。先证明起址及每线程切片连续且满足 16 B，再将保证传给 DLPack；每线程连续搬 4 个 FP32，换 BF16 时同宽要 8 个。用 .cg 型 128-bit 普通 cp.async 将 state 送入 shared，提交后先算无依赖的 q/k 归一化等工作，wait_group(0) 并与同 CTA 消费者汇合后才读 state。作者同时修改了多处，B=64 工况整组 wall 比约 0.632；单步贡献需另作对照。换成带偏移的切片须重新核首址与行步幅。'+internal('sm120-gdn-decode-cpasync-cache-mode.md','11–75'),[511,512,513,514,267])
    place(oldcuda,'expert-scatter','什么时候值得把单 CTA 的专家散射拆成 histogram 与 scatter？',
    '该 SM120 旧实现的分派量是 topk_length=T×K。E=256、K=8 时，T=4096 恰到 32,768，走单 CTA；T=6144 达 49,152，走两次 kernel。先以每 CTA 对各专家的计数建立不重叠的 (CTA,expert) 基址，再加上 CTA 内局部 rank。用同一输入核 token 的去向与每个专家的总数。最后这个 T 的原 graph 给出候选与 vLLM 的时长比约 0.706。排序、分组 atomic、减少参与 warp 都会改变付出的代价。捕获后以不同 token 值复放并核输出，才能确认计算实际入图。'+internal('sm120-moe-data-prep.md','4–100'),[268,515,516,517,518])
    place(oldcuda,'pdl-whole-a','先释放整个 A 与逐行发布，分别怎样改变下游等待？',
    '原 SM120 RMSNorm/MLP 的 whole-A 设计等整个量化 payload 和 scale 都生产完才触发下游，只能缩短两次发射间隙。row-ready 让 C1 按行块等待；缓存相邻 N tile 已取得的 ready 状态能减少重复 acquire，等待尚未 ready 行的 CTA 仍占用资源。作者同配置的 paired median 显示缓存后的差值仍为正（更慢），若干组件的小收益也没有转成服务首 token 的收益。分别检查回写顺序、graph 中两条真实 launch、同进程组件时间与端到端 TTFT。'+internal('sm120-rmsnorm-mlp-pdl-fusion-report.md','54–96'),[264])
    place(select,'lora-partner-storage','双 CTA 的 LoRA scratch 怎样按本 CTA 的真实分片预算？',
    '内部 B200 旧例同时做 NVFP4 主 GEMM 和 LoRA。双 CTA atom 将 LA 沿 M、LU 沿 N 分给两个伙伴，原手算只把 LA 除以 2，却给每 CTA 计了整个 LU。以 M_tile=128、N_tile=256、R=64、FP16、2 级为说明：每 CTA 每级的 LA/LU 分别占 8/16 KiB，两级共 48 KiB；漏除 LU 会预算 80 KiB。过大的预算可挤掉能用的 stage，即便实际地址从未越界。先由 partition_shape_A/B 与 shared layout 核每 CTA 占用，再乘级数。此分法限这里的 LoRA atom。'+internal('flash-attention-4-warp-specialization-2cta.md','267–321'),[290])
    place(sw,'bank-example','128 B 行距下，旧教程的 XOR 把第 1 行移了几个 bank？',
    '取旧例 8 行、行宽 64 个 half、列 0、32 个 4 B bank。未改地址时各行首址为 128 B 的整数倍，均落在 bank 0。代入文中 offset XOR ((row & 7) << 4) 后，第 0…7 行的 bank 依次为 0、4、8、12、16、20、24、28。第 1 行移动四个 bank。更宽的指令需按实际事务和广播规则分析；32/64/128 B swizzle 由 tensor map 和消费 atom 的合法组合选择。'+internal('swizzling.md','20–83'),[343,761,762,763,764,766,767])
    mass=exp2(0)+exp2(1)
    out=[('two splits',(3+2*9)/mass,7),('add sink mass 1',(3+2*9)/(mass+1),5.25),('returned LSE',log2(mass)/log2(2.718281828459045),log(3)),('promotion',1*1+2*4,9),('LoRA per CTA KiB',2*(128+256)*64*2//2//1024,48),('incorrect LU charge KiB',2*(128//2+256)*64*2//1024,80),('bank column 0',tuple(((128*i)^((i&7)<<4))//4%32 for i in range(8)),(0,4,8,12,16,20,24,28))]
    assert all(v==w or isclose(v,w) for _,v,w in out)
    dump('r15_b_release_reader_arithmetic.tsv','test evaluated expected',out)
    dump('r15_b_release_reader_history.tsv','history_id primary question',[(f'H{i:03}',k,t) for i,ls in sorted(topics.items()) for k,t in ls])
    rights={(r['repo'],r['path']):r['license'] for _,r in rows('r11_a_source_files.tsv.gz')}
    allowed={'AccumulatorPipelineStageCount':'(MMA_N == 256) ? 1 : 2','SchedulerPipelineStageCount':'3','TensorMapStorage':'IsArrayOfPointersGemm ? sizeof(cute::TmaDescriptor) * 4 /* for A, B, SFA and SFB */ : 0'}
    result=[]
    for _,r in rows('r15_b_members.tsv.gz'):
        if not(r['primary'] and r['path'].endswith(builder) and r['kind']=='配置常量' and valid_license(rights.get((r['repo'],r['path']),''))):continue
        left,_,expr=r['normalized'].partition(' = ')
        if allowed.get(left)!=expr:continue
        line=source(r['repo'],r['blob'])[int(r['line'])-1]
        if expr not in line or left not in line:continue
        result.append((r['member'],r['repo'],r['path'],r['blob'],r['line'],select+'#independent-stage-depths','SM103 builder 的完整常量、模板及表达式逐原行吻合 '+left+' = '+expr))
    dump('r15_b_release_reader_source_members.tsv.gz','member repo path blob line reader_primary basis',result)
if __name__=='__main__':run()
