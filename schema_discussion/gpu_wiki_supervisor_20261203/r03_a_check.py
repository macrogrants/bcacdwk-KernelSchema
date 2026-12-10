"""Validate the fixed H1 source denominator, tree/row links, and representative R3 A values."""
from pathlib import Path
import csv,gzip,json,subprocess as sp,hashlib
from collections import Counter,defaultdict

def records(name):
    path=Path(__file__).parent/('r03_a_'+name)
    with (gzip.open(path,'rt') if path.suffix=='.gz' else path.open()) as src:
        yield from csv.DictReader(src,delimiter='\t')

def git(directory,*args):
    return sp.check_output(['git','-C',str(directory),*args])

if __name__=='__main__':
    root=Path.home()/'gpu_wiki_collect_20261203/h1/aka/e09aea9a1c888171d188559398e9d9ebe5b9eadf'
    lock={r['path']:r for r in records('locks.tsv')}
    assert len(lock)==72 and len({r['sha'] for r in lock.values()})==65
    observed_status=git(root,'submodule','status','--recursive').decode().splitlines()
    assert len(observed_status)==71 and all(s[0]==' ' for s in observed_status)
    tree=defaultdict(dict)
    linked=defaultdict(Counter)
    for row in records('files.tsv.gz'):
        repo,fn=row['repository'],row['path']
        assert fn not in tree[repo]
        tree[repo][fn]=(row['kind'],row['oid'])
        if row['linked_shard_rows']:linked[repo].update(json.loads(row['linked_shard_rows']))
    directory_roots={r['repository']:r for r in records('directories.tsv') if r['directory']=='.'}
    for repo,r in lock.items():
        sha=r['sha']; cwd=root/repo
        assert git(cwd,'rev-parse','HEAD').decode().strip()==sha==r['actual_head']
        if repo!='.':
            line=git(root/r['direct_parent'],'ls-tree',r['parent_sha'],'--',r['path_in_parent']).decode().strip()
            assert line.split()[2]==sha and line.startswith('160000 commit ')
        expected={}
        for entry in git(cwd,'ls-tree','-rz',sha).split(b'\0'):
            if not entry:continue
            info,fn=entry.split(b'\t',1);_,kind,oid=info.decode().split()
            expected[fn.decode()]=(kind,oid)
        assert expected==tree[repo]
        rr=directory_roots[repo]; assert int(rr['subtree_entries'])==len(expected)
        assert Counter(json.loads(rr['subtree_linked_shard_rows'] or '{}'))==linked[repo]
    fields=list(records('hardware_records.tsv'))
    assert len(fields)==470 and len({r['record'] for r in fields})==30
    assert any(r['original_subject']=='b300' and r['field']=='fp32 dense' and r['value']=='75' and r['unit']=='TFLOPS' for r in fields)
    rootdata={}
    for r in fields:
        p=r['path'];ptr=r['pointer']
        if p not in rootdata: rootdata[p]=json.loads(git(root,'show','HEAD:'+p))
        node=rootdata[p]
        for component in ptr.strip('/').split('/'):
            node=node[int(component)] if isinstance(node,list) else node[component]
        if type(node) in (int,float):assert float(r['value'])==node
    micro=list(records('device_and_microbench.tsv'));case=list(records('case0_device_fields.tsv'))
    assert any(r['original_device']=='B300 / SM103a' and r['item']=='CREDUX.MAX.F32' and r['value']=='1.70–1.71' for r in micro)
    assert len(case)==166 and all(r['comparison']=='5/5 相同' for r in case)
    selected=sum(r['disposition'].startswith('技术候选') for r in records('row_screen.tsv.gz'))
    assert len(list(records('candidate_review.tsv')))==selected==643
    assert sum(map(len,tree.values()))==187732
    print('OK: 72 repository positions / 71 parent locks / 65 revisions; 187732 exact tree entries; linked directory totals, JSON pointers and representative data checked.')
