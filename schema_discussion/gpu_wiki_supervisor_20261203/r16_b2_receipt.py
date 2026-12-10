"""Current B author receipt. The chair controls R17 admission and R18 independent reading."""
from r16_b2_core import *
from r16_a2_core import OLD,original
from r16_scope_arbiter import span,digest
from r13_b_catalog import unpack
def run():
    cc={r['candidate']:r for r in records('r16_b2_candidate_publication.tsv')};o=[]
    for q in records('r16_scope_arbiter_origins.tsv'):
        rp,rv,p=q['parent'],q['source_revision'],q['path'];bl,ss=original(rp,rv,p);a,b=int(q['first']),int(q['last']);assert bl==q['blob'];assert digest(span(ss,a,b))==q['independent_sha256'];row=cc[q['fact']];o.append((q['review'],q['fact'],row['primary'],rp,rv,p,bl,a,b,q['independent_sha256'],row['arbitration']))
    assert len(cc)==50 and len(o)==154 and set(k for k in cc)=={v[1] for v in o}
    dump('r16_b2_candidate_source_recheck.tsv','review candidate primary parent commit path blob first last source_sha256 arbitration',o)
    def vals(f):return list(records(f))
    e=list(records('r16_b2_frozen_baseline.tsv'));assert all(hashlib.sha256((D/r['file']).read_bytes()).hexdigest()==r['sha256'] for r in e)
    hist=[];allocated=set()
    for suff,size in [('',1269),('2',1940),('3',1474)]:
        f='r16_b2_old_A_handoff'+suff+'.tsv.gz';xs={r['r13_line']:r for r in records(f)};input0={r['r13_line']:r for r in records('r16_a2_old_B_handoff'+suff+'.tsv.gz')};assert set(xs)==set(input0) and not allocated&set(xs) and len(xs)==size;allocated.update(xs)
        for ident,r in xs.items():
            z=input0[ident];bl,ss=original('@old',OLD,z['path']);assert bl==z['blob'] and hash_text('\n'.join(ss[int(z['first'])-1:int(z['last'])]))==r['source_sha256']==z['sha256']
        ct=Counter(z['status'] for z in xs.values());hist.append((suff or '1',len(xs),ct[READ],ct[ROLE],ct[OUT],f))
    dump('r16_b2_historical_allocation_recheck.tsv','batch frozen readable source_only scoped proof',hist)
    pub=vals('r16_b2_publication.tsv');stale=[r['path'] for r in pub if hashlib.sha256((W/r['path']).read_bytes()).hexdigest()!=r['sha256']];li=vals('r16_b2_link_issues.tsv');bad=vals('r16_b2_ledger_anchor_issues.tsv.gz')
    ns=Counter(x['verification'] for x in records('r16_b2_origin_checks.tsv.gz'));prog=vals('r16_b2_full_projection_balance.tsv');own=vals('r16_b2_owner_balance.tsv');ba=vals('r16_b2_balance.tsv');counts=Counter(x['path'].split('/')[0] for x in pub);x=vals('r16_b2_R11_status.tsv.gz');remaining=Counter(q['owner'] for q in x if q['status']=='pending')
    corrections=vals('r16_b2_final_review_delta.tsv')
    changed_old={r['r13_line']:r for r in records('r16_b2_old_combined.tsv.gz')}
    changed_profile={r['table']+'@'+r['physical']:r for r in records('r16_b2_full_profile.tsv.gz')}
    adjustments=Counter()
    for r in corrections:
        row=(changed_old if r['axis']=='旧区间' else changed_profile)[r['original_key']]
        assert (row['status'],row['primary'])==(r['final_status'],r['final_primary']),r['original_key']
        blob,source=original('@old',OLD,r['path']);first,last=map(int,r['source_range'].split('-'))
        assert blob==r['blob'] and hash_text('\n'.join(source[first-1:last]))==r['original_sha256']
        adjustments[r['axis'],r['previous_status'],r['final_status']]+=1
    assert adjustments==Counter({('旧区间',READ,ROLE):45,('旧区间',READ,READ):1,('Profile','read','catalog'):1})
    p0='r16_b2_release_digests.tsv'
    sig=[]
    for f in ['r16_b2_publication.tsv','r16_b2_candidate_source_recheck.tsv','r16_b2_link_issues.tsv','r16_b2_origin_checks.tsv.gz','r16_b2_fixed_public_replies.tsv','r16_b2_checked_definition_sites.tsv.gz','r16_b2_type_directed_returns.tsv.gz','r16_b2_oracle_result_controls.tsv.gz','r16_b2_frozen_baseline.tsv','r16_b2_H1_combined.tsv.gz','r16_b2_H1_overlay.tsv.gz','r16_b2_H1_reverse.tsv.gz','r16_b2_owner_intersections.tsv','r16_b2_old_combined.tsv.gz','r16_b2_field_combined.tsv.gz','r16_b2_full_programming.tsv.gz','r16_b2_full_profile.tsv.gz','r16_b2_R11_status.tsv.gz','r16_b2_historical_allocation_recheck.tsv','r16_b2_old_A_handoff.tsv.gz','r16_b2_old_A_handoff2.tsv.gz','r16_b2_old_A_handoff3.tsv.gz','r16_b2_client_A_native.tsv.gz','r16_b2_client_A_R11.tsv.gz','r16_b2_transport_evidence.tsv.gz','r16_b2_control_object_digests.tsv','r16_b2_control_objects.tar.gz','r16_b2_docs_A_native.tsv.gz','r16_b2_docs_A_R11.tsv.gz','r16_b2_docs_coordinate_proofs.tsv.gz','r16_b2_author_counterexamples.tsv','r16_b2_public_source_objects.tar.gz','r16_b2_final_review_delta.tsv','r16_a2_old_signed.tsv.gz','r16_a2_profile_signed.tsv.gz','r16_b2_balance.tsv','r16_b2_projection_balance.tsv','r16_b2_full_projection_balance.tsv','r16_b2_ledger_checks.tsv','r16_b2_ledger_anchor_issues.tsv.gz']:
        if (D/f).exists():sig.append((f,hashlib.sha256((D/f).read_bytes()).hexdigest()))
    if (D/'r16_a2_native_B_help.tsv.gz').exists():
        in_h={r['member']:r for r in records('r16_a2_native_B_help.tsv.gz')};out_h={r['member']:r for r in records('r16_b2_client_A_native.tsv.gz')};assert set(in_h)==set(out_h) and len(in_h)==1195
        for member,r in out_h.items():
            z=in_h[member];assert all(z[k]==r[k] for k in ('path','blob','repo','revision','first')) and r['last']==(z['last'] or z['first'])
        in_r={(z['table'],z['physical']) for z in records('r16_a2_R11_B_help.tsv.gz')};ou={(z['table'],z['physical']) for z in records('r16_b2_client_A_R11.tsv.gz')};assert in_r==ou and len(ou)==2298
    manifest=dict(sig)['r16_b2_publication.tsv'];b=next(r for r in own if r['owner']=='B');pc,fc=prog
    h1=next(z for z in ba if z['axis']=='H1');oi=next(z for z in ba if z['axis']=='旧区间');field=next(z for z in ba if z['axis']=='JSON字段')
    w=['# R16 B 增量实施与出版回执',f'正式目录 GPU Wiki 的本次渲染清单 SHA-256 为 `{manifest}`。清单列每一页的路径和内容 SHA，联合来源账随 A 的后续回执刷新。 [页级清单](r16_b2_publication.tsv) · [实物指纹](r16_b2_release_digests.tsv) · [原判底表指纹](r16_b2_frozen_baseline.tsv)',
    '## 来源与独立投影',
    f'- B 委托的 9,494 个寻源组、206,250 个原 H1 成员逐键相等。{b["readable"]} 项去具名正文，{b["role"]} 项为已判来源，未判 {b["unresolved"]}，已知可写未刊 {b["known_writable"]}。A 的原分片为 5,297 组、79,399 成员；两岗分片无交集。[成员对账](r16_b2_owner_balance.tsv) · [集合与差集](r16_b2_owner_intersections.tsv) · [增量见证](r16_b2_H1_overlay.tsv.gz) · [正文反查原表/成员](r16_b2_H1_reverse.tsv.gz)',
    f'- 全 H1 分母 805,644，现未判 {h1["unresolved"]}。历史原区间 23,198，正文 {int(oi["readable"]):,}、来源 {int(oi["role"]):,}、范围 {int(oi["scoped"]):,}、未判 {oi["unresolved"]}。JSON 原字段 1,658 均判明，正文 {field["readable"]}、来源 {field["role"]}。历史委托到达签表后由 A 逐个复证合账。[三轴守恒](r16_b2_balance.tsv) · [历史](r16_b2_old_combined.tsv.gz) · [字段](r16_b2_field_combined.tsv.gz)',
    f'- R11 编程全分母 167,306，其中原未判 82,165（按原件 B 58,042、A 24,121、跨轴 2）；现全量正文 {pc["distinct_readable"]}、来源 {pc["source_role"]}、范围 {pc["scoped"]}、待判 {pc["unresolved"]}（A {remaining["A"]}、B {remaining["B"]}、跨轴 {remaining["cross"]}）。逐题原始表与物理起始行保持不变。全部原坐标或完整等义依赖查实后才接入。另直接核 A 原件 1,319 项，其中 270 PTX、297 类型关联、752 具名或普通接口。[全编程逐题](r16_b2_full_programming.tsv.gz) · [原未判展开](r16_b2_R11_status.tsv.gz) · [部分行/各实参及控制](r16_b2_client_r11_proofs.tsv.gz)',
    f'- R11 Profile 全 4,111，正文 {fc["distinct_readable"]}、来源 {fc["source_role"]}、范围 {fc["scoped"]}、待判 {fc["unresolved"]}。旧状态 A 的 928 项均是有具体主行的 ATH A 类正文；661 项最新原位回执沿 A 的读者/来源/范围归一。[全 Profile 逐题](r16_b2_full_profile.tsv.gz) · [两轴核数](r16_b2_full_projection_balance.tsv)',
    '- 终读逐键改判 45 个仅指向书目或路径的旧段和 Profile 309（原文 L249），均归入来源。旧段 11387（L251）保留为正文并改指 RTX PRO 5000 两阶段对照：1824.88/1734.85≈1.052×，旧作者写作 1.07×。47 条差异均复核原 blob 和行区间 SHA。[逐条改判与原位](r16_b2_final_review_delta.tsv)',
    '- A 的另一份定向集合包括 1,195 个原 H1 和 2,298 个 R11。NCCL/NIXL 的版本化函数表、非阻塞 connect/accept、注册与 flush、tuner fallback 和不同 stream 模式，各自按实际形参/返回、使用点和文档条件核实。68 个只有命中行的 target_actions 条目按该单行报告。[H1](r16_b2_client_A_native.tsv.gz) · [R11](r16_b2_client_A_R11.tsv.gz) · [物理逐行及原定义](r16_b2_transport_evidence.tsv.gz)',
    '- A 最后定向的 313 个项目手册 H1、95 个独立 R11 已交带逐行 SHA 的回执，覆盖 91 个固定父仓/路径组合。593 个原/补读区间包括原 project_docs 的全部 141 个接口或版本注记，58 个项目入口均有另查的技术段。FlashMLA 的 dense decode GB/s 与 TFLOP/s、QuACK 的 MXFP8 专属 varlen scale 上界、FFPA 的安装/运行时布尔开关与 dense D 整除条件分别落在对应问题。[手册 H1](r16_b2_docs_A_native.tsv.gz) · [原 R11](r16_b2_docs_A_R11.tsv.gz) · [所有范围 SHA](r16_b2_docs_coordinate_proofs.tsv.gz)',
    '## 改变读者决定的证据',
    '- 按各自实际消费槽复原 972 个卷积、2,440 个 collective GEMM 与 6,156 个 device/warp/CTA 测试用例。fprop、dgrad、wgrad 的 X/W/Y 分工、未消费的 ElementOut、对齐、输出 dtype、融合 epsilon、驱动跳过与执行/验证分开。相同 shape 的两份 CuTe 布局 CPU 回放给 size 6/6、cosize 6/10、坐标偏移 5/9、别名写回 19。[卷积用例](r16_b2_cases_conv.tsv.gz) · [GEMM 调用与驱动](r16_b2_collective_witness.tsv.gz) · [分层测试](r16_b2_native_test_witness.tsv.gz) · [布局回放](r16_b2_layout_control.tsv)',
    '- 七个固定 CUTLASS 源树、19 个宿主注册器工况保留候选和 Manifest 过滤（469,542 次候选）。SM103a 的专用生成入口由 12.9 的 0 变为 13.0 的 1,080；属于生成器结果，并未把这些模板升级为编译或设备实跑。[生成器输入/接纳](r16_b2_generator_runs.tsv) · [产生的具名对象](r16_b2_generator_objects.tsv.gz)',
    '- 对模板绑定先核真实作用域与可证明的有序选择；对实际调用补显式 template mode、按形参读取返回，对同一物理定义的两种解析表示去重。数值/迭代器/状态/驱动返回各自成题。不同接收者、运行时分支、目标和阈值保留。[绑定适用域](r16_b2_binding_domains.tsv.gz) · [同一物理重载](r16_b2_checked_definition_sites.tsv.gz) · [显式 mode 与形参](r16_b2_type_directed_returns.tsv.gz) · [验收实义](r16_b2_oracle_result_controls.tsv.gz)',
    f'- 仲裁 50 题逐个回到原件：max1 17 与 max2 33，含卷积交叉题；154 个原范围（76+78）按 commit:path→blob→原行 SHA 独立复验。46 项可回到渲染锚，另 4 项明确为来源/排除；CTAD 与浮点内部 trait 有来源、未另立读者题。[50 题处置与逆向反例](r16_b2_candidate_publication.tsv) · [154 个 SHA](r16_b2_candidate_source_recheck.tsv)',
    '- 三次定向旧段交接独占 4,683 个 R13 原 ID，逐个还原原 blob、行界、SHA；不取整篇抵账。包括 12 个 ld.red 构建（两个指令 × 六靶）、98 个普通 PTX/目标对照、仅改 PTX 入口名的六份模块、CPU 二进制浮点逐加和与容量/单位核算。源输入均为示例或固定源码，旧 benchmark 的纸面数字沿原作者口径。[三个冻结批次](r16_b2_historical_allocation_recheck.tsv) · [指令与目标](r16_b2_old_ptx_controls.tsv) · [同 PTX 改入口](r16_b2_isolated_ptx_name_comparison.tsv) · [TMEM 归约静态验证](r16_b2_old3_ldred_builds.tsv) · [FP16 反例](r16_b2_old3_accumulation_controls.tsv) · [116 组输入、汇编日志和实际生成物](r16_b2_control_objects.tar.gz)',
    '- 编者对 11 个增补段逐一改输入再查正式正文及原凭，含 generic 与 family SM103、PTX 名字对照、QuACK 字节单位和通信连接空句柄。只记作者自检，不替 R18 的两份独立读者初答。[11 个反例](r16_b2_author_counterexamples.tsv)',
    '## 正式树与边界',
    f'- 从唯一根渲染 {len(pub)} 页，其中 Programming {counts["programming"]}、Profile {counts["profile"]}。本轮链接、重复锚及可达性问题 {len(li)}；非空账项主行失锚 {len(bad)}；清单落盘后检查时有 {len(stale)} 页被其后写入。全项目 SHA 以双方共同认定的最终版本为准。[链接和根可达性](r16_b2_link_issues.tsv) · [逐账锚复核](r16_b2_ledger_checks.tsv) · [缺项](r16_b2_ledger_anchor_issues.tsv.gz)',
    f'- 去重外链 {sum(ns.values())} 个，其中固定 Git 对象 {ns["固定 Git 对象"]}，作者采集对象 {ns["固定作者采集件"]}，按固定公开原文另复取 {ns["固定公开版本已复取"]}；其余厂商手册或项目入口按版本列举，未逐项对网络可用性作承诺。[来源分级及范围](r16_b2_origin_checks.tsv.gz) · [外部固定返回](r16_b2_fixed_public_replies.tsv) · [8 份原始公开文件](r16_b2_public_source_objects.tar.gz) · [源行界缺项](r16_b2_origin_issues.tsv)',
    '- 原 ATH 授权只覆盖既有 4,902/6,219 个实名对象，当时未具名的 1,317 个仍用正式接口边界；原模块缺失、原卡/采集权限不足与外部作者计时不改证据级。B 岗的独立分母已查实；全量 R16 由主管依跨岗真实余额签收，R17 全轮需该放行，R18 另取两名非作者的独立初答与回源。[主管范围与签收要求](r16_范围仲裁与执行记录.md)',
    '复算顺序为 r16_b2_crosswalk.py、r16_b2_combine.py、r16_b2_full_projections.py、r16_b2_reverse_check.py，再以 r16_b2_publication_check.py 和 r16_b2_receipt.py 更新本页与指纹。后三项为正式树与汇总核验，不会改动第一轮冻结底表。']
    (D/'r16_b2.md').write_text('\n\n'.join(w)+'\n')
    sig.append(('r16_b2.md',hashlib.sha256((D/'r16_b2.md').read_bytes()).hexdigest()))
    dump(p0,'artifact sha256',sig)
    print('receipt',len(pub),len(bad),len(li),len(stale),manifest)
if __name__=='__main__':run()
