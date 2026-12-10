"""Verify changed reader anchors, the full H2 union and all rendered links without altering R17."""
from r17_a_edit import *
from r18_fix_a_apply import FIELDS,freeze
from r18_fix_a_followup import original_git
from bs4 import BeautifulSoup
import r17_a_validate
import subprocess,re,json,collections
def main():
    freeze()
    def output(n,h,rs):write(n.replace('r17_a_final_','r18_fix_a_render_'),h,rs)
    r17_a_validate.write=output;assert not r17_a_validate.check()
    pub={str(p.relative_to(W)):p.read_text() for p in W.rglob('*.md')}
    allidx={};coords={}
    for p,t in pub.items():
        ls=t.splitlines();ii={}
        for i,l in enumerate(ls):
            for a in AID.findall(l):
                ii[a]=i+1;x=i
                if AID.fullmatch(l) or not AID.sub('',l).strip():
                    while x+1<len(ls) and (not AID.sub('',ls[x]).strip() or ls[x].startswith('#')):x+=1
                coords[p+'#'+a]=(i+1,x+1,digest(ls[x].encode()))
        allidx[p]=ii;coords[p]=(1,1,digest(ls[0].encode()))
    pos=list(rows('r17_a_coordinates.tsv.gz'));occ=Counter(r['coordinate'] for r in rows('r17_a_physical_positions.tsv.gz'));delta=[]
    for r in pos:
        p=r['final_primary'];now=coords[p];prev=(int(r['published_anchor_line']),int(r['published_answer_line']),r['answer_line_sha256'])
        if prev!=now:delta.append((r['coordinate'],r['frozen_primary'],p,*prev,*now,occ[r['coordinate']]))
    write('r18_fix_a_coordinates_delta.tsv.gz','coordinate R16_primary final_primary R17_anchor_line R17_answer_line R17_answer_sha256 R18_anchor_line R18_answer_line R18_answer_sha256 incoming_physical_references',delta)
    cov=list(rows('r18_fix_a_ath_union.tsv.gz'));counters=Counter();ar=[]
    for r in cov:
        av={x.strip() for u in ['A_final','B_final'] for x in r[u].split('|') if x.strip()}
        if not av:assert r['uid']=='p:data/compute/compute.md'
        for x in av:
            p,_,a=x.partition('#');assert p in allidx and (not a or a in allidx[p]),(r['uid'],x)
            ar.append((r['uid'],x,*coords[x]))
        axis='A区' if any(x.startswith(('hardware/','microbench/')) for x in av) else ('其余分区' if av else '仅导航')
        counters[axis]+=1
    write('r18_fix_a_ath_final_positions.tsv.gz','uid final_primary anchor_line answer_line answer_sha256',ar)
    by_kind=Counter((r['topic'],r['kind']) for r in rows('r18_fix_a_new_ath.tsv'));balance=[]
    for r in rows('r15_a_ath_coverage.tsv'):
        n=by_kind[r['topic'],r['kind']];formal=int(r['formal']);nold=int(r['R15']);balance.append((r['topic'],r['kind'],formal,nold,n,nold+n,formal-nold-n))
    assert tuple(sum(r[j] for r in balance) for j in (2,3,4,5,6))==(6219,4902,7,4909,1310)
    write('r18_fix_a_ath_balance.tsv','topic kind formal R17_unique R18_added R18_unique unknown',balance)
    write('r18_fix_a_ath_cross_section.tsv','disposition uids',sorted(counters.items()))
    # Inspect all formally consumed hardware members from the same source
    # extractor, looking for a non-delimited word continuing past its excerpt.
    members=list(rows('r03_a_candidate_review.tsv'));instances=defaultdict(list)
    for r in rows('r15_a_positions.tsv.gz'):
        if not r['primary'].startswith('hardware/'):continue
        for m in re.finditer(r'r03_a_candidate_review.tsv:(\d+)',r['source_proof']):instances[int(m[1])].append(r['primary'])
    shorts=[]
    for num,places in sorted(instances.items()):
        r=members[num-2];v=r['extracted_quantity']
        if not any(len(k.partition('=')[2])>=62 for k in v.split(' | ')):continue
        shorts.append((num,r['id'],r['extracted_quantity'],' | '.join(sorted(set(places)))))
    assert len(shorts)==2
    write('r18_fix_a_hardware_excerpt_audit.tsv','candidate_row source old_extraction signed_reader_row',shorts)
    outname='r18_fix_a_current_path_sha256.tsv';checkrows=[(p,digest(t.encode())) for p,t in sorted(pub.items())];write(outname,'path sha256',checkrows)
    prior={r['path']:r['sha256'] for r in rows('r17_final_path_sha256.tsv')}
    summary=(len(pub),sum(prior.get(p)!=h for p,h in checkrows),len(pos),len(delta),sum(i[-1] for i in delta),len(instances),len(shorts),digest((D/outname).read_bytes()))
    write('r18_fix_a_checks.tsv','pages changed_from_R17 R17_coordinates matched_coordinates_changed physical_references_to_changed_coordinates hardware_source_extractor_members clipped_hardware_rows current_manifest_sha256',[summary])
    print(summary,counters)
if __name__=='__main__':main()
