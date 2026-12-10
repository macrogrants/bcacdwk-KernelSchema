"""Check the immutable baseline, R03→R06 coordinate ledger and a standalone rendered wiki.

PYTHONPATH=/tmp/gpu-wiki-r06-cmarkgfm python -B opt06_a_verify.py [standalone wiki]
Install cmarkgfm to a temporary environment for this editor-only check.
"""
import csv
import difflib
import gzip
import hashlib
import io
import json
import re
import sys
import tarfile
from collections import Counter, defaultdict
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

from cmarkgfm import github_flavored_markdown_to_html as render
from cmarkgfm.cmark import Options
from opt02_a_build import read_sources, table_bytes, tsv_file
from opt02_a_tables import model, sgemm
from opt06_a_install import D, P as work, topics, specs, data
P=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else work
areas=['hardware','microbench']
def sha(b):
    return hashlib.sha256(b).hexdigest()
def write(name,header,rows):
    out=io.StringIO(newline='')
    w=csv.writer(out,delimiter='\t',lineterminator='\n')
    w.writerow(header)
    w.writerows(rows)
    raw=out.getvalue().encode()
    (D/('opt06_a_'+name)).write_bytes(gzip.compress(raw,mtime=0) if name.endswith('.gz') else raw)
def read(name):
    return tsv_file(D/('opt'+name))
def coord(rows,keys):
    d={tuple(r[k] for k in keys):dict(r) for r in rows}
    assert len(rows)==len(d)
    return d
def rel(p):
    return p.relative_to(P).as_posix()
paths=sorted(p for area in areas for p in (P/area).rglob('*') if p.is_file())
dirs=sorted({p.parent for p in paths})
md={p:p.read_text() for p in paths if p.suffix=='.md'}
articles={p.name[:6]:p for p in paths if re.match(r'E\d{5}-.+\.md$',p.name)}
plan={r['id']:r for r in read('02_a_entries.tsv')}
assert len(dirs)==28 and len(paths)==142 and len(articles)==111 and articles.keys()==plan.keys()
assert len({p.name for p in articles.values()})==len(articles)
for n,p in articles.items():
    assert plan[n]['path']==rel(p) and re.fullmatch(r'E[1-9]\d{4}(?:-[a-z0-9]+)+\.md',p.name)
    assert md[p].splitlines()[0].startswith('# '+n+' ')
def sections(t):
    return {m[1]:m[2] for m in re.finditer(r'<a id="([^"]+)"></a>(.*?)(?=<a id="|\Z)',t,re.S)}
class HTML(HTMLParser):
    def __init__(self,text):
        super().__init__(convert_charrefs=True)
        self.ids=[];self.links=[];self.tags=Counter()
        self.feed(render(text,options=Options.CMARK_OPT_UNSAFE));self.close()
    def handle_starttag(self,name,attrs):
        d=dict(attrs);self.tags[name]+=1
        if 'id' in d:self.ids.append(d['id'])
        if name=='a' and 'href' in d:self.links.append(d['href'])
rendered={}
def doc(p):
    if p not in rendered:rendered[p]=HTML(p.read_text())
    return rendered[p]
destinations={}
def target(path,url):
    u=urlsplit(url)
    if u.scheme in {'https','http','mailto'}:return None
    assert not u.scheme and not u.netloc and not u.path.startswith('/') and not u.query and not url.endswith('#'),(rel(path),url)
    dst=(path.parent/unquote(u.path)).resolve() if u.path else path
    assert dst.is_relative_to(P) and dst.is_file(),(rel(path),url)
    if u.fragment:
        assert dst.suffix=='.md' and unquote(u.fragment) in doc(dst).ids,(rel(path),url)
    return dst
