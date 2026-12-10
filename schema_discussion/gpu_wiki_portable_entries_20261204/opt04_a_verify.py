"""R04 A verification; run beside the R03 audit with the exported wiki path as argv[1]."""
import ast
import csv
import gzip
import hashlib
import json
import re
import runpy
import shutil
import statistics
import subprocess
import sys
import tempfile
from collections import Counter
from pathlib import Path
from opt02_a_build import read_sources

D = Path(__file__).resolve().parent
P = Path(sys.argv[1]).resolve()
W = Path(tempfile.mkdtemp(prefix='gpu-wiki-r04-a-clean-'))
Q = Path(sys.argv[2]).resolve() if len(sys.argv) > 2 else None  # optional public author fixtures
targets = ['sm_80', 'sm_90', 'sm_103']
changed = [10001, 10004, 20001, 20002, 20005, 20019, 20050, 20101, 20102, 20105, 21101, 21103]
assets = [*sorted((P/'examples/memory').iterdir()), *sorted((P/'examples/instructions').iterdir())]
pages = {i: next(P.rglob(f'E{i}-*.md')) for i in changed}
sources = [*assets, *pages.values()]
history = read_sources(None)
def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def run(args, expected=(0,)):
    result = subprocess.run(args, cwd=W, text=True, capture_output=True)
    if result.returncode not in expected:
        raise RuntimeError((args, result.returncode, result.stderr, result.stdout))
    return {'rc': result.returncode, 'out': (result.stdout + result.stderr).strip()}
for p in sources:
    if not p.is_file():
        raise AssertionError(p)
for p in assets:
    if p.suffix in {'.py', '.cu'}:
        shutil.copyfile(p, W/p.name)
# Only the published examples and the PTX copied from the entry are inputs in W.
text = pages[20001].read_text()
(W/'probe.ptx').write_text(re.search(r'```ptx\n(.*?)\n```', text, re.S)[1]+'\n')

# Every physical cleanup match over the complete fixed baseline. Distinguish defined Markdown refs.
addresses = []
findings = Counter()
for path, lines in history.items():
    refs = {m[1].lower() for line in lines if (m := re.match(r'^\[([^\]]+)\]:', line))}
    for n, line in enumerate(lines, 1):
        for m in re.finditer(r'\b(key|line)=(\S+)', line):
            finding = 'sector-line' if m[1] == 'line' else 'evidence-key'
            assert (m[1] == 'key' or '/line=' in line and re.fullmatch(r'\d+/\d+[;；].*', m[2]))
            findings[finding] += 1
            addresses.append([path,n,finding,m[0]])
        for m in re.finditer(r'\[([^]\n]+)\]\[([^]\n]+)\]', line):
            if m[2].lower() in refs:
                continue
            label = {'[lane][0]':'tile','[32][32]':'tile','[0x3][R]':'constant-gate',
                     '[UR4][R2.64]':'atomic-preserved'}.get(m[0], 'matrix')
            findings[label] += 1
            addresses.append([path,n,label,m[0]])
assert findings == {'sector-line':60,'evidence-key':13,'matrix':60,
                    'atomic-preserved':6,'constant-gate':1,'tile':2}, findings
with (D/'opt04_a_cleanup_matches.tsv').open('w') as f:
    w = csv.writer(f, delimiter='\t', lineterminator='\n')
    w.writerow(['old_path','line','category','matched_token'])
    w.writerows(addresses)

def body(i): return pages[i].read_text()
# All per-case CTA coordinates and both wall-time statistics in the same new row.
old = history['microbench/nvidia/H100/memory.md']
counts = {}
for line in old:
    if '128-thread CTA permutations /' not in line or not line.startswith('|'): continue
    name = line.split('permutations / ')[1].split(' | ')[0].split(' / ')[0]
    val = line.split(' | ')[1].split()[0]
    pairs = re.findall(r'(?:block|warp|unit8) sec/line=(\d+/\d+)', line)
    assert len(pairs) == 3
    counts.setdefault(name, {'pairs': pairs, 'obs': []})['obs'].append(val)
    assert counts[name]['pairs'] == pairs
assert len(counts) == 10
h100 = body(21101).split('<a id="half-line-regions">')
observations_by_shape = {}
for line in old:
    if not re.search(r'</a>(?:load; (?:half-line|fan-out)|store; warp) /', line): continue
    label = line.split('</a>')[1].split(' | ')[0]
    case, pattern = label.split(' / ')
    observations_by_shape.setdefault((case,pattern),[]).append(line.split(' | ')[1].split()[0])
for (case, pattern), numbers in observations_by_shape.items():
    section = h100[0] if case == 'load; half-line' else h100[1]
    row = next(line for line in section.splitlines() if line.startswith('| '+pattern+'，'))
    values = row.strip('| ').split(' | ')
    assert (values[2:4] if case.startswith('load') else values[5:7]) == numbers, (case,pattern,numbers)
