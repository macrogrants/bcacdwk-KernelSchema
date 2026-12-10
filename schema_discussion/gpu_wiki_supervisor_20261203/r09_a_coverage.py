"""Classify coverage and link prior records without treating the size of an index as useful facts."""
from r09_a_join import rows, index, loc, merged_indices, emit, D, CYCLE
from collections import Counter
from pathlib import Path
import re, csv,json,gzip,hashlib

def matrix():
    headers="R6_group|question|decision_by_scope|H1_material_and_limit|H2_original_basis|R7A|R7B|R8A|R8B|R9_primaries|missing_material|H4_H5_anchors"
    q=rows("r06_a_r7.tsv"); prim=rows("r09_a_primary.tsv"); gaps=rows("r09_a_gaps.tsv")
    status=[
      ("商品 CC/原机资源已补；历史身份映射仍缺","r03_a_hardware_records.tsv:380–385,400–401；r03_a_case0_device_fields.tsv"),
      ("单卡额定已补；保留整机均摊和操作特定测量","r03_a_hardware_source_cells.tsv:435,443–444；r03_a_hardware_records.tsv:386–397"),
      ("产品/实例/路径均有主行；原厂容量解释与完整拓扑仍缺","r03_a_hardware_records.tsv:398–399；r03_a_case0_device_fields.tsv"),
      ("四工具链静态判定已补；34键原性能仍缺，2 个 blocked 精确保留","r03_b_chain.tsv；r03_b_sm103_tests.tsv；r03_b_cccl_ptx.tsv.gz"),
      ("操作数和编译窗已解；保留 ATH 编译/运行分歧","r03_b_cccl_ptx.tsv.gz 为 wrapper 证据；本题无对应运行"),
      ("规范、局部 5/5 和反例各有主行；安全可移植合同取原厂","r03_b_cccl_ptx.tsv.gz；r03_b_chain.tsv 的两 CTA 例仅静态"),
      ("dtype、读法、CPU oracle 已解；现场内部精度仍缺","r03_b_sm103_tests.tsv 为其他配置断言；无匹配长 K 读回"),
      ("PTX 协议和独立校准已补；无同 run multicast HBM 对照","r03_b_cccl_ptx.tsv.gz 的 cp.async/TMA wrappers 为合同"),
      ("不同窗口有实测，曾缺轴与结构格各列，旧尾等仍待证","r03_a_device_and_microbench.tsv 的独立/混跑窗另归原设备"),
      ("H1/H2 同拼法的独立与依赖测法各自保留，外援 QuACK 完全重复","r03_a_device_and_microbench.tsv:7–8,16–22；源 CUDA+笔记可回 blob"),
      ("历史失败/错误算术已纠；静态分区给可复算解释；真实错误码仍缺","r03_a_case0_device_fields.tsv 的寄存器上限来自另一 kernel"),
      ("按工作集、缓存、定时和统计分别覆盖；CycleScope 原 r2 条件冲突","r03_a_device_and_microbench.tsv 与 r03_a_design_archive_cells.tsv 的其他卡/旧档按原模型授权"),
      ("原 case 拥有运行证书；三个公开栈按版本保留源码、编译、门禁和运行的差别","r03_b_case.md；r03_b_chain.tsv；r03_b_sm103_tests.tsv；r02_b.md"),
      ("原 case 时间已核，异机真报告可教读 raw；同 case 缺计数","r03_b_case.md；r03_a_case0_device_fields.tsv（166 字段）")]
    refs=["r07_a_gap_matrix.tsv","r07_b_gaps.tsv","r08_a_gap_matrix.tsv","r08_b_gaps.tsv"]
    related=[index(f,list(rows(f)[0])[0]) for f in refs]
    out=[]
    for i,r in enumerate(q):
        gid=f"{i+1:02}"; k=r["question_group"]; chosen=[(n,p) for n,p in enumerate(prim,2) if p["group"]==gid]
        missing=[n for n,g in enumerate(gaps,2) if g["group"]==gid]
        assert chosen and missing
        out.append([gid+" "+k,r["question"],status[i][0],status[i][1],r["exact_local_basis"],
                    *[loc(f,idx[k][0]) for f,idx in zip(refs,related)],"; ".join(f'{p["primary_id"]}@{loc("r09_a_primary.tsv",n)}' for n,p in chosen),
                    loc("r09_a_gaps.tsv",merged_indices(missing)),"; ".join(dict.fromkeys(p["page_anchor"] for _,p in chosen))])
    emit("matrix",headers,out)

