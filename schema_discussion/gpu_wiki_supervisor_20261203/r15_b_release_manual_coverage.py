"""Keep H1 parent-slot provenance separate from later official comparison copies."""
from collections import defaultdict
from r15_b_publish_core import allrows,rows,dump
from r13_b_routes import excluded

def manual():
    locations=defaultdict(list)
    for row in allrows('r03_b_manual_versions.tsv'):
        locations[row['blob']].append((row['repo'],row['rev'],row['path'],excluded(row['repo'],row['path'])))
    external={r['git_blob']:r for r in allrows('r15_b_manual_independent_upstreams.tsv') if r['path']!='LICENSE.txt'}
    publishing={}
    for name in ('manual_cells','more_manual_cells','final_manual'):
        for row in allrows('r15_b_release_'+name+'.tsv.gz'):
            key=int(row['R3_source_line'])
            assert key not in publishing,key
            publishing[key]=row
    result=[]
    for key,cell in rows('r03_b_manual_cells.tsv.gz'):
        r=publishing[key]
        eligible=[x for x in locations[cell['blob']] if not x[-1]]
        parents=locations[cell['blob']]
        assert parents and r['blob']==cell['blob'] and r['path']==cell['source_path']
        destination=r['primary']
        basis=r.get('disposition') or '同原版次、表头、类型和形状的完整组合'
        if not eligible:
            independent=external[cell['blob']]
            h1='原父槽排除'
            provenance='NVIDIA/cutlass@'+independent['independent_upstream_commit']
        else:
            h1='有准入父槽' if destination else '原表结构'
            provenance='|'.join(sorted(a+'@'+b for a,b,c,reject in eligible))
        result.append((key,cell['blob'],cell['source_path'],cell['source_line'],cell['table_header_line'],h1,
                       '|'.join(sorted(x[0]+'@'+x[1] for x in parents)),provenance,destination,basis))
    assert len(result)==7434 and sum(x[5]=='原父槽排除' for x in result)==362
    dump('r15_b_release_manual_coverage.tsv.gz','R3_source_line blob path source_line header H1_role parent_slots independent_or_eligible_source reader_primary basis',result)
    return result

if __name__=='__main__':manual()
