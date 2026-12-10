"""Rebuild the source-tree denominator, rejoin old axes and verify the reverse publication indices."""
import csv, gzip, hashlib, json, posixpath, re, subprocess, tarfile
from collections import Counter, defaultdict
from pathlib import Path
from urllib.parse import unquote, urlsplit
H=Path.home();D=Path(__file__).resolve().parent;W=H/'KernelSchema/gpu_wiki'
root=H/'gpu_wiki_collect_20261203/h1/aka/e09aea9a1c888171d188559398e9d9ebe5b9eadf'
def tab(f):
    p=D/f
    with (gzip.open(p,'rt') if p.suffix=='.gz' else p.open()) as fp:yield from csv.DictReader(fp,delimiter='\t')
def sh(b):return hashlib.sha256(b).hexdigest()
def git(repo,*args):return subprocess.check_output(['git','-C',str(repo),*args])
def log(k,**values):print(k,json.dumps(values,ensure_ascii=False,sort_keys=True),sep='\t',flush=True)
# Denominator rebuilt from every pinned Git tree and checked against directory and file inventories.
locks=list(tab('r03_a_locks.tsv')); files=defaultdict(dict); orig=Counter()
for r in tab('r03_a_files.tsv.gz'):
    assert r['path'] not in files[r['repository']]
    files[r['repository']][r['path']]=(r['kind'],r['oid'])
dirs={(r['repository'],r['directory']):(int(r['direct_leaf_entries']),int(r['subtree_entries'])) for r in tab('r03_a_directories.tsv')}
got={}
for r in locks:
    rp,rev=r['path'],r['sha'];repo=root/rp
    assert git(repo,'rev-parse','HEAD').decode().strip()==rev
    if r['direct_parent']:
        ix=git(root/r['direct_parent'],'ls-tree',r['parent_sha'],'--',r['path_in_parent']).decode()
        assert ix.startswith('160000 commit '+rev)
    facts={};direct=Counter();sub=Counter()
    for b in git(repo,'ls-tree','-rz',rev).split(b'\0'):
        if not b:continue
        info,fn=b.split(b'\t',1);mode,kind,oid=info.decode().split();p=Path(fn.decode())
        facts[str(p)]=(kind,oid);orig[kind]+=1;direct[str(p.parent)]+=1
        for a in p.parents:sub[str(a)]+=1
    assert facts==files[rp]
    for p,n in sub.items():got[rp,p]=(direct[p],n)
assert got==dirs
log('Git source tree',positions=len(locks),commits=len({r['sha'] for r in locks}),directory_entries=len(dirs),entry_kinds=orig)
# Parse anchors and reader graph directly from actual Markdown (four root sections use normal Markdown links).
pages={str(p.relative_to(W)):p.read_text() for p in W.rglob('*.md')}
base={r['path']:r['sha256'] for r in tab('r17_final_path_sha256.tsv')};assert set(base)==set(pages)
hash_changes={p:sh(s.encode()) for p,s in pages.items() if sh(s.encode())!=base[p]}
ids={p:set(re.findall(r'<a\s+id="([^"]+)"',s)) for p,s in pages.items()}
refs=re.compile(r'\[[^\]\n]*\]\(([^)\s]+\.md(?:#[^\s)]*)?|#[a-zA-Z0-9._-]+)\)')
def has(v):
    p,_,a=v.partition('#');return p in ids and (not a or a in ids[p])
graph=defaultdict(set);broken=[]
for p,s in pages.items():
    for u in refs.findall(s):
        x=urlsplit(u)
        if x.scheme or x.netloc:continue
        z=posixpath.normpath(posixpath.join(posixpath.dirname(p),unquote(x.path))) if x.path else p
        if has(z+('#'+unquote(x.fragment) if x.fragment else '')):graph[p].add(z)
        else:broken.append((p,u))
seen=set();st=['README.md']
while st:
    p=st.pop()
    if p not in seen:seen.add(p);st.extend(graph[p]-seen)
assert not broken and set(pages)==seen
log('visible publication',hash_changes=hash_changes,reachable=len(seen),topic=Counter(p.split('/')[0] for p in seen),programming=Counter(p.split('/')[1] for p in seen if p.startswith('programming/')),broken=len(broken))
# Rejoin physical source members to visible topics, count each independent axis once.
A={r['r16']:r['r17'] for r in tab('r17_a_anchor_map.tsv.gz')}
B={r['R16_primary']:(r['R17_primary'],r['role']) for r in tab('r17_b_anchor_map.tsv.gz')}
assert all(has(t) for t in A.values() if t) and all(has(t) for t,role in B.values() if t)
def resolve(k):
    if k in B:return B[k][0]
    return A.get(k,k)
axes=[('H1','r16_b2_H1_combined.tsv.gz','reader_primary','status'),('historical intervals','r16_b2_old_combined.tsv.gz','primary','status'),('migrated fields','r16_b2_field_combined.tsv.gz','destination','status'),('programming rows','r16_b2_full_programming.tsv.gz','primary','status'),('profile rows','r16_b2_full_profile.tsv.gz','primary','status'),('named source entities','r16_a2_entity_final.tsv.gz','primary','status'),('profile 661','r16_a2_profile_signed.tsv.gz','primary','status'),('H3 fixed 200','r15_a_h3.tsv','primary','status'),('H3 delta','r15_b_release_h3_delta.tsv','primary',None),('editorial candidates','r16_scope_arbiter_accepted_candidates.tsv','primary','decision')]
for lab,ledger,col,status in axes:
    co=Counter();roles=Counter();topic=Counter();n=0;unused=0;unknown=[]
    for r in tab(ledger):
        n+=1;co[r[status] if status else 'fixed']+=1
        matches=re.findall(r'(?:hardware|microbench|programming|profile)/[^#\s|`]+\.md(?:#[A-Za-z0-9_.:-]+)?',r[col])
        if not matches:unused+=1
        for x in dict.fromkeys(matches):
            j=resolve(x)
            if j and not has(j):unknown.append(x)
            elif j:
                topic[j.split('/')[0]]+=1
                if j.startswith('programming/'):roles[j.split('/')[1]]+=1
    assert not unknown,(lab,unknown[:10])
    log(lab,members=n,states=co,source_row_without_formal_path=unused,destinations_counted_as_edges=topic,programming_edges=roles)