all_links=[]
manifest=[]
baseline={r['path']:r for r in read('05_a_manifest.tsv')}
r05archive=tarfile.open(D/'opt06_a_r05_bodies.tar.gz')
deltas=[]
for p in paths:
    key=rel(p);raw=p.read_bytes();previous=baseline.get(key,{}).get('sha256','')
    html=doc(p) if p in md else None
    counted=Counter()
    if html:
        txt=md[p]
        sec=sections(txt)
        assert len(html.ids)==len(set(html.ids)) and set(html.ids)==set(sec),(key,html.ids)
        for anc,s in sec.items():
            meaningful=re.sub(r'^\s*(?:#{1,6}[^\n]*|[-: |]+)\s*$','',s,flags=re.M).strip()
            assert len(meaningful)>14,(key,anc)
        inputs=re.findall(r'\]\(([^()\s]+)\)',txt)
        for url in inputs:
            if not url.startswith('https://'):
                assert url in html.links,(key,url)
        for h in html.links:
            d=target(p,h)
            if d is not None:
                all_links.append((key,h,rel(d),unquote(urlsplit(h).fragment)))
                counted['local']+=1
        raw_tables=sum(bool(re.fullmatch(r'\|[ :-]+(?:\|[ :-]+)*\|',l)) for l in txt.splitlines())
        assert html.tags['table']==raw_tables,(key,html.tags['table'],raw_tables)
        if p.name!='README.md':
            old=r05archive.extractfile(key).read()
            assert sha(old)==previous and set(sections(old.decode()))==set(sec)
            if previous!=sha(raw):
                deltas+=list(difflib.unified_diff(old.decode().splitlines(keepends=True),txt.splitlines(keepends=True),fromfile='R05/'+key,tofile='R06/'+key))
    manifest.append((key,previous,sha(raw),len(raw),html.tags['table'] if html else 0,len(html.ids) if html else 0,counted['local'],'index' if not previous else 'revised' if previous!=sha(raw) else 'same'))
(D/'opt06_a_articles.diff.gz').write_bytes(gzip.compress(''.join(deltas).encode(),mtime=0))
write('manifest.tsv',['path','r05_sha256','sha256','bytes','gfm_tables','explicit_sections','rendered_local_links','change'],manifest)
write('links.tsv',['source','href','safe_resolved_file','fragment'],all_links)
# Links are extracted from cmark-gfm's parsed HTML, matched to the physical children and visible source rows.
full=[]
ids_by_dir={}
for d in dirs:
    p=d/'README.md';assert p.is_file()
    assert rel(d) in specs
    child_ids=sorted(n for n,f in articles.items() if f.is_relative_to(d))
    ids_by_dir[rel(d)]=child_ids
    for child in sorted(d.iterdir()):
        if child==p:continue
        dst=child/'README.md' if child.is_dir() else child
        h=dst.relative_to(d).as_posix()
        assert h in doc(p).links,(rel(p),h)
        row=next(l for l in md[p].splitlines() if ']('+h+')' in l)
        assert re.search(r'E\d{5}',row) and len(row)>40,(rel(p),row)
        relevant=sorted(n for n,f in articles.items() if f.is_relative_to(child)) if child.is_dir() else [child.name[:6]]
        full.append((rel(p),child.name,'directory' if child.is_dir() else child.suffix[1:],h,' '.join(relevant),row,sha(dst.read_bytes())))
    if d.name=='b300':
        assert [Path(h).name[:6] for h in doc(p).links if re.match(r'E\d{5}-',Path(h).name)]==child_ids
write('directory_children.tsv',['index','direct_child','type','explicit_href','entry_ids','visible_row','destination_sha256'],full)
# Exact baseline classification and incremental merge. R04 updated receiving fields of physical lines in place.
src=read_sources(None)
mkey=('old_path','old_fragment')
lkey=('old_path','source_line')
def apply():
    # R05 names the physical-line increment lines_delta in both R04 and R05.
    for kind,keys in [('mapping',mkey),('lines',lkey)]:
        recs=coord(read('03_a_'+kind+'.tsv.gz'),keys)
        for r in read('04_a_'+kind+'_delta.tsv'):
            k=tuple(r[f] for f in keys)
            if kind=='lines':recs[k].update({x:r[x] for x in ('new_path','new_fragment')})
            else:recs[k]=r
        for r in read('05_a_'+kind+'_delta.tsv'):recs[tuple(r[f] for f in keys)]=r
        assert recs==coord(read('05_a_'+kind+'.tsv.gz'),keys),kind
        yield recs
