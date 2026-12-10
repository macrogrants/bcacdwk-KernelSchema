from pathlib import Path
import hashlib,csv,subprocess,re,json,sys
from collections import Counter
d=Path(__file__).resolve().parent;w=d.parents[1]/'gpu_wiki';z=Path(sys.argv[1]).resolve()
def sha(b):return hashlib.sha256(b).hexdigest()
def tsv(p):return list(csv.DictReader(p.open(),delimiter='\t'))
def manifest(root):
    files=sorted((p for p in root.rglob('*') if p.is_file()),key=lambda p:p.relative_to(root).parts)
    assert not any(p.is_symlink() for p in files)
    return ('path\tbytes\tsha256\n'+''.join(f'{p.relative_to(root).as_posix()}\t{p.stat().st_size}\t{sha(p.read_bytes())}\n' for p in files)).encode()
m=manifest(w);f=d/'opt09_reader_a_physical.tsv';f.write_bytes(m)
expect='b39ed108fe9f69bb8ba4c388c28b47de6122be04427780f8945c395923575921'
assert sha(m)==sha(manifest(z))==sha((d/'opt09_final_sha256.tsv').read_bytes())==expect
m2=manifest(Path.home()/'gpu_wiki_portable_work_20261204/gpu_wiki')
assert m2==m
r8='fbf1028c7611ed24db0b3cf7f154f121fbaae9f7ae10ac774eea5b56a5990a27'
assert sha((d/'opt08_a_initial.tsv').read_bytes())==r8
assert sha((d/'opt09_reader_a_answers.tsv').read_bytes())=='c470217f88906c20fbdd16902fc54e9109ece0888223ef0a99e0096e368ff4d2'
report={'sha256_rebuilt_from_live_wiki':sha(m),'sha256_rebuilt_from_copy':sha(manifest(z)),'sha256_rebuilt_from_candidate':sha(m2),'physical_files':len(m.splitlines())-1,'r08_initial_sha256':r8}
h=Path.home();query=h/'athanor/b300kb/tools/query.sh'
q1=json.loads(subprocess.check_output(['bash',query,'get','q:arch/rates.bandwidth.smem_read']))
q2=json.loads(subprocess.check_output(['bash',query,'get','q:arch/rates.compute.fp32.peak_fma_per_cyc_sm']))
assert '16 warp' in q1['provenance'] and 'ILP≥2' in q1['provenance'] and q1['value']==128
assert '8 warp' in q2['provenance'] and '64' in q2['provenance'] and q2['value']==115.4 and '113.6' in q2['source_text']['text']
j=json.loads(next((h/'gpu_wiki_collect_20261203/h3/CycleScope-project/CycleScope').glob('*/configs/mechanism_tree/blackwell/sources.json')).read_text());v=next(v['description'] for v in j.values() if 'description' in v and 'blocked try_wait waiter, jittered' in v['description'])
assert '87.78 cycles' in v and 'n=2048/GPU' in v and '88.36, 87.24' in v
report['two_authorized_quantities_and_waiter']='128/115.4/113.6; blocked try_wait 87.78'
# The 27 exact old link labels were a reader detection independent of the author. The current repair ledger names their replacements.
ledger=tsv(d/'opt09_a_link_repairs.tsv');hits=[]
for r in ledger:
    p=z/r['article']; before=r['before']; after=r['after']; txt=p.read_text()
    if after:
        assert after in txt,(p,after)
        for target in re.findall(r'\]\(([^)]+)\)',after):
            path,_,frag=target.partition('#');dst=(p.parent/path).resolve() if path else p
            assert dst.is_file() and (not frag or f'id="{frag}"' in dst.read_text()),(p,target)
    elif before:assert before not in txt
    hits.append((r['article'],after))
report['semantic_link_ledger_checked']=len(hits)
for i in (3,12):
    p=next(z.glob('programming/ptx/E80003-*.md')) if i==3 else next(z.glob('programming/cute-cpp/E60012-*.md'))
    target=next(v for v in re.findall(r'\]\(([^)]+)\)',p.read_text()) if ('E50013' if i==3 else 'E60016') in v)
    assert '#'+target.split('#')[-1] in target if '#' in target else True
q=(d/'opt09_reader_a_navigation.json')
if q.exists() and q.stat().st_size:report['directory_and_local_targets']=json.loads(q.read_text())
(d/'opt09_reader_a_freeze.json').write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n')
print(report)