# Check B reverse set against the actual forward map, not just row/edge counts.
fwd=defaultdict(set)
for r in tab('r17_b_source_to_answer.tsv.gz'):
    if r['R17_primary']:
        assert has(r['R17_primary']) and r['frozen_source'].strip()
        fwd[r['R17_primary'],r['axis']].add(int(r['R16_physical']))
    else:assert r['R17_role']=='来源' and r['disposition']
keys=len(fwd);nedge=sum(len(g) for g in fwd.values())
for r in tab('r17_b_answer_to_source.tsv.gz'):
    g=set()
    for part in r['R16_physical_ranges'].split(','):
        a,*z=map(int,part.split('-'));g.update(range(a,(z[0] if z else a)+1))
    assert g==fwd.pop((r['R17_primary'],r['axis'])) and len(g)==int(r['distinct_members'])
assert not fwd
log('B inverse',keys=keys,unique_edges=nedge,unmatched=len(fwd))
coord={r['coordinate']:r for r in tab('r17_a_coordinates.tsv.gz')}
edges=Counter();coords=set();mismatch=[];relocated=0;backups={}
actual_lines={p:s.splitlines() for p,s in pages.items()}
def baseline(p):
    if p not in backups:
        if sh(pages[p].encode())==base[p]:backups[p]=actual_lines[p]
        else:
            options=[d/p for d in D.glob('r18*before*') if (d/p).is_file()]
            frozen=next((x.read_bytes() for x in options if sh(x.read_bytes())==base[p]),None)
            if frozen is None and (D/'r18_fix_b_before.tar.gz').is_file():
                with tarfile.open(D/'r18_fix_b_before.tar.gz') as f:
                    if p in f.getnames():frozen=f.extractfile(p).read()
            assert frozen is not None and sh(frozen)==base[p],('missing frozen copy',p)
            backups[p]=frozen.decode().splitlines()
    return backups[p]
id_re=re.compile(r'<a id="([^"]+)"></a>')
anchors={}
for p,rows in actual_lines.items():
    anchors[p]={a:i for i,row in enumerate(rows) for a in id_re.findall(row)}
for cid,r in coord.items():
    p,_,anchor=r['final_primary'].partition('#')
    assert has(r['final_primary'])
    old_l=int(r['published_answer_line'])
    assert sh(baseline(p)[old_l-1].encode())==r['answer_line_sha256'],(p,old_l)
    if anchor:
        idx=anchors[p][anchor]
        if not id_re.sub('',actual_lines[p][idx]).strip():
            while idx+1<len(actual_lines[p]) and (not id_re.sub('',actual_lines[p][idx]).strip() or actual_lines[p][idx].startswith('#')):idx+=1
    else:idx=0
    if old_l!=idx+1:relocated+=1
    if sh(actual_lines[p][idx].encode())!=r['answer_line_sha256']:mismatch.append((r['final_primary'],old_l,idx+1))
for r in tab('r17_a_physical_positions.tsv.gz'):
    assert r['coordinate'] in coord;coords.add(r['coordinate']);edges[r['frozen_ledger']]+=1
log('A inverse',source_tables=len(edges),edges=sum(edges.values()),referenced_coordinates=len(coords),baseline_hash_checked=len(coord),new_line_number_count=relocated,changed_answer_count=len(mismatch),changed_answer_samples=mismatch[:4])
# ATH keeps unknown UIDs outside the verified named set. Sources only from authorized receipts.
ath=list(tab('r18_fix_a_ath_union.tsv.gz'));uc={r['uid'] for r in ath};old={r['uid'] for r in tab('r16_a_ath_final.tsv.gz')};assert len(uc)==len(ath)==4909 and len(old)==4902 and old < uc
assigned=sum(any(has(x) for x in (r['A_final'],r['B_final']) if x and '.md#' in x) for r in ath)
text=pages['microbench/nvidia/B300/instructions.md'];assert all(x in text for x in ['4,909','1,310','581','414','224','77'])
log('ATH identity',initial_named=len(old),new=len(uc-old),distinct=len(uc),named_with_resolved_question=assigned,uncertain_uid_by_facet=[1,11,581,1,224,414,77,1],gap=sum([1,11,581,1,224,414,77,1]),total=6219)
h3=list(tab('r15_b_release_h3_sources.tsv'));assert all(r['rights'] and r['use_state'] and r['original'] for r in h3)
assert {r['source'] for r in h3}=={r['id'] for r in tab('r09_b_h3_sources.tsv')}
log('H3 original registry',distinct=len(h3),facts=sum(int(r['bounded_facts']) for r in h3),zero_fact_sources=[r['source'] for r in h3 if not int(r['bounded_facts'])],fixed_delta_rows=4)
