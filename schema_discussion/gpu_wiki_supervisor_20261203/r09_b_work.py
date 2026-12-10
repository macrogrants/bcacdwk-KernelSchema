"""登记 R3-R8 每份逻辑表的粒度与下游条带；行区间使用 CSV 记录序号。"""
import csv
import gzip
import re
from collections import Counter
from r09_b_common import D,dump,rows

STAGES=[
('R03A', 'R10A/B', '原卡、访存、来源或目录现场；依各列拆分。对有用原事实保留条件/单位和精确来源。'),
('R03B', 'R11A/B', '编程、算子或工具；按实际实现/版本和文件许可确认可用陈述。'),
('R04', 'R10A/B', 'R4 只读接口清点、导航或分母，使用 R6 最新原键和更正。'),
('R05', 'R10A/B', '授权接口的自写证据或视图，从 R6 主行接原子。引用原值、受众另按来源。'),
('R06', 'R10A/B、R12', '复读/合并/勘误层，保留原键与更正边界；不可见 ID 不填。'),
('R07', 'R10A/B、R11A/B', '按已冻结的 B300 具名外援、适用层级及授权使用；原件不进正式页。'),
('R08', 'R10A/B、R11A/B', '分别核对一次静态构建、一个原机 launch、一个模型坐标或一项运行数据等，不混算。')]
def role(n):
    if any(p in n for p in ('queries','replay.tsv','inventory','check','evidence.py','coverage','_files.tsv','directories','_locks.','_counts.','_remaining','_dispositions','_assets','_members','_routes','_sources','_candidates','_pending','_status','_tables','_gap','_totals','_aggregates')):
        return '清单、查询、审计或证据路由；按表字段确认子类型'
    if any(p in n for p in ('residual','behaviour','contracts','final_units','_target_actions','_target_mentions','_open','_old_sections','doxygen','_cccl_ptx_tests','_correctness_cache','_migration_origins','_manual_cells','_tail_','_implicit_constants','study_rows','_fields','cycle_coordinates','_study_json','_study_logs','_builds','_report_fields','_record_fields','_paper_cells')):
        return '源单元或关系索引；需要归并条件、方法与答读者的问题'
    return '有界专题或事实视图；以所列字段、实际层级及主行归并'
def action(n):
    if 'r03_b_old_sections' in n:return '逐段回固定 324 篇旧稿与原归属；按卡/栈/方法/数据许可处置。已生成摘要须回原段。'
    if 'r03_b_cccl' in n:return '按 PTX 助记符、ISA 门禁与 C++ 重载/测试真值组合，记录适用 target/负例；测试定义和 GPU 成功分列。'
    if 'doxygen' in n:return '按 source.html 与现行头 token 比对条件及许可消歧；同内容才合并主源。'
    if 'r03_b_flashinfer' in n or 'r03_b_cula' in n or 'r03_b_leetcuda' in n:
        return '核算子/原卡、构建、计时与运行字段；完整算子导航而非微测。独立实现和工具知识入可读主段。'
    if 'r03_b_supplement_routes' in n or 'r03_b_routes' in n or 'r03_b_contracts' in n:
        return '按证据指纹/主键及原行汇集，复读实际调用和测试条件；可用合同产出段落，重复回主段。'
    if 'r03_b_ncu' in n or 'r03_b_reports' in n:return '区分报告、工具分类器和二手文字；独立核 collector、导入器、公式和缺值处理。'
    if 'r08_a_cycle' in n:return '按 selected registry key / JSON pointer 分测量、校准、占位与配置。原源 $A 缺失单列。'
    if 'r08_b_study' in n:return '原 H3 归档给原始数据；此表只作定位。按配置分层，已有实测/汇总/清单分别归入正文或合并。'
    if 'r06_a_routes' in n:return '逐 atom 与 R6 B 更正合并；r09_b_h2_work.tsv 给出完整 4,842 项的等值分片。'
    return ''
def main():
    tabs=[];batches=[]
    for p in sorted(D.iterdir()):
        n=p.name
        if not re.fullmatch(r'r0[3-8]_[ab]_.+[.]tsv([.]gz)?',n):continue
        with (gzip.open(p,'rt') if n.endswith('.gz') else p.open()) as f:
            reader=csv.reader(f,delimiter='\t');h=next(reader);count=sum(1 for _ in reader)
        band=0 if n.startswith('r03_a') else 1 if n.startswith('r03_b') else int(n[2])-2
        tag,owner,desc=STAGES[band];mode=role(n);step=action(n) or desc
        tabs.append([n,tag,owner,count,mode,','.join(h),step])
        # Smaller review units for narrative and specialized contracts; large mechanical fact indexes are key-searchable too.
        size=64 if n.startswith('r03_b_old_sections') else 512 if count>10000 else 128
        for offset in range(0,count,size):
            batches.append([tag,n,offset+1,min(offset+size,count),owner,mode])
    dump('r09_b_shards.tsv','table batch H4_owner data_records evidence_level fields next_operation',tabs)
    dump('r09_b_read_batches.tsv.gz','batch table first_data_record last_data_record proposed_owner purpose',batches)
    print('tables',len(tabs),'work groups',len(batches))
if __name__=='__main__':main()
