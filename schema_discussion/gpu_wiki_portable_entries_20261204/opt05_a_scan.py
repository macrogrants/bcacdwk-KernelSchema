"""Compare frozen inputs to mapped sections. Missing literal numbers are triage, not loss counts."""
import csv, re, html, hashlib
from pathlib import Path
from collections import Counter, defaultdict
from opt02_a_build import read_sources, tsv_file, D
P=Path.home()/'gpu_wiki_portable_work_20261204/gpu_wiki'
src=read_sources(None)
paths=sorted(q for d in ('hardware','microbench','examples/memory','examples/instructions') for q in (P/d).rglob('*') if q.is_file())
def sha(b):return hashlib.sha256(b).hexdigest()
def write_tsv(name, headers, rows):
    with (D/name).open('w') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(headers);w.writerows(rows)
def records():
    lm={(r['old_path'],int(r['source_line'])):r for r in tsv_file(D/'opt03_a_lines.tsv.gz')}
    for r in tsv_file(D/'opt04_a_lines_delta.tsv'):lm[r['old_path'],int(r['source_line'])].update({k:v for k,v in r.items() if k in ('new_path','new_fragment')})
    return lm
def visible(s):
    s=re.sub(r'<[^<>]*>|https?://[^ )|]+|\x60(?:get |(?:[cfqinptd]|pr):)[^\x60]*\x60|\b(?:[0-9a-f]{8,64}|[fc]:[\w/-]+)\b','',s)
    s=re.sub(r'\[([^\]]*)\]\([^\s)]*\)|\[([^\]]*)\]\[(?:[a-z][A-Za-z0-9_-]*)\]',lambda m:(m[1] or m[2] or ''),s)
    return html.unescape(s)
token=re.compile(r'(?<![\w./#-])[+-]?(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?(?:e[+-]?\d+)?\s*(?:G[Bb](?:/s|ps)?|TiB|TB(?:/s)?|GiB|MiB|KiB|MHz|GHz|TFLOPS?|TOPS|PFLOPS?|FLOP/[Bb]|ns|ms|µs|[Cc]ycles?|cyc|clk|hops?|samples?|%|bytes?|lanes?|warps?|SMs?|threads?|[KMG]B)(?![\w])',re.I)
def numbers(s):return {re.match(r'[+-]?[0-9.,]+',m[0])[0].replace(',','') for m in token.finditer(visible(s))}
def sections(s):return {k:v for k,v in re.findall(r'<a id="([^"]+)"></a>(.*?)(?=<a id="|\Z)',s,re.S)}
if __name__=='__main__':
    lm=records(); docs={str(q.relative_to(P)):q.read_text() for q in paths if q.suffix=='.md'}; sect={p:sections(v) for p,v in docs.items()}
    tables={str(q.with_suffix('.md').relative_to(P)):q.read_text() for q in paths if q.suffix=='.tsv'}
    miss=[]; punctuation=[]; holes=[]
    for p,ls in src.items():
        for n,line in enumerate(ls,1):
            r=lm[p,n]; action=r['action']; dest=r['new_path']; frag=r['new_fragment']; nums=numbers(line)
            if not nums or line.startswith('[') or line.startswith(chr(96)*3):continue
            t=sect.get(dest,{}).get(frag,docs.get(dest,'')).replace(',','')
            ng=[v for v in sorted(nums) if v not in t and v not in tables.get(dest,'')]
            if ng:miss.append([p,n,dest,frag,action,','.join(ng),visible(line)[:900]])
    write_tsv('opt05_a_numeric_triage.tsv',['path','line','dest','fragment','action','values_missing_as_text','clause'],miss)
    for p,t in docs.items():
        for n,l in enumerate(t.splitlines(),1):
            ms=re.findall(r'(?:\b(?:GB|cycles|GHz|ns|ms|SM)\b\s*,\s*(?:，|\|)|[，。；]\s*(?:[，；]|/[a-z_]+(?:\s|$)|[,][0-9]+–)|\b(?:--[\w-]+)\s{2,}|[·]\s*[·]|(?:见|核|与|按|为|对照|源|字段|依|于)\s*[，。]|\b[a-z_]+/(?:measured_via|evidence)\b|\{\}|\\\||(?:True|False|N/A|—)\s*(?:GB/s|cycles|GHz))',l)
            if ms:punctuation.append((p,n,','.join(ms),l[:950]))
        for frag,body in sections(t).items():
            if len(re.sub(r'##[^\n]*','',body).strip())<110:holes.append((p,frag,body.strip()[:250]))
    write_tsv('opt05_a_editorial_triage.tsv',['path','line','signals','clause'],punctuation)
    write_tsv('opt05_a_short_sections.tsv',['path','fragment','body'],holes)
    print('numeric',len(miss),'signals',len(punctuation),'shorts',len(holes))
