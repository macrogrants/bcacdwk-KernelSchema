from r16_b2_core import *
from r09_b_common import rows as physical_rows
from r13_b_catalog import unpack
def run():
    changes={(r['source_table'],r['physical']) for r in records('r16_b_programming_projection.tsv.gz')}
    pending={(r['table'],r['physical']):r for r in records('r15_b_release_selected_sources.tsv.gz') if r['state']=='pending' and (r['table'],r['physical']) not in changes}
    deps=defaultdict(list);out=[];counts=Counter();revs=roots()
    for r in records('r15_b_release_selector_dependencies.tsv.gz'):
        k=(r['R11_table'],r['physical'])
        if k in pending:deps[k].append(r['R3_member'])
    from functools import lru_cache
    @lru_cache(None)
    def lookup(repo,rev,path):
        q=subprocess.run(['git','-C',str(POOL/repo),'rev-parse','--verify',rev+':'+path],text=True,capture_output=True);return q.stdout.strip() if q.returncode==0 else ''
    for tab in sorted({k[0] for k in pending}):
        for i,r in physical_rows(tab):
            k=tab,str(i)
            if k not in pending:continue
            orig=pending[k];repo=r.get('repo',r.get('fixed_repo',''));path=r.get('path',r.get('document',''));bl=r.get('blob',r.get('doc_blob',''));rv=r.get('rev',revs.get(repo,''))
            if not bl and repo and path:bl=lookup(repo,rv,path)
            loc=r.get('line_intervals') or r.get('original_line') or r.get('line') or r.get('section_line') or r.get('html_line_ids') or r.get('all_section_lines') or ''
            subject=r.get('technical_subject') or r.get('operand') or r.get('subject') or r.get('target_spellings') or r.get('technical_reading') or r.get('reader_answer') or ''
            kind=r.get('kind') or r.get('source_role') or tab;own='B' if repo.split('/')[-1] in ('cutlass','cccl') else 'A' if repo else 'cross';counts[(own,tab)]+=1
            out.append((tab,i,orig['selector'],orig['original_anchor'],repo,rv,path,bl,loc,kind,subject,own,packed(deps[k]),r.get('prior_specialized_evidence','')))
    assert len(out)==len(pending)==82165
    dump('r16_b2_R11_input.tsv.gz','table physical selector old_route repo revision path blob original_locations original_kind exact_subject owner matched_R3_members earlier_source_key',out)
    dump('r16_b2_R11_partition.tsv','owner original_table open_questions',[(ow,t,n) for (ow,t),n in sorted(counts.items())])
    print(Counter(z[11] for z in out))
if __name__=='__main__':run()
