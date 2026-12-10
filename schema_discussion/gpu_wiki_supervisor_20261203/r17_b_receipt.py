from r17_b_compact import *
from r17_b_verify import owned
def sha(f):
    ob=hashlib.sha256()
    with f.open('rb') as src:
        for v in iter(lambda:src.read(4*1024**2),b''):ob.update(v)
    return ob.hexdigest()
def run():
    before={r['path']:r for r in tab(D/'r17_b_baseline.tsv')};after={r['path']:r for r in tab(D/'r17_b_published.tsv')}
    for p,r in after.items():assert sha(W/p)==r['sha256'],p
    origs={r['url']:r for r in tab(D/'r17_b_source_recheck.tsv.gz')}
    assert not list(tab(D/'r17_b_source_recheck_issues.tsv')) and not list(tab(D/'r17_b_ledger_issues.tsv')) and not list(tab(D/'r17_b_render_issues.tsv')) and not list(tab(D/'r17_b_claim_issues.tsv.gz'))
    rt=next(tab(D/'r17_b_render.tsv'));assert int(rt['B_reachable'])==len(after) and rt['issues']=='0'
    claims=list(tab(D/'r17_b_claim_balance.tsv'));conservation=list(tab(D/'r17_b_axes.tsv'));rev=next(tab(D/'r17_b_reverse_balance.tsv'));roles=Counter(r['role'] for r in tab(D/'r17_b_anchor_map.tsv.gz'))
    sources0={r['url']:r for r in tab(D/'r16_b2_origin_checks.tsv.gz')}
    added=sorted(set(origs)-set(sources0))
    write('new_source_intervals.tsv','url role object first last span_sha256',((u,origs[u]['proof'],origs[u]['object_id'],origs[u]['first'],origs[u]['last'],origs[u]['original_interval_sha256']) for u in added))
    p='programming/cuda-cpp/launch-and-data-movement.md';dg='programming/cute-cpp/diagnosing-instantiation-errors.md';th='programming/cuda-cpp/iterator-arguments-and-policy.md';q='programming/cute-cpp/operator-selection-bindings.md';prof='profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-bf16-gemm.md'
    samples=[
       (p,'cudaGetDevice(&device_id)、&saveDev、&savedDev 及其他仓的同 API 各列传入值','device-count-query','CUTLASS 改写 device_id 后读取当前线程的 SM 数，出错返回 0；NCCL 按是否提前退出决定能否恢复设备。','r17_b_device_sites.tsv'),
       (dg,'逐特化签名、CUTE_STATIC_ASSERT_V 与下游调用堆栈','static-layout-counterexample','同一 shape 改第二个 stride：元素数均为 6，cosize 从 10 变成 6，最后断言拒编。','r17_b_static_rejection.tsv'),
       (q,'三个固定树中的 MMA_N_SFB 类型和中间变量','sfb-width-sm103','SM103 仅 192→256；另一路用 Blk_MN=128 向上对齐。N=64 作为算式输入为 64/128，真实 tile 另验。','r17_b_new_source_intervals.tsv'),
       (th,'每个调用点的实参个数、select_system、stencil 与局部迭代器反复展开','thrust-copy-if','[4,1,6] 取偶数输出 [4,6]、返回 out+2；换 discard 测的是推进量。','r17_b_cited_source_edges.tsv.gz'),
       (prof,'多份公开报告与重放 CLI','rectangular','06/07 的单次 duration 是 193408/121792 ns；06 报告有 1077597184 B DRAM read，0 个该键的实例。','r17_b_report_import.tsv')]
    write('before_after.tsv','page before_bytes before_lines after_bytes after_lines original_pattern reader_primary independently_checkable_effect source_receipt',((p,before[p]['bytes'],before[p]['lines'],after[p]['bytes'],after[p]['lines'],pre,p+'#'+frag,expl,src) for p,pre,frag,expl,src in samples))
    bb=sum(int(r['bytes']) for r in before.values());ab=sum(int(r['bytes']) for r in after.values());changed=sum(p not in after or before[p]['sha256']!=after[p]['sha256'] for p in before)
    lines=['# R17 B 程序、工具与四入口签收回执','',
      f'正式树位于 `../../gpu_wiki/`。B 管辖的 {len(before)} 个原页逐字节匹配 R16 冻结出版清单。R17 将六对上游/客户端的同主题 CuTe C++ 绑定合为六个问题页，现有 {len(after)} 个 B 页，合计 {ab:,} B，原有 {bb:,} B。发生内容变化或归并的原页共 {changed} 个。公开树的逐页 SHA-256 与位置见 [出版清单](r17_b_published.tsv)，清单文件本身为 `{sha(D/"r17_b_published.tsv")}`。 [冻结原页](r17_b_baseline.tsv) · [R16 冻结物复核](r17_b_r16_frozen_check.tsv)','',
      '## 从工程问题到原件','',
      f'- 当前设备专题沿 76 个原主锚和 60 个调用/辅助定义区间区分了 13 项实际选择。相同的输出 ordinal 会被 CUTLASS 用来覆盖传入的设备号、被 NVSHMEM 与显式请求比较，或在两条不同 NCCL 退出路径中保存/恢复。完整原调用、局部变量名与固定对象留在讨论区。[可直接答题的分歧](../../gpu_wiki/{p}#device-count-query) · [原位](r17_b_device_sites.tsv)',
      f'- C++ 诊断先区分编译器可用宏、设备目标宏和实例化断言，再按 A/B 的空间、轴、stride 和流水级选择检查。用定版 CUTLASS 头实际编译了同一 (2,3) 布局的通过与拒绝两例。SFB 的 192 特例和按 chunk 向上取整分成两处实义。[断言对照](../../gpu_wiki/{dg}#static-layout-counterexample) · [SFB](../../gpu_wiki/{q}#sfb-width-chunk) · [编译回执](r17_b_static_rejection.tsv)',
      '- 三个 CPU 参考分别检查全 D 的 16,512 项，值为 28、14、15。另复编三个既有 C++ 用例及新的 CUDA host 调用示例。使用 NCU 2025.4.1.0 重导原作者 2025.4.0.0 的 9 份 GEMM 报告，各一 range、一 action；本轮没有新增这些 kernel 的目标卡运行。[执行回执](r17_b_examples.tsv) · [九个实际 action](r17_b_report_import.tsv)',
      '- 首页四入口按卡、指令与访存、编程、工具分别进入。程序↔报告、静态诊断↔真实模板、通信↔线程设备号、同一非方阵↔同 action 指标均有回程。完整根可达性及内部片段按重新渲染结果计算。[首页](../../gpu_wiki/README.md) · [双向与补回的主题边](r17_b_navigation.tsv) · [B 渲染](r17_b_render.tsv) · [统一树渲染](r17_b_whole_tree_render.tsv)','',
      '## 分母与出入账','',
      f'B 范围原有 119,863 个显式主锚或同一行的来源别名。逐个处置为正文 {roles["正文"]:,}、纯来源 {roles["来源"]:,}、原组标题导航 {roles["导航"]:,}。每个新锚绑定到实际解释、表行或导航目的地；相邻但指向同一可见行的来源别名合到该行，真实数值、条件与已有跨页入口照旧可辨。14 个账轴各自计数，不跨轴求和。[原主锚与可见结果](r17_b_anchor_map.tsv.gz) · [未成原正式主行的语法出处](r17_b_source_rows.tsv.gz)','',
      '| 轴 | R16 完整母数 | 有 B 原主行的源项 | 这批 B 关系中的正文 / 入口 / 来源 | R17 不同读者位置 |','|---|---:|---:|---:|---:|']
    for r in conservation:lines+=['| '+r['axis']+' | '+r['frozen_rows']+' | '+r['B_member_rows']+' | '+r['reader_edges']+' / '+r['navigation_edges']+' / '+r['source_edges']+' | '+r['distinct_target']+' |']
    lines.insert(2,'R18 的固定读本采用 [全库 340 页统一清单](r17_final_path_sha256.tsv)，SHA-256 为 `'+sha(D/'r17_final_path_sha256.tsv')+'`。它取代原 31d15e… 全库暂存清单；B 的最终页清单取代 ccc413… 暂存版本。A 的 197 个、B 的 143 个 owner 哈希与当前文件逐项一致。[统一清单复证](r17_b_unified_manifest_check.tsv)')
    lines.insert(3,'')
    lines+=['',f'对独立的物理原行与投影表，反向重新展开并比对 {int(rev["independently_reexpanded_source_edges"]):,} 个“账轴原行—最终答案”关系。H1 的 repo、revision、blob、原行和物理来源表保留；R11 使用原表名、physical 与 selector，旧历史使用原文件、起止行和摘要。未命中 B 原主行的全轴原件仍保留 R16 已判边界和 A 的独立实施去向。B 表中的 417 条 ATH 具名来源投影只指此轴子集，R16 的 4,902/6,219 个正式身份和其余 1,317 个接口边界继续沿用。 [各轴分母](r17_b_axes.tsv) · [源→答案](r17_b_source_to_answer.tsv.gz) · [答案→源](r17_b_answer_to_source.tsv.gz) · [反向复算](r17_b_reverse_balance.tsv)','',
      '## 复验范围','',
      f'- 逐一检查 {sum(int(r["original_primary_count"]) for r in claims):,} 个重组或改记来源的原主行指纹与实际处置，检查原值出现在目标行、同位替换能重建原选择、固定槽和变槽能重建模板、或具名消费者的后果确有对应文字。范围处置按原文件/语法/实际效果逐项留因果。此为作者全量复核；R18 的非作者盲读另签。[检查种类与数量](r17_b_claim_balance.tsv) · [逐项回执](r17_b_claim_checks.tsv.gz) · [原列与全部原行出处](r17_b_source_rows.tsv.gz)',
      f'- R16 旧 B 来源 URL {len(sources0):,} 个，R17 新增或恢复 {len(added)} 个固定原文／厂商手册定位。正式正文去重外链 {int(rt["B_external_unique"]):,} 个。逐原件定版树、blob、范围和行 SHA 的核查同时覆盖正文保留和转入反查的旧引用。厂商手册/项目入口维持原证据等级，没有把网络可持续性算成固定 Git 对象。[逐来源核查](r17_b_source_recheck.tsv.gz) · [来源分类](r17_b_source_classes.tsv) · [新增定位](r17_b_new_source_intervals.tsv) · [PTX 正文、渲染与厂商 fragment](r17_b_ptx_vendor_anchor.tsv) · [正文与来源上下文](r17_b_question_to_citations.tsv.gz)',
      f'- R13 的 191 个 B 必需入口和 R14 样章 26 个 B 显式入口仍在。R16 两评 50 题有 46 个正文/限界去向和 4 个来源/范围处置；154 段从固定 Git 原文再次校验。重渲染覆盖正式树 {rt["whole_tree_pages"]} 页，首页可达 {rt["root_reachable"]} 页，B 出入链、同页重复锚、原账落点和参数变体核查均无未决项。[R14 26 入点](r17_b_r14_entries.tsv) · [50 题](r17_b_candidates.tsv) · [154 段](r17_b_candidate_sources.tsv) · [前后五题](r17_b_before_after.tsv)',
      '- 另从原始 Markdown 反查实际渲染，修复了 PTX 助记符中裸写的角括号吞掉手册链接与返回寄存器题的交叉链接。所有 B 页明写的正文链接均实际可点击。对含嵌套构造器实参的 is_same 类型断言另按完整两侧类型核对，包括 cuda::std 命名空间。[链接字面与渲染差集](r17_b_unrendered_links.tsv) · [嵌套类型回放](r17_b_type_comparison.tsv)',
      '- 对于只提供模板转发、普通宿主标准库一致性测试、日志或授权文字的原位，讨论区可倒查原句和具体处置。一个类型/模板例出现于相同物理文件，不自动并入另一个不同的测试动作；206 个重复集体 GEMM 用例以所有原仓、blob、首尾行相等核到原驱动，再接到最终变体。','',
      '复跑从 r17_b_compact.py publish 开始，以 r17_b_navigation.py 回接实际主题；r17_b_verify.py 分别以 render、ledger 运行，然后执行 r17_b_claims.py、r17_b_origins.py、r17_b_evidence.py、r17_b_probes.py。定版的原树快照、对照源集、脚本、逐项结果和本回执的哈希均列在 [交付指纹](r17_b_delivery_sha256.tsv)。']
    (D/'r17_b.md').write_text('\n'.join(lines)+'\n')
    files=[D/'r17_b.md',D/'r17_final_path_sha256.tsv']+[f for f in sorted(D.glob('r17_b_*')) if f.is_file() and f.name!='r17_b_delivery_sha256.tsv']
    write('delivery_sha256.tsv','discussion_relative_path bytes sha256',((f.name,f.stat().st_size,sha(f)) for f in files))
    print('publication SHA',sha(D/'r17_b_published.tsv'),'delivery SHA',sha(D/'r17_b_delivery_sha256.tsv'),flush=True)
if __name__=='__main__':run()
