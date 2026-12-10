"""Final R05 semantic controls, Markdown rendering, and complete old-coordinate handoff."""
from opt05_a_scan import *
from collections import Counter,defaultdict
import difflib, tarfile, json, gzip, mistune, posixpath
from urllib.parse import unquote
from opt02_a_build import CAT
r18=D.parent/'gpu_wiki_supervisor_20261203';oldtar=tarfile.open(D/'opt05_a_before.tar.gz');final={str(p.relative_to(P)):p.read_text() for p in paths if p.suffix=='.md'}
mfiles=tsv_file(D/'opt03_a_mapping.tsv.gz');mp={(r['old_path'],r['old_fragment']):r for r in mfiles}
for r in tsv_file(D/'opt04_a_mapping_delta.tsv'):mp[r['old_path'],r['old_fragment']]=r
lm=records()
old_lm={k:v.copy() for k,v in lm.items()}
old_mp={k:v.copy() for k,v in mp.items()}
def get(i):return next(v for p,v in final.items() if '/E'+str(i)+'-' in p)
def sec(i,anc):return sections(get(i))[anc]
def norm(v):return re.sub(r'[,。\s\x60\u00a0]','',v.lower())
# Explicit R18 controls for every card; checking both item and value guards against a coincidental numeric match.
checks=[('MI300X','160KB','MI350'),('MI308X','~39','BF16 Ridge Point'),('MI355X','256 bytes/clock','LDS Read Bandwidth'),('A100-SXM-80GB','9.7 / 2.039','~4.8'),('B200','shared_memory_kb_per_sm','228 KB/SM'),('B300','14','FP4'),('H100-PCIe','FP64 per SM','64'),('H100-SXM','3.35 TB/s','Memory Bandwidth'),('H100','96KB','smem'),('H200','fp16','989.4'),('H20','296.0 / 4.0','74'),('H800-SXM5','3.35 TB/s','nominal HBM'),('L20','119.5','HGEMM'),('RTX-3080-Laptop','2.532172','55.34'),('RTX-4090','330','FP16'),('RTX-5080','FP64 per SM','2'),('RTX-5090','170','SM count'),('RTX-PRO-5000-Blackwell','512-bit','OEM 板卡'),('RTX-PRO-6000-Blackwell-Max-Q','96 GB','GDDR7 ECC'),('RTX-PRO-6000-Blackwell-Workstation','SM100 / SM103 (B200 / B300)','tcgen05.mma / UMMA'),('PPU001','32 banks','4 B')]
cards=[];rows=tsv_file(r18/'r18_a_cards.tsv')
for r,(card,*words) in zip(rows,checks):
 p,f=r['formal_anchor'].split('#');m=mp[p,f];section=sections(final[m['new_path']])[m['new_fragment']];assert card==r['card'] and all(norm(w) in norm(section) for w in words),(card,words,section[:400])
 hit=[l for l in section.splitlines() if any(norm(x) in norm(l) for x in words)]
 cards.append((card,m['new_path'],m['new_fragment'],r['sample'],' / '.join(words),r['span_sha256'],' / '.join(hit[:3])[:550]))
write_tsv('opt05_a_cards.tsv',['device','article','section','original_control','checked_terms','source_excerpt_sha','answer_excerpt'],cards)
assert len(cards)==21
# Hardware scope now travels with every affected cell. Restore associated physical caption rows.
scope_rows=tsv_file(D/'opt05_a_table_scopes.tsv')
for row in scope_rows:
    t=sections(final[row['path']])[row['fragment']]
    assert row['scope'] in t and row['property'] in t,(row['scope'],row['property'])
    n=int(row['source_line']);old=row['frozen_page'];titles=[a for a in range(n-1,0,-1) if src[old][a-1].startswith('**'+row['scope']+'** ·')]
    assert titles
    lm[old,titles[0]]=dict(old_path=old,source_line=str(titles[0]),action='fact',new_path=row['path'],new_fragment=row['fragment'],reason='表头决定比较列的真实卡型/架构；已在表上方或数据行标出。')
# Removed process-only rows; data rows sharing these anchors still resolve normally.
discard=('方法、探针或资料导航，原数字按关联探针键核。','规格内的落盘约定只说明作者内部材料的来源。','用旧探针锚点交叉检查方法偏差。','流水加深设计笔记，量值需回各 probe 或同机工况。')
dropped=[]
for p,ls in src.items():
 for n,l in enumerate(ls,1):
    if any(z in l.replace('；','，') for z in discard):
        if lm[p,n]['new_path'] and not any(z in final.get(lm[p,n]['new_path'],'') for z in discard):
            dropped.append((p,n));lm[p,n]=dict(old_path=p,source_line=str(n),action='remove',new_path='',new_fragment='',reason='纯证据保管、旧入口或不带测量的过程描述；不构成设备观测。')
            for a in re.findall(r'<a id="([^"]+)"></a>',l):
                if (p,a) in mp:mp[p,a]={**mp[p,a],'action':'remove','new_path':'','new_fragment':'','reason':lm[p,n]['reason']}
def gzwrite(name,headers,rows):
 with gzip.open(D/name,'wt',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=headers,delimiter='\t',lineterminator='\n');writer.writeheader();writer.writerows(rows)
