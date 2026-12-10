import csv
import gzip
import json
from pathlib import Path

D = Path(__file__).resolve().parent
C = Path.home() / 'gpu_wiki_collect_20261203'

def rows(name):
    p = D/name
    with (gzip.open(p,'rt') if p.suffix == '.gz' else p.open()) as f:
        reader = csv.DictReader(f,delimiter='\t')
        reader.fieldnames
        start = reader.line_num + 1
        for r in reader:
            assert None not in r and None not in r.values(), (name,start)
            yield start,r
            start = reader.line_num + 1

def writer(f, names):
    w=csv.writer(f,delimiter='\t',lineterminator='\n')
    w.writerow(names.split())
    return w

def dump(name,names,items):
    p=D/name
    with (gzip.open(p,'wt',compresslevel=5) if p.suffix == '.gz' else p.open('w')) as f:
        writer(f,names).writerows(items)

def js(x): return json.dumps(x,ensure_ascii=False,separators=(',',':'),sort_keys=True)
