"""Run the two self-contained TMEM specimens and verify the published INT8 windows against fixed sources."""
import csv
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
from collections import Counter
from decimal import Decimal

D = Path(__file__).resolve().parent
W = Path(sys.argv[1]).resolve() if len(sys.argv)>1 else D.parents[1]/'gpu_wiki'
C = Path.home()/'gpu_wiki_gap_collect_20261204'
A = C/'gap08_a'
H3 = C/'h3/r07b'
def records(file):
    with file.open() as f: return list(csv.DictReader(f,delimiter='\t'))
def save(name,columns,table):
    with (D/f'gap08_a_{name}.tsv').open('w') as f:
        out=csv.writer(f,delimiter='\t',lineterminator='\n')
        out.writerow(columns);out.writerows(table)
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def run(args): return subprocess.check_output(args,text=True)
pages={p.name.split('-')[0]:p for p in W.rglob('E*.md')}
dataset=next(W.rglob('E20031-dense-s8-windows.tsv'))
event,chain,steady=records(dataset)
objects={r['键']:r for r in records(D/'gap07_b_sources.tsv')}
chew=H3/'AbiralShakya__ChewingOn_RackScaleSimulation'
gitbench=H3/'xzwgit__gpu-flops-bench'
files={}
for code in ('P02','P02C','P03T','I02','I02D'):
    r=objects[code]
    loc=chew/r['文件或成员'] if code.startswith('P') else gitbench/r['固定提交']/('nvidia/src/gpu_dense_bench.cu' if code=='I02' else 'README.md')
    assert sha(loc)==r['SHA256'],code
    files[code]=loc
assert 'Apache License' in (chew/'LICENSE').read_text()
assert 'MIT License' in (files['I02D'].parent/'LICENSE').read_text()
measured=json.loads(files['P02'].read_bytes(),parse_float=Decimal)
device=measured['device']
fields=measured['tc']['mma_sync_m16n8k32_s8_s32']
assert (device['cc_major'],device['cc_minor'],device['name'])==(10,3,'NVIDIA B300 SXM6 AC')
assert (fields['latency_cycles'],fields['warp_mma_per_clk_per_sm'],fields['flop_per_clk_per_sm'])==tuple(map(Decimal,(chain['cycles_per_dependent_MMA'],steady['warp_MMA_per_SM_cycle'],steady['integer_op_per_SM_cycle'])))
assert device['sm_count']==int(steady['grid_CTA'])==int(steady['SM_count'])
assert measured['sm_clock_mhz_measured']==Decimal(steady['separate_clock_MHz'])
history=gitbench/objects['I02']['固定提交']/'commit.txt'
assert 'int8 cuBLASLt 151 TOPS, int8_mma 151 TOPS' in history.read_text()
event_src=files['I02'].read_text()
for word in ('const int blocks = sm_count * 8','const int threads = 256','256.0 * (8192.0 / 32)','rep < 3','cudaEventElapsedTime','if (rate > best) best = rate'):
    assert word in event_src
assert '151 TOPS' in files['I02D'].read_text() and event['whole_device_event_TOPS']=='151'
assert not event['SM_count'] and not event['separate_clock_MHz'] and not steady['whole_device_event_TOPS']
ops=2*16*8*32
assert all(int(r['operation_per_warp_MMA'])==ops for r in (event,chain,steady))
assert int(steady['threads_per_CTA'])//32*int(steady['MMA_per_warp_per_outer'])*int(steady['outer_iterations'])==65536
assert round(fields['warp_mma_per_clk_per_sm']*ops,3)==fields['flop_per_clk_per_sm']
rate=fields['flop_per_clk_per_sm']*device['sm_count']*measured['sm_clock_mhz_measured']/10**6
assert round(rate,4)==Decimal('151.5441')
assert '151.5441' in pages['E20031'].read_text()
assert Decimal(307)/2==Decimal('153.5') and Decimal(3*1000)/8/2==Decimal('187.5') and Decimal(307*8)/1000==Decimal('2.456')

