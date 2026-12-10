"""Reconcile the R15 denominators against physical evidence that has a reviewable R16 answer."""
from r16_b_common import *
from collections import Counter,defaultdict
OPEN='① 已确认可写未写'
ROLE='② 已证实仅来源角色'
UNK='③ 证据未定'
READ='正文已有具名结论'
OUT='原范围排除'
def allids():
    ids={}
    for p in W.rglob('*.md'):
        ids[p.relative_to(W).as_posix()]=set(re.findall('<a id="([^"]+)">',p.read_text()))
    return ids
def run():
    ids=allids()
    def check(dest):
        p,h,k=dest.partition('#');return bool(p in ids and h and k in ids[p])
    delta={};measured={(r['input_table'],r['physical']):r for r in records('r16_a_measured_positions.tsv.gz')}
    for r in records('r15_b_release_known_native.tsv'):
        p=r['condition'];anc={'is_static_v<EdgeTuple>':'visitor-static-edges','cute::rank(EdgeTuple{}) == sizeof...(Ops)':'visitor-node-rank','sizeof...(Ops) > 1':'visitor-min-nodes'}[p];ln=int(r['line'])
        ls=lines(r['repo'],r['blob']);assert p in ls[ln-1] and re.search('struct Sm90TopologicalVisitor',' '.join(ls[max(0,ln-14):ln]))
        delta[r['member']]=(READ,'programming/cute-cpp/hopper-mma-operands.md#'+anc,'r15_b_release_known_native.tsv','SM90 TopologicalVisitor 中 '+p)
    for name,description in [('r16_b_fixture_facts.tsv.gz','完整 legacy Gemm 模板和同一测试 driver；逐类型、成组 tile、调用者与原测试体'),('r16_b_blackwell_cases.tsv.gz','完整命名空间和配对 TEST；输入、合约、tile/cluster 及实际 K 覆盖'),('r16_b_mma_facts.tsv.gz','版本化 atom 的实际声明、源寄存器或 dtype 分支的原编译谓词'),('r16_b_actual_gates.tsv.gz','逐特化的原谓词和该文的边界算例'),('r16_b_cccl_review.tsv.gz','源符号的实际检查、源码中的调用或相同目标复记'),('r16_b_cpp_roles.tsv.gz','独立原件及成员级来源角色'),('r16_b_dsl_modes.tsv.gz','固定视图与字面 mode 或无参查询的局部来源角色'),('r16_b_duplicate_members.tsv.gz','同固定条件的来源投影'),('r16_b_extra_facts.tsv.gz','逐原成员和用户问题核实'),('r16_b_client_mma.tsv.gz','实际 SM120 atom 源寄存器和稀疏元数据'),('r16_b_flashinfer_conditions.tsv.gz','同一调用入口的实际嵌套条件和拒绝路径')]:
        if not (D/name).exists():continue
        for r in records(name):
            if r['member'] not in delta or r.get('status',READ)==READ and delta[r['member']][0]!=READ:
                delta[r['member']]=(r.get('status',READ),r['primary'],name,r.get('reason',description))
    for extra in ('r16_a_research_members.tsv','r16_a_more_study_members.tsv','r16_a_cula_members.tsv','r16_a_card_case_members.tsv'):
        if (D/extra).exists():
            for z in records(extra):
                delta.setdefault(z['member'],(READ,z['reader_primary'],extra,z['disposition']))
    counts=defaultdict(Counter);tasks=defaultdict(Counter);updates=[]
    for r in records('r15_b_release_members.tsv.gz'):
        i=r['member'];st=r['editorial_state'];k=(r['underlying_table'],r['physical'])
        if k in measured and st in (UNK,OPEN):
            z=measured[k];delta[i]=(READ,z['reader_primary'],'r16_a_measured_positions.tsv.gz',z['real_conditions']+'；'+z['measure'])
        if i in delta:
            status,primary,doc,why=delta[i]
            if primary:assert all(check(p.strip()) for p in primary.split('|')),(i,primary)
            assert st in (UNK,OPEN), (i,st)
            updates.append((i,r['underlying_table'],r['physical'],r['repo'],r['path'],r['blob'],r['code_line'],st,status,primary,doc,why));st=status
        counts['H1'][st]+=1
        tasks[r['repo'],r['source_feature']][st]+=1
    assert len(updates)==len(delta)
    dump('r16_b_members_delta.tsv.gz','member source_table source_table_row repo path blob code_line prior status primary concrete_source_ledger verified_semantics',updates)
    hd={r['r13_line']:r for r in records('r16_b_historical_facts.tsv')};stored={r['r13_line']:r for r in records('r15_b_release_old_intervals.tsv.gz')}
    if (D/'r16_b_additional_history.tsv').exists():
        hd.update({r['r13_line']:r for r in records('r16_b_additional_history.tsv')})
    extra_hist=D/'r16_a_old_intervals.tsv'
    if extra_hist.exists():
        for x in records(extra_hist.name):
            if x['r13_line'] in hd:continue
            hd[x['r13_line']]={'primary':x['reader_primary'],'decision':x['disposition']}
    oldroles={r['r13_line']:r['reason'] for r in records('r16_a_old_roles.tsv')}
    if (D/'r16_b_old_roles.tsv.gz').exists():oldroles.update({r['r13_line']:r['reason'] for r in records('r16_b_old_roles.tsv.gz')})
    hist=[]
    for r in records('r15_b_release_old_projection.tsv.gz'):
        i=r['r13_line'];st=r['status'];p=stored[i]['verified_direct_primary'];why=r['next_check']
        if i in hd and st in (OPEN,UNK):z=hd[i];p=z['primary'];assert check(p),p;st=READ;why=z.get('decision','原章条件、独立问题与测法核对')
        if i in oldroles and st in (OPEN,UNK):
            st=ROLE;why=oldroles[i];p=''
        hist.append((i,stored[i]['path'],stored[i]['start'],stored[i]['end'],stored[i]['digest'],st,p,why))
        counts['历史区间'][st]+=1
    dump('r16_b_old_dispositions.tsv.gz','r13_line path start end digest status primary reason',hist)
    fds={(r['history_id'],r['field']):r for r in records('r16_b_history_field_witness.tsv.gz')};fields=[]
    for r in records('r15_b_release_payload_fields.tsv.gz'):
        key=(r['history_id'],r['field']);st=r['status'];dest=r['specific_reader_primary'];why=r['basis']
        if key in fds:
            z=fds[key];st=READ if z['state']=='authored' else ROLE;dest=z['destination'];why=z['reason']
            if st==READ:assert check(dest),dest
        fields.append((*key,r['record_blob'],r['field_sha256'],st,dest,why));counts['375记录字段'][st]+=1
    dump('r16_b_payload_dispositions.tsv.gz','history_id original_field record_blob field_sha256 status destination reason',fields)
    dump('r16_b_balance.tsv','axis total reader source_role scoped known_writable undecided',[(k,sum(v.values()),v[READ],v[ROLE],v[OUT],v[OPEN],v[UNK]) for k,v in counts.items()])
    dump('r16_b_component_tasks.tsv','repo source_feature original_members reader source_role scoped known_writable undecided',((r,f,sum(x.values()),x[READ],x[ROLE],x[OUT],x[OPEN],x[UNK]) for (r,f),x in sorted(tasks.items())))
    print(counts)
if __name__=='__main__':run()
