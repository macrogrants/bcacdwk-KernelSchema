from r15_b_common import *
import subprocess,json
notes={
'p:data/arch/cost_functions.md':('给不同算术阶段选哪些拟合量','每个阶段先选测量对象、单位与时钟。此 B300 成本页的实验记录把核心/访存负载约 2.028 GHz、张量负载约 1.902 GHz 分开。已有端到端 TFLOP/s 使用 wall time，不能再乘一次降频比例。访问步长从 1 改 32 的那组 global load，有效速率约从 2334 变 206 GB/s；原子争用曲线的 C=1 与全部线程同址约为 912 与 1.48 G 次/s。两条曲线的分母和瓶颈不同。在真实报告先把同一窗的有效字节、物理字节、请求数分开，再决定拟合哪条曲线。',OPT+'#memory'),
'p:data/idioms/cross-arch-mma-selection.md':('从 Hopper 的 warpgroup 移到 Blackwell，先换什么','warp 级矩阵指令的每线程寄存器片段，与 Hopper 需要四个 warp 一致参与的 wgmma 路径不同。Blackwell tcgen05 的 accumulator 存放在 TMEM，先选分配/提交/读回协议，再选 kind 和操作数实例。跨架构笔记中面向任务的简称不能直接拼成汇编。对 SM103，FP8/FP6 混合输入按 PTX 规范选 f8f6f4 或适用的 block-scale kind；不能从“支持 FP8”的表格推导任意名为 kind::fp8 的有效语法。FP32 不允许用 TF32 近似时，要以需要的精度另选实现和误差控制。',ISA+'#build-target'),
'p:data/idioms/reference_notes.md':('资源、编译和通信的计量对象','本条作者笔记列 CC10.x 每 SM 上限 64 warp、64K 个 32 位寄存器、32 CTA，以及每线程最多 255 个寄存器。实际可驻留数量还要按分配粒度和函数请求计算。默认 48 KiB 与 opt-in 共享容量分开；非可移植 cluster 规模由函数属性及板上运行环境另行允许。启用通信的 memory synchronization domain 时，标记域会改变 fence 的排空范围，跨域同步需选择足够的 scope。通用、family 和精确架构 target 按指令逐式匹配，部分 tcgen05 形式在 103f 的在版 ptxas 有静态对象，因此旧答复所称“所有形式一律需要 a”不能推广。',KERN+'#target-evidence'),
'p:data/idioms/tmem-lifecycle.md':('TMEM 实际从哪端读，释放前等待什么','按当前 PTX 规范，tcgen05.ld 把 TMEM 读到 warp 的寄存器，tcgen05.st 把寄存器写到 TMEM，tcgen05.cp 按 shared 描述符往 TMEM 拷贝。三者的源、目的和执行者都不能互换。tcgen05.wait::ld / wait::st 等相应的 TMEM 读写；先前异步 MMA 的完成用相应 commit 与 mbarrier 关联。申请返回的 TMEM 地址可以写到 shared 的持有位置，这并未把 accumulator 变成 shared 对象。释放对应列之前，核使用者、双 CTA 生命周期、可见性以及所有在飞读写；允许后续申请的 permit 与已经申请的列是不同资源。',ISA+'#two-cta-lifecycle'),
'p:docs/ingest_schema.md':('模型里有延迟字段能证明它实际参与计算吗','该作者文件自标设计稿。它提出从问题到字段的输入协议并讨论旧吞吐模型、fill/drain 与缺失依赖；其中的示范参数是拟议方法。读取模型时先追到实际消费字段的计算分支。仅因为有 latency 常量、findings 数量或检索命中，不能把模型值当成指令实测延迟。若要判串行依赖，应与原链式微测的计时窗及指令形态相连。',SASS+'#opcode-model')}
def run():
 rows0={r['uid']:r for r in allrows('r15_b_ath_published.tsv')};Q=Path.home()/'athanor/b300kb/tools/query.sh';proof=[]
 for uid,(h,txt,related) in notes.items():
  b=subprocess.check_output(['bash',str(Q),'get',uid]);j=json.loads(b);payload=j.get('claim') or Path(j['claim_file']).read_text();assert j['found'] and len(payload)>800
  dest=rows0[uid]['primary'];p,sid=dest.split('#');loc=W/p;s=loc.read_text();anchor=region(p,sid);nxt=s.index('\n',s.index(anchor)) if '\n' in s[s.index(anchor):] else len(s)
  start=s.index(anchor);old=s[start:nxt];s=s[:start]+anchor+' **'+h+'。** '+txt+' 原权限键 '+code('get '+uid)+'。'+link(p,related,'相应实现或实测条件')+s[nxt:];loc.write_text(s)
  proof.append((uid,len(payload),hashlib.sha256(b).hexdigest(),dest))
 dump('r15_b_ath_note_checks.tsv','uid read_claim_chars get_sha256 primary',proof)
if __name__=='__main__':run()
