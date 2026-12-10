"""Check the challenge handoff without modifying earlier evidence or formal Wiki pages."""
import collections
import csv
import io
import re
import subprocess
from decimal import Decimal
from pathlib import Path
from r12_b_reports import D,read
def main():
    q=read('r12_b_questions.tsv');k={r['id'] for r in q};p=read('r12_b_pending.tsv')
    assert k=={f'Q{i:02}' for i in range(1,32)} and sum(r['original_grade']=='通过' for r in q)==28
    assert all(r['original_grade'] in ('通过','条件不足','原判错误') and all(r.values()) for r in q)
    assert [int(r['r11_a_pending_line']) for r in p]==list(range(2,len(read('r11_a_pending.tsv'))+2)) and all(set(r['reader_ids'].split(','))<=k for r in p)
    pc=read('r12_b_reports.tsv'); met=read('r12_b_correlation.tsv'); assert {r['sha256'] for r in pc}=={r['sha256'] for r in met} and len(pc)==34
    assert sum(int(r['selected_PC']) for r in pc)==1821 and sum(int(r['raw_columns']) for r in pc)==9601 and sum(int(r['selected_groups']) for r in pc)==66
    for col,n in [('metric_keys',9209),('keys_with_correlation_ids',2324),('overlap_absolute_pc',0),('ids_resolving_nonempty_nonNA_SASS',2259)]:assert sum(int(r[col]) for r in met)==n
    builds=read('r12_b_build.tsv');assert len(builds)==5 and len({r['cubin_sha256'] for r in builds if r['cubin_sha256']})==2 and all(r['ptx_sites']==r['sass_sites']=='8' for r in builds if r['cubin_sha256'])
    assert len(read('r12_b_header.tsv'))==11 and len(set(r['sha256'] for r in read('r12_b_header.tsv') if r['role']=='发行头'))==1
    assert len(read('r12_b_exclusions.tsv'))==347 and len(read('r12_b_mixed.tsv'))==17
    assert len(read('r12_b_atoms.tsv'))==16 and len(read('r12_b_inequalities.tsv'))==7
    ex=read('r12_b_examples.tsv');g=collections.Counter(r['symbol_sha_or_result'] for r in ex if r['layer']=='BF16 报告');assert sorted(g.values())==[1,1,1,3,3]
    g={r['synthetic_exponent']:r['decoded_fp32'] for r in read('r12_b_scales.tsv')};assert g['9']=='448' and g['-12']=='0' and g['8']=='256'
    rr=list(csv.reader(io.StringIO(subprocess.check_output(['git','-C',D.parents[1],'show','448ab852:kernel_wiki/aka-cuda-operators-20261030/operators/gemm/dense/mxfp4_gemm/performance/ncu/0.csv'],text=True))))
    at=next(i for i,v in enumerate(rr) if 'Kernel Name' in v);expect={'gpu_pci_ext_device_id':0x3182,'gpu_pci_device_id':0x318210de,'gpu_pci_sub_system_id':0x20e610de}
    for idx,(fld,n) in enumerate(expect.items()):
        pos=rr[at].index('device__attribute_'+fld); vals={int(Decimal(r[pos])) for r in rr[at+2:]}
        assert len(vals)==1 and (n in vals)==(idx==0)
    for link in re.findall(r'\]\(([^)]+)\)',(D/'r12_b.md').read_text()):
        if not link.startswith('https://'): assert (D/link.partition('#')[0]).exists(),link
    print('31 questions, 28 original passes; 12/12 original pending; public/authorized source and handoff checks passed.')
if __name__=='__main__':main()
