"""Freeze the single publication manifest by comparing every file to its owner's native result."""
from r17_b_compact import *
from r17_b_verify import owned
def run():
    a={r['path']:r['sha256'] for r in tab(D/'r17_a_final_path_sha256.tsv') if not owned(r['path'])}
    b={r['path']:r['sha256'] for r in tab(D/'r17_b_published.tsv')}
    prior={r['path']:r['sha256'] for r in tab(D/'r17_a_final_path_sha256.tsv')}
    combined=a|b
    assert len(a)==197 and len(b)==143 and not a.keys()&b.keys()
    now={p.relative_to(W).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(W.rglob('*.md'))}
    assert now==combined
    changed=[p for p in now if now[p]!=prior[p]];assert changed==['programming/ptx/decoding-memory-and-matrix-forms.md'],changed
    dest=D/'r17_final_path_sha256.tsv'
    with dest.open('w') as stream:
        wr=csv.writer(stream,delimiter='\t',lineterminator='\n');wr.writerow(('path','sha256'));wr.writerows(sorted(now.items()))
    checksum=hashlib.sha256(dest.read_bytes()).hexdigest()
    write('unified_manifest_check.tsv','A_pages B_pages global_pages matched_owner_hashes changed_from_31d15e prior_changed_page prior_page_hash final_page_hash unified_manifest_sha256',[(len(a),len(b),len(now),len(now),len(changed),changed[0],prior[changed[0]],now[changed[0]],checksum)])
    print(checksum,flush=True)
if __name__=='__main__':run()