mp,lm=apply()
oldkeys={(p,'') for p in src}
for p,lines in src.items():
    for l in lines:
        for a in re.findall(r'<a\s+id="([^"]+)"',l):
            assert (p,a) not in oldkeys
            oldkeys.add((p,a))
assert set(mp)==oldkeys and len(mp)==11095
assert set(lm)=={(p,str(i)) for p,lines in src.items() for i in range(1,len(lines)+1)} and len(lm)==21214
movements=[
    ('microbench/nvidia/B300/instructions.md',25,20031,'mma-sync-latency','9.6 cyc/op 是八个独立累加器的同一 warp MMA 窗，紧邻 39.9 cyc 的依赖对照。'),
    ('microbench/nvidia/B300/probe-methods-instructions.md',300,20003,'mma-issue','F8F6F4、M128N128K32、R=1…4 是小 burst 的相邻发射周期差，同一窗口归 MMA 发起。'),
]
delta_m=[];delta_l=[]
for p,i,n,f,reason in movements:
    k=(p,str(i))
    before=lm[k]
    changes={'new_path':rel(articles['E'+str(n)]),'new_fragment':f,'reason':reason}
    assert before['new_path']!=changes['new_path']
    lm[k]={**before,**changes}
    delta_l.append(lm[k])
    for anc in re.findall(r'<a id="([^"]+)"',src[p][i-1]):
        mp[(p,anc)]={**mp[(p,anc)],**changes}
        delta_m.append(mp[(p,anc)])
assert len(delta_l)==2 and len(delta_m)==1
for name,rows,delta in [('mapping',mp,delta_m),('lines',lm,delta_l)]:
    head=list(next(iter(rows.values())).keys())
    for r in rows.values():
        path=r['new_path'];f=r['new_fragment']
        if not path:
            assert r['action']=='remove' and r['reason'] and not f
        else:
            q=P/path
            assert q.is_file()
            if f:assert f in doc(q).ids,(path,f)
    write(name+'.tsv.gz',head,([r[k] for k in head] for r in rows.values()))
    write(name+'_delta.tsv',head,([r[k] for k in head] for r in delta))
# Old source coordinates on a single page/line are the control against claiming an unrelated value.
dropped=[]
for r in mp.values():
    if r['action']=='remove':
        p=r['old_path'];num=int(r['source_line'])
        dropped.append((p,r['old_fragment'],num,src[p][num-1],r['reason']))
assert len(dropped)==19
write('removed_coordinates.tsv',['old_path','old_fragment','line','original_context','reason'],dropped)
page_rows=[]
source_sets=defaultdict(set)
line_counts=Counter()
coord_counts=Counter()
all_sources=defaultdict(set)
for r in lm.values():
    if r['new_path']:
        source_sets[r['new_path']].add(r['old_path']);all_sources[r['new_path']].add(r['old_path']);line_counts[r['new_path']]+=1
for r in mp.values():
    if r['new_path']:
        coord_counts[r['new_path']]+=1;all_sources[r['new_path']].add(r['old_path'])
for p,ls in src.items():
    routes=[r for r in mp.values() if r['old_path']==p]
    dest=[lm[p,str(i)] for i in range(1,len(ls)+1)]
    ds=sorted({r['new_path'] for r in [*routes,*dest] if r['new_path']})
    assert sum(r['action']=='remove' for r in dest)+sum(bool(r['new_path']) for r in dest)==len(ls)
    page_rows.append((p,len(ls),len(routes),sum(r['action']=='remove' for r in routes),sum(bool(r['new_path']) for r in dest),' '.join(Path(x).name[:6] if x!='README.md' else x for x in ds)))
