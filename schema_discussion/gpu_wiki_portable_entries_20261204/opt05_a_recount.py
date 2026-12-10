"""Recompute outputs against inputs using independent formulas. No publication writes."""
from opt05_a_scan import *
from collections import defaultdict,Counter
from decimal import Decimal
from statistics import median
import json, ast, runpy, os, subprocess, tarfile, urllib.request
from opt02_a_build import ANCHOR
H=Path.home()
def file(i):return next(P.rglob(f'E{i}-*.md'))
def body(i):return file(i).read_text()
def cols(line):return [v.strip() for v in line.strip().strip('|').split(' | ')]
geom=runpy.run_path(str(P/'examples/memory/warp_addresses.py'),run_name='cpu_model')
quack=Path('/tmp/gpu-wiki-r04-a-MLOHqYAI/global_memory_coalescing.py')
assert sha(quack.read_bytes())==json.loads((D/'opt04_a_verified.json').read_text())['quack_cpu']['sha256']
mod=ast.parse(quack.read_text());scope={'WARP_SIZE':32,'LINE_BYTES':128,'HALF_LINE_BYTES':64,'BLOCK_PERM_THREADS':128,'BLOCK_PERM_WARPS':4}
for st in mod.body:
 if isinstance(st,ast.Assign) and isinstance(st.targets[0],ast.Name) and st.targets[0].id.startswith(('PERM_','PAT_')) and isinstance(st.value,ast.Constant):scope[st.targets[0].id]=st.value.value
