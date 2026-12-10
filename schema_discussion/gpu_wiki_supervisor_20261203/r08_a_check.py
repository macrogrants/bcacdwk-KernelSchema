"""Check joins, artifact hashes, original JSON pointers, and published scope counts."""
import csv
import gzip
import json
from collections import Counter
from pathlib import Path
from r08_a_cycle_fetch import ROOT as CROOT,BASE,REV
from r08_a_build import ROOT,DISC,sha

def table(name):
    with (DISC/name).open() as f:return list(csv.DictReader(f,delimiter='\t'))
builds=table('r08_a_builds.tsv')+table('r08_a_version_builds.tsv')
assert len(builds)==480
anchors={r['anchor'] for r in table('r08_a_manual.tsv')}
for r in builds:
    d=ROOT/r['archive_relative_to_local_r8_sm103']
    assert r['manual_anchor'] in anchors
    assert sha((d/'probe.ptx').read_bytes())==r['ptx_sha256']
    if r['ptxas_rc']=='0':
        assert sha((d/'probe.cubin').read_bytes())==r['cubin_sha256']
        assert sha((d/'probe.sass').read_bytes())==r['disassembly_sha256']
    else:assert not (d/'probe.cubin').exists() and r['diagnostic']
for r in table('r08_a_cute_builds.tsv'):
    d=ROOT/r['archive_relative']
    assert sha((d/'probe.ptx').read_bytes())==r['emitted_ptx_sha256']
    if r['assembled_cubin_sha256']:assert sha((d/'probe.cubin').read_bytes())==r['assembled_cubin_sha256'] and r['ptx_instruction_or_guard'] and r['sass_pc']
for r in table('r08_a_dsl.tsv'):
    d=ROOT/r['archive_relative']
    if r['return_code']=='0':
        assert len(list(d.glob('*.ptx')))==len(list(d.glob('*.cubin')))==1
        assert sha(next(d.glob('*.ptx')).read_bytes())==r['ptx_sha256'] and sha(next(d.glob('*.cubin')).read_bytes())==r['cubin_sha256'] and sha((d/'disassembly.sass').read_bytes())==r['disasm_sha256']
    else:assert 'OpError' in r['stage_and_limit'] and not list(d.glob('*.cubin'))
for r in table('r08_a_cycle_assets.tsv'):
    b=(CROOT/r['path_under_fixed_revision']).read_bytes()
    assert sha(b)==r['sha256']
base=CROOT/BASE
indexes={}; coords={}
with gzip.open(DISC/'r08_a_cycle_coordinates.tsv.gz','rt') as f:
 for r in csv.DictReader(f,delimiter='\t'):
    origin=r['file_under_blackwell']
    if origin not in indexes:indexes[origin]=json.loads((base/origin).read_text())
    v=indexes[origin]
    for part in r['json_pointer'][1:].split('/'):
        part=part.replace('~1','/').replace('~0','~')
        v=v[int(part)] if isinstance(v,list) else v[part]
    if r['model_type']=='affine':v={k:v[k] for k in ('slope','intercept')}
    elif r['model_type'] in ('linear','discrete'):v=v[-1]
    assert v==json.loads(r['published_value'])
    key=r['coordinate_id'];assert key not in coords
    coords[key]=r
obs=table('r08_a_observations.tsv')
for r in obs:
    if r['published_coordinate_id']:assert float(r['value'])==float(coords[r['published_coordinate_id']]['published_value'])
    k=r['registry_key'];stmt=json.loads((base/'sources.json').read_text())[k]
    assert int(r['original_line'].split('#L')[1])>0
assert len(table('r08_a_34.tsv'))==34 and len(table('r08_a_gap_matrix.tsv'))==14 and len(table('r08_a_candidates.tsv'))==19
assert all(r['result']=='True' for r in table('r08_a_case0_gates.tsv') if 'predicate' in r and r['evidence']!='geometry')
assert len(table('r08_a_programming.tsv'))==15 and len(table('r08_a_windows.tsv'))==10
print('builds',len(builds),Counter(r['ptxas_rc'] for r in builds),'coordinates',len(coords),'status',Counter(r['status'] for r in obs),'files',len(table('r08_a_cycle_assets.tsv')))
