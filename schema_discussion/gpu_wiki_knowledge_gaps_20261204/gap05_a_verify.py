"""R05A offline checks. Pass a standalone gpu_wiki directory; builds stay in a temporary dir."""
import argparse
import csv
import hashlib
import os
import json
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

D = Path(__file__).resolve().parent
parser = argparse.ArgumentParser()
parser.add_argument('wiki', type=Path, nargs='?', default=D.parents[1] / 'gpu_wiki')
parser.add_argument('--assemble', action='store_true', help='rebuild using local CUDA 13.1.115')
args = parser.parse_args()
W = args.wiki.resolve()
def table(path):
    with path.open() as f:
        return list(csv.DictReader(f, delimiter='\t'))
def locate(rel):
    name, _, anchor = rel.partition('#')
    p = W / name
    assert p.is_file(), rel
    if anchor:
        assert f'id="{anchor}"' in p.read_text(), rel
    return p
def command(argv, cwd):
    return subprocess.run(argv, cwd=cwd, capture_output=True, text=True)
def positive(argv, cwd):
    proc = command(argv, cwd)
    assert proc.returncode == 0, proc.stderr
    return proc.stdout
def check_link(origin, dest):
    p = locate(origin)
    target, _, a = dest.partition('#')
    name = str(Path(target))
    expected = os.path.relpath(W / name, p.parent) + ('#' + a if a else '')
    assert f']({expected})' in p.read_text(), (origin, dest, expected)
    locate(dest)

work = table(D / 'gap03_a_actions.tsv')
orders = [o for o in work if o['owner'] == 'R05A']
assert len(orders) == 9
for order in orders:
    locate(order['primary_wiki_path_anchor'])
links = table(D / 'gap05_a_crosslinks.tsv')
for link in links:
    check_link(link['from'], link['to'])

local_links = 0
audited = table(D / 'gap05_a_files.tsv')
for row in audited:
    p = locate(row['wiki_path'])
    if p.suffix != '.md':
        continue
    s = p.read_text()
    anchors = re.findall(r'<a id="([^"]+)"', s)
    assert len(anchors) == len(set(anchors)), p
    for link in re.findall(r'\]\(([^()\s]+)\)', s):
        if link.startswith(('https:', 'http:')):
            continue
        rel, _, anchor = link.partition('#')
        dest = (p.parent / rel).resolve() if rel else p.resolve()
        assert dest.is_file(), (p, link)
        if anchor:
            assert f'id="{anchor}"' in dest.read_text(), (p, link)
        local_links += 1
snapshot_hashes = sum(hashlib.sha256((W / r['wiki_path']).read_bytes()).hexdigest() == r['after_sha256'] for r in audited)
stage_file = locate('programming/cute-cpp/E60008-sm103-stage-budgets.tsv')
sizes = []
for r in table(stage_file):
    def n(k):
        return int(r[k])
    a, b = n('A_per_CTA_stage_B'), n('B_per_CTA_stage_B')
    sf = n('SFA_stage_B') + n('SFB_stage_B')
    pipe = n('single_pipeline_stage_B')
    avail = n('reduced_capacity_B') - n('epilogue_carveout_B')
    pair, sf_only = a + b + sf + 2 * pipe, sf + pipe
    ab, rem1 = divmod(avail, pair)
    extra, rem2 = divmod(rem1, sf_only)
    stages_sf = ab + extra
    assert (avail, pair, rem1, sf_only, extra, rem2, ab, stages_sf) == tuple(n(k) for k in
        ('available_B','paired_stage_B','first_remainder_B','SF_only_stage_B','extra_SF_stages','final_remainder_B','AB_stages','SF_stages'))
    assert (ab * (a + b) + stages_sf * sf, (ab + stages_sf) * pipe) == (n('tensor_storage_B'), n('pipeline_storage_B'))
    group = int(r['mode'][0])
    assert (group * (a + b), group * sf) == (n('AB_barrier_B'), n('SF_barrier_B'))
    sizes.append([ab, stages_sf, rem1, rem2])
