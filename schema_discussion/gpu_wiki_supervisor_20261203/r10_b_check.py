"""Check every view, input coordinates, filters and a fixed-source independent sample."""
import argparse
import csv
import hashlib
import json
import re
import subprocess
from collections import Counter,defaultdict
from pathlib import Path
from r10_b_common import D,rows,by

def ptr(obj,p):
    for s in p.split('/')[1:]:
        s=s.replace('~1','/').replace('~0','~')
        obj=obj[int(s)] if isinstance(obj,list) else obj[s]
    return obj

def main(official):
    inventory=list(rows('r10_b_inventory')); counts=Counter();byview=defaultdict(list);idset=set();pagemap=defaultdict(set)
    for sh in sorted({r['shard'] for r in inventory}):
        for r in rows(sh):
            assert r['id'] not in idset and r['search_name'] and r['physical_source'] and r['anchor'] and r['rights'],r
            idset.add(r['id']);counts[sh,r['view']]+=1;byview[r['view']].append(r);pagemap[sh,r['anchor'],r['disposition']].add(int(r['ref'].rsplit(':',1)[1]))
    assert counts=={(r['shard'],r['view']):int(r['logical_rows']) for r in inventory}
    for r in rows('r10_b_page_shards'):
        want=set()
        for item in r['data_lines_inclusive'].split(','):
            bounds=list(map(int,item.split('-')));want.update(range(bounds[0],bounds[-1]+1))
        assert len(want)==int(r['rows']) and want==pagemap.pop((r['shard'],r['anchor'],r['disposition']))
    assert not pagemap
    variants={r['key'] for r in byview['variant']}; assert len(variants)==144
    assert Counter(json.loads(r['evidence'])[0] for r in byview['variant'])==Counter(json.loads(r['classification'])[0] for r in rows('r05_a_variants'))
    ff={(r['key'],r['metric']):r for r in byview['projection']}
    assert len(ff)==178 and all(ff[r['atom_id'],r['pointer']]['value']==r['projected_value_as_returned'] for r in rows('r05_a_fields'))
    csvrows=by('r05_a_csv_facts','source_line_key')
    for r in byview['historical_csv']:
        orig=csvrows[r['physical_source']];assert r['value']==orig['original_value'] and (r['unit']==orig['original_unit'])
    assert len(byview['historical_csv'])==184 and len(byview['case'])==1151 and len(byview['finding'])==1468
    assert len({r['key'] for r in byview['quantity']})==1368 and len(byview['pending'])==42
    hcov=list(rows('r10_b_h2_coverage.tsv.gz'));assert len(hcov)==4842 and sum(r['R9_owner']=='R10B' and int(r['B_view_rows'])>0 for r in hcov)==3989
    for a in hcov:assert int(a['B_view_rows']) or a['R9_owner']=='R10A'
    for view,fn,k,uk in [('measurement','r05_b_measurements','id','original_unit_or_field_semantics'),('measurement_r6','r06_a_supp_metrics','atom','original_unit_or_field_semantics'),('additional_measure','r05_b_additional_measures','id','original_unit'),('counter','r05_b_counters','id','measure')]:
        ref={r['input_record']:r for r in byview[view]}
        for r in rows(fn):
            q=ref.pop(r['ref']);assert (q['key'],q['metric'],q['value'])==(r[k],r['field'],r['value'])
            assert q['unit']==r[uk] or (q['key']=='c:mma_shape_ext/35988d47' and 'slope_points/' in q['metric'] and q['unit']=='cyc / 增发一条 MMA')
        assert not ref
    assert len(byview['sweep_point'])==64*22 and len(byview['explicit_null'])==3044
    tr=list(rows('r10_b_transfer')); assert len(tr)==len({r['id'] for r in tr})==367 and len({r['family'] for r in tr})==21
    records=by('r10_b_transfer','id')
    assert '138.71 GB/s' in records['c:nvlink_p2p/105a39bd']['readouts'] and records['c:nvlink_p2p/105a39bd']['access'].startswith('local')
    root=Path.home()/'gpu_wiki_collect_20261203'
    quack=root/'h1/aka/e09aea9a1c888171d188559398e9d9ebe5b9eadf/reference-projects/quack'
    raw=subprocess.check_output(['git','-C',str(quack),'show','0735c7d47572bff49b334d5edf35731dffbd2465:AI/gpu_pipe_microbench_notes.md'],text=True).splitlines()[55]
    assert all(x in raw for x in ('B300 / SM103a','1.70-1.71 warp-inst/clk/SM','217-218 input B/clk/SM'))
    assert {r['unit'] for r in byview['h1_device'] if r['physical_source'].endswith('gpu_pipe_microbench_notes.md:56')}=={'warp-inst/clk/SM','input B/clk/SM'}
    modelbase=root/'h3/CycleScope-project/CycleScope/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/configs/mechanism_tree/blackwell';models={}
    for r in byview['published_model_coordinate']:
        path,p=r['physical_source'].split(':configs/mechanism_tree/blackwell/')[1].split('#',1)
        if path not in models:models[path]=json.loads((modelbase/path).read_text())
        orig=ptr(models[path],p);v=json.loads(r['value'])
        if isinstance(orig,dict):assert all(orig[k]==z for k,z in v.items())
        elif '/points/' in p:assert orig[-1]==v
        else:assert orig==v
    assert len(models)==57 and len(byview['published_model_coordinate'])==12344
    assert sum(r['evidence']=='unmeasured completion / structural fallback' for r in byview['published_model_coordinate'])==409
    nvroot=root/'h3/gpu004/napkin-math-gpu/f2b4f8fbb8ac1316f339a34f75c254aac5bd7bd7'
    nv=json.loads((nvroot/'profiles/nvbandwidth/b300x2/nvbandwidth.json').read_text())
    for r in byview['nvbandwidth']:assert str(ptr(nv,r['key']))==r['value']
    assert len(byview['nvbandwidth'])==30
    for r in byview['tma_corrected']:
        p=r['physical_source'].split('#',1)[1];f=r['physical_source'].split(':configs/mechanism_tree/blackwell/')[1].split('#')[0]
        assert str(ptr(models[f],p)[-1])==r['value']
    campaign=root/'h3/Antoniomv7/gb300-microbench/b6d72b970142dbed778212e25b1e73cb0abf3a38'
    files={};samples=set()
    for r in byview['moral_sample']:
        path,pos=r['key'].rsplit(':',1)
        if path not in files:
            with (campaign/path).open() as src:files[path]=list(csv.DictReader(src))
        assert files[path][int(pos)-2][r['metric']]==r['value'];samples.add(r['key'])
    assert len(samples)==3780 and len(files)==6
    if official:
        from r05_b_cells import get,extract
        ref=get('i:redux.sync.max.f32/merged');assert '31' in str(ref.get('measured')) and ref['citation']==ff['i:redux.sync.max.f32/merged','/measured/latency']['physical_source'].split('#')[0]
        obj,carrier=extract(get('c:latency/0427abf3'));assert obj['D4_shape']['working_set_bytes']==32768 and obj['m5_latency_cyc']==48.3
        obj,carrier=extract(get('c:async_occupancy/009e5be7'));assert len(obj['curve'])==22 and obj['curve'][0]['probe_cyc']==278.99
        obj,carrier=extract(get('c:compute_units_ext/862ec067'));assert obj['m1_throughput_op_per_cyc_sm'] is None
    print(len(idset),'unique rows;',len(variants),'variants;',len(tr),'transfer cases;',len(models),'fixed model files;',len(samples),'original campaign samples; official=',official)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--official',action='store_true'); main(p.parse_args().official)
