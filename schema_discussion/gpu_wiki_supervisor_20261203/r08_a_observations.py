"""Read the authored calibration summaries; keep report-only and installed-table-only records apart."""
import csv
import gzip
import json
import re
from pathlib import Path
from r08_a_cycle_fetch import ROOT, BASE, DISC, REV, REPO
from r08_a_build import table
p=ROOT/BASE/'sources.json'
s=json.loads(p.read_text())
lines=p.read_text().splitlines()
obs=[]
def add(src,key,what,value,unit,method,bound,coord="",device="B300 Blackwell calibration; capture_environment.json lists SXM6 AC; per-run device identity only where registered",evidence=None):
    line=next(i for i,t in enumerate(lines,1) if t.startswith(' "'+src+'":') or t.startswith('  "'+src+'":'))
    url=f"https://github.com/{REPO}/blob/{REV}/{BASE}sources.json#L{line}"
    if "NVIDIA B300 SXM6 AC GPU-" in s[src]["description"]:device="two NVIDIA B300 SXM6 AC, driver 580.159.03, nvcc 13.2.78; per-card identifiers at registry"
    obs.append((key,src,url,what,value,unit,method,bound,device,evidence or s[src]['evidence'],coord))
for key,v in s.items():
    desc=v['description']
    if key.startswith("mechtree.w1.tmem.load.tmem_shape."):
        match=re.search(r'tmem/ld_wc/(\S+): ([\d.]+) cycles \(per GPU (\[[^\]]+\]), n=(\d+)/GPU',desc)
        if not match:raise ValueError(key)
        shape,val,per,n=match.groups()
        add(key,'TMEM-wait-'+shape,'LDTM '+shape,val,'cycles / dependent step','slope in U of tcgen05.ld + wait::ld + consume; per-card '+per+', n='+n+' per GPU','uses scoreboard round trip, distinct from independent issue; shape alone does not establish pack::16b')
    if key.startswith("mechtree.w4.pipe."):
        op=key.rsplit('.',1)[1]
        if "4 warps per SMSP x 8 chains" not in desc:continue
        if op in ('HMUL2','HADD2'):continue
        val=re.search(r'issue_interval=([0-9.]+)',desc)[1]
        add(key,'issue-'+op,op,val,'cycles / warp instruction per SMSP','alu.cu thr.'+op+'.wps4: 4 warps/SMSP × 8 independent chains, K 16/32/64','source-specific pipe class; dependent latency and multi-op mixes separate; '+('operand count is contested by later ffma2_operands protocol' if op=='FFMA2' else 'see source for mixed-class exception or sharing'))
add('mechtree.w1.tensor.umma.commit.cta_group.1','commit-1','empty group1 commit minus arrive baseline','-4.70','cycles difference','offset-corrected spin waiter; GPU values -5.17 / -4.24; n not reported','compatible with zero within ~2 SE; installed lower bound 1 cycle belongs to model')
add('mechtree.w1.tensor.umma.commit.cta_group.2','commit-2','empty 2CTA multicast commit minus arrive baseline','21.5','cycles difference','leader spin waiter; GPU values 18.72 / 24.28; n not reported','empty commit, no queued MMA; no throughput or payload round trip')
add('mechtree.w1.tensor.umma.commit.pair_skew','commit-pair-skew','estimated peer minus leader wake','29.93','cycles','peer sends flag to leader shared memory; subtract half measured flag RTT; n=1024/card, 30.04 / 29.82','symmetric path assumed; experimental')
add('mechtree.w1.tmem.alloc','alloc-1','alloc group1 residual','183','cycles residual','alloc-only window less empty and known ptxas wrapper stall corrections; source compares groups at 32/128/512 columns','includes wrapper dependencies, reference R7 C-ALLOC for 2CTA 114')
add('mechtree.w1.tmem.alloc','dealloc-residual','dealloc residual over stalls','78','cycles residual','reported dealloc sub-observation in alloc-only source, per-dealloc grouping/sample count not given','experimental; no subsequent launch/ownership proof')
add('mechtree.w1.mbarrier.release','mbar-release','phase completion to waiter release','87.78','cycles','jittered blocked try_wait; E[tw-ts]-os-ow-r_sync, pooled arrive/complete_tx, 2,048/card, 88.36/87.24','release measurement, not mbarrier issue latency')
add('mechtree.w8.tmem2.ld_thru','tmem-ld-32x32x64','32x32b.x64 independent load interval','32.0','cycles/op','tmem2-104 pair; U=1,2; per author stable on both GPUs','x128 could fit only U=1 in this throughput probe')
add('mechtree.w8.tmem2.ld_thru','tmem-ld-16x256x16','16x256b.x16 independent load interval','128.0','cycles/op','tmem2-104 pair; U=1,2,4; interval across two GPUs','independent from ld;wait;consume slope')
add('mechtree.w8.tmem2.st_w','tmem-st-x128','32x32b.x128 st + wait::st','75.0','cycles/step','tmem2-105 pair; slope over U=4,8,16; identity x128 from mechanisms/blackwell.tmem.store.json','store with wait; not store issue')
for n,v in [(1,2.01),(2,2.26),(3,3.03)]:
    add('service_latency.b300.v6r10b1.ffma2_held',f'ffma2-pairs-{n}','FFMA2 distinct changing input pairs '+str(n),v,'cycles/operation in SMSP throughput probe','ffma2_operands r1c1/r2b1; compare all three in one harness','contested, not installed: scalar FFMA control 1.49 vs installed 1.007',evidence="held control")
