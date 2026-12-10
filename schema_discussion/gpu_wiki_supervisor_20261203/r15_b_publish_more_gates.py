from r15_b_publish_core import *
from r15_b_assert import source
from r03_b_source import valid_license
from functools import lru_cache
import re
def run():
 p='programming/cute-cpp/partition-and-stage-checks.md';cut='reference-projects/cutlass';gem='include/cute/algorithm/gemm.hpp'
 append(p,add(p,'rank-and-space','对二维/三维 GEMM，可以只比较 tensor 的逻辑总大小吗','CuTe 的二维寄存器 GEMM 将 A 解释为 (M,K)，B 为 (N,K)，C/D 为 (M,N)。例如 A=(2,3)、B=(4,3)、C/D=(2,4) 满足几何；把同样 12 个 B 元素标为 (3,4) 同时破坏 N、K 对应。单个 MMA value mode 放在最前面时，同样的逻辑量改由 A=(V,M,K)、B=(V,N,K)、C/D=(V,M,N) 表示；这时 K 是 mode 2，不能机械沿用二维的 mode 1。固定头有分别要求 rmem 的重载，另有不同存储组合的专用路径；逻辑形状正确不能替代源/目的存储类型核对。实参是一个 rank-2 的嵌套 shape 时，外部 mode 数也不同于全部元素数。'+orig(cut,gem,203,251,'二维/向量外积和各轴约束')+' · '+orig(cut,gem,394,414,'带 V mode 的三维分片')))
 append(p,add(p,'in-flight','异步 MMA 可以积压到所有缓冲都未释放吗','固定 Hopper TMA/GMMA 的有些主循环会在若干 MMA 尚在飞时归还已经安全的 stage。源码明确要求 0 ≤ K_PIPE_MMAS < K_PIPE_MAX，即允许零个尚在飞的组，但不能让计数等于 ring 的总容量。设 K_PIPE_MAX=3，这项检查接受 0、1、2，拒绝 3。究竟何时可以把对应 buffer 交回 producer，要按 release 对应的 MMA group 与阶段顺序核，不能把该上限误作 kernel 总迭代次数。'+orig(cut,'examples/63_hopper_gemm_with_weight_prefetch/collective/sm90_mma_tma_gmma_ss_warpspecialized_with_prefetch.hpp',768,790,'预取示例的在飞上限与 buffer 归还')))
 append(p,add(p,'operator-tags','SM89 FP8 的操作标签在何处被拒绝','该版 SM89 FP8 MMA 头的具名特化要求 Operator_ 恰为 OpMultiplyAdd 或 OpMultiplyAddFastAccum。两个都是允许的编译选项；表明有 fast-accum 特化并不承诺相同数值误差或在当前设备更快。给自定义标签、数量与数据类型均未变，仍会因不满足这个类型谓词而失败。要评估累加质量，固定输入对照 reference；要判断提速再记录实际 kernel。'+orig(cut,'include/cutlass/arch/mma_sm89.h',106,144,'FP8 的确切可选操作类')))
 append(p,add(p,'fallback','为什么错误信息落在一个看似永远为假的模板中','当 generic CollectiveBuilder 没有匹配到专用构造分支时，依赖模板参数的 false 会在实例化所选 primary 时触发。它用于暴露不支持的组合；不能把该不成立的布尔字面转写成任何具体卡型的硬件数值。先核 ArchTag、opcode class、元素/scale、布局/对齐、MMA tile 和 schedule，按最先不匹配的一项缩小问题。conv builder 另在 A 类型前携带 conv::Operator，不能按 GEMM 参数序号解卷积。'+orig(cut,'include/cutlass/conv/collective/collective_builder.hpp',67,99,'卷积 primary 的参数顺序和拒绝')+' · '+orig(cut,'include/cutlass/epilogue/collective/collective_builder.hpp',72,102,'回写 builder 的独立签名')))
 eligible={(r['repo'],r['path']):r['license']for _,r in rows('r11_a_source_files.tsv.gz')};groups=defaultdict(list)
 for _,r in rows('r15_b_members.tsv.gz'):
  if r['kind']=='compile assertion' and r['primary'] and r['line'].isdigit() and valid_license(eligible.get((r['repo'],r['path']),'')) and '/prs/'not in r['path']:groups[r['repo'],r['path'],r['blob']].append(r)
 out=[];labels=defaultdict(Counter)
 for (repo,pa,bl),rs in groups.items():
  ls=source(repo,bl)
  for r in rs:
   n=int(r['line']);x=''.join(r['normalized'].removeprefix('该实例通过编译的必要断言 ').split());sl=ls[n-1].strip();near=' '.join(v.strip()for v in ls[max(n-4,0):n+4]);dest='';why=''
   if pa.endswith('/cute/algorithm/gemm.hpp')and re.fullmatch(r'(?:\(?size<[012]>\([ABCD]\)==size<[012]>\([ABCD]\)\)?)(?:&&size<[012]>\([ABCD]\)==size<[012]>\([ABCD]\))?',x):
    dest=p+'#rank-and-space';why='在此 GEMM 重载恢复对应 M/N/K/C/D 轴，二维与带 V 模式分别解释'
   elif re.fullmatch(r'\(0<=K_PIPE_MMAS\)&&\(K_PIPE_MMAS<K_PIPE_MAX\)',x) and re.search(r'incorrect number of mmas in flight',near,re.I):
    dest=p+'#in-flight';why='原断言与诊断均为在飞 MMA 组小于本 ring 容量'
   elif pa.endswith('include/cutlass/arch/mma_sm89.h')and 'OpMultiplyAddFastAccum>' in x and 'OpMultiplyAdd>' in x and 'Invalid operator for SM89 FP8' in near:
    dest=p+'#operator-tags';why='同一 SM89 FP8 两种操作标签、相同选择谓词'
   elif re.search(r'(?:include/cutlass/(?:conv|epilogue|gemm)/collective|include/cute/(?:atom|arch))/',pa) and re.search(r'dependent_false<',x) and re.search(r'unsupported|not supported|could not build|not implemented|No valid',near,re.I):
    dest=p+'#fallback';why='此实例的 fallback 主模板明确据 dependent_false 和原诊断拒绝；不生成新硬件限额'
   elif pa.endswith(('.h','.hpp')) and 'include/cutlass/gemm/warp/'in pa and x in ('kOperand==Operand::kA||kOperand==Operand::kB','kOpDelta==1')and re.search(r'may only be instantiated for A or B operands|Only a single K group|only support.*OpDelta|only.*op.?delta|Delta must be one|supports only OperatorDelta|only.*kOpDelta|Supports only.*delta|only.*delta of 1',near,re.I):
    dest=p+'#iterator';why='逐源核乘数角色或本 iterator 的单位 MMA 步长；不迁移别的布局假设'
   if dest:out.append([r['member'],repo,pa,bl,n,r['normalized'],dest,why]);labels[dest][pa.rsplit('/',1)[-1]]+=1
 dump('r15_b_release_additional_gates.tsv.gz','member repo path blob line original primary basis',out);print(len(out))
if __name__=='__main__':run()
