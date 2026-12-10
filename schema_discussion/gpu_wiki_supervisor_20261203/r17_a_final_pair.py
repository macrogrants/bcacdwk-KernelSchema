"""Compare the two publishers' byte verdicts with the independently rendered whole tree."""
from r17_a_edit import D,W,digest,rows,write
def main():
    owner_a={r['page']:r['sha256'] for r in rows('r17_a_section_pages.tsv')}
    owner_b={r['path']:r['sha256'] for r in rows('r17_b_published.tsv')}
    whole={r['page']:r['sha256'] for r in rows('r17_a_final_pages.tsv')}
    assert not owner_a.keys() & owner_b.keys()
    all_pages=owner_a | owner_b
    assert all_pages==whole
    assert all(digest((W/p).read_bytes())==h for p,h in whole.items())
    check=next(rows('r17_a_final_render.tsv'))
    assert int(check['pages'])==int(check['reachable'])==len(whole)
    assert int(check['unresolved'])==0
    write('r17_a_final_path_sha256.tsv','path sha256',sorted(whole.items()))
    h=digest((D/'r17_a_final_path_sha256.tsv').read_bytes())
    write('r17_a_final_pair.tsv','A_pages B_and_root_pages all_pages hash_mismatches changed_since_render canonical_tsv_sha256',
       [(len(owner_a),len(owner_b),len(whole),0,0,h)])
    print('whole',len(whole),'canonical hash',h)
if __name__=='__main__':main()