with gzip.open(DISC/'r08_a_cycle_coordinates.tsv.gz','rt') as f:
 for r in csv.DictReader(f,delimiter='\t'):
    stem,metric=r['root_key'],r['file_under_blackwell']
    if r['quantity']!='cycles' or r['model_type']!='linear':continue
    byte=json.loads(r['coordinate'])[0]; value=json.loads(r['published_value'])
    if not ('UBLKCP/bulk_direction=load' in stem or 'UTMALDG/tma_form=tile/destination_count=0-1' in stem):continue
    multi='2+' in stem
    service='service_start' in metric
    prefix='linear' if 'UBLKCP' in stem else 'tile'
    if prefix=='linear' and byte==4096 and ((not multi) or (not service)):continue
    if prefix=='linear' and byte==4096 and multi and service:continue # R7 C-MULT included this sub-observation
    src='tma_forms.b300.r5' if prefix=='linear' else 'tma_forms.b300.r3'
    if prefix=='linear':
        status='experimental' if (multi and service) or (not multi and service and byte==16384) else 'measured'
        method='2-run means, L2 hot, 16 launches × 33 reps; '+('OLS on U>=1' if service else 'offset-corrected elapsed U1 minus U0')+('; dc2/4, rank0 waits on own mbarrier; U=0/1/2/4' if multi else '; dc0-1, U=0/1/2/4/8 except 32 KiB × 8 omitted')
        limit='3% SE/run agreement; corrected one-process/family; controlled multicast does not establish DRAM suppression'
    else:
        status='published calibrated knot' # field cites multiple revisions and is not a raw trial
        method='global→shared tensor tile; dc0-1; '+('OLS over U' if service else 'own completion with issue offsets; field also cites tma_basic.b300.s5.v1')
        limit='source registration at field level; no raw timing samples or individual revision/quality flag for every knot; other ranks/forms not assigned'
    if prefix=='tile' and not service and byte in (256,8192):
        src='tma_basic.b300.s5.v1';status='measured';method='Stage 5 Group L, dc0-1 tile, BRA behind SYNCS.PHASECHK long_scoreboard';limit='S5 window per registry and protocol-install-v1; field also cites prior r3, which is not this point source'
    add(src,prefix+('-many-' if multi else '-one-')+('service-' if service else 'completion-')+str(byte),stem,value,'cycles/op' if service else 'cycles',method,limit,r['coordinate_id'],evidence=status)
table(DISC/'r08_a_observations.tsv',['fact_id','registry_key','original_line','quantity_or_form','value','unit','window_and_conditions','boundary','device','status','published_coordinate_id'],obs)
