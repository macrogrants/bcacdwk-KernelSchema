"""Enumerate source-backed reader checks, including version, denominator and conflict conditions."""
from r13_a_plan import rows,write,dec,b_alias,INS,MEM,CARD,WARP,H100MIX,uniq
from r13_a_sections import Q
from collections import defaultdict

def make():
    out=[]
    for i,r in enumerate(rows('r12_b_questions.tsv'),2):
        if r['entry'] not in ('Hardware','Microbench'):continue
        out.append(dict(key=r['id'],question=r['reader_question'],primary=b_alias(r['candidate_anchor']),must_explain=r['result'],wrong_if_omitted=r['revision_or_limit'],short_origin=uniq([f'r12_b_questions.tsv:{i}',r['independent_origin']]),wave='R14/R16' if r['id'] in ('Q01','Q02','Q05','Q10') else 'R16',who='刊稿核读者'))
    for k,(ref,r) in dec.items():
        a=b_alias(r['main_anchor'])
        if not a.startswith(('hardware/','microbench/')):continue
        if k in ('ATH-UID','ATH-CSV','ATH-PENDING'):a=''
        out.append(dict(key=k,question=Q.get(a,r['error_origin']+'：应按哪些条件使用该资料？'),primary=a,must_explain=r['reader_text'],wrong_if_omitted=r['scope_or_missing'],short_origin=uniq([ref,r['evidence']]),wave='R14/R16' if k in ('SKU-CASE','CREDUX','CACHE-OTHER','CAPACITY','FP4') else 'R16',who='原受众' if k in ('SKU-CASE','ATH-PEAK','ATH-UID','ATH-CSV','ATH-PENDING') else '按原来源及受众'))
    write('r13_a_acceptance.tsv','key wave question primary must_explain wrong_if_omitted short_origin who',out)
    return len(out)
if __name__=='__main__':print(make(),'reader checks')