exec(compile(ast.Module([n for n in mod.body if isinstance(n,ast.FunctionDef) and n.name in ('slot_for_perm','lane_addresses')],[]),'author-functions','exec'),scope)
# Generate each of the 2048 active byte addresses in each CTA and aggregate separately by service group.
h100=src['microbench/nvidia/H100/memory.md'];cta=[]
for line in body(21103).splitlines():
 if not re.match(r'^\| \w+.*? \| \d+/\d+ \|',line):continue
 name,g,w,e,ms,rate=cols(line); name=name.split('（')[0]
 slots=[scope['slot_for_perm'](scope['PERM_'+name.upper()],t) for t in range(128)]
 assert slots==[geom['cta_slot'](name,t) for t in range(128)]
 assert set(slots)==set(range(128))
 for j,(group,printed) in enumerate([(128,g),(32,w),(8,e)]):
    hist=[sum(len({(16*slots[k]+b)//unit for k in range(start,start+group) for b in range(16)}) for start in range(0,128,group)) for unit in [32,128]]
    pair='/'.join(map(str,hist));assert pair==printed
    olds=[l for l in h100 if '128-thread CTA permutations / '+name+' |' in l or '128-thread CTA permutations / '+name+' /' in l]
    assert len(olds)==2 and all(re.findall(r'sec/line=(\d+/\d+)',l)[j]==pair for l in olds)
    assert [l.split(' | ')[1].split()[0] for l in olds]==[ms,rate]
    cta.append((name,group,*hist,ms,rate))
assert len(cta)==30
write_tsv('opt05_a_h100.tsv',['pattern','threads_per_group','sum_sectors','sum_lines','ms','request_GB_s'],cta)
warp_values=defaultdict(list)
for l in h100:
 if re.search(r'</a>(?:load; (?:half-line|fan-out)|store; warp) /',l):
    label=l.split('</a>')[1].split(' | ')[0].split(' / ')
    warp_values[tuple(label)].append(l.split(' | ')[1].split()[0])
groups=sections(body(21101))
for (case,pat),values in warp_values.items():
 addresses=[x[1] for x in scope['lane_addresses'](scope['PAT_'+pat.upper()],offset_bytes=0,stride_bytes=16,far_stride_bytes=4096,region_stride_bytes=4096,page_stride_bytes=4096)]
 assert geom['warp_offsets'](pat)==addresses
 geom_counts=[len({(a+b)//u for a in addresses for b in range(16)}) for u in (32,64,128)]
 group=groups['address-sectors' if case=='load; half-line' else 'half-line-regions']
 row=cols(next(l for l in group.splitlines() if l.startswith('| '+pat+'，')))
 assert (row[2:4] if case.startswith('load') else row[5:7])==values
 assert (row[1] if case.startswith('load') else row[4])=='/'.join(map(str,geom_counts if case.startswith('load') else geom_counts[::2]))
assert len(warp_values)==17 and all(s in body(21101) for s in ('tile[lane][0]','tile[32][32]','tile[0][0]'))
for pitch,counts in [(0,(1,1,1)),(32,(1,32,32)),(33,(32,32,1))]:
 words=[pitch*l for l in range(32)];assert tuple(geom['bank_reads'](words))==counts
peer=next((H/'gpu_wiki_collect_20261203/h3/gpu004').rglob('nvbandwidth.json')); data=json.loads(peer.read_text())['nvbandwidth']
config=json.loads(peer.with_name('run.json').read_text());peer_rows=[]
assert '512' in config['command'] and '7' in config['command'] and '82fc4e8' in config['commit']
for c in data['testcases']:
 name=c['name']; printed=cols(next(l for l in body(20005).splitlines() if l.startswith('| '+chr(96)+name+chr(96)+' |')))
 flat=[v for row in c['bandwidth_matrix'] for v in row]; assert flat==printed[1:-1]
 for ri,rs in enumerate(c['bandwidth_matrix']):
    for ci,v in enumerate(rs):
      dev=name.startswith('device_to_device'); lat='latency' in name
      if v=='N/A':assert dev and ri==ci; actor=direction=unit=window='N/A'
      else:
       actor='GPU'+str(ri if dev else ci)
       if lat:direction=f'load requester {actor}, target '+('GPU'+str(ci) if dev else 'host buffer')
       elif dev:direction=f'GPU{ci} → GPU{ri}' if 'read' in name else f'GPU{ri} → GPU{ci}'
       else:direction=f'CPU0 → GPU{ci}' if name.startswith('host_to_') else f'GPU{ci} → CPU0'
       unit='ns/access' if lat else 'GB/s';window='2 MiB; CUDA events; nominal 1000000' if lat else '512 MiB; CUDA events; independent median 7'
       row=next(l for l in body(20005 if dev else 20024).splitlines() if l.startswith('| '+name+' '+v+' '+unit+' |') and f'行 {ri}，列 {ci}' in l)
       assert actor in row and direction in row and ('no testSamples loop' if lat else '7 copy samples, median') in row
      peer_rows.append((name,ri,ci,actor,direction,v,unit,window))
assert len(peer_rows)==30
write_tsv('opt05_a_peer.tsv',['test','row','col','actor','payload_or_request','reported','unit','window'],peer_rows)
# Original seven raw timings vs the published time/case; integer count makes median ms equal ns/load.
sets=[]
for s in sorted(peer.parents[3].rglob('*.json')):
 j=json.loads(s.read_text());j=j.get('measured',j)
 times=j.get('samples_ms',{}).get('hbm_latency_ns')
 if not times:continue
 assert len(times)==7 and j['checks']['pointer_chase_cycle']
 printed=cols(next(l for l in body(20002).splitlines() if (j['captured_at'][5:10]+' '+j['captured_at'][11:19]) in l))
 lo,mid,hi=min(times),median(times),max(times)
 assert list(map(float,printed[1:]))==[lo,mid,hi,mid*1_000_000/1_000_000] and mid==j['hbm_latency_ns']
 sets.append((j['captured_at'],sha(s.read_bytes()),','.join(map(str,times)),lo,mid,hi))
assert len(sets)==4
write_tsv('opt05_a_gpu004.tsv',['capture','sha','seven_samples_ms_per_kernel','min','median','max'],sets)
# Per original reader anchor, align to printed operation within exact section then order by frozen original physical row.
mp={(r['old_path'],r['old_fragment']):r for r in tsv_file(D/'opt03_a_mapping.tsv.gz')}
mp.update({(r['old_path'],r['old_fragment']):r for r in tsv_file(D/'opt04_a_mapping_delta.tsv')})
r18=tsv_file(D.parent/'gpu_wiki_supervisor_20261203/r18_fix_a_probe_sources.tsv.gz');index=defaultdict(list); verified=[]
for x in r18:
 if x['loop_hist'] in ('','null','{}'): continue
 loc=mp[x['page'],x['reader_anchor']]
 index[loc['new_path'],loc['new_fragment']].append((x['page'],int(loc['source_line']),x))
for (p,f),xs in index.items():
 emitted=[l for l in sections((P/p).read_text())[f].splitlines() if '静态回边：' in l]
 assert len(xs)==len(emitted),(p,f,len(xs),len(emitted))
 for (old,n,r),l in zip(sorted(xs),emitted):
    exp=json.loads(r['loop_hist']);got=dict((op,int(num)) for op,num in re.findall(r'([\w.]+)×(\d+)',l.split('静态回边：')[1]))
    assert exp==got and r['tested'] in l and sum(got.values())==int(r['loop_total']),(p,f,n,r['tested'],exp,got)
    if '回边目标指令 (条) = ' in l:assert re.search(r'回边目标指令 \(条\) = (\d+)',l)[1]==r['target']
    if '回边指令数 (条) = ' in l:assert re.search(r'回边指令数 \(条\) = (\d+)',l)[1]==r['loop_total']
    verified.append((p,f,old,n,r['tested'],r['phase'],r['ilp'],r['loop_total'],r['target'],r['expected'],r['loop_hist']))
assert len(verified)==326 and len(r18)==392
write_tsv('opt05_a_sass.tsv',['article','fragment','frozen_page','source_line','op','phase','ilp','loop_count','target_count','target_expected','histogram'],verified)
assert (Decimal('1351.0112')-Decimal('679.0112'))/16==42 and 7*32+4==228
assert all(x in body(20012) for x in ('42.0','20.04','FSETP.GEU.AND×32','FSETP.GT.AND×32','24 cyc/step','18 cyc','6 cyc'))
assert all(x in body(20020) for x in ('298–720','298–791','532.7','5,890.88'))
# Check every FlashInfer row against all four source values and backend in its named operation.
fi=src['microbench/nvidia/B200/flashinfer-operator-windows.md'];check=[]
for n,l in enumerate(fi,1):
 if l.startswith('### '):section=l[4:].replace('_','-')
 m=re.search(r'<a id="(fi-row-\d+)"></a>',l)
 if not m:continue
 a=mp['microbench/nvidia/B200/flashinfer-operator-windows.md',m[1]];group=sections((P/a['new_path']).read_text())[a['new_fragment']]
 assert a['new_fragment']==section
 cells=cols(ANCHOR.sub('',l));metrics=cells[-5:-1]
 assert any(' | '.join(metrics) in k and cells[0] in k for k in group.splitlines() if k.startswith('|')), (section,n,metrics)
 check.append((n,section,cells[0],*metrics))
write_tsv('opt05_a_flashinfer.tsv',['line','op','backend','median_ms','standard_deviation_ms','TFLOP_s','TB_s'],check)
# Independent L20 and tensor-table lookup with full guard, every printed N and original floating text.
table_counts={}
for i in (20101,20102):
 name='pipe' if i==20101 else 'completion';tab=tsv_file(file(i).with_suffix('.tsv'));lookup={(v['kind'],v['cta_group'],v['a_source'],v['m'],v['k'],v['operation'],v['major_max_shift_pairs'],v['n']):(v['cycles'],v['field_status']) for v in tab};used=set()
 for f,ls in src.items():
    m=re.search('model-tensor-'+name+r'-(\w+)-cg([12]).md$',f)
    if not m:continue
    for l in ls:
     if '发布模型值，来源登记到字段 ·' in l:state='published-model-field-level'
     if 'registry states retained beat 80;' in l:state='published-value-differs-from-registered-beat-80'
     if 'unmeasured completion / structural fallback ·' in l:state='unmeasured-structural-fallback'
     if not l.startswith('| <a id="n-'):continue
     cells=cols(ANCHOR.sub('',l));aa,mm,kk,op,g=re.match(r'A=(\w+)，M=(\d+)，K=(\d+)，(\w+)，\(major, max_shift\) ∈ (.*)',cells[0]).groups()
     for point in cells[1].split('，'):
        nn,v=point.split('→'); key=(*m.groups(),aa,mm,kk,op,g.replace('), (','),('),nn);assert key not in used and lookup[key]==(v,state),(key,v,state,lookup[key]); used.add(key)
 assert used==set(lookup) and len(tab)==len(used);table_counts[str(i)]=len(used)
tsv=tsv_file(file(21302).with_suffix('.tsv'));d={(r['implementation'],r['m'],r['n'],r['k']):[r['mean_ms'],r['reported_tflops'],r['swizzle']] for r in tsv};seen=0
for l in src['microbench/nvidia/L20/sgemm-windows.md']:
 if l.startswith('| 实现（ms）'):shapes=re.findall(r'M=(\d+), N=(\d+), K=(\d+)',l)
 if l.startswith('| out_'):
    r=cols(ANCHOR.sub('',l));assert len(r)-1==len(shapes)
    for sh,v in zip(shapes,r[1:]):assert d[r[0],*sh]==v.split(' / ');seen+=1
assert seen==len(d)==378;table_counts['21302']=seen
print(json.dumps({'h100_cta_pairs':len(cta),'h100_warp_timed':len(warp_values),'peer_cells':len(peer_rows),'gpu004':len(sets),'sass':len(verified),'flashinfer':len(check),'data_table_rows':table_counts}))