write('pages.tsv',['r18_path','physical_lines','entry_plus_explicit_fragments','removed_coordinates','retained_physical_lines','r06_destinations'],page_rows)
review=[]
for n,p in sorted(articles.items()):
    ident=int(n[1:]);short,q,c=topics[ident];t=md[p];entries=source_sets[rel(p)]
    assert entries and line_counts[rel(p)]>0
    lead=t.split('\n\n')[1].splitlines()[0]
    branch=sorted({Path(x).name[:6] for x in (r['new_path'] for r in mp.values() if r['old_path'] in entries and r['new_path'] and r['new_path']!='README.md')})
    review.append((n,rel(p),t.splitlines()[0][9:],short,q,c,lead,plan[n]['path']==rel(p),len(entries),' '.join(sorted(entries)),line_counts[rel(p)],coord_counts[rel(p)],' '.join(branch),rel(p.parent/'README.md'),len(all_sources[rel(p)]),' '.join(sorted(all_sources[rel(p)]))))
write('entry_review.tsv',['id','filename','actual_h1','short_search_term','reader_question','conditions','answer_from_body','r02_slug_kept','old_pages_count','old_pages_including_section_inputs','retained_source_lines','receiving_coordinates','other_and_same_receivers_of_those_pages','leaf_index','old_pages_with_coordinates','all_old_pages_with_entry_and_fragments'],review)
# Data are fully rederived from R18 fields and compared as column tuples, including all blanks and status values.
tables=[]
for n,(hdr,rows,num) in [(20101,model(src,'pipe')),(20102,model(src,'completion')),(21302,sgemm(src))]:
    p=articles['E'+str(n)].with_suffix('.tsv')
    expected=table_bytes(hdr,rows)
    assert p.read_bytes()==expected
    assert p.name in doc(p.with_suffix('.md')).links and p.name in doc(p.parent/'README.md').links
    tables.append((n,rel(p),len(rows),num,sha(expected)))
write('data.tsv',['id','path','rows','groups_or_shapes','reconstructed_r18_sha256'],tables)
for old in read('02_a_controls.tsv'):
    for item in [old['new_target'],*old['related_targets'].split()]:
        if item and '.md' in item:
            pa,_,f=item.partition('#')
            if pa=='README.md':continue
            assert (P/pa).is_file() and (not f or f in doc(P/pa).ids),(pa,f)
# Preserve every historical local section across the targeted changes. Check exact root landing choices.
expected_roots={'by-card':('E10001','execution-limits'),'by-instruction':('E20001','credux-max-f32'),'by-tool':('E40001','gemm-hot'),'by-problem':('E60001','scale-layout')}
rootsecs=sections((P/'README.md').read_text())
for f,(n,a) in expected_roots.items():
    links=HTML(rootsecs[f]).links
    assert any(Path(urlsplit(u).path).name.startswith(n+'-') and urlsplit(u).fragment==a and target(P/'README.md',u) for u in links)
summary={'actual_directories':len(dirs),'articles':len(articles),'b300_articles':len(ids_by_dir['microbench/nvidia/b300']),'index_files':len(dirs),'data_tables':len(tables),'manifest_files':len(manifest),'direct_local_children':len(full),'r05_to_r06_revised_articles':sum(r[-1]=='revised' for r in manifest),'gfm_tables':sum(r[4] for r in manifest),'section_ids':sum(r[5] for r in manifest),'verified_local_hrefs':len(all_links),'frozen_pages':len(src),'source_lines':len(lm),'old_keys':len(mp),'removed_coords':len(dropped),'r06_coordinates_changed':len(delta_m),'r06_source_lines_changed':len(delta_l),'old_reads_checked_sha256':198,'model_and_sgemm_rows':sum(r[2] for r in tables),'root_routes':expected_roots}
(D/'opt06_a_verified.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(summary,ensure_ascii=False))
