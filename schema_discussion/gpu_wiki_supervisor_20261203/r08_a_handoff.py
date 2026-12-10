import csv
from r08_a_build import ROOT,DISC,table
def read(name):return list(csv.DictReader((DISC/name).open(),delimiter='\t'))
builds=read('r08_a_builds.tsv')
index={(r['form'],r['target']):r for r in builds}
rows=[]
for r in read('r06_a_open.tsv'):
    if not r['gap_type'].startswith('34 '):continue
    key=r['identity'].removeprefix('i:').removesuffix('/merged')
    group=[index[key,t] for t in ('sm_103','sm_103f','sm_103a')]
    item=group[-1]; note='独立编译体；原正确性与计时请回 R5/R6。'
    if key=='tcgen05.commit.cta_group::2.multicast':note='CycleScope commit-2 是空 commit 相对 arrive 的唤醒差，保留独立量与窗口。'
    if key.startswith('tcgen05.fence'):note='孤立 fence 可在后端折叠。此例没有跨线程的数据依赖，不能由简化的 SASS 否定语义。'
    if key=='mma.sync.m16n8k16':note='此例只有 F16 MMA；原 H2 INT4 解量化链与误差另回原键。'
    if key=='tcgen05.mma.ashift':note='同构建定位融合 PC；H2 原 cubin 未取得。'
    if key=='redux.sync.add.f32':note='非法类型组合；.max.f32、.add.u32 分别为正控。'
    rows.append([r['identity'],r['native_source'],item['subject_ptx'],*[g['ptxas_rc'] for g in group],item['selected_relative_pcs_see_full_sass'],ROOT/item['archive_relative_to_local_r8_sm103'],r['proposed_route'],note])
assert len(rows)==34
table(DISC/'r08_a_34.tsv',['native_key','H2_locator','precise_static_instance','rc_103','rc_103f','rc_103a','local_103a_selected_pcs','local_103a_directory','H4_destination','evidence_boundary'],rows)
actions=[
 ('r07_a_hardware.tsv; R8B public devices','原机六元组与历史 L20D 仍须独立证据。'),
 ('r08_a_builds.tsv#mma-i8 / mma.sync.m16n8k32.s8','MMA 两个家族独立编译；额定峰值保留 R7 原表。'),
 ('r07_a_hardware.tsv; R8B napkin','新设备内测量与对端 shared、原板 HBM 及 P2P 各守分母。'),
 ('r08_a_34.tsv; r08_a_version_builds.tsv; r08_a_manual.tsv','34 语义键逐一有独立构建或诊断。运行及原 cycles 待证。'),
 ('r08_a_builds.tsv#tcgen05.mma.ashift / mma-plus-separate-shift','融合及独立指令 PC 与目标均已固定，H2 原对象与输出未追溯。'),
 ('r08_a_builds.tsv#alloc-protocol-2; r08_a_observations.tsv#commit-2','两 warp 参与属规范。原机失败码、后继分配仍缺。'),
 ('r08_a_builds.tsv#mma-f8f6f4-D-f16 / tmem-load-pack; r08_a_rounding.tsv','descriptor/readback PC 与三组 CPU 精确参考已取；原 H2 各 warp 输出和内部精度未测。'),
 ('r08_a_builds.tsv#tma-multicast / weak-cluster-store; r08_a_observations.tsv','线性、tensor、多播、STAS 独立编译；rank0 自身完成区分于最慢 peer。'),
 ('r08_a_observations.tsv; r08_a_cycle_coordinates.tsv.gz; R8B Moral','固定字节 knots、回归条件、完成残差独立成项；H2 原始时窗待取。'),
 ('r07_b_source_rows.tsv#C-RCP; r08_a_observations.tsv#issue-*; r08_a_builds.tsv#redux.sync.max.f32','独立链、纯依赖链、复合链和单指令间隔分列。'),
 ('r07_a_occupancy.tsv; R8B FlashKDA','H2 的原 CUDA 错误码与函数资源缺，其他 launch 资源可作旁证。'),
 ('r07_b_source_rows.tsv#C-L1/C-L2/C-DRAM; r08_a_cycle_registry.tsv','协议 4KiB/1GiB 与同版 runner 源码 8KiB/2GiB、128/64 hops 冲突；L2 单发与链定义及 DRAM spread 保留。无原样本，实际工作集和时钟未确证。'),
 ('r08_a_cute_builds.tsv; r08_a_dsl.tsv; r08_a_programming.tsv','H1 与其他实现按 scale ABI、kind、shape、target、reference 分列。'),
 ('r03_b_case.md; r07_b_ncu_replay.tsv; R8B reports','H1 的五次 duration 照旧；异源 NCU 与 SASS 尚无相同模块及 PC。')]
gap=read('r07_a_gap_matrix.tsv');assert len(gap)==len(actions)
table(DISC/'r08_a_gap_matrix.tsv',['question_group','H2_native_basis','R7_parent_facts','R8_evidence','boundary_and_H4_action'],[[r['question_group'],r['local_basis_r6'],r['R7A_facts'],*x] for r,x in zip(gap,actions)])
c=read('r07_b_candidates.tsv');text=[
 'R8B 原包、报告和计量定义','R8B 双卡矩阵与重复','R8B 原测法','R8A 固定 Blackwell 配置坐标、窗口与原机摘要；交 R8B 链接','R8B 原版定义与报告','R7 合并 H1 同 blob',
 'R8 固定树 175 节点，许可只在 gb10 的两个参考目录；目标 b300/microbenchmarking 维持定位。',
 'R8 固定树 9870 节点，3 个 LICENSE 均在其他子树；保留 L20D 原名与 R7 定位。',
 'R7 原始多卡集合通信定位，未取得原表授权','R8B 定位；非 H1 case','R8B 核资源与 NCU JSON','R8B 对原 PR 报告与 trace 条件','R7 范围冲突，无 B300 实测','R7 原推荐 target；没有 B300 采集 payload',
 'R8A 固定原树 30 节点；references/claim_source_ledger.csv HW-B300-006、gate1_runbook/runbook.md L15,33–47,121 为审计与计划。静态 IMMA.16832.S8.S8 和 tcgen05.kind::i8 失败是本轮独立对照。',
 'R7 原机日志作型号旁证','R7 截图定位；不能与本次 cubin join','R7 DCGM 插件范围','R7 PR 的本地路径，R8B 核报告可取性']
assert len(c)==len(text)
table(DISC/'r08_a_candidates.tsv',['original_candidate','fixed_source','fixed_coordinate','R7_disposition','R8_route'],[[r['candidate'],r['fixed_source_or_issue_snapshot'],r['examined_coordinate'],r['disposition'],t] for r,t in zip(c,text)])
