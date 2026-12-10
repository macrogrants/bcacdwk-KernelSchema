"""Compare the released trees, physical R18 backup, frozen registries, and migration rows without Git writes."""
from collections import Counter
import csv,gzip,hashlib,json,re,stat,subprocess
from pathlib import Path
D=Path(__file__).resolve().parent;K=D.parents[1]
W=K/'gpu_wiki';H=K.parent;P=H/'gpu_wiki_portable_work_20261204/gpu_wiki'
install=json.loads((D/'opt07_a_installation.json').read_text());prior=Path(install['old_external_backup'])
def rd(name):
    p=D/name
    with (gzip.open(p,'rt') if p.suffix=='.gz' else p.open()) as f:return list(csv.DictReader(f,delimiter='\t'))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def entries(name):return {r['path']:r for r in rd(name)}
def rows(name):return {r['path']:r['sha256'] for r in rd(name)}
def files(p):return {str(q.relative_to(p)):q for q in p.rglob('*') if q.is_file()}
def git(*args):return subprocess.check_output(['git','--no-optional-locks','-C',str(K),*args])
frozen='e435944949437437727adc20e5766f9b254e2ad612af433ce737bcb251cdc9ac';assert sha(D/'opt06_b_tree_sha256.tsv')==sha(D/'opt07_a_installed_sha256.tsv')==frozen
old=rows('opt07_a_old_files.tsv');old_files=files(prior);assert old=={r:sha(q) for r,q in old_files.items()}
inv=rd('opt01_a_inventory.tsv')
assert {r['path']:r['sha256'] for r in inv}==old
base=rows('opt06_b_tree_sha256.tsv'); final=rows('opt07_a_final_sha256.tsv'); changed=entries('opt07_a_revisions.tsv')
assert set(base)==set(final) and {r for r in base if base[r]!=final[r]}==set(changed)
for path,r in changed.items():assert (base[path],final[path])==(r['r06_sha256'],r['r07_sha256'])
expected_modes={(r['type'],r['path']):r['mode'] for r in rd('opt07_a_installed_modes.tsv')}
for root in (W,P):
    tree=files(root)
    assert set(tree)==set(final) and all(sha(tree[q])==expected for q,expected in final.items()),root
    modes={('directory' if q.is_dir() else 'file',str(q.relative_to(root))):f'{stat.S_IMODE(q.lstat().st_mode):04o}' for q in [root,*root.rglob('*')]}
    assert modes==expected_modes,root
ids={r['entry']:r['path'] for r in rd('opt07_a_ids.tsv')}
earlier={r['id']:r['path'] for n in ('opt02_a_entries.tsv','opt02_b_entries.tsv') for r in rd(n)}
assert ids==earlier
def all_ids(s):return re.findall(r'<a\s+id="([^"]+)"',s)
assets={str(q.relative_to(W)):q for q in W.rglob('*') if q.is_file()}
anchors={p:set(all_ids(q.read_text())) for p,q in assets.items() if q.suffix=='.md'}
keys={(p,'') for p in old_files}
for p,q in old_files.items():
    for anchor in all_ids(q.read_text()):
        assert (p,anchor) not in keys
        keys.add((p,anchor))
migrated=set(); outcomes=Counter();old_pages=0
for n in ('opt06_a_mapping.tsv.gz','opt06_b_mapping.tsv.gz'):
    for r in rd(n):
        key=(r['old_path'],r['old_fragment'])
        assert key not in migrated; migrated.add(key)
        p=r['new_path'];f=r['new_fragment'];decision=r.get('action',r.get('decision'))
        if p:
            assert p in assets and (not f or f in anchors[p]),r
        else:
            assert decision=='remove' and r['reason'].strip() and not f,r
        outcomes['retained' if p else 'reasoned removal']+=1
        old_pages+=not key[1]
assert keys==migrated and old_pages==340 and len(keys)==70846
private=re.compile(r'/home/|/Users/|~/(?:Kernel|gpu_)|gpu_wiki_(?:collect|evidence|portable_work)|schema_discussion|AKA_experiment|atrex-kernel-agent|kernel_wiki/|git\s+(?:clone|show|checkout|switch|pull)|see source for mixed-class|整数原表另核 TOPS|回原输入|见原 syntax|见原行|回原 wrapper',re.I)
private_hits=[(p,i+1,m.group()) for p,q in assets.items() for i,l in enumerate(q.read_text().splitlines()) if (m:=private.search(l))]
assert not private_hits,private_hits
reference=install['before']
now={'branch':git('symbolic-ref','HEAD').decode().strip(),'commit':git('rev-parse','HEAD').decode().strip(),'index_sha256':sha(K/'.git/index'),'staged_diff_sha256':hashlib.sha256(git('diff','--cached','--binary','--no-ext-diff','--no-textconv')).hexdigest()}
assert all(reference[k]==v for k,v in now.items())
res={'baseline_git_wiki_files':len(old_files),'old_physical_dirs':sum(1 for p in prior.rglob('*') if p.is_dir())+1,'old_coords':len(keys),'old_pages':old_pages,'old_fragments':len(keys)-old_pages,'migration_dispositions':outcomes,'r02_semantic_article_ids_and_paths':len(ids),'R06_initial_installation_manifest':frozen,'R07_formal_and_candidate_manifest':sha(D/'opt07_a_final_sha256.tsv'),'unchanged_r06_files':len(base)-len(changed),'revised_r06_files':len(changed),'formal_and_candidate_match_modes':len(expected_modes),'formal_total_bytes':sum(q.stat().st_size for q in assets.values()),'private_workspace_literal_scan_files':len(assets),'private_workspace_hits':private_hits,'git_before_and_after':now}
(D/'opt07_a_crosscheck.json').write_text(json.dumps(res,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(res,ensure_ascii=False))
