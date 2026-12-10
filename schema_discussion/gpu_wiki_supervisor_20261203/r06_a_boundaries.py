"""Reconcile R5 partial measurements to separately measured cells and actual source scopes."""
from r06_a_discover import *
from r05_b_input import page
def main():
    cells={r['id']:r for r in read('r05_b_cell_context')}
    metrics=read('r05_b_measurements');rows=[]
    for x in read('r05_a_quantity_open'):
        k=x['atom_id'];v=float(x['known_value']); candidates=[];conditions=set();how='原投影只给轴名，独立证据不能确定原档位'; extra=''
        if any(n in k for n in ('issue_occupancy_by_n','pipe_occupancy_by_n','tensor_efficiency_by_shape')):
            field='/'+('m_issue_cyc' if 'issue_occupancy_by_n' in k else 'm_pipe_cyc' if 'pipe_occupancy_by_n'in k else 'm_eff_pct_perSM')
            for m in metrics:
                cc=cells[m['id']];axis=json.loads(cc['conditions_by_field'])
                if cc['family']=='mma_shape_ext' and axis['E']=='E1' and m['field']==field and float(m['value'])==v:
                    candidates.append(m['id']+' '+field);conditions.add(js(axis['axis']))
            how='异日/另载体四个 E1 格，字段语义、器件形状和数值在本组相符；同值档全部保留'
            extra='% per-SM efficiency' if field.endswith('pct_perSM') else 'cyc/tile-mma'
        elif ('.default.issue_occupancy_cyc.curve' in k):
            op='cp.async.bulk.tensor.2d' if 'tma_load' in k else 'tcgen05.ld' if 'tmem_ld'in k else 'tcgen05.mma'
            fld='/m6_issue_window_cyc' if 'tmem_ld' in k else '/m6_issue_per_op_cyc'
            for m in metrics:
                cc=cells[m['id']];axis=json.loads(cc['conditions_by_field'])
                if cc['family']=='async_occupancy' and axis.get('A1_tested_instr')==op and m['field']==fld and float(m['value'])==v:
                    candidates.append(m['id']+' '+fld);conditions.add(js(axis.get('A4_scale',{})))
            how='另查同名指令、相同测项和确切数值；同一数在不同 grid/prober 出现时逐项列候选'
            extra='cyc/burst (issue window)' if 'tmem_ld' in k else 'cyc/op (issue per op)'
        elif 'issuer_split_speedup' in k:
            candidates=['q:arch/issue_cost.mma.default.issuer_scope /source_text/text','p:data/compute/compute.md#L122'];extra='speedup ratio'
            how='同源具名量给增加发起 warp 的 1.47×/1.60×；未给每项 warp 数，1.0 是投影值'
        else:
            candidates=['q:arch/issue_cost.mma.default.issue_occupancy_cyc /source_text/text','q:arch/issue_cost.mma.default.queue_credit_depth /value','c:mma_shape_ext/b2540ca5 /source_text/text']
            how='同探针说明 R≤信用深度约5时为发射段，超过后约64.2 cyc/条；另一 cell 含一次性开销，不能给此数组逐点贴 R'
            if k.endswith('[0]'):how+='；另源 130.5 的 in_flight=64 有独立出处，当前 45.8 的档位仍未显示'
        rows.append([k,x['citation'],x['known_value'],x['original_unit'],js(candidates),js(sorted(conditions)),extra,how,'原 YAML 的轴/单位继续限定；可单独引用带实测轴的 cell 或具名文字'])
    out('partial_axes','atom source value unit_on_original alternate_ids_and_fields alternate_visible_conditions alternate_unit scope_of_evidence use',rows)
    # Query the declared graph relations rather than inventing n: keys. Ask once per source line.
    from r06_a_classify import gather
    seen,_=gather();jobs={}
    for k in sorted(seen):
        if not k.startswith('p:') or not k.endswith('/link.md'):continue
        _,c=page(k)
        for i,l in enumerate(c.splitlines(),1):
            if not l.startswith('- ') or not re.search('control|connect|contains|↔|→|read|write|trigger|shares|coopera|feed|bidi|sync',l,re.I):continue
            words=list(dict.fromkeys(w for w in re.findall(r'(?<![/\w])[a-zA-Z][a-zA-Z_0-9]+(?![/\w])',l) if w.lower() not in ('md','readme','yaml','layer2','layer3','gpu','param','params','link','see','via','the')))
            if len(words)<2:continue
            jobs.setdefault(('search',' '.join(words[:8]),'--kind','component','--limit','20'),k+'#L'+str(i))
    for term in ['docs/','data/knowledge','data/model','data/arch','data/arch/layer2_components','data/arch/measured','data/arch/gb300_csv','data/compute','data/idioms','data/memory']:
        jobs[('page',term)]='已披露目录名在正式 page 的页数和可见范围'
    rows=[];seenids={}
    for (a,why),d in zip(jobs.items(),batch(q,list(jobs))):
        ids=[j['id'] for j in d.get('results',d.get('pages',[]))]
        for k in ids:seenids.setdefault(k,js(a))
        rows.append([js(a),why,d.get('count'),d.get('total_matches'),js(ids),js(d.get('source_files',[]))])
    out('graph_queries','argv public_source count total_matches reported_ids source_only',rows)
    out('graph_keys','atom example_argv',sorted(seenids.items()))
if __name__=='__main__':main()