assert len(observations_by_shape)==17
warp_output = run([sys.executable,'-I','-B','warp_addresses.py'])['out']
for name, row in counts.items():
    matched = [line for line in body(21103).splitlines() if line.startswith('| '+name) and ' | ' in line]
    assert len(matched) == 1
    assert matched[0].split(' | ')[1:-1] + [matched[0].split(' | ')[-1].rstrip(' |')] == row['pairs'] + row['obs']
    assert name + ' ' + ' '.join(row['pairs']) in warp_output
assert all(value in warp_output for value in ('K_same_half 16 8 8','K_split_half 16 16 8',
    'broadcast 1 1 1','column_pitch32 1 32 32','column_pitch33 32 32 1','pair_contiguous 64/16 64/64 64/64'))
pair_count = 0
for line in history['microbench/nvidia/B300/peer-bandwidth.md']:
    if not line.startswith('| <a id='):continue
    name = line.split('</a>`')[1].split('`')[0]
    vals = re.findall(r'\[\d\]\[\d\].*? = (N/A|[\d.]+)',line)
    if not vals:continue
    got = next(v for v in body(20005).splitlines() if v.startswith('| `'+name+'` |'))
    assert got.split(' | ')[1:-1] == vals, (name,got,vals)
    pair_count += len(vals)
assert pair_count == 30
assert 'LDC R, c[0x3][R]' in body(20105)
assert body(21101).count('tile[lane][0]') and body(21101).count('tile[32][32]')
assert next(P.rglob('E20020-*.md')).read_text().count('desc[UR4][R2.64]') >= 6
# Same experiment, row by row: 10 independent access geometries and all hit-time cells.
loads = []
for line in history['microbench/nvidia/B300/probe-latency.md']:
    if '工作集 B=' not in line:continue
    work, steps = re.search(r'工作集 B=(\d+)；依赖步数=(\d+)',line).groups()
    size, latency = line.split(' | ')[2:4]
    row = next(v for v in body(20002).splitlines() if f' | {int(work):,} | {int(steps):,} | {size} |' in v)
    assert float(row.split(' | ')[-1].strip(' |')) == float(latency)
    loads.append([work,steps,size,latency])
assert len(loads)==10
# Test each new/edited page with its direct links and preserve every mapped old anchor.
with gzip.open(D/'opt03_a_mapping.tsv.gz','rt') as f:
    for row in csv.DictReader(f,delimiter='\t'):
        path, frag = row['new_path'],row['new_fragment']
        if path in [p.relative_to(P).as_posix() for p in pages.values()] and frag:
            assert f'<a id="{frag}"></a>' in (P/path).read_text(),row
link_count = 0
for p in [p for p in sources if p.suffix=='.md']:
    for ref in re.findall(r'\]\(([^\s()]+)\)', p.read_text()):
        if ref.startswith('https://'):
            continue
        path, _, anchor = ref.partition('#')
        dest = (p.parent/path).resolve() if path else p
        assert dest.is_relative_to(P) and dest.is_file(), (p, ref)
        if anchor:assert f'<a id="{anchor}"></a>' in dest.read_text(), (p,ref)
        link_count += 1
# Compare independent forms in the author's original address CPU helpers, if available.
author = {}
if Q:
    raw = Q/'global_memory_coalescing.py'
    tree = ast.parse(raw.read_text())
    names = {'slot_for_perm','lane_addresses'}
    funcs = [obj for obj in tree.body if isinstance(obj, ast.FunctionDef) and obj.name in names]
    g = {'WARP_SIZE':32, 'LINE_BYTES':128, 'HALF_LINE_BYTES':64, 'BLOCK_PERM_THREADS':128,'BLOCK_PERM_WARPS':4}
    for node in tree.body:
        if isinstance(node,ast.Assign) and isinstance(node.targets[0],ast.Name) and node.targets[0].id.startswith(('PERM_','PAT_')) and isinstance(node.value,ast.Constant):
            g[node.targets[0].id]=node.value.value
    exec(compile(ast.Module(funcs,[]),str(raw),'exec'),g)
    our = runpy.run_path(str(W/'warp_addresses.py'),run_name='geometry_model')
    for name in counts:
        assert all(our['cta_slot'](name,t)==g['slot_for_perm'](g['PERM_'+name.upper()],t) for t in range(128))
    for name in ('A','B','C','D','E','F','J_16lines','K_same_half','K_split_half'):
        lanes = g['lane_addresses'](g['PAT_'+name.upper()], offset_bytes=0,stride_bytes=16,far_stride_bytes=4096,region_stride_bytes=4096,page_stride_bytes=4096)
        assert lanes == list(enumerate(our['warp_offsets'](name)))
    assert all(our['cta_slot']('pair_contiguous',t) == our['cta_slot']('sector_striped',t) for t in range(128))
    author = {'quack_revision':'0735c7d47572bff49b334d5edf35731dffbd2465','permutation_slots':1280,'alias_slots':128,'warp_lane_addresses':288,'sha256':sha(raw)}
