"""R06 targeted editorial changes, applied only against the exact R05 article snapshots."""
from opt06_a_install import D, P, files, topics
import csv, hashlib, io, re, tarfile

def sha(b):
    return hashlib.sha256(b).hexdigest()
def source(edited, n, old, new):
    assert old in edited[n], (n, old[:80])
    edited[n] = edited[n].replace(old,new)
def add(edited, n, label, path):
    edited[n] = edited[n].rstrip()+' · ['+label+']('+path+')\n'

archive=D/'opt06_a_r05_bodies.tar.gz'
baseline={r['path']:r['sha256'] for r in csv.DictReader((D/'opt05_a_manifest.tsv').open(),delimiter='\t')}
if not archive.exists():
    blob=io.BytesIO()
    with tarfile.open(fileobj=blob,mode='w:gz') as t:
        for p in files.values():
            key=p.relative_to(P).as_posix()
            assert sha(p.read_bytes())==baseline[key],key
            t.add(p,arcname=key,recursive=False)
    archive.write_bytes(blob.getvalue())
with tarfile.open(archive) as t:
    original={n:t.extractfile(q.relative_to(P).as_posix()).read().decode() for n,q in files.items()}
edited=original.copy()
for n in range(10001,10022):
    assert re.search(r'^\*\*[^\n]+选型？\*\*$',edited[n],re.M)
    edited[n]=re.sub(r'^\*\*[^\n]+选型？\*\*$',lambda _: '**'+topics[n][1]+'**',edited[n],count=1,flags=re.M)

titles={
    10004:'H100 未注明板型时的 shared 容量与在途预算',
    10009:'H800 SXM5 的 HBM 带宽与 FlashMLA 预算',
    10010:'L20 的 FP16 Tensor Core 吞吐预算',
    10011:'RTX 3080 Laptop 的板型与已测负载',
    10012:'RTX 4090 的 HGEMM 吞吐预算',
    10019:'MI308X 的资源配置、精度与屋顶线假设',
    10021:'PPU001 的 shared bank 与软件调度预设',
    20006:'TMEM 与寄存器之间的读写及等待',
    20017:'全局向量读写、对齐与事务',
    21003:'B200 上 FlashInfer 的 FP8 GEMM 与专家路由计时',
    21004:'B200 上 FlashInfer 的归一化、量化与 KV 写回',
    21005:'B200 上 FlashInfer 的采样原语与词表规模'
}
for n,title in titles.items():
    edited[n]=re.sub(r'^# E\d{5} .+$','# E'+str(n)+' '+title,edited[n],count=1,flags=re.M)
