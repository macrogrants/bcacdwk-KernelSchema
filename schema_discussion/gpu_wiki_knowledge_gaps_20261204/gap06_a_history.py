"""Resolve the individual ranges from the R05 tools handoff without treating word overlap as an answer."""
from pathlib import Path
import csv, re, hashlib, subprocess, collections as co, math
D=Path(__file__).resolve().parent
W=D.parent.parent/'gpu_wiki'
def read(p):
    return list(csv.DictReader((D/p).open(),delimiter='\t'))
mounts={r['mount']:r for r in read('gap01_a_mounts.tsv')}
history={r['path']:(r['pin'],r['oid']) for r in read('gap02_b_old446.tsv')}
sources=read('gap05_b_old_tool_scope.tsv')
word=re.compile(r'\b(?:[a-z]{2,}__[a-z0-9_.]+|[A-Za-z][a-zA-Z0-9_]{6,}|\d+\.\d+|\d{3,})\b',re.I)
fragments={}
for f in W.rglob('E*.md'):
    s=f.read_text()
    matches=list(re.finditer(r'<a id="([^"]+)"></a>',s))
    for i,m in enumerate(matches):
        text=s[m.end():matches[i+1].start() if i+1<len(matches) else len(s)]
        fragments[str(f.relative_to(W))+'#'+m[1]]=set(map(str.lower,word.findall(text)))
inverted=co.defaultdict(set)
for page,words in fragments.items():
    for w in words:inverted[w].add(page)
cache={}
answers=[]
for r in sources:
    m=r['parent'] if r['parent'] in mounts else '.'
    repo=Path(mounts[m]['read_from']).expanduser();path=r['path'];oid=r['blob']
    pin=history[path][0] if path in history else mounts[m]['pin']
    key=(m,path,oid)
    if key not in cache:
        assert subprocess.check_output(['git','--no-optional-locks','-C',str(repo),'rev-parse',pin+':'+path]).decode().strip()==oid
        data=subprocess.check_output(['git','--no-optional-locks','-C',str(repo),'cat-file','blob',oid])
        cache[key]=data.decode('utf8','replace').splitlines()
    lines=cache[key];indices=set()
    for a,b in re.findall(r'(\d+)(?:[-–](\d+))?',r['interval']):
        indices.update(range(int(a),int(b or a)+1))
    seg='\n'.join(lines[i-1]for i in sorted(indices) if 1<=i<=len(lines))
    terms=set(map(str.lower,word.findall(seg)))
    scores=co.Counter()
    for w in terms:
        pages=inverted[w]
        if not 0<len(pages)<72:continue
        weight=math.log(1+len(fragments)/len(pages))
        for p in pages:scores[p]+=weight
    p=scores.most_common(1)[0][0] if scores else ''
    words=sorted(terms&fragments.get(p,set()),key=lambda w:(len(inverted[w]),-len(w)))
    state='具名字段/数的现页检索线索' if len(words)>=2 else '仅上下文/通用词或本章原文'
    if r['R5B_review']!='保留原处置':state='R05签题；原段与指向重取'
    if re.match(r'^\s*(?:#{1,6}\s+[^\n]+|[-*]{3,})\s*$',seg):
        state='仅本段标题/分隔，不能独立还原测窗'
    if '/amd/' in path:state='AMD 原注；工具/测量须有设备和量，DSL实现不移入五栈'
    if not indices:state='原坐标未指行；按文件边界留存'
    if 'tile-rasterization-l2-locality' in path and any(312<=i<=350 for i in indices):
        state='核原章 §1.2/5.2 两个 K，修 16 TB→16 GiB；算法模型'
        p='programming/cuda-cpp/E50024-kernel-bottlenecks-by-measurement.md#raster-l2-bytes'
    excerpt=' '.join(seg.split())[:150]
    answers.append([r['source_ledger'],r['row'],r['R5B_review'],m,pin,path,oid,r['interval'],len(indices),hashlib.sha256(seg.encode()).hexdigest(),excerpt,state,p,' / '.join(words[:4]),r['wiki_anchor']])
with (D/'gap06_a_history.tsv').open('w') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(['previous_ledger','physical_row','R05_receipt','actual_mount','parent_lock_or_migration_pin','path','blob','interval','range_positions','original_range_sha256','original_context_short','R06_scope','current_E_search_or_rechecked_answer','overlapping_identifiers_or_cells','prior_signed_E']);w.writerows(answers)
print('coordinates',len(answers),'fixed files',len(cache),co.Counter(r[11]for r in answers))
