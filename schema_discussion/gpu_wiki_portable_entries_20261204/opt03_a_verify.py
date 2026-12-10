"""Cold-read controls, relative link and evidence-accounting audit for the R03 A candidate."""
import json, re, hashlib
from collections import Counter, defaultdict
from decimal import Decimal
from opt02_a_build import CAT, D, tsv_file, read_sources
from pathlib import Path, PurePosixPath
P=Path.home()/'gpu_wiki_portable_work_20261204/gpu_wiki'
src=read_sources(None)
mapping=tsv_file(D/'opt03_a_mapping.tsv.gz')
base=tsv_file(D/'opt02_a_mapping.tsv.gz')
def k(row):return row['old_path'],row['old_fragment']
assert len(set(map(k,mapping)))==len(mapping)==11095 and set(map(k,mapping))==set(map(k,base))
lines=tsv_file(D/'opt03_a_lines.tsv.gz')
assert {(r['old_path'],int(r['source_line'])) for r in lines}=={(p,n) for p,l in src.items() for n in range(1,len(l)+1)}
docs={e.path:(P/e.path).read_text() for e in CAT.values()}
def anchors(body):return re.findall(r'<a id="([^"]+)"></a>',body)
pos={p:set(anchors(v)) for p,v in docs.items()}
for p,txt in docs.items():
    assert len(anchors(txt))==len(pos[p])
assert {p.relative_to(P).as_posix() for d in ['hardware','microbench'] for p in (P/d).rglob('*.md')}==set(docs)
for r in mapping:
    p,f=r['new_path'],r['new_fragment']
    if p and p!='README.md':
        assert p in docs and (not f or f in pos[p]),r
    if not p:assert r['action']=='remove' and r['reason']
assert len(mapping)==11095
ctl={10001:['49,152','232,448','233,472','148 SM','160 SM','L20D','20E6','7.7 TB/s','14 PFLOPS','1,100'],20001:['31 cyc','1.70–1.71','redux.sync.max.f32','0x40'],20002:['48.30','293.30','664.89','346.230','894.4','512 MiB','Sattolo','ld.global.cg.u32'],20003:['129.484203','130.547387','globaltimer'],20004:['7,024.05','6,961.02','4 stages'],20006:['545.81','38/38/39/41/45/53/69/101','293 cyc','wait::ld','wait::st','4.33'],20012:['20.04','42.0','228','FSETP.GEU.AND×32','FSETP.GT.AND×32','1351.0112'],20020:['532.7','298–720','298–791','5,890.88'],20021:['6600.43','6985.47','858 cyc','4 stages'],20022:['1184.29','5890.88'],20023:['38.01','201.01','8192'],20025:['11732.32','33,554,432','6.25%','6704.85'],20043:['66,560','32,768','2 CTA/SM','25%'],20046:['330.9','296.0','334.6','64.4','33,353'],20049:['2290.0','8196.7','4,582','2291'],20053:['26/27','1/27','13/13','6/6','16 KiB','16384','有效数未给','布尔状态'],20101:['2730','168.73471069335938','80'],20102:['4359','337','24.234','结构回退'],21003:['0.084528','0.084641','0.0862085','seed=42'],21101:['16/8/4','16/16/16','8192','2048'],21302:['378','1.877713','2.229022'],21504:['row=2','col=48','32'],21601:['32','2–32 KB','LBM']}
for i,nums in ctl.items():
    text=docs[CAT[i].path]
    for a in nums:assert a in text,(i,a)
assert (Decimal('334.6')/Decimal('64.4')).quantize(Decimal('0.00001'))==Decimal('5.19565')
assert (Decimal('2290.0')/Decimal('6.92')).quantize(Decimal('0.1'))==Decimal('330.9')
assert (Decimal('2048.3')/Decimal('6.92')).quantize(Decimal('0.1'))==Decimal('296.0')
assert 233472//7==33353 and 256//32==8 and 65536//32768==2 and 233472//66560==3
assert Decimal(33554432)/Decimal(536870912)*100==Decimal('6.25')
table_counts={}
for i,n in [(20101,2730),(20102,4359),(21302,378)]:
    r=tsv_file(P/CAT[i].path.replace('.md','.tsv'));assert len(r)==n
    if i==20101:assert sum('differs' in x['field_status'] for x in r)==1
    if i==20102:assert sum(x['field_status']=='unmeasured-structural-fallback' and Decimal(x['cycles'])==0 for x in r)==337
    if i==21302:assert len({(x['m'],x['n'],x['k']) for x in r})==27 and len({x['implementation'] for x in r})==14
    table_counts[i]=n
hist_count=sum(len(re.findall(r'静态回边：',doc)) for doc in docs.values());assert hist_count==326,hist_count
unknown=[]; external=0;local=0
for p,body in docs.items():
    for href in re.findall(r'\]\(([^\s)]+)\)',body):
        if href.startswith('https://'):external+=1;continue
        f,_,g=href.partition('#');d=((P/p).parent/f).resolve() if f else (P/p)
        assert d.is_relative_to(P) and not href.startswith('/'),(p,href)
        if not d.is_file():
            assert d.relative_to(P).as_posix() in ['examples/memory/pointer_chase.cu','examples/memory/warp_addresses.py'],(p,href)
            unknown.append(d.relative_to(P).as_posix());continue
        local+=1
        if g:assert g in anchors(d.read_text()),(p,href)
ban=re.compile(r'(?i)(?:\bATH\b|\bAKA\b|athanor|\bcells\b|\bcsv_facts\b|cross_ref\.md|b300kb|/tmp/|/mnt/|/workspace/|query\.sh|auth[ _-]?token|\bget\s+[ctifqp]:|前期资料|需授权|/home/|/Users/|<a id="(?:v-|ath-|family-[0-9a-f]{8}|case-)\w+|\b(?:c|f|p|q):[\w-]+/[\w-]+)')
for p,txt in docs.items():
    assert not ban.search(txt),(p,ban.search(txt))
strong=0
for r in tsv_file(D/'opt02_a_controls.tsv'):
    if not r['new_target']:continue
    p,_,f=r['new_target'].partition('#')
    assert f in pos[p]
    if r['related_targets']:
        for z in r['related_targets'].split():
            t,_,a=z.partition('#')
            if z!=r['new_target'] and t in docs and a and a in pos[t]:
                assert '#'+a+')' in docs[p],(p,z)
    strong+=1
def sha(b):return hashlib.sha256(b).hexdigest()
with (D/'opt03_a_manifest.tsv').open('w') as file:
    print('id\tnew_path\tsha256\tbytes\tsections',file=file)
    for e in CAT.values():
        for fn in [P/e.path,(P/e.path).with_suffix('.tsv')]:
            if fn.is_file():print(e.id,fn.relative_to(P).as_posix(),sha(fn.read_bytes()),fn.stat().st_size,len(pos[e.path]) if fn.suffix=='.md' else '',sep='\t',file=file)
results={'articles':len(docs),'source_files':len(src),'source_lines':len(lines),'source_coordinates':len(mapping),'actual_sections':sum(len(x) for x in pos.values()),'control_relations_and_classes':strong,'cold_read_assertions':sum(map(len,ctl.values())),'physical_rows_in_tsv':table_counts,'histograms_matched':hist_count,'available_relative_link_occurrences':local,'external_reference_occurrences':external,'scheduled_examples_not_yet_present':unknown,'forbidden_tokens_found':0}
(D/'opt03_a_verified.json').write_text(json.dumps(results,indent=2,ensure_ascii=False)+'\n')
print(results)