local_receipts=[('gap03_a/int8_legacy_key.json','int8_legacy_key'),('gap03_a/int8_ref.json','int8_ref'),('gap03_a/int8_key.json','int8_key')]
ref={r['source']:r for r in records(D/'gap03_a_int8_receipts.tsv')}
for p,k in local_receipts: assert sha(C/p)==ref[k]['response_sha256']
assert 'bad=0/128' in (C/local_receipts[0][0]).read_text()
assert 'ptxas rejects on sm_103a' in (C/local_receipts[1][0]).read_text()
assert ' = null (null)' in (C/local_receipts[2][0]).read_text()
rr=next(r for r in records(D/'gap06_b_receipts.tsv') if 'tcgen05_ld/M063' in str(r))
assert sha(C/'gap06_b/g_6ae79dd15d2d66cb.json') in rr.values()
local=run([sys.executable,str(W/'examples/layout/tmem_x8.py')]).splitlines()
assert len(local)==5 and local[0]=='plain x8: 16384 cells, row 69, column 19'
assert local[1]=='uint8 row-major: byte 8851, sector 276'
assert local[2].endswith('(38, 39)') and local[3].endswith('covers 128, stride 8 covers 72') and local[4].endswith('69 85')
records_out=[]
version=run(['ptxas','--version'])
assert '13.1.115' in version and '37061995' in version
specimen=(W/'examples/disassembly/tmem_x8.ptx').read_text()
with tempfile.TemporaryDirectory() as td:
    src=Path(td)/'specimen.ptx'; obj=src.with_suffix('.cubin')
    for target in ('sm_103a','sm_103f','sm_103'):
        for words in (8,7):
            s=specimen.replace('sm_103a',target)
            src.write_text(s if words==8 else s.replace(',r7}', '}'))
            p=subprocess.run(['ptxas','-arch='+target,str(src),'-o',str(obj)],capture_output=True,text=True)
            if words==8 and target!='sm_103':
                assert p.returncode==0
                sass=run(['cuobjdump','--dump-sass',str(obj)])
                pairs=re.findall(r'/\*([0-9a-f]{4})\*/\s+((?:LD|ST)TM\.x8(?:\.[A-Z0-9]+)?)\s',sass)
                assert pairs==[('0020','LDTM.x8'),('0040','STTM.x8'),('0060','LDTM.x8.PACK16BIT'),('0080','STTM.x8.EXPAND16BIT')]
                details=' / '.join(pc+' '+op for pc,op in pairs)
            else:
                assert p.returncode!=0
                details=[]
                if words==7:
                    assert p.stderr.count('Argument vector size mismatch')==4
                    details.append('4 vector-size diagnostics, ld operand 0 and st operand 1')
                if target=='sm_103':
                    assert p.stderr.count("Feature '.32x32b' not supported on .target 'sm_103'")==4
                    details.append('4 shape + ld/st target rejections; wait rejected too')
                details=', '.join(details)
            records_out.append((target,words,sha(src),p.returncode,details,'PTX 9.1, ptxas 13.1.115 build 37061995; compile only'))
save('builds',['target','reg32_per_lane','input_sha256','exit','static_result','scope'],records_out)

changed_ids='E10001 E20006 E20014 E20031 E20049 E60009 E80007 E90003'.split()
owned={pages[e] for e in changed_ids}|{dataset,W/'examples/layout/tmem_x8.py',W/'examples/disassembly/tmem_x8.ptx'}
for p in list(owned):
    for parent in p.parents:
        if parent==W.parent: break
        owned.add(parent/'README.md')
before=json.loads((A/'before.json').read_text())
filenames=[]
for p in sorted(owned):
    name=str(p.relative_to(W))
    assert p.is_file() and before.get(name)!=sha(p),name
    filenames.append([name,before.get(name,'新增'),sha(p),p.stat().st_size,'本轮两侧可能增改的目录索引' if p.name=='README.md' else 'R08A'])
save('files',['path','R08A开始SHA','本次冻结SHA','bytes','scope'],filenames)
past=['gap04_a_verify.py','gap04_b_check.py','gap05_a_verify.py','gap05_b_verify.py','gap06_a_verify.py','gap06_b_verify.py']
past_rows=[]
for name in past:
    output=A/(name+'.out')
    assert output.is_file() and 'Traceback' not in output.read_text()
    if name=='gap05_a_verify.py': assert json.loads(output.read_text())['ptx']['sm_80']=='4 rejected instructions'
    past_rows.append([name,sha(D/name),sha(output),'--assemble' if name=='gap05_a_verify.py' else '',output.read_text().strip()])
save('regression',['check','script_sha256','stdout_sha256','extra_arguments','R08实际输出'],past_rows)
# Read immutable snapshots; this script makes no network requests.
normal=records(D/'gap08_a_vendor_recheck.tsv')
assert len(normal)==22 and [r['key'] for r in normal if r['same_R07A']!='True']==['hgx.html']
hgx=records(D/'gap08_a_hgx_columns.tsv')
for row, item in zip(hgx, ('HGX B300','8x NVIDIA Blackwell Ultra SXM','3 POPS','½')):
    assert item in row['selected_fields']
assert len(hgx)==4
print(json.dumps({'wiki_A_files':len(filenames),'entries':len(changed_ids),'event_reported_TOPS':151,'warp_ops':ops,'SM_cycle_TOPS_derived':str(rate),'HGX_dense_single_spec_TOPS':153.5,'HGX_dense_platform_equivalent_TOPS':187.5,'versions_and_figures_reopened':22,'TMEM_host':local,'compiler_cases':len(records_out),'previous_checks_rerun':past},ensure_ascii=False,indent=2))
