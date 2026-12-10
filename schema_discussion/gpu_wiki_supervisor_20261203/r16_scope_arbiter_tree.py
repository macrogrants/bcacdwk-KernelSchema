"""Check the frozen file denominator against both historical registers and Git."""
from collections import Counter, defaultdict
from r16_scope_arbiter import POOL, git, rows, write

locks={r['repo']:r for r in rows('r15_b_release_locked_repos.tsv')}
by_repo=defaultdict(dict)
for r in rows('r03_b_remaining.tsv.gz'):
    assert r['rev']==locks[r['repo']]['rev'] and r['path'] not in by_repo[r['repo']]
    by_repo[r['repo']][r['path']]=(r['blob'],r['combined_disposition'])
r11=defaultdict(dict)
for r in rows('r11_a_source_files.tsv.gz'):
    assert r['rev']==locks[r['repo']]['rev'] and r['path'] not in r11[r['repo']]
    r11[r['repo']][r['path']]=(r['blob'],r['R11_disposition'])
out=[]
handoff=Counter()
for k,r in sorted(locks.items()):
    repo=POOL/k
    dep=git(repo,'ls-tree','-rz','-r',r['rev']).split(b'\0')
    files={}
    kinds=Counter()
    for e in dep:
        if not e:continue
        meta,p=e.split(b'\t',1)
        mode,kind,oid=meta.decode().split()
        files[p.decode()]=oid
        kinds[kind]+=1
    assert files=={p:v[0] for p,v in by_repo[k].items()}=={p:v[0] for p,v in r11[k].items()}
    assert kinds['blob']==int(r['blob_positions']) and kinds['commit']==int(r['gitlinks'])
    out.append((k,r['rev'],r['tree'],kinds['blob'],kinds['commit'],len(files),len(by_repo[k]),len(r11[k])))
    for p,(_,initial) in by_repo[k].items():
        if initial=='尚无结构化答复的技术候选':
            handoff[k,r11[k][p][1]]+=1
assert sum(z[5] for z in out)==187732 and sum(handoff.values())==12041
write('trees.tsv','parent rev tree blobs gitlinks git_entries r3_matched r11_matched',out)
write('unstructured_r3_to_r11.tsv','parent r11_later_file_role files',((k,role,count) for (k,role),count in sorted(handoff.items())))
print(len(out),sum(z[3] for z in out),sum(z[4] for z in out),sum(handoff.values()))
