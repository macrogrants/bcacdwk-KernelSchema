from r16_b_common import *
from functools import lru_cache
from collections import Counter
def run():
    locked=roots();bench={(r['input_table'],r['physical']):r for r in records('r15_b_release_benchmark_review.tsv.gz')};ops={r['id']:r for r in records('r11_b_history_records.tsv.gz')}
    select={'r03_b_target_actions.tsv.gz','r03_b_migration_origins.tsv.gz','r03_b_flashinfer_dispatch.tsv','r03_b_doxygen_facts.tsv.gz','r03_b_cula_author_rows.tsv','r03_b_flashinfer_b200_join.tsv','r03_b_flashinfer_b200_runs.tsv','r03_b_ncu_rules.tsv'}
    select.update(('r03_b_manual_cells.tsv.gz','r03_b_final_units.tsv.gz','r03_b_cccl_ptx_tests.tsv.gz','r03_b_correctness_cache.tsv.gz','r03_b_leetcuda.tsv','r03_b_cccl_ptx.tsv.gz','r03_b_sm103_tests.tsv'))
    manual=defaultdict(list)
    for v in records('r03_b_manual_versions.tsv'):manual[v['blob'],v['path']].append((v['repo'],v['rev']))
    from r13_b_routes import excluded
    from r09_b_common import rows as physical_rows
    source={t:dict(physical_rows(t)) for t in select};out=[]
    @lru_cache(None)
    def oid(repo,commit,path):return subprocess.check_output(['git','-C',str(POOL/repo),'rev-parse','--verify',commit+':'+path],text=True).strip()
    for r in records('r15_b_release_members.tsv.gz'):
        if r['repo'] in locked and r['path'] and r['code_line'] and r['blob']:continue
        t=r['underlying_table'];i=int(r['physical']);z=source[t][i];p='';line='';bl=''
        if (t,str(i)) in bench:
            m=bench[t,str(i)];repo,rv,p,bl,line=(m[k] for k in ('repo','commit','path','blob','line'))
        elif t=='r03_b_target_actions.tsv.gz':repo=z['repo'];rv=locked[repo];p=z['path'];bl=z['blob'];line=z['hit_line']
        elif t=='r03_b_migration_origins.tsv.gz':
            m=ops[z['record']];repo='.';p=z['canonical_source'];rv=m['old_revision'];line=z['line_or_original_interval']
            if p==m['old_path']:bl=m['old_blob']
            else:
                # Synthetic extracted keys have no literal source interval. Preserve the authoritative input record and field pointer.
                p=m['record_path'];rv=locked['.'];bl=m['record_blob'];line=z['payload_pointer']
        elif t=='r03_b_flashinfer_dispatch.tsv':repo='reference-projects/flashinfer';rv=locked[repo];p='benchmarks/README.md';bl=oid(repo,rv,p);line=z['benchmarks_README_line']
        elif t=='r03_b_doxygen_facts.tsv.gz':repo=z['canonical_repo'];rv=locked[repo];p=z['generated_source_path'];bl=z['doc_blob'];line=z['source_line_anchor']
        elif t=='r03_b_cula_author_rows.tsv':repo='reference-projects/cuLA';rv=locked[repo];p=z['source'];bl=oid(repo,rv,p);line=z['row']
        elif t=='r03_b_ncu_rules.tsv':repo='.';rv=locked[repo];p='src/aka/execution/profiling/nvidia/ncu_classification.py';bl=oid(repo,rv,p);line=z['start']+'-'+z['end']
        elif t=='r03_b_manual_cells.tsv.gz':
            p=z['source_path'];bl=z['blob'];line=z['source_line']+' '+z['column'];repo,rv=sorted(manual[bl,p],key=lambda v:(excluded(v[0],p),v[0]!='reference-projects/cutlass',v))[0]
        elif t=='r03_b_final_units.tsv.gz':repo=z['repo'];rv=locked[repo];p=z['source'];bl=z['blob'];line=z['start']+'-'+z['end']
        elif t=='r03_b_cccl_ptx_tests.tsv.gz':repo='reference-projects/flashinfer/3rdparty/cccl';rv=locked[repo];p=z['source_test'];bl=z['blob'];line=z['source_line']
        elif t=='r03_b_cccl_ptx.tsv.gz':repo='reference-projects/flashinfer/3rdparty/cccl';rv=locked[repo];p=z['source_doc'];bl=z['doc_blob'];line=z['heading_line']+'-'+z['declaration_line']
        elif t=='r03_b_correctness_cache.tsv.gz':repo=z['repo'];rv=locked[repo];p=z['source'];bl=z['blob'];line=z['source_line']
        elif t=='r03_b_leetcuda.tsv':repo='reference-projects/LeetCUDA';rv=locked[repo];p=z['readme'];bl=z['doc_blob'];line=z['source_line']
        elif t=='r03_b_sm103_tests.tsv':repo='reference-projects/cutlass';rv=locked[repo];p=z['path'];bl=z['blob'];line=z['start']+'-'+z['end']
        else:raise AssertionError(t)
        assert rv and p and bl
        assert oid(repo,rv,p)==bl,(repo,rv,p,bl)
        kind='blob'
        if not line:
            mode=subprocess.check_output(['git','-C',str(POOL/repo),'ls-tree',rv,'--',p],text=True).split()
            assert mode[:3]==['160000','commit',bl],(rv,p,bl)
            kind='gitlink';line='gitlink@'+bl
        out.append((r['member'],t,i,repo,rv,p,bl,line,kind))
    dump('r16_b_special_source_coordinates.tsv.gz','member table physical repo commit path blob line_interval_or_JSON_pointer object_kind',out);print(len(out))
if __name__=='__main__':run()
