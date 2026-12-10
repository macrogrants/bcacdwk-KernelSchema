"""Check report-source associations by enumerating the original report's SASS PCs."""
import collections, csv, hashlib, re, subprocess,sys
from pathlib import Path
sys.path.append('/opt/nvidia/nsight-compute/2025.4.1/extras/python')
import ncu_report as n
s=next((Path.home()/'gpu_wiki_collect_20261203/h3/Antoniomv7').rglob('study-20261021T202311Z'))
pattern=re.compile(r'^\s*(0x[0-9a-f]+)\s+(?:@!?\w+\s+)?([A-Z0-9_.]+)\b',re.M)
selected={'UTCHMMA.2CTA','UTCBAR.2CTA.MULTICAST','UTMALDG.2D','LDGSTS.E.BYPASS.128','UTMALDG.3D.2CTA','UTCHMMA','UTCBAR','UTMALDG.3D.MULTICAST.2CTA'}
symbols=collections.Counter();total=collections.Counter();tally=collections.Counter()
for rep in sorted(s.rglob('*.ncu-rep')):
    obj=n.load_report(str(rep)); assert obj.num_ranges()==1 and obj.range_by_idx(0).num_actions()==1
    action=obj.range_by_idx(0).action_by_idx(0)
    k=action.name(n.IAction.NameBase_MANGLED)
    if rep.parent.name=='gemm-profile-hot' and rep.name[:2].isdigit():symbols[k]+=1
    dump=subprocess.check_output(['ncu','--import',str(rep),'--page','source','--print-source','sass'],text=True)
    sites=[(int(addr,16),op) for addr,op in pattern.findall(dump) if op in selected]
    assert sites and len(set(i for i,o in sites))==len(sites)
    rows=collections.Counter()
    for pc,op in sites:
        assert op in action.sass_by_pc(pc)
        pt=action.ptx_by_pc(pc)
        si=action.source_info(pc)
        if si:
            assert pt
            f=si.file_name()
            label='source_header' if f.endswith(('.h','.cuh','.hpp')) else 'author_CU'
        elif pt:label='ptx_only'
        else:label='SASS_only'
        rows[label]+=1
    for key in rows:total[key]+=rows[key];tally[key]+=1
    print(str(rep.relative_to(s)),hashlib.sha256(rep.read_bytes()).hexdigest(),','.join(f'{k}={v}' for k,v in rows.items()),sep='\t',flush=True)
assert sorted(symbols.values())==[1,1,1,3,3] and total['SASS_only']==161 and tally['SASS_only']==9
assert tally['author_CU']==15 and tally['source_header']==10
print('TOTAL',str(dict(total)),str(dict(tally)),str(sorted(symbols.values())),sep='\t')
