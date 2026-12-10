from r15_b_publish_core import *
from r03_b_source import LIVE,Objects
def run():
 raw={r['id']:r for r in allrows('r13_b_history.tsv.gz')};idx={r['id']:r for r in allrows('r11_b_history_records.tsv.gz')};base=allrows('r15_b_release_history.tsv');by={r['history_id']:r for r in base};o=Objects(LIVE)
 groups=[
 ('split-geometry',[90,92,96,97],'何时拆 K 反而增加工作','先算 N 方向已有多少工作。原形状 N=17408、TILE_N=32 给 544 个 CTA，再取四个 K 分片会变为 2,176 个部分任务，还须存/归约 partial。旧内核每个 K 步处理两次 m16n8k64，因而 K/S 必须被 128 整除。Stream-K 也可能引入部分结果协调，两者叠加时重新核还原路径。'),
 ('scope-of-win',[91,98,99,102,109,110,113],'哪一层的收益能作为服务验收','冷缓存单算子、成对 kernel、完整 CUDA Graph、流式 TTFT/TPOT 的分母不同。旧 SM120 记录出现单算子改善、服务持平或退化，以及改变 A/B 测试顺序后符号翻转。用同输入、当前在线基线和双顺序比较。若算子同一形状下已较慢，先解释这一步，再把变体推入服务。'),
 ('sf-layout',[93,100],'何时必须移除旧的 scale 转换','原有一种 SM120 Split-K 二进制直接消费既定的 CUTLASS-swizzled SF_B。继续执行旧转换会再次重排 scale，即使 FP4 权重字节不变也会算错。给相邻 scale 块明显不同的二次幂，逐块核解码后再核矩阵。'),
 ('graph-allocation',[94,95,101],'内部分支仍用同一 GEMM，为什么图级行为会变','将 partial workspace 申请放在 capture/replay 热段会改变分配与计时；先按同时存活的上界准备再复用。重新包一层 custom op 即便最终走同一 CUTLASS，也会改变 graph 边界或编译表面，应在固定 prompt/种子下检查完整输出以及实际图形。'),
 ('moe-buckets',[103,104],'按 N/K 固定 dispatch 是否覆盖动态 M','tactic 可能只在某些 M bucket 上可行/快。编译的 symbolic M 不一定允许沿用一次精确 M 分支。若一组形状已受分波与 DRAM 供给限制，局部寄存器改动不能证明对齐和未对齐、稠密与稀疏所有 bucket 都有收益。逐桶核退路、workspace 和数据流。'),
 ('prefetch-residency',[105,106],'增加预取级数或修改 shared padding 能解决带宽问题吗','加深预取会消耗每 CTA shared，可能使驻留 CTA 减少、并发的 DRAM 请求下降。旧例中冲突牵涉给 MMA 端口喂 scale 的标量 LDS；普通 padding/swizzle 可能破坏其他对齐。先定位真指令、shared 路径和驻留数，再比较同一工况的整核。'),
 ('pdl',[107,108,111,112],'PDL 的最小就绪单位是什么','原实验的生产信号覆盖整块 A 和全部 scale；消费者即便能提前 launch，也须在真正读取两者前等待生产。拆得更细会重复启动与调度，并让等待未就绪 tile 的 CTA 占用槽位。缓存 acquire 状态只减少部分轮询，不能消掉整块 handoff 的真实依赖。'),
 ('version-abi',[114,135,168],'JIT 编译时的签名和 warm executor 为什么不同','旧 cutlass-dsl 4.4.2 与 vendored flash-attn.cute 的内部 API 可不兼容，先按 vendor revision 的实际依赖重现。cute.compile 的冷调用需要编译期参数；返回 executor 中已固化的 Constexpr 不在 warm 运行时 ABI 中，只传声明所需的动态 tensors/Int32，并保留顺序。不要拿一次成功导入替代这一检查。'),
 ('copy-align',[115,126,134,145,146],'BF16 的 128-bit cp.async 如何同时满足线程载荷和每行对齐','每线程 16 B 对应连续 8 个 BF16，旧例的 (1,4) val_layout 只有 8 B。shared 下一行也要保持 16 B：K=128 时 row stride 改为 136 可保持 8 元素对齐，改为 130 不行。K/Q 归一化张量若按 (B,H,T,K) 存储，固定 B/H 后的 (T,K) 更容易给出连续内轴；DLpack 标记的对齐仍必须真实成立。原 .cg 普通 cp.async 只允许 16 B 的形式，直接把该 atom 改成 8 B 并不能作为合法回退。'),
 ('tma-participation',[116,117,140,151,155],'TMA 的 full barrier 少了哪一次到达会挂起','在所记版本中，PipelineTmaAsync 的 producer_acquire 已按参与者设置预期事务，TMA 自身完成相应字节，producer_commit 可为空操作。只让 tidx==0 进入另有 warp 级选举的 producer 通路、或向同一 barrier 任意再加到达，都会改变本 phase 的记账。该 SM120/4.4.2 SF 实验选择独立普通 cp.async 的 commit/wait，让 SF 与原 TMA 的固定 tx_count 各自完成。迁到别版应重新读实际 pipeline 类。'),
 ('tma-small',[118,119,133],'用一个小 tile 证明输出正确后还缺什么','串行 state 依赖、额外同步与低驻留可能使 TMA+warp-specialization 在小 tile 比旧 cp.async 更慢，即便输出相同。4096 个值由 96 个 consumer 整除切分会留 64 个余项；应明确分配尾部并检查每个位置只写一次。GDN 的最终验收还含 final_state，并要求指定的预处理每次重算，只有输出的 harness 不足。'),
 ('state-dataflow',[120,121,122,123,124,127,139],'怎样决定 GDN 的 K、V 与 FP32 state 应放在哪里','V 只用一次不自动适合逐元素 global 读，先核它是否真走 vector load。消掉 STS.U16 后还要看 LDS、pack 和 barrier。Kᵀ·diag(decay)·V 的衰减沿 token 维可交换到 V 上，能去掉一块 K scratch；若坚持转置 K，则 LDSM 的 atom 取向和指针对齐均要随新布局改变。旧实验以寄存器保持 FP32 state，只将 BF16 MMA 的桥接值走 shared。融合后短寿命 acc_qS 若能跨两个阶段保留可省一次 global 往返；更宽输出仍要核 register fragment 与 GMEM 两侧都连续。'),
 ('register-cliff',[125,136,137,138,143,149],'为什么减了 shared 或多加一个 iterator 反而变慢','CuTe DSL 的 helper 被内联时，拆函数不会自动缩短值的实际活跃区间。原 GDN 试验中，v-outer/t-inner 会使多组 state 同时活跃；交换循环后再添加 iterator，而不是在已接近寄存器极限的版本中叠加。原形状 BV=16 是可用控制；更大 BV 可能使驻留下降，或让 L1 hit 上升而 wall 不变。拆 K 到多个 warp 后还需 shared 跨 warp 归约，省掉的局部等待须与这份开销同窗对比。'),
 ('validate-loop',[128,129,130,131,132,153,156,157],'为什么只跑一个 tile、只看 NCU 或只开缓存会误判','多 tile 会暴露静态视图在动态 K 循环里被错误复用、五维 shared 切片与 LDSM 物理地址不符等问题。用两个不同的 K tile 和各自 scale，核完整输出/状态；若复算是 ABI 要求，不能缓存 K0/K_inv 代替本次计算。Copy atom 的 Bx2/Bx4 改变静态布局时应分别编译 launcher。缓存提示、寄存器双缓冲或 K 手动展开既要过同输入数值，也要过原基线：NCU 的 bytes/duration 可解释其本次采集，生产时延另在同进程配对或时间线取得。'),
 ('frontend-details',[141,142,144,147,148,152,164,165,166,167],'哪些是 SM120/旧 DSL 使用边界，哪些是硬件能力','SM120 与 SM100 数据路径不能按 Blackwell 名称互换。旧版示例中的 get_value 需要坐标/分量并消费底层 raw_value，不能把 Numeric proxy 当作原始 MLIR value；recast_tensor 改元素 Numeric 表示，不是任意修改为 vector 类型。cpasync.CopyOp 是抽象基类，需选具体方向。cache operator 与显式 L1 eviction hint 的组合受语法限制。4.4.2 的 cute.struct/MemRange 有标注求值、构造位置和 kernel 形参适用边界；字符串化注解或不合法动态 Int32 ceil_div 会在前端/MLIR 被拒。应先用最小原调用验证，再把失败归因于某条设备指令。'),
 ('cache-shared',[150,163],'L1/TEX 的综合命中率能否证明 global load 命中','旧 SM120 工作负载包含 shared 操作和极少的控制性 global load。综合 sector hit rate 可非零，即使目标 global 路径是流式。要解释 global 读取，仅用对应 global LSU 的 lookup_hit 与 lookup_miss 形成 hit/(hit+miss)，分母为零时留缺项；再比较 DRAM/L2 的所采字节和同一时间窗。不能用提高/降低某个百分比代替 wall time。'),
 ('scale-storage',[154],'scale buffer 的分配字节都是逻辑 scale 吗','旧 SM120 某个布局的 SF 每个 atom/stage 占 512 B，真正携带值的是其中 64 B；其余由索引和广播布局形成。若改成较紧凑表示，要连同 MMA 的 lane→scale 映射验证，不能只减小分配大小。这个 8 倍差只属于文中那一布局。'),
 ('attention-route',[158],'客户端架构可否继承服务端的注意力快路径','在旧 SM120 案例，已安装的上层 varlen API 未选择期待的优化内核。固定 batch、GQA 头数、head_dim、causal 条件，核真正的函数和 device target，再比较单个路径与混合方案。函数名与支持列表本身不证明该输入得到快路径。'),
 ('histogram',[159,160,161,162],'同样是 histogram，先改 warp 聚合、排序还是 barrier','先算同 warp 输入的重复率；若冲突主要跨 warp，__match_any_sync 做额外分组也减少不了主要争用。另一个控制将 6144 个键排序，会带来多遍 radix scan/scatter 和临时空间。将后半阶段只留一个 warp 可降低每发射指令的 barrier 成本，却减少能发射的 warp。应把 stall 组成、指令总数、驻留与整核时间放在同一原工况，不能把 NCU 的 estimated speedup 百分比逐项相加。')]
 # A set of sibling records may share a reader paragraph only when its original case, publication scope and representative lesson are stated there.
 seen=set();bydoc=defaultdict(list);mapid={};proof=[]
 for sid,nums,title,body in groups:
  pg='programming/cuda-cpp/sm120-serving-and-pipeline-controls.md' if all(n<=113 for n in nums) else 'programming/cute-dsl/sm120-state-and-copy-controls.md'
  if sid=='histogram':pg='programming/cuda-cpp/sm120-serving-and-pipeline-controls.md'
  src=defaultdict(list)
  for n in nums:
   h=f'H{n:03d}';assert h not in seen and h in by;seen.add(h);r=raw[h];m=json.loads(o.read(r['migrated_blob']));assert m['id']==r['record'] and m['type']=='anti-strategy'
   src[r['original_path']].append(r['line_interval']);mapid[h]=pg+'#'+sid;proof.append([h,m['id'],r['migrated_blob'],r['original_rev'],r['original_path'],r['line_interval'],','.join(k for k in m['payload']if k in ('observed','root_cause','lesson','established_fact','implementation')),mapid[h]])
  notes='；'.join(code(path.rsplit('/',1)[-1]+' '+', '.join(dict.fromkeys(ranges)))for path,ranges in src.items())
  bydoc[pg].append(add(pg,sid,title,body+' 原权限位置 '+notes+'。'))
 expected={r['id']for r in raw.values()if r['primary'] and json.loads(o.read(r['migrated_blob']))['type']=='anti-strategy'};assert seen==expected,(expected-seen,seen-expected)
 for pg,blocks in bydoc.items():
  par=HIST['cuda-cpp' if 'cuda-cpp'in pg else'cute-dsl']+'#correctness'
  page(pg,'SM120 · '+('用服务窗口和并发控制检验改动' if 'cuda-cpp'in pg else 'CuTe DSL 状态、访存与编译的反例'),'以下为固定旧树 ebce3d754c46287d8008352c0a012b12f4f0651c 的内部作者观察。每题按原实现、卡和版本解释，不把量化指标或故障归为 B300 的通用保证。','\n\n'.join(blocks),par);sub(par,link(par,pg,real_title(pg))+'。')
 for h,addr in mapid.items():by[h]['primary']=addr;by[h]['status']='逐个重读原反例，按相同技术干预与验证合并';by[h]['semantic_basis']=next(x[3]for x in groups if int(h[1:])in x[1])
 ts=list(base[0]);dump('r15_b_release_history.tsv',' '.join(ts),([r[x]for x in ts]for r in base));dump('r15_b_release_anti_review.tsv','history_id record record_blob old_rev source original_range fields_reviewed primary',proof);o.close()
if __name__=='__main__':run()
