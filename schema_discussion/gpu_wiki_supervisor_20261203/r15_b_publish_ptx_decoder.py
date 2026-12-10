from r15_b_publish_core import *
from r15_b_assert import source
from r03_b_source import valid_license
from collections import Counter,defaultdict
def norm(raw):return raw.split('；')[0].strip()
def run():
 base='https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#';p='programming/ptx/decoding-memory-and-matrix-forms.md';parent=PTXC+'#operands'
 q=[add(p,'mma','同为 m16n8k16，哪一段表示精度，哪个参与者必须一致','warp 的 mma.sync.aligned 先在 mMnNkK 中给出一条指令的逻辑 M/N/K；接下来的 row/col 是 A 和 B 的解释。常见四个类型字段依次是 D、A、B、C。以 mma.sync.aligned.m16n8k16.row.col.f32.f16.f16.f32 为例，一个 warp 协作按 16×8×16 用 FP16 A/B、FP32 累加和输出；不能把整 CTA 与单条 K 混算。对 .sp 形式还要匹配稀疏元数据及该指令的支持类型。实际 CuTe SM80 例的 C、D 各四个 float 可从 lane 数独立算出。'+link(p,'programming/cute-cpp/hopper-mma-operands.md#warp-control','同源码接口的 SM80 反例')+' · [PTX warp MMA]('+base+'warp-level-matrix-instructions-mma)'),
 add(p,'wgmma','看到 wgmma.mma_async 后怎样选累加分片和等待','Hopper 的这组形状写为 m64nNkK，由四 warp 共同发射。常见 wgmma.mma_async[.sp].sync.aligned.<shape>.<D>.<A>.<B>[.satfinite] 中，.sp 需要稀疏元数据；.satfinite 是有相应支持的整数变体的饱和选项。N 决定每 lane 的累加器容量，K 与 A/B 表示及稠密性有关。从 PTX 名字看不出 A 是否来自 shared descriptor 或寄存器，要读实际操作数；修改后必须满足同 warpgroup 的提交/等待，再消费结果。静态出现并不说明在目标 B300 运行。'+link(p,'programming/cute-cpp/hopper-mma-operands.md#accumulator','按 N/精度计算 C 寄存器')+' · [PTX warpgroup MMA]('+base+'asynchronous-warpgroup-level-matrix-instructions-wgmma-mma)'),
 add(p,'memory','缓存提示 128B 是否表示每个 lane 读了 128 个字节','读写首先看状态空间：global、shared 或其 cluster/CTA 子空间、local、const、param 均有不同的地址来源。末尾 b/s/u/f 加位宽给数据表示；v2/v4 等向量修饰表示每个操作数包含多个元素。例如 ld.global.v4.u32 的每条活动 lane 读取 4×4=16 B，一个满 warp 的逻辑载荷是 512 B。实际经过的 sectors 和 DRAM 字节还取决于地址、掩码、对齐和 cache。L2::128B/64B/256B 是缓存预取提示，不是向量宽度；.ca/.cg 等缓存操作、L1 eviction 选项也不产生线程同步。volatile、relaxed/acquire 或 release 的可见性与 .cta/.cluster/.gpu/.sys 范围须各自满足。'+link(p,'programming/cuda-cpp/vector-copy-tail.md','以 float4 尾块说明载荷和合法地址')+' · [PTX load]('+base+'data-movement-and-conversion-instructions-ld) · [PTX store]('+base+'data-movement-and-conversion-instructions-st)'),
 add(p,'matrix-copy','ldmatrix 的 x 数与每个 lane 的普通 vector load 有何不同','ldmatrix 是 warp 对 shared 矩阵片段的集体装载。m8n8 等字段是矩阵形状，x1/x2/x4 是一条指令处理的矩阵数，.trans 改变分片排布。不能把 x4 直接解释成每个 lane 的四个相邻标量。反向的 stmatrix 也要与实际 warp 参与、shared 地址、元素位宽及其 .trans 映射匹配。用目标 MMA 前先让 thread/value 分区与所选加载 atom 保持一致。 [PTX ldmatrix]('+base+'warp-level-matrix-instructions-ldmatrix) · [PTX stmatrix]('+base+'warp-level-matrix-instructions-stmatrix)'),
 add(p,'async','同样从 global 读，谁的完成可以解锁消费者','普通 cp.async 的传输字节是实际指令操作数。发起线程通过 commit_group/wait_group 管理已发出的组；mbarrier-arrive 变体把已预留的到达或普通到达与此前工作关联。cp.async.bulk 或其 tensor 形式由地址方向选择完成：global→shared 的 complete_tx::bytes 用指定 mbarrier 完成字节记账，shared→global 的 bulk_group 由发起方提交/等组。tensorMap 负责多维布局，multicast 的掩码选择目的 CTA，gather4/scatter4 则改变被访问的逻辑行。不要用普通 cp.async 的 wait_group 等某个 TMA 的 mbarrier；也不要从 .L2::128B 推出实际 cp-size。'+link(p,'programming/cute-dsl/copy-and-completion.md#ordinary-async','同一 paged decode 中并存的两种完成协议')+' · [PTX bulk tensor]('+base+'data-movement-and-conversion-instructions-cp-async-bulk-tensor)'),
 add(p,'mbarrier','同一个 barrier 对象为什么下一轮仍可能没准备好','mbarrier.init 给期望 arrival 数；arrive 与 expect_tx 分别改变线程到达与待完成事务的记账，arrive.expect_tx 可在一次操作中同时登记。消费者要等本 phase 的条件，test_wait/try_wait 返回的谓词或 token/parity 属于该轮，phase 轮转后必须更新。cluster-shared 与 CTA-shared 指向的 barrier 所有者可能不同。fence 建立选中 scope/proxy 的内存次序，不会自动替一个缺席的线程 arrive。'+link(p,PTXC+'#synchronization','proxy 与线程会合各自的责任')+' · [PTX mbarrier]('+base+'parallel-synchronization-and-communication-instructions-mbarrier)'),
 add(p,'tmem','tcgen05.ld/st/cp 的方向怎样从操作数辨认','ld 把 TMEM 数据送入 warp 寄存器，st 反向写 TMEM，cp 按共享描述符向 TMEM 搬运。访问形状与 .xR 给出参与 datapath、模式宽度和重复数，pack::16b/unpack::16b 改变 16 位元素装字。独立 wait::ld、wait::st 管各自的读写，MMA 的完成可通过 commit 关联到 mbarrier；group::1/2 的发起、分配与释放参与者有自己的要求。MMA 的 kind、idesc 和 A 来自 shared 或 TMEM 会改变合法变体，不能从同样的助记符补造实际精度。'+link(p,'programming/cute-cpp/tmem-transfer-width.md#register-count','五组访问形状的实际字数，包括 16x32bx2')+' · '+link(p,ISA+'#two-cta-lifecycle','分配、完成和回收的实际顺序')),
 add(p,'atomics','只有目标值需要原子更新时，是否要把旧值送回寄存器','atom 读改写并返回原值，可用于后续分配/决策。red 执行相应归约而无相同的旧值返回。操作（add/min/max/and/or/xor 等）还需与元素类型、状态空间和作用域相容；相同数值操作在 CTA 内共享位置和多个 CTA 共用的 global 地址上有不同的争用者。不要用静态 opcode 数量替动态冲突率。 [PTX atom]('+base+'parallel-synchronization-and-communication-instructions-atom) · [PTX red]('+base+'parallel-synchronization-and-communication-instructions-red)'),
 add(p,'conversion','怎样从 cvt 辨认是数值转换还是搬运原比特','对普通 cvt，类型顺序是目的、源。rn/rz/rp/rm 分别指最近、向零、向正无穷、向负无穷的相应舍入；.satfinite、packed x2/x4 和随机舍入形式各有额外的类型或操作数限制。位型重解释不会执行这些数值运算。例如软件把两个 FP4 按 nibble 包入一个 byte，不能用“目标寄存器也是 32 位”跳过解码。实际修饰是否支持，先用本目标上的版本化控制查看。'+link(p,'programming/cuda-cpp/half-conversion.md#ties','实际半精度舍入的两个中点')+' · '+link(p,ISA.replace('b300-blockscaled-mma','sm103-assembler-compatibility'),'按输入和架构核离线汇编')+'。')]
 page(p,'PTX · 从完整变体读参与者、载荷、数值和完成', '先将指令的形状、操作数、状态空间、同步和类型分开。完整 PTX 输入、发行版本、实际性能是不同证据；这些解码规则只在相应族及其已声明形式中使用。','\n\n'.join(q),parent);sub(parent,link(parent,p+'#mma','从 MMA 形状、类型和参与者选变体')+' · '+link(parent,p+'#memory','普通访存的向量宽与 cache hint')+'。')
 meta={(r['repo'],r['path']):r['license']for _,r in rows('r11_a_source_files.tsv.gz')};exact={r['ptx_spelling'] for _,r in rows('r03_b_cccl_ptx.tsv.gz')};gr=defaultdict(list);out=[];proof=defaultdict(lambda:[0,set()])
 for _,r in rows('r15_b_members.tsv.gz'):
  if r['kind']=='PTX spelling' and r['primary'] and r['path'] and r['line'].isdigit() and valid_license(meta.get((r['repo'],r['path']),''))and '/prs/'not in r['path']:gr[r['repo'],r['blob'],r['path']].append(r)
 for (repo,bl,path),rs in gr.items():
  ls=source(repo,bl)
  for r in rs:
   op=norm(r['normalized']);n=int(r['line']);words=op.split('.');mn=words[0];target=''
   if not re.fullmatch(r'[A-Za-z0-9_.:]+',op) or op.endswith(('.','::')) or op not in ls[n-1]:continue
   if re.fullmatch(r'wgmma\.mma_async(?:\.sp)?\.sync\.aligned\.m64n\d+k\d+\.(?:f32|f16|s32)\.(?:f16|bf16|tf32|s8|u8|e[45]m[23])\.(?:f16|bf16|tf32|s8|u8|e[45]m[23])(?:\.satfinite)?',op):target='wgmma'
   elif re.fullmatch(r'mma(?:\.sp(?:::ordered_metadata)?)?\.sync\.aligned\.m\d+n\d+k\d+\.(?:row|col)\.(?:row|col)(?:\.satfinite)?\.(?:f64|f32|f16|s32)\.(?:f64|f16|bf16|tf32|s[48]|u[48]|e[45]m[23])\.(?:f64|f16|bf16|tf32|s[48]|u[48]|e[45]m[23])\.(?:f64|f32|f16|s32)',op):target='mma'
   elif mn in ('ld','st') and any(x in words[1:] for x in ('global','shared','shared::cta','shared::cluster','local','const','param')) and re.fullmatch(r'(?:[bsuf](?:8|16|32|64|128)|bf16|f16x2)',words[-1]) and not any(x.startswith(('weak','mmio','async','uniform'))for x in words[1:]):target='memory'
   elif re.fullmatch(r'(?:ldmatrix|stmatrix)\.sync\.aligned(?:\.(?:x[124]|trans|m\d+n\d+|shared(?:::cta)?|b(?:8|16)))+',op):target='matrix-copy'
   elif (mn=='cp' and op.startswith('cp.async.') and (op in exact or re.fullmatch(r'cp\.async\.(?:ca|cg)\.shared(?:::cta)?\.global(?:\.L2::(?:64|128|256)B)?',op))):target='async'
   elif mn=='mbarrier' and op in exact:target='mbarrier'
   elif op in exact and mn=='tcgen05' and words[1]in ('ld','st','wait','cp','commit','alloc','dealloc','relinquish_alloc_permit'):target='tmem'
   elif mn in ('red','atom') and any(x in words for x in ('global','shared','shared::cta','shared::cluster')) and any(x in words for x in ('add','min','max','and','or','xor')):target='atomics'
   elif mn=='cvt' and re.fullmatch(r'cvt(?:\.(?:rn|rz|rp|rm|satfinite|sat|ftz|rni|rzi|rpi|rmi))*(?:\.(?:[bsuf](?:8|16|32|64)(?:x[24])?|bf16(?:x2)?|(?:u?e\dm\d)(?:x[24])?)){2}',op):target='conversion'
   if not target:continue
   if target in ('atomics','memory') and any(qual.startswith('L2::cache_hint') or qual.startswith('L2::evict') for qual in words):continue
   out.append((r['member'],repo,path,bl,n,op,p+'#'+target,'仅解释该固定源的完整指令形式；未作为当前工件执行、动态样本或 B300 支持的证据'))
   proof[target][0]+=1;proof[target][1].add(op)
 dump('r15_b_release_ptx_members.tsv.gz','member repo path blob line exact_spelling primary boundary',out);print([(k,z[0],len(z[1]))for k,z in proof.items()])
if __name__=='__main__':run()
