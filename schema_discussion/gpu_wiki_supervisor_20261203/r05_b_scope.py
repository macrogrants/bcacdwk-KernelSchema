"""Scope ledger for all native groups; separate observed usable numbers from total inventory."""
from r05_b_cells import *
from collections import defaultdict
def main():
    ctx=read('r05_b_cell_context.tsv');qs={r['id']:r for r in read('r05_b_quantities.tsv')};detail=[]
    for t in read('r04_b_counts.tsv'):
        if t['population']!='topic':continue
        topic=t['group'];counts=json.loads(t['detail'])
        for kind,total in counts.items():
            if kind=='cell':
                n=sum(r['topic']==topic for r in ctx)
                route='B 精确观测/闭合曲线';dest='r05_b_family_coverage.tsv；r05_b_cell_context.tsv'
                gap='R6 按族总数逆查。尚无键者需正式 ID 清单；仅日志者只记环境。' if n<total else '逐键完成'
            elif kind=='finding':
                n=total;route='B 访存机制和实测' if topic=='memory' else 'A 其余实测与机制';dest='r05_b_findings.tsv' if topic=='memory' else 'R5 A finding 主表，键来自 r04_a_verified_findings.tsv';gap='R6 跨实测和机制复述时去重'
            elif kind=='quantity' and topic=='memory':
                n=sum(r['topic_check']=='verified memory' for r in qs.values());route='B 量，A 重叠键并主行';dest='r05_b_quantities.tsv';gap=str(total-n)+' 个仅有正式分母；有名曲线被裁行见 r05_b_quantity_curves.tsv，其余待正式键'
            elif kind=='component' and topic=='memory':
                n=total;route='B 正式组件与边';dest='r05_b_components.tsv';gap='同一拓扑边的重复声明依 canonical key 合并'
            elif kind=='page' and topic=='memory':
                n=total;route='B 4 个 memory 文档，A 10 个 idiom 页的无 M 段';dest='r05_b_page_sections.tsv；r04_a_shards.tsv';gap='432 个 M 段独立归 B finding'
            elif kind=='schema':
                n=total;route='B schema';dest='r05_b_schemas.tsv';gap='环境/测量词典，独立于 cell 数'
            elif kind in {'instr','mapping','technique','deadpath','pending'} or (topic=='instructions' and kind=='quantity'):
                n=total;route='A 正式变体/机制/待复核';dest={'instr':'r04_a_variants.tsv','mapping':'r04_a_instruction_context.tsv / r04_a_optimization_routes.tsv','technique':'r04_a_optimization_routes.tsv','deadpath':'r05_b_dead_cell_links.tsv / r04_a_optimization_routes.tsv','pending':'r04_a_pending.tsv'}.get(kind,'r04_a_instruction_context.tsv');gap='R6 与 R5 A 的对应产物核验；此列登记归属'
            else:
                n='';route='R6 A/B 按实际已见键并账；芯片属性、调度、格式等另留全分母'
                dest=('B 的 312 个量与 A 量/峰值按 ID 并集，不能用两者相加；另核未列键' if kind=='quantity' else 'R6 复查公开主题的具名拓扑与页面，按源关键词优先取对 B300 编程、测量有资料的项')
                gap=('拟归口 R6 A（芯片/计算/格式/指令）及 B（同步/热/访存），按主管 R6 分片，以 topic 分母和正式只读键单列未定位项；H4 对已取硬件和程序证据入相应主文。')
            detail.append([topic,kind,total,n,route,dest,gap])
    emit('topic_routes',['native_topic','kind','native_total','r5_count_or_assigned','responsibility','lookup','r6_action'],detail)
if __name__=='__main__':main()