source(edited,20003,'相同形状下首发、逐次等待与末次等待应读哪一窗？','同形状的逐发等待和末次等待如何比较，双 CTA 应按什么单位折算？')
s=edited[20003];start=s.index('| PTX 变体');end=s.index('一次 commit/wait',start)
edited[20003]=s[:start]+s[end:]
source(edited,20031,'| 同一累加器的依赖链 | 39.9 cyc/op |','| 同一累加器的依赖链 | 39.9 cyc/op |\n| 同一 m16n8k16 F16 | 八个独立累加器，clock64 计八发后均摊 | 9.6 cyc/op |')
source(edited,20003,'读 的 `m_slope_points`、`m_slope_cyc`，形状与协议的独立旁证 自报同形状 fresh-write、计时区内不等，GPU3/4、标量 45.8 cyc。','前三项是相邻两个 burst 的差，最后一项为整组拟合值。GPU3/4 上另一次同形状 fresh-write 实验在计时区内不等待，报告 45.8 cyc。')
source(edited,20003,'发布包 ：筛各 method、n=256、depth=256，查 `cycles_per_umma`。','两项均来自 N=256、depth=256 的 `cycles_per_umma`。')
start=edited[20003].index('该实验的 M128N128K32');end=edited[20003].index('| 失败原因',start)
edited[20003]=edited[20003][:start]+'''单 CTA 小 burst 用相邻两组周期的差估算新增一条 MMA 的时间。Moral 的双 CTA 实验包含 commit/wait 和 cluster 同步，发起 SM 的每组周期、每活跃 SM 的 FLOP/cycle 与全核 event 的 TFLOP/s 须分别折算。CycleScope 的 completion 另取跨 warp 单操作相对基线的增量，扣除用 U=32/64/128 估出的 pipe 部分。[MMA 完成模型与条件](../models/E20102-tensor-completion-latency-by-kind.md#field-status)

'''+edited[20003][end:]
source(edited,20041,'| 35988d47 | 45.53、46.51、45.50 是 R=1…4 小 burst 扫描的一阶差分，单位为新增一条 MMA 对应的周期。 |\n','')
a=edited[20041].index('## INDEX的测法与边界')
b=edited[20041].index('<a id="precision-and-packed-input"',a)
edited[20041]=edited[20041][:a]+'''## 哪些布局通过了逐元素检查

下表来自 B300、sm_103a、CUDA 13.2 的历史验证。布局检查枚举地址或位型，端到端检查另列实际送入 MMA 的数据和比对范围。

| 被验证的路径 | 输入、映射或检查范围 | 报告结果 |
| --- | --- | --- |
| SMEM 矩阵布局与描述符 | BF16 的 8×8、FP4 的 8×32 INTER 核心，swizzle 字节公式、LBO/SBO、FP4 打包、UE4M3 以及 B 操作数的 MN-major SW128 描述符 | 查双射，并用端到端 GEMM 验布局 |
| TMEM 数据与元数据 | tcgen05.ld 的 lane→cell、D 累加器读回、NVFP4 的 scale 位置与稀疏 2:4 的元数据位置 | 查单射，并用端到端 GEMM 验放置 |
| 低位解包 | u4、s4、u8 转 FP16 的 PRMT、LOP3、HFMA2 路径 | 约 160 万个元素逐位一致 |
| BF16 INTER | 实际执行 tcgen05.mma | 16,384/16,384 个输出一致，最大误差 0 |
| SW128 / SW64 / SW32 | 分别验证三种 swizzle 的 GEMM | 各对照 8,192 / 4,096 / 2,048 个输出，最大误差均为 0 |
| NVFP4 块缩放 | FP4 INTER、scale 放置和指令描述符，多组种子及负对照 | 正确配置下 16,384/16,384 个输出一致，最大误差 0 |
| 2:4 稀疏 MMA | 压缩 A 与 meta_loc 的放置，多组种子 | 16,384/16,384 个输出一致，最大误差 0 |

'''+edited[20041][b:]
source(edited,20021,'| 105a39bd | 该 TMA 对照从本地 DRAM 搬到本 CTA 的 SMEM：64 KiB、1 CTA、在途 1，138.71 GB/s、472.5 ns/call。 |','| 本地 TMA 读 | 64 KiB 的 128×128 tile 从本地 DRAM 送入本 CTA 的 SMEM，1 CTA、1 个在途请求测得 138.71 GB/s、472.5 ns/call。 |')
sources={
    20001:[('整数 REDUX 与浮点 CREDUX 的 SASS 和目标','../../../../programming/sass/E90003-instruction-classes-and-throughput-units.md#redux')],
    20006:[('用 PTX 操作数核对 ld、st 和 cp 的方向','../../../../programming/ptx/E80007-tensor-memory-allocation-and-completion.md#tmem')],
    20011:[('PRMT、LOP3、HFMA2 解包的逐元素验证','../tensor/E20041-fp4-matrix-operand-layout-and-scale.md#published-layout-checks')],
    20028:[('group 2 的释放与完成协议','../../../../programming/ptx/E80007-tensor-memory-allocation-and-completion.md#two-cta-lifecycle')],
    20041:[('K96 的 block16 与 block32 scale 向量','../../../../programming/ptx/E80001-blockscaled-mma-operands.md#scale-vector'),('SFA、SFB 的三个地址检查','../../../../programming/cute-cpp/E60001-blockscaled-scale-layout.md#scale-layout')],
    20043:[('同一 NCU action 的寄存器与实际分配量','../../../../profile/nsight-compute/nvidia-sm103/2025.4.0.0/E40006-occupancy-and-counter-rollups.md#resources')],
    20044:[('按指令形式、ptxas 版本和目标查汇编结果','../../../../programming/ptx/E80002-target-and-assembler-matrix.md#contract')],
    20052:[('FlashKDA 两种函数的寄存器与 CTA 驻留','../../../../profile/nsight-compute/nvidia-sm103/2025.4.0.0/E40001-gemm-action-bandwidth.md#other-captures')],
    20103:[('核对 B300 实测 CREDUX 的依赖和独立发射','../arithmetic/E20001-warp-reduction-latency-and-throughput.md#credux-max-f32')]
}
for n,links in sources.items():
    for label,target in links:
        add(edited,n,label,target)
for n in (20049,20050):
    source(edited,n,'E60001-blockscaled-scale-layout.md#example-89','E60001-blockscaled-scale-layout.md#scale-layout')
for n in files:
    # Repair existing inbound labels from our domain to renamed H1s without rewriting path/anchor.
    for other in titles:
        oldtitle=original[other].splitlines()[0][9:]
        edited[n]=edited[n].replace('['+oldtitle+'](', '['+titles[other]+'](')
    if edited[n] != original[n]:
        assert files[n].read_text() in (original[n],edited[n]),files[n]
        files[n].write_text(edited[n])
print('Edited',sum(original[n]!=edited[n] for n in files),'articles; all existing IDs and section anchors retained.')
