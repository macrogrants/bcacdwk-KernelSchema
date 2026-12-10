"""Review the fixed related-source and bibliography rows, preserving actual conditions and correcting the replicated ratio."""
from r16_a2_core import *
def run():
    sources={int(r['r13_id']):r for r in rows('r16_scope_max2_old_tasks.tsv.gz')}
    ids={*range(8988,8991),*range(9034,9038),*range(9080,9085),*range(10626,10630),*range(10668,10671),*range(11314,11322),*range(11383,11387),11388,11389,*range(17893,17898),18861,18862,18864,19231,19233,19234,19235}
    assert len(ids)==45
    local={int(r['r13_line']):r for r in rows('r16_a2_old_signed.tsv.gz')};out=[]
    for k in sorted(ids|{11387}):
        q=sources[k];p=q['path'];bl,ls=original('@old',OLD,p);a,b=int(q['start']),int(q['end']);role=q['heading_path'].split(' / ')[-1].lower()
        assert role.startswith(('related','references')) and bl==q['blob'] and digest('\n'.join(ls[a-1:b]))==q['source_sha256']
        st,ad,why=ROLE,local[k]['primary'],'该区间在 Related/References 中指向原章、设计、工程文件或书目条目；技术结论沿所指原件，不另计这一导航位置。'
        if k==11387:st,ad,why=READ,'programming/cuda-cpp/attention-measurement-windows.md#sm120-source-fa-delivery','关联条目还复述了 1.07×；两项总时长相除为 1.052×，回正式比较窗。'
        out.append((k,p,bl,a,b,q['source_sha256'],st,ad,why))
    save('r16_a2_final_citation_dispositions.tsv','r13_line path blob first last source_sha256 status primary reason',out)
if __name__=='__main__':run()