profiles = Path.home()/'gpu_wiki_collect_20261203/h3/gpu004'
observations=[]
for snap in sorted(profiles.rglob('*.json')):
    data=json.loads(snap.read_text())
    data=data.get('measured', data)
    if 'hbm_latency_ns' not in data.get('samples_ms',{}): continue
    times=sorted(data['samples_ms']['hbm_latency_ns'])
    vals=[times[0],statistics.median(times),times[-1],data['hbm_latency_ns']]
    assert len(times)==7 and data['checks']['pointer_chase_cycle'] and vals[1]==vals[3]
    assert ' | '.join(map(str,vals)) in body(20002), snap
    observations.append(data['captured_at'])
assert len(observations)==4
asm_report={}
for stem in ('pointer_chase','warp_issue'):
    for sm in targets:
        cubin = f'{stem}-{sm}.cubin'
        run(['nvcc','-O3','-std=c++17','-lineinfo','-arch='+sm,'--cubin',stem+'.cu','-o',cubin])
        sass = run(['nvdisasm',cubin])['out']
        (W/(cubin+'.sass')).write_text(sass+'\n')
        if stem=='pointer_chase':
            pcs = re.findall(r'/\*([\da-f]+)\*/[^\n]*(?:CS2R.*SR_CLOCKLO|LOP3\.LUT|IMAD\.WIDE|LDG\.E|ISETP\.GE\.U32|@P0 EXIT)',sass)
            assert sass.count('SR_CLOCKLO')==2 and sass.count('LDG.E')==1
            assert re.search(r'CS2R R4, SR_CLOCKLO.*LOP3.LUT R9, R4.*IMAD.WIDE.U32 R2, R9.*LDG.E.STRONG.GPU R9.*ISETP.GE.U32.AND P0, PT, R9.*@P0 EXIT.*CS2R R6',sass,re.S),sm
        else:
            for chains in (1,4):
                fn = sass.split(f'.section\t.text._Z7shuffleILi{chains}EEvi,')[1].split('.section\t')[0]
                shuffles=re.findall(r'SHFL\.BFLY PT, (R\d+), (R\d+),',fn)
                assert len(shuffles)==chains and len({a for a,b in shuffles if a==b})==chains
                assert re.search(r'SR_CLOCKLO.*?BAR\.SYNC.*?SHFL\.BFLY.*?BAR\.RED\.POPC.*?SR_CLOCKLO',fn,re.S)
            pcs = re.findall(r'/\*([\da-f]+)\*/[^\n]*SHFL.BFLY',sass)
        asm_report[cubin]={'sha256':sha(W/cubin),'selected_function_pcs':pcs}
    run(['nvcc','-O3','-std=c++17','-lineinfo','-arch=sm_80',stem+'.cu','-o',stem])
    exe_sass=run(['cuobjdump','--dump-sass',stem])['out']
    (W/(stem+'-executable.sass')).write_text(exe_sass+'\n')
    assert exe_sass.count('LDG.E')==1 if stem=='pointer_chase' else exe_sass.count('SHFL.BFLY')==5
run(['ptxas','-O3','-arch=sm_103a','probe.ptx','-o','probe.cubin'])
probe_sass=run(['nvdisasm','probe.cubin'])['out']
assert re.search(r'/\*0040\*/\s+CREDUX.MAX.F32 UR6, R0',probe_sass)
commands={'./pointer_chase --self-check':(0,), './pointer_chase --self-check 1 9':(0,), './pointer_chase --self-check 65536 262145':(0,),
    './pointer_chase --self-check 0 3':(2,), './pointer_chase 8 -1':(2,), './pointer_chase --self-check 4294967296 1':(2,),
    './pointer_chase 65536 262145':(0,77), './warp_issue':(0,77)}
runs={cmd:run(cmd.split(),code) for cmd,code in commands.items()}
assert all('CPU single cycle OK' in runs[cmd]['out'] for cmd in list(commands)[:3])
print(json.dumps({'workdir':str(W),'source_files_before_build':4,
    'source':{p.relative_to(P).as_posix():sha(p) for p in sources},'baseline_pages':len(history),
    'cleanup_matches':dict(findings),'local_link_occurrences':link_count,'cta_pair_counts':30,'h100_warp_timed_cases':len(observations_by_shape),
    'original_pointer_chain_rows':len(loads),'gpu004_snapshots_by_seven_samples':observations,'quack_cpu':author,
    'model_output':warp_output.splitlines(),'nvcc':run(['nvcc','-V'])['out'].splitlines()[-2],
    'build':asm_report,'credux_static':{'pc':'0x40','cubin_sha256':sha(W/'probe.cubin')},
    'execution':runs},ensure_ascii=False,indent=2))
