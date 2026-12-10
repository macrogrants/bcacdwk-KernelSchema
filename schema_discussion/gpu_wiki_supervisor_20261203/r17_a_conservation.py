"""Reverse the signed publication members to their actual rendered paragraph and line.

Each TSV record carries a stable row number into a named frozen ledger. Raw evidence,
user permissions and status remain in that exact source row. The inverse dictionary
deduplicates common page coordinates instead of copying the source tree.
"""
import csv
from collections import Counter,defaultdict
import re
from r17_a_edit import D,W,AID,LINK,baseline,write,rows,digest
from pathlib import Path
axis={
 'r16_b2_H1_combined.tsv.gz':('reader_primary','member'),
 'r16_b2_old_combined.tsv.gz':('primary','r13_line'),
 'r16_b2_field_combined.tsv.gz':('destination','history_id original_field'),
 'r16_b2_full_programming.tsv.gz':('primary','table physical'),
 'r16_b2_full_profile.tsv.gz':('primary','table physical'),
 'r16_a2_entity_final.tsv.gz':('primary','repo path named_entity first last'),
 'r16_a2_mixed_101.tsv':('primary','index'),
 'r16_a2_hardware_final_positions.tsv.gz':('primary','path line'),
 'r16_a2_heading_dispositions.tsv.gz':('primary','path line'),
 'r16_a2_navigation_final.tsv.gz':('primary','path line'),
 'r16_scope_arbiter_accepted_candidates.tsv':('primary',''),
 'r16_a_ath_final.tsv.gz':('A_route B_route','uid'),
 'r15_a_positions.tsv.gz':('primary','R13_physical row_id'),
 'r15_a_moral_fields.tsv.gz':('primary','original_row sample_index raw_field'),
 'r15_a_moral_device_columns.tsv.gz':('primary','report column'),
 'r15_a_upstream.tsv.gz':('primary','source_line key'),
 'r15_a_h3.tsv':('primary','source_line source_id'),
 'r15_a_corrections.tsv.gz':('reader_judgment exact_related_fields','binding physical'),
 'r16_a_measured_positions.tsv.gz':('reader_primary','input_table physical'),
 'r16_a_ath_question_routes.tsv.gz':('primary_or_reason','query rank uid'),
}
def run():
    original=baseline();frozen={r['r16']:r for r in rows('r17_a_anchor_map.tsv.gz')}
    pub={str(p.relative_to(W)):p.read_text() for branch in ['hardware','microbench'] for p in (W/branch).rglob('*.md')}
    where={p:(p,1,1,digest(s.splitlines()[0].encode())) for p,s in pub.items()}
    for p,txt in pub.items():
        lines=txt.splitlines()
        for idx,l in enumerate(lines):
            for a in AID.findall(l):
                ix=idx
                if AID.fullmatch(l) or len(AID.sub('',l).strip())==0:
                    while ix+1<len(lines) and (not AID.sub('',lines[ix]).strip() or lines[ix].startswith('#')):ix+=1
                where[p+'#'+a]=(p,idx+1,ix+1,digest(lines[ix].encode()))
    issues=[];covered=defaultdict(set);records=[];counts=[];targets=Counter()
    keys=sorted(frozen);ids={k:j for j,k in enumerate(keys,1)}
    for p in sorted(original):ids[p]=len(ids)+1
    # Old A positions may include multiple related answers; select every
    # published anchor, only on the owning branch.
    pat=re.compile(r'(?:hardware|microbench)/[^#\s|`]+\.md(?:#[A-Za-z0-9_.:-]+)?')
    for filename,(cols,kfields) in axis.items():
        n=hits=refs=0
        for i,r in enumerate(rows(filename),2):
            n+=1
            raw=' '.join(r[c] for c in cols.split())
            found=list(dict.fromkeys(pat.findall(raw)))
            if not found:continue
            hits+=1
            for a in found:
                if a in frozen:t=frozen[a]['r17']
                elif a in original:t=a
                else:issues.append((filename,i,a));continue
                if t not in where:issues.append((filename,i,t));continue
                refs+=1;targets[t]+=1
                records.append((filename,i,' / '.join(r[k] for k in kfields.split()),ids[a]))
                covered[filename].add(t)
        counts.append((filename,n,hits,refs,len(covered[filename])))
    write('r17_a_position_issues.tsv','ledger row candidate',issues)
    write('r17_a_physical_positions.tsv.gz','frozen_ledger original_tsv_line member coordinate',records)
    write('r17_a_position_counts.tsv','frozen_ledger scanned original_rows_in_A references distinct_final_anchors',counts)
    write('r17_a_coordinates.tsv.gz','coordinate frozen_primary final_primary r16_source_line published_anchor_line published_answer_line answer_line_sha256',
        ((i,a,frozen[a]['r17'],frozen[a]['r16_line'],*where[frozen[a]['r17']][1:]) if a in frozen else (i,a,a,1,*where[a][1:]) for a,i in ids.items()))
    write('r17_a_section_pages.tsv','page r16_bytes r17_bytes r17_lines sha256',((p,len(original.get(p,'').encode()),len(s.encode()),len(s.splitlines()),digest(s.encode())) for p,s in sorted(pub.items())))
    print(len(pub),sum(len(s.encode()) for s in pub.values()),'positions',len(records),'issues',len(issues))
    if issues:raise SystemExit(1)
if __name__=='__main__':run()