def inventory():
    catalog = [
      ("H1","固定源树","r03_b_coverage.tsv r03_a_verified_sources.tsv r03_a_locks.tsv r03_a_directories.tsv r03_a_files.tsv.gz","72 位置、65 修订；71 个父锁、187661 blob、17837 个目录位置；同一对象多路径保留","H1 来源分母，非知识分母"),
      ("H1","卡档/历史/微测","r03_a_hardware_records.tsv r03_a_hardware_source_cells.tsv r03_a_historical_sources.tsv r03_a_device_and_microbench.tsv r03_a_case0_device_fields.tsv r09_a_h1_card.tsv","B300 存量按原设备、历史列及样例定位；旧表、迁移字段和引用合并到同来源","其它卡按 H1 原范围，不在 H3 检索"),
      ("H1","源码/合同与迁移","r03_b_routes.tsv.gz r03_b_supplement_routes.tsv.gz r03_b_record_fields.tsv r03_b_migration_origins.tsv.gz","687753 个首轮行关系中 513672 主键、174081 合并；旧稿迁移按源定位","syntax、声明、参数、测试点和生成文档不能按行声明可直接应用或 B300 实测"),
      ("H1","SM103 实作/测试与报告","r03_b_chain.tsv r03_b_sm103_tests.tsv r03_b_cccl_ptx.tsv.gz r03_b_cccl_ptx_tests.tsv.gz r03_b_reports.tsv.gz r03_b_ncu_rules.tsv","39 个 TEST、两个同构建静态函数；历史 case0 正确性/5 次采集另有固定证书","测试声明、同对象 site、NCU 样本分别核账"),
      ("H2","原生覆盖/观测/重复","r06_a_topic_coverage.tsv r06_a_cell_families.tsv r06_a_instruction_families.tsv r06_a_routes.tsv r06_a_observations.tsv r06_a_source_merges.tsv r06_a_open.tsv","正式 6219，取得 4842；1055 cell、320 quantity、1 component、1 page 的身份未返回","取得的 1468 finding、1368 quantity、1151 cell、313 mapping、144 instr、136 component、111 page、82 dead、42 pending、24 technique、3 schema 互不以投影补项"),
      ("H2","变体/历史 CSV/轴/准确性","r06_a_csv_replay.tsv r06_b_corrections.tsv r06_b_curves.tsv r06_b_boundaries.tsv r06_b_registers.tsv r05_a_variants.tsv r05_a_fields.tsv","31 指令族，144 原子、178 投影；108 有测量、34 判词、2 拒绝；184 历史行（178 完整+1 部分+5 缺首）；R6B 30 轴","交叉原证据维持独立坐标；同物理行与两进程汇总仍归各自记录"),
      ("H3","定点问题与候选","r06_a_r7.tsv r07_a_gap_matrix.tsv r07_b_gaps.tsv r08_a_gap_matrix.tsv r08_b_gaps.tsv r07_b_candidates.tsv r08_a_candidates.tsv r08_b_sources.tsv","14问题、19候选；R8B 20个来源中最后一项是既有 H1 私有 case","见 r09_a_matrix/candidates/gaps"),
      ("H3","官方卡档/合同/工具定义","r07_a_sources.tsv r07_a_hardware.tsv r07_a_programming.tsv r07_a_locators.tsv r07_a_occupancy.tsv r07_a_compilers.tsv r08_a_manual.tsv r08_a_sass_manual.tsv r08_b_metrics.tsv r08_b_official.tsv r08_b_nv_tool.tsv","27 H 与 31 P 是具体事实，103 原章定位含多章节，6 占用率模型、41 PTX 锚点、24 SASS 表、16 个 NCU 键、19 官方定位","定义/版本范围/算法与实测分开引用"),
      ("H3","静态构建/编程/参考","r08_a_builds.tsv r08_a_version_builds.tsv r08_a_build_tools.tsv r08_a_version_tools.tsv r08_a_34.tsv r08_a_cute_builds.tsv r08_a_dsl.tsv r08_a_rounding.tsv r08_a_case0_gates.tsv r08_a_programming.tsv r08_a_dsl_distribution.tsv r09_a_partial34.tsv r09_a_34_sources.tsv","480 个独立 CPU 汇编；34×3 属其中 192 次，C++ 9 个函数/模块行不是9个独立构建，DSL3成功和2门禁，CPU 参考与历史验证分开","H1案例的源码到静态 PC 不等价于该历史 launch 的 module/PC"),
      ("H3","CycleScope 摘要/模型/实机 reference","r07_b_source_rows.tsv r08_a_observations.tsv r08_a_windows.tsv r08_a_cycle_coordinates.tsv.gz r08_a_cycle_registry.tsv r08_a_cycle_coverage.tsv r09_a_tma.tsv r09_a_reference.tsv r09_a_reference_sources.tsv r09_a_registry.tsv r09_a_wave.tsv r09_a_capture.tsv r09_a_capture_sources.tsv r09_a_tree_check.tsv","55 原摘要行、10 时窗、12 个 r5 TMA 锚点；12344 发布模型坐标、318 登记源+1未注册，500 选中 reference 共7套 case manifest","注册源、模型坐标、汇总行和原始硬件样本不能相加；准确重复见 r09_a_r7_cross.tsv"),
      ("H3","Moral 成员/报告/事件及凝聚统计","r08_b_study_routes.tsv r08_b_study_rows.tsv.gz r08_b_study_json.tsv.gz r08_b_study_logs.tsv.gz r08_b_csv_tables.tsv r08_b_launches.tsv r08_b_report_fields.tsv.gz r08_b_presence.tsv r08_b_gemm_pairs.tsv r08_b_aggregate_audit.tsv r08_b_cpu_reproduction.tsv r08_b_case_scope.tsv","155 文件，34 报告×1 result，9601 个 manifest/报告列位置，544键存在性；36541 CSV 行中三轮90个样本每配置、42配置；16个 CPU 产品","同 CSV/报告数值和 reader 回放作为验证／同源，不再起实验主行"),
      ("H3","gpu004 矩阵/hand-off/CFBI","r08_b_nvbandwidth.tsv r08_b_napkin_fields.tsv.gz r08_b_napkin_runs.tsv r08_b_napkin_shapes.tsv r08_b_flash_fields.tsv r08_b_flash_missing.tsv r08_b_h2_pairs.tsv r09_a_memory.tsv","30 格=16有效 copy +4有效 latency +10 N/A；4快照、40内嵌 shape 分别按采集时间；73个 H2 交叉格；6个 FlashKDA 原输入未见","作者聚合、算法、资源 API、单次 capture 和 H2 探针分别保留")]
    out=[]
    for stage,kind,ss,meaning,decision in catalog:
        counts=[]
        for f in dict.fromkeys(ss.split()):
            p=D/f
            with (gzip.open if f.endswith("gz") else open)(p,"rt") as stream:
                table=csv.reader(stream,delimiter="\t");next(table); total=sum(1 for _ in table)
            counts.append(f+"="+str(total))
        out.append([stage,kind,"; ".join(counts),meaning,decision])
    emit("coverage","batch|evidence_type|source_record_denominators_verified|boundary|H4_use",out)
if __name__=="__main__":
    matrix();inventory()
