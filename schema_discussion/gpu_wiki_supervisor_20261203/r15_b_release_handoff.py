from r15_b_publish_core import *
from r15_b_release_triage import OPEN,ROLE,UNSURE,READ,SCOPE
from collections import defaultdict,Counter
from urllib.parse import urlsplit,unquote
import os
def run():
    native=Counter();physical=Counter();rows0=[]
    for _,r in rows('r15_b_release_members.tsv.gz'):
        native[r['editorial_state']]+=1;physical[r['state']]+=1
    assert sum(native.values())==805644
    b={ (r['input_table'],r['physical']):r for r in allrows('r15_b_release_benchmark_review.tsv.gz') if r['editorial_state']==OPEN}
    nr={r['member']:r for r in allrows('r15_b_release_known_native.tsv')}
    for _,r in rows('r15_b_release_members.tsv.gz'):
        if r['editorial_state']!=OPEN:continue
        i=r['member'];tb=r['underlying_table'];n=r['physical'];bs=b.get((tb,n))
        if bs:rows0.append(('H1',i,tb,n,bs['repo'],bs['commit'],bs['path'],bs['blob'],bs['line'],bs['proposition'],bs['conditions'],bs['next_step']))
        else:
            x=nr[i];rows0.append(('H1',i,tb,n,x['repo'],x['origin_commit'],x['path'],x['blob'],x['line'],x['writable_proposition'],x['condition'],'按实际拓扑、边数、节点数写接受与拒绝对照，保留各父修订。'))
    assert len(rows0)==native[OPEN]
    oldq=allrows('r15_b_release_known_history.tsv')
    for r in oldq:rows0.append(('迁移附属原命题',r['history_id'],'r15_b_release_known_history.tsv','', 'atrex-kernel-agent',r['origin_commit'],r['path'],r['blob'],r['start']+'-'+r['end'],r['writable_proposition'],r['range_sha256'],r['next_check']))
    dump('r15_b_release_write_queue.tsv','axis native_id input_table table_row repo commit path blob line_or_interval writable_proposition exact_conditions_or_fingerprint next_step',rows0)
    old=Counter(r['status']for _,r in rows('r15_b_release_old_projection.tsv.gz'));fields=Counter(r['status']for _,r in rows('r15_b_release_payload_fields.tsv.gz'));roots=allrows('r15_b_publication.tsv');h3=allrows('r15_b_release_h3_sources.tsv');routechecks=allrows('r15_b_release_route_checks.tsv')
    assert not allrows('r15_b_link_issues.tsv') and not allrows('r15_b_release_route_issues.tsv') and not any(int(r['errors'])for r in routechecks)
    for r in roots:assert hashlib.sha256((W/r['path']).read_bytes()).hexdigest()==r['sha256'],r['path']
    nroute=sum(int(r['checked_links'])for r in routechecks);pg=len(roots);size=sum(int(r['bytes'])for r in roots)
    c2=Counter()
    for _,r in rows('r15_b_release_h1_editorial_slices.tsv.gz'):c2[r['editorial_state']]+=int(r['positions'])
    assert c2==native
    others=allrows('r15_b_release_h3_delta.tsv');assert len(others)==4 and sum(int(r['compared_cells'])for r in others)==362 and len({r['license_blob'] for r in others})==2
    h2=len({r['uid']for _,r in rows('r15_a_ath_union.tsv.gz')});r11a=Counter(r['state']for _,r in rows('r15_b_release_selected_sources.tsv.gz'));r11b=Counter(r['state']for _,r in rows('r15_b_release_profile_sources.tsv.gz'))
    assert h2==4902 and len(h3)==65 and sum(int(r['bounded_facts'])for r in h3)==200 and old[OPEN]>0
    gap_count=len(allrows('r15_b_release_unresolved_clusters.tsv.gz'))
    src={'H1 编程关系位置':native,'迁移旧区间':old,'375 准入记录的字段投影':fields}
    dump('r15_b_release_handoff_balances.tsv','axis denominator reader source_role scoped writable undecided',[(s,sum(q.values()),q[READ],q[ROLE],q[SCOPE],q[OPEN],q[UNSURE])for s,q in src.items()])
    def fmt(n):return f'{n:,}'
    def ledger_row(family,c):
        return '| '+family+' | '+' | '.join(fmt(x)for x in [sum(c.values()),c[READ],c[ROLE],c[SCOPE],c[OPEN],c[UNSURE]])+' |'
    s=f"""# R15 B · 编程与 Profile 暂存稿交接

[暂存 Wiki 首页](r15_stage/gpu_wiki/README.md) · [八个读者问题与前后对照](r15_b_读者反查.md) · [逐项可写清单](r15_b_release_write_queue.tsv)

B 的暂存交付共 **{pg} 页、{fmt(size)} 字节**，含根首页、五个编程栈的 46 页及 16 个 Profile 页。原版的 3,387 个 Programming 分片、38 个 Profile 分片及原首页共 108,130,691 字节，已冻结为讨论证据。有源码位置的旧页仍可能带截短表达式、只列局部变量或将多个合同误并到同一锚。批准口径与本次取舍分别见 [R2](r02_修订方案.md)、[R14 仲裁](r14_仲裁与执行记录.md)、[R14 B 评审落实](r14_b_评审修订.md)、[归档页 SHA 与路径](r15_b_evidence_page_hashes.tsv.gz)、[候选页 SHA 与体积](r15_b_publication.tsv)。

## 三类余额

| 独立分母 | 总数 | 已有具名正文 | ② 已证实仅来源角色 | 原范围／权源／限定位 | ① 已确认可写未写 | ③ 证据未定 |
|---|---:|---:|---:|---:|---:|---:|
{ledger_row('H1 编程关系成员位置',native)}
{ledger_row('迁移正文附属区间',old)}
{ledger_row('283 技术卡和 92 文档的非空字段及子项',fields)}

这些轴之间存在投影。一个历史命题可以横跨多个旧段，一条源码性质可以出现在不同修订，同一时间窗也可能有 stdout、CSV 和选题的三个入口。[可复算分母](r15_b_release_handoff_balances.tsv) · [全部 H1 条目的原表、物理行、角色、正文和动作](r15_b_release_members.tsv.gz) · [各源/修订/特征的三类数量和例外](r15_b_release_h1_editorial_slices.tsv.gz) · [旧区间的来源、修订、指纹、数量和核法](r15_b_release_old_slices.tsv.gz)

**① 已确认且仍需撰写。** H1 有 87 个 FlashInfer B200 窗和 22 个 LeetCUDA attention 窗。每项有真实例程、backend、输入或原命令、原卡、修订、行与可用的观察。另有 36 个 CUTLASS 位置支撑 SM90 TopologicalVisitor 的三项独立准入条件，即 EdgeTuple 为静态、顶层 rank 与节点数相等、节点数大于一。迁移附属原章留三个具体问题：H254 固定工作量加速上界，H362 一棵公共输入树给主输出和辅助输出，H366 grouped visitor 由全局 tile 找所属 GEMM 和局部 tile。这三个原命题覆盖 {old[OPEN]} 个旧区间。87、22 和 36 是位置／窗口数，多个窗口可按同工况组成一个对照问题。[逐项原命题、commit、路径、原条件及动作](r15_b_release_write_queue.tsv) · [36 处精确 gate](r15_b_release_known_native.tsv) · [三个原命题的范围指纹](r15_b_release_known_history.tsv)

本轮已把确认的新条件继续写入：SM103 组形状和动态 VS32 的拒编、两种存储深度、FlashMLA 分片合并、DeepGEMM 的分块 promotion、SM120 整 A 与逐行 PDL 和 B200 双 CTA 的 LoRA 容量，均可独立回答。H200 固定/变长 fused KDA 原先漏掉的 28 个工况已加到原比较页；另重读 FlashInfer 111 个 PERF 与 99 个运行头，写入 24 个 PERF、5 个有告警及 3 个被拒绝的运行。NVFP4 shuffle 一例可从 stdout 看出实际关闭 graph。[SM103 宿主检查](r15_stage/gpu_wiki/programming/cute-cpp/b300-blockscaled-gemm-layout.md#host-shape-and-vector) · [新稿对 34 个迁移记录补的具体条件](r15_b_release_reader_history.tsv) · [H200 原配对](r15_stage/gpu_wiki/programming/cuda-cpp/attention-measurement-windows.md#h200-fused-kda) · [运行样本与剩余具体条件](r15_b_release_benchmark_review.tsv.gz)

**② 已证实的来源角色。** 用原函数/测试体重建后，233 组的全部非几何测试体、suite、runner 和 oracle 相同，仅替换测试名与明确 tile/cluster 坐标，涉及 26,491 个位置。更换 dtype、scale、指针数组或参与 CTA 会产生不同合同。63 个 CCCL 家族的 1,694 个重载和 4,841 个编译测试保留 ISA、签名、目标和测试取函数指针的作用。FlashInfer 的 91 个无告警的运行头只索引相应的真实 PERF；LeetCUDA 的 221 个勾选项只登记作者列出的实现。字段账另外识别相同 what 的 when 摘要、出处、无正文的小节名以及仅列列名的 gist，原表数据各自复核。[测试体语义簇](r15_b_release_fixture_clusters.tsv) · [逐重载及取址测试](r15_b_release_cccl.tsv.gz) · [逐迁移字段](r15_b_release_payload_fields.tsv.gz)

**③ 有界未定。** H1 仍有 {fmt(native[UNSURE])} 个源位置待判。常见问题是完整 specialisation 与转发别名的区别、普通分片调用是否更换完成协议、原文缺板型或工作窗、参数片段未能证明与主文相同。严格按 blob、物理行、范围、原操作、作用域与权源折叠，同一原位置的未结记录（含①）得到 {fmt(gap_count)} 个来源簇，仍须判其语义。取同一父版本与技术原件，先对 dtype、scale、参与者、阶段、单位和时窗，再决定补文或仅作原位置。LeetCUDA 的 1,907 个时间行在专表给原文件及行，尚需核原设备／同批控制／完整验证；原范围另由 H1 成员账决定。旧段和迁移字段也各有独立余额，涉及原报告／运行环境缺失、仅见示意代码，以及公开实体尚未与具体旧句同义比对。[H1 有界源簇](r15_b_release_unresolved_clusters.tsv.gz) · [所有仓位与父锁](r15_b_release_locked_repos.tsv) · [逐文件资格及备核数量](r15_b_release_source_positions.tsv.gz) · [旧段至具名主文](r15_b_release_old_intervals.tsv.gz)

## H1、H2、H3 各自的取证边界

| 轴 | 已复核 | 签收时仍需追的事项 |
|---|---|---|
| H1 | 固定父锁涉及 72 仓位、65 个独立修订、187,661 个 blob 与 71 个 gitlink。805,644 个编程关系位置分属 10,319 组。group 8 的 32,880 个位置中，3,402 有正文、15,126 在旧范围处理栏、14,352 仍待独立判读。全部 7,434 个 CUTLASS 手册格可从版本、表头回到对应技术行或结构处置。 | 原始 R11 编程选题的 167,306 个底项仍有 {fmt(r11a['pending'])} 待判；Profile 选题的 4,111 个底项仍有 {fmt(r11b['pending'])} 待判。二者与 H1 成员有交叠。R13 的 scope 授权、其他卡和受限物件按原件继承。 |
| H2 | ATH 固定 4b36474c，B 的 417 个 R11 正式主键均有主文，原 UID 锚保留。22 个正式 search 分两批，首批 2 个格式键与 A 重合，第二批 6 个新键已由 A 收到。共同实名 {fmt(h2)}/6,219。 | 其余 1,317 个对象身份未由正式接口取得。待有具体问题的受支持导航、正式分页或授权导出。已实名对象仍分 measured、模型和限定位。 |
| H3 | 原来源簿固定 65 项、200 个有界事实，B 负责其中 69 项。另有 NVIDIA/cutlass 两个独立 commit，核过 4 个技术文件、两份 BSD-3 许可，字节和 362 个历史表格坐标一致，其中 356 项有正文、6 项是结构。 | 原先只在排除父仓出现的 362 个 H1 槽都保持排除；后来取得的官方文件作为版本增量单列。缺失原报告、私有窗口与跨卡验证沿原来源分别登记。 |

[H1 原手册 7,434 格及每个父槽](r15_b_release_manual_coverage.tsv.gz) · [R11 编程选题](r15_b_release_questions.tsv) · [Profile 底项](r15_b_release_profile_sources.tsv.gz) · [ATH 两批问题](r15_b_ath_queries.tsv)／[第二批](r15_b_ath_queries2.tsv) · [4,902 个共同 UID](r15_a_ath_union.tsv.gz) · [H3 来源及权源](r15_b_release_h3_sources.tsv) · [官方版本增量](r15_b_release_h3_delta.tsv)

## 851 个迁移记录与运行证据

全部 851 个固定 JSON 均按记录 ID、blob 和原范围重开。454 个有原记录主题的正文去向，397 个受范围、资格或索引性质限制；前一数字不代表 23,198 个附属区间已经写完。79 个准入 anti-strategy 分别读观察、根因和教训；14 个针对目标卡、数据格式或评测边界的重点纠错保留原记录身份。另逐一重开 283 个 technique-card 和 92 个 doc 的非空 what、when、caveats、summary、sections 和 implementation，包含 742 个原稿列出的小节。独立字段经审阅保留投影性质，其余原段继续按上表判读。[851 逐记录](r15_b_release_851.tsv.gz) · [375 份原件的 SHA 与字段](r15_b_release_375_review.tsv.gz) · [79 个反例](r15_b_release_anti_review.tsv) · [14 个定点纠错](r15_b_release_target_history.tsv)

- 48 个冻结算子的调用者、reference、输出或状态与验收各有主行。MXFP4 在 CPU PyTorch 2.10.0 的 28/14/15 三次各核 16,512 个 BF16 元素；本轮没有新的 B300 算子发射。[冻结合同](r15_b_release_operators.tsv) · [宿主 oracle](r15_b_oracle_replay.tsv)
- Moral 34 份原 NCU 的 9,601 列均与原 CSV 相符，5,644 个设备属性逐列交给 A，B 保留 3,957 个工具/计量列。9 个 BF16、18 个 copy、6 个 UMMA、1 个校准保留不同工况。66 组 PC 提供静态证据。另有 CycleScope 7 个 suite 的 500 个 active.max 参考窗，形状从版本化 manifest 的实际 shape 读出。[原报告导入](r15_b_ncu_reimport.tsv) · [字段与两岗路由](r15_b_release_report_fields.tsv.gz) · [PC](r15_b_release_pc.tsv) · [500 窗](r15_b_release_cyclescope.tsv)
- 480 个 ptxas 工件按工具版本、操作数和 target 分为 314 个已生成对象及 166 个拒绝。另用 nvcc 13.1.115 从 7 个 device-pass PTX 实读宏位，GCC 10.2.1 验 7 个 half 舍入样例和 CuTe 头静态断言。新增 SM103 probe 成功实例化两种表示并调用宿主谓词，同时重现动态 VS32 的编译失败。[工件](r15_b_release_builds.tsv) · [宏位](r15_b_release_arch_probe.tsv) · [CuTe/half](r15_b_release_cxx_checks.tsv) · [SM103 探针源码](r15_b_sm103_reader_check.cu) · [结果](r15_b_release_sm103_reader_probe.tsv)

本次在暂存树渲染核对全部页面，R13 的 24 个基础技术页和 191 个原锚均可达。按各分母检查 {fmt(nroute)} 个路由引用（含原锚核对），计 0 个问题。离线渲染核本地链接及回证目的地；外部网站本轮没有逐 URL 在线复访。交主管的阶段为 R15 候选，正式库尚未落盘，R18 全量与双人独立复读仍待执行。[渲染结果](r15_b_link_issues.tsv) · [逐轴检查](r15_b_release_route_checks.tsv) · [跨账异常](r15_b_release_route_issues.tsv) · [读者正文反查原表](r15_b_release_claim_sources.tsv.gz)
"""
    (D/'r15_b.md').write_text(s)
    print('handoff',native,old,fields,pg,size,nroute,'known queue row count',len(rows0))
if __name__=='__main__':run()
