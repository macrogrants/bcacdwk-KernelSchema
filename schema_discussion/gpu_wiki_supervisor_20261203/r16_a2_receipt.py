"""Combine only verified, disjoint physical dispositions; leave outstanding meanings explicit."""
from r16_a2_core import *
from r16_a2_db import DB
import sqlite3
def main():
    native={};old={};profile={};anchors={}
    def check(ad):
        if not ad:return
        for key in ad.split(' | '):
            p,sep,tag=key.partition('#')
            if p not in anchors:
                assert (W/p).is_file(),p;anchors[p]=set(re.findall(r'<a id="([^"]+)"',(W/p).read_text()))
            assert sep and tag in anchors[p],key
    def add(table,key,st,main,why,sr):
        if st==READ:assert main,(key,sr)
        if main:check(main)
        if key in table and table[key][0]==READ:return
        table[key]=(st,main,why,sr)
    def file(fn):return rows(fn) if (D/fn).is_file() else ()
    for fn in ('r16_a2_dsl_members.tsv.gz','r16_a2_reference_members.tsv.gz','r16_a2_licence_members.tsv.gz','r16_a2_cpp_guard_members.tsv.gz','r16_a2_client_binding_members.tsv.gz','r16_a2_ptx_members.tsv.gz','r16_a2_py_contract_members.tsv.gz','r16_a2_py_values_members.tsv.gz','r16_a2_cuda_assert_members.tsv.gz','r16_a2_dsl_graph_members.tsv.gz','r16_a2_py_fixture_members.tsv.gz','r16_a2_arch_launch_members.tsv.gz','r16_a2_template_members.tsv.gz','r16_a2_dynamic_call_members.tsv.gz','r16_a2_pdl_members.tsv.gz','r16_a2_py_helper_members.tsv.gz','r16_a2_cpp_tail_members.tsv.gz','r16_a2_tail_python_members.tsv.gz','r16_a2_native_residual_members.tsv.gz','r16_a2_source_metric_members.tsv.gz','r16_a2_projection_targets_members.tsv.gz','r16_b2_client_A_native.tsv.gz','r16_a2_client_source_tail_members.tsv.gz','r16_b2_docs_A_native.tsv.gz'):
        for r in file(fn):add(native,int(r['member']),r['status'],r['primary'],r['reason'],fn)
    for r in rows('r16_a2_confirmed_dispositions.tsv'):
        typ=native if r['axis']=='H1' else old
        add(typ,int(r['member']),r['status'],r['reader_primary'],r['reason'],'r16_a2_confirmed_dispositions.tsv')
    for fn in ('r16_a2_old_case_dispositions.tsv','r16_a2_old_profile_chapters.tsv','r16_a2_history_partitions.tsv.gz','r16_a2_old_semantic_units.tsv.gz','r16_a2_old_locators.tsv.gz','r16_a2_old_tool_calls.tsv.gz','r16_a2_old_table_dispositions.tsv.gz','r16_a2_old_ncu_guides.tsv.gz','r16_a2_old_gdn.tsv.gz','r16_a2_old_code_dispositions.tsv.gz','r16_a2_old_generic_concepts.tsv.gz','r16_a2_old_community.tsv.gz','r16_a2_old_quack.tsv.gz','r16_a2_old_sm120_matrix.tsv.gz','r16_a2_old_attention_tools.tsv.gz','r16_a2_old_sm120_final.tsv.gz'):
        for r in file(fn):add(old,int(r['r13_line']),r['status'],r['primary'],r['reason'],fn)
    for fn in ('r16_a2_profile_tool_dispositions.tsv','r16_a2_profile_chapter_rows.tsv','r16_a2_profile_other_rows.tsv.gz','r16_a2_profile_record_methods.tsv','r16_a2_profile_cli.tsv.gz','r16_a2_profile_reviewed_groups.tsv.gz','r16_a2_profile_ncu_guides.tsv.gz','r16_a2_profile_gdn.tsv.gz','r16_a2_profile_sm120_matrix.tsv.gz','r16_a2_profile_attention_tools.tsv.gz','r16_a2_profile_tail.tsv.gz'):
        for r in file(fn):add(profile,(r['table'],int(r['physical'])),r['status'],r['primary'],r['reason'],fn)
    for r in rows('r16_a2_profile_material.tsv.gz'):
        if r['table']=='r11_b_history_sections.tsv.gz':
            p,n=r['old_id'].split(':');num=int(n)
            if num in old and old[num][3]=='r16_a2_old_case_dispositions.tsv':
                st,ad,why,source=old[num];add(profile,(r['table'],int(r['physical'])),st,ad,'该工具选择器与同一旧观察逐量、原卡和比较窗对应，已读原段。'+why,source)
    handed=delegated_old()
    assert not (set(old)&handed), 'A/B historical slice overlap'
    originals={int(r['r13_id']):r for r in rows('r16_scope_max2_old_tasks.tsv.gz')}
    for name in ('r16_b2_old_A_handoff.tsv.gz','r16_b2_old_A_handoff2.tsv.gz','r16_b2_old_A_handoff3.tsv.gz'):
        for r in file(name):
            k=int(r['r13_line']);assert k in handed and k not in old
            q=originals[k];blob,ls=original('@old',OLD,q['path']);lo=int(q['start']);hi=int(q['end'])
            assert r['source_sha256']==q['source_sha256']==digest('\n'.join(ls[lo-1:hi])) and blob==q['blob'],k
            add(old,k,r['status'],r['primary'],r['reason'],name)
    for r in file('r16_a2_final_citation_dispositions.tsv'):
        n=int(r['r13_line']);assert n in old
        if r['primary']:check(r['primary'])
        old[n]=(r['status'],r['primary'],r['reason'],'r16_a2_final_citation_dispositions.tsv')
    for r in rows('r16_a2_profile_material.tsv.gz'):
        if r['old_id']=='old:11385' and r['table']=='r11_b_history_sections.tsv.gz':
            key=(r['table'],int(r['physical']));assert key in profile
            st,ad,why,sr=old[11385];assert st==ROLE
            profile[key]=(st,ad,'旧 L249 只有 related 路径；同一段的实质诊断和实测分母在对应主文核。',sr)
    db=sqlite3.connect('file:'+str(DB)+'?mode=ro&immutable=1',uri=True);db.row_factory=sqlite3.Row
    records=[];po=Counter();open1=[]
    for r in db.execute('select * from h order by i'):
        v=native.get(r['i'])
        if v:records.append((r['i'],r['tab'],r['pos'],r['repo'],r['revision'],r['path'],r['blob'],r['lo'],r['hi'],*v));po[v[0]]+=1
        else:open1.append((r['i'],r['tab'],r['pos'],r['repo'],r['revision'],r['path'],r['blob'],r['lo'],r['hi'],r['kind'],r['scope'],r['phrase']))
    assert len(records)==len(native) and len(records)+len(open1)==79399
    save('r16_a2_h1_signed.tsv.gz','member table physical repo revision path blob first last status primary reason witness',records)
    save('r16_a2_h1_open.tsv.gz','member table physical repo revision path blob first last source_kind source_scope source_hint',open1)
    rec=[];rem=[]
    for r in db.execute('select * from old order by i'):
        value=old.get(r['i'])
        if value:rec.append((r['i'],r['path'],r['blob'],r['lo'],r['hi'],r['digest'],*value))
        else:rem.append((r['i'],r['path'],r['blob'],r['lo'],r['hi'],r['digest'],r['shape'],r['heading']))
    assert len(rec)==len(old) and len(rec)+len(rem)==10029
    save('r16_a2_old_signed.tsv.gz','r13_line path blob first last sha256 status primary reason witness',rec)
    save('r16_a2_old_open.tsv.gz','r13_line path blob first last sha256 shape heading',rem)
    allp=[];pop=[]
    for r in rows('r16_scope_max2_profile_661.tsv.gz'):
        value=profile.get((r['table'],int(r['physical'])));q=(r['selector'],r['table'],r['physical'],r['path'],r['blob'],r['intervals'],r['old_or_record_id'])
        if value:allp.append((*q,*value))
        else:pop.append((*q,r['reviewed_state'],r['reason']))
    assert len(allp)==len(profile) and len(allp)+len(pop)==661
    save('r16_a2_profile_signed.tsv.gz','selector table physical path blob intervals original_key status primary reason witness',allp)
    save('r16_a2_profile_open.tsv.gz','selector table physical path blob intervals original_key before pending_question',pop)
    save('r16_a2_progress.tsv','axis base applied open', [('H1',79399,len(records),len(open1)),('old',10029,len(rec),len(rem)),('Profile',661,len(allp),len(pop)),('migration fields',364,364,0)])
    print('H1',len(records),po,'old',len(rec),'profile',len(allp))
if __name__=='__main__':main()
