from r05_a_facts import *
from r05_a_quantity import limits
from collections import defaultdict
import csv
def report():
    qs=tab('quantities');groups=defaultdict(list)
    for row in qs:
        if row['source_curve_axes_incomplete']=='True':
            groups[row['path'].split('.curve')[0]].append(row)
    out=[]
    for prefix,pts in groups.items():
        got=ask('get',prefix);pg=pts[0]['citation'].split('@')[-1].split(':')[0]
        a=['page',Path(pg).stem,'--outline'];outline=ask(*a);a2=['search',prefix,'--kind','quantity','--limit','5'];sr=ask(*a2)
        for pt in pts:
            hit=next((x for x in sr.get('results',[]) if x.get('id')==pt['atom_id']),{})
            source_record=hit.get('source_record','')
            equivalent='另有相同精度/形状的自报或相近测法，但不建立未见数组索引到实际输入的配对。'
            if 'back_to_back' in prefix:equivalent='对照 f:tcgen05_mma/M124/M125/M132 取得明示的 NMMA 扫量；两者是不同记录。'
            elif 'by_n' in prefix or 'efficiency' in prefix:equivalent='对照 pr:tcgen05_mma/PR013、PR019 和 PR035 的具名 N 扫描，限自报带。'
            out.append({'atom_id':pt['atom_id'],'citation':pt['citation'],'known_value':pt['value'],'original_unit':pt['explicit_unit'],'anchor':pt['anchor'],'named_parent_query':prefix,'parent_returned_id':got.get('id'),'parent_source_span':got.get('source_text',{}).get('lines'),'page_argv':a,'page_ids':[x['id'] for x in outline.get('pages',[])],'source_file_coordinate_only':pg in outline.get('source_files',[]),'axis_query':a2,'returned_ids':[x['id'] for x in sr.get('results',[])],'own_source_record_shown':bool(source_record),'alternative':equivalent,'next':'R6 以正式源行查询核对轴、单位和运行条件；不可把数组索引当实际 N/R/warp 数。'})
    write('quantity_open',out)
    bcell={}
    bp=D/'r05_b_dead_cell_links.tsv'
    if bp.exists():
        with bp.open() as f:bcell={x['deadpath_atom']:x['cell'] for x in csv.DictReader(f,delimiter='\t') if x['cell']}
    sup=tab('support')
    for x in sup:
        k=x['id']
        if x['kind']=='deadpath' and k in bcell:x['same_origin_cell_key']=bcell[k]
        if x['kind']!='pending':continue
        q=exact(k);d=q['pending_review'];hw=d.get('hw_context') or '';cause=q['claim']
        x['reported_hw_terms']=list(dict.fromkeys(re.findall(r'(?i)(?:\bB300\b|\bL20D\b|sm_\d+[af]?|compute_\d+[af]?|\bcc\s*\d+\.\d+|\b(?:CUDA|nvcc|driver|ncu)\s*[v=]?\s*\d+(?:\.(?:\d+|x))*|device\s+\d+|GPU\s*\d+|\d+(?:\.\d+)?\s*(?:MHz|GHz|SMs?|warps?(?:/CTA)?|CTAs?(?:/SM)?|KiB|KB|GiB|GB|B|regs?))\b',hw)))
        x['reported_conditions_in_hw_context']=limits(hw);x['source_related_ids']=d.get('read_with_proposed',[]);x['hardware_conditions_intended_scope']='归于报告者指定形状和设备原标签，交给 R6 核读原子并保留同带互反/撤回。'
    write('support',sup)
    reasons={
    'q:arch/issue_cost.mma.default.back_to_back_cyc.curve[0]':'旧曲线在 in_flight=64 的投影为 130.5。新七点曲线覆盖旧数组，[0] 改为 45.8；不可认为两次实验都在相同并发度。',
    'q:arch/issue_cost.tma_load.default.fixed_overhead_cyc':'线性 bulk 作为 TMA 固定成本代理给 319.8 cyc；专门 TMA 探针 325 cyc，相差约 1.6%。',
    'q:arch/issue_cost.tma_load.default.issue_occupancy_cyc':'旧线性 bulk 的 65.5 cyc 斜率混入 burst 末等待的完成成本，较 TMA 发起侧 44.8 cyc 高约 1.46 倍；保留两种窗口。',
    'q:arch/issue_cost.tmem_st.default.issue_occupancy_cyc':'4.12 cyc 和 4.0 cyc/instr 来源于两种独立探针，后者 GPU2、nrep4000，前者 burst 以 wait::st 收尾。'}
    obs=tab('also_measured')
    for r in obs:r['evidence_relation']=reasons[r['atom_id']]
    write('also_measured',obs)
if __name__=='__main__':report()
