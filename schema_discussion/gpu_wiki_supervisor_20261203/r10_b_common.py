"""Shared discussion-table schema and deterministic TSV writers for R10 B."""
import csv
import gzip
import hashlib
import io
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

D = Path(__file__).resolve().parent
MB = 'microbench/nvidia/B300/'
I = MB + 'instructions.md#'
M = MB + 'memory.md#'
W = MB + 'warp-collectives.md#'
ATH = 'ATH@4b36474c3b9525e96d13427d5a241792c306bb60'
CYCLE = 'CycleScope@8cc965b1593e5e050b178bb62fbbdc9be0d184e8'
MORAL = 'gb300-microbench@b6d72b970142dbed778212e25b1e73cb0abf3a38; acquisition 5f6902c536a2d35183d2d2cbe0ec2561364f4884'
NAP = 'napkin-math-gpu@f2b4f8fbb8ac1316f339a34f75c254aac5bd7bd7'
FIELDS = 'id view family search_name operation sass original_device target version key physical_source evidence role metric value unit unit_basis clock_window geometry working_set access conditions interpretation disposition rights anchor primary input_record'.split()
SHARDS = defaultdict(list)

def rows(f):
    if not '.tsv' in f:
        f += '.tsv'
    with (gzip.open(D/f, 'rt') if f.endswith('.gz') else (D/f).open()) as src:
        for i, row in enumerate(csv.DictReader(src,delimiter='\t'), 2):
            yield row | {'ref': f'{f}:{i}'}

def by(f, field):
    return {r[field]:r for r in rows(f)}

def j(x):
    if isinstance(x, (dict,list)):
        return json.dumps(x,ensure_ascii=False,separators=(',',':'))
    return '' if x is None else str(x)

def join(*xs):
    return ' | '.join(dict.fromkeys(j(x) for x in xs if x not in (None,'','[]','{}',[],{})))

def decode(s):
    try: return json.loads(s)
    except (ValueError,TypeError): return s

def slug(s):
    return re.sub('[^a-z0-9]+','-',s.casefold()).strip('-')

def add(shard,ref,**kw):
    r = dict.fromkeys(FIELDS,'') | kw
    assert not (r.keys()-set(FIELDS)), r.keys()-set(FIELDS)
    r['input_record'] = ref
    r['search_name'] = join(*(slug(j(x)) for x in (r['operation'],r['sass'],r['metric']) if x))
    token = '\n'.join(j(r[k]) for k in ('view','key','input_record','metric','role'))
    r['id'] = shard + '-' + hashlib.sha256(token.encode()).hexdigest()[:15]
    if not r['primary']: r['primary'] = r['id']
    assert r['anchor'] and r['key'] and r['physical_source'] and r['rights']
    row={k:j(v).replace('\r',' ').replace('\n',' ') for k,v in r.items()}
    SHARDS[shard].append(row)
    return row['id']

def table(f,headers,records):
    if f.endswith('.gz'):
        target=io.TextIOWrapper(gzip.GzipFile(str(D/f),'wb',mtime=0),encoding='utf-8',newline='')
    else: target=(D/f).open('w',newline='')
    with target as out:
        writer=csv.DictWriter(out,headers,delimiter='\t',lineterminator='\n')
        writer.writeheader()
        writer.writerows(records)

def export():
    ids=set()
    inventory=[]
    anchors=defaultdict(Counter)
    taskgroups=defaultdict(list)
    for part,records in sorted(SHARDS.items()):
        fname='r10_b_'+part+'.tsv.gz'
        for n,r in enumerate(records,2):
            assert r['id'] not in ids, r['id']
            ids.add(r['id'])
            anchors[r['anchor']][part]+=1
            taskgroups[(part,r['anchor'],r['disposition'])].append(n)
        table(fname,FIELDS,records)
        for view,c in sorted(Counter(r['view'] for r in records).items()):
            inventory.append(dict(shard=fname,view=view,logical_rows=c,file_bytes=(D/fname).stat().st_size))
    table('r10_b_inventory.tsv',list(inventory[0]),inventory)
    chunks=[]
    for (part,anchor,action),positions in sorted(taskgroups.items()):
        runs=[]
        for n in positions:
            if runs and n==runs[-1][-1]+1:runs[-1][1]=n
            else:runs.append([n,n])
        chunks.append(dict(anchor=anchor,disposition=action,shard=f'r10_b_{part}.tsv.gz',rows=len(positions),
                           data_lines_inclusive=','.join(str(a) if a==b else f'{a}-{b}' for a,b in runs)))
    table('r10_b_page_shards.tsv',list(chunks[0]),chunks)