assert sizes == [[4,7,17060,3188],[6,7,7780,3156]]
preds = table(locate('programming/cute-dsl/E70007-predicates.tsv'))
assert len(preds)==97 and sum(row['operation']=='_canonicalize_cute_tensor_index' for row in preds)==5
g = locate(next(o['primary_wiki_path_anchor'] for o in orders if o['work_order']=='GRP')).read_text()
for wave in (0.5,2.5):
    gn = int(wave*16)//4
    n = gn*192+32
    for k in (224,544):
        for i in range(3):
            expect=f'{480*(1+i%2)},{n*(1+i%3)},{k*(1+i%2)}'
            assert expect in g, expect

with tempfile.TemporaryDirectory() as td:
    tmp=Path(td)
    script=W/'examples/layout/slice_coordinates.py'
    text=positive(['python3','-I','-B',str(script)],tmp)
    assert text.splitlines()[0]=='get None (1, 2) ((None, 1), None)'
    assert text.count('reject ')==5 and '((0, None, 2)' in text
    matrix={}
    if args.assemble:
        def tool(name):
            return shutil.which(name) or str(Path('/usr/local/cuda/bin')/name)
        assem=tool('ptxas')
        dump=tool('cuobjdump')
        assert 'V13.1.115' in positive([assem,'--version'],tmp)
        mm=(W/'examples/disassembly/multimem.ptx').read_text()
        for sm in ('sm_80','sm_90','sm_103'):
            src=tmp/(sm+'.ptx')
            src.write_text(mm.replace('.target sm_90','.target '+sm))
            cubin=tmp/(sm+'.cubin')
            p=command([assem,'-arch='+sm,str(src),'-o',str(cubin)],tmp)
            if sm=='sm_80':
                assert p.returncode and p.stderr.count('requires .target sm_90 or higher')==4
                matrix[sm]='4 rejected instructions'
                continue
            assert p.returncode==0,p.stderr
            fs=re.split(r'Function\s*:\s*(\w+)',positive([dump,'--dump-sass',str(cubin)],tmp))
            assert len(fs)==5,fs
            parsed=dict(zip(fs[1::2],fs[2::2]))
            for fn,t in [('multicast_half8','F16'),('multicast_bfloat8','BF16')]:
                assert re.search(r'/\*0020\*/\s+LDGMC\.E\.ADD\.'+t+r'x8\.RN\.STRONG\.SYS',parsed[fn])
                assert re.search(r'/\*0050\*/\s+STG\.E\.128',parsed[fn])
            matrix[sm]='half8 and bfloat8 0x20/0x50'
        cubin=tmp/'fp4.cubin'
        positive([assem,'-arch=sm_103a',str(W/'examples/disassembly/fp4_pair.ptx'),'-o',str(cubin)],tmp)
        sass=positive([dump,'--dump-sass',str(cubin)],tmp)
        for pattern in [r'Function\s*:\s*pack_logical_pair',r'/\*0030\*/\s+LDG\.E R0,',
                        r'/\*0040\*/\s+LDG\.E R7, .*\+0x4',r'/\*0060\*/\s+F2FP\.SATFINITE\.E2M1\.F32\.PACK_AB_MERGE_C R7, R7, R0, RZ',
                        r'/\*0070\*/\s+STG\.E\.U8 .*R7 ;']:
            assert re.search(pattern,sass),pattern
        matrix['sm_103a_fp4']='R7(second), R0(first), store R7 low byte'
print(json.dumps(dict(orders=len(orders),planned_and_added_links=len(links),all_local_links_in_touched_pages=local_links,files_matching_r05a_hashes=snapshot_hashes,stage_counts_remainders=sizes,slice_predicate_rows=len(preds),
                      slice_positive_and_negative='get, set, 5 rejections',grouped_shapes_recomputed=12,ptx=matrix),indent=2))
