"""Build the section / table-row index for the R15 editor and R16 existence check."""
from collections import defaultdict
from r13_a_plan import rows,write,uniq,dec,b_alias,CARD,INS,MEM,WARP,H100MIX,var_anchor,variants

# These questions identify the editorial units that readers use directly.
Q={
CARD+'identity':'读到 NVIDIA L20D、B300 SXM6 AC、CC 10.3 或 sm_103a，哪项能确定具体板型？',
CARD+'execution-limits':'一个 CTA 可住多少 warp？寄存器、SMEM 和 CTA/SM 如何分别限制 launch？',
CARD+'memory':'我的实例可见多少字节？哪一列适合用作 HBM 的带宽分母？',
CARD+'on-chip-memory':'L2 容量、可持久区、每 SM SMEM 和每 CTA 可申请量各是多少？',
CARD+'roofline':'用同源 dense 峰值和 HBM 带宽重算，BF16 等精度的脊点是多少？',
CARD+'interconnect':'双向 1.8 TB/s 对应什么端口？怎样找到一对实际 GPU 上的有效单向传输？',
CARD+'power-thermal':'板级限功、电功率和整机供电在哪些负载、时窗及散热条件下成立？',
CARD+'eight-gpu':'从单卡换算 HGX 或 DGX 时，哪些是平台原列，哪些只是显示值乘八？',
CARD+'compute':'FP32/FP64 的官方单卡值、旧均摊值及实际执行单元能区分到哪一步？',
CARD+'tensor-core':'FP4 的 14、13.5 和 TS/SS 上界怎样用于选择正确的峰值分母？',
CARD+'synchronization':'运行 cluster 或双 CTA 时，哪种参与和释放条件已有证据？',
CARD+'toolchain':'编译目标、采集器、驱动和离线导入器怎样逐次匹配？',
CARD+'numeric-behavior':'输入量化、累加器选择和舍入在哪个 descriptor 或数值检查中得到验证？',
WARP+'credux-max-f32':'为 warp max 估时，什么时候用 31 cyc，什么时候用 1.70–1.71 warp-inst/clk/SM？',
MEM+'pointer-chase':'工作集越过缓存后，一次实际依赖 load 需要多少周期或纳秒？',
MEM+'ldgsts-tma':'把 2/4/8 stages 和在途字节分开后，哪条 global→shared 通路更快？',
MEM+'p2p':'读矩阵 [0][1] 时谁发请求、数据向哪边流、分母是 MiB 还是访问次数？',
MEM+'multicast':'多目的发起之后，报告的是 rank0 自身完成还是所有目的到达？',
MEM+'local-peer-tma':'相同在途数、tile 大小下，本地 TMA 与远端 TMA 能送多少字节？',
MEM+'tma-issue':'4 KiB tensor 的发起、1 KiB linear 的斜率、单目的和多目的完成如何比较？',
MEM+'tmem-load-issue':'TMEM 连发一条到 64 条时，整窗、均摊和边际分别是多少？',
INS+'dfma-launch-gate':'为什么 138 个寄存器乘 416 或 448 个线程小于每 SM 容量，原机仍启动失败？',
INS+'tcgen05':'遇到 K96 的登记、发布模型和未通过复测，该保留哪个读数？',
INS+'mma-issue':'单 warp 累加、单次 commit/wait、连续多发和小 burst 的单位分别是什么？',
INS+'timing-windows':'来源登记、静态 SASS、发布模型、原跑与仅有判词的工况各能回答哪类问题？',
H100MIX:'原 QuACK 混合四次 shuffle 的读、写两组是在什么卡上测的，归一分母是什么？',
}
# Rows in the section file remain editorial addresses. Readers can open a label within
# the compact method/operand table; each measurement gets its own evidence and conditions.
def make():
    groups=defaultdict(list);primary={}
    for r in rows('r13_a_records.tsv.gz'):
        a=r['formal_anchor']
        if a.startswith(('hardware/','microbench/')): groups[a].append(r)
    for f,key,ans in [('r09_a_primary.tsv','page_anchor','主行值或判断'),('r09_b_h3_facts.tsv','proposed_anchor','usable_statement'),('r12_b_questions.tsv','candidate_anchor','result')]:
        for i,r in enumerate(rows(f),2):
            a=b_alias(r[key])
            if f=='r09_b_h3_facts.tsv':
                # The corrected upstream table maps product fields to their precise card section.
                continue
            if a.startswith(('hardware/','microbench/')):primary[a]=(r[ans],f'{f}:{i}',r.get('revision_or_limit') or r.get('证据性质与适用界限',''))
    for r in rows('r13_a_upstream.tsv.gz'):
        if r['source_line'].startswith('r09_b_h3_facts'):
            for a in r['formal_anchors'].split(' | '):
                if a.startswith(('hardware/','microbench/')):primary.setdefault(a,(r['usable_statement_or_disposition'],r['source_line'],r['scope_or_missing']))
    dv=defaultdict(list)
    for k,(ref,r) in dec.items():
        a=b_alias(r['main_anchor'])
        if a.startswith(('hardware/','microbench/')):
            dv[a].append(k)
            primary.setdefault(a,(r['reader_text'],ref,r['scope_or_missing']))
    vv={var_anchor(r):r for _,r in variants.values()}
    pages=defaultdict(list)
    sections=[]
    for a in sorted(set(groups)|set(primary)):
        page,frag=a.split('#'); rs=groups[a]
        best=sorted(rs,key=lambda r:(r['role'] in ('原格缺值','模型坐标','模型来源登记','重复样本归组','原运行重复','工况主行','执行证据') or r['role'].startswith('合并'),r['source_line'].startswith('r10_a_ath.tsv'),len(r['supported_statement_or_reason'])>1000,not r['supported_statement_or_reason']))[0] if rs else {}
        spec,proof,scope=primary.get(a,(best.get('supported_statement_or_reason',''),best.get('source_line',''),best.get('short_evidence','')))
        card=page.split('/')[-1].split('_hardware_datasheet')[0] if page.startswith('hardware/') else page.split('/')[2]
        slot=best.get('paragraph_or_table_row',''); op=vv.get(a)
        if a in Q:
            question=Q[a];style='可直接进入的段首；先写给工程决策的答案，按原测试窗/产品口径列小表。'
        elif op:
            question=f"{op['raw_name']} 在本次设备或编译靶上支持到哪一步，什么工况下有读数？"
            style='族内精确拼法的表行锚；逐列写操作数、SASS 出处、接受性/正确性、实测窗口和单位。'
        elif '#model-' in a:
            name=frag.removeprefix('model-')
            question=f'CycleScope 的 {name} 如何按原操作、形状和字段读模型？何处有原跑、结构回退或未登记项？'
            style='同版模型的条目或表行锚；用实际 file+JSON pointer 标定所选分支与字段，以作者登记补充来源级别。'
        elif 'software-target-presets-' in frag:
            field=frag.removeprefix('software-target-presets-')
            question=f'该版本调度器对指定 target tag 的 {field} 预设是什么，哪些 target 取同一组值？'
            style='软件对照小表的字段锚；相同值/分母合并列 tag 集合，单列例外与修订。表内保留每个目标的查找键。'
        elif page.startswith('hardware/'):
            question=f'{card} 的 {frag} 中，{best.get("paragraph_or_table_row",frag).split(" | ")[-1][:85]} 属哪个设备或模型口径？'
            style='规格按参数、单位、产品/架构原列和用途排列；软件假设、部署字段、旧分析和额定值分列。'
        else:
            question=f'{card} 上的 {frag} 在何种输入、路径和测时边界取得该结果？'
            style='用工况子表或原方法注记承载；原操作、方向、工况/分母、读数、单位和可复查键同列，失败与 null 各自标出。'
        pages[page].append(frag)
        sections.append(dict(formal_anchor=a,reader_question=question,placement=style,worked_answer_or_field=spec,short_example_proof=proof,qualified_by=scope,other_r12_issues='|'.join(dv.get(a,[])),example_row=slot,source_records=len(rs)))
    write('r13_a_sections.tsv.gz','formal_anchor reader_question placement worked_answer_or_field short_example_proof qualified_by other_r12_issues example_row source_records',sections)
    write('r13_a_pages.tsv','page anchors evidence_rows reader_entry',(
        dict(page=p,anchors=len(fr),evidence_rows=sum(len(groups[p+'#'+k]) for k in fr),reader_entry=' | '.join(k for k in fr if p+'#'+k in Q) or next((k for k in fr if not k.startswith('model-')),fr[0])) for p,fr in sorted(pages.items())))
    return sections
if __name__=='__main__':print(len(make()),'editorial anchors')