lheaders=tuple(next(iter(lm.values())));mheaders=tuple(next(iter(mp.values())))
gzwrite('opt05_a_lines.tsv.gz',lheaders,list(lm[k] for k in sorted(lm)))
gzwrite('opt05_a_mapping.tsv.gz',mheaders,list(mp[k] for k in sorted(mp)))
line_d=[lm[k] for k in sorted(lm) if lm[k]!=old_lm[k]];map_d=[mp[k] for k in sorted(mp) if mp[k]!=old_mp[k]]
write_tsv('opt05_a_lines_delta.tsv',lheaders,[[r[k] for k in lheaders] for r in line_d])
write_tsv('opt05_a_mapping_delta.tsv',mheaders,[[r[k] for k in mheaders] for r in map_d])
assert len(lm)==21214 and len(mp)==11095
for r in mp.values():
 dest,frag=r['new_path'],r['new_fragment']
 if dest and dest!='README.md':assert dest in final and (not frag or frag in sections(final[dest])),(dest,frag)
 else:assert dest or r['reason']
# Parse the whole stand-alone Markdown tree, physical table widths, every local link, every explicit id.
render=mistune.create_markdown(renderer='ast',plugins=['table']);tot=Counter();artifact=[];diff=[];last=[]
for q in paths:
 p=str(q.relative_to(P));old=oldtar.extractfile(p).read();new=q.read_bytes();t=new.decode()
 w=0;s=0;h=0
 if p in final:
    lines=t.splitlines();anc=re.findall(r'^<a id="([^"]+)"></a>$',t,re.M);assert set(anc)==set(sections(t)) and len(anc)==len(set(anc)),p
    assert set(anc)==set(sections(old.decode())),p
    for f,b in sections(t).items():assert re.search('^## ',b,re.M),(p,f)
    s=len(anc);i=0
    while i+1<len(lines):
     if not(lines[i].startswith('|') and re.fullmatch(r'\|[ :|-]+\|',lines[i+1])):i+=1;continue
     arity=lambda l:len(re.split(r'(?<!\\)\|',l.strip(' |')))
     width=arity(lines[i]);j=i+2
     while j<len(lines) and lines[j].startswith('|'):assert arity(lines[j])==width,(p,j+1);j+=1
     assert j>i+2;w+=1;i=j
    assert w==sum(x['type']=='table' for x in render(t)),p
    for href in re.findall(r'\]\(([^()\s]+)\)',t):
     if href.startswith('https://'):continue
     fn,_,f=unquote(href).partition('#');dst=(q.parent/fn).resolve() if fn else q
     assert dst.is_relative_to(P) and dst.is_file(),(p,href)
     if f:assert f in re.findall(r'<a id="([^"]+)"></a>',dst.read_text()),(p,href)
     h+=1
    ban=r'\b(?:ATH|AKA|athanor)\b|(?:get|cells)\s+[icqf]:|(?:^|/)query\.sh|/home/|/tmp/|原授权|回上游|认证查询|reference-projects/|G独立微测ER|P独立微测|原数字按关联探针键核|<code>[^<\n]*<>|3928.5 TFLOPS|取末 5 次，|和 /median|dimensions=\[64GB\].*PCIe'
    assert not re.search(ban,t,re.I|re.M),(p,re.search(ban,t,re.I|re.M))
    assert not any(chr(92)+'n' in l for l in t.splitlines() if l.startswith(('<a id=', '## '))),p
 if q.suffix!='.md' and old!=new:last.append(p)
 tot.update({'sections':s,'tables':w,'local_links':h,'files':1,'changed':int(old!=new)})
 artifact.append((p,sha(old),sha(new),len(new),w,s,h,'changed' if old!=new else 'unchanged'))
 if old!=new:diff.extend(difflib.unified_diff(old.decode().splitlines(True),t.splitlines(True),fromfile=p+'.R04',tofile=p+'.R05'))
write_tsv('opt05_a_manifest.tsv',['path','before_sha256','sha256','bytes','rendered_tables','sections','local_links','change'],artifact)
(D/'opt05_a_changes.diff.gz').write_bytes(gzip.compress(''.join(diff).encode(),mtime=0))
aud=[]
for p,ls in src.items():
 lines0=[lm[p,n] for n in range(1,len(ls)+1)];sc=max(0,len(set(r['new_path']+'#'+r['new_fragment'] for r in lines0 if r['new_path'])));ac=Counter(r['action'] for r in lines0)
 aud.append((p,len(ls),sum(1 for r in mp.values() if r['old_path']==p),sc,ac['fact'],ac['secondary'],ac['example'],ac['remove'],' '.join(sorted({Path(r['new_path']).name[:6] for r in lines0 if r['new_path']}))))
write_tsv('opt05_a_pages.tsv',['frozen_page','physical_lines','coordinates','distinct_receivers','fact_lines','joined','example','dropped_including_format','receiving_articles'],aud)
assert len(aud)==198 and 0<tot['changed']<=119
r=json.loads((D/'opt05_a_example_results.json').read_text())
summary=dict(tot);summary.update({'frozen_pages':len(aud),'physical_lines':len(lm),'old_coordinates':len(mp),'source_scope_rows':len(scope_rows),'sass_counts_expanded':len(tsv_file(D/'opt05_a_sass_expanded.tsv')), 'line_deltas':len(line_d),'mapping_deltas':len(map_d),'cards':len(cards),'official_gets':len(tsv_file(D/'opt05_a_official_windows.tsv')),'sass':len(tsv_file(D/'opt05_a_sass.tsv')),'flashinfer':len(tsv_file(D/'opt05_a_flashinfer.tsv')),'gpu004_seven':len(tsv_file(D/'opt05_a_gpu004.tsv')),'cta_pairs':len(tsv_file(D/'opt05_a_h100.tsv')),'peer_cells':len(tsv_file(D/'opt05_a_peer.tsv')),'headings_corrected':len(tsv_file(D/'opt05_a_headings_changed.tsv')),'gpu_exit':[r['pointer_chase']['runs']['65536 262145'][0],r['warp_issue']['runs'][''][0]],'asset_changes':last})
summary['captions']=sum(1 for r in line_d if r['reason'].startswith('表头决定'))
(D/'opt05_a_verified.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n');print(summary)
