"""Freeze the signed A supplement with individual raw and canonical-content digests."""
from r16_a2_core import *
def run():
    assert not list(rows('r16_a2_final_link_issues.tsv'))
    assert all(int(r['pending'])==0 for r in rows('r16_a2_conservation.tsv'))
    assert [(r['axis'],r['open']) for r in rows('r16_a2_progress.tsv')]==[(k,'0') for k in ('H1','old','Profile','migration fields')]
    ap={r['page']:r['sha256'] for r in rows('r16_a2_final_pages.tsv')};bp={r['path']:r['sha256'] for r in rows('r16_b2_publication.tsv')};assert ap==bp and len(ap)==342
    for p,s in ap.items():assert digest((W/p).read_bytes())==s
    digest0=digest((D/'r16_a.md').read_bytes());assert digest0=='0a9583a55cb37d3522d3e93c47b100f88862a854ae95dd93b773e68303939a03'
    raw=['r16_a.md','r16_a2.md','r16_a2_progress.tsv','r16_a2_conservation.tsv','r16_a2_final_pages.tsv','r16_a2_h1_signed.tsv.gz','r16_a2_h1_open.tsv.gz','r16_a2_old_signed.tsv.gz','r16_a2_old_open.tsv.gz','r16_a2_profile_signed.tsv.gz','r16_a2_profile_open.tsv.gz','r16_a2_field_dispositions.tsv','r16_a2_R11_direct.tsv.gz','r16_a2_R11_final.tsv.gz','r16_a2_tree_446.tsv','r16_a2_tree_format.tsv.gz','r16_a2_heading_dispositions.tsv.gz','r16_a2_seven_source_comments.tsv','r16_a2_mixed_101.tsv','r16_a2_navigation_final.tsv.gz','r16_a2_hardware_final_positions.tsv.gz','r16_a2_hardware_semantic_delta.tsv.gz','r16_a2_entity_final.tsv.gz','r16_a2_entity_229_dispositions.tsv.gz','r16_a2_entity_cross_module_consumers.tsv.gz','r16_a2_entity_no_call_proof.tsv','r16_a2_scope_facts.tsv','r16_a2_scope_evidence.tsv','r16_a2_final_source_files.tsv.gz','r16_a2_final_end_coordinates.tsv.gz','r16_a2_verified_B_transport.tsv.gz','r16_a2_verified_B_docs.tsv.gz','r16_a2_final_citation_dispositions.tsv','r16_a2_final_ledger_anchors.tsv','r16_a2_final_link_issues.tsv','r16_a2_final_origins.tsv.gz','r16_a2_manual_link_checks.tsv']
    for fname,fld in [('r16_a2_h1_signed.tsv.gz','witness'),('r16_a2_old_signed.tsv.gz','witness'),('r16_a2_profile_signed.tsv.gz','witness'),('r16_a2_R11_direct_provenance.tsv.gz','evidence_file')]:
        raw.extend(r[fld] for r in rows(fname))
    out=[]
    for f in dict.fromkeys(raw):
        buf=(D/f).read_bytes();un=gzip.decompress(buf) if f.endswith('.gz') else buf;out.append((f,len(buf),digest(buf),digest(un)))
    save('r16_a2_release_sha256.tsv','artifact bytes frozen_file_sha256 uncompressed_content_sha256',out)
    print(len(out),'release digests',digest((D/'r16_a2_release_sha256.tsv').read_bytes()))
if __name__=='__main__':run()
